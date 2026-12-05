"""Text extraction, batch 6: 25 automatic-tier artists known only by birth and death.

Same method and rules as batches 14-18. Extracted 2026-12-05.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save
from fetch_treccani import url_for as TR

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")

# ---- Medieval / Early Renaissance ----------------------------------------------------------------------------
dbi = TR("giotto-di-maestro-stefano-detto-giottino")
save("giottino", [
    E("rome", 1369, 1369, "professional_activity", "temporary", "well_documented",
      "From July to October 1369 decorated two chapels of the Vatican palace for Urban V, with other painters.",
      "Dal luglio all'ottobre 1369 fu impegnato a Roma nella decorazione di due cappelle", src=dbi),
], curator_notes="A Florentine painter (active 1324-1369) whose Florentine works are attributions; Vasari's Assisi frescoes are now given to Puccio Capanna.")

it, dbi = IT("Giovanni di Agostino"), TR("giovanni-d-agostino")
save("giovanni-d-agostino", [
    E("arezzo", 1325, 1334, "professional_activity", "long_term", "well_documented",
      "Assistant to his father Agostino in Arezzo (Tarlati tomb, c. 1325-28); chapels in the Pieve (1331, 1332); the Tarlati chapel in the cathedral (January 1334).",
      "Il 31 marzo 1331 G. e suo padre Agostino ricevettero un pagamento dal presbitero Goro per alcuni lavori nella sua cappella", src=dbi,
      extra_sources=[S("Negli anni dal 1325 al 1328 circa fu verosimilmente aiuto del padre, seguendolo ad Arezzo", it)], sq="circa"),
    E("grosseto", 1335, 1336, "professional_activity", "temporary", "approximate",
      "In Grosseto with his father, after Siena's conquest of the town (1334).", "Nel 1335-1336 fu a Grosseto col padre, città conquistata da Siena nel 1334.", src=it),
    E("siena", 1336, 1348, "appointment", "long_term", "well_documented",
      "Capomastro of Siena Cathedral (November 1336; five-year contract 1340; payments 1344-45); Fonte Gaia aqueduct (1339); died, probably of the plague, in Siena in 1348.",
      "Nel novembre 1336 G. era impegnato come capomastro dell'Opera del duomo di Siena", src=dbi,
      extra_sources=[S("G. morì verosimilmente nel 1348 durante la peste di Siena.", dbi)]),
    E("pisa", 1337, 1337, "journey", "temporary", "well_documented",
      "Accompanied an Orvieto colleague to Pisa to order Carrara marble.", "Nell'agosto 1337 G., in qualità di capomastro dell'Opera del duomo di Siena, accompagnò un suo collega orvietano a Pisa", src=dbi),
    E("pistoia", 1337, 1339, "professional_activity", "temporary", "approximate",
      "Worked in Pistoia Cathedral on the tomb of Bishop Atto while his father carved the Sighibuldi tomb.",
      "Mentre nel 1337-39 il padre eseguiva nel duomo di Pistoia la tomba Sighibuldi, G. doveva lavorare nello stesso luogo all'arca del vescovo Atto.", src=dbi, location_basis="inferred"),
])

it, dbi = IT("Biagio Rossetti"), TR("biagio-rossetti")
save("biagio-rossetti", [
    E("ferrara", 1467, 1516, "appointment", "long_term", "well_documented",
      "Builder and architect in Ferrara (Calcagnini house 1467-74); ducal engineer to Ercole I from 1483; directed the 'Addizione Erculea' (1492-1510); died there on 16 September 1516.",
      "Nel 1483, alla morte del maestro, viene nominato inzegnero ducale da Ercole I d'Este", src=it,
      extra_sources=[S("Morì a Ferrara il 16 settembre 1516", dbi)], sq="circa"),
    E("argenta", 1482, 1484, "professional_activity", "temporary", "approximate",
      "Masonry works at Argenta.", "Tra il 1482 e il 1484 alcuni pagamenti ne attestano l’impegno in opere da muratore svolte ad Argenta", src=dbi, location_basis="inferred"),
    E("venice", 1485, 1489, "journey", "temporary", "well_documented",
      "Several journeys to Venice to consolidate the Este residence at the Fondaco dei Turchi.",
      "da quel momento compì diversi viaggi in laguna", src=dbi),
    E("milan", 1503, 1503, "journey", "temporary", "well_documented",
      "In Milan (15-22 November 1503) to value a building owned by the Duke of Ferrara.",
      "Dal 15 al 22 novembre 1503 si fermò a Milano", src=dbi),
    E("florence", 1504, 1504, "journey", "temporary", "well_documented",
      "Sent to Florence and then to the camp at Pisa to advise on diverting the Arno.",
      "Il 21 ottobre 1504 fu inviato insieme all’architetto ferrarese Alessandro Doria a Firenze", src=dbi),
    E("pisa", 1504, 1504, "journey", "temporary", "approximate",
      "Advised at the Florentine camp before Pisa on diverting the Arno.", "e in seguito al campo di Pisa per offrire una consulenza in merito alla deviazione del corso dell’A", src=dbi, location_basis="inferred"),
    E("mantua", 1511, 1511, "professional_activity", "temporary", "well_documented",
      "Sent by the duke to Mantua to serve Isabella d'Este.", "Nel 1511 fu inviato dal duca a Mantova", src=dbi),
])

it, dbi = IT("Fra Carnevale"), TR("corradini-bartolomeo-detto-fra-carnevale")
save("fra-carnevale", [
    E("florence", 1445, 1446, "education", "long_term", "well_documented",
      "Documented in Florence as Filippo Lippi's pupil (28 November 1445, 20 January 1446).",
      "Between 1445 and 1446, he worked in the studio of Filippo Lippi in Florence."),
    E("urbino", 1449, 1484, "workshop", "long_term", "well_documented",
      "Back in Urbino, a Dominican friar by 1449; painter and architect for Federico da Montefeltro's circle (contracts 1456, 1467); died in 1484.",
      "Tornato ad Urbino, il suo percorso artistico dovette sovrapporsi a quello religioso, stante il fatto che nel 1449 egli risulta aver già preso i voti", src=it, sq="by"),
])

# ---- High Renaissance ----------------------------------------------------------------------------------------
it, dbi = IT("Giovanni Agostino da Lodi"), TR("giovanni-agostino-da-lodi")
save("giovanni-agostino-da-lodi", [
    E("venice", 1500, 1506, "workshop", "long_term", "approximate",
      "Moved to Venice after the fall of Ludovico Sforza (1499), painting devotional works for the Venetian market.",
      "After moving to Venice in the wake of Ludovico Sforza's fall, he returned to Milan in 1506.", sq="circa", date_basis="inferred"),
    E("milan", 1506, 1519, "workshop", "long_term", "well_documented",
      "Back in Milan (1506); living in the parish of Santo Stefano in Brolo (1510) and Sant'Eufemia (1511).",
      "Nel 1510 abita nella parrocchia di Santo Stefano in Brolo a Milano, l'anno successivo nella parrocchia di Sant'Eufemia vicino a Porta Romana.", src=it,
      extra_sources=[S("G. è documentato a Milano il 14 maggio 1511", dbi)], eq="circa"),
], associations=[A("murano", 1492, "artwork", "Painting for the boatmen of the Murano ferry, placed in San Pietro Martire (agreement of 1492).",
                   "Pietro Martire a Murano - è datato 25 marzo 1492", src=dbi)])

it, dbi = IT("Macrino d'Alba"), TR("macrino-d-alba")
save("macrino-d-alba", [
    E("rome", 1490, 1490, "uncertain_presence", "temporary", "approximate",
      "Believed to have been in Rome around 1490 (his early style follows Pinturicchio).", "It is believed he was in Rome around 1490.", sq="circa", eq="circa"),
], curator_notes="Active in Piedmont and for the Certosa di Pavia (1495-1513); his altarpieces (Lucedio, Valmanera, Crea) are works, not documented stays.")

it, dbi = IT("Santi Buglioni"), TR("santi-buglioni")
save("santi-buglioni", [
    E("pistoia", 1526, 1528, "professional_activity", "temporary", "approximate",
      "Glazed terracotta frieze of the Ospedale del Ceppo, Pistoia.",
      "Around 1520–1530 he executed the Noli me tangere at the Bargello and the façade decoration of the Ospedale del Ceppo at Pistoia.", location_basis="inferred",
      notes="Treccani dates the Ceppo payments to 1526-28."),
    E("florence", 1539, 1576, "workshop", "long_term", "well_documented",
      "Worked in Florence with Tribolo (1539) and for Cosimo I (1549-60), on the 1565 wedding decorations and Michelangelo's funeral; died there blind in 1576.",
      "Nel 1565, ancora a Firenze, il B. eseguì per le nozze di Francesco de' Medici e Giovanna d'Austria una serie di decorazioni per Palazzo Vecchio", src=dbi,
      extra_sources=[S("Morì a Firenze il 27 sett. 1576.", dbi)], date_basis="inferred"),
])

# ---- Late Renaissance ----------------------------------------------------------------------------------------
it, dbi = IT("Simone Peterzano"), TR("simone-peterzano")
save("peterzano", [
    E("venice", 1541, 1572, "childhood", "long_term", "approximate",
      "Grew up in Venice, where his goldsmith father lived from at least 1541; called himself a pupil of Titian.",
      "Simone crebbe dunque nella città lagunare insieme ai fratelli Giacomo e Giovanni", src=dbi, date_basis="inferred"),
    E("milan", 1572, 1599, "workshop", "long_term", "well_documented",
      "At work in Milan by 8 November 1572 (San Maurizio); Certosa di Garegnano (1578-82); took the young Caravaggio as apprentice (6 April 1584); died there on 6 November 1599.",
      "l’8 novembre 1572, dunque, Peterzano era già al lavoro nel capoluogo lombardo", src=dbi,
      extra_sources=[S("Risale infatti al 6 aprile 1584 il contratto in base al quale Michelangelo Merisi", dbi)]),
    E("rome", None, None, "uncertain_presence", "temporary", "disputed",
      "A journey to Rome (once placed in 1585-90) is unsupported by documents; if it happened it was brief and after Garegnano.",
      "Un viaggio alla volta della città eterna era stato in passato ipotizzato dalla critica", src=dbi),
])

it, dbi = IT("Giovan Battista Cavagna"), TR("giovanni-battista-cavagna")
save("cavagna", [
    E("rome", 1569, 1590, "workshop", "long_term", "well_documented",
      "Living in Rome as an adult by 1569; in the Accademia di San Luca (1578, consul 1581-82); papal commissions with a partner (1585-87).",
      "it is recorded that he was of adult years by 1569 and living in Rome at that time.", sq="by",
      extra_sources=[S("Luca risulta presente il 28 maggio 1578", dbi)]),
    E("naples", 1572, 1577, "professional_activity", "long_term", "approximate",
      "Worked in Naples on San Gregorio Armeno with Giovanni Vincenzo della Monica.",
      "In 1572–1577, he worked in Naples at the church of San Gregorio Armeno together with Giovanni Vincenzo della Monica."),
    E("naples", 1590, 1607, "workshop", "long_term", "well_documented",
      "Back in Naples (1590): Muscettola chapel, Sant'Anna dei Lombardi (1591), the Treasury chapel of the Annunziata (1598-99), the new royal palace (1600).",
      "Ritornò nuovamente a Napoli nel 1590", src=it),
    E("ascoli-piceno", 1610, 1610, "professional_activity", "temporary", "approximate",
      "Active in Ascoli Piceno, remodelling the town hall and the Loggia dell'Arengo.",
      "Nel 1610 fu attivo ad Ascoli Piceno nella risistemazione e riunificazione del palazzo comunale e della Loggia dell'Arengo", src=it),
    E("loreto", 1608, 1613, "final_residence", "long_term", "well_documented",
      "Living at Loreto (son buried there 1608; will written at Loreto 1609); buried in the cathedral on 19 July 1613.",
      "il testamento del 28 maggio 1609, scritto a Loreto", src=dbi,
      extra_sources=[S("Il C. morì a Loreto e vi fu sepolto il 19 luglio 1613", dbi)]),
])

it = IT("Costantino de' Servi")
save("de-servi", [
    E("vienna", 1573, 1573, "journey", "temporary", "approximate",
      "Very young, in Saxony (1572) and then in Vienna.", "Nel 1572, ancora giovanissimo, fu in Sassonia e nel 1573 a Vienna.", src=it),
    E("prague", 1573, 1577, "appointment", "long_term", "approximate",
      "Served the imperial councillor Wratislaw von Pernstein in Prague.", "Tra il 1573 e il 1577, servì a Praga il nobile Wratislaw von Pernstein", src=it),
    E("rome", 1578, 1579, "journey", "temporary", "approximate",
      "Travelled with Don Pietro de' Medici to Spain and then Rome.", "viaggiò con don Piero di Cosimo I de' Medici, nel 1578 per la Spagna, poi a Roma", src=it),
    E("innsbruck", 1580, 1580, "journey", "temporary", "approximate", "With Don Pietro at Innsbruck.", "poi a Roma e nel 1580 a Innsbruck", src=it),
    E("florence", 1582, 1589, "workshop", "long_term", "approximate",
      "Mainly in Florence, painting Medici portraits now in the Uffizi.", "Tra il 1582 e il 1589 sembra esser stato prevalentemente a Firenze", src=it),
    E("parma", 1589, 1590, "journey", "temporary", "approximate", "In Parma, Mantua and Bologna.", "Fra il 1589 e il 1590 i fu a Parma, Mantova e Bologna", src=it),
    E("mantua", 1589, 1590, "journey", "temporary", "approximate", "Same journey: Mantua.", "Fra il 1589 e il 1590 i fu a Parma, Mantova e Bologna", src=it),
    E("bologna", 1589, 1590, "journey", "temporary", "approximate", "Same journey: Bologna.", "Fra il 1589 e il 1590 i fu a Parma, Mantova e Bologna", src=it),
    E("lyon", 1600, 1600, "journey", "temporary", "approximate", "In France: Lyon, then Paris.", "nel 1600 in Francia a Lione e poi a Parigi dove lavorò per la corte", src=it),
    E("paris", 1600, 1602, "appointment", "long_term", "approximate", "Worked for the French court in Paris.", "nel 1600 in Francia a Lione e poi a Parigi dove lavorò per la corte", src=it, eq="circa"),
    E("prague", 1603, 1605, "appointment", "long_term", "approximate",
      "Back in Prague as Medici envoy at Rudolf II's court, appreciated for his costume and object designs; left in 1605.",
      "Nel 1603 fu nuovamente a Praga con l'incarico di accreditarsi presso l'imperatore", src=it),
    E("trento", 1606, 1606, "journey", "temporary", "approximate", "Returning from Germany and Austria: through Trento.", "tornò in Italia attraverso Trento, Mantova e Modena", src=it),
    E("mantua", 1606, 1606, "journey", "temporary", "approximate", "Same return journey: Mantua.", "tornò in Italia attraverso Trento, Mantova e Modena", src=it),
    E("modena", 1606, 1606, "journey", "temporary", "approximate", "Same return journey: Modena.", "tornò in Italia attraverso Trento, Mantova e Modena", src=it),
    E("london", 1611, 1614, "appointment", "long_term", "well_documented",
      "Arrived in England in May 1611 as engineer to Henry, Prince of Wales; worked at James I's court.",
      "The Prince had requested the services of a Florentine engineer, trained by Tommaso and Alessandro Francini in hydraulics, and de Servi arrived in London in May 1611."),
    E("the-hague", 1615, 1615, "appointment", "temporary", "approximate",
      "In Holland in the service of Maurice of Nassau.", "nel 1615 era Olanda al servizio di Maurizio di N", src=it, location_basis="inferred"),
], excluded=[{"place_id": None, "reason": "Journey to Persia (1609) for hard stones: Italian Wikipedia says it is unclear whether it took place; Saxony and Spain name only regions/countries.",
              "sources": [{"url": it, "excerpt": "Nel 1609 il granduca lo spedì addirittura alla corte di Persia"}]}],
   curator_notes="His Treccani id in Wikidata is malformed, so only Wikipedia was read. Died at Lucignano in 1622.")

it, dbi = IT("Prospero Fontana"), TR("prospero-fontana")
save("prospero-fontana", [
    E("genoa", None, 1534, "uncertain_presence", "temporary", "approximate",
      "An occasional stay in Genoa (Palazzo Doria and the Signoria), per Borghini.",
      "Borghini (1584, I) informa di un suo soggiorno a Genova, dove fu attivo nel palazzo Doria e nel palazzo della Signoria.", src=dbi, eq="circa"),
    E("bologna", 1539, 1550, "workshop", "long_term", "well_documented",
      "Married in Bologna (1539); Palazzo Torfanini façade frescoes with Girolamo da Treviso (c. 1542).",
      "A Bologna nel 1539 il F. sposò Antonia de Bonardis", src=dbi),
    E("rimini", 1547, 1548, "professional_activity", "temporary", "approximate",
      "Worked with Vasari and Doceno at Rimini and Ravenna.", "Tra il 1547 e il 1548 il F. riannodò a Rimini e a Ravenna i rapporti con il Vasari e il Doceno", src=dbi),
    E("ravenna", 1547, 1548, "professional_activity", "temporary", "approximate",
      "Same period: Ravenna.", "Tra il 1547 e il 1548 il F. riannodò a Rimini e a Ravenna i rapporti con il Vasari e il Doceno", src=dbi),
    E("rome", 1550, 1551, "appointment", "long_term", "well_documented",
      "In Rome in the service of Julius III (Belvedere works), with a papal pension.",
      "Tra il dicembre 1550 e l'agosto 1551 il F. è documentato di nuovo a Roma al servizio di Giulio III", src=dbi),
    E("rome", 1553, 1555, "appointment", "long_term", "well_documented",
      "Back in Rome directing the works of Villa Giulia and Palazzo Firenze until Julius III's death.",
      "Di nuovo a Roma tra l'aprile 1553 e il febbraio 1555", src=dbi),
    E("fontainebleau", 1560, 1560, "journey", "temporary", "approximate",
      "Went to Fontainebleau at Primaticcio's call; illness prevented him finishing.",
      "Verso lo scadere del sesto decennio il F. si recò a Fontainebleau", src=dbi, sq="circa"),
    E("florence", 1563, 1565, "professional_activity", "long_term", "well_documented",
      "Assisted Vasari on the ceiling of the Salone in Palazzo Vecchio (from September 1563); elected to the Accademia del Disegno (1565).",
      "Nel settembre dello stesso anno il F. giunse a Firenze", src=dbi),
    E("parma", 1571, 1571, "documented_presence", "temporary", "well_documented",
      "Signed in Parma (1 April 1571) a three-year contract with Paolo Vitelli.", "un contratto stipulato a Parma il 1° apr. 1571", src=dbi),
    E("citta-di-castello", 1571, 1573, "professional_activity", "long_term", "well_documented",
      "Decorated Palazzo Vitelli a Sant'Egidio at Città di Castello.",
      "Rientrato nel 1570 a Bologna, ripartì l'anno successivo per Città di Castello", src=it),
    E("bologna", 1573, 1597, "workshop", "long_term", "well_documented",
      "Settled in Bologna for good (1573), a leader of its Counter-Reformation painting and teacher of the Carracci; died there in 1597.",
      "Nel 1573 il F. rientrò a Bologna, dove si stabilì definitivamente.", src=dbi,
      extra_sources=[S("Fontana died in Bologna in 1597.")]),
])

it, dbi = IT("Camillo Camilliani"), TR("camillo-camilliani")
save("camilliani", [
    E("palermo", 1574, 1581, "professional_activity", "long_term", "well_documented",
      "Arrived from Florence in January 1574 to reassemble his father's Fontana Pretoria in Palermo.",
      "Notizie certe sulla vita e attività dell'artista si hanno solo a partire dal genn. 1574, quando il C. giungeva a Palermo", src=dbi),
    E("messina", 1582, 1582, "documented_presence", "temporary", "well_documented", "In Messina.", "Nel 1582 il C. risulta infatti a Messina", src=dbi),
    E("palermo", 1583, 1583, "appointment", "temporary", "well_documented",
      "Back in Palermo, commissioned by the viceroy to survey all the coastal defence towers of Sicily.",
      "nel 1583 di nuovo a Palermo, ove riceve dal governo viceregio spagnolo l'incarico di una ricognizione completa delle torri costiere", src=dbi),
    E("syracuse", 1584, 1584, "journey", "temporary", "well_documented",
      "On the coastal survey: Syracuse (February 1584).", "giungeva a Siracusa nel febbraio del 1584, a Catania nel marzo e a Messina nel maggio", src=dbi),
    E("catania", 1584, 1584, "journey", "temporary", "well_documented",
      "On the coastal survey: Catania (March 1584).", "giungeva a Siracusa nel febbraio del 1584, a Catania nel marzo e a Messina nel maggio", src=dbi),
    E("messina", 1584, 1584, "journey", "temporary", "well_documented",
      "On the coastal survey: Messina (May 1584).", "giungeva a Siracusa nel febbraio del 1584, a Catania nel marzo e a Messina nel maggio", src=dbi),
    E("milazzo", 1585, 1585, "professional_activity", "temporary", "approximate",
      "Consolidation and restructuring of the castle of Milazzo.", "Il consolidamento e la ristrutturazione del Castello di Milazzo (1585)", src=it, location_basis="inferred"),
    E("messina", 1586, 1586, "appointment", "temporary", "well_documented",
      "Appointed architect of the Kingdom at Messina.", "che nel 1586 riceveva a Messina la nomina ad architetto del Regno", src=dbi),
    E("palermo", 1584, 1603, "final_residence", "long_term", "well_documented",
      "Back in Palermo by the end of 1584 (patent from Marcantonio Colonna); triumphal arches (1593, 1602); died there in 1603.",
      "Alla fine del 1584 era di nuovo a Palermo", src=dbi, extra_sources=[S("Nel 1603 l'artista moriva a Palermo.", dbi)]),
])

# ---- Baroque -------------------------------------------------------------------------------------------------
it, dbi = IT("Giacomo Colombo (scultore)"), TR("giacomo-colombo_res-021bc18c-87eb-11dc-8e9d-0016357eee51")
save("giacomo-colombo", [
    E("naples", 1678, 1730, "workshop", "long_term", "well_documented",
      "Came to Naples in 1678, probably with the sculptor Pietro Barberis; a large workshop producing wooden and marble sculpture for all southern Italy; died there in 1730.",
      "He moved to Naples in 1678.", extra_sources=[S("Il C. morì a Napoli nel 1730.", dbi)]),
], curator_notes="Statues for Lecce, Sulmona, Salerno, Eboli, Foggia, Madrid and elsewhere were made in his Naples workshop and sent.")

it, dbi = IT("Domenico Guidobono"), TR("domenico-guidobono")
save("domenico-guidobono", [
    E("turin", 1684, 1693, "professional_activity", "long_term", "approximate",
      "Moved with his family to Turin around 1684-85 with his brother Bartolomeo (organ shutters 1686, Lamentation 1688).",
      "intorno al 1685 Domenico Guidobono si trasferisce con la famiglia a Torino", src=it, sq="circa"),
    E("genoa", 1693, 1703, "workshop", "long_term", "approximate",
      "Left Turin around 1693 for Genoa, where he stayed almost a decade.", "Intorno al 1693 Domenico abbandona Torino per trasferirsi a Genova dove rimane per quasi un decennio.", src=it, sq="circa"),
    E("turin", 1703, 1726, "appointment", "long_term", "well_documented",
      "Back in Turin (1703; certainly 1705): working for the Savoy court from 1710 (cathedral presbytery frescoes 1709); left after the duchess's death.",
      "Nel 1703 è nuovamente documentato nella capitale sabauda", src=it,
      extra_sources=[S("Some documents attest to the professional relationship of the painter with the court of Savoy since 1710.")],
      notes="Departure: 1724 (Treccani) or 1726 (Italian Wikipedia)."),
    E("genoa", 1726, 1737, "workshop", "long_term", "well_documented",
      "Moved to Genoa (frescoes in Palazzo Ottavio Imperiale; Adoration of the Shepherds for the Madonnetta, 1737).",
      "nel 1726 Domenico lascia precipitosamente Torino per trasferirsi a Genova", src=it),
    E("naples", None, 1746, "final_residence", "long_term", "approximate",
      "Moved to Naples late in life for work and died there in 1746 (oldest sources).",
      "il G. morì nel 1746 a Napoli, dove, ormai anziano, si era trasferito da qualche tempo per lavoro.", src=dbi),
])

it, dbi = IT("Giovanni Battista Merano"), TR("giovanni-battista-merano")
save("merano", [
    E("parma", 1651, 1658, "education", "long_term", "approximate",
      "Stayed some years in Parma from 1651 to study Correggio and Parmigianino.",
      "Snodo cruciale della sua carriera fu il soggiorno a Parma, dove rimase alcuni anni, a partire dal 1651", src=it,
      extra_sources=[S("Non si sa dove abbia vissuto fra il 1651 e il 1658: forse rimase a Parma", dbi)]),
    E("genoa", 1658, 1668, "workshop", "long_term", "well_documented",
      "Back in Genoa (1658): Massacre of the Innocents in the Gesù (1661); will made in Genoa (1663).",
      "Nel 1658 è attestato il suo ritorno a Genova", src=it,
      extra_sources=[S("L’8 ott. 1663 il M. fece testamento a Genova", dbi)]),
    E("parma", 1668, 1680, "appointment", "long_term", "approximate",
      "From 1668 alternated work in Genoa with Parma, pensioned by Ranuccio II (frescoes in the ducal chapel at Colorno).",
      "He returned to Parma in 1668, where he soon obtained a pension from the Duke Ranuccio II."),
    E("genoa", 1683, 1683, "documented_presence", "temporary", "well_documented",
      "Wrote from Genoa to the abbot of San Giovanni Evangelista (5 February 1683).", "Una lettera scritta a Genova dal M. il 5 febbr. 1683", src=dbi),
    E("parma", 1683, 1689, "appointment", "long_term", "well_documented",
      "Worked for San Giovanni Evangelista (1683-87) and the Farnese palaces in Parma; asked leave to return to Genoa in January 1689.",
      "A trent'anni dalle sue prime esperienze in quelle terre, ottenne diversi incarichi dai benedettini dell'abbazia di San Giovanni Evangelista dove lavorò tra il 1683 e il 1687", src=it,
      extra_sources=[S("In una lettera datata 6 genn. 1689 chiese al duca di poter tornare a Genova", dbi)]),
    E("piacenza", 1690, 1690, "documented_presence", "temporary", "well_documented", "In Piacenza (3 July 1690).", "Il 3 luglio 1690 il M. si trovava a Piacenza", src=dbi),
    E("genoa", 1692, 1692, "documented_presence", "temporary", "well_documented", "Back in Genoa, where he made a new will.", "nel 1692 era di nuovo a Genova", src=dbi),
    E("piacenza", 1698, 1698, "final_residence", "temporary", "well_documented",
      "Spent his last three months in the Molina house in Piacenza; died there on 30 July 1698.",
      "Morì a Piacenza il 30 luglio 1698, dopo aver trascorso tre mesi in casa Molina", src=dbi),
], curator_notes="Active on the western Riviera (Finale, Sanremo) from 1693; not mapped.")

it, dbi = IT("Arcangela Paladini"), TR("arcangela-paladini")
save("arcangela-paladini", [
    E("pistoia", 1596, 1600, "childhood", "long_term", "well_documented",
      "Spent her early childhood in her native Pistoia (her father documented there until 1600).",
      "Poiché la presenza del padre a Pistoia è documentata sino al 1600, sappiamo che Paladini trascorse la prima infanzia nella città natale", src=dbi),
    E("pisa", 1603, 1609, "childhood", "long_term", "well_documented",
      "With her family in Pisa, where her father worked (from August 1603) until his death in 1608; the family stayed until at least May 1609.",
      "Abbiamo invece la certezza che la moglie e i figli lo raggiunsero a Pisa", src=dbi,
      extra_sources=[S("Persia pagò sino al maggio 1609 la pigione per la casa", dbi)]),
    E("florence", 1610, 1622, "long_term_residence", "long_term", "well_documented",
      "Educated in a Florentine convent under the grand duchess's protection (December 1610 - June 1616), pupil of Ligozzi; married Jan Broomans (1616); painter, singer and poet at the Medici court; died in Florence on 18 October 1622.",
      "La permanenza di Arcangela nel citato monastero è documentata dal 5 dicembre 1610 sino al 21 giugno 1616", src=dbi,
      extra_sources=[S("Arcangela Paladini morì a Firenze il 18 ottobre 1622", it)]),
])

it, dbi = IT("Marcello Provenzale"), TR("marcello-provenzale")
save("provenzale", [
    E("rome", 1600, 1639, "workshop", "long_term", "well_documented",
      "Lived almost continuously in Rome from 1600 as a mosaicist (St Peter's dome and Clementine chapel, 1600-02, 1611-12); died in Palazzo Borghese on 4 June 1639.",
      "Dal 1600 Provenzale visse in maniera quasi ininterrotta a Roma specializzandosi nell’arte musiva", src=dbi,
      extra_sources=[S("He died on 4 June 1639 at the Palazzo Borghese in Rome.")]),
    E("cento", 1604, 1606, "temporary_visit", "long_term", "well_documented",
      "His only documented return home, painting two altarpieces for Cento (Transfiguration, 1606).",
      "Nel primo decennio del secolo si colloca l’unico rientro documentato in patria (1604-06)", src=dbi),
])

it, dbi = IT("Andrea Celesti"), TR("andrea-celesti")
save("celesti", [
    E("venice", 1659, 1685, "workshop", "long_term", "well_documented",
      "Painter in his native Venice (Doge's Palace, Palazzo Erizzo, 1659-69).",
      "During his early years (1659–1669) he worked in Venice, both in sundry labors for Doge's palace, and frescoes for the main salon of the Palazzo Erizzo."),
    E("brescia", 1688, 1700, "workshop", "long_term", "well_documented",
      "Moved to Brescia (1688; c. 1685 per English Wikipedia) and married at Toscolano a few months later; painted widely around Lake Garda.",
      "Nel 1688 si trasferisce a Brescia e qualche mese dopo si sposa a Toscolano (BS).", src=it),
    E("treviso", 1696, 1697, "professional_activity", "temporary", "approximate",
      "Painted for Treviso Cathedral (Last Judgment, Death of Simon Magus; lost).", "Tra il 1696 e il 1697, il C. lavora per il duomo di Treviso", src=dbi, location_basis="inferred"),
    E("venice", 1700, 1712, "final_residence", "long_term", "well_documented",
      "Back in Venice by 1700, where he opened a workshop; in the painters' guild in 1708.",
      "nel 1700 il C. sarebbe già tornato a Venezia dove aprì bottega", src=dbi, sq="by"),
])

it, dbi = IT("Giovanni Francesco Guerrieri"), TR("giovanni-francesco-guerrieri")
save("guerrieri", [
    E("pesaro", 1605, 1605, "professional_activity", "temporary", "approximate",
      "By his own notes, painted two pictures in Pesaro.", "Stando alle note del G., nel 1605 egli si trovava a Pesaro", src=dbi),
    E("rome", 1606, 1614, "education", "long_term", "approximate",
      "Studied in Rome, in contact with Orazio Gentileschi and the Caravaggisti (1611-18 per Italian Wikipedia), with returns home.",
      "In 1606 he travelled to Rome where he studied under some notable artists including Orazio Gentileschi.",
      extra_sources=[S("Tra il 1611 e il 1618 soggiornò a Roma", it)]),
    E("fossombrone", 1611, 1611, "documented_presence", "temporary", "well_documented",
      "In Fossombrone (25 September 1611), paid for canvas for a Crucifixion for the local confraternity.",
      "Il 25 sett. 1611 il G. era a Fossombrone", src=dbi),
    E("sassoferrato", 1614, 1614, "temporary_visit", "temporary", "approximate",
      "Briefly back in his native Sassoferrato to paint canvases for the chapel of San Nicola da Tolentino in Santa Maria del Ponte in Piano.",
      "Rientrò brevemente nella terra natia (1614 circa)", src=it, sq="circa", eq="circa"),
    E("rome", 1615, 1618, "appointment", "long_term", "well_documented",
      "Called to Rome by Prince Marcantonio Borghese to decorate rooms of the family palace (payments November 1615 - September 1618).",
      "Sul finire del 1615 il G. fu chiamato a Roma dal principe Marcantonio Borghese", src=dbi),
    E("pesaro", 1655, 1657, "final_residence", "long_term", "well_documented",
      "Moved to Pesaro with his daughter and son-in-law (1655); died there on 3 September 1657.",
      "In questo stesso anno il G. si trasferì con la figlia e il genero a Pesaro", src=dbi,
      extra_sources=[S("Il 3 sett. 1657 il G. morì a Pesaro", dbi)]),
], curator_notes="Between Rome and Pesaro he worked mostly from Fossombrone for churches in the Marche (Sassoferrato, Fano, Fabriano); these are works, not dated stays.")

# ---- Eighteenth century --------------------------------------------------------------------------------------
it, dbi = IT("Gaetano Ghidetti"), TR("gaetano-ghidetti")
save("ghidetti", [
    E("parma", 1751, 1793, "workshop", "long_term", "well_documented",
      "Scene designer, quadratura painter and architect in Parma (festival machines from 1751; Ducal Theatre sets 1774-81; professor at the Academy from 1774); died there on 23 September 1793.",
      "Il G. morì a Parma il 23 sett. 1793.", src=dbi,
      extra_sources=[S("Tra i suoi primi incarichi, nell'autunno del 1751", it)]),
    E("fontanellato", 1789, 1791, "professional_activity", "temporary", "approximate",
      "With Antonio Bresciani, decorated the oratory of Santa Maria Assunta at Fontanellato.",
      "Fra il 1789 e il 1791, ancora col Bresciani, decorò gli interni dell'oratorio di Santa Maria Assunta di Fontanellato.", src=it, location_basis="inferred"),
])

it, dbi = IT("Antonio Cavallucci"), TR("antonio-cavallucci")
save("cavallucci", [
    E("rome", 1765, 1795, "workshop", "long_term", "well_documented",
      "Brought to Rome at thirteen (1765) by the Caetani; pupil of Pozzi and Lapis; Palazzo Caetani rooms (1776-80); Accademia di San Luca (1786); died in his rooms in Palazzo Caetani on 18 November 1795.",
      "In 1765, he brought the 13-year-old Cavallucci to Rome", extra_sources=[S("Il 18 nov. 1795 il C. morì nella sua abitazione nel palazzo Caetani, a Roma", dbi)]),
    E("venice", 1787, 1787, "journey", "temporary", "well_documented",
      "Left Rome on 12 September 1787 on a tour of Venice, Florence, Bologna and Parma.",
      "Partito da Roma il 12 sett. 1787 (De Rossi, p. 26), visitò Venezia, Firenze, Bologna e Parma", src=dbi),
    E("florence", 1787, 1787, "journey", "temporary", "well_documented", "Same tour: Florence.", "visitò Venezia, Firenze, Bologna e Parma", src=dbi),
    E("bologna", 1787, 1787, "journey", "temporary", "well_documented", "Same tour: Bologna.", "visitò Venezia, Firenze, Bologna e Parma", src=dbi),
    E("parma", 1787, 1787, "journey", "temporary", "well_documented", "Same tour: Parma.", "visitò Venezia, Firenze, Bologna e Parma", src=dbi),
    E("naples", 1793, 1793, "journey", "temporary", "well_documented",
      "In Naples, portraying the Principe del Belvedere (one of two trips there after 1790 for his health).",
      "in 1793 was in Naples, where he portrayed the Principe del Belvedere",
      extra_sources=[S("Dopo il 1790 l'artista compì due viaggi a Napoli", dbi)]),
    E("velletri", 1794, 1794, "temporary_visit", "temporary", "well_documented", "Stayed at Velletri.", "Nel 1794 il C. soggiornò a Velletri.", src=dbi),
])

it, dbi = IT("Mario Gioffredo"), TR("mario-gioffredo")
save("gioffredo", [
    E("naples", 1741, 1785, "workshop", "long_term", "well_documented",
      "Architect in his native Naples (Palazzo Partanna 1746, Santo Spirito 1757-74, Palazzo Cavalcanti 1762); court architect (1783); died there blind on 8 March 1785.",
      "morì a Napoli l'8 marzo 1785", src=dbi, date_basis="inferred",
      extra_sources=[S("Gioffredo’s first major work (1746) was for the Duca di Paduli at the Palazzo Partanna in Naples")]),
    E("paestum", 1746, 1746, "journey", "temporary", "well_documented",
      "One of the first to visit and draw the temples of Paestum.", "In 1746 he visited Paestum, the first architect to do so"),
], curator_notes="Visits to Rome are mentioned without dates; repeated trips to Calabria (1771-78) name only the region.")

it, dbi = IT("Bernardino Ludovisi"), TR("bernardino-ludovisi")
save("bernardino-ludovisi", [
    E("rome", 1709, 1749, "workshop", "long_term", "well_documented",
      "Roman sculptor (academy competitions 1709-16; salaried by the Colonna and living in their palace; Trevi Fountain, 1735-36); died in Rome on 11 December 1749.",
      "Residente nel palazzo di famiglia, poté quindi occuparsi della decorazione e della conservazione degli edifici di loro proprietà", src=dbi,
      extra_sources=[S("il L. morì a Roma l'11 dic. 1749", dbi)], date_basis="inferred"),
], curator_notes="Works for Lisbon (São Roque, 1743-47) and St Petersburg were made in Rome and sent.")

it, dbi = IT("Tommaso Temanza"), TR("tommaso-temanza")
save("temanza", [
    E("venice", 1729, 1789, "appointment", "long_term", "well_documented",
      "Architect and engineer in Venice (lavabo in San Simeone Piccolo 1729; inspector of the Magistrato delle Acque 1742; Santa Maria Maddalena); died there on 14 June 1789.",
      "Temanza’s earliest architectural work in Venice was a lavabo in San Simeone Piccolo (1729).",
      extra_sources=[S("Temanza died in Venice on 14 June 1789.")]),
    E("rimini", 1735, 1735, "journey", "temporary", "well_documented",
      "Accompanied his uncle Scalfarotto to Rimini and studied its antiquities.", "In 1735 he accompanied Scalfarotto to Rimini"),
    E("florence", 1762, 1762, "journey", "temporary", "well_documented",
      "Journey to Rome via Florence (studying an Alberti codex), as far as Naples.",
      "Sempre nel 1762 compì un viaggio a Roma, passando per Firenze", src=dbi),
    E("rome", 1762, 1762, "journey", "temporary", "well_documented", "Same journey: Rome.", "Sempre nel 1762 compì un viaggio a Roma", src=dbi),
    E("naples", 1762, 1762, "journey", "temporary", "well_documented", "Same journey: as far as Naples.", "e arrivando sino a Napoli", src=dbi),
    E("rome", 1767, 1767, "journey", "temporary", "well_documented",
      "Called to Rome by Clement XIII to advise on the flooding of the Reno.", "A Roma tornò nel 1767, chiamato da papa Clemente XIII Rezzonico", src=dbi),
])

it, dbi = IT("Biagio Bellotti"), TR("biagio-giuseppe-maria-bellotti")
save("biagio-bellotti", [
    E("milan", 1756, 1756, "documented_presence", "temporary", "well_documented",
      "Among the judges of the Milan Cathedral works (6 September 1756).",
      "On September 6, 1756, he was among the judges of the Veneranda Fabbrica del Duomo di Milano"),
    E("milan", 1770, 1770, "professional_activity", "temporary", "approximate",
      "Fifteen Mysteries of the Rosary in the Certosa di Garegnano, Milan.",
      "Around 1770, he created the fifteen mysteries of the Rosary in the Chapel of the Assumption inside the Certosa di Garegnano in Milan.", sq="circa", eq="circa", location_basis="inferred"),
    E("busto-arsizio", 1773, 1789, "final_residence", "long_term", "well_documented",
      "Remodelled and frescoed the church of Madonna in Prato in his native Busto Arsizio (1773-74); died there on 5 August 1789.",
      "In 1773-1774, he made significant changes to the architectural layout of the church of Madonna in Prato in Busto Arsizio, where he frescoed the vault",
      extra_sources=[S("Morì a Busto Arsizio il 5 ag. 1789.", dbi)]),
])
