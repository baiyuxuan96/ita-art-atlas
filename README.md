# Atlas of Artistic Journeys

An interactive historical atlas of where Italian artists, and foreign-born artists active in Italy, were physically present between about 1000 and 1799. Each location is backed by a source and a confidence level.

This repository holds the **Phase 1–3 pilot** (44 artists) plus **Phase 4 batches 1000–1400** (21 artists), **1400–1490** (25), **1490–1530** (25), **1530–1600** (27), **1600–1700** (26) and **1700–1799** (27), completing Phase 4 (see `data/reports/phase4-summary.md`). It contains a reproducible data pipeline and three research tiers: **274 reviewed artists** (1,611 hand-curated or quoted episodes, including promotion batches 1–3), **172 text-extracted artists** (episodes extracted from Wikipedia and the Treccani *Dizionario Biografico degli Italiani* for artists Wikidata knows only by birth and death; 1,181 episodes in seven batches, see `data/reports/pilot-text-extraction.md` and `data/reports/text-extraction-batch2.md` to `-batch7.md`) and **2,933 automatic artists** built from Wikidata statements and marked unreviewed (7,595 episodes; see `data/reports/automatic-tier.md`), and a working map with a time dimension, artist profiles, trajectories, city density, artistic-centre analysis, mobility indicators and a simultaneous-presence view.

## Run it

The app is static HTML. It loads React, Leaflet and htm from public CDNs, so it needs no build step and no Node.js.

```powershell
python -m http.server 8791 --directory web
```

Then open http://localhost:8791. The URL hash keeps the current state, so views can be shared, for example `#view=map&year=1505&artist=leonardo` or `#view=map&year=1600&place=rome`, or `#view=flows&from=1400&to=1490` for the Flows tab.

To rebuild the data, use Python 3.10+ (standard library only):

```powershell
python pipeline/run_all.py
```

Add `--refresh` to re-download Wikidata and Wikipedia. Newer article revisions can break excerpt checks. This is intended: changed sources have to be reviewed, never silently accepted.

## Publish and share

The repository deploys itself to **GitHub Pages**: every push to `main` runs `.github/workflows/pages.yml`, which publishes the `web/` folder as a static site at `https://<your-username>.github.io/<repository-name>/`. The address keeps the map state, so a link such as `…/#view=map&year=1600&artist=caravaggio` opens that exact view. To update the shared site after a data change, run the pipeline, commit `web/data/atlas.json` and push.

## Layout

```
data/
  curated/artists.json          selection decisions (category A/B, disciplines, period)
  curated/places.json           gazetteer: historical names, aliases, modern country, territory timelines
  curated/episodes/<id>.json    one file per artist: episodes, associations, rejected candidates
  raw/wikidata/                 cached Wikidata entities (artists, places)
  raw/wikipedia/en/             cached article text with revision IDs
  changelog/CHANGELOG.jsonl     one entry per build that changed episodes (git history keeps earlier datasets)
  quality_report.json           coverage and data-quality summary
  candidates/                   systematic candidate lists per period (discover_candidates.py)
  reports/                      per-batch coverage and data-quality reports
  validation_report.json        result of the last validation run
pipeline/
  fetch_wikidata.py             resolve artists/places to Wikidata; dates with precision and "circa"
  fetch_sources.py              fetch Wikipedia plain text + revision IDs
  fetch_treccani.py             fetch Treccani DBI entries (cached locally, git-ignored: copyrighted)
  extract_text_candidates.py    list candidate presence sentences from Wikipedia + Treccani text
  fetch_auto_tier.py            automatic tier: Wikidata records for the whole candidate pool
  discover_candidates.py        Phase 4 candidate discovery (Wikipedia categories -> Wikidata)
  extract_candidates.py         suggest sentences with place + year + presence verb (research aid)
  grep_source.py                curator helper to search a cached source
  authoring.py                  episode vocabulary and helpers used by curation batches
  curation/batch*.py            the curated pilot, period by period (replayable)
  validate.py                   schema, gazetteer and verbatim-excerpt checks
  build.py                      merge, derive territories, mobility indicators, quality, changelog
web/
  index.html, app.js, styles.css, lib/model.js (pure year-state logic), data/atlas.json
```

## Data model

The data is **event-based**. Each geographical episode is stored once, with a place, start and end years, date qualifiers (`exact`, `circa`, `by`, `at_least`, `before`, `after`, `between`), an event type, a duration type and a confidence level. It also records whether its dates and its location are explicit or inferred, and it carries one or more evidence excerpts. The map works out each year's state from these episodes, so no per-year records are stored.

