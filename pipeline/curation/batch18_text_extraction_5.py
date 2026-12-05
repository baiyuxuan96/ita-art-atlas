"""Text extraction, batch 5: 25 automatic-tier artists known only by birth and death.

Same method and rules as batches 14-17. Extracted 2026-12-05.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save
from fetch_treccani import url_for as TR

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")

# ---- Medieval / Early Renaissance ----------------------------------------------------------------------------
it = IT("Alberto Sozio")
save("alberto-sotio", [
    E("spoleto", 1187, 1187, "workshop", "unknown", "approximate",
      "Painter active in Spoleto in the second half of the 12th century; signed and dated the crucifix of Spoleto Cathedral (1187).",
      "è stato un pittore italiano attivo nel corso della seconda metà del dodicesimo secolo a Spoleto.", src=it,
      extra_sources=[S("Il suo nome (con la grafia Sotio) si trova sul crocifisso nel Duomo di Spoleto (datato 1187)", it)]),
])

it, dbi = IT("Bonino da Campione"), TR("bonino-da-campione")
save("bonino-da-campione", [
    E("verona", 1370, 1376, "professional_activity", "long_term", "well_documented",
      "In Verona with assistants for about six years, carving the tomb of Cansignorio della Scala at Santa Maria Antica.",
      "Dal 1370 al 1376 circa, B. era a Verona a eseguire in S.", src=dbi, eq="circa"),
], associations=[A("cremona", 1357, "artwork", "Signed sarcophagus of Folchino degli Schizzi, Cremona Cathedral (his first secure record).",
                   "La prima testimonianza certa è l'iscrizione con il suo nome sul sarcofago di Folchino Schizzi (morto nel 1357), all'esterno del duomo di Cremona.", src=it)],
   curator_notes="His other works (Brescia, Pavia, the Bernabò Visconti monument in Milan) are attributions without documented stays. Died March 1397.")

it, dbi = IT("Giovanni Antonio Amadeo"), TR("giovanni-antonio-amadeo")
save("amadeo", [
    E("pavia", 1466, 1469, "professional_activity", "long_term", "well_documented",
      "Sculptor at the Certosa di Pavia (payments 1466-67; marble lent to him in 1469).",
      "I primi documenti, che riguardano l'attività artistica dell'A. sono i pagamenti del 1466-67 per la Certosa di Pavia", src=dbi, location_basis="inferred"),
    E("bergamo", 1470, 1475, "professional_activity", "long_term", "well_documented",
      "Built the Colleoni Chapel in Bergamo for Bartolomeo Colleoni.",
      "Amadeo si occupò, dal 1470 al 1475, della costruzione della facciata", src=it,
      extra_sources=[S("In 1470 he was commissioned by Bartolomeo Colleoni to complete his funerary chapel, the Cappella Colleoni in Bergamo")]),
    E("pavia", 1475, 1478, "workshop", "long_term", "well_documented",
      "Bought a workshop in Pavia (1475); half of the façade sculpture of the Certosa (1474); living in the monastery precinct in 1478.",
      "Nel 1475 Giovanni Antonio Amadeo aprì la sua bottega a Pavia.", src=it,
      extra_sources=[S("Nel 1478 figura come testimonio a contratti relativi alla Certosa, abita nel recinto del monastero", dbi)]),
    E("cremona", 1480, 1484, "professional_activity", "temporary", "approximate",
      "Finished and signed the Ark of the Persian Martyrs for the Olivetan monastery in Cremona; relief of St Lawrence's almsgiving (1481-84).",
      "Nel 1480 termina e firma l'arca dei Martiri persiani nel monastero degli olivetani di Cremona", src=it, location_basis="inferred"),
    E("pavia", 1488, 1499, "appointment", "long_term", "well_documented",
      "Chief engineer of the new cathedral of Pavia (1488; there with Leonardo in 1490); Arca di San Lanfranco (1489); Certosa façade until 1499.",
      "Nel 1488 è considerato \"inzegnerio principale\" della fabbrica del duomo di Pavia, dove si reca, nel 1490, insieme con Leonardo da Vinci.", src=dbi),
    E("milan", 1495, 1522, "appointment", "long_term", "well_documented",
      "Director of Santa Maria presso San Celso (1495) and of Milan Cathedral (from 1497); given a house behind the cathedral (1514); died in Milan on 28 August 1522.",
      "From 1497, he directed works at the Milan Cathedral, finishing the tambour in 1500.",
      extra_sources=[S("Nel 1514 è concessa a lui e alla moglie un'abitazione sul Camposanto, dietro al duomo di Milano.", dbi),
                     S("He died in Milan on 28 August 1522.")]),
    E("bergamo", 1501, 1501, "journey", "temporary", "well_documented",
      "Went to Bergamo and the Val Camonica to buy iron for the tie-rods of the cathedral tambour.",
      "Nel 1501 va a Bergamo e in Valcamonica per acquisto di ferro per le catene del tiburio.", src=dbi),
    E("lodi", 1513, 1513, "professional_activity", "temporary", "well_documented",
      "Called to Lodi to crown the upper part of the Incoronata.", "Nel 1513 è chiamato a Lodi per il coronamento della parte superiore dell'Incoronata.", src=dbi),
])

it, dbi = IT("Guido Mazzoni"), TR("guido-mazzoni")
save("guido-mazzoni", [
    E("modena", 1472, 1489, "workshop", "long_term", "well_documented",
      "Employed by the Modena cathedral works (6 April 1472); terracotta Lamentations in Modena and Emilia (1475-1490).",
      "Di sicuro il 6 apr. 1472, ormai maggiorenne, egli fu impiegato dalla Fabbrica del duomo di Modena nei lavori di costruzione della sagrestia nuova.", src=dbi),
    E("ferrara", 1473, 1473, "professional_activity", "temporary", "approximate",
      "Theatrical masks and props for the Duke of Ferrara's wedding.",
      "His earliest recorded work appears in 1473, when he made theatrical masks and props for the Duke of Ferrara's wedding.", location_basis="inferred"),
    E("naples", 1489, 1495, "appointment", "long_term", "well_documented",
      "Paid in February 1489 to leave Modena for Naples, where he worked for the Aragonese court (Lamentation in Sant'Anna dei Lombardi, 1492).",
      "Un documento datato 26 febbr. 1489 (ibid., p. 255) testimonia che il M. aveva da poco ricevuto 25 ducati d’oro dal banchiere Giuliano Gondi (il quale agiva da intermediario) per lasciare Modena e recars",
      src=dbi, extra_sources=[S("Nel 1491 fu chiamato a Napoli presso la corte aragonese di Ferdinando I", it)], notes="Italian Wikipedia: 1491."),
    E("amboise", 1495, 1498, "appointment", "long_term", "approximate",
      "Taken to France by Charles VIII after the Naples campaign (1495), one of the first Italian artists at the French court.",
      "in 1495 Guido became one of the first Italian artists to move to the court of Charles", location_basis="inferred",
      notes="Charles VIII's court was centred on Amboise, where he died in 1498."),
    E("blois", 1507, 1507, "appointment", "temporary", "approximate",
      "Back in France in the service of Louis XII: statues of the king at the Château de Blois.",
      "nel 1507 fu nuovamente in Francia al servizio di Luigi XII; lavorò al Castello di Blois", src=it, location_basis="inferred"),
    E("modena", 1515, 1518, "final_residence", "long_term", "well_documented",
      "Returned to Modena after Louis XII's death (1515); made his will there in July 1518 and died there.",
      "Il M. tornò a Modena nel 1515, in seguito alla morte di Luigi XII e all’insediamento a Parigi di Francesco I.", src=dbi,
      extra_sources=[S("Tornò nuovamente a Modena nel 1516", it)]),
])

# ---- High Renaissance ----------------------------------------------------------------------------------------
it, dbi = IT("Nicola Filotesio"), TR("nicola-filotesio")
save("cola-dell-amatrice", [
    E("ascoli-piceno", 1509, 1527, "workshop", "long_term", "well_documented",
      "Close ties with Ascoli Piceno from 1509 (took an apprentice there in September 1509); bought a house and became a citizen on 20 December 1518.",
      "Dal 1509-10 sono documentati gli stretti rapporti del F. con la città di Ascoli Piceno, tanto che l'artista il 20 dic. 1518 ne prese la cittadinanza", src=dbi),
    E("rome", 1513, 1513, "uncertain_presence", "temporary", "approximate",
      "Probably travelled to Rome: paid in July 1513 for panels for Cardinal Raffaele Riario.",
      "Nel 1513 compì probabilmente un viaggio a Roma", src=dbi),
    E("l-aquila", 1524, 1529, "professional_activity", "long_term", "well_documented",
      "Documented at L'Aquila in September 1524 for the façade of San Bernardino; opened a workshop there (1527-1529).",
      "Il 24 sett. 1524 il F. è documentato a L'Aquila", src=dbi,
      extra_sources=[S("Cola decise poi di trasferirsi all'Aquila dal 1527 al 1529, aprendo una bottega.", it)]),
    E("l-aquila", 1537, 1537, "documented_presence", "temporary", "well_documented",
      "At L'Aquila (28 May 1537) valuing a work by Giovanni Antonio da Lucoli.", "Il 28 maggio del 1537 era presente all'Aquila", src=dbi),
    E("norcia", 1537, 1537, "professional_activity", "temporary", "approximate",
      "Contracted (25 June 1537) to build a dam on the river Corno near Biselli, Norcia.",
      "Il 25 giugno 1537 stipulò il contratto per la costruzione di una diga sul fiume Como nei pressi di Biselli", src=dbi, location_basis="inferred"),
    E("perugia", 1542, 1542, "professional_activity", "unknown", "approximate",
      "Third architect, under Antonio and Aristotele da Sangallo, of the Rocca Paolina in Perugia.",
      "Partecipò alla costruzione della Rocca Paolina, a Perugia a partire dal 1542.", src=it, sq="after"),
    E("ascoli-piceno", 1546, 1547, "final_residence", "long_term", "well_documented",
      "Back in Ascoli after a decade (contract of 22 April 1546); died there (1547 or 1559).",
      "Il 22apr. 1546 il F. era di nuovo, dopo un decennio, ad Ascoli Piceno", src=dbi),
])

it, dbi = IT("Bernardino delle Croci"), TR("bernardino-dalle-croci")
save("bernardino-delle-croci", [
    E("brescia", 1486, 1528, "workshop", "long_term", "well_documented",
      "Goldsmith in Brescia: living near the Porta Bruciata in the 1486 tax roll; reliquary of the Holy Cross (paid 1487); Martinengo mausoleum (1503-17); prior of San Giuseppe (1519-28); died there by 1531.",
      "His presence in Brescia is documented by a 1486 estimus stating he lives near the Porta Bruciata.", sq="by",
      extra_sources=[S("La morte del D. deve essere avvenuta a Brescia tra il 1528 e il 1530", dbi)]),
])

it, dbi = IT("Andrea Sabatini"), TR("sabatini-andrea-detto-anche-andrea-da-salerno")
save("andrea-sabatini", [
    E("rome", None, 1510, "uncertain_presence", "long_term", "disputed",
      "De Dominici's account has him go to Rome and become a close disciple of Raphael; Treccani treats his training as uncertain.",
      "but moved to Rome and became a close disciple of Raphael.", eq="before", date_basis="inferred"),
    E("naples", 1510, 1527, "workshop", "long_term", "well_documented",
      "Master painter in Naples by 1510 (contract of September 1510); preparing an altarpiece there in 1518; probably the Andrea Sabatino in a Neapolitan confraternity in 1523.",
      "un contratto del 1510, che vede Andrea già attivo a Napoli a quella data", src=dbi,
      extra_sources=[S("Nel 1518 Andrea era impegnato a Napoli nella preparazione di una cona per Montecassino", dbi)]),
    E("cava-de-tirreni", 1528, 1528, "professional_activity", "temporary", "approximate",
      "Paid for paintings in the cemetery of the abbey of Cava.", "Negli ultimi anni Venti Andrea fu ancora a Cava, dove fu pagato per alcune pitture nel cimitero della badia", src=dbi),
    E("montecassino", 1529, 1530, "professional_activity", "long_term", "well_documented",
      "Commissioned the high altarpiece of the abbey church of Montecassino (21 January 1529); last recorded alive in November 1530 working on it.",
      "poi a Montecassino, dove il 21 gennaio 1529 ricevette la commissione per l’altare maggiore", src=dbi, location_basis="inferred"),
], curator_notes="Treccani has him dead before May 1531; Italian Wikipedia gives Gaeta, 1545. De Dominici's study trip to Rome is undated and unconfirmed.")

# ---- Late Renaissance ----------------------------------------------------------------------------------------
it, dbi = IT("Pomponio Amalteo"), TR("pomponio-amalteo")
save("amalteo", [
    E("motta-di-livenza", None, 1536, "long_term_residence", "long_term", "approximate",
      "Lived in his native Motta di Livenza until about 1536 (Allegory of Peace on Cardinal Aleandro's house, c. 1530).",
      "Trasferitosi, nel 1536 circa, da Motta a S.", src=dbi, eq="circa"),
    E("san-vito-al-tagliamento", 1536, 1588, "final_residence", "long_term", "well_documented",
      "Moved to San Vito al Tagliamento around 1536 and stayed there until his death in 1588, frescoing churches across Friuli.",
      "Nel 1536 lasciò Motta per trasferirsi a San Vito al Tagliamento, dove rimase fino alla morte.", src=it,
      extra_sources=[S("He died at San Vito al Tagliamento in 1588.")]),
])

it, dbi = IT("Andrea Calamech"), TR("calamech")
save("calamech", [
    E("messina", 1549, 1552, "journey", "temporary", "approximate",
      "First contacts with Messina: journeys delivering Carrara marble (documents of 1549-52).",
      "I primi contatti di Andrea e del fratello Domenico con l'ambiente artistico messinese risalgono agli anni 1549-52", src=dbi),
    E("messina", 1563, 1563, "appointment", "temporary", "well_documented",
      "Called to Messina to supervise the cathedral works.", "He was summoned to Messina in 1563 to oversee works on Messina Cathedral."),
    E("florence", 1564, 1564, "professional_activity", "temporary", "well_documented",
      "Back in Florence, among the designers of the apparatus for Michelangelo's funeral.",
      "Tale permanenza di Andrea a Firenze è attestata anche da una lettera del 26 ag. 1564", src=dbi),
    E("messina", 1565, 1589, "appointment", "long_term", "well_documented",
      "Sculptor-architect of Messina (paid as city sculptor 1565; protomastro 1567; architect and engineer 1588); lived there over twenty years and died there at the end of 1589.",
      "A Messina, dove, salvo brevi viaggi (nel 1567 altri due documenti carraresi portano il suo nome), dimorò per oltre vent'anni", src=dbi,
      extra_sources=[S("Nel 1567 l'artista riceveva la nomina definitiva a protomastro di scultura della città di Messina.", dbi)]),
    E("carrara", 1567, 1567, "documented_presence", "temporary", "approximate",
      "Brief trip to Carrara (two Carrara documents of 1567).", "nel 1567 altri due documenti carraresi portano il suo nome", src=dbi),
    E("palermo", 1572, 1572, "professional_activity", "temporary", "well_documented",
      "Repeatedly called to Palermo by the president of the Kingdom.", "Lavori questi ultimi per i quali l'architetto venne anche ripetutamente chiamato a Palermo nel corso del 1572", src=dbi),
])

it, dbi = IT("Callisto Piazza"), TR("callisto-piazza")
save("callisto-piazza", [
    E("brescia", 1523, 1529, "workshop", "long_term", "well_documented",
      "Working in Brescia from 1523 (witness in San Domenico, 8 December 1523); lodged in the canonry of San Lorenzo (1527).",
      "Lavora a Brescia dal 1523; l'8 dicembre di quell'anno è infatti segnato come testimone in un atto rogato nel convento di San Domenico.", src=it,
      extra_sources=[S("Nel 1527, anno in cui firmò e datò la Pietà della parrocchiale di Esine, Callisto è documentato a Brescia", dbi)]),
    E("lodi", 1529, 1538, "workshop", "long_term", "well_documented",
      "Returned to Lodi to run the family workshop with his brothers; frescoes in the Incoronata (from 1530).",
      "In 1529 he returned to his native Lodi, where he formed a workshop with his brothers Cesare and Scipione"),
    E("crema", 1538, 1538, "documented_presence", "temporary", "well_documented",
      "Married Francesca Confalonieri in Crema.", "In 1538, while in Crema, he married the noblewoman Francesca Confalonieri."),
    E("milan", 1542, 1550, "workshop", "long_term", "approximate",
      "Moved to Milan: San Girolamo chapel in Santa Maria presso San Celso (1542); frescoes at Chiaravalle (paid 1549).",
      "Later Callisto moved to Milan, where he received numerous commissions, such as the decoration of the San Girolamo chapel in Santa Maria presso San Celso (1542)"),
    E("lodi", 1551, 1561, "final_residence", "long_term", "well_documented",
      "Back in Lodi (1551), working at the Incoronata until his death there in early 1562.",
      "Callisto returned to Lodi in 1551 and died there ten years later.",
      extra_sources=[S("Morì a Lodi, ai primi del 1562", dbi)]),
])

it, dbi = IT("Girolamo Mazzola Bedoli"), TR("bedoli-girolamo-detto-il-mazzola")
save("bedoli", [
    E("viadana", 1520, 1522, "professional_activity", "long_term", "approximate",
      "Early works (two Annunciations) painted at Viadana during his stay there, according to Vasari.",
      "eseguite a Viadana durante il periodo colà trascorso fra il 1520e il 1522", src=dbi),
    E("parma", 1529, 1569, "workshop", "long_term", "well_documented",
      "Married into the Mazzola family (1529) and worked in Parma (Steccata, cathedral, portraits); Vasari met him there in 1566; died there in 1569.",
      "Suo unico, biografo fu Giorgio Vasari, che lo conobbe personalmente a Parma nel 1566", src=dbi,
      extra_sources=[S("Morì a Parma nel 1569.", dbi)]),
    E("reggio-emilia", 1544, 1544, "temporary_visit", "temporary", "well_documented",
      "Stay in Reggio, where he could know Lelio Orsi's work.", "durante il soggiorno a Reggio, nel 1544", src=dbi),
])

it, dbi = IT("Natale Masuccio"), TR("natale-masuccio")
save("masuccio", [
    E("rome", 1586, 1586, "education", "long_term", "approximate",
      "Sent by the Jesuits to Rome to study architecture.", "He entered the Jesuit Order in 1580 and was sent to Rome to study architecture in 1586 and again in 1597–99."),
    E("messina", 1595, 1595, "professional_activity", "temporary", "approximate",
      "Probably at work on the Jesuit house in Messina.", "Nel 1595 a Messina il M. fu probabilmente impegnato nei lavori di ristrutturazione della sede gesuitica di S.", src=dbi),
    E("rome", 1597, 1599, "education", "long_term", "well_documented",
      "Back in Rome to perfect his architectural studies; captured by pirates on the voyage home (1599).",
      "Entrato nell'ordine dei gesuiti venne inviato dall'ordine a Roma nel 1597", src=it,
      extra_sources=[S("Nel 1599 il M. intraprese il viaggio di ritorno in Sicilia; ma l’imbarcazione su cui navigava fu preda dei pirati.", dbi)]),
    E("valletta", 1599, 1599, "journey", "temporary", "approximate",
      "On the voyage home from Rome he was captured by corsairs, freed by a ship of the Knights of Malta and brought to Valletta, where hydraulic projects are attributed to him.",
      "Nel travagliato viaggio di ritorno fu catturato dai corsari e poi liberato da una nave dei Cavalieri di Malta con i quali giunse a La Valletta", src=it),
    E("caltanissetta", 1602, 1602, "professional_activity", "temporary", "well_documented",
      "Worked on the Jesuit college at Caltanissetta.", "Rientrato in Sicilia, nel 1602 risulta essere a Caltanissetta, dove lavorò al locale collegio.", src=dbi),
    E("palermo", 1603, 1607, "professional_activity", "long_term", "well_documented",
      "Remodelled the Jesuit Casa Professa and built the novitiate in Palermo.", "Nel 1603 è a Palermo dove interviene significativamente sul cantiere della chiesa della sede palermitana dei gesuiti", src=it,
      extra_sources=[S("Tra il 1603 e il 1606 a Palermo", dbi)]),
    E("valletta", 1610, 1610, "professional_activity", "temporary", "well_documented",
      "Back in Malta to begin the Valletta aqueduct for Grand Master Wignacourt; left after leakage problems.",
      "Nel 1610 il M. fu nuovamente a Malta per iniziare la realizzazione dell’acquedotto a La Valletta", src=dbi, location_basis="inferred"),
    E("messina", 1611, 1619, "appointment", "long_term", "well_documented",
      "Architect of the Senate of Messina (aqueduct 1611, Monte di Pietà from 1616); died there in August 1619.",
      "Nel 1611, tornato in Sicilia, fu a Messina", src=dbi,
      extra_sources=[S("Il M. morì a Messina nelle ultime settimane dell’agosto 1619", dbi)]),
    E("trapani", 1613, 1613, "documented_presence", "temporary", "approximate",
      "His dated view of Trapani (1613) confirms his presence there as the Jesuit college began.",
      "A confermare la presenza del M. a Trapani negli anni in cui si avviava l’opera è una sua veduta della città datata 1613", src=dbi),
])

# ---- Baroque -------------------------------------------------------------------------------------------------
it, dbi = IT("Bartolomeo Schedoni"), TR("bartolomeo-schedoni")
save("schedoni", [
    E("parma", 1594, 1595, "childhood", "long_term", "well_documented",
      "In Parma with his father, a mask-maker at the Farnese court.", "Nel 1594 si trovava a Parma, insieme al padre, alla corte dei Farnese.", src=dbi),
    E("rome", 1595, 1595, "education", "temporary", "well_documented",
      "Apprenticed briefly to Federico Zuccari in Rome under Ranuccio I's sponsorship; back in Emilia by September through illness.",
      "In 1595 Schedoni traveled to Rome, where he apprenticed briefly under Federico Zuccari",
      extra_sources=[S("Già nel settembre del 1595 ritornò in Emilia", dbi)]),
    E("parma", 1597, 1601, "appointment", "long_term", "well_documented",
      "Painter to the Duke of Parma (March 1597); arrested in Parma (1600); in the team decorating the Palazzo del Giardino (1601).",
      "Nel marzo del 1597 era di nuovo al servizio del duca di Parma come pittore", src=dbi),
    E("modena", 1602, 1607, "appointment", "long_term", "well_documented",
      "Decorated the residence of Duke Cesare d'Este in Modena (1602-04) and the ceiling of the town council hall.",
      "Dipinse infatti nel 1602-03 all’interno del «camerino di Sua Altezza»", src=dbi,
      extra_sources=[S("L’anno successivo si impegnò, invece, nel rinnovamento decorativo della vecchia residenza del duca Cesare d’Este a Modena", dbi)]),
    E("parma", 1607, 1615, "appointment", "long_term", "well_documented",
      "Court painter to Ranuccio I Farnese from 1 December 1607; citizen of Parma (1614); died there on 23 December 1615.",
      "After December 1607, he worked in Parma for the court of Ranuccio I.",
      extra_sources=[S("Bartolomeo Schedoni (Modena, gennaio 1578 – Parma, 23 dicembre 1615)", it)]),
])

it, dbi = IT("Marcantonio Franceschini"), TR("marcantonio-franceschini")
save("marcantonio-franceschini", [
    E("bologna", 1665, 1729, "workshop", "long_term", "well_documented",
      "Bolognese painter: pupil of Bibiena and Cignani, own workshop from 1683; documented production 1684-1729; died in Bologna on 24 December 1729.",
      "Alla definitiva partenza del maestro per Forlì nel 1683, Marcantonio decide di non seguirlo per aprire una propria bottega in città.", src=it,
      extra_sources=[S("Morì a Bologna il 24 dic. 1729.", dbi)], sq="circa"),
    E("parma", 1678, 1681, "professional_activity", "long_term", "well_documented",
      "Frescoes of the Palazzo del Giardino in Parma with Carlo Cignani.",
      "he joined the workshop of Carlo Cignani, with whom he worked on the frescoes in the Palazzo del Giardino in Parma (1678–1681).", location_basis="inferred"),
    E("piacenza", 1688, 1689, "professional_activity", "temporary", "well_documented",
      "Frescoes in Piacenza Cathedral with Quaini.", "Nel 1688-89 fu impegnato, con accanto il Quaini, negli affreschi del duomo di Piacenza.", src=dbi, location_basis="inferred"),
    E("modena", 1696, 1696, "professional_activity", "temporary", "well_documented",
      "Painted the ceiling of the great hall of the ducal palace in Modena.", "Nel 1696 dipinse a Modena il soffitto del salone nel palazzo ducale", src=dbi),
    E("reggio-emilia", 1701, 1701, "professional_activity", "temporary", "well_documented",
      "Frescoes of the Treasury chapel in San Prospero, Reggio Emilia.", "Nel 1701 fu impegnato a Reggio Emilia con la decorazione ad affresco della cappella del Tesoro", src=dbi),
    E("genoa", 1702, 1704, "professional_activity", "long_term", "well_documented",
      "Moved to Genoa with assistants to fresco the Sala del Maggior Consiglio of the Doge's Palace (finished 1704; destroyed 1777).",
      "si trasferì a Genova per eseguire gli affreschi, andati distrutti da un incendio del 1777", src=dbi, sq="circa"),
    E("rome", 1711, 1712, "appointment", "temporary", "well_documented",
      "Called to Rome by Clement XI for mosaic cartoons in St Peter's; returned to Bologna in spring 1712.",
      "Nel 1711 il F. venne chiamato a Roma da Clemente XI", src=dbi,
      extra_sources=[S("nella primavera del 1712 il F. tornò a Bologna", dbi)]),
    E("genoa", 1714, 1714, "professional_activity", "temporary", "well_documented",
      "Back in Genoa with his son and assistants to fresco palace vaults.", "Nel 1714 il F. andò di nuovo a Genova", src=dbi),
    E("piacenza", 1718, 1718, "professional_activity", "temporary", "well_documented",
      "Frescoed the chapel of the Madonna del Popolo in Piacenza Cathedral.",
      "nel 1718 si cimentò ancora con l'affresco, decorando la cappella della Madonna del Popolo nella cattedrale di Piacenza", src=dbi, location_basis="inferred"),
], curator_notes="Canvases for Prince Liechtenstein (from 1692) were sent to Vienna; no journey there is documented.")

it, dbi = IT("Giovan Gioseffo Dal Sole"), TR("dal-sole-giovan-gioseffo")
save("dal-sole", [
    E("bologna", 1672, 1719, "workshop", "long_term", "well_documented",
      "Bolognese painter, pupil of Canuti and Pasinelli; after 1700 considered the most prestigious painter in Bologna; died there on 22 July 1719.",
      "Alla morte del Pasinelli (1700), vari suoi allievi passarono alla scuola del D.", src=dbi,
      extra_sources=[S("Giovan Gioseffo Dal Sole (Bologna, 10 dicembre 1654 – Bologna, 22 luglio 1719)", it)], date_basis="inferred"),
    E("parma", 1686, 1686, "professional_activity", "temporary", "well_documented",
      "Called to Parma to decorate with a quadratura painter, leaving work in Bologna unfinished.",
      "L'opera rimase incompiuta nel 1686 quando il D. venne chiamato a Parma per decorare", src=dbi),
    E("lucca", 1687, 1690, "professional_activity", "temporary", "approximate",
      "Frescoes of Palazzo Mansi at Lucca with Marcantonio Chiarini (after 1686).",
      "fino agli affreschi di palazzo Mansi a Lucca (post 1686)", src=dbi, sq="after", eq="circa", date_basis="inferred", location_basis="inferred"),
    E("verona", 1697, 1698, "professional_activity", "long_term", "well_documented",
      "Stayed long in Verona: working in the Giusti house in 1697 and still there in March 1698.",
      "certo è che era a Verona nel 1697, quando lo Zanotti lo incontrò mentre lavorava in casa Giusti", src=dbi),
    E("macerata", 1714, None, "journey", "temporary", "approximate",
      "Went to Macerata expressly to see Solimena's Dido and Aeneas (1714).",
      "It is recorded that dal Sole went to Macerata expressly to see Francesco Solimena’s Dido and Aeneas", sq="after", date_basis="inferred"),
    E("venice", None, 1719, "journey", "temporary", "approximate",
      "A late study visit to Venice, which brought on his last illness.",
      "A subsequent study visit to Venice resulted in the last illness of a career that had been dogged by constant ill-health.", eq="before", date_basis="inferred"),
    E("rome", 1716, 1716, "journey", "temporary", "well_documented",
      "Several months in Rome as the guest of Liborio Michilli.", "Nell'anno 1716, l'affista, spinto dal romano Liborio Michilli, suo amico, si decise ad intraprendere il desiderato viaggio a Roma", src=dbi),
])

it, dbi = IT("Pietro Paolini"), TR("pietro-paolini")
save("pietro-paolini", [
    E("rome", 1619, 1626, "education", "long_term", "approximate",
      "Seven years in Rome with Angelo Caroselli (Baldinucci), returning to Lucca after his father's death (1626).",
      "Secondo Baldinucci Paolini rimase a Roma sette anni, tornò a Lucca a seguito della morte del padre", src=dbi, date_basis="inferred"),
    E("lucca", 1626, 1628, "long_term_residence", "long_term", "well_documented",
      "Documented in Lucca from June to October 1626.", "Paolini’s documented presence in Lucca in 1626, at least for the period June–October"),
    E("venice", 1628, 1631, "education", "long_term", "approximate",
      "Two years in Venice studying Veronese and Tintoretto (c. 1629-31; 1628 per Italian Wikipedia).",
      "From c. 1629-1631 he lived for two years in Venice where he had the opportunity to admire the works of Paolo Veronese and Tintoretto.",
      extra_sources=[S("Nel 1628 Paolini si reca a Venezia per approfondire la conoscenza della pittura veneta", it)]),
    E("lucca", 1631, 1681, "workshop", "long_term", "well_documented",
      "Worked mainly in Lucca, where he founded the Accademia del Naturale (1652) and died on 12 April 1681.",
      "Da quel momento in poi, Paolini lavorò principalmente a Lucca dove nel 1652 fondò l'«Accademia del naturale»", src=it,
      extra_sources=[S("Morì a Lucca il 12 aprile 1681.", dbi)], sq="circa"),
])

it, dbi = IT("Andrea Brustolon"), TR("andrea-brustolon")
save("brustolon", [
    E("venice", 1677, 1678, "education", "long_term", "well_documented",
      "Sent to Venice by his father, a pupil of the Genoese sculptor Filippo Parodi.", "lo mandò nel 1677 a Venezia, ove fu allievo di Fi", src=dbi),
    E("rome", 1678, 1680, "education", "long_term", "approximate",
      "In Rome studying Bernini's sculpture.", "He spent the years 1678–80 in Rome"),
    E("venice", 1680, 1685, "workshop", "long_term", "well_documented",
      "First working phase in Venice.", "Apart from that, the first phase of Brustolon's working career was spent in Venice, 1680–1685."),
    E("belluno", 1685, 1732, "final_residence", "long_term", "well_documented",
      "Returned to his birth house in Belluno (contract signed there 25 April 1685), carving tabernacles and devotional sculpture; died there on 25 October 1732.",
      "In 1685 Brustolon returned to the house where he was born in Belluno",
      extra_sources=[S("Il 25 ott. 1732 moriva nella sua casa di via Mezzaterra a Belluno.", dbi)],
      notes="Italian Wikipedia dates the return to about 1720."),
])

it, dbi = IT("Carlo Francesco Nuvolone"), TR("carlo-francesco-nuvolone")
save("carlo-francesco-nuvolone", [
    E("milan", 1630, 1661, "workshop", "long_term", "well_documented",
      "Painter in Milan, the city where he lived all his life; died there on 1 August 1661.",
      "nacque tra il 1608 e il 1609 a Milano, città nella quale risiedette per t", src=dbi,
      extra_sources=[S("Morì a Milano il 1° agosto 1661.", dbi)], sq="circa", date_basis="inferred"),
    E("pavia", 1648, 1648, "professional_activity", "temporary", "approximate",
      "Frescoes of the chapel of San Michele in the Certosa di Pavia.",
      "During the 1650s, Nuvolone painted frescoes in the Capella di San Michele, Certosa di Pavia", location_basis="inferred",
      extra_sources=[S("Affreschi della cappella di San Michele, Certosa di Pavia, 1648", it)]),
    E("varese", 1650, 1655, "professional_activity", "temporary", "approximate",
      "Frescoed chapels III and V of the Sacro Monte di Varese.",
      "Poco di seguito venne infatti convocato al Sacro Monte di Varese per dipingere la cappella III e la cappella V", src=dbi,
      sq="circa", eq="circa", date_basis="inferred", location_basis="inferred"),
])

it, dbi = IT("Giovanni Quagliata"), TR("giovanni-battista-quagliata")
save("quagliata", [
    E("rome", 1626, 1640, "workshop", "long_term", "well_documented",
      "Went to Rome in the later 1620s and stayed about a decade: pupil of Pietro da Cortona, works recorded in the parish of San Nicola in Arcione, member of the Accademia di San Luca.",
      "Nella seconda metà degli anni Venti del Seicento, «giovanetto che non arrivava alli ventiquattro anni», si recò a Roma e vi si stabilì per circa un decennio",
      src=dbi, sq="circa"),
    E("messina", 1640, 1673, "workshop", "long_term", "well_documented",
      "Returned to Messina (1640) as 'the Cortona of Messina'; died there on 2 February 1673.",
      "At age 37, perhaps enticed by lucrative commissions, Giovanni returned to Messina in 1640.",
      extra_sources=[S("Morì a Messina il 2 febbraio 1673", dbi)]),
    E("rome", 1669, 1669, "journey", "temporary", "approximate",
      "Sent to Rome by the Messina Senate.", "nel 1669, su richiesta del Senato cittadino, Quagliata «fu spedito» a Roma", src=dbi),
])

# ---- Eighteenth century --------------------------------------------------------------------------------------
it, dbi = IT("Cosimo Morelli"), TR("cosimo-morelli")
save("cosimo-morelli", [
    E("imola", 1751, 1799, "workshop", "long_term", "well_documented",
      "Architect in Imola, his base for life (cathedral 1765-81, theatre 1775-82, Sasso Morelli 1780-85).",
      "Per il duomo di Imola l’ammodernamento, per volere di Bandi, si trasformò in una riedificazione (1765-1781)", src=dbi, date_basis="inferred"),
    E("rome", 1759, 1759, "journey", "temporary", "well_documented",
      "Sent to Rome by Bishop Bandi to have his design for Imola Cathedral examined by Girolamo Theodoli.",
      "Nel 1759 fu inviato a Roma dal vescovo Giancarlo Bandi", src=dbi),
    E("macerata", 1771, 1773, "professional_activity", "temporary", "approximate",
      "In Macerata at the beginning of the 1770s for the civic theatre and the cathedral.",
      "Presente a Macerata all’inizio degli anni Settanta per la realizzazione del teatro civico", src=dbi, sq="circa", eq="circa", date_basis="inferred"),
    E("rome", 1774, 1775, "long_term_residence", "temporary", "approximate",
      "Stayed in Rome until Pius VI's election (February 1775), who commissioned works for Cesena.",
      "Soggiornò quindi a Roma fino all’elezione di Pio VI (febbraio 1775)", src=dbi),
])

it, dbi = IT("Giacinto Diano"), TR("diano-giacinto-detto-il-pozzolano")
save("giacinto-diano", [
    E("naples", 1752, 1788, "workshop", "long_term", "well_documented",
      "Left Pozzuoli for good in May 1752 to settle in Naples (in De Mura's workshop in 1752); frescoes for Neapolitan churches and palaces.",
      "Nel maggio dei 1752, il ventunenne Diano lasciò definitivamente Pozzuoli per stabilirsi a Napoli", src=it),
    E("lanciano", 1792, 1794, "professional_activity", "long_term", "well_documented",
      "Signed canvases and vault frescoes in Lanciano Cathedral (moved to the Abruzzo around 1788).",
      "Tra il 1792 e il 1794 lavorò nella Cattedrale della Madonna del Ponte a Lanciano (Abruzzo)", src=it),
], curator_notes="English Wikipedia mentions a brief spell in Rome with Mengs before 1752, undated.")

it, dbi = IT("Antonio Gaidon"), TR("antonio-gaidon")
save("gaidon", [
    E("bassano-del-grappa", 1769, 1799, "appointment", "long_term", "well_documented",
      "Public surveyor of Bassano for forty years from 1769; directed at least sixteen building sites in the town (1772-94); died there in 1829.",
      "Nel 1769 era stato nominato dal Consiglio della città di Bassano agrimensore o \"perito pubblico\", carica ricoperta per un quarantennio", src=dbi),
])

it, dbi = IT("Mariano Rossi"), TR("mariano-rossi")
save("mariano-rossi", [
    E("naples", 1744, 1751, "education", "long_term", "approximate",
      "Moved to Naples and studied in the school of the aged Solimena.", "nel 1744, si trasferì a Napoli, ove attinse alla scuola dell'attempato maestro Francesco Solimena", src=it),
    E("rome", 1751, 1767, "workshop", "long_term", "well_documented",
      "Arrived in Rome at the end of 1751; lived in the parish of Santi Vincenzo e Anastasio 1757-1767.",
      "Giunse a Roma alla fine del 1751.", src=dbi),
    E("sciacca", 1767, 1768, "professional_activity", "temporary", "well_documented",
      "Back in his native Sciacca, frescoing the Assumption in the church of the Giummare.",
      "Nel 1767 partì per Sciacca, dove realizzò nella chiesa delle Giummare l’affresco raffigurante l’Assunzione di Maria", src=dbi),
    E("naples", 1768, 1768, "temporary_visit", "temporary", "well_documented",
      "In Naples from July to October 1768.", "Nel luglio del 1768 si recò a Napoli, dove si trattenne sino a ottobre, quando rientrò a Roma", src=dbi),
    E("turin", 1770, 1771, "appointment", "temporary", "well_documented",
      "Painted in the royal palace in Turin for Charles Emmanuel III, through Cardinal Albani (1766 per English Wikipedia).",
      "Nel 1770 Rossi giunse, tramite il cardinale Alessandro Albani, a Torino", src=dbi,
      extra_sources=[S("In 1766, he was called to paint frescoes for the royal court in Turin.")]),
    E("rome", 1771, 1799, "workshop", "long_term", "well_documented",
      "Back in Rome (1771): Borghese commissions, above all the ceiling of the Galleria Borghese entrance hall (1774-79); died in Rome in 1807.",
      "Tornò a Roma nel 1771", src=dbi, extra_sources=[S("I lavori per questo grandioso affresco lo impegnarono fino al 1779", it)]),
    E("caserta", 1787, 1787, "professional_activity", "temporary", "approximate",
      "Went to the royal palace of Caserta to fresco the vault of the antechamber of the royal apartments.",
      "verso il 1787 si recò alla reggia di Caserta", src=dbi, sq="circa"),
])

it, dbi = IT("Antonio Manno (pittore)"), TR("antonio-manno")
save("antonio-manno", [
    E("palermo", 1755, 1799, "workshop", "long_term", "well_documented",
      "Trained with Vito D'Anna from 1755 and ran one of the busiest family workshops in Sicily after D'Anna's death (1769); died in Palermo in 1810.",
      "Dopo la morte di D'Anna (1769), il M. gestì una bottega a conduzione familiare tra le più attive nella seconda metà del secolo in Sicilia", src=dbi,
      extra_sources=[S("Antonio Manno (Palermo, 1739 – Palermo, 13 gennaio 1810)", it)], date_basis="inferred"),
], curator_notes="English Wikipedia's move to Rome in 1786 refers, per Treccani, to his brother Francesco. The Mdina Cathedral frescoes (1790-94) were painted by his brothers from his designs.")

it, dbi = IT("Giuseppe Pistocchi"), TR("giuseppe-pistocchi")
save("pistocchi", [
    E("rome", 1762, 1766, "education", "long_term", "well_documented",
      "Trained in Rome with Carlo Murena (Vanvitelli's collaborator), in contact with the French Academy.",
      "nel 1762 si recò a Roma per continuare la sua formazione presso Carlo Murena", src=dbi),
    E("faenza", 1766, 1798, "workshop", "long_term", "well_documented",
      "Back in Faenza (1766): oratory of San Matteo, theatre (1780-87), Galleria dei Cento Pacifici (1785).",
      "Al rientro a Faenza, nel 1766", src=dbi),
    E("rome", 1774, 1774, "journey", "temporary", "approximate",
      "A further Roman stay and a visit to the palace of Caserta, around 1774.", "Attorno al 1774, dopo un soggiorno romano e la visita alla reggia di Caserta", src=dbi),
    E("caserta", 1774, 1774, "journey", "temporary", "approximate",
      "Visit to the royal palace of Caserta.", "Attorno al 1774, dopo un soggiorno romano e la visita alla reggia di Caserta", src=dbi),
    E("pesaro", 1774, 1774, "professional_activity", "temporary", "approximate",
      "Restoration of the Palazzo Apostolico in Pesaro and church façades there.", "Nel 1774 si occupò del restauro del Palazzo Apostolico di Pesaro", src=it, location_basis="inferred"),
    E("milan", 1798, 1799, "appointment", "long_term", "well_documented",
      "Called to Milan as architect of the military quarters of the Cisalpine Republic.",
      "Nel 1798 Pistocchi fu chiamato a Milano, come architetto dei Quartieri militari.", src=it),
])
