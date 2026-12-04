# Text extraction, batch 3

Built 2026-12-04 · curation file `pipeline/curation/batch16_text_extraction_3.py` · method as in `pilot-text-extraction.md`

## Selection

**25 automatic-tier artists known only by birth and death**, the next richest in text, spread across periods.

| Period | Artists |
|---|---|
| Medieval | Giovanni di Bartolo (goldsmith), Niccolò di Pietro Gerini |
| Early Renaissance | Giovanni Canavesio, Andrea De Litio |
| High Renaissance | Bartolomeo Ghetti, Silvio Cosini, Vincenzo degli Azani |
| Late Renaissance | Prospero Spani (Clemente), Cerano, Girolamo Maggi, Bernardo Bitti, Pompeo Leoni |
| Baroque | Ottavio Amigoni, Antonio Grano, Dionisio Lazzari, Andrea Carrera, Alessandro Tiarini, Sebastiano Bombelli, Cecco Bravo |
| Eighteenth century | Antonio Longo, Carlo Innocenzo Carlone, Ferdinando Sanfelice, Ignazio Marabitti, Giovanni Antonio Cybei, Carlo Lodoli |

## Results

| | Before | After |
|---|---|---|
| Episodes | ≈50 (birth and death only) | 187 |
| Distinct places | ≤50 | 123 |
| Median share of lifespan covered | ≈0.03 | 0.59 |

**Careers that now reach well beyond Italy:**
- **Carlo Innocenzo Carlone:** 15 episodes in 14 places, including Ljubljana, Rome, Passau, Vienna, Linz, Bratislava, Prague, Ludwigsburg, Ansbach, Monza, Asti and the Val d'Intelvi.
- **Bernardo Bitti:** Rome, Seville, Lima, Cusco, Juli and Ayacucho.
- **Girolamo Maggi:** a jurist and engineer who went from Anghiari and Venice to the defence of Nicosia and Famagusta (1570–71).
- **Pompeo Leoni:** Milan, Brussels, Innsbruck, Valladolid and Madrid.

**Validation.** All quotations passed the word-for-word check on the first run.

**New places.** 32 were added, including the first in Cyprus, Peru, Slovenia and Slovakia. "Varena" first resolved to Varėna in Lithuania; Wikidata Q327680 is now pinned.

## Recall check

The year-free sentence check found six real omissions, now added:
- Andrea Carrera's law studies at Catania;
- Carlo Lodoli's years in the Forlì convent;
- Antonio Longo's visit to Naples from Rome;
- Silvio Cosini's work in Milan (Vasari's account, rejected by Treccani);
- Girolamo Maggi's studies at Perugia;
- Maggi's probable visit to Ferrara.

Most of these are undated, so they appear on profiles but not on the map.

## Judgement calls worth checking

- **Bartolomeo Ghetti:** his years as court painter to Francis I (1515–1532) are documented only as "the French court". They are recorded as an excluded candidate, not mapped, so the map shows only his Florentine years.
- **Vincenzo degli Azani's Roman stay:** dated "after 1520" only because he is recorded in Palermo in 1519–20.
- **Andrea De Litio:** the Italian article builds a detailed itinerary partly from attributions; Treccani is far more cautious. His time in Florence (1451–53) is marked *disputed*.
- **Bernardo Bitti's move to Cusco:** 1583 (English Wikipedia) or 1585 (Treccani).
