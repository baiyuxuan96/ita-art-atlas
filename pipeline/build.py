"""Step 8b: build the web dataset (web/data/atlas.json) and an auditable change log.

Merges: curated artists + Wikidata facts (birth/death) + curated episodes + gazetteer coordinates.
Derives: historical territory per episode, automatic birth/death episodes, mobility indicators,
data-quality summary. Each build appends a change-log entry instead of silently overwriting.
"""
from __future__ import annotations

import math
import re
from collections import Counter

from common import CURATED, DATA, PIPELINE_VERSION, RAW, TODAY, WEB_DATA, normalise_text, read_json, sha1, write_json
from fetch_sources import cache_path
import fetch_treccani
from common import wiki_title_from_url

PERIODS = [("medieval", "Medieval", 1000, 1400), ("early_renaissance", "Early Renaissance", 1400, 1490),
           ("high_renaissance", "High Renaissance", 1490, 1530), ("late_renaissance", "Late Renaissance & Mannerism", 1530, 1600),
           ("baroque", "Baroque", 1600, 1700), ("eighteenth_century", "Eighteenth century", 1700, 1799)]
WD_LABEL = {"P19": "place of birth", "P20": "place of death", "P569": "date of birth", "P570": "date of death"}
PRESENCE_EXCLUDED_FROM_MOBILITY = {"uncertain_presence"}

# ---- automatic tier ------------------------------------------------------------------------------------
# Wikidata occupations accepted as visual-arts practice, mapped to the atlas discipline vocabulary.
ART_OCC = {
    "Q1028181": "painter", "Q1281618": "sculptor", "Q42973": "architect", "Q998550": "illuminator", "Q2309784": "mosaicist",
    "Q211423": "goldsmith", "Q329439": "engraver", "Q11569986": "engraver", "Q10862983": "engraver", "Q1925963": "engraver",
    "Q1350189": "goldsmith", "Q2595224": "illuminator", "Q15296811": "painter", "Q3391743": "other", "Q483501": "other",
    "Q644687": "other", "Q1281618": "sculptor", "Q11300": "goldsmith", "Q19794820": "sculptor",
}
# Places of these kinds are too coarse to map as a point (countries, regions, provinces, historical states).
COARSE_PLACE_CLASSES = {
    "Q6256", "Q3624078", "Q7275", "Q16110", "Q15089", "Q1907114", "Q82794", "Q1620908", "Q10864048", "Q13220204",
    "Q3336843", "Q107390", "Q1221156", "Q36784", "Q3024240", "Q417175", "Q1763527", "Q15642541", "Q22865", "Q1250464",
    "Q2577883", "Q15893266", "Q28575", "Q1149652",
}
ITALY = "Q38"



def country_or_unknown(c):
    """Missing or unresolved modern countries (None, "?") are reported as "Unknown"."""
    return c if c and c != "?" else "Unknown"

def period_for(birth, death):
    """Assign a period from the floruit (birth + 30, else death - 20)."""
    fl = birth + 30 if birth is not None else (death - 20 if death is not None else None)
    if fl is None:
        return None
    for pid, _, lo, hi in PERIODS[:-1]:
        if fl < hi:
            return pid
    return "eighteenth_century"


def year_of(t):
    """(year, qualifier) from a Wikidata time value; None when coarser than a decade."""
    if not t:
        return None
    y = int(t["value"][1:5]) if t["value"][0] == "+" else -int(t["value"][1:5])
    if t["precision"] >= 9:
        return y, "exact"
    if t["precision"] == 8:
        return y // 10 * 10, "circa"
    return None


def wd_year(d):
    return int(d["value"][1:5]) if d["value"][0] == "+" else -int(d["value"][1:5])


def fmt_date(d):
    y = wd_year(d)
    if d["precision"] >= 11:
        s = d["value"][1:11]
    elif d["precision"] == 10:
        s = d["value"][1:8]
    elif d["precision"] == 9:
        s = str(y)
    elif d["precision"] == 8:
        s = f"{y // 10 * 10}s"
    else:
        s = f"{(y - 1) // 100 + 1}th century"
    return ("c. " if d["circa"] else "") + s


