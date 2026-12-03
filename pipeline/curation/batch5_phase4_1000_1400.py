"""Phase 4, batch 1: 1000-1400. Curated 2026-12-03.

Candidates from data/candidates/medieval_1000_1400.json (Wikipedia period categories -> Wikidata).
English Wikipedia is thin for most of these artists, so Italian Wikipedia (which cites the archival
documents) is the main textual source here; excerpts are quoted in the original Italian.
Rule applied throughout: signed or commissioned movable works (panels, doors cast elsewhere) are
associations; in-situ murals, mosaics and building-site appointments support presence, with the
location basis marked 'inferred' when the source does not state presence explicitly.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")
REGION = "Wikidata's place is a region/country, too coarse to map as a point."

# ---- Siena ------------------------------------------------------------------------------------
src = IT("Ambrogio Lorenzetti")
save("ambrogio-lorenzetti", [
    E("florence", 1321, 1321, "documented_presence", "unknown", "well_documented",
      "Documented in Florence up to 1321.", "His presence in Florence was documented up until 1321"),
    E("siena", 1324, 1324, "documented_presence", "unknown", "approximate",
      "Sold land to buy a house in Siena.", "nel 1324 il Lorenzetti vende una piccola proprietà fondiaria per acquistare una casa a Siena",
      src=src, location_basis="inferred", notes="A property purchase implies, but does not prove, presence in Siena."),
    E("florence", 1328, 1332, "professional_activity", "long_term", "approximate",
      "Enrolled in the Florentine Arte dei Medici e Speziali; San Procolo triptych dated 1332.",
      "entro il 1328-1330 l'artista è iscritto all'Arte dei Medici e Speziali", src=src, sq="circa",
      extra_sources=[S("testimonianze che vedrebbero Ambrogio a Firenze e dintorni almeno fino al 1332", src)],
      notes="1320-1332 is described as the least documented period, divided between Florence and Siena."),
    E("chiusdino", 1334, 1336, "professional_activity", "temporary", "well_documented",
      "Frescoes in the chapel of the Montesiepi hermitage near San Galgano.",
      "affreschi che sono databili al 1334-1336, come risulta da un documento che attesta il pittore a San", src=src,
      place_name="Eremo di Montesiepi (San Galgano)"),
    E("siena", 1337, 1348, "final_residence", "long_term", "confirmed",
      "Settled permanently in Siena; Allegory of Good and Bad Government (1338-1339); will of 9 June 1348.",
      "Nel 1337 l'artista risulta già in pianta stabile a Siena", src=src,
      extra_sources=[S("painted by Lorenzetti between February 1338 and May 1339"),
                     S("un testamento, scritto dall'artista il 9 giugno 1348", src)]),
])

src = IT("Pietro Lorenzetti")
save("pietro-lorenzetti", [
    E("siena", 1329, 1329, "professional_activity", "unknown", "well_documented",
      "Went to Siena and painted the Carmine altarpiece.", "Lorenzetti si recò successivamente a Siena, dove nel 1329 dipinse la grande Pala del Carmine", src=src),
    E("siena", 1335, 1335, "professional_activity", "temporary", "well_documented",
      "Painted (lost) façade frescoes of Santa Maria della Scala with Ambrogio.",
      "Sempre a Siena, insieme al fratello Ambrogio, eseguì nel 1335 gli affreschi ormai perduti della facciata dell'ospedale di Santa Maria della Scala.", src=src),
], associations=[
    A("arezzo", 1320, "commission", "Tarlati polyptych for the Pieve, Arezzo.", "was commissioned in 1320 by Bishop Guido Tarlati for the Santa Maria della Pieve in Arezzo"),
    A("siena", 1342, "commission", "Birth of the Virgin for Siena Cathedral (last documented work).", "Birth of the Virgin, commissioned for Siena Cathedral"),
], curator_notes="Very few documents survive; birth (c. 1280-1285) and death (probably 1348, after which nothing is recorded from 1347) are approximate. Work at Assisi is known from attributions only and is not mapped.")

src = IT("Lippo Memmi")
save("lippo-memmi", [
    E("san-gimignano", 1317, 1317, "professional_activity", "temporary", "well_documented",
      "Signed and dated Maestà fresco in the council hall of the Palazzo Pubblico.",
      "La prima opera datata (1317) e firmata di Lippo è la Maestà di San Gimignano: si tratta di un grande affresco", src=src,
      location_basis="inferred"),
    E("orvieto", None, None, "professional_activity", "unknown", "well_documented",
      "Worked at Orvieto Cathedral (Madonna dei Raccomandati).", "He was one of the artists who worked at Orvieto Cathedral"),
    E("avignon", 1335, 1350, "professional_activity", "long_term", "approximate",
      "Followed Simone Martini to the papal court at Avignon.",
      "Later he followed Martini to the Papal court in Avignon, where he worked until the mid-14th century.",
      sq="after", eq="circa", date_basis="inferred", notes="Start inferred from Simone Martini's move (1334/1335); end 'mid-14th century'."),
    E("siena", 1350, 1356, "final_residence", "long_term", "approximate",
      "Returned to Siena and worked there until his death.", "After his return to Siena, Memmi continued to work until his death in 1356.",
      sq="circa", date_basis="inferred"),
    E("san-gimignano", 1335, 1345, "professional_activity", "long_term", "disputed",
      "New Testament fresco cycle in the Collegiata, recently re-attributed to Lippo Memmi.",
      "Solo di recente il ciclo è stato cronologicamente arretrato al periodo compreso tra il 1335 e il 1345 e attribuito alla collaborazione tra Lippo Memmi",
      src=src, location_basis="inferred", notes="Presence rests on a recent attribution; overlaps the Avignon episode."),
], associations=[
    A("siena", 1333, "signed work", "Annunciation signed with Simone Martini (now Uffizi).", "The 1333 Annunciation at the Uffizi in Florence is signed by both Lippo and Simone."),
])

src = IT("Tino di Camaino")
save("tino-di-camaino", [
    E("siena", None, None, "education", "unknown", "well_documented",
      "Pupil of Giovanni Pisano during work on the Siena Cathedral façade.",
      "He was a pupil of Giovanni Pisano, when the façade of the Cathedral of Siena was in progress."),
    E("pisa", 1305, 1315, "appointment", "long_term", "well_documented",
      "Followed Giovanni Pisano to Pisa; font (1311-1312); capomaestro of the cathedral works and tomb of Henry VII (paid July 1315).",
      "Later Tino followed his master to Pisa, where his first known commission he executed by himself was the altarpiece for the pisan patron saint Rainerius around 1305.",
      sq="circa", extra_sources=[S("in July 1315 a receipt documents his almost full payment (375 out of 400 lire)")],
      notes="The cited revision says Giovanni Pisano died 'in 1914' - an evident typo for c. 1314."),
    E("siena", 1318, 1318, "professional_activity", "unknown", "confirmed",
      "Documented working with his father at Siena Cathedral.",
      "with whom he is documented to have worked with at Siena Cathedral in 1318"),
    E("pisa", 1322, 1322, "professional_activity", "unknown", "well_documented",
      "Worked on the Pisa Baptistery.", "in 1322 he had worked on Pisa Baptistery"),
    E("naples", 1323, 1337, "final_residence", "long_term", "well_documented",
      "Worked for King Robert of Anjou; died in Naples.", "From 1323 he worked in Naples, under King Robert of Anjou.",
      eq="circa", extra_sources=[S("Tino di Camaino died in Naples around 1337.")]),
], associations=[
    A("florence", 1323, "commission", "Tomb of Bishop Antonio d'Orso, Florence Cathedral.", "the monumental tomb of Bishop Antonio d'Orso (1323)"),
])

# ---- Pisa / Florence ------------------------------------------------------------------------------
src = IT("Giovanni Pisano")
save("giovanni-pisano", [
    E("siena", 1265, 1268, "education", "long_term", "approximate",
      "Trained in his father's workshop; worked with Nicola on the Siena pulpit.",
      "He received his training in his father's workshop and in 1265-1268 he worked with him on the pulpit in Siena Cathedral.",
      location_basis="inferred"),
    E("perugia", 1277, 1278, "professional_activity", "temporary", "inferred",
      "Fontana Maggiore with his father.", "Their next major work was the Fontana Maggiore in Perugia, completed in 1278.", location_basis="inferred"),
    E("pisa", 1277, 1284, "professional_activity", "long_term", "approximate",
      "Statues for the upper gables of the Pisa Baptistery.",
      "sculpting the statues in the two rows of traceried gables at the exterior (1277-1284)", location_basis="inferred"),
    E("siena", 1284, 1296, "appointment", "long_term", "disputed",
      "Capomaestro of Siena Cathedral (façade).",
      "In qualità di capomastro del cantiere della cattedrale, vi lavorò dal 1284, anno di posa della prima pietra, al 1296", src=src,
      extra_sources=[S("Between 1287 and 1296 he was appointed chief architect (capomaestro) of Siena Cathedral."),
                     S("in 1284 when Giovanni took up residence in Siena")],
      notes="Start of the appointment: 1284 (Italian Wikipedia) vs 1287 (English Wikipedia)."),
    E("pisa", 1296, 1310, "appointment", "long_term", "well_documented",
      "Capomaestro of Pisa Cathedral; new pulpit 1302-1310.", "In 1296 he returned to Pisa to become capomaestro of the Cathedral there.",
      extra_sources=[S("impegno che si protrasse dal 1302 al 1310 con interruzioni", src)]),
    E("pistoia", 1297, 1301, "professional_activity", "temporary", "approximate",
      "Pulpit of Sant'Andrea, Pistoia.", "In 1301 he completed his work on the Pulpit of Sant' Andrea in Pistoia which he had already started in 1297.",
      location_basis="inferred", notes="Overlaps the Pisa appointment."),
    E("prato", 1317, 1317, "professional_activity", "temporary", "disputed",
      "Last works for Prato Cathedral (crucifix, Madonna della Cintola).",
      "Le sue ultime opere saranno realizzate nel 1317 nella cattedrale di Santo Stefano a Prato", src=src, location_basis="inferred",
      notes="Conflicts with the death date c. 1315 given by English Wikipedia (Wikidata: 1315 or 1318)."),
])

src = IT("Andrea Pisano")
save("andrea-pisano", [
    E("pisa", None, None, "education", "unknown", "approximate",
      "Probably trained in the goldsmiths' and sculptors' workshops of Pisa.",
      "si formò probabilmente nelle botteghe di orafi e scultori della Pisa del tempo", src=src),
    E("florence", 1330, 1336, "professional_activity", "long_term", "well_documented",
      "Bronze south doors of the Florence Baptistery.",
      "La prima commissione importante fu la porta bronzea per il Battistero di Firenze (1330-1336)", src=src, location_basis="inferred"),
    E("orvieto", 1347, 1348, "appointment", "long_term", "approximate",
      "Capomaestro of Orvieto Cathedral, where he died.",
      "Nel 1347 Andrea venne nominato capomastro del Duomo di Orvieto, anche se non sappiamo esattamente se lasciò Pisa per stabilirsi definitivamente nella città umbra.",
      src=src, notes="Whether he settled in Orvieto is not known; died there 1348 or 1349."),
], curator_notes="Vasari places his birth c. 1270; documents point to c. 1290.")

src = IT("Taddeo Gaddi")
save("taddeo-gaddi", [
    E("florence", 1313, 1337, "education", "long_term", "approximate",
      "In Giotto's workshop until the master's death.", "He was a member of Giotto's workshop from 1313 until the master's death in 1337.",
      location_basis="inferred", notes="Giotto's workshop was Florentine but travelled; location inferred."),
    E("florence", 1328, 1338, "professional_activity", "long_term", "well_documented",
      "Stories of the Virgin, Baroncelli Chapel, Santa Croce.",
      "Gaddi's main work is the cycle of Stories of the Virgin in the Baroncelli Chapel of the Basilica of Santa Croce in Florence (1328-1338)."),
    E("florence", 1347, 1347, "documented_presence", "unknown", "well_documented",
      "Head of a list of Florence's best painters.", "Nel 1347 è ricordato in testa a un elenco dei migliori pittori di Firenze.", src=src),
    E("pisa", None, None, "professional_activity", "unknown", "approximate",
      "Stories of Job, Camposanto (fresco, undated).", "the Stories of Job (Pisa, Camposanto Monumentale)", location_basis="inferred"),
])

src = IT("Orcagna")
save("orcagna", [
    E("florence", 1343, 1368, "workshop", "long_term", "well_documented",
      "Active in Florence from 1343 (Strozzi altarpiece 1357; Orsanmichele).",
      "attivo a Firenze dal 1343", src=src),
    E("florence", 1352, 1359, "appointment", "long_term", "confirmed",
      "Capomaestro of Orsanmichele (tabernacle).", "Dal 1352 al 1359 fu capomastro di Orsanmichele", src=src),
    E("orvieto", 1358, 1362, "appointment", "long_term", "well_documented",
      "Capomaestro of Orvieto Cathedral (façade rose window).", "fu dal 1358 al 1362 capomastro del Duomo di Orvieto", src=src,
      notes="Overlaps the Florentine appointment; the post did not necessarily require continuous residence."),
])

# ---- Rome / Naples -----------------------------------------------------------------------------
src = IT("Pietro Cavallini")
save("pietro-cavallini", [
    E("rome", 1293, 1293, "professional_activity", "unknown", "approximate",
      "Frescoes in Santa Cecilia in Trastevere (generally dated 1293).",
      "Con questi affreschi (generalmente datati 1293, quando vi lavorava ancora Arnolfo ad un altro ciborio)", src=src,
      location_basis="inferred", sq="circa", eq="circa"),
    E("naples", 1308, 1317, "appointment", "long_term", "well_documented",
      "At the Angevin court of Charles II; Brancaccio chapel (1308), Santa Maria Donnaregina (1317).",
      "Intorno al 1308, Pietro Cavallini si trovò a Napoli presso Carlo II d'Angiò", src=src, sq="circa",
      extra_sources=[S("Cavallini lavorò alla cappella Brancaccio in San Domenico Maggiore nel 1308 e a Santa Maria Donnaregina nel 1317", src)]),
    E("rome", 1321, 1330, "final_residence", "long_term", "approximate",
      "Back in Rome before 1325; façade mosaics of San Paolo fuori le mura from 1321.",
      "Tornò a Roma sicuramente prima del 1325, nel 1321 iniziò la decorazione esterna della Basilica di San Paolo fuori le mura", src=src, eq="circa"),
])

src = IT("Jacopo Torriti")
save("jacopo-torriti", [
    E("rome", 1291, 1291, "professional_activity", "temporary", "well_documented",
      "Signed the apse mosaics of San Giovanni in Laterano.", "In 1291, he signed the apse mosaics in the basilica San Giovanni in Laterano in Rome"),
    E("rome", 1295, 1295, "professional_activity", "temporary", "well_documented",
      "Apse mosaics of Santa Maria Maggiore.", "The mosaics of the apse in Santa Maria Maggiore were executed by him in 1295."),
    E("assisi", None, None, "uncertain_presence", "unknown", "approximate",
      "Probably took part in frescoes in the Upper Church of San Francesco.",
      "Torriti probably participated in the execution of some frescoes in the upper church of Basilica of San Francesco d'Assisi"),
], suppress_auto=[{"kind": "birth", "reason": REGION}],
   curator_notes="Birth and death dates are not known (Wikidata: 13th century).")

# ---- North-east: Verona, Padua, Treviso, Venice, Modena, Bologna -------------------------------
src = IT("Altichiero")
save("altichiero", [
    E("verona", 1364, 1364, "professional_activity", "temporary", "approximate",
      "Frescoes (lost) in Cansignorio della Scala's great hall.", "Nel 1364 affrescò nella Sala Grande di Cansignorio della Scala, a Verona", src=src,
      notes="Dated by the source although the first document naming him is of 1369."),
    E("verona", 1369, 1369, "documented_presence", "unknown", "confirmed",
      "First document: contract with the friars of Sant'Anastasia.", "Il primo documento a parlare di Altichiero è del 2 marzo 1369", src=src, location_basis="inferred"),
    E("padua", 1376, 1379, "professional_activity", "long_term", "well_documented",
      "Frescoes of the San Giacomo chapel, Basilica of Sant'Antonio.",
      "Affreschi della cappella di San Giacomo, nella basilica del Santo a Padova, raffiguranti le Storie di San Giacomo e la Crocifissione (1376-1379).", src=src),
    E("padua", 1384, 1384, "professional_activity", "unknown", "well_documented",
      "Completed the frescoes of the Oratory of San Giorgio.", "Nel 1384 Altichiero concluse un'altra grande opera, gli affreschi sulle pareti dell'oratorio di San Giorgio, sempre a Padova.", src=src),
])

src = IT("Tommaso da Modena")
save("tommaso-da-modena", [
    E("modena", None, None, "professional_activity", "unknown", "approximate",
      "Early frescoes in Modena Cathedral.", "Scarse sono le notizie sulla sua attività giovanile, cui appartengono alcuni affreschi nel Duomo di Modena", src=src),
    E("treviso", 1352, 1352, "professional_activity", "temporary", "well_documented",
      "Forty portraits of Dominicans, chapter house of San Nicolò.",
      "a una prima fase (1352) risalgono i 40 ritratti di domenicani nella Sala capitolare del Convento di San Nicolò", src=src,
      extra_sources=[S("Molto importante è la successiva attività a Treviso realizzatasi in varie riprese", src)]),
    E("treviso", 1360, 1366, "professional_activity", "long_term", "well_documented",
      "St Ursula cycle, Santa Margherita degli Eremitani.", "Ciclo di Sant'Orsola nella chiesa di Santa Margherita degli Eremitani, del 1360-1366", src=src,
      location_basis="inferred"),
], associations=[
    A("karlstejn", 1355, "commission", "Panels for the wife of Emperor Charles IV, now at Karlštejn Castle (no evidence he went to Bohemia).",
      "Nel 1355 Tommaso dipinse alcune tavolette per la moglie dell'imperatore Carlo IV", src=src),
])

src = IT("Paolo Veneziano")
save("paolo-veneziano", [
    E("venice", 1339, 1345, "workshop", "long_term", "confirmed",
      "Independent master in the parish of San Luca; commission from the Republic (1342); Pala feriale signed 1345.",
      "operava nella parrocchia veneziana di San Luca", src=src, eq="at_least",
      extra_sources=[S("dichiarò di abitare nella contrada di San Luca", src),
                     S("La consegna avvenne il 22 aprile 1345 e l'opera è firmata e datata (MCCCXLV) da Paolo insieme ai figli Luca e Giovanni", src)]),
], associations=[
    A("vicenza", 1333, "commission", "Vicenza polyptych, his first securely documented work.", "Successive al polittico di Vicenza del 1333", src=src),
], excluded=[{"place_id": None, "reason": "Possible stay in Dalmatia (1352) is a hypothesis based on a commission recorded in a will; no place of presence is documented.",
              "sources": [{"url": src, "excerpt": "Un'altra possibilità è invece un soggiorno dell'artista e della sua bottega in Dalmazia"}]}])

src = IT("Vitale da Bologna")
save("vitale-da-bologna", [
    E("bologna", 1330, 1359, "workshop", "long_term", "well_documented",
      "Active mainly in Bologna: first attested 1330, still recorded in 1359.",
      "La sua prima attestazione come pittore è del 1330", src=src,
      extra_sources=[S("Attivo soprattutto a Bologna", src), S("nel 1359 è ancora citato in un atto", src)]),
    E("ferrara", 1339, 1340, "professional_activity", "temporary", "inferred",
      "Stories of St Maurelius, from Santo Stefano in Ferrara (fresco).", "Storie di San Maurelio (1339-1340), Ferrara", src=src, location_basis="inferred"),
    E("udine", 1348, 1349, "professional_activity", "temporary", "confirmed",
      "Attested in Udine.", "lavorò anche a Udine, dove è attestato tra il 1348 e il 1349", src=src),
    E("pomposa", 1351, 1351, "professional_activity", "temporary", "well_documented",
      "Worked at Pomposa Abbey.", "e a Pomposa nel 1351", src=src),
])

src = IT("Guariento di Arpo")
save("guariento", [
    E("padua", 1338, 1367, "appointment", "long_term", "well_documented",
      "Documented in Padua from 1338 in the service of the Carrara lords.",
      "La sua presenza è documentata a Padova, nella chiesa degli Eremitani a partire dal 1338.", src=src,
      extra_sources=[S("fu attivo a Padova al servizio dei signori della città, i Da Carrara, e a Venezia, dal 1338 al 1367", src)]),
    E("venice", 1361, 1361, "professional_activity", "temporary", "well_documented",
      "Monochrome Virtues in the apse of Santi Giovanni e Paolo.", "A Venezia nel 1361 dipinse le Virtù a monocromo nell'abside della basilica dei Santi Giovanni e Paolo", src=src),
    E("venice", 1365, 1365, "professional_activity", "temporary", "well_documented",
      "Coronation of the Virgin fresco, Great Council hall, Doge's Palace.",
      "Nel 1365, sotto il dogato di Marco Corner, gli fu commissionato un grande affresco per la Sala del Maggior Consiglio", src=src,
      location_basis="inferred", eq="at_least"),
])

src = IT("Giusto de' Menabuoi")
save("giusto-de-menabuoi", [
    E("milan", 1348, 1363, "professional_activity", "long_term", "approximate",
      "Activity documented in Lombardy from 1348 (frescoes for the Umiliati at Santa Maria di Brera, Milan).",
      "a partire dal 1348 la sua attività è documentata in Lombardia e a Padova", src=src, eq="circa", location_basis="inferred",
      extra_sources=[S("La prima opera lombarda del Menabuoi è costituita dagli affreschi eseguiti per l'Ordine degli Umiliati in Santa Maria di Brera a Milano", src)],
      notes="The source gives 'Lombardy'; Milan is the location of his first Lombard work. End inferred from the 1363 polyptych."),
    E("viboldone", 1349, 1349, "uncertain_presence", "temporary", "inferred",
      "Last Judgement at Viboldone Abbey, attributed on stylistic grounds.", "La sua mano venne riconosciuta anche nel Giudizio universale dipinto nella campata antistante la zona absidale della chiesa abbaziale di Viboldone", src=src),
    E("padua", 1370, 1390, "final_residence", "long_term", "well_documented",
      "Moved to Padua: Eremitani frescoes from 1370, Baptistery 1375-1378 for Fina Buzzaccarini; died there.",
      "Si spostò dunque a Padova: suoi gli affreschi nella Chiesa degli Eremitani, datati a partire dal 1370", src=src, eq="circa",
      extra_sources=[S("Tra il 1375 e il 1378 eseguì la decorazione ad affresco del Battistero di Padova", src)]),
], curator_notes="Spent his youth in Tuscany (not mapped: no locality given).")

src = IT("Matteo Giovannetti")
save("matteo-giovanetti", [
    E("viterbo", 1336, 1336, "appointment", "unknown", "confirmed",
      "Became prior of San Martino, Viterbo.", "Nel 1336 divenne priore della chiesa di san Martino a Viterbo.", src=src),
    E("avignon", 1343, 1346, "appointment", "long_term", "confirmed",
      "First documented at Avignon; frescoes of the chapels of St Michael and St Martial in the Papal Palace (paid January 1346).",
      "Nel 1343 egli è documentato per la prima volta ad Avignone", src=src, eq="at_least",
      extra_sources=[S("i cui pagamenti sono stati saldati il 3 gennaio 1346", src)]),
])

# ---- Lombardy, Emilia: Romanesque sculptors ----------------------------------------------------
src = IT("Giovanni di Balduccio")
save("giovanni-di-balduccio", [
    E("milan", 1334, 1365, "long_term_residence", "long_term", "approximate",
      "Moved to Lombardy at the invitation of Azzone Visconti; signed works in Milan (1339, 1347); active there at least until 1365.",
      "c'è il trasferimento dell'artista in Lombardia, su invito di Azzone Visconti, intorno al 1334", src=src, sq="circa", eq="at_least",
      location_basis="inferred",
      extra_sources=[S("rimase operativo in Lombardia almeno fino al 1365", src)],
      notes="Wikidata gives death in 1349 or 1360; the Italian article argues he was active until at least 1365."),
], associations=[
    A("sarzana", 1327, "signed work", "Signed sculpture at Sarzana.", "Ha lasciato la sua firma nelle sculture di Sarzana (1327)", src=src),
    A("san-casciano", 1330, "signed work", "Signed sculpture at San Casciano in Val di Pesa (1330-1331).", "San Casciano in Val di Pesa (1330-31)", src=src),
])

src = IT("Benedetto Antelami")
save("benedetto-antelami", [
    E("parma", 1178, 1178, "professional_activity", "temporary", "well_documented",
      "Deposition relief for Parma Cathedral, his first documented work.",
      "La prima opera documentata di Benedetto è l'altorilievo con la Deposizione dalla croce, datata 1178", src=src, location_basis="inferred"),
    E("fidenza", 1178, 1196, "uncertain_presence", "unknown", "inferred",
      "Sculpture at Borgo San Donnino (Fidenza) Cathedral, placed in the undocumented years.",
      "Tra il 1178 e il 1196 (negli anni non documentati che intercorrono tra i lavori per il duomo e quelli per il battistero di Parma) viene collocato l'intervento a Borgo San Donnino (Fidenza).",
      src=src, place_name="Borgo San Donnino"),
    E("parma", 1196, 1216, "professional_activity", "long_term", "well_documented",
      "Architect and sculptor of the Parma Baptistery.",
      "Tra il 1196 e il 1216, anno in cui l'edificio risulta officiato ma non terminato, Benedetto lavorò al battistero di Parma in qualità di architetto e scultore.", src=src),
], curator_notes="'Antelami' refers to the Intelvi valley (Como) from which the magistri Antelami came; Wikidata records Val d'Intelvi as birthplace.")

src = IT("Wiligelmo")
save("wiligelmo", [
    E("nonantola", None, 1100, "uncertain_presence", "unknown", "inferred",
      "Possible activity of Wiligelmo and his workshop at Nonantola before 1100.",
      "L'attività di Wiligelmo e della sua bottega a Nonantola potrebbe essere collocata entro il 1100", src=src, eq="by"),
    E("modena", 1099, 1110, "professional_activity", "long_term", "approximate",
      "Sculptor at Modena Cathedral under the architect Lanfranco (façade reliefs c. 1110).",
      "Wiligelmo must have worked at Modena Cathedral from c. 1099 to c. 1110.", sq="circa", eq="circa"),
    E("cremona", None, 1117, "uncertain_presence", "unknown", "inferred",
      "Prophets of the old Cremona Cathedral portal, attributed to his hand.",
      "the four large prophets from the jambs of the portal of the old cathedral at Cremona, dating from before the earthquake of 1117", eq="before"),
], curator_notes="Birth and death are known only to the century; no birth or death place is recorded.")

src = IT("Bonanno Pisano")
save("bonanno-pisano", [
    E("pisa", 1175, 1175, "uncertain_presence", "unknown", "disputed",
      "Said to have contributed to the design of the Leaning Tower.",
      "Bonanno Pisano is said to have used his sculpting skills to contribute to the design of the Leaning Tower of Pisa in 1175",
      extra_sources=[S("Giorgio Vasari attributed the realization of the Leaning Tower of Pisa to him in his Vite.")],
      notes="Attribution goes back to Vasari and a name found at the tower; not established."),
    E("pisa", 1181, 1186, "workshop", "long_term", "disputed",
      "San Ranieri bronze door, Pisa Cathedral (signed 'Bonanno civis pisanus').",
      "Del 1181 è la porta di San Ranieri", src=src,
      extra_sources=[S("From 1186 on, he constructed the San Ranieri door"), S("L'opera è firmata Bonanno civis pisanus.", src)],
      notes="Date conflict: 1181 (Italian Wikipedia) vs from 1186 (English Wikipedia)."),
    E("monreale", 1186, 1186, "professional_activity", "temporary", "approximate",
      "Went to Monreale in Sicily to complete the cathedral doors, then returned to Pisa.",
      "In the 1180s, he departed for Monreale, in Sicily, where he completed the doors to the cathedral before returning to Pisa, where he died.",
      sq="circa", eq="circa", date_basis="inferred", notes="The source gives only 'the 1180s'; the curator placed it at c. 1186, the date commonly given for the Monreale doors (not stated in this source)."),
])
print("phase 4 batch 1 saved")
