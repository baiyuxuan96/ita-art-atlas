"""Phase 4, step 1: systematic candidate discovery.

Primary method: Wikipedia period/occupation categories (e.g. "Category:13th-century Italian painters"),
resolved to Wikidata entities through the (unthrottled) entity API for birth year, occupation,
birthplace country and sitelink count. A WDQS SPARQL variant was used first but the endpoint is
heavily throttled at the time of writing; categories give an equivalent, reproducible list.

Sitelink count is a rough proxy for available documentation, NOT for historical importance.
Output: data/candidates/<name>.json for curator review.

Usage: python discover_candidates.py <name> <from_year> <to_year> "<Category A>" ["<Category B>" ...]
"""
from __future__ import annotations

import sys

from common import CURATED, DATA, TODAY, http_get_json, read_json, write_json
from fetch_wikidata import best_statements, get_entities, items, label, value

WIKI = "https://en.wikipedia.org/w/api.php"
OCC = {"Q1028181": "painter", "Q1281618": "sculptor", "Q42973": "architect", "Q998550": "illuminator",
       "Q2309784": "mosaicist", "Q211423": "goldsmith", "Q329439": "engraver", "Q11569986": "printmaker",
       "Q3391743": "visual artist", "Q483501": "artist"}


def category_members(cat: str) -> dict[str, str]:
    out, cont = {}, {}
    while True:
        r = http_get_json(WIKI, {"action": "query", "generator": "categorymembers", "gcmtitle": cat, "gcmtype": "page",
                                 "gcmlimit": 500, "prop": "pageprops", "ppprop": "wikibase_item", "format": "json",
                                 "formatversion": 2, **cont})
        for p in r.get("query", {}).get("pages", []):
            if p.get("pageprops", {}).get("wikibase_item"):
                out[p["title"]] = p["pageprops"]["wikibase_item"]
        if "continue" not in r:
            return out
        cont = r["continue"]


def main(name: str, y0: int, y1: int, cats: list[str]) -> None:
    titles: dict[str, str] = {}
    found_in: dict[str, list[str]] = {}
    for c in cats:
        m = category_members(c)
        print(f"  {c}: {len(m)} pages")
        titles.update(m)
        for t in m:
            found_in.setdefault(t, []).append(c.replace("Category:", ""))
    ents = get_entities(list(set(titles.values())), "labels|claims|sitelinks", all_sites=True)
    places = get_entities(sorted({q for e in ents.values() for q in items(e, "P19")}), "labels|claims")
    have = {a["enwiki"] for a in read_json(CURATED / "artists.json")["artists"]}
    out = []
    for t, q in titles.items():
        e = ents.get(q)
        if not e or "claims" not in e:
            continue
        born = [value(s) for s in best_statements(e, "P569") if value(s)]
        yr = int(born[0]["time"][1:5]) if born else None
        if yr is not None and not (y0 <= yr <= y1):
            continue
        bp = items(e, "P19")
        bp_country = items(places[bp[0]], "P17") if bp and bp[0] in places else []
        out.append({"qid": q, "label": label(e), "enwiki": t, "born": yr, "born_precision": born[0]["precision"] if born else None,
                    "birthplace": label(places[bp[0]]) if bp and bp[0] in places else None,
                    "candidate_category": "A" if "Q38" in bp_country else ("?" if not bp_country else "B"),
                    "occupations": sorted({OCC[o] for o in items(e, "P106") if o in OCC}),
                    "sitelinks": len(e.get("sitelinks", {})), "categories": found_in[t], "already_included": t in have})
    out.sort(key=lambda c: -c["sitelinks"])
    write_json(DATA / "candidates" / f"{name}.json", {"window": [y0, y1], "retrieved": TODAY, "categories": cats,
               "method": "Wikipedia categories -> Wikidata entity API; filtered by birth year (undated kept); ranked by sitelinks",
               "candidates": out})
    print(f"{len(out)} candidates -> data/candidates/{name}.json")
    for c in out[:90]:
        print(f"{c['sitelinks']:4d} {c['candidate_category']} {'*' if c['already_included'] else ' '} {c['born']} {c['label']} [{c['birthplace']}] {','.join(c['occupations'])}")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:])
