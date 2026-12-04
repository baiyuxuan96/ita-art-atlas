# Pilot: text extraction for artists known only by birth and death

Built 2026-12-04 · curation file `pipeline/curation/batch14_pilot_text_extraction.py`

## Why

**1,742 of the 3,105 automatic-tier artists (56%) had only a birth and a death on the map.**
- The automatic tier reads only Wikidata's structured statements. Most artists have no "work location" (P937) statements there.
- Their English and Italian Wikipedia articles and their Treccani biographies were never read, even when those describe whole careers.
- Antonio Ferramolino is a typical case. Wikidata gives only Bergamo (1494) and Mahdia (1550). The articles document Coron, Tunis, Messina, Palermo, Dubrovnik, Malta and more.

**Where the texts are.** Among the 1,742 thin records:
- every one has an English Wikipedia article (median length 2,000 characters);
- 937 have a Treccani *Dizionario Biografico degli Italiani* (DBI) entry linked in Wikidata;
- 563 have an English article of 3,000 characters or more, and 821 an Italian one.

## Method

**Selection.** 22 artists:
- Ferramolino plus 21 others, three or four per period;
- all with a DBI entry;
- a mix of long articles and middle-length ones (3,000–8,000 characters);
- painters, sculptors, architects and engineers.

| Period | Artists |
|---|---|
| Medieval | Giunta Pisano, Coppo di Marcovaldo, Giovanni da Milano |
| Early Renaissance | Liberale da Verona, Tullio Lombardo, Bernardo Rossellino, Giovanni Santi |
| High Renaissance | Antonio Ferramolino, Cesare da Sesto, Morto da Feltre, Cesare Cesariano |
| Late Renaissance | Perino del Vaga, Vincenzo Scamozzi, Filippo Paladini, Leandro Bassano |
| Baroque | Pietro Novelli, Tanzio da Varallo, Paolo de Matteis, Francesco Mochi |
| Eighteenth century | Giovanni Domenico Ferretti, Benedetto Alfieri, Gaspare Diziani |

**Steps.**
1. **Fetch the texts.** The English and Italian Wikipedia articles (revision ids recorded) and the DBI entry (`pipeline/fetch_treccani.py`).
   - Treccani text is copyrighted, so its cache (`data/raw/treccani/`) is git-ignored.
   - The atlas publishes only short excerpts, with a link to the entry.
2. **List candidate sentences.** `pipeline/extract_text_candidates.py` lists sentences that contain a year together with a gazetteer place or a presence verb (English and Italian).
3. **Write episodes from the candidates.** Claude wrote them in this session, under the same rules as the reviewed batches:
   - every episode quotes its source verbatim;
   - commissions, works sent elsewhere and payments are associations, not presence;
   - frescoes and building or fortification work on site count as presence, with the location marked *inferred* when only the work is named;
   - contradictions are kept.
4. **Validate.** `validate.py` now checks Treccani excerpts word for word against the cached entry, as it does for Wikipedia. All 1,205 curated episodes passed with no errors.

**Labelling.** These artists form a new **text-extracted** tier, shown as "Text-extracted · unreviewed" in the filters and on profiles. The quotations are machine-checked, but each reading of a passage (presence, dates, place) has not been individually reviewed by a person.

## Results

| | Before | After |
|---|---|---|
| Episodes (22 artists) | 42 | 175 (133 extracted from text, 42 from Wikidata) |
| Distinct places | 37 | 108 |
| Median share of lifespan covered by documented episodes | 0.03 | 0.59 |
| Associations / excluded candidates | 0 | 14 / 4 |

| Artist | Episodes before → after | Places before → after |
|---|---|---|
| Antonio Ferramolino | 2 → 17 | 2 → 16 |
| Vincenzo Scamozzi | 2 → 12 | 2 → 6 |
| Bernardo Rossellino | 2 → 10 | 2 → 5 |
| Morto da Feltre | 2 → 10 | 2 → 5 |
| Francesco Mochi | 2 → 10 | 2 → 6 |
| Pietro Novelli | 2 → 9 | 2 → 6 |
| Filippo Paladini | 2 → 8 | 2 → 7 |
| Others (15) | 2 → 4–8 each | 1–2 → 1–6 each |

