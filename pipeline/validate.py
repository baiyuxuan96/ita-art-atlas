"""Step 8a: validate curated episodes against the gazetteer, Wikidata cache and cached source text.

Every Wikipedia or Treccani excerpt must occur verbatim (after whitespace/quote normalisation) in the
cached revision of the cited article. Exit code 1 if any error is found.
"""
from __future__ import annotations

import sys

from authoring import CONFIDENCE, EVENT_TYPES
from common import CURATED, RAW, normalise_text, read_json, wiki_title_from_url, write_json
from fetch_sources import fetch
import fetch_treccani

WD_PROPS = {"P19": "birth_places", "P20": "death_places", "P569": "birth_dates", "P570": "death_dates"}


def year(wd_dates):
    good = [d for d in wd_dates if d["precision"] >= 9]
    return int(good[0]["value"][1:5]) if good else None


def main() -> int:
    gaz_rows = read_json(CURATED / "places.json")["places"]
    gaz = {p["place_id"] for p in gaz_rows}
    wdp = read_json(RAW / "wikidata" / "places.json", {"places": {}, "enwiki_to_qid": {}})
    wd = read_json(RAW / "wikidata" / "artists.json")["artists"]
    errors, warnings, n_eps, n_src = [], [], 0, 0
    text_cache: dict[str, str] = {}

    def check_source(where, s, aid):
        nonlocal n_src
        n_src += 1
        if "wikidata_property" in s:
            prop = s["wikidata_property"]
            if not wd.get(aid, {}).get(WD_PROPS.get(prop, "?")):
                errors.append(f"{where}: Wikidata {prop} missing for {aid}")
            return
        url, ex = s.get("url"), s.get("excerpt")
        if not url or not ex:
            errors.append(f"{where}: source needs url and excerpt")
            return
        if url not in text_cache:
            if "treccani.it/enciclopedia/" in url:
                text_cache[url] = normalise_text(fetch_treccani.fetch(fetch_treccani.dbi_from_url(url))["text"])
            elif "wikipedia.org/wiki/" in url:
                text_cache[url] = normalise_text(fetch(*wiki_title_from_url(url))["text"])
            else:
                warnings.append(f"{where}: source not machine-checked: {url}")
                return
        if normalise_text(ex) not in text_cache[url]:
            errors.append(f"{where}: excerpt not found in {url}: {ex[:90]!r}")

    from fetch_sources import cache_path as _cp
    for a in read_json(CURATED / "artists.json")["artists"]:
        c = read_json(_cp("en", a["enwiki"]))
        if c and len(c["text"]) < 3000 and "may refer to:" in c["text"][:600]:
            errors.append(f"artist {a['artist_id']}: article '{a['enwiki']}' looks like a disambiguation page")
        elif c and len(c["text"]) < 1000:
            warnings.append(f"artist {a['artist_id']}: English article is a stub ({len(c['text'])} chars); use other sources")

    for g in gaz_rows:
        q = g.get("qid") or wdp["enwiki_to_qid"].get(g["enwiki"])
        w = wdp["places"].get(q or "", {})
        if not q or w.get("lat") is None:
            errors.append(f"gazetteer {g['place_id']}: no Wikidata coordinates (QID {q}); fix the title or give a qid")
        elif g["modern_country"] not in w.get("country", []):
            warnings.append(f"gazetteer {g['place_id']}: modern_country {g['modern_country']} not in Wikidata {w.get('country')}")

    for f in sorted((CURATED / "episodes").glob("*.json")):
        rec = read_json(f)
        aid = rec["artist_id"]
        b, d = year(wd[aid]["birth_dates"]), year(wd[aid]["death_dates"])
        for ep in rec["episodes"]:
            n_eps += 1
            w = ep["episode_id"]
            if ep["place_id"] not in gaz:
                errors.append(f"{w}: unknown place_id {ep['place_id']}")
            if ep["event_type"] not in EVENT_TYPES or ep["confidence"] not in CONFIDENCE:
                errors.append(f"{w}: bad event_type/confidence")
            s, e = ep["start_year"], ep["end_year"]
            if s is not None and e is not None and s > e:
                errors.append(f"{w}: start {s} > end {e}")
            if b and s and s < b - 1 and ep["event_type"] != "birth":
                warnings.append(f"{w}: starts {s} before Wikidata birth {b}")
            if d and e and e > d + 1:
                warnings.append(f"{w}: ends {e} after Wikidata death {d}")
            if not ep["sources"]:
                errors.append(f"{w}: no sources")
            for s_ in ep["sources"]:
                check_source(w, s_, aid)
        for i, a in enumerate(rec.get("associations", [])):
            if a["place_id"] not in gaz:
                errors.append(f"{aid} assoc {i}: unknown place_id {a['place_id']}")
            for s_ in a["sources"]:
                check_source(f"{aid} assoc {i}", s_, aid)
        for i, x in enumerate(rec.get("excluded_candidates", [])):
            for s_ in x.get("sources", []):
                check_source(f"{aid} excluded {i}", s_, aid)

    report = {"episodes": n_eps, "sources_checked": n_src, "errors": errors, "warnings": warnings}
    write_json(RAW.parent / "validation_report.json", report)
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"{n_eps} episodes, {n_src} sources checked: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
