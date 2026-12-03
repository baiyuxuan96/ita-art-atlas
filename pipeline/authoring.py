"""Curator helper used to write data/curated/episodes/<artist_id>.json.

Batch scripts in pipeline/curation/ call `E(...)` (presence episode) and `A(...)` (contextual
association that is NOT evidence of presence) and then `save(artist_id, ...)`. The JSON files are the
canonical, reviewable records; these helpers only keep their shape consistent.
"""
from __future__ import annotations

from common import CURATED, TODAY, read_json, write_json

EVENT_TYPES = {
    "birth": "Birth", "childhood": "Childhood / upbringing", "education": "Education / apprenticeship",
    "long_term_residence": "Long-term residence", "workshop": "Workshop / studio",
    "professional_activity": "Professional activity", "appointment": "Court or institutional appointment",
    "temporary_visit": "Temporary visit", "journey": "Documented journey", "exile": "Exile / forced relocation",
    "final_residence": "Final residence", "death": "Death", "documented_presence": "Documented presence (purpose unspecified)",
    "uncertain_presence": "Uncertain presence",
}
CONFIDENCE = ["confirmed", "well_documented", "approximate", "disputed", "inferred", "unknown"]
QUALIFIERS = {"exact", "circa", "by", "at_least", "before", "after", "between"}
DURATION = {"long_term", "temporary", "unknown", "point"}


def wp(title: str) -> str:
    return "https://en.wikipedia.org/wiki/" + title.replace(" ", "_")


def E(place, start, end, typ, dur, conf, desc, excerpt, *, sq="exact", eq="exact", notes="",
      date_basis="explicit", location_basis="explicit", src=None, extra_sources=(), place_name=None):
    assert typ in EVENT_TYPES, typ
    assert conf in CONFIDENCE, conf
    assert sq in QUALIFIERS and eq in QUALIFIERS, (sq, eq)
    assert dur in DURATION, dur
    sources = []
    if excerpt:
        sources.append({"url": src, "excerpt": excerpt})
    sources += [dict(s) for s in extra_sources]
    return {"place_id": place, "place_name_in_source": place_name, "start_year": start, "end_year": end,
            "start_qualifier": sq if start is not None else None, "end_qualifier": eq if end is not None else None,
            "event_type": typ, "duration_type": dur, "confidence": conf, "description": desc,
            "date_basis": date_basis, "location_basis": location_basis, "sources": sources, "notes": notes}


def S(excerpt, src=None):
    """Additional Wikipedia source (defaults to the artist's own article)."""
    return {"url": src, "excerpt": excerpt}


def WD(prop):
    """Wikidata statement as a source (the build step renders and checks it against the cache)."""
    return {"wikidata_property": prop}


def A(place, year, kind, desc, excerpt, src=None):
    """A contextual association (commission, artwork location...) that does NOT establish presence."""
    return {"place_id": place, "year": year, "kind": kind, "description": desc,
            "sources": [{"url": src, "excerpt": excerpt}]}


def save(artist_id, episodes, associations=(), excluded=(), curator_notes="", suppress_auto=()):
    """suppress_auto: [{"kind": "birth"|"death", "reason": ...}] to drop an automatic Wikidata episode
    whose place is too coarse (a region or country) to map honestly."""
    seed = {a["artist_id"]: a for a in read_json(CURATED / "artists.json")["artists"]}[artist_id]
    default = wp(seed["enwiki"])
    out = []
    for i, ep in enumerate(episodes, 1):
        ep = dict(ep, episode_id=f"{artist_id}-{i:03d}", artist_id=artist_id)
        for s in ep["sources"]:
            if "wikidata_property" not in s and not s.get("url"):
                s["url"] = default
        out.append(ep)
    assoc = []
    for a in associations:
        for s in a["sources"]:
            s["url"] = s["url"] or default
        assoc.append(a)
    excl = [dict(x, sources=[dict(s, url=s.get("url") or default) for s in x.get("sources", [])]) for x in excluded]
    path = CURATED / "episodes" / f"{artist_id}.json"
    prev = read_json(path)
    rec = {"artist_id": artist_id, "curated": prev["curated"] if prev else TODAY, "last_modified": TODAY,
           "curator_notes": curator_notes, "suppress_auto": list(suppress_auto), "episodes": out, "associations": assoc, "excluded_candidates": excl}
    write_json(path, rec)
