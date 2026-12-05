# Text extraction, batch 4

Built 2026-12-05 · curation file `pipeline/curation/batch17_text_extraction_4.py` · method as in `pilot-text-extraction.md`

## Selection

**25 automatic-tier artists known only by birth and death**, the next richest in text, spread across periods.

| Period | Artists |
|---|---|
| Medieval | Pacino di Buonaguida, Jacopo di Mino del Pellicciaio |
| Early Renaissance | Belbello da Pavia, Antonio Manetti |
| High Renaissance | Giovanni Maria Falconetto, Defendente Ferrari, Teramo Piaggio |
| Late Renaissance | Vincenzo Campi, Domenico Carpinoni, Simone De Magistris, Francesco Laparelli, Rinaldo Bonanno |
| Baroque | Francesco Maria Richini, Giovanni Battista Carlone, Francesco Cairo, Orazio Marinali, Gian Giacomo Barbelli, Carlo Ceresa, Bernardino Cesari |
| Eighteenth century | Giuseppe Pirovani (Perovani), Enrico Albrici, Giovanni Battista Cipriani, Francesco Maria Preti, Ferdinando Bonsignore, Bernardo De Dominici |

## Results

| | Before | After |
|---|---|---|
| Episodes | ≈50 (birth and death only) | 125 |
| Distinct places | ≤50 | 81 |
| Median share of lifespan covered | ≈0.03 | 0.56 |

**Thinner sources, smaller gains.** This group's texts are poorer than earlier batches': many entries are about works, not movements. Three artists have only one or two episodes:
- Defendente Ferrari: training at Chivasso;
- Teramo Piaggio: Genoa, 1532–1554;
- Carlo Ceresa: his apprenticeship with Daniele Crespi in Milan.

**Richest new itineraries:**
- **Falconetto:** Verona, Trento, Mantua, Padua and a survey trip to Vienna in 1532.
- **Francesco Laparelli:** Cortona, Rome, Civitavecchia and Valletta (the plan of the new city, 1566), dying at Candia in 1570.
- **Giuseppe Pirovani:** Brescia, Rome, then Philadelphia in 1795. Philadelphia is the gazetteer's first place in the Americas outside Peru.

**Validation.** All quotations passed the word-for-word check. 8 new places were added (Chivasso, Crema, Calcinato, Casale Monferrato, Clusone, Civitavecchia, Savona, Philadelphia).

## Recall check

The year-free sentence check found five real omissions, now added:
- Belbello's last years in Venice;
- Bernardino Cesari's frescoes at Monte Cassino;
- Giovanni Battista Carlone's study trip to Rome;
- Francesco Maria Preti's stays with the Corner family in Venice;
- Vasari's account of Falconetto's twelve years in Rome, recorded as *disputed* because Treccani rejects it.

## Judgement calls worth checking

- **Bernardo De Dominici in Malta (1698–1701):** the sources say Malta; it is mapped at Valletta, where Mattia Preti lived.
- **Laparelli in Malta:** he arrived in December 1565, but Valletta did not yet exist, so the episode starts in 1566.
- **Francesco Cairo:** Treccani has him flee Milan for Turin in 1629–30; English Wikipedia has him called to Turin in 1633. The episode follows the 1633 date and quotes both.
- **Rinaldo Bonanno's death:** 1590 (Treccani) or 1600 (Italian Wikipedia).
