"""Text extraction, batch 3: 25 automatic-tier artists known only by birth and death.

Same method and rules as batches 14-15. Selection: next thin records with the most text, spread across periods.
Extracted 2026-12-04.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save
from fetch_treccani import url_for as TR

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")

# ---- Medieval / Early Renaissance ---------------------------------------------------------------------------
it, dbi = IT("Giovanni di Bartolo"), TR("giovanni-di-bartolo-da-siena")
save("giovanni-bartoli", [
    E("avignon", 1364, 1385, "workshop", "long_term", "well_documented",
      "Goldsmith to the papal court at Avignon, where he lived almost continuously ('argentario Avinione commorante', 1367): golden roses, reliquaries, coinage (1373), with returns to Siena.",
      "a quella data l'artista aveva già lasciato Siena per la corte papale ad Avignone, città nella quale risiedette quasi continuativamente", src=dbi,
      extra_sources=[S("Nel 1367 è definito nei documenti «argentario Avinione commorante», orafo residente ad Avignone", it)],
      notes="Last Avignon payment recorded in 1385."),
    E("rome", 1368, 1370, "appointment", "long_term", "well_documented",
      "Followed the papal Curia to Rome under Urban V ('Curiam Romanam sequenti', 1368): reliquary busts of Sts Peter and Paul for the Lateran; returned to Avignon with the pope in 1370.",
      "nel 1368 compare invece come «Johanni Bartoli de Senis argentario, Curiam Romanam sequenti», al seguito della Curia romana", src=it,
      extra_sources=[S("Nel 1370 G. fece probabilmente ritorno ad Avignone sempre al seguito di Urbano V", dbi)]),
    E("siena", 1373, 1373, "temporary_visit", "temporary", "well_documented",
      "Back in Siena, where he bought a house in the parish of San Salvatore.",
      "Nel 1373 Giovanni si trovava a Siena, dove acquistò una casa nel territorio della parrocchia di San Salvatore.", src=it),
    E("siena", 1380, 1380, "temporary_visit", "temporary", "well_documented",
      "In Siena for a second marriage contract and work for the cathedral; back in France the same year.",
      "Nel 1380 il nome dell'artista si registra ancora a Siena", src=dbi),
    E("siena", 1404, 1404, "documented_presence", "unknown", "approximate",
      "Last record: commissioned in Siena to make two candlesticks for the cathedral works.",
      "L'ultima notizia documentaria risale al 1404, quando a Siena gli furono commissionati due grandi candelabri per l'Opera del duomo", src=it),
], associations=[A("catania", 1376, "commission", "Reliquary bust of St Agatha for Catania Cathedral (commissioned 1376, taken to Catania 1377).",
                   "nel 1377 il reliquiario fu portato a Catania.", src=it)])

it, dbi = IT("Niccolò di Pietro Gerini"), TR("niccolo-di-pietro-gerini")
save("gerini", [
    E("florence", 1366, 1414, "workshop", "long_term", "well_documented",
      "Florentine painter: with Jacopo di Cione from 1366, in the Medici e Speziali guild 1368, Bigallo façade 1386, Orsanmichele 1408-09; died in Florence before February 1416.",
      "In 1368, Niccolò Dipintore is identified as a member of the Arte dei Medici e Speziali Guild",
      extra_sources=[S("Gerini is recorded as collaborating with Jacopo di Cione on frescoes for the Guild hall of the Judges and Notaries in Florence in 1366."),
                     S("Il G. morì prima del febbraio del 1416", dbi)]),
    E("volterra", 1383, 1383, "professional_activity", "temporary", "well_documented",
      "Fresco of the Annunciation in the Palazzo dei Priori, Volterra, with Jacopo di Cione.",
      "Nel 1383 \"magister Nicolaus\" è documentato insieme con \"magister Iacobus de Florentia\" nel palazzo dei Priori di Volterra", src=dbi),
    E("prato", 1391, 1392, "professional_activity", "temporary", "well_documented",
      "Frescoes in Palazzo Datini and the chapter house of San Francesco, Prato (1390-95 per Italian Wikipedia).",
      "Between 1391 and 1392 he worked in Prato where he frescoed Palazzo Datini"),
    E("prato", 1411, 1411, "professional_activity", "temporary", "well_documented",
      "Back in Prato with his son Bindo to fresco the façade of Palazzo Datini (lost).",
      "essi tornarono a lavorare a Prato, per realizzare gli affreschi, perduti, sulla facciata di palazzo Datini", src=dbi),
])

it, dbi = IT("Giovanni Canavesio"), TR("giovanni-canavesio")
save("canavesio", [
    E("pinerolo", 1450, 1450, "workshop", "long_term", "well_documented",
      "Recorded as a master painter in Pinerolo.", "The earliest document about Canavesio dates to 1450, when he was recorded as a \"master artist\" in the Piedmontese town of Pinerolo."),
    E("albenga", 1472, 1477, "professional_activity", "long_term", "well_documented",
      "In Albenga with his brother Giacomo (10 November 1472); heraldic fresco on the façade of the bishop's palace (1477). By now a priest.",
      "Il suo soggiorno ad Albenga dovette protrarsi a lungo", src=dbi,
      extra_sources=[S("1477, he did a heraldic painting on the facade of Palazzo Vescovile.")]),
    E("taggia", 1482, 1482, "professional_activity", "temporary", "well_documented",
      "Crucifixion in the chapter house of the Dominican convent, Taggia (April 1482).",
      "1482 April, he painted a Crucifixion in the chapter house of Dominican convent in Taggia", location_basis="inferred"),
    E("pigna", 1482, 1482, "professional_activity", "temporary", "well_documented",
      "Passion cycle in fresco at San Bernardo, Pigna (October 1482).",
      "1482 October, he finished his first surviving Passion cycle in fresco at San Bernardo in Pigna.", location_basis="inferred"),
    E("la-brigue", 1491, 1492, "professional_activity", "temporary", "well_documented",
      "Altarpiece (March 1491) and fresco decoration (completed 12 October 1492) of Notre-Dame des Fontaines, La Brigue.",
      "1492 October 12, he did several paintings for this pilgrimage chapel and finished its decoration.", location_basis="inferred"),
], associations=[A("pigna", 1500, "artwork", "St Michael polyptych for the parish church of Pigna.",
                   "1500 January, he finished the polyptych dedicated to St.Michael in the parish church of Pigna.")],
   curator_notes="An itinerant painter-priest in western Liguria and the County of Nice after 1472.")

it, dbi = IT("Andrea De Litio"), TR("andrea-delitio")
save("andrea-de-litio", [
    E("celano", 1440, 1441, "professional_activity", "temporary", "approximate",
      "Moved to nearby Celano and collaborated with the Master of the Beffi Triptych on a fresco cycle.",
      "verso il 1440, si spostò nella vicina Celano", src=it, sq="circa"),
    E("norcia", 1442, 1442, "professional_activity", "temporary", "well_documented",
      "Documented working in Norcia with Bartolomeo di Tommaso, Giambono di Corrado and others (contract of 29 April 1442).",
      "Documents from 1442 have him working in Norcia as Andrea di Giovanni de Leccio"),
    E("atri", 1445, 1450, "workshop", "long_term", "approximate",
      "First stay at Atri, where he lived and kept a workshop from 1445 to 1481 with many absences.",
      "Ad Atri Andrea De Litio dimorò e aprì bottega per un lungo periodo che va dal 1445 al 1481", src=it),
    E("sulmona", 1449, 1450, "professional_activity", "temporary", "approximate",
      "Frescoes in Sulmona, just before going to L'Aquila.", "subito dopo aver ultimato gli affreschi di Sulmona", src=it, date_basis="inferred"),
    E("l-aquila", 1450, 1450, "professional_activity", "temporary", "approximate",
      "Went to L'Aquila for a commission received in 1449.", "nel 1450, subito dopo aver ultimato gli affreschi di Sulmona, si reca nel capoluogo abruzzese", src=it),
    E("florence", 1451, 1453, "uncertain_presence", "long_term", "disputed",
      "Italian Wikipedia places him in Florence by 1451, presumably collaborating with Fra Angelico, Piero della Francesca, Domenico Veneziano and Sassetta.",
      "Entro il 1451 il Nostro è ritornato a Firenze", src=it),
    E("atri", 1453, 1481, "workshop", "long_term", "approximate",
      "Second and third stays at Atri: frescoes of the cathedral choir (completed 1475), with journeys across Abruzzo.",
      "Secondo soggiorno atriano (1453- 1460)", src=it,
      extra_sources=[S("Ad Atri Andrea De Litio dimorò e aprì bottega per un lungo periodo che va dal 1445 al 1481", it)]),
    E("guardiagrele", 1473, 1473, "professional_activity", "temporary", "well_documented",
      "His only signed and dated work, the fresco of St Christopher at Guardiagrele.",
      "Proprio a Guardiagrele esiste l'unica opera firmata e datata (\"Andrea Delitio 1473 fecit hoc opus\")", src=dbi, location_basis="inferred"),
], curator_notes="Treccani is much more cautious than the Italian article, which reconstructs a detailed itinerary partly from attributions.")

# ---- High Renaissance ----------------------------------------------------------------------------------------
it = IT("Bartolomeo Ghetti")
save("ghetti", [
    E("florence", 1516, 1516, "documented_presence", "unknown", "well_documented",
      "Present at a meeting of the Florentine Compagnia di San Jacopo ('La Sgalla'), 1 January 1516.",
      "“Bartholomeus Zenobii Ghetti” was present at a meeting of the Florentine Compagnia di San Jacopo, called “La Sgalla” on 1 January 1516 (modern style)."),
    E("florence", 1525, 1528, "long_term_residence", "long_term", "well_documented",
      "Again in Florence: payments to the Compagnia di San Luca (1525); appointed a procurator in May 1528 before returning to France.",
      "In 1525, though, Ghetti was again in Florence, where he made payments to the Compagnia di San Luca",
      extra_sources=[S("He appointed a procurator in Florence in May 1528, undoubtedly with a view to returning to France")]),
    E("florence", 1533, 1536, "final_residence", "long_term", "well_documented",
      "Returned definitively to Florence between 1532 and 7 December 1533; documented there from 1535 until his death in 1536.",
      "a succession of documents confirm his presence in Florence between 1535 and his death", sq="circa"),
], excluded=[{"place_id": None, "reason": "Court painter and valet de chambre to Francis I (before 1515, 1519, 1521-1532): the documents name the French court, not a place.",
              "sources": [{"url": None, "excerpt": "the painter received payments and salary as court painter and valet de chambre in 1519 and between 1521 and 1532."}]}])

it, dbi = IT("Silvio Cosini"), TR("silvio-cosini")
save("silvio-cosini", [
    E("carrara", 1521, 1521, "documented_presence", "unknown", "well_documented",
      "First secure record: present at Carrara.", "La prima notizia sicura si riferisce ad una sua presenza a Carrara nel 1521", src=dbi),
    E("florence", 1522, 1527, "workshop", "long_term", "well_documented",
      "Strozzi tomb in Santa Maria Novella (1522-26) and ornaments of the tomb of Lorenzo de' Medici in the New Sacristy (March-December 1524).",
      "Tra marzo e dicembre 1524, Cosini qui scolpì i capitelli satirici", src=it, date_basis="inferred"),
    E("pisa", 1528, 1531, "long_term_residence", "long_term", "well_documented",
      "Working for Pisa Cathedral from February 1528 (candelabrum angels, 1528-30); resident in Pisa in May 1530, dividing his time with Florence.",
      "Il 31 maggio 1530, mentre era residente a Pisa", src=dbi,
      extra_sources=[S("Già nel febbraio 1528 il C. risulta attivo anche alle dipendenze della primaziale di Pisa", dbi),
                     S("Come attestano i documenti, in questi anni Cosini si divideva tra Firenze e Pisa, dove aveva preso casa almeno dal 1530.", it)]),
    E("castelnuovo-di-garfagnana", 1529, 1529, "temporary_visit", "temporary", "well_documented",
      "At Castelnuovo di Garfagnana on 19 or 20 October 1529 to take the death mask of Niccolò Capponi.",
      "Il 19 o 20 ott. 1529 il C. era a Castelnuovo di Garfagnana a ritrarre la maschera di Niccolò Capponi", src=dbi),
    E("genoa", 1530, 1532, "professional_activity", "long_term", "well_documented",
      "First Genoese stay: stucco ornaments for Andrea Doria's Villa del Principe.",
      "dopo il suo primo soggiorno genovese (1530-1532)", src=it),
    E("florence", 1532, 1532, "professional_activity", "temporary", "approximate",
      "Briefly back in Florence to assist Giovanni da Udine with the stuccoes of the New Sacristy vault.",
      "Cosini dovette rientrare a Firenze per un breve periodo, per coadiuvare Giovanni da Udine", src=it),
    E("pietrasanta", 1532, 1532, "long_term_residence", "long_term", "well_documented",
      "Took a house at Pietrasanta with his brother Vincenzo (summer 1532).", "Nell'estate del 1532, prende casa a Pietrasanta insieme al fratello Vincenzo", src=it),
    E("venice", 1533, 1533, "professional_activity", "temporary", "well_documented",
      "In Venice, called by Jacopo Sansovino to carve his tomb (lost).",
      "già nel 1533 i due si trovano a Venezia, chiamati da Jacopo Sansovino", src=it),
    E("padua", 1533, 1534, "professional_activity", "temporary", "well_documented",
      "Stuccoes in the Chapel of the Arca at the Santo, Padua, on a monthly salary until mid-June 1534; Pietà for the Monte di Pietà (1534).",
      "Sempre nel 1533 il C. risultava operoso a Padova", src=dbi,
      extra_sources=[S("Per tale lavoro gli veniva assegnato un salario mensile di 54 lire, fino alla metà di giugno del 1534.", dbi)]),
    E("genoa", 1538, 1544, "professional_activity", "long_term", "well_documented",
      "Second Genoese period: ornaments in San Matteo (1538-40), palace of Antonio Doria (1541-44); in Genoa on 26 April 1542.",
      "Nel 1542 il C. era nuovamente a Genova", src=dbi,
      extra_sources=[S("Tra il 1541 e il 1544 era operoso anche nella decorazione del palazzo di Antonio Doria all'Acquasola, sempre a Genova", dbi)]),
    E("milan", None, None, "uncertain_presence", "unknown", "disputed",
      "Vasari says that from Genoa he set off for France, turned back, stopped in Milan and worked in the cathedral, dying there; Treccani rejects the Milan death.",
      "e fermatosi in Milano, lavorò nel duomo", src=dbi),
    E("pietrasanta", 1549, 1549, "documented_presence", "unknown", "well_documented",
      "Last record: the Pietrasanta tax roll of 1549.", "l'ultima notizia dello scultore è infatti nell'estimo di Pietrasanta del 1549", src=dbi),
], curator_notes="Death: Milan, 16 December 1545 (Italian Wikipedia, after Vasari); Treccani calls Vasari's report wrong, since he is recorded at Pietrasanta in 1549.")

it, dbi = IT("Vincenzo degli Azani"), TR("vincenzo-degli-azani")
save("vincenzo-degli-azani", [
    E("palermo", 1519, 1520, "documented_presence", "unknown", "well_documented",
      "Recorded in Palermo in 1519 and 1520.", "È ricordato a Palermo nel 1519, 1520 e dal 1529 al 1557.", src=dbi),
    E("rome", 1521, 1527, "long_term_residence", "long_term", "approximate",
      "A spell in Rome under Raphael's influence, which he left at the Sack of 1527.",
      "Vincenzo left the city in 1527 at the time of its pillage and returned to Sicily", sq="after", date_basis="inferred",
      notes="Start inferred from his Palermo records of 1519-20."),
    E("naples", 1527, 1527, "journey", "temporary", "approximate",
      "Documented in Naples on his way back to Sicily.", "durante il rientro la sua presenza è documentata a Napoli, a Messina e infine a Palermo", src=it),
    E("messina", 1527, 1529, "long_term_residence", "long_term", "disputed",
      "A stay in Messina on the way back from Rome (1527-1529), reported by some sources.",
      "Alcuni parlano di un suo soggiorno messinese al ritorno da Roma (1527-1529).", src=dbi),
    E("palermo", 1529, 1557, "workshop", "long_term", "well_documented",
      "In Palermo from 1529 until his burial on 16 July 1557.", "È ricordato a Palermo nel 1519, 1520 e dal 1529 al 1557.", src=dbi),
])

it, dbi = IT("Girolamo Maggi"), TR("girolamo-maggi")
save("girolamo-maggi", [
    E("pisa", 1546, 1546, "education", "long_term", "approximate",
      "Studied at Perugia, then Pisa, where he took his law degree (1546) and heard Robortello.",
      "A Pisa ottenne il dottorato nel 1546 e due anni dopo ritornò nella sua città natale.", src=it, sq="by"),
    E("perugia", None, None, "education", "long_term", "approximate",
      "Studied first at the University of Perugia, then Pisa (and Bologna).",
      "he went at first to the nearby University of Perugia, then to that of Pisa, and finally to that of Bologna."),
    E("florence", 1548, 1548, "journey", "temporary", "approximate",
      "Sent by his fellow citizens to visit Cosimo I.", "In 1548, he was requested by his fellow citizens to visit Cosimo I de' Medici, Grand Duke of Tuscany."),
    E("anghiari", 1548, 1560, "long_term_residence", "long_term", "well_documented",
      "Back in Anghiari practising law; in charge of its fortification for Cosimo I (1552).",
      "Nel 1552 fu incaricato da Cosimo I di seguire i progetti di fortificazione di Anghiari", src=dbi,
      extra_sources=[S("Negli anni successivi esercitò la professione giuridica nella sua città", dbi)]),
    E("bologna", 1553, 1553, "journey", "temporary", "well_documented",
      "Visit to Bologna (and probably Ferrara).", "è nota una sua visita a Bologna nel 1553", src=dbi),
    E("ferrara", 1553, 1553, "uncertain_presence", "temporary", "approximate",
      "Probably visited Ferrara on the same journey, meeting Giraldi Cinzio.",
      "e probabilmente anche a Ferrara (dove conobbe Giovan Battista Giraldi Cin", src=dbi),
    E("venice", 1560, 1570, "long_term_residence", "long_term", "well_documented",
      "Settled in Venice (1560); military engineer to the Republic around 1570.",
      "Nel 1560 si stabilì a Venezia", src=dbi),
    E("nicosia", 1570, 1570, "professional_activity", "temporary", "well_documented",
      "Landed in Cyprus on 25 May 1570; sent by Bragadin to Nicosia.",
      "Da Marcantonio Bragadin il M. fu mandato a Nicosia", src=dbi),
    E("famagusta", 1570, 1571, "professional_activity", "temporary", "well_documented",
      "Defended besieged Famagusta (from 25 February 1571); captured by the Ottomans in August 1571 and taken to Constantinople as a slave.",
      "dopo la caduta della città fu richiamato a Famagosta, sotto assedio dal 25 febbr. 1571", src=dbi),
])

# ---- Late Renaissance ------------------------------------------------------------------------------------------
it, dbi = IT("Prospero Sogari"), TR("sogari-prospero-detto-il-clemente")
save("prospero-spani", [
    E("reggio-emilia", 1544, 1584, "workshop", "long_term", "well_documented",
      "Sculptor in his native Reggio: cathedral façade from 1544 to his death, many tombs and statues; died there on 25 May 1584.",
      "A partire dal 1544, ma a fasi alterne, e fino alla sua morte, Prospero Clemente si occupò del progetto della facciata", src=it,
      extra_sources=[S("L'artista morì a Reggio il 25 maggio 1584", dbi)]),
    E("parma", 1546, 1546, "professional_activity", "temporary", "well_documented",
      "In Parma with his uncle to install the Prati monument in the cathedral.",
      "Sicuramente intorno al 1546, Prospero si trovava a Parma con lo zio", src=it),
    E("rome", 1550, 1550, "journey", "temporary", "approximate",
      "Went to Rome to perfect his art and saw Michelangelo's works.", "nel 1550 quando decise di andare a Roma", src=it),
    E("ferrara", 1567, 1567, "journey", "temporary", "well_documented",
      "Sent by the Reggio community to Ferrara, Padua and Venice to find a gift for Duke Alfonso II.",
      "l'artista fu inviato, già alla fine del 1567, a Ferrara, Padova e Venezia alla ricerca di un dono per il duca", src=dbi),
    E("padua", 1567, 1567, "journey", "temporary", "well_documented", "Same journey: Padua.",
      "l'artista fu inviato, già alla fine del 1567, a Ferrara, Padova e Venezia alla ricerca di un dono per il duca", src=dbi),
    E("venice", 1567, 1567, "journey", "temporary", "well_documented", "Same journey: Venice.",
      "l'artista fu inviato, già alla fine del 1567, a Ferrara, Padova e Venezia alla ricerca di un dono per il duca", src=dbi),
], associations=[A("mantua", 1549, "commission", "Tomb of Bishop Andreasi in Mantua (contract 17 April 1549).",
                   "Il 17 aprile 1549 Sogari sottoscrisse una convenzione con gli eredi del vescovo Andreasi", src=dbi)])

it, dbi = IT("Il Cerano"), TR("crespi-giovanni-battista-detto-il-cerano")
save("cerano", [
    E("milan", 1591, 1632, "workshop", "long_term", "well_documented",
      "Settled in Milan by 1591 (payment from Renato Borromeo); Quadroni of St Carlo (1602-03, 1610); professor at the Accademia Ambrosiana (1621-23); died there in 1632.",
      "Nel 1591 l'artista si era già stabilito a Milano.", src=it, sq="by",
      extra_sources=[S("On 14 December 1591 a Giovanni Battista Crespi was paid for paintings (untraced) in three rooms of the Palazzo Borromeo, Milan.")]),
    E("rome", 1596, 1596, "journey", "temporary", "approximate",
      "Study journey to Rome with his patron Federico Borromeo, probably visiting Bologna and Florence.",
      "Risale al 1596 il suo viaggio di aggiornamento a Roma, al seguito del suo principale mecenate, Federico Borromeo", src=it),
    E("mantua", 1617, 1617, "uncertain_presence", "temporary", "approximate",
      "In contact with the Gonzaga (1616-18); probably in Mantua in September 1617.",
      "Between 1616 and 1618, the artist was in contact with the Gonzaga family in Mantua, and he was probably there in September 1617."),
], curator_notes="Early frescoes and altarpieces after 1594 at Cerano, Trecate and Mortara are works in small towns south of Novara, not mapped.")

it, dbi = IT("Bernardo Bitti"), TR("bernardo-bitti")
save("bitti", [
    E("rome", 1568, 1573, "education", "long_term", "well_documented",
      "Became a Jesuit and lived at the novitiate of Sant'Andrea al Quirinale, Rome.",
      "At the age of 20, in 1568, Bitti became a Jesuit and relocated to the novitiate of Sant'Andrea al Quirinale, also in Rome, where he stayed until 1573."),
    E("seville", 1573, 1575, "journey", "temporary", "well_documented",
      "Stayed in Seville before sailing from Sanlúcar de Barrameda for Peru.", "dopo un soggiorno a Siviglia, dal 1573", src=dbi),
    E("lima", 1575, 1583, "workshop", "long_term", "well_documented",
      "Arrived in Peru with the Jesuits (1575), the first artist on a Jesuit mission to South America; painted for churches in Lima.",
      "Bitti arrived in Peru in 1575 and started painting for churches first in Lima and from 1583 in Cusco."),
    E("cusco", 1583, 1584, "workshop", "long_term", "well_documented",
      "In Cusco (1583 to end of 1584 per English Wikipedia; from 1585 per Treccani).",
      "In 1583, Bitti moved to Cusco, where he stayed until the end of 1584.",
      extra_sources=[S("Nel 1585 il B. si trasferì a Cuzco", dbi)], notes="Treccani dates the move to Cusco to 1585."),
    E("juli", 1584, 1584, "journey", "temporary", "well_documented",
      "Two-month expedition to Juli on Lake Titicaca, painting for the four Jesuit churches.",
      "Dai documenti risulta a Juli (sulle sponde del lago Titicaca) durante una spedizione di due mesi nel 1584", src=dbi),
    E("cusco", 1595, 1598, "workshop", "long_term", "well_documented",
      "Back in Cusco: eight large canvases for the Jesuit main chapel (1597).",
      "Ritornò a Cuzco tra il 1595 e il 1598", src=it, extra_sources=[S("Nel 1597, nuovamente a Cuzco", dbi)]),
    E("ayacucho", 1605, 1605, "professional_activity", "temporary", "well_documented",
      "At Huamanga (Ayacucho), painting two canvases for the new Jesuit church.", "Nel 1605 era a Huamanga (oggi Ayacucho)", src=dbi),
    E("lima", 1604, 1610, "final_residence", "long_term", "well_documented",
      "Returned to Lima (c. 1600 per Treccani, 1604 per Italian Wikipedia), where he died in 1610.",
      "Ritornò a Lima nel 1604, città dove rimase fino alla sua morte nel 1610.", src=it,
      extra_sources=[S("Verso il 1600 tornò a Lima", dbi)]),
], curator_notes="Italian Wikipedia also lists stays in the Audiencia de Charcas (La Paz, Potosí, Chuquisaca, Arequipa) without dates; not mapped.")

it, dbi = IT("Pompeo Leoni"), TR("pompeo-leoni")
save("pompeo-leoni", [
    E("rome", 1540, 1540, "childhood", "temporary", "well_documented", "In Rome as a child.", "Nel 1540 fu a Roma", src=dbi),
    E("milan", 1542, 1549, "education", "long_term", "well_documented",
      "Joined his father Leone in Milan after 1542 and trained as a sculptor.", "dopo il 1542 raggiunse il padre a Milano", src=dbi, sq="after"),
    E("brussels", 1549, 1549, "journey", "temporary", "well_documented",
      "Taken by his father to Brussels as an assistant.", "nel 1549 lo portò con sé a Bruxelles in qualità di aiuto", src=dbi),
    E("rome", 1551, 1551, "journey", "temporary", "well_documented", "Study trip to Rome.", "Nel 1551, compiuto un viaggio di formazione nell'Urbe", src=dbi),
    E("innsbruck", 1551, 1551, "professional_activity", "temporary", "approximate",
      "Entered Cardinal Granvelle's service and chased a bronze portrait of Charles V at Innsbruck.",
      "per il quale rinettò a Innsbruck un ritratto ovato di Carlo V", src=dbi),
    E("ferrara", 1554, 1556, "uncertain_presence", "temporary", "approximate",
      "Two medals of Ercole II d'Este suggest a stay in Ferrara.",
      "che testimoniano un trascurato passaggio dell'artista per Ferrara", src=dbi),
    E("brussels", 1556, 1556, "journey", "temporary", "well_documented",
      "Brought his father's Habsburg bronze portraits to Brussels.", "Nel 1556 condusse a Bruxelles i ritratti asburgici", src=dbi),
    E("valladolid", 1557, 1560, "appointment", "long_term", "well_documented",
      "Royal sculptor from 1557, first at the court in Valladolid (Mary of Hungary), then in Madrid.",
      "Dal 1557 il L. divenne dunque scultore reale e fu attivo prima alla corte di Valladolid", src=dbi, eq="circa"),
    E("madrid", 1561, 1582, "appointment", "long_term", "well_documented",
      "Royal sculptor to Philip II in Madrid, where he lived mainly and bought a house (Joanna of Austria 1574; El Escorial altar from 1579).",
      "lo scultore continuò tuttavia a risiedere prevalentemente a Madrid", src=dbi, sq="circa"),
    E("milan", 1582, 1589, "professional_activity", "long_term", "approximate",
      "Left Spain on 16 March 1582 to cast the Escorial bronzes in Milan with his father, travelling to Rome, Bologna, Florence and Venice for workmen.",
      "Partito dalla Spagna il 16 marzo 1582", src=dbi,
      extra_sources=[S("Nel 1580 un nuovo contratto stabilì che il L. realizzasse le figure e gli elementi architettonici in bronzo a Milano", dbi)]),
    E("madrid", 1590, 1608, "final_residence", "long_term", "well_documented",
      "Back in Madrid (inherited his father's knighthood 1590); died there on 9 October 1608.",
      "Alla morte, sopraggiunta a Madrid il 9 ott. 1608", src=dbi, sq="circa"),
], curator_notes="Born c. 1530; Treccani doubts he was born in Milan (family from Arezzo).")

# ---- Baroque -------------------------------------------------------------------------------------------------
it, dbi = IT("Ottavio Amigoni"), TR("ottavio-amigoni")
save("ottavio-amigoni", [
    E("genoa", 1632, 1632, "journey", "temporary", "approximate",
      "Before 1632 travelled to Genoa (learning from Bernardo Strozzi) and Bologna.",
      "entro il 1632, per motivi non noti ha già viaggiato a Genova e a Bologna", src=it, sq="before", eq="before"),
    E("bologna", 1632, 1632, "journey", "temporary", "approximate",
      "Same journeys: Bologna (learning from the Carracci school).",
      "entro il 1632, per motivi non noti ha già viaggiato a Genova e a Bologna", src=it, sq="before", eq="before"),
    E("brescia", 1632, 1661, "workshop", "long_term", "well_documented",
      "Painter in Brescia and its territory (altarpiece 1632, Sant'Alberto frescoes 1634, Santa Maria della Carità 1655-56); died there on 28 October 1661.",
      "Lavorò a Brescia e nei dintorni", src=dbi,
      extra_sources=[S("Ottavio Amigoni died on 28 October 1661 in his hometown and was buried in the church of San Giuseppe.")]),
    E("ruis", 1642, 1642, "journey", "temporary", "approximate",
      "Journey to Switzerland: signed and dated altarpiece of the Perdon d'Assisi in San Francesco at Ruis (Surselva).",
      "Nei primi anni '40 del Seicento, sempre per motivi non noti, effettua un viaggio in Svizzera e lascia nella chiesa di San Francesco a Ruis", src=it),
])

it, dbi = IT("Antonio Grano"), TR("antonio-grano")
save("antonio-grano", [
    E("palermo", 1678, 1678, "professional_activity", "temporary", "well_documented",
      "Restored Pietro Novelli's frescoes of the Virtues in the Gesù at Casa Professa, Palermo (July 1678).",
      "La prima documentazione della sua attività risale al luglio del 1678", src=it),
    E("rome", 1679, 1681, "uncertain_presence", "long_term", "approximate",
      "Absent from Palermo records until 1681, probably on a first journey to Rome.",
      "ciò probabilmente in concomitanza con un primo viaggio che il Grano intraprese per Roma", src=it),
    E("palermo", 1681, 1718, "workshop", "long_term", "well_documented",
      "Painter and engraver in Palermo (telone for the cathedral 1682, Noviziato frescoes 1687, Pietà 1708-12); died there on 15 April 1718.",
      "Ritornato in Sicilia, il 31 luglio 1682 stipulò con il procuratore", src=dbi,
      extra_sources=[S("Il G. morì a Palermo il 15 apr. 1718", dbi)], sq="circa"),
    E("monreale", 1692, 1692, "professional_activity", "temporary", "well_documented",
      "Frescoes in the Crucifix chapel of Monreale Cathedral (lost).",
      "nella cattedrale di Monreale affrescò nella cappella del Crocifisso la Battaglia degli angeli contro Lucifero", src=dbi),
    E("alcamo", 1708, 1710, "professional_activity", "temporary", "well_documented",
      "Frescoes of Paradise in the church of Santi Paolo e Bartolomeo, Alcamo.",
      "Alcamo 1708 - 1710, Paradiso, affreschi", src=it, location_basis="inferred"),
])

it, dbi = IT("Dionisio Lazzari"), TR("dionisio-lazzari")
save("dionisio-lazzari", [
    E("naples", 1637, 1689, "workshop", "long_term", "well_documented",
      "Marble-worker and architect in Naples: enrolled in the guild (1637), Girolamini (from 1654), Santa Teresa degli Scalzi altar (1674); died in Naples on 9 August 1689.",
      "nel 1637, ad appena vent'anni, viene iscritto alla corporazione degli scalpellini e marmorari", src=it,
      extra_sources=[S("Il L. morì a Napoli il 9 ag. 1689", dbi)]),
    E("gaeta", 1644, 1649, "professional_activity", "temporary", "approximate",
      "Completed the crypt of Sant'Erasmo in Gaeta Cathedral begun by his father.",
      "Tra il 1644 e il 1649 completa la cripta di Sant'Erasmo del duomo di Gaeta", src=it, location_basis="inferred"),
])

it, dbi = IT("Andrea Carrera"), TR("andrea-carrera")
save("andrea-carrera", [
    E("catania", None, None, "education", "long_term", "approximate",
      "After Jesuit schooling in Trapani, went to Catania to take a doctorate in canon and civil law (undated).",
      "si recò poi a Catania per addottorarsi in diritto canonico e civile", src=dbi),
    E("palermo", 1672, 1677, "final_residence", "long_term", "well_documented",
      "Frescoes of the Sacrament chapel in Palermo Cathedral (1672) and in San Giuseppe dei Teatini; died in Palermo in February 1677.",
      "Sempre per la cattedrale di Palermo eseguì nel 1672 la decorazione a fresco della cappella del Sacramento", src=dbi,
      extra_sources=[S("Morì a Palermo nel febbraio del 1677", dbi)]),
], associations=[A("trapani", 1634, "artwork", "St George and the Dragon, Trapani Cathedral.", "Saint George and the Dragon (1634) canvas, Trapani Cathedral, Trapani.")],
   curator_notes="Born in Trapani (1590); his many altarpieces for Trapani and Alcamo are works, not documented stays.")

it, dbi = IT("Alessandro Tiarini"), TR("alessandro-tiarini")
save("tiarini", [
    E("bologna", 1590, 1597, "education", "long_term", "approximate",
      "Trained in Bologna under Prospero Fontana until his death in 1597.",
      "received his first training in Bologna under her father, Prospero Fontana, until the latter’s death in 1597.", date_basis="inferred", sq="circa"),
    E("florence", 1599, 1606, "workshop", "long_term", "well_documented",
      "Left Bologna after a quarrel; in Florence for about seven years (Accademia del Disegno, 23 February 1599, 'sta col Passignano'); San Marco frescoes.",
      "Tiarini si immatricolò nell'Accademia del disegno di Firenze il 23 febbraio 1599", src=dbi,
      extra_sources=[S("Forced to leave Bologna because of a lawsuit, Tiarini then went to Florence, where he is documented between 1599 and 1606.")]),
    E("pescia", 1602, 1604, "professional_activity", "temporary", "approximate",
      "Commissions in provincial Tuscany, including visits to Pescia.", "including Pescia, which he visited between 1602 and 1604."),
    E("bologna", 1606, 1668, "workshop", "long_term", "well_documented",
      "Back in Bologna around 1606-07, perhaps at Ludovico Carracci's request; on the painters' council (1618); died there on 20 February 1668.",
      "Around 1606–7 Tiarini returned to Bologna, possibly at the request of Ludovico Carracci.", sq="circa",
      extra_sources=[S("He died in Bologna on 8 February 1668, aged 90.")], notes="Death: 8 February (English Wikipedia) or 20 February 1668 (Treccani)."),
    E("reggio-emilia", 1619, 1619, "professional_activity", "temporary", "well_documented",
      "Frescoes of the Ruggeri-Brami chapel in the Basilica della Ghiara, Reggio (paid March-May 1619).",
      "I pagamenti, corrisposti tra il 2 marzo e il 17 maggio 1619, testimoniano un lavoro condotto velocemente e senza ripensamenti.", src=dbi, location_basis="inferred"),
    E("reggio-emilia", 1626, 1626, "professional_activity", "temporary", "approximate",
      "Began the apse of the Ghiara (Coronation of the Virgin), interrupted by illness.",
      "Iniziato nel 1626 con la realizzazione dell'Incoronazione della Vergine nel casino absidale", src=dbi, location_basis="inferred"),
    E("modena", 1626, 1627, "professional_activity", "temporary", "well_documented",
      "In Modena with his pupil Luca Ferrari to paint Prince Francesco's portrait.",
      "Tra la fine del 1626 e l'inizio del 1627 il maestro era a Modena", src=dbi),
    E("parma", 1628, 1628, "professional_activity", "temporary", "well_documented",
      "Frescoed the Sala di Erminia in the Farnese Palazzo del Giardino, Parma (paid 1 December 1628).",
      "Tiarini era ancora a Parma nel 1628", src=dbi),
])

it, dbi = IT("Sebastiano Bombelli"), TR("sebastiano-bombelli")
save("bombelli", [
    E("venice", 1655, 1663, "education", "long_term", "approximate",
      "Moved to Venice before 1660, training by copying Veronese.", "Prima del 1660 si trasferì a Venezia", src=dbi, sq="before"),
    E("bologna", 1663, 1665, "education", "long_term", "well_documented",
      "At Guercino's school in Bologna.", "tra il 1663 e il 1665 fu a Bologna, alla scuola del Guercino", src=dbi),
    E("venice", 1665, 1719, "workshop", "long_term", "well_documented",
      "Back in Venice around 1665 and lived there for life as a celebrated portraitist (in the painters' guild 1687-1700); died there in May 1719.",
      "Rientrato a Venezia verso il 1665, vi dimorò per tutta la vita, salvo qualche viaggio in Italia e all'estero", src=dbi,
      extra_sources=[S("Infirm in the last years of his life, he died in Venice on 4 May 1719.")]),
    E("vienna", 1685, 1685, "journey", "temporary", "approximate",
      "Two journeys to Vienna before 1685 to portray Emperor Leopold's family.",
      "Nel 1685 aveva già compiuto due viaggi a Vienna", src=dbi, sq="before", eq="before"),
], curator_notes="Treccani also mentions earlier calls to the courts of Bavaria, Florence, Mantua and Parma, without dates; not mapped. Death: 4 May (Wikipedia) or 7 May 1719 (Treccani).")

it, dbi = IT("Cecco Bravo"), TR("montelatici-francesco-detto-cecco-bravo")
save("cecco-bravo", [
    E("florence", 1625, 1660, "workshop", "long_term", "well_documented",
      "Florentine career: altarpiece commission 1625, own workshop at Porta Rossa from 1629, Casa Buonarroti (1636), Palazzo Pitti, academician 1637-1659.",
      "Dal 1629 risulta altresì titolare di una bottega presso Porta Rossa", src=dbi,
      extra_sources=[S("On 14 February 1625, Archdeacon Pietro Niccolini, who would become Archbishop of Florence in 1632, commissioned him an altarpiece for the church of San Simeone.")]),
    E("pistoia", 1633, 1633, "professional_activity", "temporary", "approximate",
      "Six lunettes of the life of Blessed Bonaventura Bonaccorsi, Santissima Annunziata, Pistoia.",
      "In 1633, Bravo decorated the church of Santissima Annunziata in Pistoia with six lunettes", location_basis="inferred"),
    E("innsbruck", 1660, 1661, "appointment", "long_term", "well_documented",
      "Court painter to Archduke Ferdinand Charles and Anna de' Medici; moved to Innsbruck on 1 June 1660 and died there in December 1661.",
      "Il 1° giugno 1660 Montelatici si trasferì a Innsbruck presso la corte dell'arciduca Ferdinando Carlo d'Austria", src=dbi,
      extra_sources=[S("Bravo died in Innsbruck on 11 December 1661, aged 60.")]),
])

# ---- Eighteenth century --------------------------------------------------------------------------------------
it, dbi = IT("Antonio Longo"), TR("antonio-longo")
save("antonio-longo", [
    E("trento", 1763, 1766, "education", "long_term", "approximate",
      "Studied moral theology for three years in Trento before his ordination (24 May 1766).",
      "dopo che aveva studiato la morale per tre anni a Trento", src=it, date_basis="inferred"),
    E("varena", 1767, 1775, "long_term_residence", "long_term", "well_documented",
      "Living at Varena in the Val di Fiemme without a post (1767); frescoes there (1770).",
      "Nel 1767 il Longo viveva a Varena", src=it),
    E("moena", 1776, 1778, "appointment", "long_term", "well_documented",
      "Chaplain at Moena, close to the fresco painter Valentino Rovisi.", "il trasferimento del L. a Moena, dove tra il 1776 e il 1778 fu cappellano della locale chiesa", src=dbi),
    E("rome", 1780, 1798, "appointment", "long_term", "well_documented",
      "Moved to Rome in spring 1780 as a chaplain, with a recommendation from the imperial agent; expelled as an Austrian subject by the Roman Republic (1798).",
      "Nella primavera del 1780 il Longo coronò il sogno di trasferirsi a Roma", src=it),
    E("naples", 1780, 1798, "journey", "temporary", "approximate",
      "His light duties in Rome let him visit the city and travel as far as Naples.",
      "gli permisero di visitare la città e di spingersi fino a Napoli", src=it, sq="after", eq="before", date_basis="inferred"),
    E("venice", 1798, 1798, "journey", "temporary", "well_documented",
      "Passed through Venice on his way home (July 1798).", "verso la fine di luglio, passando per Venezia, giunse a Varena", src=dbi),
    E("varena", 1798, 1799, "final_residence", "long_term", "well_documented",
      "Back at Varena, where he continued to paint (died 1820).", "verso la fine di luglio, passando per Venezia, giunse a Varena", src=dbi),
])

it, dbi = IT("Carlo Innocenzo Carloni"), TR("carlo-innocenzo-carloni")
save("carlone", [
    E("ljubljana", 1702, 1703, "education", "temporary", "well_documented",
      "Followed his master Giulio Quaglio to Ljubljana, where Quaglio frescoed the cathedral.",
      "Nel 1702-03 il C. seguì ancora il maestro a Lubiana", src=dbi),
    E("rome", 1706, 1710, "education", "long_term", "approximate",
      "Went to Rome after 1706 to study under Francesco Trevisani.", "Dopo il 1706 il C. si recò a Roma per perfezionare la propria educazione pittorica", src=dbi, sq="after", eq="circa"),
    E("passau", 1714, 1714, "professional_activity", "temporary", "approximate",
      "Fresco painter at the episcopal court of Passau; altarpiece for the Jesuits there (1714).",
      "Qualche anno dopo lavorò come frescante alla corte vescovile di Passavia", src=dbi),
    E("vienna", 1715, 1727, "long_term_residence", "long_term", "well_documented",
      "Settled in Vienna around 1715 at Prince Eugene's call (Lower Belvedere, 1716; palace halls 1721-23).",
      "Nel 1715 circa si stabilì a Vienna chiamato dal principe Eugenio di Savoia", src=dbi, sq="circa"),
    E("linz", 1717, 1717, "professional_activity", "temporary", "well_documented",
      "Fresco of the council hall in the Landhaus, Linz.", "Nel 1717 gli venne affidata la decorazione della sala del Consiglio nel Landhaus di Linz", src=dbi, location_basis="inferred"),
    E("bratislava", 1721, 1721, "professional_activity", "temporary", "well_documented",
      "Frescoes in Bratislava Cathedral.", "Nel 1721 il C. eseguiva gli affreschi del duomo di Bratislava", src=dbi, location_basis="inferred"),
    E("prague", 1727, 1729, "long_term_residence", "long_term", "well_documented",
      "Moved with his family to Prague to decorate Palazzo Clam-Gallas; still there in January 1729.",
      "Nello stesso anno si trasferì con la famiglia a Praga per decorare lo scalone e due sale del palazzo Clam Gallas", src=dbi),
    E("ludwigsburg", 1730, 1733, "professional_activity", "long_term", "well_documented",
      "Frescoes of the palace of Ludwigsburg (signed 1733).", "Nel 1730 il C. fu chiamato di nuovo a Ludwigsburg dove fino al 1733", src=dbi),
    E("ansbach", 1734, 1734, "professional_activity", "temporary", "well_documented",
      "Ceiling of the great hall of the Ansbach Residenz for the Margrave.", "Nel 1734, per incarico del margravio Carlo Guglielmo Federico, affrescò il soffitto del salone del castello della residenza di Ansbach", src=dbi, location_basis="inferred"),
    E("val-d-intelvi", 1737, 1775, "final_residence", "long_term", "well_documented",
      "Returned to Italy (1735-37) to settle in his native Val d'Intelvi, painting churches across Lombardy; died at Scaria on 17 May 1775.",
      "Il C. morì a Scaria il 17 maggio 1775.", src=dbi,
      extra_sources=[S("A partire dal 1735 rientra stabilmente in Lombardia", it)], sq="circa"),
    E("val-d-intelvi", 1775, 1775, "death", "point", "well_documented",
      "Died at Scaria in the Val d'Intelvi on 17 May 1775 (Wikidata also lists Vienna).", "Il C. morì a Scaria il 17 maggio 1775.", src=dbi),
    E("monza", 1738, 1744, "professional_activity", "long_term", "well_documented",
      "Frescoes in Monza Cathedral for some six or seven years.", "Dal 1738 per circa sei-sette anni lavorò nel duomo di Monza", src=dbi),
    E("asti", 1773, 1773, "professional_activity", "temporary", "approximate",
      "Vast decoration of Asti Cathedral, despite his age.", "alla vasta decorazione del duomo di Asti (1773)", src=dbi, location_basis="inferred"),
])

it, dbi = IT("Ferdinando Sanfelice"), TR("ferdinando-sanfelice")
save("sanfelice", [
    E("naples", 1698, 1748, "workshop", "long_term", "well_documented",
      "Introduced to Francesco Solimena in 1698; architect, painter and festival designer in Naples (Palazzo Sanfelice 1724-28); died there on 1 April 1748.",
      "lo introdusse nel 1698 presso Francesco Solimena", src=dbi,
      extra_sources=[S("Morì a Napoli il 1° aprile 1748", dbi)]),
    E("nardo", 1710, 1714, "professional_activity", "temporary", "approximate",
      "Active at Nardò, where his brother Antonio was bishop, from 1710 (cathedral works 1714).",
      "Ferdinando fu attivo presso la città pugliese dal 1710", src=it),
], curator_notes="Many designs for Salerno, Capua and Portici are architectural projects without a documented stay.")

it, dbi = IT("Ignazio Marabitti"), TR("francesco-ignazio-marabitti")
save("marabitti", [
    E("rome", 1740, 1745, "education", "long_term", "well_documented",
      "In Rome from 1740-41, aged twenty, with Filippo Della Valle, until about 1745.",
      "a Roma, dove giunse appena ventenne, tra il 1740 e il 1741, e dove si trattenne fino al 1745 circa", src=dbi, eq="circa"),
    E("palermo", 1745, 1797, "workshop", "long_term", "well_documented",
      "Leading sculptor in Palermo (Fontana del Genio in Villa Giulia, 1778); died there on 10 January 1797.",
      "Il M. morì a Palermo il 10 genn. 1797.", src=dbi, sq="circa",
      extra_sources=[S("Nel 1778 realizzò la Fontana di Villa Giulia", it)]),
], curator_notes="Works for Catania, Syracuse, Monreale and Trapani were made in his Palermo workshop.")

it, dbi = IT("Giovanni Antonio Cybei"), TR("giovanni-antonio-cybei")
save("cybei", [
    E("rome", 1721, 1728, "education", "long_term", "well_documented",
      "Went to Rome aged fifteen to work with Agostino Cornacchini (Charlemagne, St Peter's).",
      "All'età di quindici anni il C. si recò a Roma", src=dbi, sq="circa"),
    E("carrara", 1728, 1750, "workshop", "long_term", "well_documented",
      "Back in Carrara around 1728, working for his uncle Giovanni Baratta and running the workshop from 1742.",
      "Ritornato a Carrara verso il 1728, il C. si mise a lavorare per lo zio Giovanni Baratta.", src=dbi, sq="circa"),
    E("rome", 1750, 1750, "education", "temporary", "approximate",
      "Moved to Rome to study painting with Corrado Giaquinto.", "Nel 1750 si trasferisce a Roma e si dedica all'arte della pittura nello studio di Corrado Giaquinto.", src=it),
    E("carrara", 1769, 1784, "appointment", "long_term", "well_documented",
      "First director of the Accademia di Belle Arti of Carrara (26 September 1769) until his death there on 7 September 1784.",
      "Il 26 settembre del 1769 la duchessa Maria Teresa nominò l'artista primo direttore della nuova Accademia di belle arti di Carrara", src=dbi,
      extra_sources=[S("Il C. morì a Carrara il 7 sett. 1784", dbi)], notes="Back in Carrara from Rome at an undated time in the 1750s."),
    E("pisa", 1770, 1770, "documented_presence", "temporary", "approximate",
      "Met Admiral Orlov in Pisa and made his portrait bust.", "Nel 1770 conosce a Pisa l'ammiraglio Aleksej Orlov", src=it),
], associations=[A("modena", 1774, "artwork", "Equestrian monument of Duke Francesco III d'Este, Modena (destroyed 1796).",
                   "Nel 1774 Cybei completa la sua opera più conosciuta, il monumento equestre del Duca Francesco III d'Este", src=it)])

it, dbi = IT("Carlo Lodoli"), TR("carlo-lodoli")
save("lodoli", [
    E("kotor", 1706, 1709, "education", "long_term", "well_documented",
      "Ran away to Cattaro (Kotor) and entered the Observant Franciscan convent.",
      "Nel 1706 si recò clandestinamente (il padre non approvava la sua scelta) a Cattaro, dove entrò nel convento dei francescani osservanti.", src=dbi),
    E("rome", 1709, 1713, "education", "long_term", "well_documented",
      "Transferred to the Aracoeli in Rome, where he lived three years and became passionate about architecture.",
      "In 1709 he was transferred to the monastery of Santa Maria in Ara Coeli in Rome",
      extra_sources=[S("A Roma, dove visse tre anni", dbi)], notes="Treccani: about 1710."),
    E("forli", None, None, "long_term_residence", "long_term", "approximate",
      "Several years in the Franciscan convent of Forlì (undated; before his Verona years).",
      "diversi anni di permanenza nei conventi di Forlì e Verona", src=it),
    E("verona", 1715, 1720, "appointment", "long_term", "well_documented",
      "Taught science to Veronese noblemen and philosophy to the novices of San Bernardino.",
      "From 1715 to 1720 he lived in Verona"),
    E("venice", 1720, 1761, "appointment", "long_term", "well_documented",
      "Teacher of theology in Venice and the centre of the 'new architecture' circle; commissioner of the Holy Land hospice (1739-51).",
      "In 1720 Lodoli was transferred to Venice to teach theology"),
    E("padua", 1761, 1761, "death", "point", "well_documented",
      "Died in Padua, where he had gone for treatment, on 27 October 1761.",
      "Morì a Padova, dove si era recato per curarsi, il 27 ott. 1761", src=dbi),
])
