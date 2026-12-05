# Text extraction, batch 6

Built 2026-12-05 · curation file `pipeline/curation/batch19_text_extraction_6.py` · method as in `pilot-text-extraction.md`

## Selection

**25 automatic-tier artists known only by birth and death**, the next richest in text, spread across periods.

| Period | Artists |
|---|---|
| Medieval | Giottino, Giovanni di Agostino |
| Early Renaissance | Biagio Rossetti, Fra Carnevale |
| High Renaissance | Giovanni Agostino da Lodi, Macrino d'Alba, Santi Buglioni |
| Late Renaissance | Simone Peterzano, Giovan Battista Cavagna, Costantino de' Servi, Prospero Fontana, Camillo Camilliani |
| Baroque | Giacomo Colombo, Domenico Guidobono, Giovanni Battista Merano, Arcangela Paladini, Marcello Provenzale, Andrea Celesti, Giovanni Francesco Guerrieri |
| Eighteenth century | Gaetano Ghidetti, Antonio Cavallucci, Mario Gioffredo, Bernardino Ludovisi, Tommaso Temanza, Biagio Bellotti |

## Results

| | Before | After |
|---|---|---|
| Episodes | ≈50 (birth and death only) | 163 |
| Distinct places | ≤50 | 56 |
| Median share of lifespan covered | ≈0.03 | 0.62 |

**Richest new itineraries:**
- **Costantino de' Servi:** Vienna, Prague (twice), Rome, Innsbruck, Florence, Parma, Mantua, Bologna, Lyon, Paris, Trento, Modena, London and The Hague.
- **Prospero Fontana:** Bologna, Rimini, Ravenna, Rome (twice), Fontainebleau, Florence, Parma and Città di Castello.
- **Camillo Camilliani:** the coastal-tower survey of Sicily, through Palermo, Messina, Syracuse, Catania and Milazzo.
- **Biagio Rossetti:** Ferrara, with missions to Argenta, Venice, Milan, Florence, the camp before Pisa and Mantua.
- **Giovanni Battista Merano:** alternating between Genoa, Parma and Piacenza.

**Validation and new places.** All quotations passed the word-for-word check. 7 new places were added: Grosseto, Argenta, Città di Castello, Fossombrone, Velletri, Paestum and Busto Arsizio. Argenta's title first resolved to an item without coordinates, so its QID is pinned (Q95090).

## Recall check

The year-free sentence check found two real omissions, now added:
- de' Servi's return from Germany and Austria in 1606 through Trento, Mantua and Modena;
- Guerrieri's brief return to his native Sassoferrato (c. 1614).

## Judgement calls worth checking

- **Arcangela Paladini's birth:** Treccani gives Pistoia, 29 September 1596; Wikidata has 1599, the baptism year of a younger sister. The 1596 childhood episode is kept and the validator's warning stands.
- **Costantino de' Servi:** his Treccani id in Wikidata is malformed, so only Wikipedia was read. The 1609 mission to Persia (Italian Wikipedia doubts it took place) is excluded; Saxony (1572) and Spain (1578) name only regions or countries and are not mapped. The Hague stands for his service with Maurice of Nassau in "Holland" (1615).
- **Simone Peterzano in Rome:** an older hypothesis placed a journey in 1585–90; Treccani finds no documentary support. Recorded as *disputed*, undated.
- **Domenico Guidobono's departure from Turin:** 1724 (Treccani) or 1726 (Italian Wikipedia); the Genoa episode starts in 1726.
- **Andrea Celesti's move to Brescia:** 1688 (Italian Wikipedia) or about 1685 (English Wikipedia).
- **Macrino d'Alba in Rome (c. 1490):** only "It is believed", recorded as *uncertain presence*.
- **Works sent elsewhere** are not presence: Giacomo Colombo's statues for the south and Madrid, Bernardino Ludovisi's sculpture for Lisbon and St Petersburg, Macrino's altarpieces, Gioffredo's Caserta project.