def haversine(a, b):
    r = 6371.0
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def lead_bio(text: str) -> str:
    text = normalise_text(text.split("\n")[0])
    # drop pronunciation / IPA parentheses for readability
    text = re.sub(r"\s*\((?:[^()]*\[[^\]]*\][^()]*|[^()]*(?:pronunciation|Italian:|UK:|US:|French:)[^()]*)\)", "", text)
    sents = re.split(r"(?<=[.!?])\s+(?=[A-Z])", text)
    return " ".join(sents[:2])


EP_DEFAULTS = {"place_name_in_source": None, "notes": "", "date_basis": "explicit", "location_basis": "explicit", "origin": "curated"}
EP_DERIVED = ("dated", "modern_country")


def compact_episode(e):
    """Drop fields that hold defaults or can be derived; web/lib/model.js restores them on load."""
    out = {k: v for k, v in e.items() if k not in EP_DERIVED and not (k in EP_DEFAULTS and v == EP_DEFAULTS[k])}
    if e.get("origin") == "wikidata-auto":
        out.pop("description", None)  # rebuilt from the event type and the artist's dates
    return out


def compact_artist(a):
    out = {k: v for k, v in a.items() if v not in (None, "", [])}
    out["ids"] = {k: v for k, v in a["ids"].items() if v}
    return out


