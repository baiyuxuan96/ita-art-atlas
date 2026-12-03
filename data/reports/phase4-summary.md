# Phase 4 summary: expansion of the historical dataset (1000–1799)

Completed 2026-12-03. The per-batch reports in this folder give the details; this page compares the six batches.

## Dataset now

| | Pilot | 1000–1400 | 1400–1490 | 1490–1530 | 1530–1600 | 1600–1700 | 1700–1799 | **Total** |
|---|---|---|---|---|---|---|---|---|
| Artists | 44 | 21 | 25 | 25 | 27 | 26 | 27 | **195** |
| Episodes | 353 | 106 | 154 | 150 | 148 | 155 | 150 | **1,216** |
| Women | 5 | 0 | 1 | 1 | 4 | 4 | 3 | **18** |
| Category B (foreign-born) | 6 | 0 | 2 | 1 | 5 | 7 | 4 | **25** |
| Mean documented share of lifespan | 0.65 | 0.34 | 0.51 | 0.35 | 0.62 | 0.65 | 0.65 | |
| Share of episodes confirmed or well documented | 0.70 | 0.39 | 0.61 | 0.61 | 0.71 | 0.80 | 0.82 | |

- **Episodes:** 832 curated, each with a verbatim excerpt checked against a saved article revision, plus 384 Wikidata birth/death episodes. 59 are undated; they appear on artist profiles but are not mapped.
- **Places:** 211 gazetteer places in 22 modern countries, from Lisbon to Beijing. Each carries a timeline of the state it belonged to over the period.
- **Artists by period:** 28 medieval, 33 Early Renaissance, 31 High Renaissance, 33 Late Renaissance and Mannerism, 36 Baroque, 34 eighteenth century.
- **The brief:** every named artist and every named foreign-born example is now in the dataset.

## Evidence quality follows survival of documents

Both the documented share of lifespan and the confidence of episodes rise steadily with time. The medieval batch has the thinnest evidence: on average about a third of each lifespan is located, and only 39% of episodes are confirmed or well documented. The 17th and 18th centuries reach 80% or more confirmed or well documented. Mobility indicators for medieval artists therefore understate their movement, and they should not be compared directly with later periods without taking this into account. The Mobility view shows the coverage figure beside every indicator for this reason.

## Main centres per century

Number of dated presence episodes overlapping each century (births and deaths excluded). These count the dataset, not historical populations.

| Century | Leading places |
|---|---|
| 1200s | Rome 6 · Siena 5 · Pisa 3 · Perugia 2 |
| 1300s | Florence 11 · Siena 8 · Padua 5 · Pisa 4 |
| 1400s | Florence 39 · Rome 29 · Venice 16 · Milan 7 |
| 1500s | Rome 54 · Venice 29 · Florence 26 · Milan 10 |
| 1600s | Rome 51 · Venice 17 · Naples 15 · Florence 10 |
| 1700s | Rome 25 · Venice 23 · London 9 · Madrid 7 |

The broad pattern is recognisable in the literature:
- Tuscan centres dominate the 14th century.
- Florence leads the 15th century.
- Rome dominates the 16th and 17th centuries, with Naples rising in the 17th.
- In the 18th century the balance shifts towards Venice and the foreign courts.

It is still partly a product of selection:
- Each batch favoured well-documented, often Rome-connected careers.
- The 1375–1425 trough noted in batch 5 is a coverage gap, not a decline.

## Methods added during Phase 4

- **Systematic discovery:** `discover_candidates.py` resolves Wikipedia period and occupation categories to Wikidata. I switched to this method because the Wikidata SPARQL service was throttling heavily at the time. Six candidate files list 5,073 candidates in total, so every selection can be audited.
- **Targeted additions:** artists the categories missed were added directly and recorded as such: Catherine of Bologna, Diana Scultori, Velázquez, Elsheimer and Duquesnoy.
- **Italian Wikipedia as a quoted source:** used where the English articles are thin (most medieval artists), and quoted in Italian.
- **Validator safeguards:**
  - every gazetteer place must have coordinates;
  - articles under 1,000 characters are flagged as possible disambiguation pages;
  - every excerpt must still match its saved article revision.
- **Curated overrides:**
  - Wikidata birth or death places that are only a region can be suppressed from the map.
  - Display names can be corrected (for example, Wikidata spells Tibaldi as "Tiballdi").
  - Gazetteer entries can carry a Wikidata ID directly where the English Wikipedia title is ambiguous.
- **Change log:** every rebuild appends to `data/changelog/CHANGELOG.jsonl` and saves a snapshot of the previous build.

## Suggested next steps

1. **Corroboration pass.** About 390 episodes are *approximate*, *disputed* or *inferred*. Check them against the Dizionario Biografico degli Italiani (Treccani DBI IDs are stored for most Italian artists), Grove and museum biographies. The validator would need to support non-Wikipedia excerpts for this, which the data model already allows.
2. **Fill coverage gaps.**
   - The 1375–1425 trough.
   - Women before 1500 (none found through categories).
   - Regional schools: Lombardy, Liguria, Sicily, Friuli.
   - Each batch report lists strong candidates.
3. **Phase 5 analytics refinements.** City-density and centres views already exist. Possible additions: period-normalised mobility comparisons, a network view of documented (not merely co-present) relationships, and an optional historical-borders layer.