**Treccani is the biggest single gain.**
- It supplies 113 of the 214 excerpts, against 55 from Italian and 46 from English Wikipedia.
- 101 of the 133 text episodes cite it.
- **46 episodes (35%) rest on Treccani alone**, with no Wikipedia support. Examples:
  - Ferramolino's works at Augusta, Trapani, Milazzo, Herceg Novi and Bona;
  - Paladini's 1583 stay near Ferrara, his 1587 deportation and his settling at Mazzarino;
  - Mochi's journeys to Carrara (1603), Padua and Venice (1616), and Montevarchi (1622).

**English Wikipedia alone would have given little for most artists.**
- Tullio Lombardo's English article has no dated places at all.
- Paladini's English article is a 700-character stub.

**Corrections to Wikidata and Wikipedia** come mostly from Treccani's archival detail. For example:
- Morto da Feltre died in Venice in 1526 (Treccani), not at Zara in 1519 (Vasari). Both are kept.
- Leandro Bassano was certainly resident in Venice from 1588, not 1592.
- Paladini went to Malta in 1587, as a convict.

**New gazetteer places:** 21. They include Tunis, Koroni, Herceg Novi, Annaba, Birgu, Prague, Pienza, Feltre, Asti, Novara, Taranto, Carrara, Montevarchi, Imola, Mazzarino, Piana degli Albanesi and five other Sicilian towns. Three are the gazetteer's first places in Tunisia, Montenegro and Algeria.

## What the pilot taught about the method

- **The candidate filter needs care.**
  - My first reading hid every Treccani sentence containing an inline page citation such as "p. 117", because I was filtering out bibliography lines. This hid about ten real episodes, among them Mochi's 1616 study trip, Paladini's Malta and Mazzarino years and Leandro Bassano's 1588 move. A recall check caught them and they are now included.
  - Separately, sentences without a year are not candidates at all. For three artists checked, this missed one more fact (Mochi's study trip, which is dated elsewhere in the text).
  - For a larger round: read Treccani sentences unfiltered except for the final bibliography ("Fonti e Bibl."), and keep a recall check on a sample.
- **Treccani's OCR has errors.** Examples are "dei castello", "ft-a" and "l°", and words broken by sentence splitting. Excerpts must be copied exactly as they appear, which the validator enforces.
- **Judgement calls are the real risk, not quotation.** Every quote passed on the first validation run, but the validator cannot check whether a passage proves presence. The following episodes involved judgement and are worth checking by hand:
  1. Ferramolino, Messina 1536–1546: Treccani says Messina was "probably" his residence; the end year is inferred from the viceroy's departure.
  2. Ferramolino, Catania and Syracuse: dated only to "the 1540s".
  3. Liberale da Verona, Rovato 1481: a fresco contract; where it was signed is unknown.
  4. Tullio Lombardo, Venice 1500–1532: workshop inferred from his role in "the city's major projects".
  5. Paladini, Valletta 1587–1595: the sources say Malta; Valletta is inferred from his works for the Grand Master.
  6. Tanzio da Varallo, Milan 1631–1632: inferred from dated frescoes.
  7. Ferretti, Pistoia 1731–1746: a long, intermittent fresco campaign.
  8. Alfieri, Asti c. 1722–1736: dates inferred from his first works there.
  9. Coppo di Marcovaldo, Florence 1265: house ownership, marked *uncertain presence*.
  10. Morto da Feltre, Rome c. 1492–1494: Vasari's account, doubted by Treccani.

## Recommendation for scaling up

- **Worth doing.** The median lifespan coverage went from 3% to 59%, and Treccani adds a third of the evidence that Wikipedia lacks.
- **Order of work:**
  1. the 937 thin artists with a DBI entry, longest texts first;
  2. then those with an English or Italian article of 3,000+ characters but no DBI entry.

  Artists with short articles and no DBI entry will gain little.
- **Batch size:** about 20–25 artists, as here. That is roughly 40 batches for the 937 with DBI entries.
- **Before each batch is published:** run a recall check on two or three artists, and have a person spot-check a sample of judgement-call episodes like the list above.