- **Event types:** birth, childhood, education, long-term residence, workshop, professional activity, court/institutional appointment, temporary visit, documented journey, exile, final residence, death, documented presence (purpose unspecified), uncertain presence.
- **Confidence levels:** confirmed, well documented, approximate, disputed, inferred, unknown.
- **Associations**, such as commissions or artworks made for a place, are stored separately and never mapped. An altarpiece made for a city does not show that the artist went there.
- **Excluded candidates** keep the reason a plausible statement was not mapped. Examples are Leonardo's uncorroborated 1485 journey to Hungary and Giotto's possible early stay at Assisi.
- **Contradictions are kept.** Examples include Giotto's two birthplaces, Brunelleschi's 1402–04 Rome trip against his "first definitively documented" stay in 1432, and Sofonisba Anguissola's death year (1625 in Wikidata, 1629 in the cited Wikipedia revision).

## Methodology in brief

1. Each artist is resolved to Wikidata. Birth and death dates and places become automatic episodes that keep their precision, any circa qualifier and any alternative values.
2. Article text comes from the Wikipedia API, with the revision ID recorded. `extract_candidates.py` and `grep_source.py` show candidate sentences. A curator then records an episode only where the text supports **physical presence**.
3. Every curated excerpt is checked verbatim against the cached revision. The build fails if any excerpt is missing.
4. Places come from a curated gazetteer with Wikidata coordinates and period-by-period political affiliation, so modern borders are never imposed. Places outside the gazetteer are geocoded automatically and flagged for review.
5. **Documented positions:** an artist appears in a place in year Y when a dated episode covers Y. **Presumed positions** (on by default, toggle "Presume last known location"): between birth and death, years with no documented episode keep the artist at the most recent earlier location (after a temporary visit or journey, the last residence), until the next documented episode. Presumed dots are drawn faded and explained in popups and profiles; mobility indicators and the documented simultaneous-presence view ignore them. Undated or open-ended episodes are listed on profiles but not mapped.

6. **Flows** (tab "Flows"): every change of place in the year-by-year positions between two chosen years, under the current filters, drawn as vectors from origin to destination. A move counts only when it certainly happened inside the range (last year at the old place and first year at the new one both inside it). Places are coloured by arrivals minus departures, scaled to the largest surplus in the range, and each vector shades from its origin's colour to its destination's, so routes into "pressure points" turn red. Moves dated only to a span (e.g. automatic-tier birth-to-death) and presumed returns from visits can be switched off.

The **Data & method** tab in the app explains what the dataset cannot establish. Absence from the map is not evidence of absence. Being in the same city at the same time is not evidence of contact. City counts reflect research coverage, not historical importance.

## Known limitations and next steps

- Sources are mostly English Wikipedia plus Wikidata. Episodes flagged in their notes should be corroborated with Treccani (DBI), Grove, museum biographies and archival studies. Treccani DBI excerpts are machine-checked like Wikipedia ones (text-extracted tier); other sources are supported by the model but not yet machine-checked. Treccani text is copyrighted, so its cache is not committed and only short excerpts are published.
- Coverage before 1400 rests on few surviving documents: most medieval artists have a documented location for under half their lives (see `data/reports/phase4-batch1-1000-1400.md`). No women artists before 1375 were found through Wikipedia categories.
- All mapped places now come from the curated gazetteer; the validator rejects gazetteer entries without Wikidata coordinates.
- Next steps (see `data/reports/phase4-summary.md`): a corroboration pass against Treccani DBI and Grove for approximate/disputed episodes; filling the 1375–1425 coverage trough, women before 1500 and regional schools; Phase 5 analytic refinements.

## Licences

- **Code** (`pipeline/`, `web/` except `web/data/`): [MIT](LICENSE).
- **Data** (`data/`, `web/data/`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse and adapt it with credit.
- **Third-party content keeps its own terms.**
  - Text excerpts and short biographies quoted from Wikipedia remain under CC BY-SA 4.0.
  - Wikidata is CC0.
  - The basemap is © Esri and © OpenStreetMap contributors.
  - Portraits are loaded from Wikimedia Commons under their individual licences.

## How to cite

> baiyuxuan96 (2026). *Atlas of Artistic Journeys: Italian artists on the move, 1000–1799*. https://baiyuxuan96.github.io/ita-art-atlas/ (data: CC BY 4.0).
