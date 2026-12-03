# Promotion batch 2 (best-documented artists, all periods): coverage and data-quality report

Built 2026-12-03 · curation file `pipeline/curation/batch12_promotion2_documented.py`

## How the artists were selected

The reviewed tier was spread evenly across periods, with 31 to 48 artists in each. The artist population is not: the automatic pool held 1,083 Baroque and 833 eighteenth-century artists, but only 112 medieval ones. To move the reviewed tier towards a representative sample, this batch took the best-documented automatic-tier artists in each period, ranked by sitelinks, weighted towards the later periods and balanced by region:

| Period | Picked | Artists |
|---|---|---|
| Medieval | 1 | Bernardo Daddi |
| Early Renaissance | 3 | Antonio del Pollaiuolo, Carlo Crivelli, Giuliano da Sangallo |
| High Renaissance | 3 | Beccafumi, Sanmicheli, Antonio da Sangallo the Younger |
| Late Renaissance | 5 | Alessandro Allori, Domenico Fontana, Carlo Maderno, Palma il Giovane, Pirro Ligorio |
| Baroque | 9 | Albani, Longhena, Carlo Dolci, Manfredi, Fetti, Castiglione (Grechetto), Magnasco, Valentin de Boulogne, Justus Sustermans |
| Eighteenth century | 6 | Pittoni, Appiani, Piermarini, Sebastiano Conca, Francesco de Mura, Antonio Rinaldi |

**Regions covered:** Florence, Siena, Venice, Verona, Rome, Bologna, Genoa, Milan, Naples and Sicily.

**Foreign-born (category B):**
- Domenico Fontana and Carlo Maderno, both born in Swiss bailiwicks that are now Ticino.
- Valentin de Boulogne, born in France.
- Justus Sustermans, born in Antwerp.

All 27 were promoted from the automatic tier. Their Wikidata-only records are replaced, matched by Wikidata ID.

## What was added

| | |
|---|---|
| Artists | 27 (reviewed tier now 247; automatic tier 3,132) |
| Episodes | 134 |
| Evidence excerpts in curated episodes | 119: 72 from English Wikipedia, 33 from Italian Wikipedia, 14 Wikidata statements; all verified word for word |
| Confidence | 17 confirmed · 81 well documented · 30 approximate · 6 disputed |
| Associations (not mapped) | 3: Giuliano da Sangallo's Poggio a Caiano villa, Longhena's Chioggia Cathedral, Piermarini's University of Pavia |
| New gazetteer places | 11, including Innsbruck, Oranienbaum (today Lomonosov, near St Petersburg), Chioggia, Caglio, Melide, Capolago, Coulommiers |

The reviewed tier by period now has: Early Renaissance 51 · Baroque 45 · eighteenth century 40 · medieval 39 · Late Renaissance 38 · High Renaissance 34.

**Notable careers added**
- **Antonio Rinaldi:** Palermo, then St Petersburg and Oranienbaum (1751–1784), then Rome. About 2,700 km from his birthplace, the second-longest distance in the reviewed tier.
- **Sustermans:** Antwerp, Paris and Mantua, then about sixty years as court painter in Florence, with trips to Vienna, Rome and Parma.
- **Carlo Crivelli:** Venice, then Zadar (documented as a citizen in 1463–1465), then the Marche.
- **Sanmicheli:** two decades in Orvieto, then Verona and the Venetian fortifications as far as Zadar.
- **Albani:** a fully itemised career across Bologna, Rome, Viterbo, Mantua and Florence, all from one dated sentence in the English article.

## Judgement calls

- **Designs are not presence.** Architects' designs are mapped only where the source puts the architect on site. Longhena's Chioggia Cathedral and Piermarini's Pavia work are associations. Sanmicheli's Venetian palace of 1541 is mapped with location *inferred*.
- **Some start years are not given in the sources:**
  - Domenico Fontana's move to Naples after his dismissal (placed c. 1592).
  - Ligorio's Ferrara post.
  - Maderno's arrival in Rome ("from the years of Gregory XIII", placed c. 1576).
  - Valentin de Boulogne's arrival in Rome, recorded only as "before the end of 1613" (marked "by 1613").

  These are marked as dates *inferred*.
- **"May have" stays unmapped.** Pittoni's possible 1720 journey to France is described only as "may have", so it is not mapped. The article stresses that he "was unwilling to leave Venice and travelled little".

## Conflicts kept, not resolved

- Fetti's move to Mantua: 1613 (English Wikipedia) or 1614 (Italian Wikipedia).
- Grechetto's move to Rome: 1634 or 1632.
- Conca's move to Rome: 1706 or 1707.
- Magnasco's Florentine years: 1703–1710 (Italian Wikipedia), versus 1703–09 or 1709–11 (English Wikipedia).
- Beccafumi's Roman stay: 1509 or c. 1510.
- Rinaldi in 1751: in St Petersburg by June 1751, but both articles also mention a 1751 trip to England.
- Bernardo Daddi's birthplace: Borgo San Lorenzo or Florence.

## Fix made during the batch

Wikipedia has no article titled "Lomonosov, Saint Petersburg", which stopped the other new places from being geocoded. The gazetteer now uses "Lomonosov, Russia". The validator's coordinate check caught the four places left without coordinates before anything was built.

## Next candidates

These are the next best-documented automatic-tier artists, by period:
- **Baroque:** Cristofano Allori, Giuseppe Cesari, Sassoferrato, Carlo Cignani, Benedetto Luti, Lorenzo Lippi, Pietro Bernini, Andrea Sacchi.
- **Late Renaissance:** Ammannati, Buontalenti, Daniele da Volterra, Giacomo della Porta, Taddeo Zuccari, Paris Bordone, Lomazzo.
- **Earlier periods:** Cosimo Rosselli, Lorenzo di Credi, Baldovinetti, Francesco Francia, Ercole de' Roberti, Domenico Veneziano.
- **Foreign-born:** Carlo Fontana, Paul Bril.
