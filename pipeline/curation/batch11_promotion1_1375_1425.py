"""Promotion batch 1: artists active c. 1375-1425 (the coverage trough). Curated 2026-12-03.

Selected from the automatic tier (ranked by sitelinks, see data/reports/promotion-batch1-1375-1425.md)
for a representative spread of regions and disciplines; Jacopo della Quercia and Gherardo Starnina
were added directly (missed by the category scans). Curated records replace the automatic ones by QID.
Rules as before; movable works sent elsewhere are associations.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save, wp

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")

# ---- Florence and Tuscany ---------------------------------------------------------------------------
save("masolino", [
    E("florence", 1403, 1407, "education", "long_term", "inferred",
      "May have assisted Ghiberti in Florence.", "He may have been an assistant to Ghiberti in Florence between 1403 and 1407."),
    E("florence", 1423, 1425, "workshop", "long_term", "well_documented",
      "Joined the Florentine Arte dei Medici e Speziali; Brancacci Chapel with Masaccio from 1424.",
      "In 1423, he joined the Florentine guild Arte dei Medici e Speziali", eq="before", date_basis="inferred",
      extra_sources=[S("nel gennaio del 1423, si immatricola nell'Arte dei Medici e Speziali", IT("Masolino da Panicale"))]),
    E("buda", 1425, 1427, "appointment", "long_term", "confirmed",
      "In Hungary under the patronage of the condottiere Pipo of Ozora.",
      "including a trip to Hungary from September 1425 to July 1427 under the patronage of Pipo of Ozora", place_name="Hungary",
      location_basis="inferred", notes="The source says 'Hungary'; mapped to Buda. Pipo of Ozora's seat was at Ozora."),
    E("rome", 1428, 1431, "professional_activity", "unknown", "approximate",
      "Santa Maria Maggiore altarpiece for Martin V's family chapel (and Roman frescoes).",
      "He was selected by Pope Martin V (Oddone Colonna) on the return of the papacy to Rome in 1420 to paint the altarpiece for his family chapel in the Basilica of Santa Maria Maggiore",
      sq="circa", eq="circa", date_basis="inferred", location_basis="inferred",
      notes="The cited sentence does not date his work in Rome; placed after the Hungarian stay as an approximation."),
], curator_notes="Birthplace Panicale (Umbria) is a later tradition: the Panicale archive was lost and its birth register starts only in 1576. Death c. 1440/1447.")

save("lorenzo-monaco", [
    E("florence", 1390, 1425, "long_term_residence", "long_term", "confirmed",
      "Novice (1390) then monk at the Camaldolese monastery of Santa Maria degli Angeli, Florence, where he painted and illuminated.",
      "Nel 1390 entrò come novizio nel monastero fiorentino camaldolese di Santa Maria degli Angeli, dove prese i voti nel 1391.", src=IT("Lorenzo Monaco"),
      eq="circa", extra_sources=[S("a Sienese painter and miniaturist of the late Gothic to early Renaissance age, active principally in Florence")]),
], curator_notes="Born in Siena or Florence (c. 1370).")

src = IT("Agnolo Gaddi")
save("agnolo-gaddi", [
    E("rome", 1369, 1369, "professional_activity", "temporary", "confirmed",
      "First document: working in Rome with his brother Giovanni and Giovanni da Milano.",
      "il primo documento che lo ricorda, datato 2 ottobre 1369, lo vede lavorare a Roma col fratello maggiore Giovanni", src=src),
    E("prato", 1391, 1395, "professional_activity", "long_term", "well_documented",
      "Palazzo Datini decoration and the Sacro Cingolo chapel frescoes (1392-1395) in Prato.",
      "Nel 1391 Agnolo Gaddi ottenne (insieme a Niccolò di Pietro Gerini) un'importante commessa di lavoro a Prato", src=src,
      extra_sources=[S("Nel ciclo di affreschi con le Storie della Vergine e del Sacro Cingolo (1392-1395)", src)]),
    E("florence", 1394, 1396, "final_residence", "long_term", "well_documented",
      "Back in Florence (San Miniato al Monte, the Cathedral); died there 1396.", "Nel 1394 infatti era di nuovo presente a Firenze", src=src, extra_sources=[WD("P20")]),
], associations=[A("florence", 1375, "commission", "Polyptych for Santa Maria Novella (now Parma).", "il polittico datato 1375 con la Madonna in trono col Bambino e santi, destinato alla chiesa domenicana di Santa Maria Novella", src=src)])

src = IT("Nanni di Banco")
save("nanni-di-banco", [
    E("florence", 1405, 1421, "workshop", "long_term", "confirmed",
      "Guild member (1405); Porta della Mandorla, Orsanmichele niches (Quattro Santi Coronati), cupola model with Brunelleschi and Donatello (1419); died 1421.",
      "He joined the stonemasons' and woodworkers' guild (arte dei maestri di pietra e legname) in 1405",
      extra_sources=[S("Nel 1419 insieme a Brunelleschi e Donatello realizzò un modello perduto della cupola di Santa Maria del Fiore.", src)], location_basis="inferred"),
], curator_notes="Birth c. 1374 (English Wikipedia) or 1380/1390 (Italian Wikipedia).")

save("niccolo-lamberti", [
    E("florence", 1391, 1415, "workshop", "long_term", "well_documented",
      "Florence Cathedral works (Porta della Mandorla by 1391; St Mark, 1408); Baptistery doors competition (1401); married in Florence (1392).",
      "By 1391 he was working on the Porta della Mandorla of the Florence Cathedral.", sq="by", location_basis="inferred",
      extra_sources=[S("Little is known about his life other than that he was married in Florence in 1392.")]),
    E("venice", 1415, 1425, "long_term_residence", "long_term", "well_documented",
      "Moved to Venice, joined by his son Piero; exported Tuscan sculpture to Venice (San Marco).",
      "Nel 1415 Niccolò si trasferì a vivere e lavorare a Venezia, dove lo raggiunse presto il figlio.", src=IT("Niccolò di Piero Lamberti"),
      eq="circa", date_basis="inferred", notes="Death c. 1425 (Italian Wikipedia) vs 1451 (English Wikipedia, Wikidata)."),
])

save("spinello-aretino", [
    E("arezzo", 1360, 1384, "workshop", "long_term", "well_documented",
      "Painting many frescoes in and near Arezzo.", "Between 1360 and 1384 he was occupied in painting many frescoes in and near Arezzo"),
    E("florence", 1384, 1391, "long_term_residence", "long_term", "well_documented",
      "Returned to Florence after the sack of Arezzo; San Miniato sacristy (1387-1388).", "After the sack of Arezzo in 1384 Spinello returned to Florence",
      eq="circa", date_basis="inferred"),
    E("pisa", 1391, 1392, "professional_activity", "temporary", "confirmed",
      "Six frescoes in the Camposanto (paid 270 gold coins).", "In 1391/92 Spinello was painting six frescoes, which still remain on the south wall of the Pisan Campo Santo"),
    E("siena", 1407, 1408, "professional_activity", "temporary", "well_documented",
      "Frescoes in a chapel of the Palazzo Pubblico.", "frescoes painted in 1407-1408 on the walls and vault of a chapel in the municipal buildings of Siena", location_basis="inferred"),
], curator_notes="Born at Capolona near Arezzo (Italian Wikipedia) c. 1350; died in Arezzo in 1410.")

save("cennini", [
    E("florence", None, None, "education", "long_term", "well_documented",
      "Pupil of Agnolo Gaddi for about twelve years (by his own account).", "fu allievo, per una dozzina d'anni, di Agnolo Gaddi, come egli stesso ebbe a scrivere nel suo Libro dell'Arte",
      src=IT("Cennino Cennini"), location_basis="inferred"),
    E("padua", 1398, 1398, "long_term_residence", "long_term", "well_documented",
      "Certainly in Padua for some years by 1398.", "Nel 1398, Cennino è sicuramente a Padova da alcuni anni.", src=IT("Cennino Cennini"), sq="by", eq="at_least"),
], curator_notes="Author of the Libro dell'arte. Died before 1427 if a Colle di Val d'Elsa document of that year refers to his son.")

src = IT("Gherardo Starnina")
save("starnina", [
    E("valencia", 1380, 1380, "appointment", "long_term", "approximate",
      "Worked for a period in Valencia, at the court of John I of Aragon (Italian Wikipedia).",
      "lavorò per un certo periodo a Valencia (1380 circa)", src=src, sq="circa", eq="circa",
      extra_sources=[S("He is also said to have moved to Spain in 1380 to work under Juan I of Castile")],
      notes="English Wikipedia says 'is also said to have moved to Spain' and names Juan I of Castile; Italian Wikipedia gives Valencia. Paintings in Toledo Cathedral are attributions only."),
    E("florence", 1387, 1409, "workshop", "long_term", "approximate",
      "Active 1387-1409; back in Florence, decorating the Carmine (San Girolamo chapel).",
      "Attivo dal 1387 al 1409", src=src, location_basis="inferred", extra_sources=[S("Tornato a Firenze aggiornò il linguaggio artistico", src)],
      notes="The source gives the active years but not where each was spent."),
], associations=[A("toledo", None, "attribution", "Paintings attributed to him in the San Blas chapel, Toledo Cathedral.", "In Spagna gli vengono attribuite alcune pitture nella Cappella di San Biagio, nella cattedrale di Toledo.", src=src)])

# ---- Siena -----------------------------------------------------------------------------------------------
src = IT("Taddeo di Bartolo")
save("taddeo-di-bartolo", [
    E("siena", 1389, 1389, "workshop", "unknown", "well_documented",
      "Enrolled in the Sienese painters' guild.", "Nel 1389 risulta già iscritto nella Matricola dei pittori senesi", src=src, sq="by", location_basis="inferred"),
    E("pisa", 1389, 1390, "professional_activity", "temporary", "approximate",
      "Travelled to Collegarli, San Miniato and Pisa; Virgin and Child (1390) for San Paolo, Pisa.",
      "In 1389, he traveled to Collegarli, to the San Miniato al Tedesco hills, and to Pisa."),
    E("genoa", 1393, 1393, "temporary_visit", "temporary", "well_documented",
      "Documented in Genoa (commissions from Cattaneo Spinola).", "Nel 1393 è documentato a Genova", src=src,
      notes="English Wikipedia instead says he travelled to San Gimignano in 1393."),
    E("pisa", 1395, 1397, "professional_activity", "long_term", "disputed",
      "Possibly in Pisa (polyptych for San Francesco, 1395).", "Tra il 1395 e il 1397 fu forse a Pisa", src=src),
    E("siena", 1400, 1422, "final_residence", "long_term", "well_documented",
      "Back in Siena: Palazzo Pubblico chapel (1406-1408), votive frescoes over city gates (1416-1418); died 1422.",
      "Nel 1400 era nuovamente a Siena", src=src, extra_sources=[S("Storie della vita della Vergine nella cappella del Palazzo Pubblico (1406-1408)", src)]),
], associations=[
    A("montepulciano", 1401, "commission", "Triptych for Montepulciano Cathedral (his masterpiece).", "Nel 1401 Taddeo realizzò quello è considerato il suo capolavoro, il trittico per il Duomo di Montepulciano.", src=src),
    A("san-gimignano", 1395, "commission", "Altarpiece for San Francesco, San Gimignano.", "where he executed the altarpiece of the Virgin and Child and Saints (1395)"),
])

src = IT("Jacopo della Quercia")
save("jacopo-della-quercia", [
    E("lucca", 1386, 1394, "education", "long_term", "well_documented",
      "Moved to Lucca with his father; possibly trained with Antonio Pardini; fled after a brawl (1394).",
      "In 1386 he and his father moved to Lucca, owing to party strife and disturbances.",
      extra_sources=[S("Nel 1394 fuggì dalla città per aver picchiato a sangue un cittadino lucchese.", src)]),
    E("ferrara", 1403, 1403, "professional_activity", "temporary", "well_documented",
      "In Ferrara for the Madonna of the Pomegranate in the Cathedral.", "Nel settembre 1403 fu a Ferrara per eseguire nel Duomo la marmorea Madonna della Melagrana", src=src),
    E("lucca", 1406, 1407, "professional_activity", "long_term", "well_documented",
      "Tomb of Ilaria del Carretto, Lucca Cathedral.", "Back again in Lucca in 1406, he received the commission from the city's ruler, Paolo Guinigi"),
    E("siena", 1414, 1419, "professional_activity", "long_term", "well_documented",
      "Fonte Gaia in the Piazza del Campo.", "La Fonte Gaia Nel 1409 ricevette la commissione della Fonte Gaia in piazza del Campo a Siena, a cui lavorò dal 1414 fino al 1419.", src=src),
    E("bologna", 1425, 1434, "professional_activity", "long_term", "well_documented",
      "Porta Magna of San Petronio, Bologna.", "Dal 1425 al 1434 lavorò alla decorazione della Porta Magna della basilica di San Petronio a Bologna.", src=src,
      notes="Overlaps Sienese commissions (Siena baptismal font, 1425-1427)."),
    E("siena", 1435, 1438, "final_residence", "long_term", "approximate",
      "Last works divided between Bologna and Siena; died in Siena 1438.", "Morì a Siena nel 1438.", src=src, sq="circa", date_basis="inferred",
      extra_sources=[S("e a Siena terminò la lunetta per il cardinale di San Marcello, Antonio Casini.", src)]),
], associations=[A("san-gimignano", 1421, "commission", "Wooden Annunciation for the Collegiata.", "Del 1421 è il gruppo ligneo con l'Annunciazione, realizzato per la Collegiata di San Gimignano.", src=src)],
   curator_notes="Vasari's Quercegrossa birthplace is rejected by Italian Wikipedia in favour of Siena.")

save("sassetta", [
    E("siena", 1423, 1450, "workshop", "long_term", "well_documented",
      "First recorded in Siena in 1423 (Arte della Lana altarpiece); Madonna della Neve for the Cathedral (1430-1432); died in Siena.",
      "Di lui si hanno comunque le prime notizie a Siena, nel 1423.", src=IT("Sassetta"), extra_sources=[WD("P20")]),
], associations=[
    A("sansepolcro", 1444, "work sent", "Borgo San Sepolcro polyptych: painted in Siena and shipped to Sansepolcro (1444).",
      "The fact that it was produced by a Sienese artist in Siena, and shipped to the Tiber Valley town in late spring 1444"),
], curator_notes="Born c. 1392 (or c. 1400), perhaps in Cortona.")

save("domenico-di-bartolo", [
    E("siena", 1420, 1445, "workshop", "long_term", "well_documented",
      "Recorded at Siena Cathedral (1420), master in the guild (1428), Cathedral sacristy frescoes (1435-1440).",
      "Domenico is first recorded in 1420 when he and several other Sienese artists, is documented as part of a project to paint in Siena Cathedral.",
      extra_sources=[S("He is first recorded as a master in 1428, in a list of the painters' guild")], eq="circa"),
    E("perugia", 1438, 1438, "temporary_visit", "temporary", "well_documented",
      "Went to Perugia to paint the Santa Giuliana altarpiece.", "gave Domenico time to go to Perugia to paint an altarpiece for the monastery church of Santa Giuliana"),
])

# ---- Venice and the Veneto -------------------------------------------------------------------------------
save("jacobello-del-fiore", [
    E("venice", 1394, 1439, "long_term_residence", "long_term", "well_documented",
      "Trained in his father's Venetian workshop; married 1394; Venetian career to his death.",
      "Jacobello fu allievo con il fratello Nicolò (morto ante 1404) del padre Francesco del Fiore (morto nel 1414), anch'egli pittore attivo a Venezia",
      src=IT("Jacobello del Fiore"), date_basis="inferred", extra_sources=[S("by the time of his marriage in 1394, he was still under the tutelage of his father"), WD("P20")]),
], associations=[
    A("pesaro", 1401, "work sent", "Polyptych sent to San Cassiano, Pesaro (lost).", "In 1401, Jacobello sent a polyptych, which has since been lost, to the church of San Cassiano in Pesaro"),
    A("teramo", 1439, "commission", "Polyptych for Teramo Cathedral, his last work.", "Nel polittico del Duomo, sua ultima opera (1439), appare la prima raffigurazione della città di Teramo.", src=IT("Jacobello del Fiore")),
])

save("giambono", [
    E("venice", 1420, 1462, "long_term_residence", "long_term", "well_documented",
      "Active in Venice 1420-1462 (married 1420; Mascoli Chapel mosaics, San Marco, 1431-1433 and c. 1451); died there.",
      "Giambono was active as an artist between 1420 and 1462", location_basis="inferred",
      extra_sources=[S("He was married in 1420."), S("Death Giambono died in Venice in 1462.")]),
    E("bologna", 1389, 1404, "uncertain_presence", "long_term", "disputed",
      "In Bologna, if he is the same person as Zanino di Pietro.", "If the identification with Zanino di Pietro is accepted, then he was in Bologna in 1389-1404"),
], curator_notes="Birth c. 1400 (Wikidata also gives 1390); the Zanino di Pietro identification would push it earlier.")

save("stefano-da-verona", [
    E("padua", None, None, "long_term_residence", "long_term", "well_documented",
      "Lived in Padua before settling in Verona.", "Prima di stabilirsi a Verona visse anche a Padova.", src=IT("Stefano da Verona")),
    E("verona", 1434, 1434, "workshop", "long_term", "well_documented",
      "Active in Verona: Adoration of the Magi signed and dated 1434.", "In Verona he executed his major works, such as the Adoration of the Magi (now in the Pinacoteca di Brera), signed and dated 1434.",
      sq="by", eq="at_least", notes="Only the 1434 work is dated in the cited text."),
])

save("squarcione", [
    E("padua", 1426, 1468, "workshop", "long_term", "well_documented",
      "Tailor turned painter (from 1426); school-workshop in Padua from 1431 (pupils including Mantegna); Paduan guild (1441); received by Frederick III (1452).",
      "After returning to Padua, Squarcione opened his school for painters and took on his first pupil, Michele di Bartolommeo, in 1431.",
      extra_sources=[S("Dal 1426 nei documenti viene citato come «pictor».", IT("Francesco Squarcione")), S("In 1441 Squarcione's name first appears in connection with the Paduan painters' guild.")],
      location_basis="inferred"),
], excluded=[{"place_id": None, "reason": "A journey to Greece around 1420 is only 'perhaps' and names no place.",
              "sources": [{"url": IT("Francesco Squarcione"), "excerpt": "forse intorno al 1420 si recò in Grecia"}]}])

src = IT("Pierpaolo dalle Masegne")
save("pierpaolo-dalle-masegne", [
    E("udine", 1368, 1368, "professional_activity", "unknown", "disputed",
      "Documented in Udine for the cathedral works.", "Nel 1368 è documentata la presenza di Pierpaolo ad Udine per la costruzione della locale cattedrale.", src=src,
      notes="Conflicts with a Wikidata birth year of c. 1360 and a floruit 1383-1403 (English Wikipedia)."),
    E("bologna", 1388, 1392, "professional_activity", "long_term", "approximate",
      "High altar of San Francesco, Bologna, with his brother Jacobello.", "I due fratelli realizzano insieme fra il 1388 e il 1392 l'altare della Chiesa di San Francesco a Bologna", src=src,
      location_basis="inferred"),
    E("venice", 1388, 1394, "professional_activity", "long_term", "approximate",
      "Iconostasis of St Mark's Basilica, with his brother.", "e l'iconostasi nella Basilica di San Marco a Venezia", src=src, eq="circa", date_basis="inferred", location_basis="inferred"),
    E("mantua", 1400, 1400, "professional_activity", "temporary", "approximate",
      "Helped Jacobello on the (destroyed) façade of Mantua Cathedral.", "Nel 1400 Pierpaolo aiutò Iacobello nella realizzazione delle facciate della Cattedrale di San Pietro a Mantova", src=src),
    E("venice", 1400, 1403, "appointment", "unknown", "approximate",
      "Window of the Great Council hall, Doge's Palace.", "Sempre nel 1400 gli fu affidata la decorazione di una finestra della Sala del Maggior Consiglio nel Palazzo Ducale a Venezia.", src=src,
      eq="circa", date_basis="inferred"),
])

# ---- Lombardy and Piedmont ---------------------------------------------------------------------------------
src = IT("Michelino da Besozzo")
save("michelino-da-besozzo", [
    E("pavia", 1388, 1388, "professional_activity", "temporary", "well_documented",
      "Frescoes (lost) of the life of St Augustine, San Pietro in Ciel d'Oro.", "Nel 1388 lavorò nel secondo chiostro della chiesa di San Pietro in Ciel d'oro a Pavia", src=src),
    E("venice", 1410, 1417, "professional_activity", "long_term", "well_documented",
      "In the Veneto from 1404; cited in Venice from 1410 (with Gentile da Fabriano).", "Dal 1404 al 1417 circa, l'artista lavorò nel Veneto; mentre dal 1410, contemporaneamente a Gentile da Fabriano, è citato a Venezia.",
      src=src, eq="circa"),
    E("milan", 1418, 1455, "final_residence", "long_term", "well_documented",
      "Back in Milan for the Cathedral works (paid 1421 with his son Leonardo); lived in Milan from 1439 until his death.",
      "Nel 1418 l'artista tornò a Milano a lavorare per il cantiere del Duomo", src=src, eq="circa",
      extra_sources=[S("Michelino lived in Milan from 1439 until his death, where he worked for the Viscontis, rulers of Milan.")]),
])

save("giovannino-de-grassi", [
    E("milan", 1391, 1398, "appointment", "long_term", "well_documented",
      "Working for the Fabbrica of Milan Cathedral from 1391 until his death (1398).",
      "dal 1391 lavorò come", src=IT("Giovannino de' Grassi"), extra_sources=[WD("P20")], location_basis="inferred"),
], associations=[A("milan", 1370, "commission", "Illuminations for Gian Galeazzo Visconti's Offiziolo (from 1370).", "Dal 1370 illustrò circa 50 fogli dell'Offiziolo di Gian Galeazzo Visconti", src=IT("Giovannino de' Grassi"))])

save("jaquerio", [
    E("geneva", 1410, 1415, "professional_activity", "temporary", "approximate",
      "Frescoes of musician angels in the Maccabees Chapel of Geneva Cathedral.",
      "fragments of frescoes with Musician Angels (c. 1410 - 1415) in the Maccabi Chapel of the Cathedral of Geneva", sq="circa", eq="circa", location_basis="inferred"),
    E("sant-antonio-di-ranverso", 1410, 1410, "professional_activity", "long_term", "approximate",
      "Frescoes of the presbytery and sacristy of the abbey church of Sant'Antonio di Ranverso.",
      "La decorazione pittorica della chiesa abbaziale, realizzata da Jacquerio a partire dal 1410 circa", src=IT("Giacomo Jaquerio"), sq="circa", eq="at_least"),
    E("turin", 1429, 1453, "final_residence", "long_term", "confirmed",
      "Lived permanently in Turin.", "Dal 1429 in poi abitò stabilmente a Torino.", src=IT("Giacomo Jaquerio"), extra_sources=[S("Starting from 1429, he lived in Turin.")]),
], curator_notes="Leading Gothic painter of Piedmont; active in Turin, Geneva and the Savoyard domains.")

# ---- Emilia, Umbria, the South -------------------------------------------------------------------------------
src = IT("Lippo di Dalmasio")
save("lippo-di-dalmasio", [
    E("pistoia", 1377, 1389, "long_term_residence", "long_term", "well_documented",
      "Bolognese citizen resident in Pistoia (1377, 1384-1389; Servite altarpiece 1383).",
      "Recorded as a Bolognese citizen resident in Pistoia in 1377 (and present in both Bologna and Pistoia in 1385) he eventually returned to Bologna in 1389.",
      extra_sources=[S("Tra il 1384 e il 1389 i documenti lo registrano abitante ancora a Pistoia.", src)]),
    E("bologna", 1385, 1385, "documented_presence", "temporary", "well_documented",
      "Present in Bologna (tax declaration).", "Nel 1385 presentò la denuncia d'estimo a Bologna", src=src),
    E("bologna", 1389, 1410, "final_residence", "long_term", "confirmed",
      "Returned to Bologna and settled in the parish of San Domenico; many Madonnas (1391-1410); died there 1410.",
      "Dal 1390 in poi i documenti lo ricordano sempre a Bologna, dove stabilì la sua residenza nella cappella di San Domenico", src=src,
      extra_sources=[S("he eventually returned to Bologna in 1389")]),
])

save("antonio-di-vincenzo", [
    E("bologna", 1384, 1401, "appointment", "long_term", "well_documented",
      "Architect of the Loggia della Mercanzia (1384), San Petronio (from 1390, for ten years) and the San Francesco bell tower (1397).",
      "Nel 1384 a Bologna realizzò la loggia della Mercanzia", src=IT("Antonio di Vincenzo"),
      extra_sources=[S("Iniziò nel 1390 la costruzione della basilica di San Petronio a Bologna, che seguì per 10 anni", IT("Antonio di Vincenzo"))]),
], associations=[A("bologna", 1387, "design", "Rocca of Pieve di Cento, designed for the Commune of Bologna.", "Nel 1387, su volere del Comune di Bologna, progettò la Rocca di Pieve di Cento.", src=IT("Antonio di Vincenzo"))])

src = IT("Ottaviano Nelli")
save("ottaviano-nelli", [
    E("perugia", 1400, 1400, "documented_presence", "unknown", "well_documented",
      "Documented in Perugia.", "è documentato a Perugia nel 1400", src=src),
    E("gubbio", 1403, 1417, "long_term_residence", "long_term", "approximate",
      "Consul of Gubbio (1403); Madonna del Belvedere.", "Nel 1403 fu anche console di Gubbio.", src=src, eq="before", date_basis="inferred"),
    E("urbino", 1417, 1420, "professional_activity", "long_term", "well_documented",
      "First stay in Urbino.", "Tra il 1417 e il 1420 si colloca il primo soggiorno ad Urbino", src=src),
    E("urbino", 1427, 1427, "documented_presence", "unknown", "well_documented",
      "Again present in Urbino.", "nella città marchigiana Ottaviano Nelli sarà presente ancora nel 1427 e nel 1435", src=src),
    E("urbino", 1435, 1435, "documented_presence", "unknown", "well_documented",
      "Again present in Urbino.", "nella città marchigiana Ottaviano Nelli sarà presente ancora nel 1427 e nel 1435", src=src),
    E("gubbio", 1440, 1440, "appointment", "unknown", "confirmed",
      "Consul for the Sant'Andrea district of Gubbio.", "Nelli was \"consul\" (a local government representative) for the Sant'Andrea district of Gubbio in 1440"),
])

src = IT("Nicola da Guardiagrele")
save("nicola-da-guardiagrele", [
    E("guardiagrele", 1413, 1462, "workshop", "long_term", "approximate",
      "Goldsmith's workshop in his native Guardiagrele, supplying Abruzzese churches (Francavilla, Atessa, Lanciano, Teramo, L'Aquila); died there.",
      "Nicola da Guardiagrele, noto anche come Nicola Gallucci, o Nicola di Andrea di Pasquale, in documenti notarili (Guardiagrele, 1º marzo 1385 - Guardiagrele, 4 marzo 1462 circa)",
      src=src, date_basis="inferred", location_basis="inferred",
      notes="Residence inferred from birth and death in Guardiagrele and a career of commissions for nearby churches."),
    E("lanciano", 1421, 1422, "professional_activity", "temporary", "well_documented",
      "Called to Lanciano: processional crosses for Sant'Agostino and Santa Maria Maggiore.", "Chiamato a Lanciano, realizza delle Croci astili", src=src),
    E("teramo", 1431, 1431, "professional_activity", "temporary", "approximate",
      "Called to Teramo for the silver antependium of the Cathedral.", "a Teramo è chiamato per realizzare (1431) il monumentale pal", src=src),
], associations=[A("rome", None, "work in place", "Twelve silver apostles for the papal chapel (with Paolo Romano and Pietro Paolo da Todi).",
                   "Together with Paolo Romano and Pietro Paolo da Todi he had executed the twelve silver apostles which were in the Papal chapel")])

src = IT("Antonio Baboccio da Piperno")
save("baboccio", [
    E("milan", 1407, 1407, "professional_activity", "temporary", "well_documented",
      "Working on the Milan Cathedral site when called to Naples.", "Nel 1407 si trovava a lavorare al cantiere del Duomo di Milano quando il cardinale Enrico Minutolo lo chiama a lavorare a Napoli", src=src),
    E("naples", 1407, 1421, "long_term_residence", "long_term", "well_documented",
      "Naples: cathedral portal (1407), Penna tomb in Santa Chiara (1414), Pappacoda chapel portal (1415), Aldomorisco tomb (1421).",
      "In 1407 he made, by order of cardinal Errico, archbishop of Naples, the architrave and other ornaments of the large door of the cathedral.",
      extra_sources=[S("La sua ultima opera, datata 1421, è il Sepolcro di Ludovico Aldomorisco nella Chiesa di San Lorenzo Maggiore a Napoli", src)]),
], associations=[A("salerno", 1412, "work in place", "Tomb of Queen Margaret of Durazzo, Salerno Cathedral.", "Anche il sepolcro della stessa regina è opera del Baboccio, che lo realizzò nel 1412, capolavoro che si trova ora nella Cattedrale di Salerno.", src=src)],
   curator_notes="Birth 1351 or c. 1368; death 1421, c. 1423 or c. 1435 (sources differ).")
print("promotion batch 1 saved")
