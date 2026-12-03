"""Automatic tier, step 1: fetch Wikidata records for the whole candidate pool.

Every artist in data/candidates/*.json that is not already hand-curated is fetched from the Wikidata
entity API. We keep only what the automatic tier needs:
  - labels, description, aliases, gender, image, external IDs, Wikipedia sitelinks;
  - birth / death dates (with precision and 'circa') and places;
  - occupations (P106), to drop non-artists that slipped into the categories;
  - work locations (P937) with their date qualifiers (P580 start, P582 end, P585 point in time) and
    their references (P248 'stated in', P854 reference URL), so each episode can cite its provenance.
Places referenced by these statements are fetched with coordinates, country and instance-of (P31),
so that countries and regions can be refused as map points.

Outputs (cached; --refresh re-downloads):
  data/raw/wikidata/auto_artists.json, auto_places.json, auto_refs.json
"""
from __future__ import annotations

import glob
import sys

from common import DATA, RAW, TODAY, read_json, write_json
from fetch_wikidata import best_statements, get_entities, items, label, value

OUT_A = RAW / "wikidata" / "auto_artists.json"
OUT_P = RAW / "wikidata" / "auto_places.json"
OUT_R = RAW / "wikidata" / "auto_refs.json"
CIRCA = "Q5727902"


def qdate(v):
    return {"value": v["time"], "precision": v["precision"]} if v else None


def dates(e, prop):
    out = []
    for st in best_statements(e, prop):
        v = value(st)
        if not v:
            continue
        circa = any(q.get("datavalue", {}).get("value", {}).get("id") == CIRCA for q in st.get("qualifiers", {}).get("P1480", []))
        out.append({"value": v["time"], "precision": v["precision"], "circa": circa})
    return out


def qual_time(st, p):
    for q in st.get("qualifiers", {}).get(p, []):
        if q.get("snaktype") == "value":
            return qdate(q["datavalue"]["value"])
    return None


def refs(st):
    stated, urls = set(), set()
    for r in st.get("references", []):
        for s in r.get("snaks", {}).get("P248", []):
            if s.get("snaktype") == "value":
                stated.add(s["datavalue"]["value"]["id"])
        for s in r.get("snaks", {}).get("P854", []):
            if s.get("snaktype") == "value":
                urls.add(s["datavalue"]["value"])
    return sorted(stated), sorted(urls)


def strv(e, p):
    vals = [value(st) for st in best_statements(e, p) if value(st)]
    return vals[0] if vals else None


def main(refresh: bool) -> None:
    curated = {r["qid"] for r in read_json(RAW / "wikidata" / "artists.json")["artists"].values()}
    pool = {}
    for f in sorted(glob.glob(str(DATA / "candidates" / "*.json"))):
        for c in read_json(__import__("pathlib").Path(f))["candidates"]:
            if c.get("qid") and c["qid"] not in curated:
                pool.setdefault(c["qid"], {"enwiki": c["enwiki"], "lists": []})["lists"].append(__import__("pathlib").Path(f).stem)
    cache = read_json(OUT_A, {"artists": {}})
    todo = [q for q in pool if refresh or q not in cache["artists"]]
    print(f"pool {len(pool)} (excluding {len(curated)} curated); fetching {len(todo)}")
    for i in range(0, len(todo), 500):
        chunk = todo[i:i + 500]
        ents = get_entities(chunk)
        for q in chunk:
            e = ents.get(q)
            if not e or "claims" not in e:
                continue
            work = []
            for st in best_statements(e, "P937"):
                v = value(st)
                if not v:
                    continue
                stated, urls = refs(st)
                work.append({"place": v["id"], "start": qual_time(st, "P580"), "end": qual_time(st, "P582"),
                             "point": qual_time(st, "P585"), "stated_in": stated, "ref_urls": urls[:3]})
            cache["artists"][q] = {
                "qid": q, "label": label(e), "description": e.get("descriptions", {}).get("en", {}).get("value"),
                "aliases": sorted({x["value"] for lang in e.get("aliases", {}).values() for x in lang})[:8],
                "birth_dates": dates(e, "P569"), "death_dates": dates(e, "P570"),
                "birth_places": items(e, "P19"), "death_places": items(e, "P20"),
                "occupations": items(e, "P106"), "sex_or_gender": items(e, "P21"), "work": work,
                "image": strv(e, "P18"), "ulan": strv(e, "P245"), "dbi": strv(e, "P1986"), "rkd": strv(e, "P650"),
                "enwiki": e.get("sitelinks", {}).get("enwiki", {}).get("title"),
                "itwiki": e.get("sitelinks", {}).get("itwiki", {}).get("title"),
                "lists": pool[q]["lists"], "retrieved": TODAY}
        write_json(OUT_A, cache, compact=True)
        print(f"  {min(i + 500, len(todo))}/{len(todo)} artists")

    # places referenced by birth, death and work statements
    pc = read_json(OUT_P, {"places": {}})
    need = {p for r in cache["artists"].values() for p in r["birth_places"] + r["death_places"] + [w["place"] for w in r["work"]]}
    need = sorted(q for q in need if refresh or q not in pc["places"])
    print(f"fetching {len(need)} places")
    for i in range(0, len(need), 500):
        chunk = need[i:i + 500]
        ents = get_entities(chunk, "labels|claims")
        for q in chunk:
            e = ents.get(q, {})
            coord = next((value(st) for st in best_statements(e, "P625") if value(st)), None) if e else None
            pc["places"][q] = {"qid": q, "label": label(e) if e else None,
                               "lat": round(coord["latitude"], 5) if coord else None, "lon": round(coord["longitude"], 5) if coord else None,
                               "country_qids": items(e, "P17") if e else [], "instance_of": items(e, "P31") if e else [], "retrieved": TODAY}
        write_json(OUT_P, pc, compact=True)
    countries = sorted({c for p in pc["places"].values() for c in p["country_qids"]} - set(pc.get("country_labels", {})))
    if countries:
        ce = get_entities(countries, "labels")
        pc.setdefault("country_labels", {}).update({c: label(ce[c]) for c in countries if c in ce})
        write_json(OUT_P, pc, compact=True)

    # labels of reference works ('stated in')
    rc = read_json(OUT_R, {"refs": {}})
    rneed = sorted({s for r in cache["artists"].values() for w in r["work"] for s in w["stated_in"]} - set(rc["refs"]))
    if rneed:
        re_ = get_entities(rneed, "labels")
        rc["refs"].update({q: label(re_[q]) for q in rneed if q in re_})
        write_json(OUT_R, rc)
    print("done")


if __name__ == "__main__":
    main("--refresh" in sys.argv)
