# Promotion batch 1 (artists active c. 1375–1425): coverage and data-quality report

Built 2026-12-03 · curation file `pipeline/curation/batch11_promotion1_1375_1425.py`

## Purpose

This batch fills the coverage trough identified in Phase 4. Before it, the reviewed tier documented only 3 artists in 1375–1399 and 1 in 1400–1424 (per 25-year interval, births and deaths excluded). The selection aims at a representative sample of the period. It does not target any particular group.

## How the artists were selected

- **Candidates:** the 76 automatic-tier artists whose floruit falls in 1370–1430, ranked by sitelinks (a proxy for available documentation).
- **Balance:** 25 were chosen to balance regions and disciplines.
  - Florence and Tuscany: 8
  - Siena: 4
  - Venice and the Veneto: 5
  - Lombardy and Piedmont: 3
  - Bologna: 2
  - Umbria: 1
  - Abruzzo and Naples: 2
  - Disciplines: painters, sculptors, architects, illuminators and a goldsmith.
- **Direct additions:** Jacopo della Quercia and Gherardo Starnina were missed by the original category scans, so they were added directly.
- **Promotion:** the 23 who were already in the automatic tier were promoted. Their automatic records are dropped by Wikidata ID, and the change log records the swap.

## What was added

| | |
|---|---|
| Artists | 25 (reviewed tier now 220; automatic tier 3,159) |
| Episodes | 115 |
| Evidence excerpts in curated episodes | 92: 54 from Italian Wikipedia, 34 from English Wikipedia, 4 Wikidata statements; all verified word for word |
| Confidence | 8 confirmed · 48 well documented · 49 approximate · 9 disputed · 1 inferred |
| Associations (not mapped) | 12. Examples: Sassetta's Sansepolcro polyptych, "produced by a Sienese artist in Siena, and shipped"; Jacobello del Fiore's polyptych sent to Pesaro; Taddeo di Bartolo's Montepulciano triptych; Starnina's attributed paintings in Toledo |
| Excluded | 1: Squarcione's "perhaps" journey to Greece, which names no place |
| New gazetteer places | 14, including Valencia, Geneva, Sant'Antonio di Ranverso, Gubbio, Guardiagrele, Lanciano, Teramo |

**Coverage of the trough (reviewed artists with a documented location):**

| Interval | Before | After |
|---|---|---|
| 1375–1399 | 3 | 18 |
| 1400–1424 | 1 | 31 |

**Movements this period now shows:**
- Masolino in Hungary (1425–27)
- Starnina at the Aragonese court in Valencia (c. 1380)
- Jacopo della Quercia between Lucca, Ferrara, Siena and Bologna
- Niccolò Lamberti's move from Florence to Venice (1415)
- Michelino da Besozzo between Pavia, Venice and Milan
- Giacomo Jaquerio in Geneva
- Antonio Baboccio from the Milan Cathedral site to Naples (1407)

## Judgement calls

- **Stated as possibilities, so kept as uncertain:**
  - Masolino as Ghiberti's assistant (1403–07) is marked *inferred*.
  - Giambono's Bologna years exist only if he is identical with Zanino di Pietro, so they are kept as *disputed* uncertain presence.
- **Regions or countries mapped to a city, with a note:**
  - Masolino's "Hungary" is placed at Buda.
  - Starnina's Spanish stay is placed at Valencia (Italian Wikipedia). The English article says only that he "is also said to have moved to Spain".
- **Masolino's Roman work** for Martin V is not dated in the source. It is placed after the Hungarian stay, c. 1428–31, with dates marked *inferred*.
- **Nicola da Guardiagrele:** residence in Guardiagrele is inferred from his birth and death there and from a career of commissions for nearby churches. His Lanciano and Teramo episodes are explicit ("chiamato a Lanciano", "a Teramo è chiamato"). His Abruzzese ostensories and crosses were movable works and are not mapped.

## Conflicts kept, not resolved

- **Niccolò Lamberti's death:** c. 1425 (Italian Wikipedia) or 1451 (English Wikipedia, Wikidata).
- **Taddeo di Bartolo in 1393:** documented in Genoa (Italian Wikipedia) versus travelling to San Gimignano (English Wikipedia).
- **Pierpaolo dalle Masegne:** documented at Udine in 1368, but Wikidata gives a birth year of c. 1360 and English Wikipedia a floruit of 1383–1403.
- **Jacopo della Quercia's birthplace:** Vasari's Quercegrossa (Wikidata, English Wikipedia) versus Siena (Italian Wikipedia).
- **Masolino's birthplace:** Panicale is a tradition, because the Panicale archive was lost.
- **Birth and death dates:** Antonio Baboccio's birth is 1351 or c. 1368 and his death 1421, c. 1423 or c. 1435; Nanni di Banco's birth is c. 1374 or 1380/1390.

## Pipeline adjustments

- **Stub articles:** the short-article check now warns about stub articles instead of failing them. Starnina, Pierpaolo dalle Masegne, Giovannino de' Grassi and Antonio di Vincenzo have English articles under 1,000 characters; Italian Wikipedia was used for them.
- **Disambiguation check:** it now requires the disambiguation pattern ("may refer to:" on a short page). The Bronzino article had triggered a false positive, because his nickname "may refer to his relatively dark skin".

## Coverage limitations

- **Thinly documented careers:** Stefano da Verona, Giovannino de' Grassi and Lorenzo Monaco have well-known works, but the cited texts document very few dated locations for them.
- **Remaining automatic-tier candidates for this window**, for a later pass: Giovanni di Paolo, Andrea di Bartolo, Paolo di Giovanni Fei, Bicci di Lorenzo, Lorenzo di Bicci, Giovanni dal Ponte, Parri Spinelli, Martino di Bartolomeo, Niccolò di Pietro Gerini, Jacopo di Paolo, Antonio Alberti, Bartolino da Novara.
