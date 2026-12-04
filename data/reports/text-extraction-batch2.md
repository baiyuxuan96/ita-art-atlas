# Text extraction, batch 2

Built 2026-12-04 · curation file `pipeline/curation/batch15_text_extraction_2.py` · method as in `pilot-text-extraction.md`

## Selection

**25 automatic-tier artists known only by birth and death.** They were chosen in two ways:
- the records with the most available text (English and Italian Wikipedia, Treccani DBI), spread across periods roughly in proportion to where thin records are;
- plus Adamo Chiusole, who has only an English article and no birth or death place in Wikidata.

| Period | Artists |
|---|---|
| Medieval | Bartolo di Fredi, Margaritone d'Arezzo |
| Early Renaissance | Ambrogio Bergognone, Giovanni di Paolo |
| High Renaissance | Marco Palmezzano, Niccolò Tribolo |
| Late Renaissance | Giovanni Angelo Montorsoli, Pierino da Vinci, Bernardo Buontalenti, Tiziano Aspetti, Ventura Salimbeni |
| Baroque | Volterrano, Morazzone, Giacomo Torelli, Daniele Crespi, Andrea Bolgi, Simone Cantarini, Orsola Maddalena Caccia |
| Eighteenth century | Adamo Chiusole, Giacomo Zoboli, Vito D'Anna, Mattia Bortoloni, Gaetano Lapis, Felice Giani, Giovanni Battista Lampi |

## Results

| | Before | After |
|---|---|---|
| Episodes | ≈50 (birth and death only) | 188 |
| Distinct places | ≤50 | 119 |
| Median share of lifespan covered | ≈0.03 | 0.60 |

**Largest gains:**
- Volterrano and Tribolo: 14 episodes each.
- Morazzone: 12 episodes in 10 places (Rome, Varese, Milan, Varallo, Como, Turin, Novara, Mantua, Piacenza).
- Lampi: Salzburg, Verona, Trento, Rovereto, Innsbruck, Klagenfurt, Vienna and St Petersburg.

**Adamo Chiusole** goes from no places to three:
- born at Chiusole (Pomarolo);
- studied in Rome under Batoni during Benedict XIV's pontificate;
- died at Rovereto.

The one English article is all there is, so his years in Siena stay undated.

**Validation and new places.**
- All quotations passed the word-for-word check on the first run.
- 16 new gazetteer places were added. Among them are Pomarolo, Rovereto, Ostia, Civitella del Tronto, Massa, Varese, Monza, Vicoforte, Faenza, Salzburg and Klagenfurt.

## Recall check

**The method has changed since the pilot.** I read every Treccani sentence except the final bibliography, so sentences with inline page citations were no longer hidden.

**A second check looked for misses.** It listed sentences without a year that name a place absent from the artist's episodes. This found two real omissions, which are now added:
- Vito D'Anna's apprenticeship in Rome with Corrado Giaquinto (after 1746);
- Mattia Bortoloni's childhood move to Venice (undated).

The other hits were noise. Examples are the name "Cavalier d'Arpino", museum locations, and events after 1799.

## Judgement calls worth checking

- **Vito D'Anna's apprenticeship (1736–1744):** Wikipedia places it in Acireale; Treccani says his master then lived in Palermo. Recorded as *disputed* at Acireale.
- **Mattia Bortoloni's death:** recorded both in Milan ("died suddenly in his Milan house", in the body of the Italian article) and in Bergamo (the article's lead and Wikidata).
- **Volterrano's death:** Volterra, 6 January 1689 (English Wikipedia) and Florence, 7 January 1690 (Treccani) are both kept.
- **Certosa di Pavia:** mapped at Pavia (Bergognone, Daniele Crespi), and Vicoforte for Bortoloni's dome. The location is marked *inferred*.
- **Chiusole's Roman years:** bounded only by Benedict XIV's pontificate (1740–1758).
