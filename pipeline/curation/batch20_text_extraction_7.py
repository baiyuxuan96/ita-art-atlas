"""Text extraction, batch 7: 25 automatic-tier artists known only by birth and death.

Same method and rules as batches 14-19. Extracted 2026-12-05.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, save
from fetch_treccani import url_for as TR

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")

# ---- Medieval ------------------------------------------------------------------------------------------------
it, dbi = IT("Oderisi da Gubbio"), TR("oderisi-di-guidone-da-gubbio")
save("oderisi", [
    E("bologna", 1268, 1271, "long_term_residence", "long_term", "well_documented",
      "Living and working as an illuminator in Bologna, documented 1268-71 (English Wikipedia: 1262-71).",
      "è attestata la sua residenza anche a Bologna tra il 1268 e il 1271.", src=it,
      extra_sources=[S("I documenti pervenuti, redatti a Bologna fra il 1268 e il 1271, ne attestano l’origine eugubina e l’attività come miniatore", dbi)]),
    E("rome", 1295, 1299, "final_residence", "long_term", "approximate",
      "In Rome by 1295 (called by the pope to illuminate manuscripts, 1292 per English Wikipedia); died there in 1299.",
      "Nel 1295 egli era a Roma, dove morì nel 1299.", src=it, sq="by",
      extra_sources=[S("In 1292, he was called to Rome by Pope Boniface VIII to illuminate manuscripts in the papal library.")]),
], curator_notes="Dante's Purgatorio XI is the main early source; the Rome dates are traditional rather than documentary.")

it, dbi = IT("Allegretto Nuzi"), TR("allegretto-di-nuzio")
save("allegretto-nuzi", [
    E("siena", None, 1346, "uncertain_presence", "temporary", "approximate",
      "Called 'de senis' in the Florentine record of 1346, which suggests an earlier stay in Siena.",
      "è definito de senis, il che indica un suo primo soggiorno toscano a Siena.", src=it, eq="before", location_basis="inferred"),
    E("florence", 1346, 1346, "documented_presence", "temporary", "well_documented",
      "Enrolled in the Compagnia di San Luca in Florence, in contact with Bernardo Daddi.",
      "Nel 1346 A. risulta iscritto a Firenze alla Compagnia di San Luca", src=dbi),
    E("fabriano", None, 1373, "final_residence", "long_term", "approximate",
      "Active in his native Fabriano (frescoes c. 1365, triptychs 1369-72); died there in autumn 1373.",
      "A. morì a Fabriano tra il 26 sett. e il 20 nov. 1373.", src=dbi),
], curator_notes="Altarpieces for Macerata (1369) and Urbino (1372) are works, not stays.")

# ---- Early Renaissance ---------------------------------------------------------------------------------------
it, dbi = IT("Zanetto Bugatto"), TR("zanetto-bugatti")
save("bugatto", [
    E("milan", 1458, 1460, "professional_activity", "long_term", "well_documented",
      "First recorded in Milan Cathedral's accounts (1458) and at the Sforza court (portrait of Ippolita Sforza, 1460).",
      "The first documentation of Bugatto's work are recorded in Milan Cathedral's account books for a small commission for a procession in 1458."),
    E("brussels", 1460, 1463, "education", "long_term", "well_documented",
      "Sent by Duchess Bianca Maria to train in Rogier van der Weyden's workshop.",
      "After this work, Bugatto was sent to Brussels from 26 December 1460 to May 1463 to study under Flemish painter Rogier van der Weyden."),
    E("milan", 1463, 1476, "appointment", "long_term", "well_documented",
      "Court portraitist to the Sforza in Milan (estimate of the San Vincenzo in Prato frescoes 1465; gold medals 1470-71; San Celso 1473); dead by March 1476.",
      "il B. tornò a Milano nel 1463", src=dbi,
      extra_sources=[S("Nel marzo del 1476 il B. doveva essere già morto", dbi)]),
    E("paris", 1468, 1468, "journey", "temporary", "approximate",
      "Sent to the court of Louis XI to portray Bona of Savoy, Galeazzo Maria Sforza's intended bride.",
      "In 1468, Bugatto was sent to Paris to paint a portrait of Bona of Savoy",
      extra_sources=[S("Nel 1468 compie un altro viaggio, questa volta in Francia: presso la corte di Luigi XI ritrae la giovane Bona di Savoia", it)],
      notes="Italian sources say only 'France', at the court of Louis XI."),
    E("mantua", 1471, 1471, "uncertain_presence", "temporary", "approximate",
      "Summoned by the duke and duchess during their visit to the Gonzaga (July 1471); whether he went is not recorded.",
      "In 1471 Duke Galeazzo and Duchess Bona of Savoy spent a month-long visit in Mantua where they sent for Bugatto to meet them."),
    E("vigevano", 1472, 1472, "professional_activity", "temporary", "approximate",
      "Worked with Bonifacio Bembo and Leonardo Ponzoni at Santa Maria delle Grazie near Vigevano.",
      "nel 1472 lavora con Bonifacio Bembo e Leonardo Ponzoni in Santa Maria delle Grazie presso Vigevano", src=it, location_basis="inferred"),
    E("pavia", 1474, 1474, "professional_activity", "temporary", "approximate",
      "Called to paint the ducal chapel in the castle of Pavia with Bembo and Foppa.",
      "In 1474 Bugatto competed with Bembo and Vincenzo Foppa for a contract to paint the frescoes and the altarpiece at the chapel in the Castello Sforza in Pavia.",
      location_basis="inferred"),
])

it, dbi = IT("Giovanni Martino Spanzotti"), TR("spanzotti-giovanni-martino-detto-giovanni-martino-de-campanigo")
save("spanzotti", [
    E("casale-monferrato", 1470, 1481, "workshop", "long_term", "approximate",
      "Grew up and trained in Casale, where his painter father settled by August 1470; still documented there in 1480.",
      "Nel 1480 è ancora documentato a Casale", src=it, sq="by",
      extra_sources=[S("Pietro è attestato a Casale Monferrato, appena diventata capitale del marchesato paleologo, a partire dall’agosto 1470", dbi)]),
    E("bologna", 1475, 1475, "uncertain_presence", "temporary", "approximate",
      "A direct contact with Francesco del Cossa's school in Bologna in the mid-1470s is thought probable.",
      "Probabile sembra, verso la metà degli anni settanta, un suo contatto diretto in Bologna con la scuola di Francesco del Cossa", src=it, sq="circa", eq="circa"),
    E("vercelli", 1481, 1498, "workshop", "long_term", "well_documented",
      "Master with a workshop in Vercelli (first recorded 5 November 1481; house with shop rented 1491).",
      "Viene documentato a Vercelli tra il 1481 ed il 1498", src=it,
      extra_sources=[S("il 5 novembre 1481 egli compare per la prima volta a Vercelli", dbi)]),
    E("milan", 1488, 1488, "uncertain_presence", "temporary", "approximate",
      "Must have stayed in Milan at least twice, the last time towards the end of the 1480s, to keep up with Lombard painting.",
      "A Milano dovette soggiornare almeno in due riprese (l'ultima delle quali verso la fine degli anni ottanta)", src=it, sq="circa", eq="circa", date_basis="inferred"),
    E("casale-monferrato", 1489, 1501, "long_term_residence", "long_term", "well_documented",
      "Resident and citizen of Casale (1489, January 1498, July 1500; oratory of the Compagnia degli Angeli 1501).",
      "un atto del 18 agosto 1489 specifica che Giovanni Martino risiedeva a Casale", src=dbi,
      extra_sources=[S("Il 29 luglio 1500 un documento lo dà comunque residente a Casale", dbi)]),
    E("chivasso", 1502, 1513, "workshop", "long_term", "well_documented",
      "In Chivasso from August 1502 (frescoes on the town gates); wrote from there to the Duke of Savoy in 1507.",
      "il 5 di agosto però Spanzotti era a Chivasso", src=dbi,
      extra_sources=[S("A Chivasso operò sino al 1513 quando prese la cittadinanza a Torino come pittore alla corte dei Savoia.", it)]),
    E("turin", 1514, 1524, "appointment", "long_term", "well_documented",
      "Moved to Turin as painter to the Savoy court (citizenship 1513; present 1520; payment 1524).",
      "il trasferimento in quest’ultima città dovette avvenire nel 1514", src=dbi,
      extra_sources=[S("A Torino il pittore risulta presente il 3 aprile e nuovamente il 20 settembre 1520", dbi)]),
    E("chivasso", 1525, 1528, "final_residence", "long_term", "well_documented",
      "Returned for good to Chivasso (fine 1525, tax roll 1526); recorded as dead there on 2 November 1528.",
      "Probabilmente Spanzotti tornò definitivamente a Chivasso, dove furono redatti gli ultimi documenti che lo riguardano", src=dbi, eq="before",
      notes="Last recorded alive in 1526; dead by 2 November 1528."),
], curator_notes="Altarpieces and frescoes for Rivarolo Canavese, Ivrea and Turin Cathedral are works, not dated stays.")

# ---- High Renaissance ----------------------------------------------------------------------------------------
it, dbi = IT("Pellegrino da San Daniele"), TR("martino-da-udine-detto-pellegrino-da-san-daniele")
save("pellegrino-da-san-daniele", [
    E("udine", 1487, 1503, "workshop", "long_term", "well_documented",
      "In Udine from 1487 (with Domenico da Tolmezzo from 1488); independent from 1491; town councillor (1501); documented there in October 1503.",
      "Nel 1487 M. risulta infatti presente al testamento di Domenico", src=dbi,
      extra_sources=[S("Documentato a Udine nell’ottobre del 1503", dbi)]),
    E("ferrara", 1504, 1505, "appointment", "long_term", "well_documented",
      "At the Este court in Ferrara from January 1504, living there with his son in November 1505.",
      "M. ricompare a Ferrara nel gennaio del 1504.", src=dbi,
      extra_sources=[S("nel novembre dello stesso anno risiedeva a Ferrara", dbi)]),
    E("ferrara", 1507, 1507, "appointment", "temporary", "well_documented",
      "Back in Ferrara in October-November 1507.", "Nell’ottobre 1507 M. rientrò a Ferrara", src=dbi),
    E("ferrara", 1512, 1513, "appointment", "temporary", "well_documented",
      "Again in Ferrara (November 1512 - January 1513), finally dismissed in June 1513.",
      "In novembre fu nuovamente a Ferrara, dove è documentato nel gennaio 1513", src=dbi),
    E("udine", 1514, 1547, "final_residence", "long_term", "well_documented",
      "A long residence in Friuli, working in Udine (Porta Poscolle 1514, Annunciation 1519, San Pietro 1542-43); died in Udine on 17 December 1547.",
      "che morì a Udine il 17 dic. 1547.", src=dbi, date_basis="inferred",
      extra_sources=[S("Nel luglio 1519 gli venne commissionata dalla Confraternita dei calzolai di Udine", dbi)]),
    E("assisi", 1534, 1534, "journey", "temporary", "well_documented",
      "Pilgrimage to Assisi, where he signed the outer wall of the Porziuncola with his wife.",
      "Il lungo domicilio in patria venne interrotto da un pellegrinaggio compiuto ad Assisi nel 1534", src=dbi),
], curator_notes="Many works for San Daniele, Gemona, Spilimbergo and other Friulian towns (1491-1547) are commissions; only Udine and Ferrara are documented stays.")

it, dbi = IT("Pier Jacopo Alari Bonacolsi"), TR("alari-bonacolsi-pier-iacopo-detto-l-antico")
save("antico", [
    E("bozzolo", 1479, 1493, "appointment", "long_term", "approximate",
      "Medallist to Gianfrancesco Gonzaga, lord of Bozzolo, from 1479; had a room in the castle.",
      "Divenuto un protetto della famiglia Gonzaga di Mantova e del ramo cadetto di Bozzolo dove possedeva una stanza nel castello", src=it,
      location_basis="inferred", date_basis="inferred"),
    E("mantua", 1493, 1493, "temporary_visit", "temporary", "well_documented",
      "A brief stay in Mantua with a recommendation to Marquis Francesco Gonzaga.",
      "Nel novembre del 1493 l'A. si recò a Mantova per un breve periodo", src=dbi),
    E("rome", 1495, 1495, "journey", "temporary", "approximate",
      "Probably in Rome, judging from a payment to 'magistris Antiquo et Philippo' for work in Castel Sant'Angelo.",
      "Nel 1495 l'A. si sarebbe recato a Roma", src=dbi, location_basis="inferred"),
    E("mantua", 1495, 1497, "professional_activity", "temporary", "approximate",
      "Some time in Mantua, probably working for the marquis.", "L'A. si recò quindi per qualche tempo a Mantova", src=dbi),
    E("rome", 1496, 1497, "journey", "temporary", "well_documented",
      "Sent to Rome on special errands (1497 per Treccani; 1496 per Italian Wikipedia), seeking antiquities.",
      "nel 1497, fu inviato a Roma con incarichi speciali", src=dbi,
      extra_sources=[S("Per conto della marchesa di Mantova nel 1496 si recò a Roma per reperire pezzi di antichità per la sua collezione.", it)]),
    E("bozzolo", 1498, 1498, "appointment", "temporary", "well_documented",
      "Back at Bozzolo serving Bishop Ludovico Gonzaga.", "Nel 1498 l'A. era di nuovo a Bozzolo", src=dbi),
    E("gazzuolo", 1501, 1528, "final_residence", "long_term", "well_documented",
      "Settled at Gazzuolo from 1501, working for Bishop Ludovico and Isabella d'Este; died there in mid-July 1528.",
      "Dal 1501 l'A. si era stabilito a Gazzuolo", src=dbi,
      extra_sources=[S("Morì a Gazzuolo verso la metà del luglio 1528.", dbi)]),
])

it, dbi = IT("Cesare Magni"), TR("cesare-magni")
save("cesare-magni", [
    E("milan", 1511, 1534, "workshop", "long_term", "approximate",
      "Apprenticed to Fermo Tizzoni (1511); a Milanese painter living at Porta Orientale in 1530; dead by 14 November 1534.",
      "Nel 1530, quando abitava a Porta Orientale", src=dbi, location_basis="inferred", date_basis="inferred",
      extra_sources=[S("Il M. morì prima del 14 nov. 1534", dbi)]),
    E("saronno", 1533, 1533, "professional_activity", "temporary", "approximate",
      "Frescoes in the Cenacolo chapel of the sanctuary of Santa Maria dei Miracoli, Saronno (paid August 1533).",
      "l'anno seguente si impegnò a decorare la cappella del Cenacolo nel santuario di Santa Maria dei Miracoli a Saronno", src=it, location_basis="inferred"),
], associations=[A("vigevano", 1531, "artwork", "Large Crucifixion panel for Vigevano Cathedral.",
                   "ultimò una grande tavola con la Crocifissione per il duomo di Vigevano", src=it)])

# ---- Late Renaissance ----------------------------------------------------------------------------------------
it, dbi = IT("Battista Franco"), TR("franco-battista-detto-il-samolei")
save("battista-franco", [
    E("rome", 1535, 1536, "professional_activity", "long_term", "well_documented",
      "In Rome (Accademia di San Luca 1535); worked under Antonio da Sangallo on the decorations for Charles V's entry (March 1536).",
      "Nel marzo 1536 partecipò, sotto la direzione di Antonio da Sangallo, all'allestimento dell'apparato per l'arrivo a Roma di Carlo V.", src=dbi,
      extra_sources=[S("Si iscrisse all'Accademia nazionale di San Luca nel 1535.", it)]),
    E("florence", 1536, 1539, "appointment", "long_term", "well_documented",
      "In Florence for the wedding of Duke Alessandro (June 1536), then in Cosimo I's service (Montemurlo allegory 1537; wedding decorations January 1539).",
      "Sempre a Firenze lavorò agli apparati decorativi per le nozze del duca Alessandro de' Medici con Margherita d'Austria celebrate il 29 giugno 1536.", src=dbi,
      extra_sources=[S("Nel gennaio del 1539, in vista delle nozze del duca Cosimo I con Eleonora di Toledo, il F. fu coinvolto a Firenze nell'esecuzione dell'apparato decorativo", dbi)]),
    E("urbino", 1545, 1551, "appointment", "long_term", "well_documented",
      "In the service of the Duke of Urbino (cathedral vault 1545; wedding arches January 1548; recalled 1551).",
      "From 1545–51 he painted in Urbino.",
      extra_sources=[S("Nel 1551 il F. fu richiamato dal duca Guidobaldo a Urbino", dbi)]),
    E("venice", 1554, 1561, "final_residence", "long_term", "well_documented",
      "Back in his native Venice by 1554 (will 1555; Libreria Vecchia 1556-60; Scala d'Oro of the Doge's Palace); died there in 1561.",
      "si risolse a tornare a Venezia dove è documentato vi si trovasse già nel 1554.", src=it, sq="by",
      extra_sources=[S("Il F. morì a Venezia nel 1561.", dbi)],
      notes="Treccani suggests he was already painting in Venice in 1552."),
], associations=[A("fabriano", 1547, "artwork", "Altarpiece for Fabriano Cathedral (1547-50).",
                   "Tra il 1547 e il 1550 eseguì la pala d'altare con la Madonna, il Bambino e cinque santi per il duomo di Fabriano.", src=dbi)])

it, dbi = IT("Antonio Campi"), TR("antonio-campi")
save("antonio-campi", [
    E("cremona", 1546, 1587, "workshop", "long_term", "well_documented",
      "Painter, architect and historian of Cremona (Sant'Ilario altarpiece 1546; San Sigismondo; architect of the cathedral works from 1580; Cremona fedelissima 1585); died there in January 1587.",
      "Antonio Campi died in Cremona in January 1587.", date_basis="inferred",
      extra_sources=[S("From 1580 Campi served as architect for the Fabbrica del Duomo, (Cathedral Works), Cremona")]),
    E("milan", 1564, 1564, "professional_activity", "temporary", "approximate",
      "First stay in Milan, frescoing the presbytery of San Paolo Converso.",
      "Va datato in questi anni il primo soggiorno a Milano, dove cominciò a decorare la chiesa di San Paolo Converso", src=it,
      extra_sources=[S("Nel 1564 il C. è documentato, insieme con i fratelli, negli Annali della Fabbrica del duomo di Milano", dbi)]),
    E("lodi", 1569, 1569, "professional_activity", "temporary", "well_documented",
      "Frescoed the choir of Lodi Cathedral (destroyed 1764).", "Nel 1569 l'artista risulta operoso a Lodi", src=dbi),
    E("rome", 1582, 1583, "uncertain_presence", "temporary", "approximate",
      "Said to have worked in the Vatican as an architect, made a knight by Gregory XIII (May 1583).",
      "This fresco, commissioned in 1582, was probably completed after a journey to Rome, where Antonio is said to have worked in the Vatican",
      sq="circa"),
    E("milan", 1586, 1586, "professional_activity", "temporary", "approximate",
      "Began the ceiling of San Paolo Converso, Milan, with his brother Vincenzo.",
      "Also in 1586, with his brother Vincenzo Campi, Antonio began to paint the ceiling of San Paolo Converso, Milan.", location_basis="inferred"),
], associations=[A("brescia", 1549, "artwork", "Paintings with his brother Giulio for the Sala dei Giureconsulti of the Loggia, Brescia.",
                   "per la sala dei Giureconsulti del palazzo della Loggia di Brescia, nel 1549", src=it),
                 A("piacenza", 1571, "commission", "Contract for work in Santa Maria di Campagna, Piacenza.",
                   "Maria di Campagna in Piacenza (contratto del 1571).", src=dbi)],
   curator_notes="Treccani calls him active 'mainly in Cremona and Milan'; the Milan works of 1579-80 (San Marco, San Maurizio, San Paolo Converso) are not separately dated stays.")

it, dbi = IT("Cesare Nebbia"), TR("cesare-nebbia")
save("nebbia", [
    E("orvieto", 1555, 1568, "education", "long_term", "well_documented",
      "Met Girolamo Muziano in Orvieto (1555) and helped him on the cathedral decorations in the 1560s; first dated painting 1559.",
      "Nel 1555 incontrò a Orvieto il suo futuro maestro, Girolamo Muziano", src=dbi),
    E("fano", 1568, 1568, "journey", "temporary", "approximate", "A passage through Fano.", "Dopo un passaggio a Fano", src=dbi, sq="circa", date_basis="inferred"),
    E("orvieto", 1568, 1570, "professional_activity", "long_term", "well_documented",
      "With Muziano, decorated Cardinal Simoncelli's residence at Torre Sansevero near Orvieto.",
      "nel 1568-70 l’artista affiancò Muziano nella decorazione della residenza del cardinale Girolamo Simoncelli a Torre Sansevero (Orvieto)", src=dbi),
    E("tivoli", 1569, 1569, "professional_activity", "temporary", "well_documented",
      "Among the painters of the main apartment of the Villa d'Este at Tivoli.",
      "è poi sicuramente registrato nel 1569 tra gli artisti che nella villa d’Este a Tivoli lavoravano", src=dbi),
    E("orvieto", 1573, 1575, "workshop", "long_term", "approximate",
      "Probably based in Orvieto, working again for the cathedral (Crucifixion 1574, Ecce Homo 1575).",
      "È pertanto probabile che in quegli anni fosse di stanza a Orvieto, tornando a lavorare per il duomo", src=dbi),
    E("loreto", 1574, 1575, "professional_activity", "temporary", "well_documented",
      "At Muziano's request, painted the Altoviti chapel at Loreto.", "nel 1574-75 si recò a Loreto, su istanza di Muziano", src=dbi),
    E("rome", 1576, 1602, "workshop", "long_term", "well_documented",
      "Settled in Rome under Gregory XIII and Sixtus V (Vatican Library, Scala Santa, Lateran palace; dome of Santa Maria dei Monti for 1600).",
      "Nel 1576 era rientrato stabilmente a Roma", src=dbi, eq="circa"),
    E("viterbo", 1594, 1601, "professional_activity", "temporary", "approximate",
      "Paintings for Viterbo (Probatica Piscina 1594-95; Apostles in the cloister of the Madonna della Quercia, 1601).",
      "Sullo scorcio del secolo, lasciò alcune testimonianze pittoriche a Viterbo", src=dbi, location_basis="inferred"),
    E("pavia", 1603, 1605, "appointment", "long_term", "well_documented",
      "Moved to Pavia at Cardinal Federico Borromeo's request (stories of Carlo Borromeo, Collegio Borromeo); his guest in Lombardy until 1605.",
      "di lì a poco, però, si trasferì a Pavia su istanza del cardinale Federico Borromeo", src=dbi,
      extra_sources=[S("Si trattenne in Lombardia fino al 1605, ospite di Borromeo", dbi)]),
    E("milan", 1603, 1605, "appointment", "long_term", "approximate",
      "English and Italian Wikipedia say he moved to Milan to work for Federico Borromeo.",
      "In 1603-1604, he moved to Milan where he worked for Federico Borromeo", notes="Treccani names Pavia as his base."),
    E("orvieto", 1605, 1614, "final_residence", "long_term", "well_documented",
      "Back in Orvieto, working for the cathedral (1610-14); still alive in December 1622 per a notarial act.",
      "Dopo il soggiorno lombardo, rientrò a Orvieto, per attendere ad altri lavori per il duomo (1610-14)", src=dbi),
])

it, dbi = IT("Guglielmo Caccia"), TR("caccia-guglielmo-detto-il-moncalvo")
save("moncalvo", [
    E("moncalvo", 1593, 1605, "workshop", "long_term", "well_documented",
      "Bought a house at Moncalvo (10 December 1593), the first sure sign of his move there; property dealings 1602, 1604.",
      "Il 10 dic. 1593 il C. acquista una casa in Moncalvo, ed è questo il primo indizio sicuro del suo trasferimento", src=dbi),
    E("bologna", 1595, 1595, "uncertain_presence", "temporary", "approximate",
      "Stylistic change suggesting a trip to Bologna to see the young Carracci's works.",
      "probabilmente determinato da un viaggio a Bologna", src=dbi, sq="circa", eq="circa"),
    E("turin", 1605, 1608, "appointment", "long_term", "well_documented",
      "Worked for Charles Emmanuel I in Turin with Federico Zuccari (Grand Gallery, Palazzo Madama, Viboccone; payments 1605 - June 1608).",
      "Tra il 1605-1607 dipinse la galleria di Palazzo Reale di Torino voluta da Carlo Emanuele I", src=it,
      extra_sources=[S("Non è che il primo di una lunga serie di pagamenti torinesi che dureranno per tutto il 1606 e il 1607 e si esauriranno solo con il giugno 1608.", dbi)]),
    E("chieri", 1606, 1606, "temporary_visit", "temporary", "approximate",
      "Stayed at Chieri (frescoes and canvases in San Domenico).", "Il pittore soggiornò a Chieri attorno al 1606", src=it, sq="circa", eq="circa"),
    E("moncalvo", 1608, 1613, "workshop", "long_term", "approximate", "Back at Moncalvo.",
      "Dopo il 1608 i termini di riferimento per la biografia del C., tornato a Moncalvo", src=dbi, sq="after", date_basis="inferred"),
    E("novara", 1613, 1615, "professional_activity", "long_term", "well_documented",
      "Painted the apse vault, dome and choir of San Marco, Novara (October 1613 - April 1615).",
      "Marco a Novara e il coro di questa stessa chiesa furono compiuti tra l'ottobre del 1613 e l'aprile del 1615", src=dbi, location_basis="inferred"),
    E("pavia", 1614, 1619, "long_term_residence", "long_term", "well_documented",
      "Lived in Pavia, where he already owned a house (sibyls in Santa Maria di Canepanova; Sant'Anna for the Carmine, 1618).",
      "Tra il 1614 e il 1619 Guglielmo Caccia risiedette a Pavia, dove l'artista era già proprietario di una casa", src=it),
    E("milan", 1617, 1617, "documented_presence", "temporary", "well_documented",
      "In Milan (receipt of 28 November 1617 for a dome).", "Alla fine del 1617 lo sappiamo a Milano", src=dbi),
    E("monza", 1619, 1619, "temporary_visit", "temporary", "well_documented",
      "Temporarily in Monza (Beheading of the Baptist in the cathedral).",
      "la presenza a Monza dell'artista è ricordata nel 1619 dal Borsieri", src=dbi),
    E("moncalvo", 1619, 1625, "final_residence", "long_term", "well_documented",
      "Returned home at the end of 1619, working with his daughter Orsola Maddalena; founded an Ursuline convent; died at Moncalvo on 13 November 1625.",
      "dopo il ritorno in patria sul finire del 1619", src=dbi,
      extra_sources=[S("La morte del C. è registrata nei libri parrocchiali di Moncalvo in data 13 nov. 1625", dbi)]),
], curator_notes="Chapels at the Sacro Monte di Crea (c. 1590) and many Piedmontese altarpieces are works, not dated stays.")

it, dbi = IT("Giovanni Battista Paggi"), TR("giovanni-battista-paggi")
save("paggi", [
    E("aulla", 1581, 1581, "exile", "temporary", "approximate",
      "Banished from Genoa for killing a nobleman (1581 per Treccani; 1579 per Wikipedia), fled first to Aulla in Lunigiana.",
      "fuggì prima ad Aulla, in Lunigiana, e poi a Pisa", src=dbi,
      extra_sources=[S("fu bandito da Genova nel 1579, all'età di venticinque anni, per rifugiarsi ad Aulla sul Magra", it)]),
    E("pisa", 1581, 1581, "exile", "temporary", "approximate",
      "Then in Pisa, where he met Isabella d'Appiano, who introduced him to the Florentine court.",
      "e poi a Pisa, dove conobbe Isabella d’Appiano", src=dbi),
    E("florence", 1581, 1599, "workshop", "long_term", "well_documented",
      "In exile in Florence, welcomed by Francesco I; Accademia del Disegno (1583, 1595-96); altarpieces for Florence, Pistoia, Lucca and Pisa.",
      "Trasferitosi a Firenze, «dove fu benignamente accolto dal granduca Francesco I»", src=dbi, sq="circa",
      extra_sources=[S("Nel 1583 fu iscritto all’Accademia del disegno di Firenze", dbi)]),
    E("genoa", 1590, 1591, "temporary_visit", "temporary", "well_documented",
      "Back in Genoa briefly as the guest of Giovanni Andrea Doria (October 1590 - February 1591).",
      "I contatti con la sua città natale ripresero a partire dal 1590, quando l'artista rientrò in città per un breve periodo ospite della famiglia Doria.", src=it,
      extra_sources=[S("Tra l’ottobre 1590 e il febbraio dell’anno seguente", dbi)]),
    E("genoa", 1599, 1627, "final_residence", "long_term", "well_documented",
      "Pardoned, returned to Genoa for good (1599), still working for Tuscan patrons; died there on 12 March 1627.",
      "Nel 1599 Paggi rientrò definitivamente a Genova", src=dbi,
      extra_sources=[S("Genova, 12 marzo 1627", it)]),
])

# ---- Baroque -------------------------------------------------------------------------------------------------
it, dbi = IT("Giovanni De Gregorio (pittore)"), TR("giovanni-de-gregorio")
save("pietrafesa", [
    E("naples", 1595, 1601, "education", "long_term", "well_documented",
      "Apprenticed at fifteen to Fabrizio Santafede in Naples (notarial act of September 1595).",
      "Compì il suo apprendistato pittorico a Napoli presso la bottega di Fabrizio Santafede, del quale fu allievo tra il 1595 e il 1601", src=dbi),
    E("pignola", 1637, 1637, "long_term_residence", "temporary", "approximate",
      "His son was born at Pignola (then Vignola) around 1637.",
      "dopo la nascita del figlio a Vignola (1637 ca., oggi Pignola)", src=it, sq="circa", eq="circa", location_basis="inferred"),
    E("satriano-di-lucania", 1637, 1656, "final_residence", "long_term", "approximate",
      "Retired to his native Pietrafesa (now Satriano di Lucania), where he lived until his death in 1656.",
      "si ritira a Pietrafesa, dove vive fino alla morte avvenuta nell'anno 1656.", src=it, sq="after",
      notes="English Wikipedia has him die of plague at Pignola; Treccani has him buried in Pignola's parish church."),
], curator_notes="Active 1608-53 across Basilicata, the Principato Citra and northern Calabria; the altarpieces (Potenza, Abriola, Pietrapertosa and elsewhere) are works, not dated stays.")

it, dbi = IT("Giovanni Martinelli (pittore)"), TR("giovanni-martinelli")
save("giovanni-martinelli", [
    E("florence", 1621, 1625, "education", "long_term", "well_documented",
      "Pupil of Jacopo Ligozzi in Florence; first documented there in 1621, as a witness at the Accademia del Disegno.",
      "Martinelli started his apprenticeship in the studio of Jacopo Ligozzi in Florence and stayed there until 1625.", sq="by",
      extra_sources=[S("nel 1621 fu chiamato a testimoniare in una causa civile all’Accademia del disegno di Firenze", dbi)]),
    E("rome", 1625, 1636, "uncertain_presence", "long_term", "disputed",
      "After leaving Ligozzi his traces are lost; a stay in Rome has been supposed from Caravaggesque echoes in his work, without documents.",
      "si è pensato che si fosse trasferito a Roma, ipotesi non basata su dati di fatto", src=it, sq="circa", eq="circa",
      extra_sources=[S("lascia supporre un suo viaggio e soggiorno a Roma, e forse altrove", dbi),
                     S("probabile soggiorno romano, da collocarsi nella seconda metà degli anni Venti", dbi)]),
    E("florence", 1636, 1659, "workshop", "long_term", "well_documented",
      "Settled in Florence (Accademia del Disegno 1636, academician 1637; Certosa del Galluzzo; Tribute Money in the Uffizi, 1650); died there in 1659.",
      "Da questo momento il M. risulta ormai stabilito a Firenze", src=dbi,
      extra_sources=[S("Il M. morì a Firenze nel 1659", dbi)]),
], associations=[A("grosseto", 1622, "commission", "Lost works for San Leonardo, Grosseto, ordered by Fra Francesco Dell'Antella.",
                   "commissioned him in 1622 a number of works (now lost) for the church of San Leonardo in Grosseto")],
   curator_notes="Works for Pescia (1632) and Pistoia (1655) are commissions.")

it, dbi = IT("Paolo Finoglio"), TR("paolo-finoglio")
save("finoglio", [
    E("lecce", 1610, 1623, "workshop", "long_term", "approximate",
      "Present in Lecce from around 1610, probably with his own workshop (Stories of Abraham, San Giovanni d'Aymo); married there before May 1623.",
      "Intorno al 1610 è attestata la sua presenza a Lecce, dove probabilmente ebbe una sua bottega", src=it, sq="circa",
      extra_sources=[S("Nel capoluogo salentino il F. stabilì la propria residenza per un lungo periodo", dbi)]),
    E("naples", 1626, 1634, "workshop", "long_term", "well_documented",
      "In Naples (Circumcision for the Certosa di San Martino, paid May 1626; chapel of St Martin, 1631).",
      "Intorno al 1626 Finoglio fece ritorno a Napoli.", src=it, sq="by",
      extra_sources=[S("Si trasferì a Napoli qualche tempo dopo, considerato che soltanto tre anni dopo, nel maggio 1626", dbi)],
      notes="Treccani argues for a move soon after May 1623."),
    E("conversano", 1635, 1645, "appointment", "long_term", "well_documented",
      "Settled at Conversano at the court of Count Giangirolamo II Acquaviva (resident by January 1635); the Gerusalemme liberata cycle; died suddenly in 1645.",
      "Nel gennaio 1635 il suo nome compare in un documento notarile stipulato a Conversano, dove il F. viene detto residente", src=dbi, sq="by",
      extra_sources=[S("Intorno al 1635 il Finoglio si stabilì a Conversano presso la corte di Giangirolamo II Acquaviva d'Aragona", it)]),
], curator_notes="Paintings for Lauria, Montesarchio, Airola and the Buen Retiro in Madrid were sent, not stays.")

dbi = TR("paolo-falconieri")
save("paolo-falconieri", [
    E("rome", 1634, 1704, "long_term_residence", "long_term", "well_documented",
      "Born in Rome to a Florentine family; based there as the Medici's Roman correspondent and art adviser (lens experiments 1664-65; Tuscan students from 1672); died there on 13 March 1704.",
      "Paolo Falconieri was born in Rome on 24 March 1634", date_basis="inferred",
      extra_sources=[S("Falconieri died in Rome on 13 March 1704 and was buried in the vault built by his family in the choir of the church of San Giovanni dei Fiorentini.")]),
    E("london", 1668, 1669, "journey", "temporary", "approximate",
      "With Lorenzo Magalotti, presented the Accademia del Cimento's report to the Royal Society, on Prince Cosimo's journey through Spain, Portugal, Holland, England and France.",
      "selected in 1668 to accompany the secretary Lorenzo Magalotti in presenting to the Royal Society in London"),
], excluded=[{"place_id": None, "reason": "Spain, Portugal, Holland and France on Prince Cosimo's 1668-69 journey are named only as countries.",
              "sources": [{"url": None, "excerpt": "Between 1668 and 1669, he accompanied Prince Cosimo on a journey through Spain, Portugal, Holland, England and France"}]}],
   curator_notes="Gentleman of the chamber to Prince Cosimo; his Florentine projects (Palazzo Pitti model 1681, Palazzo Pucci c. 1690) are designs and need not imply residence.")

it, dbi = IT("Baccio del Bianco"), TR("baccio-del-bianco")
save("baccio-del-bianco", [
    E("florence", 1612, 1620, "education", "long_term", "approximate",
      "Studied painting under Giovanni Bilivert in his native Florence.", "He studied painting under Giovanni Bilivert from 1612 to 1620.", location_basis="inferred"),
    E("bratislava", 1620, 1622, "professional_activity", "long_term", "approximate",
      "Assisted Giovanni Pieroni on a fortress at Pressburg (Bratislava).",
      "In 1620 he visited Germania and travelled to the Hungary, where he assisted Giovanni de Galliano Pieroni (1586–1654) in construction of a fortress in Pressburg (now Bratislava).",
      notes="Treccani has him leave Florence with Pieroni only in spring 1622."),
    E("vienna", 1622, 1622, "journey", "temporary", "approximate", "In Vienna, in the service of Emperor Ferdinand II.", "In 1622 he went to Vienna"),
    E("prague", 1622, 1625, "professional_activity", "long_term", "well_documented",
      "Sent by Pieroni to Prague, living in Hradčany; frescoes in the Wallenstein Palace.",
      "Nel 1622-23 il Pieroni lo inviò insieme al Boccacci a Praga", src=dbi, eq="circa",
      extra_sources=[S("Non si conosce la data precisa della partenza del D. da Praga (sett. 1625 o 1626?)", dbi)]),
    E("milan", 1625, 1625, "temporary_visit", "temporary", "approximate",
      "A stop in Milan on the way home.", "Dopo una sosta a Milano il D. tornò a Firenze", src=dbi, sq="circa", eq="circa"),
    E("florence", 1625, 1650, "appointment", "long_term", "well_documented",
      "Back in Florence, opening a school of perspective and architecture (Viviani was a pupil); Casa Buonarroti (1628); festival designer and engineer of the Parte Guelfa from 1637.",
      "was back in Florence in 1625",
      extra_sources=[S("Dopo una sosta a Milano il D. tornò a Firenze", dbi)]),
    E("livorno", 1626, 1627, "professional_activity", "temporary", "well_documented",
      "In Livorno as a fortifications expert.", "il D. fu nel 1626-27 a Livorno", src=dbi),
    E("prato", 1647, 1650, "professional_activity", "temporary", "approximate",
      "Rebuilt the interior of San Domenico, Prato, after the lightning strike of 1647.",
      "dopo aver condotto a buon punto la ricostruzione dell'interno della chiesa di S.", src=dbi, location_basis="inferred", date_basis="inferred"),
    E("genoa", 1650, 1650, "journey", "temporary", "well_documented",
      "Stopped in Genoa with the Spinola on his way to Spain.", "con una sosta a Genova in casa Spinola", src=dbi),
    E("madrid", 1651, 1657, "appointment", "long_term", "well_documented",
      "Stage designer to Philip IV (Calderón's La fiera, el rayo y la piedra 1652, Andrómeda y Perseo 1653); died in the Buen Retiro palace on 29 June 1657.",
      "A Madrid fece scenografie per commedie", src=it,
      extra_sources=[S("morì nel palazzo del Retiro, a Madrid", dbi)],
      notes="Italian Wikipedia has him called to Spain in 1650 and dying in 1656; Treccani gives 29 June 1657."),
], curator_notes="Fortress projects for Prato and Pistoia (1642) are designs.")

it, dbi = IT("Ercole Ferrata"), TR("ercole-ferrata")
save("ercole-ferrata", [
    E("genoa", None, 1637, "education", "long_term", "well_documented",
      "Placed as a youth with the sculptor Tommaso Orsolino in Genoa, whose pupil and collaborator he became.",
      "si trasferì da giovane a Genova dove divenne allievo e collaboratore di Tommaso Orsolino", src=it, eq="before"),
    E("naples", 1637, 1645, "workshop", "long_term", "well_documented",
      "Sailed to Naples, where he was by 1637, working with Fanzago and Finelli (Annunziata 1641, San Giovanni a Carbonara 1643).",
      "si imbarcò alla volta di Napoli, dove certamente già si trovava nel 1637", src=dbi, sq="by",
      extra_sources=[S("Ancora documentato a Napoli nel 1645", dbi)]),
    E("l-aquila", 1645, 1647, "professional_activity", "long_term", "approximate",
      "Moved to L'Aquila at the call of a local merchant; spent some months in Rome meanwhile.",
      "il F. si trasferì quindi a L'Aquila, chiamatovi da un mercante locale", src=dbi),
    E("rome", 1647, 1686, "workshop", "long_term", "well_documented",
      "Settled in Rome by 1647: pupil of Algardi, then collaborator of Bernini; own workshop from c. 1659; directed the Medici academy with Ciro Ferri (1673); died there on 11 July 1686.",
      "entro il 1647, vi si trasferì definitivamente", src=dbi, sq="by",
      extra_sources=[S("Il F. morì a Roma l'11 luglio 1686", dbi)]),
    E("florence", 1677, 1677, "journey", "temporary", "well_documented",
      "Recalled to Florence to unpack the Grand Duke's antique sculptures sent from Rome.",
      "Ercole Ferrata was recalled to Florence to unpack and see to them."),
    E("val-d-intelvi", 1685, 1685, "journey", "temporary", "well_documented",
      "Last journey to his native Pellio, returning to Rome early in 1686.",
      "proprio nel dicembre 1685 è documentato l'ultimo viaggio a Pellio", src=it, place_name="Pellio"),
], curator_notes="Statues for Siena Cathedral (1668-74) and the Ericeira fountain in Lisbon were made in Rome.")

it, dbi = IT("Nicola Sabbatini"), TR("nicolo-nicola-sabbatini")
save("sabbatini", [
    E("pesaro", 1613, 1654, "appointment", "long_term", "well_documented",
      "Ducal architect in his native Pesaro (harbour 1613; Paggeria 1615-16; festivals of 1621; Teatro del Sole 1637); died there on 25 December 1654.",
      "Per il progetto delle opere di ripristino del porto di Pesaro, dopo la rovinosa alluvione nel 1612, Francesco Maria II incaricò nel 1613", src=dbi,
      extra_sources=[S("Sabbatini morì a Pesaro il 25 dicembre 1654", dbi)]),
], curator_notes="His stagecraft manual was reprinted at Ravenna in 1638; a publication, not a stay.")

# ---- Eighteenth century --------------------------------------------------------------------------------------
it, dbi = IT("Giuseppe Bernardino Bison"), TR("giuseppe-bernardino-bison")
save("bison", [
    E("brescia", None, 1779, "childhood", "long_term", "well_documented",
      "His family moved to Brescia when he was a child; first trained there with Romani and Gandini.",
      "la famiglia si trasferì a Brescia quando il B. era ancora bambino", src=dbi, eq="before"),
    E("venice", 1779, 1789, "education", "long_term", "well_documented",
      "Studied with Antonio Maria Zanetti the Younger and at the Venetian Academy (1779-89); friend of Gian Antonio Selva.",
      "Frequentò l'Accademia dal 1779 al 1789", src=dbi,
      extra_sources=[S("La famiglia si stabilì poi a Venezia", dbi)]),
    E("ferrara", 1787, 1787, "professional_activity", "temporary", "well_documented",
      "Followed Selva to Ferrara to decorate Palazzo Bottoni.", "tanto da seguirlo nel 1787 a Ferrara e ricevere l'incarico di decorare palazzo Bottoni.", src=it),
    E("padua", 1787, 1792, "professional_activity", "long_term", "approximate",
      "In Padua with the scene designer Antonio Mauro (Obizzi theatre; Catajo 1790; Palazzo Maffetti-Manzoni 1792).",
      "Nello stesso anno Giuseppe Bernardino Bison è documentato anche a Padova", src=it,
      extra_sources=[S("Sempre in Padova è documentata nel, 1792, la decorazione di Palazzo Maffetti-Manzoni", it)]),
    E("treviso", 1793, 1793, "professional_activity", "temporary", "well_documented",
      "Work took him to Treviso (after the Trevigiano, 1791).", "nel 1793 a Treviso", src=dbi),
    E("treviso", 1798, 1800, "professional_activity", "temporary", "approximate",
      "Painted the Chariot of the Sun in Selva's Casino Soderini, Treviso.", "nel Casino Soderini a Treviso, ove dipinge il Carro del Sole", src=it, location_basis="inferred"),
    E("venice", 1798, 1800, "professional_activity", "long_term", "well_documented",
      "Frescoes in Palazzo Dolfin Manin, Venice, with Selva.",
      "From 1798 to 1800, he collaborated with Selva on decorations at the Palazzo Dolfin Manin in Venice."),
    E("zadar", 1807, 1807, "professional_activity", "temporary", "well_documented", "Work took him to Zara.", "nel 1807 a Zara e a Trieste", src=dbi),
    E("trieste", 1807, 1807, "professional_activity", "temporary", "well_documented",
      "Work took him to Trieste (sets for the Teatro Nuovo).", "nel 1807 a Zara e a Trieste", src=dbi),
    E("gorizia", 1810, 1811, "professional_activity", "temporary", "well_documented",
      "In Gorizia, working for the Teatro Nuovo.", "nel 1810-11 a Gorizia", src=dbi),
    E("milan", 1831, 1844, "final_residence", "long_term", "well_documented",
      "In Milan from 1831, supplying paintings to a dealer; exhibited at Brera; died there poor on 24 August 1844.",
      "nel 1831 a Milano, dove si impegnò a consegnare annualmente una certa quantità di dipinti", src=dbi,
      extra_sources=[S("morì povero, a Milano, il 24 ag. 1844", dbi)]),
], curator_notes="Most of his career falls after 1799; the episodes are kept for completeness.")

it, dbi = IT("Giovanni Cadioli"), TR("giovanni-cadioli")
save("cadioli", [
    E("mantua", 1748, 1767, "appointment", "long_term", "well_documented",
      "Painter and civil architect of the ducal theatres of his native Mantua (1748); founded its Academy of Fine Arts (1752); published the first guide to Mantua (1763); died there on 10 September 1767.",
      "Nel 1748 gli fu conferita la carica di Pittore ed Architetto civile dei Regi Ducali Teatri di Mantova.", src=it,
      extra_sources=[S("L'artista morì a Mantova il 10 sett. 1767", dbi)]),
], curator_notes="Altarpieces for Nuvolato and Gazzuolo/Gazoldo parishes are works.")

it, dbi = IT("Sebastiano Ceccarini"), TR("sebastiano-ceccarini")
save("ceccarini", [
    E("rome", 1724, 1729, "education", "long_term", "well_documented",
      "Followed Francesco Mancini to Rome and studied in his workshop.",
      "From 1724, when he followed Mancini to Rome, his movements are documented.",
      extra_sources=[S("His first stay in the city, which coincided with a long period of study, ended in 1729")]),
    E("rome", 1731, 1735, "workshop", "long_term", "well_documented",
      "Back in Rome (February 1731 - March 1735).", "fu a Roma dal febbraio 1731 al marzo 1735", src=dbi),
    E("pesaro", 1735, 1738, "journey", "temporary", "approximate",
      "Study tour from March 1735: Pesaro, Urbino, Perugia, Bologna, Venice and Florence.",
      "quando intraprese un viaggio di istruzione a Pesaro, Urbino, Perugia, Bologna, Venezia, Firenze", src=dbi),
    E("urbino", 1735, 1738, "journey", "temporary", "approximate", "Same study tour: Urbino.",
      "quando intraprese un viaggio di istruzione a Pesaro, Urbino, Perugia, Bologna, Venezia, Firenze", src=dbi),
    E("perugia", 1735, 1738, "journey", "temporary", "approximate", "Same study tour: Perugia.",
      "quando intraprese un viaggio di istruzione a Pesaro, Urbino, Perugia, Bologna, Venezia, Firenze", src=dbi),
    E("bologna", 1735, 1738, "journey", "temporary", "approximate", "Same study tour: Bologna.",
      "quando intraprese un viaggio di istruzione a Pesaro, Urbino, Perugia, Bologna, Venezia, Firenze", src=dbi),
    E("venice", 1735, 1738, "journey", "temporary", "approximate", "Same study tour: Venice.",
      "quando intraprese un viaggio di istruzione a Pesaro, Urbino, Perugia, Bologna, Venezia, Firenze", src=dbi),
    E("florence", 1738, 1738, "documented_presence", "temporary", "well_documented",
      "End of the study tour: married Candida Marini in Florence on 14 October 1738.",
      "Venezia e Firenze, e lì sposò Candida Marini, romana, il 14 ottobre 1738.", src=it),
    E("rome", 1744, 1754, "workshop", "long_term", "well_documented",
      "Again in Rome (portraits of Cardinal Spada, the Cardinal of York).", "and from 1744 to 1754"),
    E("fano", 1755, 1783, "final_residence", "long_term", "well_documented",
      "From 1755 divided his time between Rome and his native Fano, with longer stays in Fano (copies and restoration of Domenichino's frescoes, 1757-62); died there on 26 August 1783.",
      "Dal 1755 in poi i suoi soggiorni si divisero tra Roma e Fano", src=dbi,
      extra_sources=[S("Morì a Fano il 26 ag. 1783", dbi)]),
    E("rome", 1771, 1771, "documented_presence", "temporary", "well_documented",
      "In Rome, writing to Fano's magistrates for honorary citizenship.", "Nel 1771 il C. era a Roma", src=dbi),
])

it, dbi = IT("Giuseppe Maria Soli"), TR("giuseppe-maria-soli")
save("giuseppe-maria-soli", [
    E("bologna", 1758, 1770, "education", "long_term", "well_documented",
      "Taken into Count Carlo Cesare Malvasia's house in Bologna at twelve and trained at the Accademia Clementina (prizes 1766-70).",
      "Dopo essere stato presentato nel 1758 al conte Carlo Cesare Malvasia di Bologna", src=it),
    E("rome", 1770, 1784, "education", "long_term", "well_documented",
      "Studied at the Accademia di San Luca in Rome on a Modenese stipend, also designing (church at Carbognano; festivities in Palazzo Gentili, 1781).",
      "nel 1770, di trasferirsi a Roma", src=dbi,
      extra_sources=[S("Durante il soggiorno romano, protratto fino al 1784", dbi)]),
    E("modena", 1784, 1810, "appointment", "long_term", "well_documented",
      "Recalled to Modena by Ercole III to found and direct the new drawing school (Accademia Atestina); Porta Sant'Agostino (1789-91); served the French republic (1796-).",
      "incarico che mantenne fino a quando non fu richiamato a Modena nel 1784.", src=it),
    E("milan", 1801, 1801, "journey", "temporary", "well_documented",
      "Called to Milan to examine Antolini's Foro Bonaparte project.", "Nel 1801 venne chiamato a Milano per far parte della commissione", src=dbi),
    E("venice", 1810, 1814, "appointment", "long_term", "well_documented",
      "In Venice, replacing Antolini on the Procuratie Nuovissime for Napoleon.", "In tal ruolo, nello stesso anno raggiunse Venezia", src=dbi),
    E("modena", 1814, 1822, "final_residence", "long_term", "well_documented",
      "Recalled from Venice as architect to the restored duke (September 1814); died in Modena on 20 October 1822.",
      "Richiamato da Venezia (col figlio Gusmano) dal nuovo arciduca di Modena, Soli riassunse già nel settembre del 1814", src=dbi,
      extra_sources=[S("Morì a Modena il 20 ottobre 1822.", dbi)]),
])

it = IT("Domenico Antonio Vaccaro")
save("domenico-antonio-vaccaro", [
    E("naples", 1696, 1745, "workshop", "long_term", "well_documented",
      "Painter, sculptor and architect in Naples: with his father Lorenzo (1696; equestrian Philip V, 1702-5); San Gennaro reliefs (1709-19); Montecalvario (1718-24); Palazzo Tarsia (1732-39); Santa Chiara cloister (1739-42); lived in Palazzo Magnocavallo from 1724 until his death in 1745.",
      "Dal 1724 fino alla sua morte abitò nel palazzo di Magnocavallo, che l'architetto stesso rifece.", src=it, location_basis="inferred",
      extra_sources=[S("Il 16 marzo 1696 insieme al padre lavorò al baldacchino d'argento presso la chiesa di Santa Maria Donnalbina.", it),
                     S("Vaccaro morì il 5 luglio 1745", it)]),
    E("portici", 1734, 1734, "professional_activity", "temporary", "approximate",
      "Worked on Nicola Morcaldi's villa at Portici.", "alla villa di Nicola Morcaldi a Portici", src=it, location_basis="inferred"),
    E("portici", 1740, 1740, "professional_activity", "temporary", "well_documented",
      "Again at Portici, rebuilding the parish church of the Natività di Maria Vergine.",
      "Nel 1740 è nuovamente a Portici impegnato nel rifacimento della parrocchia della Natività di Maria Vergine.", src=it),
], curator_notes="No Treccani entry. Paintings for Marigliano and Montevergine and the abbey palace at Loreto (Mercogliano) are commissions.")

it, dbi = IT("Domenico Cerato"), TR("domenico-cerato")
save("cerato", [
    E("vicenza", None, 1733, "education", "long_term", "approximate",
      "Schooled by the Jesuits in Vicenza.", "Studiò a Vicenza, nelle scuole dei gesuiti", src=dbi, eq="before"),
    E("padua", 1733, 1734, "education", "long_term", "well_documented",
      "Enrolled at the Padua seminary.", "nell'anno scolastico 1733-1734 figura iscritto al seminario di Padova", src=dbi),
    E("vicenza", 1749, 1759, "workshop", "long_term", "well_documented",
      "Settled in Vicenza after inheriting from his father; active as an architect in the city and province from 1749 (Palazzo Civena Trissino extension, 1750).",
      "Dal 1749 è attivo come architetto a Vicenza e nella provincia, lavorando soprattutto per gli ordini religiosi.", src=it),
    E("montegalda", 1759, 1763, "long_term_residence", "long_term", "approximate",
      "After controversies in Vicenza, accepted the hospitality of his friend Giuseppe Toaldo, archpriest of Montegalda from 1759.",
      "tornò utile al C. accettare l'ospitalità dell'astronomo e meteorologo Giuseppe Toaldo", src=dbi, sq="after", location_basis="inferred", date_basis="inferred"),
    E("vicenza", 1763, 1765, "long_term_residence", "long_term", "well_documented",
      "Returned to Vicenza as a boarder with the Somaschi.", "ritorna, pensionante presso i somaschi, nella sua Vicenza", src=dbi),
    E("padua", 1766, 1792, "appointment", "long_term", "well_documented",
      "Followed Toaldo to Padua (1766): observatory in the Castelvecchio tower (1767-77); school of architecture (1769-71) and university chair (1771); Prato della Valle (1775); civic hospital; died there on 30 May 1792.",
      "In 1766 Cerato moved to Padua at the invitation of the astronomer Giuseppe Toaldo.",
      extra_sources=[S("Il C. mori in Padova il 30 maggio 1792", dbi)]),
], curator_notes="The Rovigo seminary and works at Schio and Abano are designs, not stays.")