def build_auto_tier(artists, episodes, places, qid_to_pid, sources, territory):
    """Append unreviewed artists from the candidate pool, built only from Wikidata statements."""
    ra = read_json(RAW / "wikidata" / "auto_artists.json", {"artists": {}})["artists"]
    if not ra:
        return {"included": 0}
    rp = read_json(RAW / "wikidata" / "auto_places.json")
    rr = read_json(RAW / "wikidata" / "auto_refs.json", {"refs": {}})["refs"]
    clabels = rp.get("country_labels", {})
    # Italian-category membership from the candidate files
    import glob
    from pathlib import Path
    italian_listed = set()
    for f in glob.glob(str(DATA / "candidates" / "*.json")):
        for c in read_json(Path(f))["candidates"]:
            if any("Italian" in k for k in c.get("categories", [])):
                italian_listed.add(c["qid"])
    curated_qids = {a["ids"]["qid"] for a in artists}
    stats = Counter()

    def place_ok(q):
        p = rp["places"].get(q)
        if not p or p["lat"] is None:
            stats["places refused: no coordinates"] += 1
            return False
        if set(p["instance_of"]) & COARSE_PLACE_CLASSES or q in clabels:
            stats["places refused: country/region"] += 1
            return False
        return True

    def pid_for(q):
        if q in qid_to_pid:
            return qid_to_pid[q]
        p = rp["places"][q]
        pid = "wd-" + q.lower()
        if pid not in places:
            places[pid] = {"id": pid, "name": p["label"] or q, "aliases": [], "qid": q, "lat": p["lat"], "lon": p["lon"],
                           "modern_country": clabels.get((p["country_qids"] or [None])[0], "?"), "territories": [],
                           "geocoding": "Wikidata P625 (automatic tier; historical affiliation not curated)"}
        qid_to_pid[q] = pid
        return pid

    def in_italy(q):
        p = rp["places"].get(q)
        return bool(p and ITALY in p["country_qids"])

    for q, r in sorted(ra.items()):
        if q in curated_qids:
            continue
        disc = sorted({ART_OCC[o] for o in r["occupations"] if o in ART_OCC})
        if not disc:
            stats["excluded: no visual-art occupation"] += 1
            continue
        if disc != ["other"]:
            disc = [d for d in disc if d != "other"]
        by = sorted({year_of(d)[0] for d in r["birth_dates"] if year_of(d)})
        dy = sorted({year_of(d)[0] for d in r["death_dates"] if year_of(d)})
        period = period_for(by[0] if by else None, dy[0] if dy else None)
        if period is None:
            stats["excluded: no usable dates"] += 1
            continue
        if (by and by[0] > 1765) or (dy and dy[0] < 1000):
            stats["excluded: outside 1000-1799"] += 1
            continue
        works_italy = any(in_italy(w["place"]) for w in r["work"])
        bpl = [x for x in r["birth_places"] if x in rp["places"]]
        if bpl:
            if in_italy(bpl[0]):
                cat = "A"
            elif works_italy:
                cat = "B"
            else:
                stats["excluded: born abroad, no work recorded in Italy"] += 1
                continue
        elif q in italian_listed or works_italy:
            cat = "U"
        else:
            stats["excluded: birthplace unknown, no Italian link"] += 1
            continue
        aid = "wd-" + q.lower()
        # one shared source record: the interface links each excerpt to the artist's own Wikidata item
        if "wikidata-auto" not in sources:
            sources["wikidata-auto"] = {"id": "SWD", "title": "Wikidata (artist item)", "url": "https://www.wikidata.org/",
                                        "type": "Structured data (Wikidata, automatic tier)", "revision": None,
                                        "retrieved": r["retrieved"], "licence": "CC0", "per_artist": True}
        sid = "SWD"
        art_eps = []

        def lifepoint(kind, plist, years, dts):
            good = [x for x in plist if place_ok(x)]
            if not good:
                return
            multi = len(good) > 1 or len(years) > 1
            circa = any(d["circa"] for d in dts) or any(d["precision"] < 11 for d in dts)
            y = years[0] if years else None
            for i, x in enumerate(good):
                art_eps.append({"episode_id": f"{aid}-{kind}-{i + 1}", "place_id": pid_for(x), "place_name_in_source": None,
                                "start_year": y, "end_year": y, "start_qualifier": "circa" if circa else "exact",
                                "end_qualifier": "circa" if circa else "exact", "event_type": kind, "duration_type": "point",
                                "confidence": "disputed" if multi else ("approximate" if circa else "well_documented"),
                                "description": f"{kind.capitalize()} ({', '.join(fmt_date(d) for d in dts) or 'date unknown'}).",
                                "date_basis": "explicit", "location_basis": "explicit", "notes": "Multiple values in Wikidata." if multi else "",
                                "evidence": [{"source": sid, "excerpt": f"{'P19 (place of birth)' if kind == 'birth' else 'P20 (place of death)'}: {rp['places'][x]['label']} ({x}); "
                                              f"{'P569' if kind == 'birth' else 'P570'}: {'; '.join(fmt_date(d) for d in dts) or 'unknown'}"}],
                                "origin": "wikidata-auto"})

        lifepoint("birth", r["birth_places"], by, r["birth_dates"])
        lifepoint("death", r["death_places"], dy, r["death_dates"])
        for i, w in enumerate(r["work"]):
            if not place_ok(w["place"]):
                continue
            s_, e_, p_ = year_of(w["start"]), year_of(w["end"]), year_of(w["point"])
            if s_ and e_:
                sy, sq, ey, eq = s_[0], s_[1], e_[0], e_[1]
            elif p_:
                sy, sq, ey, eq = p_[0], p_[1], p_[0], p_[1]
            elif s_:
                sy, sq, ey, eq = s_[0], s_[1], s_[0], "at_least"
            elif e_:
                sy, sq, ey, eq = e_[0], "by", e_[0], e_[1]
            else:
                sy = sq = ey = eq = None
            if sy is not None and ey is not None and sy > ey:
                sy, ey = ey, sy
            parts = [f"P937 (work location): {rp['places'][w['place']]['label']} ({w['place']})"]
            for lab, t in (("start", w["start"]), ("end", w["end"]), ("point in time", w["point"])):
                if t:
                    parts.append(f"{lab} {t['value'][1:5]}")
            if w["stated_in"]:
                parts.append("stated in: " + ", ".join(rr.get(x) or x for x in w["stated_in"]))
            if w["ref_urls"]:
                parts.append("reference: " + w["ref_urls"][0])
            art_eps.append({"episode_id": f"{aid}-work-{i + 1}", "place_id": pid_for(w["place"]), "place_name_in_source": None,
                            "start_year": sy, "end_year": ey, "start_qualifier": sq, "end_qualifier": eq,
                            "event_type": "professional_activity", "duration_type": "unknown", "confidence": "approximate",
                            "description": "Work location recorded in Wikidata (unreviewed).",
                            "date_basis": "explicit", "location_basis": "explicit",
                            "notes": "" if w["stated_in"] or w["ref_urls"] else "No reference given in Wikidata for this statement.",
                            "evidence": [{"source": sid, "excerpt": "; ".join(parts)}], "origin": "wikidata-auto"})
            stats["work episodes (dated)" if sy is not None else "work episodes (undated)"] += 1
        for ep in art_eps:
            ep["artist_id"] = aid
            ep["historical_territory"] = territory(ep["place_id"], ep["start_year"])
            ep["modern_country"] = places[ep["place_id"]]["modern_country"]
            ep["dated"] = ep["start_year"] is not None and ep["end_year"] is not None
        art_eps.sort(key=lambda e: (e["start_year"] if e["start_year"] is not None else 9999, e["end_year"] or 9999))
        episodes += art_eps
        bpid = art_eps[0]["place_id"] if art_eps and art_eps[0]["event_type"] == "birth" else None
        artists.append({
            "id": aid, "name": r["label"] or r.get("enwiki") or q, "aliases": r["aliases"],
            "birth": {"display": " / ".join(fmt_date(d) for d in r["birth_dates"]) or "unknown", "year": by[0] if by else None,
                      "disputed": len(by) > 1, "places": [pid_for(x) for x in r["birth_places"] if place_ok(x)]},
            "death": {"display": " / ".join(fmt_date(d) for d in r["death_dates"]) or "unknown", "year": dy[0] if dy else None,
                      "disputed": len(dy) > 1, "places": [pid_for(x) for x in r["death_places"] if place_ok(x)]},
            "birth_modern_country": country_or_unknown(places[bpid]["modern_country"] if bpid else None),
            "birth_historical_territory": territory(bpid, by[0] if by else None) if bpid else None,
            "gender": {"Q6581072": "female", "Q6581097": "male"}.get((r.get("sex_or_gender") or [None])[0], "unknown"),
            "category": cat, "disciplines": disc, "period": period,
            "description": r["description"], "bio": "", "bio_source": f"https://en.wikipedia.org/wiki/{r['enwiki'].replace(' ', '_')}" if r.get("enwiki") else None,
            "image": f"https://commons.wikimedia.org/wiki/Special:FilePath/{r['image'].replace(' ', '_')}?width=240" if r.get("image") else None,
            "ids": {"qid": q, "ulan": r.get("ulan"), "dbi": r.get("dbi"), "treccani": None, "rkd": r.get("rkd"),
                    "enwiki": r.get("enwiki"), "itwiki": r.get("itwiki")},
            "curator_notes": "", "batch": "automatic", "tier": "automatic",
            "has_dated_activity": any(e["dated"] and e["event_type"] not in ("birth", "death") for e in art_eps),
        })
        stats["included"] += 1
        stats[f"category {cat}"] += 1
        stats["with dated work location" if artists[-1]["has_dated_activity"] else "birth/death only"] += 1
    return dict(stats)


