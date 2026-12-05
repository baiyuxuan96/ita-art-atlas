"""Text extraction, batch 4: 25 automatic-tier artists known only by birth and death.

Same method and rules as batches 14-16. Extracted 2026-12-05.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save
from fetch_treccani import url_for as TR

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")

# ---- Medieval / Early Renaissance ----------------------------------------------------------------------------
it, dbi = IT("Pacino di Buonaguida"), TR("pacino-di-buonaguida")
save("pacino", [
    E("florence", 1303, 1330, "workshop", "long_term", "well_documented",
      "Painter and illuminator in Florence: a notarial act of 20 February 1303 ends his partnership with Tambo di Serraglio; enrolled in the Arte dei Medici e Speziali in 1330.",
      "l’atto notarile del 20 febbraio 1303, che concludeva il rapporto professionale", src=dbi,
      extra_sources=[S("Pacino è documentato per l'ultima volta nel 1330, quando si iscrive alla Arte dei Medici e Speziali di Firenze.", it)]),
], curator_notes="Only two archival documents survive; his illuminated manuscripts (to the 1340s) are attributions, not dated stays.")

it, dbi = IT("Jacopo di Mino del Pellicciaio"), TR("jacopo-di-mino-del-pellicciaio")
save("jacopo-di-mino", [
    E("pisa", 1342, 1342, "professional_activity", "temporary", "approximate",
      "Frescoes in San Francesco, Pisa, cited by Vasari (1342).", "Vicini agli affreschi pisani del 1342", src=dbi, location_basis="inferred"),
    E("siena", 1344, 1389, "workshop", "long_term", "well_documented",
      "Sienese painter: married in Siena (1344, 1366); in the painters' guild (1355, 1389); three times president of the Council (1361, 1377, 1379); frescoes in the cathedral with Bartolo di Fredi (1367-68); paid for a design for the Baptistery façade (1382).",
      "fu chiamato a presiedere alle riunioni del Consiglio per tre volte, nel 1361, 1377 e 1379", src=dbi,
      extra_sources=[S("In 1382 he received payments for work on the facade of the Baptistery of Siena Cathedral.")]),
], curator_notes="Place and date of death unknown (dead by 1396). Works for Perugia and Montepulciano are not documented stays.")

it, dbi = IT("Belbello da Pavia"), TR("luchino-belbello")
save("belbello", [
    E("mantua", 1448, 1450, "professional_activity", "long_term", "well_documented",
      "Moved to Mantua to illuminate a missal for Gianlucido Gonzaga (from 1448); forced to leave in 1450 for moral misconduct.",
      "Later in life, Belbello moved to Mantua, where he painted a Missal for Gianlucido Gonzaga (of the noble Gonzaga family) beginning in 1448.",
      extra_sources=[S("He was forced to leave Mantua because of moral misdemeanor in 1450 and returned to Pavia.")]),
    E("pavia", 1450, 1450, "long_term_residence", "long_term", "approximate",
      "Returned to Pavia.", "He was forced to leave Mantua because of moral misdemeanor in 1450 and returned to Pavia."),
    E("milan", 1462, 1462, "uncertain_presence", "temporary", "approximate",
      "A letter of 1462 suggests a short spell working for the Duchess of Milan; in March 1462 he offered to go to Mantua without pay to finish the missal.",
      "In 1462 Belbello seems to have been working for the Duchess of Milan for a short stint, as evident by a letter dated 1462."),
    E("venice", 1462, 1470, "final_residence", "long_term", "approximate",
      "After failing to win back the Mantuan missal, moved to Venice, where he lived until his death (c. 1470).",
      "The following year, after an unsuccessful attempt at appealing the Marchioness's decision, Belbello moved to Venice where he lived until his death.",
      eq="circa"),
], curator_notes="Manuscripts for the Visconti, the Este Bible (1434) and the Certosa di Pavia (1431) are works, not documented stays.")

it, dbi = IT("Antonio Manetti"), TR("antonio-manetti")
save("antonio-manetti", [
    E("florence", 1441, 1497, "long_term_residence", "long_term", "well_documented",
      "Florentine humanist, copyist and architect (copies from 1441; on the cathedral façade commission 1491; Council of the Hundred 1491, 1494); buried in the Carmine on 26 May 1497.",
      "Il M. morì a Firenze e fu sepolto nella chiesa del Carmine il 26 maggio 1497.", src=dbi,
      extra_sources=[S("Un documento del gennaio 1491 dell'Archivio dell'Opera del duomo di Firenze lo qualifica fra i membri di una commissione per la facciata come \"civis et architectus\"", dbi)]),
    E("rimini", 1454, 1454, "uncertain_presence", "temporary", "disputed",
      "A letter to Matteo de' Pasti (probably 1454) implies that a 'Manetto' giving an opinion on the dome of the Tempio Malatestiano was in Rimini; the identification is uncertain.",
      "vuole che l'opinione del \"Manetto\" per la cupola del tempio malatestiano fosse espressa da chi si trovasse là", src=dbi),
    E("colle-di-val-d-elsa", 1485, None, "appointment", "temporary", "approximate",
      "After serving as Gonfaloniere di Giustizia in Florence (1485), was podestà of Colle di Val d'Elsa.",
      "In 1485 he was Gonfaloniere di Giustizia, and after that he served as Podestà of Colle di Val d'Elsa.", sq="after", date_basis="inferred"),
])

# ---- High Renaissance ----------------------------------------------------------------------------------------
it, dbi = IT("Giovanni Maria Falconetto"), TR("giovanni-maria-falconetto")
save("falconetto", [
    E("verona", 1497, 1521, "workshop", "long_term", "well_documented",
      "Painter in Verona: frescoes dated 1500 and 1503 in the cathedral; asked in 1502 to open a studio in his house at the Beverara; in the tax rolls 1515-18; still documented there in 1521.",
      "nel 1502 presentò una supplica al Comune per poter restaurare la propria casa alla Beverara ed aprirvi uno studio per la sua attività", src=dbi,
      extra_sources=[S("nel 1517 e 1518 l'artista era certamente a Verona, dove si trovava anche nel 1521", dbi)], sq="circa"),
    E("rome", None, None, "uncertain_presence", "long_term", "disputed",
      "Vasari reports a first Roman stay of twelve years, working in Rome and its countryside; Treccani judges that the documents allow only a short stay, probably before 1500.",
      "sempre secondo il Vasari, ad un primo soggiorno a Roma, il primo di una lunga serie, durato ben 12 a", src=dbi),
    E("trento", 1507, 1508, "professional_activity", "temporary", "well_documented",
      "Painted the organ shutters of Trento Cathedral with his brother Tommaso, his first documented work outside Verona.",
      "Nel 1507-1508 è invece, per la prima volta, documentato fuori Verona: a Trento", src=dbi),
    E("trento", 1514, 1514, "professional_activity", "temporary", "well_documented",
      "Back in Trento to restore an altarpiece.", "A Trento compare nuovamente nel 1514", src=dbi),
    E("mantua", 1520, 1520, "professional_activity", "temporary", "approximate",
      "Frescoes of the Sala dello Zodiaco in Palazzo di Bagno (now Palazzo d'Arco), Mantua, for a Gonzaga.",
      "Frescoes securely attributed to Falconetto decorate the Sala dello Zodiaco in the Palazzo di Bagno, now within Palazzo d'Arco, Mantua, probably executed c. 1520",
      sq="circa", eq="circa", location_basis="inferred"),
    E("padua", 1524, 1535, "final_residence", "long_term", "well_documented",
      "Settled in Padua (between 1521 and 1524) in Alvise Cornaro's house: loggia and Odeon (1524), city gates (1528, 1530); died there at the turn of 1534-35.",
      "Dopo quest'ultima data (e certo prima del 1524) inizia il soggiorno padovano del F. che durerà, quasi ininterrotto, fino alla morte.", src=dbi, sq="by",
      extra_sources=[S("He died in Padua in 1535.")]),
    E("verona", 1529, 1529, "temporary_visit", "temporary", "well_documented",
      "Briefly back in Verona, registered in that year's census.", "nel 1529 il F. era di nuovo, momentaneamente, a Verona", src=dbi),
    E("vienna", 1532, 1532, "journey", "temporary", "well_documented",
      "Journey to Vienna to survey its fortifications.", "in quell'anno il F. fece un viaggio a Vienna per visitare e rilevare le fortificazioni di quella città", src=dbi),
], curator_notes="Vasari's long stay in Rome is doubted by Treccani (it can only have been short, probably before 1500); not mapped.")

it, dbi = IT("Defendente Ferrari"), TR("defendente-ferrari")
save("defendente-ferrari", [
    E("chivasso", 1502, None, "education", "long_term", "approximate",
      "Trained in the workshop of Giovanni Martino Spanzotti after Spanzotti settled in Chivasso (1502).",
      "Si formò nella bottega di Giovanni Martino Spanzotti dopo il suo insediamento in Chivasso nel 1502", src=it, sq="after", location_basis="inferred"),
], curator_notes="A prolific painter of altarpieces for Piedmontese churches (Turin, Ivrea, Avigliana, Ranverso); no stays are documented beyond his training.")

it, dbi = IT("Teramo Piaggio"), TR("teramo-piaggio")
save("teramo-piaggio", [
    E("genoa", 1532, 1554, "workshop", "long_term", "well_documented",
      "Painter in Genoa in partnership with Antonio Semino (by 1532), then on his own; festival decorations for the Republic (1548-49) and a banner for the palace guard (1550).",
      "documentato a Genova e in Liguria dal 1532 al 1554", src=dbi),
], associations=[A("savona", 1533, "artwork", "Adoration of the Shepherds for a church in Savona, with Semino.",
                   "Il 15 ottobre 1533 fu riconosciuto ai due pittori, indicati nell’atto come «socii» (Alizeri, 1874, p. 349), un pagamento collegato alla realizzazione dell’Adorazione dei pastori", src=dbi)])

# ---- Late Renaissance ----------------------------------------------------------------------------------------
it, dbi = IT("Vincenzo Campi"), TR("vincenzo-campi")
save("vincenzo-campi", [
    E("cremona", 1563, 1591, "workshop", "long_term", "well_documented",
      "Painter in Cremona: portraits of the Archdukes Rudolf and Ernest during their stop there (21 October 1563); frescoes in the cathedral choir (1573); decorated his house for Cardinal Sfondrati's election (1583); died there on 3 October 1591.",
      "La prima notizia del C. si riferisce ai ritratti dei principi (allora fanciulli) Rodolfo ed Ernesto d'Austria che sostarono a Cremona il 21 ott. 1563.", src=dbi,
      extra_sources=[S("Il C. morì a Cremona il 3 ott. 1591", dbi)]),
    E("milan", 1564, 1564, "documented_presence", "temporary", "well_documented",
      "In Milan among the artists judged fit to paint the cathedral organ shutters.", "Nell'ottobre del 1564 il C. è documentato a Milano", src=dbi),
    E("milan", 1588, 1588, "professional_activity", "temporary", "well_documented",
      "His last enterprise: frescoes of the two vaults of San Paolo Converso, Milan, signed and dated 1588.",
      "L'ultima impresa del C. è la decorazione ad affresco della chiesa di S. Paolo in Milano (1588).", src=dbi, location_basis="inferred"),
], associations=[A("pavia", 1575, "artwork", "Christ Nailed to the Cross for the Certosa di Pavia.",
                   "Vincenzo's 1575 altarpiece, Christ Nailed to the Cross (Museo della Certosa di Pavia)")])

it, dbi = IT("Domenico Carpinoni"), TR("domenico-carpinoni")
save("carpinoni", [
    E("venice", 1575, 1580, "education", "long_term", "approximate",
      "Sent to Venice as a boy to the workshop of Palma il Giovane, within the 1570s (Tassi).",
      "Secondo il Tassi venne mandato ancor giovinetto a Venezia, dove frequentò la bottega di Palma il Giovane.", src=dbi,
      extra_sources=[S("Il soggiorno veneziano dovette avvenire entro l'ottavo decennio del secolo", dbi)],
      sq="circa", eq="before", date_basis="inferred"),
    E("clusone", 1602, 1658, "final_residence", "long_term", "well_documented",
      "Back in his native Clusone by 1602 (frescoes for the Scuola del Rosario); never again left the Val Seriana and died at Clusone.",
      "egli vi risulta attivo sicuramente nel 1602, quando viene pagato per affreschi e altri minori lavori nella Scuola del Rosario di Clusone", src=dbi,
      extra_sources=[S("il C. non dovette più abbandonare la sua valle, dove morì, sempre a Clusone", dbi)], sq="by"),
])

dbi = TR("simone-de-magistris_res-488094b4-87ec-11dc-8e9d-0016357eee51")
save("simone-de-magistris", [
    E("loreto", 1553, 1553, "education", "temporary", "approximate",
      "At fifteen, presented to Lorenzo Lotto (then at Loreto), with whom he stayed only eight days; Pellegrino Tibaldi was at Loreto the same year.",
      "A quindici anni fu presentato dallo zio, Durante Nobili, a Lorenzo Lotto", src=dbi, date_basis="inferred", location_basis="inferred",
      extra_sources=[S("ma rimase presso di lui solo otto giorni", dbi)]),
    E("ascoli-piceno", 1580, 1580, "professional_activity", "temporary", "approximate",
      "Commissioned to paint the triumphal arches for the reception of the cardinal legate Sforza at Ascoli Piceno.",
      "Incaricato nel 1580 di dipingere gli archi trionfali ad Ascoli Piceno", src=dbi, location_basis="inferred"),
], curator_notes="Born at Caldarola (1538); worked mostly for small confraternities across the Marche (Macereto 1580-82, Offida 1590), with Caldarola as his base. Works are not documented stays.")

it, dbi = IT("Francesco Laparelli"), TR("francesco-laparelli")
save("laparelli", [
    E("cortona", 1553, 1559, "professional_activity", "long_term", "approximate",
      "Worked in Cortona with Gabrio Serbelloni on the Medici fortress (from 1553) and designed the new cathedral bell tower (from 1556).",
      "Prima di trasferirsi a Roma, progettò e diresse i lavori per il nuovo campanile della cattedrale di Cortona", src=dbi,
      extra_sources=[S("Serbelloni giunse a Cortona nel 1553", dbi)], date_basis="inferred"),
    E("rome", 1560, 1565, "appointment", "long_term", "well_documented",
      "Called to Rome by Pius IV at Serbelloni's request; papal architect (Castel Sant'Angelo, Borgo walls, St Peter's dome with Michelangelo).",
      "In 1560 Francis Laparelli was called to Rome by Pope Pius IV, at the request of his cousin Serbelloni",
      extra_sources=[S("Tra il 1561 e il 1570, anno della sua morte, svolse gli incarichi più complessi e prestigiosi della sua carriera di architetto pontificio", dbi)]),
    E("civitavecchia", 1560, 1560, "professional_activity", "temporary", "approximate",
      "Charged with restoring the fortifications of Civitavecchia.", "with the task of restoring the fortifications of Civitavecchia.", location_basis="inferred"),
    E("valletta", 1566, 1568, "appointment", "long_term", "well_documented",
      "Sent to Malta after the Great Siege; arrived in December 1565, first report 3 January 1566; planned the new city of Valletta (first stone March 1566); allowed home in April 1568.",
      "Laparelli arrived on the island in December 1565 and gave his first report to the knights on 3 January 1566.",
      extra_sources=[S("Il Gran Maestro gli concesse il ritorno in patria e gli consegnò una lettera per il Papa datata 17 aprile 1568", it)],
      location_basis="inferred", notes="Arrival in December 1565, before the city existed; mapped at Valletta from 1566."),
    E("cortona", 1568, 1568, "temporary_visit", "temporary", "approximate",
      "Returned home with leave from the Grand Master.", "Il Gran Maestro gli concesse il ritorno in patria", src=it),
    E("valletta", 1568, 1569, "appointment", "long_term", "well_documented",
      "Back in Malta after La Valette's death (August 1568) to lay out the streets and plots; left in 1569 for the papal naval war.",
      "Francesco Laparelli tornò a Malta e riprese la direzione dei lavori.", src=it,
      extra_sources=[S("Laparelli left Malta in 1569 to help in the naval war of the papacy against the Turks.")]),
    E("heraklion", 1570, 1570, "death", "point", "well_documented",
      "Joined Marcantonio Colonna's fleet to the port of Suda and died of plague at Candia on 26 October 1570.",
      "Morì a Candia, non ancora cinquantenne, il 26 ott. 1570.", src=dbi, notes="Italian Wikipedia gives 20 October."),
], curator_notes="Fought in the war of Siena with the Imperial army (1550-55); his inspection journeys through the Papal States (1562-65) are not mapped.")

it, dbi = IT("Rinaldo Bonanno"), TR("rinaldo-bonanno")
save("rinaldo-bonanno", [
    E("messina", 1559, 1590, "workshop", "long_term", "well_documented",
      "Sculptor and architect in Messina from his first record (1559), in the workshops of Montanini and Calamecca; died there on 25 February 1590.",
      "Morì a Messina il 25 febbr. 1590.", src=dbi, notes="Italian Wikipedia gives death in 1600."),
    E("massa", 1580, 1580, "professional_activity", "temporary", "approximate",
      "Worked at Massa for Prince Alberico Cybo.", "Nel 1580 lavorò anche a Massa per il principe Alberico Cibo", src=it),
    E("carrara", 1580, 1580, "professional_activity", "temporary", "approximate",
      "Worked at Carrara on the Canale delle Grondine.", "Nel 1580 lavorò anche a Massa per il principe Alberico Cibo e Carrara", src=it),
])

# ---- Baroque -------------------------------------------------------------------------------------------------
it, dbi = IT("Francesco Maria Richini"), TR("francesco-maria-richino")
save("richini", [
    E("rome", 1600, 1603, "education", "long_term", "approximate",
      "Stayed in Rome, thanks to Federico Borromeo, before 1603.", "Entro il 1603 soggiornò a Roma anche grazie all’interessamento di Federico Borromeo", src=dbi,
      sq="circa", eq="by", date_basis="inferred"),
    E("milan", 1603, 1658, "appointment", "long_term", "well_documented",
      "Back in Milan (1603); caput magister of the cathedral works (1605); leading architect of Borromean Milan (San Giuseppe, Collegio Elvetico, Palazzo Brera); died there on 24 April 1658.",
      "the young Richini, who returned to Milan in 1603",
      extra_sources=[S("Nel marzo del 1605 Richino ricevette la rara carica all’interno della Fabbrica del duomo di caput magister", dbi),
                     S("Morì a Milano il 24 aprile 1658", dbi)]),
    E("pavia", 1616, 1629, "professional_activity", "unknown", "approximate",
      "Works at the Collegio Borromeo in Pavia (portico, hemicycle, portals).", "fu attivo presso il Collegio Borromeo di Pavia (dal 1616 al 1629)", src=dbi, location_basis="inferred"),
])

it, dbi = IT("Giovanni Battista Carlone"), TR("giovanni-battista-carlone")
save("giovanni-battista-carlone", [
    E("rome", None, 1625, "education", "temporary", "approximate",
      "A study journey to Rome before working with his brother at the Gesù in Genoa.",
      "Compì un viaggio di perfezionamento a Roma; di ritorno a Genova", src=it, eq="before", date_basis="inferred"),
    E("genoa", 1625, 1684, "workshop", "long_term", "well_documented",
      "Painter in Genoa: the Gesù with his brother Giovanni (c. 1625-28), San Giacomo della Marina (1632, 1646), Doge's Palace chapel (1655), San Siro (from 1650).",
      "La sua attività si svolse per lo più nella città di Genova e nelle immediate vicinanze", src=dbi, sq="circa",
      extra_sources=[S("Between about 1625 and 1628 he worked with his brother on the decoration of the church of the Gesù in Genoa.")]),
    E("milan", 1630, 1631, "professional_activity", "temporary", "well_documented",
      "Called to Milan after his brother's death there (1630) to complete the frescoes of Sant'Antonio Abate.",
      "After his brother's death in Milan in 1630, he was called there to complete the decoration", eq="circa"),
    E("pavia", 1660, 1660, "professional_activity", "temporary", "approximate",
      "Panels and frescoes for two chapels of the Certosa di Pavia.",
      "Around 1660 he supplied panels and frescoes for the chapels of Saint John the Baptist and Saint Catherine in the Certosa di Pavia.",
      sq="circa", eq="circa", location_basis="inferred"),
], curator_notes="Italian Wikipedia gives his death at Parodi Ligure, c. 1684.")

it, dbi = IT("Francesco Cairo"), TR("pier-francesco-cairo")
save("francesco-cairo", [
    E("turin", 1633, 1637, "appointment", "long_term", "well_documented",
      "Court painter to Victor Amadeus I in Turin (knighted 1634, stipend 1635); Treccani has him fleeing Milan for Turin at the plague of 1629-30.",
      "In 1633 Cairo was called to Turin as court painter to Victor Amadeus I, Duke of Savoy.",
      extra_sources=[S("Fu forse proprio allo scoppio della pestilenza che il C. fuggì da Milano, tra il 1629 e il '30, per rifugiarsi a Torino", dbi)]),
    E("rome", 1637, 1638, "journey", "temporary", "well_documented",
      "A year in Rome at the ducal family's expense.", "In 1637 he went to Rome at the expense of the ducal family."),
    E("turin", 1639, 1641, "appointment", "long_term", "well_documented",
      "Back in Turin by early 1639; married a Piedmontese noblewoman around 1640.", "By early 1639 Cairo was back in Turin.", sq="by"),
    E("turin", 1644, 1648, "appointment", "long_term", "well_documented",
      "Recalled to paid service in Turin by the regent Christine of France (1644); in Piedmont until 1646-49.",
      "In 1644 Christine of France, the widow of Victor Amadeus I, ordered his return to regular paid service in Turin."),
    E("milan", 1648, 1665, "final_residence", "long_term", "well_documented",
      "Settled in Milan after 1648; died there on 27 July 1665.", "dopo il 1648, quando il C. si stabilisce a Milano", src=dbi,
      extra_sources=[S("Cairo died in Milan on 27 July 1665.")]),
], excluded=[{"place_id": None, "reason": "Activity 'in Lombardy' in 1641-43 (altarpieces for the Certosa di Pavia and Casalpusterlengo) names only a region.",
              "sources": [{"url": None, "excerpt": "From 1641 to 1643 several documents attest to his presence in Lombardy"}]}],
   associations=[A("venice", 1654, "commission", "Ecstasy of St Teresa for the Scalzi, Venice (paid 1654).",
                   "In 1654 he received payment for an altarpiece painted for the Venetian Carmelite church")])

it, dbi = IT("Orazio Marinali"), TR("orazio-marinali")
save("orazio-marinali", [
    E("bassano-del-grappa", 1665, 1665, "documented_presence", "unknown", "well_documented",
      "Married Lucia Bricito at Bassano.", "Nel 1665 sposò a Bassano Lucia Bricito", src=dbi),
    E("vicenza", 1666, 1720, "workshop", "long_term", "well_documented",
      "Moved with the family workshop to Vicenza (1666-67), where he worked for half a century (Monte Berico, Santi Faustino e Giovita) and died on 6 April 1720.",
      "tra il 1666 e il 1667 si trasferì a Vicenza, dove era traslocata anche la bottega familiare", src=dbi,
      extra_sources=[S("Il M. morì a Vicenza il 6 apr. 1720", dbi)]),
    E("padua", 1679, 1681, "professional_activity", "temporary", "approximate",
      "With his brothers on the decoration of Santa Giustina, Padua.",
      "Tra il 1679 e il 1681 partecipò con i fratelli alla decorazione della basilica di Santa Giustina a Padova", src=it, location_basis="inferred"),
    E("verona", 1682, 1685, "professional_activity", "temporary", "well_documented",
      "Documented in Verona in 1682 and still there in August 1685, carving a statue for the Duke of Modena.",
      "nell’agosto del 1685 il M. si trovava ancora a Verona", src=dbi,
      extra_sources=[S("dalla documentata presenza del M. a Verona nel 1682", dbi)]),
    E("brescia", 1689, 1689, "documented_presence", "temporary", "well_documented",
      "In Brescia in March 1689 (letter of his brother Angelo).", "Da una lettera del fratello Angelo, datata 23 marzo 1689 (Verci), risulta che il M., allora a Brescia", src=dbi),
])

it, dbi = IT("Gian Giacomo Barbelli"), TR("giovanni-giacomo-barbello")
save("barbelli", [
    E("crema", 1622, 1625, "education", "long_term", "well_documented",
      "Began in Crema in the workshop of Tommaso Pombioli; first signed and dated work 1622.",
      "Inizia la sua carriera artistica a Crema nella bottega di Tommaso Pombioli: la prima opera datata e firmata risale al 1622", src=it),
    E("milan", 1625, 1630, "professional_activity", "long_term", "well_documented",
      "Five years in Milan.", "successivamente si trasferisce per un quinquennio a Milano (1625-1630)", src=it),
    E("crema", 1630, 1656, "workshop", "long_term", "well_documented",
      "Back in Crema (parish of San Giacomo), married; very active between Brescia, Crema and Lodi.",
      "Nel 1630 ritorna a Crema stabilendosi nella parrocchia di San Giacomo e sposa Angelica Bassa", src=it),
    E("bergamo", 1635, 1636, "professional_activity", "temporary", "approximate",
      "Medallions in a hall of Palazzo Terzi, Bergamo.", "Del 1635-36 circa sono i medaglioni con scene simboliche e figure fra ricche volute e cartigli in un salone del palazzo Terzi a Bergamo", src=dbi, location_basis="inferred"),
    E("bergamo", 1647, 1649, "professional_activity", "temporary", "well_documented",
      "Fresco decoration of the staircase and rooms of Palazzo Moroni, Bergamo.", "Negli anni 1647-49 il B. compì le vaste decorazioni ad affresco nelle volte dello scalone e di alcune sale nel palazzo dei conti Moroni in Bergamo", src=dbi, location_basis="inferred"),
    E("calcinato", 1656, 1656, "death", "point", "well_documented",
      "Called to Calcinato to decorate Palazzo Mercanda; killed by an arquebus shot during a festival on 2 July 1656.",
      "Morì il 2 luglio 1656 a Calcinato (Brescia), colpito da un colpo d'archibugio durante una sagra.", src=dbi,
      notes="Italian Wikipedia: 7 July 1656, during a hunt."),
], curator_notes="Treccani reports a tradition that he trained in Naples as a youth; not mapped.")

it, dbi = IT("Carlo Ceresa"), TR("carlo-ceresa")
save("carlo-ceresa", [
    E("milan", 1625, 1630, "education", "long_term", "approximate",
      "Pupil and then assistant of Daniele Crespi in Milan, before Crespi's death in 1630.",
      "He was a pupil and then assistant of the Milanese painter Daniele Crespi, whose style and vocabulary lived on in his work after the master’s death in 1630.",
      sq="circa", eq="before", date_basis="inferred", location_basis="inferred",
      extra_sources=[S("L'apprendistato presso Daniele, da fissarsi prima del 1630", dbi)]),
], curator_notes="Active mainly around Bergamo and in the Val Brembana from his native San Giovanni Bianco; his dated portraits and altarpieces (1629-1670) are not documented stays. Died in Bergamo in 1679.")

it, dbi = IT("Bernardino Cesari"), TR("bernardino-cesari")
save("bernardino-cesari", [
    E("rome", 1577, 1592, "childhood", "long_term", "approximate",
      "Moved with his family to Rome around 1577; from 1589 lived in his brother Giuseppe's house-workshop in via dei Giubbonari.",
      "si trasferì con la famiglia a Roma intorno al 1577", src=it, sq="circa",
      extra_sources=[S("Nel 1589, anno della morte di Muzio, si trasferì insieme al fratello e alla madre nella casa-bottega di Giuseppe in Via dei Giubbonari.", it)]),
    E("naples", 1592, 1593, "exile", "temporary", "well_documented",
      "Sentenced for attempted extortion and dealings with bandits (November 1592), he fled to Arpino and then Naples; pardoned in June 1593.",
      "Per questo nell'agosto dello stesso anno era fuggito ad Arpino e poi a Napoli", src=dbi,
      extra_sources=[S("On 9 November 1592, he was sentenced to death, for consorting with bandits, and fled to Naples.")]),
    E("montecassino", 1616, None, "professional_activity", "temporary", "approximate",
      "After Naples (1616), worked with Giuseppe on the frescoes of the refectory and the room of St Benedict at Monte Cassino.",
      "He travelled to Monte Cassino where he laboured with Giuseppe in the frescoes for the refectory and the stanza of San Benedict",
      sq="after", date_basis="inferred"),
    E("rome", 1593, 1622, "workshop", "long_term", "well_documented",
      "Back in Rome, working all his life in his brother's workshop; councillor for the rione Campitelli (1610); died there on 30 June 1622.",
      "On 13 May 1593, he was pardoned and returned to Rome.",
      extra_sources=[S("Morì nel 1622 a Roma \"in monte tarpeius\" (Campidoglio)", it)], notes="Italian Wikipedia: pardoned 3 June 1593."),
    E("naples", 1616, 1616, "professional_activity", "temporary", "well_documented",
      "Travelled with Giuseppe to Naples to help paint in the Certosa di San Martino.",
      "In 1616, he travelled with Giuseppe to Naples to assist in painting in the Certosa di San Martino"),
])

# ---- Eighteenth century --------------------------------------------------------------------------------------
save("pirovani", [
    E("brescia", None, None, "childhood", "long_term", "approximate",
      "Born by chance in Pavia; raised and educated in Brescia, where his family came from.",
      "His family was from Brescia, 116 km (72 miles) east of Pavia, where he was raised and educated."),
    E("rome", None, 1787, "education", "long_term", "approximate",
      "Sent to Rome to study under Pompeo Batoni (who died in 1787); painted the altarpiece of the Tolomei chapel in Santa Francesca Romana.",
      "He sent young Giuseppe to study in Rome under Pompeo Battoni.", eq="before", date_basis="inferred"),
    E("philadelphia", 1795, 1799, "workshop", "long_term", "well_documented",
      "Arrived in Philadelphia in early July 1795 with Giacinto Cocchi, invited after winning a design competition; worked there until about 1800 (portrait of George Washington, 1796).",
      "Perovani and a fellow Italian painter arrived in the United States in early July 1795."),
], curator_notes="Later career in New York, Havana (1801-15) and Mexico City (died 1835) is outside the atlas's range.")

it, dbi = IT("Enrico Albrici"), TR("enrico-albrizzi")
save("enrico-albrici", [
    E("casale-monferrato", 1730, 1733, "education", "long_term", "approximate",
      "About three years in the workshop of Ferdinando Cairo, painter of Casale Monferrato.",
      "venne mandato in giovane età a bottega da Ferdinando Cairo, pittore di Casal Monferrato per circa tre anni (presumibilmente dal 1730 al 1733)",
      src=it, location_basis="inferred"),
    E("brescia", 1744, 1747, "professional_activity", "temporary", "approximate",
      "Fresco figures in the church of the Carità, Brescia (1744 and 1747) and in Santa Maria dei Miracoli.",
      "Torna poi Brescia nel 1747 per affrescare", src=it,
      extra_sources=[S("nel 1744 dipinge a Brescia nella chiesa Della Carità due finte statue", it)]),
    E("bergamo", 1763, 1773, "final_residence", "long_term", "well_documented",
      "Kept a workshop in Bergamo from 1763, painting religious canvases and bambocciate; died there (1773 or 1775).",
      "Dal 1763 tenne bottega a Bergamo", src=dbi,
      extra_sources=[S("nel 1763 tutta la famiglia si trasferì a Bergamo per seguire il figlio Giovanni che doveva farsi prete", it)],
      notes="Death: 1773 (Italian Wikipedia) or 1775 (Treccani)."),
])

it, dbi = IT("Giovanni Battista Cipriani"), TR("giovanni-battista-cipriani_res-d9856fbd-87ea-11dc-8e9d-0016357eee51")
save("cipriani", [
    E("rome", 1750, 1753, "education", "long_term", "well_documented",
      "In Rome, where he met William Chambers and Joseph Wilton.", "He spent the years 1750–53 in Rome"),
    E("florence", 1754, 1754, "professional_activity", "temporary", "well_documented",
      "Back in Florence, painted the organ curtain of Santa Maria Maddalena dei Pazzi.", "Tornato a Firenze, dipinse nel 1754 il tendone dell'organo della chiesa di S.", src=dbi),
    E("london", 1755, 1785, "final_residence", "long_term", "well_documented",
      "Moved to England with Wilton (August 1755): founding member of the Royal Academy, decorative painter and draughtsman; died in London on 14 December 1785.",
      "Nel 1755 il C. si trasferì in Inghilterra, insieme con lo scultore J.", src=dbi,
      extra_sources=[S("Morì a Londra, di febbre reumatica, il 14 dic. 1785.", dbi)], location_basis="inferred"),
])

it, dbi = IT("Francesco Maria Preti"), TR("francesco-maria-preti")
save("francesco-maria-preti", [
    E("brescia", None, None, "education", "long_term", "approximate",
      "Studied at the Jesuit college in Brescia.", "Studiò presso il collegio gesuitico di Brescia", src=dbi),
    E("castelfranco-veneto", 1723, 1774, "long_term_residence", "long_term", "well_documented",
      "Lived most of his life in his birth house in Borgo Pieve, Castelfranco; first commission the cathedral (1723-24); died there on 23 December 1774.",
      "Francesco Maria Preti nacque il 19 maggio 1701 nella casa all'inizio di Borgo Pieve, attualmente Patronato Pio X, dove visse la maggior parte della sua vita.", src=it,
      extra_sources=[S("Morì il 23 dicembre 1774 ed è sepolto nella crociera del Duomo di Castelfranco.", dbi)], date_basis="inferred"),
    E("venice", None, None, "temporary_visit", "temporary", "approximate",
      "Stayed with the Corner family on his visits to Venice.", "famiglia presso la quale Francesco Maria dimorava nei suoi soggiorni a Venezia", src=dbi),
], curator_notes="Designs for villas and churches across the Veneto (Stra, Padua, Belluno) are not documented stays.")

it, dbi = IT("Ferdinando Bonsignore"), TR("ferdinando-bonsignore")
save("bonsignore", [
    E("turin", 1782, 1782, "education", "long_term", "well_documented",
      "Student at the Turin Academy of Painting and Sculpture.", "Allievo nel 1782 dell'Accademia torinese di pittura e scultura", src=dbi),
    E("rome", 1783, 1797, "education", "long_term", "well_documented",
      "In Rome on a royal scholarship (1783-98): French Academy, architecture under Nicola Giansimoni.",
      "nel 1783 si recò a Roma dove frequentò l'Accademia di Francia e studiò architettura sotto la guida di N.", src=dbi,
      extra_sources=[S("from 1783 to 1798 he was given a scholarship to Rome by the King of Sardinia.")]),
    E("turin", 1798, 1799, "appointment", "long_term", "well_documented",
      "Returned to Turin for good (1798) as architect and draughtsman to the king; inspector of state buildings (1799).",
      "ritornò definitivamente a Torino l'anno successivo e qui ebbe il titolo di architetto disegnatore di sua maestà", src=dbi),
])

it, dbi = IT("Bernardo De Dominici"), TR("bernardo-de-dominici")
save("de-dominici", [
    E("valletta", 1698, 1701, "education", "long_term", "approximate",
      "Taken to Malta by his father at fourteen; studied briefly with the elderly Mattia Preti.",
      "his father took him to Malta, where Bernardo studied with Preti briefly", location_basis="inferred",
      notes="The sources name Malta; mapped at Valletta, where Preti lived."),
    E("naples", 1701, 1759, "long_term_residence", "long_term", "well_documented",
      "Back in Naples (1701), pupil of Solimena; long in the household of the Duke of Laurenzana; author of the Vite (1742-45); died in poverty in 1759.",
      "Rientrato a Napoli nel 1701, sempre con il padre", src=dbi,
      extra_sources=[S("De Dominici died in poverty on 30 April 1759.")], notes="Treccani: died c. 1750."),
])
