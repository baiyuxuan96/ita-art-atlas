"""Steps 1-2: resolve curated artists to Wikidata and retrieve structured biographical facts.

Uses the Wikidata entity API (wbgetentities) rather than WDQS so that it is robust to SPARQL
throttling and returns full statement detail (date precision, 'circa' qualifiers, ranks).

Output: data/raw/wikidata/artists.json and data/raw/wikidata/places.json  (cached; --refresh re-downloads)
"""
from __future__ import annotations

import sys

from common import CURATED, RAW, TODAY, http_get_json, read_json, write_json

WIKI_API = "https://{lang}.wikipedia.org/w/api.php"
WD_API = "https://www.wikidata.org/w/api.php"
OUT = RAW / "wikidata" / "artists.json"
PLACES_OUT = RAW / "wikidata" / "places.json"
CIRCA = "Q5727902"


def resolve_qids(titles: list[str], lang: str = "en") -> dict[str, str]:
    """Map Wikipedia titles to Wikidata QIDs using pageprops (follows redirects)."""
    out: dict[str, str] = {}
    for i in range(0, len(titles), 40):
        chunk = titles[i:i + 40]
        r = http_get_json(WIKI_API.format(lang=lang), {
            "action": "query", "prop": "pageprops", "ppprop": "wikibase_item", "redirects": 1,
            "titles": "|".join(chunk), "format": "json", "formatversion": 2})
        alias = {n["from"]: n["to"] for n in r["query"].get("normalized", []) + r["query"].get("redirects", [])}
        by_title = {p["title"]: p.get("pageprops", {}).get("wikibase_item") for p in r["query"]["pages"]}
        for t in chunk:
            final = t
            while final in alias:
                final = alias[final]
            if by_title.get(final):
                out[t] = by_title[final]
    return out


def get_entities(qids: list[str], props: str = "labels|descriptions|aliases|claims|sitelinks", all_sites: bool = False) -> dict:
    out = {}
    qids = list(dict.fromkeys(qids))
    for i in range(0, len(qids), 50):
        params = {"action": "wbgetentities", "ids": "|".join(qids[i:i + 50]), "props": props, "languages": "en|it", "format": "json"}
        if not all_sites:
            params["sitefilter"] = "enwiki|itwiki"
        r = http_get_json(WD_API, params)
        out.update(r["entities"])
    return out


def best_statements(entity: dict, prop: str) -> list[dict]:
    """Preferred-rank statements if any, else normal-rank (deprecated ones are dropped)."""
    sts = [s for s in entity.get("claims", {}).get(prop, []) if s["rank"] != "deprecated"]
    preferred = [s for s in sts if s["rank"] == "preferred"]
    return preferred or sts


def value(st: dict):
    snak = st["mainsnak"]
    return snak.get("datavalue", {}).get("value") if snak["snaktype"] == "value" else None


def label(entity: dict) -> str | None:
    for lang in ("en", "it"):
        if lang in entity.get("labels", {}):
            return entity["labels"][lang]["value"]
    return None


def dates(entity: dict, prop: str) -> list[dict]:
    out = []
    for st in best_statements(entity, prop):
        v = value(st)
        if not v:
            continue
        circa = any(q["datavalue"]["value"]["id"] == CIRCA for q in st.get("qualifiers", {}).get("P1480", [])
                    if q.get("datavalue"))
        out.append({"value": v["time"], "precision": v["precision"], "circa": circa,
                    "calendar": "julian" if v["calendarmodel"].endswith("Q1985786") else "gregorian"})
    return out


def items(entity: dict, prop: str) -> list[str]:
    return [value(st)["id"] for st in best_statements(entity, prop) if value(st)]


def strings(entity: dict, prop: str) -> str | None:
    vals = [value(st) for st in best_statements(entity, prop) if value(st)]
    return vals[0] if vals else None


def main(refresh: bool) -> None:
    cached = read_json(OUT, {"artists": {}})
    seed = read_json(CURATED / "artists.json")["artists"]
    todo = [a for a in seed if refresh or a["artist_id"] not in cached["artists"]]
    if todo:
        qids = resolve_qids([a["enwiki"] for a in todo])
        missing = [a["enwiki"] for a in todo if a["enwiki"] not in qids]
        if missing:
            sys.exit(f"could not resolve to Wikidata: {missing}")
        ents = get_entities([qids[a["enwiki"]] for a in todo])
        for a in todo:
            e = ents[qids[a["enwiki"]]]
            rec = {
                "qid": e["id"], "label": label(e),
                "description": e.get("descriptions", {}).get("en", {}).get("value"),
                "aliases": sorted({x["value"] for lang in e.get("aliases", {}).values() for x in lang}),
                "birth_dates": dates(e, "P569"), "death_dates": dates(e, "P570"),
                "birth_places": items(e, "P19"), "death_places": items(e, "P20"),
                "citizenship": items(e, "P27"), "sex_or_gender": items(e, "P21"),
                "image": strings(e, "P18"), "ulan": strings(e, "P245"), "dbi": strings(e, "P1986"),
                "treccani": strings(e, "P3365"), "rkd": strings(e, "P650"),
                "enwiki": e.get("sitelinks", {}).get("enwiki", {}).get("title"),
                "itwiki": e.get("sitelinks", {}).get("itwiki", {}).get("title"),
                "source_url": f"https://www.wikidata.org/wiki/{e['id']}", "retrieved": TODAY,
            }
            cached["artists"][a["artist_id"]] = rec
        write_json(OUT, cached)
        print(f"stored {len(todo)} artists -> {OUT}")

    # Places referenced as birth/death places: label, coordinates, modern country.
    places = read_json(PLACES_OUT, {"places": {}})
    need = {q for r in cached["artists"].values() for q in r["birth_places"] + r["death_places"]}
    # Gazetteer entries are resolved from their Wikipedia title to a QID (cached in places.json too).
    gaz = read_json(CURATED / "places.json")["places"]
    title_map = places.setdefault("enwiki_to_qid", {})
    unresolved = [p["enwiki"] for p in gaz if p.get("enwiki") and (refresh or p["enwiki"] not in title_map)]
    if unresolved:
        title_map.update(resolve_qids(unresolved))
        bad = [t for t in unresolved if t not in title_map]
        if bad:
            sys.exit(f"gazetteer titles not on Wikidata: {bad}")
    need |= {p.get("qid") or title_map[p["enwiki"]] for p in gaz}
    need = sorted(q for q in need if refresh or q not in places["places"])
    if need:
        ents = get_entities(need, "labels|claims")
        countries = get_entities(sorted({c for e in ents.values() for c in items(e, "P17")}), "labels")
        for q, e in ents.items():
            coord = next((value(st) for st in best_statements(e, "P625") if value(st)), None)
            places["places"][q] = {
                "qid": q, "label": label(e),
                "lat": round(coord["latitude"], 5) if coord else None,
                "lon": round(coord["longitude"], 5) if coord else None,
                "country": [label(countries[c]) for c in items(e, "P17") if c in countries],
                "retrieved": TODAY}
        write_json(PLACES_OUT, places)
        print(f"stored {len(need)} places -> {PLACES_OUT}")


if __name__ == "__main__":
    main("--refresh" in sys.argv)