def main() -> None:
    seed = read_json(CURATED / "artists.json")["artists"]
    wd = read_json(RAW / "wikidata" / "artists.json")["artists"]
    wdp = read_json(RAW / "wikidata" / "places.json")
    gaz = read_json(CURATED / "places.json")["places"]

    # ---- places -------------------------------------------------------------------------------
    places, qid_to_pid, name_to_pid = {}, {}, {}
    for g in gaz:
        q = g.get("qid") or wdp["enwiki_to_qid"][g["enwiki"]]
        w = wdp["places"][q]
        places[g["place_id"]] = {"id": g["place_id"], "name": g["name"], "aliases": g["aliases"], "qid": q,
                                 "lat": w["lat"], "lon": w["lon"], "modern_country": g["modern_country"],
                                 "territories": g["territories"], "geocoding": "Wikidata P625 via curated gazetteer"}
        qid_to_pid[q] = g["place_id"]
        for n in [g["name"], *g["aliases"]]:
            name_to_pid[n.lower()] = g["place_id"]

    def place_for_qid(q):
        if q in qid_to_pid:
            return qid_to_pid[q]
        w = wdp["places"][q]
        if (w["label"] or "").lower() in name_to_pid:
            return name_to_pid[w["label"].lower()]
        pid = "wd-" + q.lower()
        places[pid] = {"id": pid, "name": w["label"] or q, "aliases": [], "qid": q, "lat": w["lat"], "lon": w["lon"],
                       "modern_country": (w["country"] or ["?"])[0], "territories": [],
                       "geocoding": "Wikidata P625 (automatic; not in curated gazetteer - needs review)"}
        qid_to_pid[q] = pid
        return pid

    def territory(pid, year):
        if year is None:
            return None
        for t in places[pid]["territories"]:
            if t["start"] <= year <= t["end"]:
                return t["name"]
        return None

    # ---- sources registry ------------------------------------------------------------------------
    sources = {}

    def register_wp(url, rec=None):
        if "treccani.it/enciclopedia/" in url:
            if url not in sources:
                t = fetch_treccani.fetch(fetch_treccani.dbi_from_url(url))
                sources[url] = {"id": f"S{len(sources) + 1}", "title": f"{t['title']} - Dizionario Biografico degli Italiani (Treccani)",
                                "url": url, "type": "Encyclopedia (Treccani, Dizionario Biografico degli Italiani)", "revision": None,
                                "retrieved": t["retrieved"], "licence": "© Istituto della Enciclopedia Italiana; short quotation"}
            return sources[url]["id"]
        # key sources by the article's canonical URL so redirects (e.g. Cosimo Tura -> Cosmè Tura) are one source
        c = rec or read_json(cache_path(*wiki_title_from_url(url)))
        key = c["url"]
        if key not in sources:
            lang_name = {"en": "English", "it": "Italian"}.get(c["lang"], c["lang"])
            sources[key] = {"id": f"S{len(sources) + 1}", "title": f"{c['title']} - {c['lang']}.wikipedia", "url": c["url"],
                            "type": f"Encyclopedia ({lang_name} Wikipedia)", "revision": c["revid"],
                            "revision_url": f"{c['url'].split('/wiki/')[0]}/w/index.php?oldid={c['revid']}",
                            "retrieved": c["retrieved"], "licence": c["licence"]}
        return sources[key]["id"]

    def register_wd(aid):
        url = wd[aid]["source_url"]
        if url not in sources:
            sources[url] = {"id": f"S{len(sources) + 1}", "title": f"{wd[aid]['label']} ({wd[aid]['qid']}) - Wikidata",
                            "url": url, "type": "Structured data (Wikidata)", "revision": None,
                            "retrieved": wd[aid]["retrieved"], "licence": "CC0"}
        return sources[url]["id"]

    def wd_excerpt(aid, prop):
        r = wd[aid]
        if prop in ("P19", "P20"):
            vals = [f"{wdp['places'][q]['label']} ({q})" for q in r["birth_places" if prop == "P19" else "death_places"]]
        else:
            vals = [fmt_date(d) for d in r["birth_dates" if prop == "P569" else "death_dates"]]
        return f"{prop} ({WD_LABEL[prop]}): " + "; ".join(vals)

    # ---- artists and episodes ----------------------------------------------------------------------
    artists, episodes, associations, excluded = [], [], [], []
    for a in seed:
        aid, w = a["artist_id"], wd[a["artist_id"]]
        cur = read_json(CURATED / "episodes" / f"{aid}.json", {"episodes": [], "associations": [], "excluded_candidates": [], "curator_notes": ""})
        by = sorted({wd_year(d) for d in w["birth_dates"] if d["precision"] >= 9})
        dy = sorted({wd_year(d) for d in w["death_dates"] if d["precision"] >= 9})
        bplaces = [place_for_qid(q) for q in w["birth_places"]]
        dplaces = [place_for_qid(q) for q in w["death_places"]]
        art_eps = []

        for ep in cur["episodes"]:
            src_ids, src_rows = [], []
            for s in ep["sources"]:
                if "wikidata_property" in s:
                    sid = register_wd(aid)
                    src_rows.append({"source": sid, "excerpt": wd_excerpt(aid, s["wikidata_property"])})
                else:
                    sid = register_wp(s["url"])
                    src_rows.append({"source": sid, "excerpt": s["excerpt"]})
            art_eps.append({k: ep[k] for k in ("episode_id", "place_id", "place_name_in_source", "start_year", "end_year", "start_qualifier",
                                               "end_qualifier", "event_type", "duration_type", "confidence", "description",
                                               "date_basis", "location_basis", "notes")} | {"evidence": src_rows, "origin": "curated"})

        suppressed = {x["kind"]: x["reason"] for x in cur.get("suppress_auto", [])}

        def auto(kind, prop_place, prop_date, plist, years, dates):
            if any(e["event_type"] == kind for e in art_eps) or not plist or kind in suppressed:
                return
            multi = len(plist) > 1 or len(years) > 1
            circa = any(d["circa"] for d in dates) or any(d["precision"] < 11 for d in dates)
            conf = "disputed" if multi else ("approximate" if circa else "well_documented")
            y = years[0] if years else None
            for i, pid in enumerate(plist):
                art_eps.append({
                    "episode_id": f"{aid}-{kind}-{i + 1}", "place_id": pid, "place_name_in_source": None,
                    "start_year": y, "end_year": y, "start_qualifier": "circa" if circa else "exact",
                    "end_qualifier": "circa" if circa else "exact", "event_type": kind, "duration_type": "point",
                    "confidence": conf, "description": f"{kind.capitalize()} ({', '.join(fmt_date(d) for d in dates) or 'date unknown'}).",
                    "date_basis": "explicit", "location_basis": "explicit",
                    "notes": "Multiple values in Wikidata; all retained." if multi else "",
                    "evidence": [{"source": register_wd(aid), "excerpt": wd_excerpt(aid, prop_place)},
                                 {"source": register_wd(aid), "excerpt": wd_excerpt(aid, prop_date)}],
                    "origin": "wikidata"})

        auto("birth", "P19", "P569", bplaces, by, w["birth_dates"])
        auto("death", "P20", "P570", dplaces, dy, w["death_dates"])

        for ep in art_eps:
            ep["artist_id"] = aid
            ep["historical_territory"] = territory(ep["place_id"], ep["start_year"])
            ep["modern_country"] = places[ep["place_id"]]["modern_country"]
            ep["dated"] = ep["start_year"] is not None and ep["end_year"] is not None
        art_eps.sort(key=lambda e: (e["start_year"] if e["start_year"] is not None else 9999, e["end_year"] or 9999))
        episodes += art_eps

        for x in cur.get("associations", []):
            associations.append({"artist_id": aid, "place_id": x["place_id"], "year": x["year"], "kind": x["kind"],
                                 "description": x["description"],
                                 "evidence": [{"source": register_wp(s["url"]), "excerpt": s["excerpt"]} for s in x["sources"]]})
        for x in cur.get("excluded_candidates", []):
            excluded.append({"artist_id": aid, "place_id": x.get("place_id"), "reason": x["reason"],
                             "evidence": [{"source": register_wp(s["url"]), "excerpt": s["excerpt"]} for s in x.get("sources", [])]})

        enwiki_txt = read_json(cache_path("en", a["enwiki"]))
        register_wp(enwiki_txt["url"], enwiki_txt)
        # Wikidata may lack a birth or death place that a curated episode supplies
        if not bplaces:
            bplaces = list(dict.fromkeys(e["place_id"] for e in art_eps if e["event_type"] == "birth"))
        if not dplaces:
            dplaces = list(dict.fromkeys(e["place_id"] for e in art_eps if e["event_type"] == "death"))
        bp = bplaces[0] if bplaces else None
        artists.append({
            "id": aid, "name": a.get("display_name") or w["label"] or a["enwiki"], "aliases": w["aliases"][:12],
            "birth": {"display": " / ".join(fmt_date(d) for d in w["birth_dates"]) or "unknown", "year": by[0] if by else None,
                      "disputed": len(by) > 1, "places": bplaces},
            "death": {"display": " / ".join(fmt_date(d) for d in w["death_dates"]) or "unknown", "year": dy[0] if dy else None,
                      "disputed": len(dy) > 1, "places": dplaces},
            "birth_modern_country": country_or_unknown(places[bp]["modern_country"] if bp else None),
            "birth_historical_territory": territory(bp, by[0] if by else None) if bp else None,
            "gender": {"Q6581072": "female", "Q6581097": "male"}.get((w.get("sex_or_gender") or [None])[0], "unknown"),
            "category": a["category"], "disciplines": a["disciplines"], "period": a["period"],
            "description": w["description"], "bio": lead_bio(enwiki_txt["text"]), "bio_source": enwiki_txt["url"],
            "image": f"https://commons.wikimedia.org/wiki/Special:FilePath/{w['image'].replace(' ', '_')}?width=240" if w.get("image") else None,
            "ids": {k: w.get(k) for k in ("qid", "ulan", "dbi", "treccani", "rkd")} | {"enwiki": w.get("enwiki"), "itwiki": w.get("itwiki")},
            "curator_notes": " ".join(filter(None, [cur.get("curator_notes", "")] + [f"Automatic {k} point not mapped: {r}" for k, r in suppressed.items()])),
            "batch": a.get("batch", "pilot"), "tier": a.get("tier", "reviewed"),
        })

    # ---- automatic tier (unreviewed, Wikidata only) -------------------------------------------------------
    auto_stats = build_auto_tier(artists, episodes, places, qid_to_pid, sources, territory)

    # ---- mobility indicators ------------------------------------------------------------------------
    by_art = {}
    for e in episodes:
        by_art.setdefault(e["artist_id"], []).append(e)
    for art in artists:
        eps = [e for e in by_art.get(art["id"], []) if e["event_type"] not in PRESENCE_EXCLUDED_FROM_MOBILITY]
        dated = [e for e in eps if e["dated"]]
        bp = art["birth"]["places"][0] if art["birth"]["places"] else None
        coords = {e["place_id"]: (places[e["place_id"]]["lat"], places[e["place_id"]]["lon"]) for e in eps}
        dists = [haversine(coords[bp], c) for p, c in coords.items()] if bp in coords else []
        away_years, approx = set(), False
        for e in dated:
            if e["place_id"] != bp and e["event_type"] not in ("birth", "death"):
                away_years.update(range(e["start_year"], e["end_year"] + 1))
                approx |= e["start_qualifier"] != "exact" or e["end_qualifier"] != "exact" or e["date_basis"] != "explicit"
        seq = [e for e in dated if e["event_type"] not in ("birth",)]
        intl = sum(1 for x, y in zip(seq, seq[1:]) if x["modern_country"] != y["modern_country"])
        pts = list(coords.values())
        if pts:
            cy, cx = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
            disp = math.sqrt(sum(haversine((cy, cx), p) ** 2 for p in pts) / len(pts))
        else:
            disp = 0
        life = (art["birth"]["year"], art["death"]["year"])
        covered = set()
        for e in dated:
            covered.update(range(e["start_year"], e["end_year"] + 1))
        coverage = (len([y for y in covered if life[0] <= y <= life[1]]) / (life[1] - life[0] + 1)) if all(life) else None
        art["mobility"] = {
            "distinct_places": len(coords), "distinct_countries": len({places[p]["modern_country"] for p in coords}),
            "international_transitions": intl, "max_distance_km": round(max(dists)) if dists else None,
            "long_term_episodes": sum(1 for e in eps if e["duration_type"] == "long_term"),
            "temporary_episodes": sum(1 for e in eps if e["duration_type"] == "temporary"),
            "years_away_from_birthplace": len(away_years), "years_away_precision": "approximate" if approx else "exact",
            "dispersion_km": round(disp), "undated_episodes": sum(1 for e in eps if not e["dated"]),
            "documented_lifespan_coverage": round(coverage, 2) if coverage is not None else None,
        }

    # ---- quality summary -----------------------------------------------------------------------------
    conf = Counter(e["confidence"] for e in episodes)
    tier_of = {a["id"]: a["tier"] for a in artists}
    quality = {
        "artists": len(artists), "episodes": len(episodes),
        "curated_episodes": sum(1 for e in episodes if e["origin"] == "curated"),
        "wikidata_episodes": sum(1 for e in episodes if e["origin"] == "wikidata"),
        "episodes_with_text_evidence": sum(1 for e in episodes if any(not s["excerpt"].startswith("P") for s in e["evidence"])),
        "undated_episodes": sum(1 for e in episodes if not e["dated"]),
        "by_confidence": dict(conf), "by_event_type": dict(Counter(e["event_type"] for e in episodes)),
        "by_period": dict(Counter(a["period"] for a in artists)), "by_category": dict(Counter(a["category"] for a in artists)),
        "by_discipline": dict(Counter(d for a in artists for d in a["disciplines"])),
        "by_birth_country": dict(Counter(a["birth_modern_country"] for a in artists)),
        "women": sum(1 for a in artists if a["gender"] == "female"),
        "artists_low_coverage": sorted(a["id"] for a in artists if a["tier"] == "reviewed" and (a["mobility"]["documented_lifespan_coverage"] or 0) < 0.5),
        "auto_places_needing_review": sorted({places[e["place_id"]]["name"] for e in episodes if e["place_id"].startswith("wd-") and not e["artist_id"].startswith("wd-")}),
        "auto_places": sum(1 for p in places.values() if p["id"].startswith("wd-")),
        "by_batch": dict(Counter(a["batch"] for a in artists)),
        "by_tier": dict(Counter(a["tier"] for a in artists)),
        "episodes_by_tier": dict(Counter(tier_of[e["artist_id"]] for e in episodes)),
        "auto_tier": auto_stats,
        "associations": len(associations), "excluded_candidates": len(excluded),
        "sources": dict(Counter(s["type"] for s in sources.values())),
    }

    out = {"meta": {"title": "Atlas of Artistic Journeys", "compact": True, "built": TODAY, "pipeline_version": PIPELINE_VERSION,
                    "year_range": [1000, 1799], "periods": [dict(zip(("id", "label", "start", "end"), p)) for p in PERIODS]},
           "artists": [compact_artist(a) for a in artists], "places": places, "episodes": [compact_episode(e) for e in episodes], "associations": associations,
           "excluded_candidates": excluded, "sources": list(sources.values()), "quality": quality}

    # ---- change log ------------------------------------------------------------------------------------
    target = WEB_DATA / "atlas.json"
    prev = read_json(target)
    old = {e["episode_id"]: sha1(repr(sorted(e.items()))) for e in (prev or {}).get("episodes", [])}
    new = {e["episode_id"]: sha1(repr(sorted(compact_episode(e).items()))) for e in episodes}
    delta = {"added": sorted(set(new) - set(old)), "removed": sorted(set(old) - set(new)),
             "changed": sorted(k for k in set(new) & set(old) if new[k] != old[k])}
    if prev is None or any(delta.values()):
        entry = {"date": TODAY, "pipeline_version": PIPELINE_VERSION, "artists": len(artists), "episodes": len(episodes),
                 "extraction_method": "Reviewed tier: Wikidata entity API (birth/death) + curated episodes with verbatim excerpts checked against cached Wikipedia revisions. Text-extracted tier: episodes extracted from English and Italian Wikipedia and the Treccani Dizionario Biografico degli Italiani, each with a verbatim excerpt checked against the cached text, not individually reviewed. Automatic tier: Wikidata P19/P20/P937 statements with qualifiers and references, unreviewed.",
                 "added": len(delta["added"]), "removed": len(delta["removed"]), "changed": len(delta["changed"]), "detail": delta}
        log = DATA / "changelog" / "CHANGELOG.jsonl"
        log.parent.mkdir(parents=True, exist_ok=True)
        with log.open("a", encoding="utf-8") as fh:
            import json
            fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
        # Earlier builds wrote a full snapshot of the previous dataset here; the git history now keeps it.
        print(f"changelog: +{entry['added']} -{entry['removed']} ~{entry['changed']}")
    write_json(target, out, compact=True)
    write_json(DATA / "quality_report.json", quality)
    print(f"built {target}: {len(artists)} artists, {len(episodes)} episodes, {len(places)} places, {len(sources)} sources")


if __name__ == "__main__":
    main()
