# Automatic tier: how it was built and what it contains

Built 2026-12-03 · scripts `pipeline/fetch_auto_tier.py` (fetch) and `build_auto_tier()` in `pipeline/build.py`

## Why

Before this tier, the atlas held 195 hand-curated artists, about 4% of the 4,000+ candidates found by the period scans. The automatic tier adds the rest of that pool from structured data, so the maps describe the broader population of artists rather than my selection. Curated batches will gradually promote automatic artists to the reviewed tier.

## Method

1. **Pool.** Every artist in the six candidate files (`data/candidates/*.json`) who is not already curated: 4,299 Wikidata items, fetched with the entity API.
2. **Inclusion rules**, applied in this order:
   1. The artist must have at least one visual-arts occupation in Wikidata (P106). Painter, sculptor, architect, illuminator, mosaicist, goldsmith, engraver, printmaker, medallist, draughtsperson and similar all qualify. Artists listed only as "artist" or "visual artist" are kept with the discipline *other*.
   2. The artist must have a usable birth or death year, with a floruit falling in 1000–1799.
   3. **Category A:** born in present-day Italy.
   4. **Category B:** born elsewhere *and* with at least one Wikidata work location in Italy. Foreign artists with no recorded Italian activity are excluded.
   5. **Category U** (birthplace unknown): no birthplace in Wikidata, but either listed in an Italian category or with a work location in Italy.
3. **Episodes.** Only Wikidata statements are used:
   - **Birth and death:** place and date (P19/P569, P20/P570), keeping date precision, "circa" and conflicting values.
   - **Work locations (P937):** dated from qualifiers. A start and end give a range; a point in time gives that single year; a start alone gives "from"; an end alone gives "by". A work location with no date is listed on the profile but not mapped.
   - **Citation:** each episode quotes the statement and the reference Wikidata gives (*stated in*, e.g. RKDartists, Getty ULAN, Britannica), or says that none is given.
   - **Labelling:** all work locations are typed *professional activity*, with confidence *approximate*, and marked unreviewed.
4. **Places.**
   - Places that are countries, regions, provinces or historical states are refused as map points (225 refusals).
   - Places without coordinates are refused (7 refusals).
   - New places (641) are geocoded from Wikidata. Unlike the curated gazetteer, they have no timeline of historical political affiliation.
5. **Presumed positions.** Automatic artists known only by birth and death get no presumed positions, so they are never shown sitting at their birthplace for a whole life. Artists with at least one dated work location are carried forward like reviewed artists.

## Result

| | |
|---|---|
| Automatic artists included | **3,182**: 2,692 category A · 193 category B · 297 birthplace unknown |
| Excluded | 535 born abroad with no recorded Italian work · 450 without usable dates · 75 without a visual-arts occupation · 57 with no birthplace and no Italian link |
| Episodes | 8,204: births and deaths, plus 1,317 dated and 1,471 undated work locations |
| Artists with at least one dated work location | 630; the other 2,552 have birth and death only |
| Work locations carrying a Wikidata reference | 2,442 of 2,788 (88%) |
| Automatic artists with no mappable episode at all | 325 (listed and searchable, never on the map) |
| Women | 72 (the reviewed tier has 18) |
| By period | medieval 121 · Early Renaissance 283 · High Renaissance 280 · Late Renaissance 582 · Baroque 1,083 · eighteenth century 833 |

The atlas now holds **3,377 artists and 9,420 episodes**. In 1600, for example, the map shows 224 artists in 72 places (28 with the reviewed tier only).

## Limitations you should keep in mind

- **Work location is not presence.** Wikidata's P937 sometimes records where an artist's work went, or a city associated with a school, rather than a documented stay. This is exactly the distinction the reviewed tier is built to enforce. Treat automatic work locations as leads.
- **Very thin trajectories.** 80% of automatic artists have only birth and death. For them, the map shows a dot only in their birth year and death year.
- **Biases inherited from the scans:**
  - The Flemish and Spanish Baroque categories were scanned to find foreign-born artists. Their B-category artists appear mainly in Antwerp and the Low Countries, where they lived; that is why Antwerp ranks second in 1600.
  - The medieval pool is still small (121), because Wikipedia's medieval categories are small.
- **No historical territories for the 641 automatic places.** The "historical territory" fields are empty for them until they are added to the curated gazetteer.
- **Wikidata changes over time.** The fetched records are cached with retrieval dates. Re-running with `--refresh` may change the tier, and the change log records the difference.

## How promotion works

When a curated batch adds an artist who is in the automatic tier, the build drops the automatic record, because curated items take precedence by Wikidata ID. The artist then appears once, in the reviewed tier, and the change log records the swap. The priorities for promotion are:
- the 1375–1425 coverage gap;
- the 72 automatic women;
- the B-category artists whose Italian work locations are most important;
- automatic artists with the richest Wikipedia articles (the most sitelinks).
