"""Text extraction, batch 2: 25 automatic-tier artists known only by birth and death.

Same method and rules as the pilot (batch14_pilot_text_extraction.py): candidate sentences from English and
Italian Wikipedia and the Treccani DBI (unfiltered except for the final bibliography), episodes with verbatim
excerpts, associations kept apart from presence, contradictions kept. Selection: the thin records with the most
text, spread across periods roughly in proportion to where thin records are (Baroque and eighteenth century
first), plus Adamo Chiusole (English article only). Extracted 2026-12-04.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save
from fetch_treccani import url_for as TR

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")

# ---- Medieval / Early Renaissance ----------------------------------------------------------------------------
it, dbi = IT("Bartolo di Fredi"), TR("bartolo-di-fredi")
save("bartolo-di-fredi", [
    E("siena", 1353, 1410, "workshop", "long_term", "well_documented",
      "Opened a workshop in Siena with Andrea Vanni (13 December 1353); in the painters' guild 1355; held civic offices (1372, 1381, 1382, 1401); bought a house in 1376; buried in San Domenico, 1410.",
      "Nel 1353 (13 dicembre) apre una bottega in Siena assieme al pittore Andrea Vanni", src=dbi,
      extra_sources=[S("In 1410 Bartolo was buried in the cloister of the convent of San Domenico in Siena.")]),
    E("san-gimignano", 1356, 1367, "professional_activity", "long_term", "well_documented",
      "Old Testament frescoes in the Collegiata of San Gimignano (from 1356; signed and dated 1367); in San Gimignano again in 1366.",
      "From 1356 he worked in the Collegiata, the principal church of San Gimignano",
      extra_sources=[S("Nel 1366 è di nuovo a San Gimignano", dbi)]),
    E("san-gimignano", 1374, 1375, "professional_activity", "temporary", "approximate",
      "Frescoes of the Life of the Virgin in Sant'Agostino, San Gimignano.",
      "Di nuovo a San Gimignano nella cappella alla destra dell'altare maggiore in Sant'Agostino si trovano affreschi con scene della Vita della Vergine (1374 - 1375)",
      src=it, location_basis="inferred"),
    E("volterra", 1377, 1380, "professional_activity", "long_term", "well_documented",
      "Lived for a long time in Volterra, frescoing the main chapel of the cathedral.",
      "tra il 1377 e il 1380 circa dovette risiedere lungamente a Volterra dove affrescò la cappella maggiore del duomo", src=dbi,
      extra_sources=[S("Dal 1377 al 1380 fu impegnato nella decorazione della cappella maggiore del Duomo di Volterra.", it)]),
])

save("margaritone", [
    E("arezzo", 1262, 1262, "documented_presence", "unknown", "well_documented",
      "His only documentary record: living in Arezzo, a witness in the cloister of San Michele.",
      "The only documentary record of his existence dates from 1262, when he lived in Arezzo.",
      extra_sources=[S("come si desume dal documento del 1262, l'unico in cui viene menzionato", TR("margarito-d-arezzo"))]),
], curator_notes="Works in and around Arezzo (Montelungo Madonna, Santa Margherita altarpiece) and architecture attributed to him in Ancona are not documented stays.")

dbi, it = TR("giovanni-di-paolo"), IT("Giovanni di Paolo")
save("giovanni-di-paolo", [
    E("siena", 1420, 1482, "workshop", "long_term", "well_documented",
      "Mentioned in Sienese documents from 1420; in the painters' guild by 1428 and its rector in 1441; career documented to 1475; died, probably in Siena, before 27 March 1482.",
      "G. è menzionato in diversi documenti a partire dal 1420", src=dbi,
      extra_sources=[S("Per il 1428 egli è documentato nella corporazione dei pittori senesi, di cui fu rettore nel 1441.", dbi),
                     S("Morì prima del 27 marzo 1482 verosimilmente a Siena.", dbi)],
      notes="English Wikipedia dates his will to 29 January 1484 and his death before 27 March of that year."),
], associations=[A("pienza", 1463, "artwork", "Altarpiece for Pienza Cathedral.", "La pala di G. nella cattedrale di Pienza è datata 1463", src=dbi)])

it, dbi = IT("Bergognone"), TR("ambrogio-da-fossano-detto-il-bergognone")
save("bergognone", [
    E("milan", 1481, 1481, "long_term_residence", "long_term", "well_documented",
      "In the Milanese painters' register of 1481, living in the parish of San Galdino, Porta Romana.",
      "Risulta presente nella matricola dei pittori dell'Università di Milano del 1481", src=it),
    E("pavia", 1488, 1494, "professional_activity", "long_term", "well_documented",
      "Principal painter at the Certosa di Pavia (frescoes and nine altarpieces).",
      "Sicuramente attivo, per tali documenti e per date su dipinti, dal 1488 al 1494 alla Certosa di Pavia", src=dbi,
      location_basis="inferred", notes="The Certosa lies a few kilometres north of Pavia; mapped at Pavia."),
    E("milan", 1494, 1495, "professional_activity", "long_term", "well_documented",
      "Back in Milan: frescoes in Santa Maria presso San Satiro (c. 1495).",
      "In 1494, Bergognone returned to Milan.", extra_sources=[S("nel 1495 a Milano", dbi)]),
    E("lodi", 1498, 1500, "professional_activity", "temporary", "well_documented",
      "Frescoes (destroyed) in the apse of the Incoronata, Lodi.", "nel 1498-1500 a Lodi (affreschi distrutti nell'abside dell'Incoronata)", src=dbi,
      extra_sources=[S("In 1497, he began work on paintings for the church of the Incoronata in the neighboring comune of Lodi.")]),
    E("milan", 1512, 1512, "documented_presence", "unknown", "well_documented",
      "His signature appears in a public document of Milan.", "In 1512, his signature appears in a public document of Milan."),
    E("pavia", 1514, 1514, "professional_activity", "temporary", "approximate",
      "Brief return to the Certosa di Pavia: Madonna del Latte in the refectory vault.",
      "un breve ritorno alla Certosa di Pavia (1514)", src=it, location_basis="inferred"),
], associations=[A("bergamo", 1508, "artwork", "Polyptych for Santo Spirito, Bergamo.", "Sono del 1508 il polittico di Santo Spirito a Bergamo", src=dbi)])

# ---- High Renaissance ----------------------------------------------------------------------------------------
it, dbi = IT("Marco Palmezzano"), TR("marco-palmezzano")
save("palmezzano", [
    E("forli", 1484, 1484, "workshop", "long_term", "well_documented",
      "Activity documented from 1484 in Forlì, as Melozzo's principal follower.",
      "La sua attività, documentata già nel 1484", src=dbi, location_basis="inferred"),
    E("rome", 1485, 1491, "uncertain_presence", "unknown", "disputed",
      "The absence of documents until 1492 has suggested that he was with Melozzo at Loreto and in Rome.",
      "La successiva assenza di documenti fino al 1492 ha fatto supporre che in tale lasso di tempo Palmezzano sia stato con Melozzo a Loreto e a Roma", src=dbi),
    E("forli", 1493, 1494, "professional_activity", "temporary", "well_documented",
      "Frescoes of the Feo chapel in San Biagio, Forlì, with Melozzo.",
      "Fra il 1493 e il 1494 fu a Forlì, al fianco di Melozzo da Forlì per la decorazione della Cappella Feo", src=it),
    E("venice", 1495, 1495, "long_term_residence", "long_term", "well_documented",
      "Recorded as resident in Venice, where he may briefly have had a workshop.",
      "He is, however, noted in property records as residing in Venice in 1495.",
      extra_sources=[S("Documentato, come si accennava, al 1495 è il soggiorno, non fugace, dell'artista a Venezia", dbi)]),
    E("forli", 1496, 1539, "workshop", "long_term", "well_documented",
      "Back in Forlì for the rest of his life, with brief trips for commissions in the region; died there by 25 May 1539.",
      "Shortly thereafter, Palmezzano returned to Forlì, where he spent the rest of his long life",
      extra_sources=[S("Morì a Forlì entro il 25 maggio 1539", dbi)], sq="circa"),
    E("matelica", 1501, 1501, "journey", "temporary", "approximate",
      "Went to Matelica to paint an altarpiece of the Madonna with Saints Francis and Catherine.",
      "Nel 1501 si recò a Matelica per realizzare la pala", src=it),
])

it, dbi = IT("Niccolò Tribolo"), TR("pericoli-niccolo-detto-il-tribolo")
save("tribolo", [
    E("venice", 1517, 1517, "journey", "temporary", "approximate",
      "Visited Venice with Benvenuto Cellini before settling back in Florence in 1517.",
      "Visitò Venezia con Benvenuto Cellini", src=it, sq="before", eq="before"),
    E("florence", 1517, 1523, "workshop", "long_term", "well_documented",
      "Working on his own in Florence from 1517 (present at a notarial act in 1521).",
      "From 1517 he had returned from Venice to Florence, working on his own."),
    E("rome", 1523, 1524, "professional_activity", "long_term", "well_documented",
      "First documented in Rome in 1523-24, near the Sansovino circle.",
      "il Tribolo è documentato per la prima volta nella città pontificia tra il 1523 e il 1524", src=dbi),
    E("bologna", 1525, 1527, "professional_activity", "long_term", "well_documented",
      "Moved to Bologna for the marble doorways of San Petronio (from 15 June 1525).",
      "Nel 1525, con il monumento romano ancora in lavorazione, il Tribolo si trasferì a Bologna", src=dbi),
    E("carrara", 1527, 1527, "temporary_visit", "temporary", "well_documented",
      "In Carrara between 7 October and 13 November 1527 to value an altar in the cathedral.",
      "La presenza a Carrara è tuttavia certa solo nel 1527", src=dbi),
    E("pisa", 1527, 1528, "professional_activity", "temporary", "approximate",
      "After Barbazza's death (1527), moved to Pisa to work on the cathedral.",
      "Con la morte di Barbazza nel 1527, motivo per cui si abbandonò il progetto petroniano, Tribolo mosse verso Pisa", src=dbi, eq="circa"),
    E("florence", 1528, 1530, "long_term_residence", "long_term", "approximate",
      "Back in Florence under the restored Republic; during the siege (1529-30) secretly built a model of the city.",
      "Il riscatto repubblicano seguito al sacco di Roma (1527) accompagnò il rientro del Tribolo a Firenze.", src=dbi, date_basis="inferred"),
    E("loreto", 1530, 1533, "professional_activity", "long_term", "well_documented",
      "Called to Loreto by Clement VII for the reliefs of the Santa Casa; stayed with his family until July 1533 (living at Recanati in 1532).",
      "Nel 1530 il Tribolo fu chiamato a Loreto per ordine di Clemente VII", src=dbi,
      extra_sources=[S("Qui egli si trattenne con la famiglia fino al luglio 1533", dbi)]),
    E("recanati", 1532, 1532, "long_term_residence", "long_term", "well_documented",
      "Lived at Recanati with his partners Raffaello da Montelupo and Francesco da Sangallo.",
      "Nel 1532 i tre risiedevano stabilmente a Recanati", src=dbi),
    E("venice", 1535, 1535, "journey", "temporary", "well_documented",
      "Went to Venice with Cellini at Jacopo Sansovino's request.", "Nel 1535, in compagnia di Cellini, si recò a Venezia", src=dbi),
    E("florence", 1536, 1550, "appointment", "long_term", "well_documented",
      "Court artist to Cosimo I in Florence: Charles V's entry (1536), Villa di Castello gardens, ducal engineer (Parte Guelfa 1549); died there in September 1550.",
      "Tornato a Firenze lavorò nel 1536 allo stemma in pietra con due Vittorie per la Fortezza da Basso", src=dbi,
      extra_sources=[S("Morì a Firenze nel settembre 1550", dbi)]),
    E("rome", 1538, 1538, "journey", "temporary", "well_documented",
      "Journey to Rome to study ancient grotesques.", "un viaggio a Roma nel 1538 appositamente pensato per studiare le grotte all'antica", src=dbi),
], curator_notes="A second Bolognese stay (San Petronio, 1530s) is recorded by Vasari but not dated in the sources. Designs for the botanical gardens of Pisa (1544-45) are not mapped.")

# ---- Late Renaissance ----------------------------------------------------------------------------------------
it, dbi = IT("Giovanni Angelo Montorsoli"), TR("angelo-di-michele-detto-il-montorsoli")
save("montorsoli", [
    E("florence", 1521, 1534, "workshop", "long_term", "well_documented",
      "Assistant to Michelangelo at the Medici Chapel and Laurentian Library, San Lorenzo, Florence.",
      "From 1521 to 1534 he was employed as an assistant to Michelangelo Buonarroti at the Medici Chapel"),
    E("rome", 1532, 1533, "professional_activity", "temporary", "well_documented",
      "Called to Rome by Michelangelo for the tomb of Julius II; restored antiquities in the Belvedere for Clement VII.",
      "nel 1532 lo chiamò a Roma per collaborare all'esecuzione della tomba di Giulio II", src=dbi,
      extra_sources=[S("In 1532 he was summoned by Pope Clement VII to the Belvedere courtyard to restore many of the antique sculptures there.")]),
    E("genoa", 1539, 1547, "long_term_residence", "long_term", "well_documented",
      "In Genoa from 1539 to 1547 (tomb of Andrea Doria, San Matteo).",
      "Il soggiorno del Montorsoli a Genova - se si toglie la breve corsa a Napoli, tra il '42 e il '43, per mettere a sesto la tomba sannazzariana - va dal 1539 al 1547.", src=dbi),
    E("naples", 1542, 1543, "temporary_visit", "temporary", "well_documented",
      "Brief trip to Naples to install the Sannazaro tomb.", "la breve corsa a Napoli, tra il '42 e il '43, per mettere a sesto la tomba sannazzariana", src=dbi),
    E("rome", 1547, 1547, "temporary_visit", "temporary", "well_documented",
      "Back in Rome, where he met the envoys of the Messina Senate.", "Nel 1547, ultimati i lavori a Genova, il Montorsoli tornò a Roma", src=dbi),
    E("messina", 1547, 1557, "long_term_residence", "long_term", "well_documented",
      "In Messina from September 1547 for a decade: Fountain of Orion, Fountain of Neptune, San Lorenzo, Lantern tower.",
      "nel settembre dello stesso anno era già in Messina, ove iniziava un fervido decennio di attività (1547-1557)", src=dbi,
      extra_sources=[S("Si stabilì a Messina tra il 1547 e il 1557", it)]),
    E("bologna", 1559, 1561, "professional_activity", "long_term", "well_documented",
      "Back in the Servite order: high altar of Santa Maria dei Servi, Bologna.",
      "dal 1559 al 1561 a Bologna", src=dbi),
    E("florence", 1561, 1563, "final_residence", "long_term", "well_documented",
      "Founder of the Accademia del Disegno (1562-63) at the Santissima Annunziata; died in Florence on 31 August 1563.",
      "Morì a Firenze il 31 ag. 1563.", src=dbi, sq="circa"),
], excluded=[{"place_id": None, "reason": "A brief trip to France in Cardinal de Tournon's retinue is undated and names only the country.",
              "sources": [{"url": TR("angelo-di-michele-detto-il-montorsoli"), "excerpt": "un breve viaggio in Francia al seguito del cardinale Turone"}]}])

it, dbi = IT("Pierino da Vinci"), TR("pier-francesco-di-bartolomeo-detto-pierino-da-vinci")
save("pierino-da-vinci", [
    E("florence", 1534, 1546, "childhood", "long_term", "well_documented",
      "Living in the family house at the Canto alla Briga, Florence (tax of 1534); trained with Bandinelli and Tribolo, working at the Medici villa of Castello.",
      "Nel 1534 suo padre versava la decima per un'abitazione al \"Canto alla Briga\" a Firenze, in cui viveva anche Pierino", src=it),
    E("rome", 1546, 1547, "long_term_residence", "long_term", "well_documented",
      "Second, longer stay in Rome (about a year) under the protection of the banker Francesco Bandini; an earlier brief Roman trip preceded it.",
      "Nel 1546, non ancora diciassettenne, Pierino partì per un secondo e più significativo soggiorno romano", src=it,
      extra_sources=[S("un primo fugace viaggio romano compiuto certamente prima del 1547", dbi)]),
    E("pisa", 1547, 1552, "long_term_residence", "long_term", "well_documented",
      "Returned to Tuscany in 1547 and settled in Pisa with his protector Luca Martini (resident there in September 1552).",
      "Pierino si stabilì dunque a Pisa col suo amico e protettore", src=it,
      extra_sources=[S("Nel corso del 1547 Pierino rientrò in Toscana.", dbi),
                     S("Pierino continuò nel frattempo a vivere a Pisa, dove nel settembre 1552 dettò una procura", dbi)]),
    E("genoa", 1552, 1552, "journey", "temporary", "well_documented",
      "In Genoa with Luca Martini (October-December 1552); fell ill and returned to Pisa by sea the next month.",
      "Nell'ottobre del 1552 si trovava a Genova al seguito di Luca Martini", src=it,
      extra_sources=[S("Pierino, ammalatosi, si trattenne presso il Di Negro, per rientrare a Pisa, via mare da Livorno, il mese seguente.", dbi)]),
])

it, dbi = IT("Bernardo Buontalenti"), TR("bernardo-buontalenti")
save("buontalenti", [
    E("florence", 1547, 1556, "childhood", "long_term", "well_documented",
      "Orphaned in 1547 and taken in at the ducal court in Florence.",
      "rimasto orfano nel 1547, venne accolto presso la corte ducale", src=dbi),
    E("ostia", 1556, 1556, "professional_activity", "temporary", "well_documented",
      "Military engineer for the Duke of Alba at Ostia.",
      "Nel 1556 fuattivo, come ingegnere militare, per il duca d'Alba ad Ostia e a Civitella del Tronto", src=dbi),
    E("civitella-del-tronto", 1556, 1556, "professional_activity", "temporary", "well_documented",
      "Military engineer for the Duke of Alba at Civitella del Tronto.",
      "Nel 1556 fuattivo, come ingegnere militare, per il duca d'Alba ad Ostia e a Civitella del Tronto", src=dbi),
    E("florence", 1557, 1608, "appointment", "long_term", "well_documented",
      "In Florence from 1557 in the service of the Medici; court architect after Vasari's death (1574); died in Florence on 6 June 1608. After the Spanish journey he seems never to have left Tuscany.",
      "Dal 1557 il B. fua Firenze", src=dbi,
      extra_sources=[S("era di nuovo a Firenze e sembra che non abbia oltrepassato più i confini della Toscana", dbi),
                     S("Morì a Firenze il 6 giugno 1608", it)]),
], excluded=[{"place_id": "madrid", "reason": "Journey to Spain with Francesco de' Medici (1562 per English Wikipedia, 1563 per Treccani); the sources name only the country.",
              "sources": [{"url": TR("bernardo-buontalenti"), "excerpt": "nel 1563 si recò in Spagna al seguito di Francesco de' Medici"}]}],
   curator_notes="Fortifications (Portoferraio, Terra del Sole, Livorno) and palaces in Pisa and Siena are designs without a documented stay.")

it, dbi = IT("Tiziano Aspetti"), TR("tiziano-aspetti")
save("aspetti", [
    E("venice", 1577, 1599, "long_term_residence", "long_term", "well_documented",
      "Joined Patriarch Giovanni Grimani's household in Venice (1577) for sixteen years; lived in the parish of Santa Maria Formosa (from 1580).",
      "His family contacts definitely allowed Aspetti to join the household of Giovanni Grimani in Venice in 1577",
      extra_sources=[S("nel 1577 a Venezia Aspetti poté passare al servizio di Giovanni Grimani", it)]),
    E("padua", 1593, 1595, "professional_activity", "temporary", "approximate",
      "Frequent stays in his native Padua while working on the altar of Sant'Antonio in the Santo (commission 6 November 1593).",
      "specie nel periodo 1593-95 cuirisale la sua attività all'altare del Santo", src=dbi),
    E("carrara", 1599, 1599, "long_term_residence", "temporary", "well_documented",
      "Living at Carrara in October 1599.", "Il 30 ott. 1599 lo troviamo in Toscana, con dimora a Carrara", src=dbi),
    E("padua", 1602, 1602, "temporary_visit", "temporary", "well_documented",
      "Briefly in Padua (3 May 1602).", "il 3 maggio 1602 - pare fugacemente - a Padova", src=dbi),
    E("verona", 1602, 1602, "documented_presence", "temporary", "well_documented",
      "Wrote from Verona to the Mantuan court (26 July 1602).",
      "è del 26luglio dello stesso anno la lettera che, da Verona, egli indirizzava alla corte di Mantova", src=dbi),
    E("venice", 1602, 1604, "long_term_residence", "long_term", "well_documented",
      "Back in Venice by 1602 (with his pupil Felice Palma).", "he returned to Venice in or by 1602.", sq="by"),
    E("pisa", 1604, 1606, "final_residence", "long_term", "well_documented",
      "Left Venice for good with Antonio Grimani, nuncio to Tuscany; lived in Camillo Berzighelli's house in Pisa; died there in 1606.",
      "l'A. lasciava Venezia per Pisa, dove fu accolto in casa di Camillo Berziglielli", src=dbi,
      extra_sources=[S("La morte dell'artista si colloca con sicurezza tra il 27 luglio e il 3 nov. 1606", dbi)]),
    E("massa", 1605, 1605, "documented_presence", "temporary", "well_documented",
      "At Massa (13 January 1605), delegating Iacopo Palma in a marble transaction.",
      "a Massa, dove il 13 genn. 1605 delegava Iacopo Palma", src=dbi),
])

it, dbi = IT("Ventura Salimbeni"), TR("salimbeni-alessandro-detto-ventura")
save("salimbeni", [
    E("rome", 1585, 1595, "workshop", "long_term", "well_documented",
      "In Rome, active by 1585 in Giandomenico Angelini's workshop; Vatican Library frescoes under Sixtus V (1588); married there in 1588.",
      "nel 1585 era sicuramente già attivo presso la bottega di Giandomenico Angelini", src=dbi,
      extra_sources=[S("Ventura possibly spent some time in North Italy before going to Rome, where he worked from 1588")], sq="by"),
    E("siena", 1590, 1590, "temporary_visit", "temporary", "well_documented",
      "A transitory stay in Siena to ratify the sale of a house (12 July 1590).",
      "Il 12 luglio 1590 è attestato a Siena per ratificare la vendita di una casa, ma fu una presenza transitoria", src=dbi),
    E("siena", 1595, 1613, "workshop", "long_term", "well_documented",
      "Back in Siena (1595): oratory of the Santissima Trinità (to 1601), Palazzo Pubblico (1597-98), cathedral choir (1608-11); died there in 1613.",
      "Nel 1595 Ventura rientrò a Siena", src=dbi,
      extra_sources=[S("Ventura died on 23 November 1613")]),
    E("assisi", 1600, 1600, "professional_activity", "temporary", "approximate",
      "Frescoes in the chapel of San Massimino, Santa Maria degli Angeli, Assisi.",
      "The frescoes in the vault of the chapel of San Massimino in Santa Maria degli Angeli, Assisi, were also painted around 1600",
      sq="circa", eq="circa", location_basis="inferred"),
    E("florence", 1605, 1608, "professional_activity", "temporary", "well_documented",
      "Lunettes with Bernardino Poccetti in the Chiostro dei Morti of the Santissima Annunziata, Florence.",
      "Nel 1605 lavorò a Firenze insieme a Bernardino Poccetti", src=dbi),
    E("lucca", 1606, 1606, "professional_activity", "temporary", "approximate",
      "Among his frequent stays away from Siena; signed the St Catherine of Alexandria in Lucca.",
      "proprio a Lucca Ventura firmò nel 1606 la Santa Caterina d'Alessandria", src=dbi,
      extra_sources=[S("I soggiorni più frequenti riguardarono, oltre a Firenze, Lucca e Pisa", dbi)]),
    E("pisa", 1607, 1609, "professional_activity", "temporary", "well_documented",
      "Paintings for Pisa Cathedral and San Frediano.", "Fu quindi a Pisa, dove nel 1607 ricevette un pagamento dall'Opera del duomo", src=dbi,
      extra_sources=[S("Tra il 1607 e il 1609 lavora a Pisa", it)]),
    E("genoa", 1610, 1611, "professional_activity", "temporary", "approximate",
      "Worked in Genoa with Agostino Tassi (Baldinucci).", "Salimbeni is recorded in Genoa in 1610–11",
      extra_sources=[S("Secondo Filippo Baldinucci, nel 1610 Salimbeni si recò a Genova", dbi)]),
], curator_notes="Treccani: baptised 26 January 1569 (English Wikipedia gives birth 20 January 1568).")

# ---- Baroque -------------------------------------------------------------------------------------------------
it, dbi = IT("Volterrano"), TR("baldassarre-detto-il-volterrano-franceschini")
save("volterrano", [
    E("florence", 1628, 1629, "education", "long_term", "well_documented",
      "Placed in Matteo Rosselli's workshop in Florence.", "nel 1628 entrasse a bottega da Matteo Rosselli", src=it),
    E("volterra", 1629, 1630, "workshop", "long_term", "approximate",
      "Returned to Volterra because of the plague and painted his first known frescoes there.",
      "Per via della pestilenza, il Franceschini tornò a Volterra un anno dopo", src=it, eq="circa"),
    E("florence", 1631, 1690, "workshop", "long_term", "well_documented",
      "Florentine career: Petraia loggia frescoes for Don Lorenzo de' Medici (1637-46), Santissima Annunziata, Niccolini chapel, cupola of the Annunziata (1680-83).",
      "ai quali lavorò dall'ottobre del 1637 per circa dieci anni", src=dbi, sq="circa",
      extra_sources=[S("Morì a Firenze il 7 genn. 1690", dbi)], notes="Return from Volterra undated; Petraia lies just outside Florence."),
    E("bologna", 1640, 1641, "journey", "temporary", "well_documented",
      "Study journey paid for by Don Lorenzo: Bologna, Ferrara, Venice and Parma (Italian Wikipedia: 1639-1641).",
      "fra il 1640 e il 1641, tra Bologna, Ferrara, Venezia e Parma", src=dbi),
    E("ferrara", 1640, 1641, "journey", "temporary", "well_documented", "Same journey: Ferrara.", "fra il 1640 e il 1641, tra Bologna, Ferrara, Venezia e Parma", src=dbi),
    E("venice", 1640, 1641, "journey", "temporary", "well_documented", "Same journey: Venice.", "fra il 1640 e il 1641, tra Bologna, Ferrara, Venezia e Parma", src=dbi),
    E("parma", 1640, 1641, "journey", "temporary", "well_documented", "Same journey: Parma.", "fra il 1640 e il 1641, tra Bologna, Ferrara, Venezia e Parma", src=dbi),
    E("bologna", 1651, 1651, "journey", "temporary", "well_documented",
      "Study trip to Emilia for Marchese Niccolini (August 1651): Bologna, Modena, Sassuolo and Parma.",
      "nell'agosto 1651 in Emilia (Bologna, Modena, Sassuolo e Parma)", src=it),
    E("modena", 1651, 1651, "journey", "temporary", "well_documented", "Same trip: Modena.", "nell'agosto 1651 in Emilia (Bologna, Modena, Sassuolo e Parma)", src=it),
    E("parma", 1651, 1651, "journey", "temporary", "well_documented", "Same trip: Parma.", "nell'agosto 1651 in Emilia (Bologna, Modena, Sassuolo e Parma)", src=it),
    E("rome", 1653, 1653, "journey", "temporary", "well_documented",
      "In Rome from February to April 1653, painting an Aurora in Palazzo Del Bufalo in return for hospitality.",
      "nel 1653 a Roma, ove il F. soggiornò tra febbraio e aprile", src=dbi),
    E("volterra", 1689, 1689, "death", "point", "disputed",
      "English Wikipedia says he died at Volterra on 6 January 1689; Treccani and Italian Wikipedia say Florence, 7 January 1690 (1689 Florentine style).",
      "Franceschini died of apoplexy at Volterra on 6 January 1689."),
    E("florence", 1690, 1690, "death", "point", "well_documented",
      "Died in Florence on 7 January 1690 and was buried at Santa Maria Novella.", "Morì a Firenze il 7 genn. 1690", src=dbi),
])

it, dbi = IT("Morazzone (pittore)"), TR("mazzucchelli-pier-francesco-detto-il-morazzone")
save("morazzone", [
    E("rome", 1593, 1597, "long_term_residence", "long_term", "well_documented",
      "His family moved to Rome when he was a child; a document of 1593 shows him living in via dei Bergamaschi; left Rome around 1597.",
      "il nome del M. ricorre in un documento del 1593, dal quale si deduce che egli viveva a Roma, nella via dei Bergamaschi", src=dbi, sq="by",
      extra_sources=[S("Around 1597, for reasons that are not clear, Morazzone left Rome, and by 1598 he was in Varese.")], eq="circa"),
    E("varese", 1598, 1601, "workshop", "long_term", "well_documented",
      "Documented in Varese from September 1598 (married at Morazzone in November 1598).",
      "Dal settembre 1598 il M. è documentato a Varese.", src=dbi),
    E("milan", 1602, 1602, "professional_activity", "temporary", "approximate",
      "Worked for Milan Cathedral on the canvases of the life of Carlo Borromeo.",
      "In 1602 he worked in Milan Cathedral"),
    E("varallo", 1605, 1606, "professional_activity", "temporary", "well_documented",
      "First work at the Sacro Monte di Varallo: frescoes of the Ascent to Calvary chapel.",
      "In 1605–6 Morazzone worked for the first time on the Sacro Monte di Varallo"),
    E("como", 1608, 1613, "professional_activity", "long_term", "well_documented",
      "Very active in Como: frescoes in the sacristy of the Mansionari of the cathedral (paid 1611-12), Sant'Agostino (1612).",
      "Tra il 1608 e il 1613 il Morazzone fu molto attivo nella città di Como", src=it),
    E("varallo", 1610, 1616, "professional_activity", "long_term", "well_documented",
      "Chapels of the Ecce Homo and the Condemnation at the Sacro Monte di Varallo (documented 1610-1616).",
      "dove egli è documentato dal 1610 al 1616", src=dbi),
    E("turin", 1618, 1623, "professional_activity", "unknown", "approximate",
      "Series for the Savoy court painted in Turin.", "The series was painted in Turin between 1618 and 1623"),
    E("novara", 1619, 1620, "professional_activity", "temporary", "well_documented",
      "Frescoes of the chapel of the Buona Morte in San Gaudenzio, Novara.",
      "The artist was in Novara towards 1620 to execute the frescoes and the canvas of the Last Judgement"),
    E("mantua", 1623, 1623, "temporary_visit", "temporary", "well_documented",
      "Stay at the court of Duke Ferdinando Gonzaga in Mantua.", "Nel 1623 è ricordato un soggiorno del M. a Mantova presso il duca Ferdinando Gonzaga", src=dbi),
    E("piacenza", 1623, 1626, "professional_activity", "long_term", "well_documented",
      "Called to Piacenza to fresco the cathedral dome; dead by May 1626, when Guercino took over.",
      "Sempre nel 1623 il M. fu chiamato a Piacenza, forse dal vescovo Giovanni Linati, per affrescare la cupola del duomo", src=dbi,
      extra_sources=[S("Nel 1626 fu chiamato a Piacenza", it)], notes="Italian Wikipedia dates the call to 1626. Treccani: whether he died at Piacenza or Morazzone is unknown."),
])

it, dbi = IT("Giacomo Torelli"), TR("giacomo-torelli")
save("giacomo-torelli", [
    E("jesi", 1637, 1637, "professional_activity", "temporary", "approximate",
      "Stage machinery for the intermezzi of the Filarmindo at Jesi.",
      "si occupò delle macchine sceniche e degli ingegni per gli Intermedii da rapresentarsi in musica nel Filarmindo (Jesi, 1637)", src=dbi, location_basis="inferred"),
    E("venice", 1640, 1645, "long_term_residence", "long_term", "well_documented",
      "Settled in Venice by 1640: scenery and machines for the Teatro Novissimo (La finta pazza, 1641) and Santi Giovanni e Paolo (1644).",
      "Nel 1640 Torelli doveva già essersi stabilito a Venezia.", src=dbi,
      extra_sources=[S("His first documented work was in January 1641 for the opening of the Teatro Novissimo in Venice")]),
    E("paris", 1645, 1661, "appointment", "long_term", "well_documented",
      "Sent to the French court in spring 1645; stage designer for Mazarin (Orfeo 1647, Andromède 1650, ballets de cour); his French career ended in 1661.",
      "Nella primavera del 1645 Torelli si trasferì a Parigi.", src=dbi,
      extra_sources=[S("La sua carriera francese terminò nel 1661", it)]),
    E("fano", 1662, 1678, "final_residence", "long_term", "well_documented",
      "Returned home to Fano (1662), held civic offices, designed the Teatro della Fortuna (1677); died there on 17 June 1678.",
      "Rimpatriato nel 1662, grazie alla notorietà raggiunta ricoprì in Fano alcune cariche politiche", src=dbi,
      extra_sources=[S("He died in Fano in 1678.")]),
], curator_notes="Birth: 1 October 1604 (Treccani) or 1 September 1608 (Italian Wikipedia).")

it, dbi = IT("Daniele Crespi"), TR("daniele-crespi")
save("daniele-crespi", [
    E("milan", 1619, 1629, "workshop", "long_term", "well_documented",
      "First recorded in 1619 working with Moncalvo in San Vittore al Corpo, Milan; Milanese works of the 1620s (Supper of St Carlo, 1628).",
      "he is first recorded in 1619 as working with local painter Guglielmo Caccia, called Moncalvo, working on an assignment in a church of San Vittore al Corpo, Milan.", sq="by"),
    E("pavia", 1629, 1630, "professional_activity", "long_term", "well_documented",
      "At the Certosa di Pavia (altarpiece dedicated 1628; choir frescoes signed 1630); left in June 1630.",
      "Tra il 1629 e il 1630, «La sua permanenza alla Certosa di Pavia", src=it,
      extra_sources=[S("In June 1630, Crespi left Pavia to return to his family in Milan, where plague had broken out.")], location_basis="inferred",
      notes="The Italian article reports the anecdote of a flight from Milan after killing a model; treat as legend."),
    E("milan", 1630, 1630, "death", "point", "well_documented",
      "Died of plague in Milan on 19 July 1630.", "Il C. morì di peste a Milano il 19 luglio del 1630.", src=dbi),
], associations=[A("piacenza", 1623, "commission", "Frieze painting for Santa Maria di Campagna, Piacenza (payments 1623, 1626).",
                   "In 1623, Crespi received the first of two payments (the second was in 1626) for painting part of a frieze in Santa Maria di Campagna, Piacenza.")])

it, dbi = IT("Andrea Bolgi"), TR("bolgi-andrea-detto-il-carrarino")
save("andrea-bolgi", [
    E("rome", 1626, 1649, "workshop", "long_term", "well_documented",
      "Moved to Rome in 1626 to join Bernini's workshop (baldacchino, St Helena for St Peter's, 1634-39); the Roman period ends in 1649.",
      "Bolgi si trasferì a Roma nel 1626, ventenne.", src=it,
      extra_sources=[S("E con l'anno 1649 arriviamo alla fine del periodo romano", dbi)]),
    E("naples", 1640, 1642, "professional_activity", "temporary", "well_documented",
      "First stay in Naples to install ten panels of Borromini's Filomarino altar.", "È del 1640-42 un primo soggiorno del B. a Napoli", src=dbi),
    E("naples", 1651, 1656, "final_residence", "long_term", "well_documented",
      "Moved to Naples (not before late 1651), noted for portrait busts; died there of plague in 1656.",
      "Il trasferimento a Napoli non è databile prima della fine del 1651.", src=it,
      extra_sources=[S("Morì a Napoli, di peste, nel 1656.", dbi)], sq="after"),
], curator_notes="His youth was spent between Florence, Carrara, Massa and Livorno with Pietro Tacca; undated.")

it, dbi = IT("Simone Cantarini"), TR("cantarini-simone-detto-il-pesarese")
save("cantarini", [
    E("bologna", 1634, 1639, "education", "long_term", "approximate",
      "Pupil in Guido Reni's studio in Bologna (c. 1630-32 per Treccani, c. 1634 per English Wikipedia, 1635-1639 per Italian Wikipedia).",
      "Presumably around 1634 Cantarini joined Reni's studio", sq="circa",
      extra_sources=[S("il soggiorno quadriennale (1635-1639) bolognese, presso la bottega di Guido Reni", it)],
      notes="Start date disputed: c. 1630-32 (Treccani), c. 1634 (English Wikipedia), 1635 (Italian Wikipedia)."),
    E("pesaro", 1639, 1639, "temporary_visit", "temporary", "well_documented",
      "Back in Pesaro, at least briefly, for his sister's wedding.",
      "il C. tornò a Pesaro, almeno per un breve periodo, in occasione delle nozze di sua sorella, nel 1639", src=dbi),
    E("rome", 1640, 1641, "journey", "temporary", "approximate",
      "Brief trip to Rome to study ancient sculpture and Raphael.", "He made a brief trip to Rome in 1640 or 1641.",
      extra_sources=[S("Intorno al 1641 Cantarini soggiornò a Roma", it)]),
    E("bologna", 1642, 1647, "workshop", "long_term", "well_documented",
      "Returned to Bologna after Reni's death (1642).", "After Reni's death in 1642, Cantarini returned to Bologna.", sq="after"),
    E("mantua", 1647, 1648, "appointment", "temporary", "well_documented",
      "Invited to Mantua by Carlo II Gonzaga-Nevers.", "In 1647, Cantarini was invited to Mantua by Carlo II Gonzaga of Nevers."),
    E("verona", 1648, 1648, "final_residence", "temporary", "well_documented",
      "Fell ill and went to Verona on his doctor's advice; died there on 15 October 1648.",
      "il suo medico gli consigliò di cambiare aria recandosi a Verona, ma vi morì poco dopo, il 15 ott. 1648", src=dbi),
], curator_notes="Undated stays in Venice with Claudio Ridolfi during his training are not mapped.")

it, dbi = IT("Orsola Caccia"), TR("orsola-maddalena-caccia")
save("orsola-caccia", [
    E("bianze", 1620, 1625, "long_term_residence", "long_term", "well_documented",
      "Entered the Ursuline convent at Bianzè around 1620 and stayed until 15 April 1625.",
      "Intorno al 1620 la C. entrò nel convento delle orsoline di Bianzé, dove rimase fino al 15 apr. 1625", src=dbi),
    E("moncalvo", 1625, 1676, "final_residence", "long_term", "well_documented",
      "Moved with her sisters to the new convent founded by her father at Moncalvo, where she painted until her death.",
      "In 1625, Orsola and her sisters moved to the newly founded convent.",
      extra_sources=[S("solo nel 1625 si trasferisce in un nuovo convento di Moncalvo con le tre sorelle per il volere del padre", it)]),
])

# ---- Eighteenth century ---------------------------------------------------------------------------------------
save("adamo-chiusole", [
    E("pomarolo", 1728, 1728, "birth", "point", "well_documented",
      "Born at Chiusole, a hamlet of Pomarolo in the Vallagarina (Trentino).",
      "He was born in Chiusole, a neighborhood of Pomarolo in the Vallagarina", extra_sources=[WD("P569")]),
    E("rome", 1740, 1758, "education", "long_term", "approximate",
      "Studied in Rome under Pompeo Batoni, living in Palazzo Colonna; made Count of the Sacred Palace and Knight of the Golden Spur by Benedict XIV (pope 1740-1758). Earlier studies in Siena are undated.",
      "He studied first in Siena, then in Rome under Pompeo Battoni.", sq="after", eq="before", date_basis="inferred",
      extra_sources=[S("He was named Count of the Holy Palace and Knight of the Order of the Golden Spur by Pope Benedict XIV.")],
      notes="Dates bounded only by Benedict XIV's pontificate; his Componimenti were printed at Siena in 1751."),
    E("rovereto", 1787, 1787, "death", "point", "well_documented",
      "Died in Rovereto.", "He died in Rovereto.", extra_sources=[WD("P570")]),
], curator_notes="Later writings were printed at Rovereto (1778, 1784), Vicenza (1782) and Verona (1785); printing places are not evidence of residence.")

it, dbi = IT("Giacomo Zoboli"), TR("giacomo-filippo-zoboli")
save("zoboli", [
    E("bologna", 1701, 1707, "education", "long_term", "well_documented",
      "Studied in Bologna under Giovan Gioseffo dal Sole.", "he briefly relocated to Bologna where he studied under Giovan Sole from 1701 to 1707."),
    E("modena", 1707, 1712, "professional_activity", "long_term", "well_documented",
      "Frescoes in the Ducal Palace of Modena, under Stringa and then Consetti.",
      "Upon returning to Modena, he worked on the frescoes of Ducal Palace of Modena from 1707 to 1712"),
    E("rome", 1712, 1767, "workshop", "long_term", "well_documented",
      "Moved to Rome (1712 or 1713) and lived there until his death: Palazzo Petroni (1718-35), Palazzo Farnese (1738-60); Virtuosi al Pantheon 1718; died 22 February 1767.",
      "He then moved to Rome in 1712 or 1713, where he resided until his death.", sq="circa",
      extra_sources=[S("Morì il 22 febbraio 1767 a Roma", dbi)], notes="Nicola Pio says he moved to Rome aged 31."),
    E("modena", 1714, 1714, "temporary_visit", "temporary", "well_documented",
      "Returned home to paint an altarpiece for Spilamberto.",
      "già nel 1714 ritornò in patria per dipingere la Madonna col Bambino", src=dbi),
], curator_notes="Altarpieces for Brescia (1732-48), Coimbra (1745) and Madrid (1754) were painted in Rome and sent.")

it, dbi = IT("Vito D'Anna"), TR("vito-d-anna")
save("vito-danna", [
    E("acireale", 1736, 1744, "education", "long_term", "disputed",
      "Apprenticed to Pietro Paolo Vasta (1736-1744); English and Italian Wikipedia place the workshop at Acireale, Treccani says Vasta then lived in Palermo.",
      "He studied in Acireale under Pietro Paolo Vasta from 1736 to 1744",
      extra_sources=[S("che risiedeva allora a Palermo", dbi)]),
    E("rome", 1746, None, "education", "temporary", "approximate",
      "After the birth of his son Alessandro (1746), went to Rome on his father-in-law's advice to train with Corrado Giaquinto.",
      "Dopo la nascita di Alessandro, su consiglio del suocero, si trasferì a Roma per un periodo di apprendistato presso Corrado Giaquinto", src=it,
      sq="after", date_basis="inferred"),
    E("palermo", 1744, 1769, "workshop", "long_term", "well_documented",
      "Fresco painter in Palermo (Santa Caterina, Palazzo Isnello 1760, Santissimo Salvatore 1763-65); 'commorante in Palermo' in 1762; died there on 13 October 1769.",
      "when he returned to Palermo.", extra_sources=[S("Morì a Palermo il 13 ott. 1769", dbi)],
      notes="Italian Wikipedia dates the return to Palermo 1751; an undated stay in Rome after 1744 is reported by older writers (Treccani)."),
])

it, dbi = IT("Mattia Bortoloni"), TR("mattia-bortoloni")
save("bortoloni", [
    E("venice", None, None, "childhood", "long_term", "approximate",
      "His family moved to Venice when he was a child, keeping ties with the Polesine.",
      "Quando ancora Mattia era un bambino la famiglia, pur mantenendo i rapporti con il territorio d'origine, si trasferì a Venezia.", src=it),
    E("piombino-dese", 1716, 1717, "professional_activity", "temporary", "well_documented",
      "Frescoed Palladio's Villa Cornaro at Piombino Dese for Andrea Corner (from December 1716 to summer 1717); married there.",
      "Nel dicembre del 1716, appena ventenne, Andrea Corner gli commissionò l'incarico di decorare la palladiana villa Cornaro", src=it,
      extra_sources=[S("Nell'estate del 1717, dopo la fine dell'esteso lavoro, Bortoloni sposò Vittoria Vettorelli, in una non identificata chiesa di Piombino.", it)]),
    E("ferrara", 1735, 1738, "professional_activity", "long_term", "well_documented",
      "Active in Ferrara, the only Venetian painter there in those years (cathedral altarpiece 1735, oratory of Santi Cosma e Damiano 1738).",
      "Tra il 1735 ed il 1738 fu attivo a Ferrara", src=it),
    E("monza", 1741, 1741, "professional_activity", "temporary", "well_documented",
      "Frescoes of the Corpus Domini chapel in Monza Cathedral.", "Nel 1741, infatti, il B. è documentato a Monza", src=dbi),
    E("milan", 1742, 1745, "professional_activity", "long_term", "approximate",
      "Active in Milan (San Barnaba 1742, San Vittore al Corpo 1745).", "A Milano fu attivo anche nei temi sacri", src=it),
    E("vicoforte", 1746, 1748, "professional_activity", "long_term", "well_documented",
      "Frescoed the immense oval dome of the sanctuary of Vicoforte near Mondovì.", "Il B. vi lavorò dal 1746 al '48", src=dbi, location_basis="inferred"),
    E("bergamo", 1749, 1750, "professional_activity", "temporary", "well_documented",
      "Began the frescoes of Santi Bartolomeo e Stefano, Bergamo.",
      "Soltanto nel 1749 tornò a lavorare nei territori della Serenissima iniziando gli affreschi della chiesa dei Santi Bartolomeo e Stefano a Bergamo.", src=it),
    E("milan", 1750, 1750, "death", "point", "approximate",
      "Wrote from Milan on 13 March 1750; died suddenly in his Milan house in summer 1750 (the Italian article's lead gives Bergamo).",
      "Bortoloni era morto improvvisamente nella sua casa milanese nell'estate del 1750", src=it,
      extra_sources=[S("Il 13 marzo 1750 il B. scriveva da Milano", dbi)]),
    E("bergamo", 1750, 1750, "death", "point", "disputed",
      "The lead of the Italian article (and Wikidata) gives Bergamo as his place of death.",
      "Mattia Bortoloni (San Bellino e battezzato a Canda (Italia), 31 marzo 1696 – Bergamo, 1750)", src=it),
])

it, dbi = IT("Gaetano Lapis"), TR("gaetano-lapis")
save("gaetano-lapis", [
    E("rome", None, None, "education", "long_term", "approximate",
      "Moved to Rome young; brief apprenticeship with Cristoforo Creo, then in Sebastiano Conca's workshop (perhaps met at Cagli in 1720).",
      "He moved to Rome at a young age and, after a brief apprenticeship with Cristoforo Creo, entered the workshop of Sebastiano Conca"),
    E("siena", 1732, 1733, "professional_activity", "temporary", "approximate",
      "Fresco of the Battle of Ponte a Valiano in the Palazzo Pubblico, Siena.",
      "Siena Palazzo Pubblico,The Battle of Ponte a Valiano, (1732-33)", location_basis="inferred"),
    E("rome", 1754, 1773, "final_residence", "long_term", "well_documented",
      "After years of frequent moves between Rome and Cagli, settled permanently in Rome (1754); worked for the Borghese from 1766; died there by April 1773.",
      "si è concordi nel datare il suo definitivo trasferimento nella capitale pontificia al 1754", src=dbi,
      extra_sources=[S("By 1754, he was living permanently in Rome."), S("Morì a Roma entro l'aprile del 1773", dbi)]),
], associations=[A("jesi", 1743, "artwork", "Martyrdom of St Lawrence for Jesi Cathedral (1743-44).",
                   "Tra il 1743 e il 1744 si collocano due importanti dipinti per la città di Jesi", src=dbi)])

it, dbi = IT("Felice Giani"), TR("felice-giani")
save("felice-giani", [
    E("bologna", 1778, 1780, "education", "long_term", "well_documented",
      "Training in Bologna with Ubaldo Gandolfi and Domenico Pedrini; prize at the Accademia Clementina.",
      "il suo arrivo nel 1778 a Bologna", src=dbi),
    E("rome", 1780, 1786, "education", "long_term", "well_documented",
      "Moved to Rome (1780), lodged by the Doria Pamphili; Accademia di San Luca and studios of Batoni and Unterberger.",
      "nel 1780, lasciò Bologna per Roma", src=dbi),
    E("faenza", 1786, 1787, "professional_activity", "temporary", "well_documented",
      "Decorated the Galleria dei Cento Pacifici in Faenza (finished January 1787).",
      "In 1786, Giani moved to Faenza"),
    E("rome", 1787, 1794, "long_term_residence", "long_term", "well_documented",
      "Back in Rome, where he lived until 1794 (Palazzo Altieri, 1789).",
      "Nel 1787 il G. risulta essere di nuovo a Roma, dove risiedette fino al 1794.", src=dbi),
    E("bologna", 1789, 1789, "journey", "temporary", "well_documented",
      "Went to Bologna on his election to the Accademia Clementina.", "Nel 1789, anno in cui si recò a Bologna perché eletto accademico della Clementina", src=dbi),
    E("naples", 1794, 1794, "journey", "temporary", "approximate",
      "Study journey to Naples, Herculaneum and Pompeii after his second Roman period.",
      "Giani completò la sua formazione con un viaggio a Napoli, Ercolano e Pompei", src=it, date_basis="inferred", sq="circa", eq="circa"),
    E("faenza", 1794, 1799, "workshop", "long_term", "well_documented",
      "Returned to Faenza (1794), where he founded an academy (Palazzo Laderchi).", "Il G. promosse una nuova accademia a Faenza, ove rientrò nel 1794.", src=dbi),
    E("jesi", 1796, 1798, "professional_activity", "temporary", "well_documented",
      "Vault of the Teatro della Concordia (1796) and palace decorations in Jesi.",
      "Nel 1796 il G. si recò a Jesi per decorare la volta del teatro della Concordia", src=dbi),
    E("perugia", 1797, 1797, "professional_activity", "temporary", "approximate",
      "Decorated Palazzo Piazza in Perugia.", "Nel 1797 eseguì la decorazione di palazzo Piazza a Perugia.", src=dbi, location_basis="inferred"),
], curator_notes="Born at San Sebastiano Curone (1758). His later career (Paris 1803, Milan, Faenza until 1823) falls outside the atlas's range.")

it, dbi = IT("Giovanni Battista Lampi"), TR("giovanni-battista-lampi")
save("lampi", [
    E("salzburg", 1768, 1768, "education", "long_term", "well_documented",
      "Sent to Salzburg to train with his cousin Pietro Antonio Lorenzoni.", "nel 1768 il L. venne inviato a perfezionarsi a Salisburgo", src=dbi),
    E("verona", 1772, 1772, "education", "temporary", "approximate",
      "In Verona, in contact with Cignaroli's pupils and a pupil of Francesco Lorenzi.", "per poi spostarsi nel 1772 a Verona", src=it),
    E("trento", 1772, 1778, "workshop", "long_term", "well_documented",
      "Portraitist in Trento: first documented portraits (1772); daughter baptised there in September 1773.",
      "Le prime opere documentate sono i ritratti di Giuseppe Bassetti e della moglie Antonia del Monte, eseguiti a Trento nel 1772", src=dbi,
      extra_sources=[S("In 1773 he went to Trento, where he learned to become a portraitist in canvases and miniatures.")]),
    E("rovereto", 1779, 1779, "professional_activity", "temporary", "well_documented",
      "Stayed in Rovereto painting portraits of the Festi and Lodron families.", "Nel 1779 il pittore soggiornò a Rovereto", src=dbi),
    E("innsbruck", 1779, 1783, "long_term_residence", "long_term", "well_documented",
      "Moved to Innsbruck at the end of 1779; portrait of Archduchess Maria Elisabeth (1781).",
      "Alla fine del 1779 il L. si trasferì a Innsbruck", src=dbi),
    E("klagenfurt", 1782, 1782, "appointment", "temporary", "approximate",
      "Called to Klagenfurt by Archduchess Maria Anna; his son Francesco was born there on 22 January 1782.",
      "Fu così chiamato a Klagenfurt dall'arciduchessa Maria Anna d'Asburgo-Lorena", src=it,
      extra_sources=[S("Francesco, nato a Klagenfurt il 22 genn. 1782", dbi)]),
    E("vienna", 1783, 1791, "appointment", "long_term", "well_documented",
      "Arrived in Vienna with his family (1783); member (1785) and professor (1786) of the Academy.",
      "La vera meta del L. era tuttavia Vienna, dove giunse con la famiglia nel 1783.", src=dbi),
    E("saint-petersburg", 1792, 1797, "appointment", "long_term", "well_documented",
      "Portraitist at Catherine II's court in St Petersburg (arrived 20 January 1792; 1791 per English Wikipedia).",
      "Partì quindi alla volta di San Pietroburgo, dove giunse il 20 genn. 1792.", src=dbi,
      extra_sources=[S("In 1791, he moved to Saint Petersburg where the Empress gave him a hereditary knighthood.")]),
    E("vienna", 1797, 1799, "long_term_residence", "long_term", "well_documented",
      "Returned to Vienna (1797); honorary citizen in 1799; died there in 1830.",
      "He returned to Vienna in 1797 and became its honorary citizen in 1799."),
])
