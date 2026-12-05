# Text extraction, batch 5

Built 2026-12-05 · curation file `pipeline/curation/batch18_text_extraction_5.py` · method as in `pilot-text-extraction.md`

## Selection

**25 automatic-tier artists known only by birth and death**, the next richest in text, spread across periods.

| Period | Artists |
|---|---|
| Medieval | Bonino da Campione, Alberto Sotio |
| Early Renaissance | Giovanni Antonio Amadeo, Guido Mazzoni |
| High Renaissance | Cola dell'Amatrice (Nicola Filotesio), Bernardino delle Croci, Andrea Sabatini |
| Late Renaissance | Pomponio Amalteo, Andrea Calamech, Callisto Piazza, Girolamo Mazzola Bedoli, Natale Masuccio |
| Baroque | Bartolomeo Schedoni, Marcantonio Franceschini, Giovan Gioseffo Dal Sole, Pietro Paolini, Andrea Brustolon, Carlo Francesco Nuvolone, Giovanni Battista Quagliata |
| Eighteenth century | Cosimo Morelli, Giacinto Diano, Antonio Gaidon, Mariano Rossi, Antonio Manno, Giuseppe Pistocchi |

## Results

| | Before | After |
|---|---|---|
| Episodes | ≈50 (birth and death only) | 159 |
| Distinct places | ≤50 | 92 |
| Median share of lifespan covered | ≈0.03 | 0.60 |

**Richest new itineraries:**
- **Marcantonio Franceschini:** Bologna, Parma, Piacenza, Modena, Reggio, Genoa (twice) and Rome.
- **Natale Masuccio:** the Jesuit architect's moves between Rome, Messina, Caltanissetta, Palermo, Valletta and Trapani.
- **Giovanni Antonio Amadeo:** Pavia, Bergamo, Cremona, Milan and Lodi.
- **Guido Mazzoni:** Modena, Naples, and the French court at Amboise and Blois.

**Validation and new places.** All quotations passed the word-for-word check. 8 new places were added: Blois, Cava de' Tirreni, Motta di Livenza, San Vito al Tagliamento, Caltanissetta, Macerata, Sciacca and Campione d'Italia. Campione d'Italia's Wikidata item has no English or Italian label, which broke the build until it was added to the gazetteer; the build now also falls back to the Wikidata id for unnamed places.

## Recall check

The year-free sentence check found four real omissions, now added:
- Dal Sole's trip to Macerata to see Solimena's *Dido*;
- Dal Sole's late study visit to Venice;
- Masuccio's arrival at Valletta after being freed from corsairs (1599);
- Andrea Sabatini's Roman apprenticeship with Raphael, De Dominici's account, recorded as *disputed*.

## Judgement calls worth checking

- **Guido Mazzoni with Charles VIII (1495–98):** mapped at Amboise, where the court was centred. The sources say only "the French court".
- **Antonio Manno:** English Wikipedia's move to Rome in 1786 belongs, according to Treccani, to his brother Francesco. Only his Palermo workshop is mapped.
- **Brustolon's return to Belluno:** 1685 (English Wikipedia; Treccani has a contract signed there in 1685) or about 1720 (Italian Wikipedia).
- **Andrea Sabatini's death:** before May 1531 (Treccani) or Gaeta 1545 (Italian Wikipedia).
