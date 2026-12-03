"""Promotion batch 3: regional balance. Reviewed artists were concentrated in Florence and Venice, so this
batch takes well-documented automatic-tier artists from Lombardy (Brescia, Bergamo, Cremona, Milan),
Emilia (Bologna, Ferrara, Modena, Reggio), Liguria, Naples, Sicily, Rome and the Marche, weighted towards
the Baroque and the eighteenth century. Curated 2026-12-03. Same rules as earlier batches.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")

# ---- Medieval / Early Renaissance ---------------------------------------------------------------------
src = IT("Barnaba da Modena")
save("barnaba-da-modena", [
    E("genoa", 1361, 1364, "workshop", "long_term", "well_documented",
      "First records: already a Genoese citizen hiring Tuscan assistants (1361-1362); paintings for the Palazzo Ducale in 1364.",
      "The first records regarding Barnaba date to 1361 and 1362 when he had already become a Genoese citizen",
      extra_sources=[S("He produced paintings for the Palazzo Ducale in Genoa in 1364."),
                     S("Barnaba è citato la prima volta nel 1361 a Genova", src)]),
    E("turin", 1370, 1370, "professional_activity", "temporary", "well_documented",
      "Active in Turin.", "He was active in 1370 in Turin."),
    E("pisa", 1379, 1380, "professional_activity", "temporary", "approximate",
      "Called by the Pisa Cathedral works to fresco Stories of St Rainerius in the Camposanto (1379, 1380 in the Pisan calendar).",
      "Infatti nel 1379 (1380 more pisano) Barnaba venne chiamato dagli operai della Fabbrica del Duomo di Pisa", src=src,
      extra_sources=[S("Barnaba likely spent time in Pisa around 1380.")], eq="circa"),
], associations=[],
   excluded=[{"place_id": None, "reason": "Italian Wikipedia lists Murcia (Spain) among places of activity, but the article gives no date or evidence of a journey; works for Spanish patrons could have been sent from Genoa.",
              "sources": [{"url": src, "excerpt": "ma anche in Piemonte, a Pisa e a Murcia (Spagna) tra il 1360 e il 1386"}]}],
   curator_notes="Wikidata gives Modena as both birth and death place; the articles say only that he died c. 1386. Alba (painting of 1377 recorded by Tiraboschi) is a work, not a documented stay, and is not mapped.")

save("niccolo-dellarca", [
    E("bologna", 1462, 1494, "workshop", "long_term", "well_documented",
      "First mentioned in Bologna in September 1462 renting a workshop near San Petronio as a master of terracotta figures; Arca di San Domenico from 1469; died in Bologna in 1494.",
      "He was mentioned for the first time in September 1462 in Bologna as Maestro Nicolò da Puglia",
      extra_sources=[S("Un documento lo ricorda nel 1462, come affittuario di una bottega nei pressi di San Petronio", IT("Niccolò dell'Arca")), WD("P20")]),
], curator_notes="Wikidata's birthplace, Bari, rests on his early name 'de Apulia'; Italian Wikipedia notes that 'Apulia' then meant the whole south of Italy. The Bari birth episode is therefore kept as Wikidata gives it but should be read as a regional origin.")

src = IT("Ercole de' Roberti")
save("ercole-de-roberti", [
    E("bologna", 1473, 1478, "workshop", "long_term", "well_documented",
      "Left Ferrara to work in Bologna with Francesco del Cossa (Griffoni polyptych 1472-73; Garganelli chapel completed after Cossa's death in 1478).",
      "By 1473, Ercole had left Ferrara and was working in Bologna in the studio of Francesco del Cossa.", sq="by",
      extra_sources=[S("A Bologna Nel 1470-1472 accompagnò o comunque raggiunse Francesco del Cossa a Bologna", src)],
      notes="Italian Wikipedia places his arrival in 1470-1472."),
    E("ferrara", 1479, 1496, "appointment", "long_term", "well_documented",
      "Returned to Ferrara and opened a workshop (1479); succeeded Cosmè Tura as Este court painter around 1486; died there.",
      "Nel 1479 tornò a Ferrara aprì una bottega con il fratello Polidoro", src=src,
      extra_sources=[S("Ercole succeeded Cosmè Tura as court painter to the Este family in Ferrara around 1486."), WD("P20")]),
], associations=[A("ravenna", 1480, "commission", "Altarpiece for Santa Maria in Porto, Ravenna (now Brera).",
                   "In 1480, Ercole created a large altarpiece with a Madonna and Child Enthroned with Saints for Santa Maria in Porto in Ravenna")])

src = IT("Francesco Francia")
save("francia", [
    E("zola-predosa", 1447, 1447, "birth", "point", "disputed",
      "Born at Zola Predosa (then Ceula) in the Bolognese countryside, according to recent studies cited by Italian Wikipedia.",
      "il Francia risulta nato non a Bologna ma nel contado, a Zola Predosa", src=src, sq="circa", eq="circa"),
    E("bologna", 1447, 1447, "birth", "point", "disputed",
      "Born in Bologna (Wikidata).", None, sq="circa", eq="circa", extra_sources=[WD("P19"), WD("P569")]),
    E("bologna", 1483, 1517, "workshop", "long_term", "confirmed",
      "Goldsmith, painter and medallist in Bologna: head of the goldsmiths' guild from 1483 (again 1489, 1506-08, 1512); head of the Società delle quattro arti 1514; died there.",
      "Nel 1483 divenne capo della Corporazione degli orafi bolognesi", src=src,
      extra_sources=[S("Nel 1514 era capo della Società delle quattro arti di Bologna.", src), WD("P20")]),
], curator_notes="Birth year c. 1447 (Wikidata); Italian Wikipedia estimates 1447-1449 from a chronicler's age at death.")

# ---- High / Late Renaissance --------------------------------------------------------------------------
src = IT("Romanino")
save("romanino", [
    E("venice", 1513, 1513, "long_term_residence", "long_term", "approximate",
      "Took up residence in Venice in his twenties, at the latest by 1513.",
      "He took up residence in Venice in his twenties, at the latest by 1513.", sq="by"),
    E("padua", 1513, 1514, "professional_activity", "long_term", "well_documented",
      "Moved to Padua, where in April 1513 the Benedictines of Santa Giustina commissioned the high-altar painting.",
      "Padova Successivamente si trasferì a Padova, dove nell'aprile del 1513", src=src, eq="circa", date_basis="inferred"),
    E("cremona", 1519, 1520, "professional_activity", "temporary", "well_documented",
      "Frescoes of the Passion in the nave of Cremona Cathedral.",
      "Romanino completed four frescoes in the nave of the cathedral of Cremona in 1519-1520"),
    E("brescia", 1521, 1524, "professional_activity", "long_term", "well_documented",
      "Returned to Brescia to work with Moretto on the Cappella del Sacramento in San Giovanni Evangelista.",
      "He then returned to Brescia to work (1521-1524) with Alessandro Bonvicino"),
    E("trento", 1531, 1532, "professional_activity", "temporary", "well_documented",
      "Frescoes with Dosso Dossi in the Castello del Buonconsiglio for Cardinal Bernardo Cles.",
      "In 1531 to 1532, he worked with Dosso Dossi in fresco decoration of Castello del Buoncosiglio in Trento.",
      extra_sources=[S("Tra il 1531-32 lavorò a Trento insieme a Dosso Dossi", src)]),
    E("brescia", 1545, 1545, "documented_presence", "unknown", "approximate",
      "Feast in the House of Simon (c. 1545), still in Brescia.",
      "Around 1545, he produced The Feast in the House of Simon the Pharisee, still in Brescia.",
      sq="circa", eq="circa", location_basis="inferred"),
], curator_notes="Death: c. 1566 (Italian Wikipedia) or 'between 1559 and 1561' (English Wikipedia). Ghedi frescoes (1509) and the Val Camonica/Lake Iseo cycles (1530s) are not mapped because the sources give no separate dated stay.")

save("savoldo", [
    E("parma", 1506, 1506, "documented_presence", "unknown", "well_documented",
      "Documented in Parma.", "By 1506 he was in Parma, and by 1508 he had joined the Florentine painters' guild.", sq="by",
      extra_sources=[S("è documentato a Parma nel 1506, e a Firenze nel 1508", IT("Giovanni Gerolamo Savoldo"))]),
    E("florence", 1508, 1508, "documented_presence", "unknown", "well_documented",
      "Joined the Florentine painters' guild.", "By 1506 he was in Parma, and by 1508 he had joined the Florentine painters' guild.", sq="by"),
    E("venice", 1520, 1548, "long_term_residence", "long_term", "well_documented",
      "Settled in Venice by 1520 and was active there for two decades; last recorded after 1548.",
      "A Venezia si stabilì entro il 1520", src=IT("Giovanni Gerolamo Savoldo"), sq="by", eq="after",
      extra_sources=[S("These works were appreciated by the commissioners from Venice, where Savoldo relocated before 1521.")],
      notes="English Wikipedia: 'before 1521'."),
], associations=[A("pesaro", 1524, "commission", "Contract for the San Domenico altarpiece, Pesaro.",
                   "On June 15, 1524, Savoldo signed a contract for an altarpiece for the church of San Domenico in Pesaro"),
                 A("verona", 1533, "commission", "Madonna with Four Saints, Santa Maria in Organo, Verona.",
                   "In 1533 Savoldo painted a Madonna with Four Saints in the church of Santa Maria in Organo (in Verona)")])

src = IT("Il Moretto")
save("moretto", [
    E("brescia", 1492, 1495, "birth", "point", "disputed",
      "Born in Brescia between 1492 and 1495 (Italian Wikipedia; c. 1498 in Wikidata).",
      "Alessandro Bonvicino, detto il Moretto, o Moretto da Brescia (Brescia, 1492 - 1495 circa", src=src, sq="circa", eq="circa",
      extra_sources=[WD("P19")]),
    E("rovato", 1498, 1498, "birth", "point", "disputed",
      "Born at Rovato in Brescian territory (English Wikipedia).", "He was born at Rovato, in Brescian territory", sq="circa", eq="circa"),
    E("brescia", 1514, 1554, "workshop", "long_term", "well_documented",
      "First documented as a witness in Brescia in 1514, a master by 1516, present at confraternity meetings in 1517; worked mostly in Brescia until his death.",
      "Proprio nel testamento di Matteo Cortesi, redatto il 24 novembre 1514, compare la prima menzione documentaria di Alessandro", src=src,
      extra_sources=[S("datati 15 marzo e 19 aprile 1517, attestano la sua presenza", src),
                     S("was an Italian Renaissance painter from Brescia, where he also mostly worked.")],
      location_basis="inferred"),
    E("padua", 1522, 1524, "professional_activity", "unknown", "disputed",
      "English Wikipedia states he was active in Padua in 1522-1524, the same years it places him in Brescia with Romanino.",
      "He was active during 1522-1524 in Padua.",
      notes="Not corroborated by the Italian article; overlaps the Brescia Cappella del Sacramento work of 1521-1524."),
], curator_notes="Wikidata gives two death places (Rovato and Brescia); both are kept.")

save("bernardino-campi", [
    E("milan", 1550, 1566, "appointment", "long_term", "well_documented",
      "Moved to Milan in 1550 to the court of Ferrante Gonzaga; portraitist and decorator there (altarpieces 1565; Gonfalone competition 1566).",
      "nel 1550 Bernardino Campi si trasferì a Milano alla corte di Ferrante I Gonzaga", src=IT("Bernardino Campi"),
      extra_sources=[S("Nel 1566 partecipò al concorso per il Gonfalone di Milano", IT("Bernardino Campi"))], eq="circa", date_basis="inferred"),
    E("reggio-emilia", None, None, "final_residence", "long_term", "approximate",
      "Worked in Reggio Emilia (frescoes in San Prospero) and died there in 1591; the start of his stay is not given.",
      "Tornò poi a Reggio Emilia per affrescare la chiesa di San Prospero.", src=IT("Bernardino Campi"),
      extra_sources=[S("was an Italian Renaissance painter from Cremona, who worked in Reggio Emilia.")]),
], curator_notes="Work at Sabbioneta for Vespasiano Gonzaga (1582-1584) and at San Colombano al Lambro is not mapped (places not yet in the gazetteer).")

src = IT("Bartolomeo Ammannati")
save("ammannati", [
    E("venice", 1530, 1530, "journey", "temporary", "approximate",
      "Went to Venice around 1530, drawn by Jacopo Sansovino's fame.", "Intorno al 1530 si recò a Venezia attratto dalla fama di Jacopo Sansovino", src=src,
      sq="circa", eq="circa"),
    E("venice", 1537, 1543, "professional_activity", "long_term", "well_documented",
      "Returned to Venice and worked with Sansovino on the Libreria di San Marco.",
      "Nel 1537 tornò a Venezia, dove collaborò con Jacopo Sansovino alla decorazione della Libreria di San Marco", src=src,
      eq="circa", date_basis="inferred"),
    E("padua", 1544, 1546, "professional_activity", "long_term", "well_documented",
      "Moved to Padua under the protection of Marco Mantova Benavides (palace statues; tomb design 1546).",
      "Nel 1544 si trasferì poi a Padova", src=src),
    E("urbino", 1550, 1550, "documented_presence", "point", "well_documented",
      "Married the poet Laura Battiferri at Urbino.", "Nel 1550 sposò ad Urbino la poetessa Laura Battiferri", src=src),
    E("rome", 1550, 1555, "appointment", "long_term", "well_documented",
      "At the court of Julius III in Rome (Villa Giulia from 1552) until the pope's death.",
      "e si trasferì a Roma alla corte di Giulio III, presentato da Vasari", src=src,
      extra_sources=[S("Rientro a Firenze Nel 1555, alla morte di Giulio III, se ne tornò a Firenze", src)]),
    E("florence", 1555, 1592, "final_residence", "long_term", "confirmed",
      "Returned to Florence at Vasari's call; Neptune fountain, Pitti courtyard (1558-1570), Ponte Santa Trinita (1569); died there.",
      "Rientro a Firenze Nel 1555, alla morte di Giulio III, se ne tornò a Firenze", src=src,
      extra_sources=[S("He died in Florence in 1592.")]),
    E("rome", 1575, 1576, "temporary_visit", "temporary", "well_documented",
      "In Rome in 1575 and 1576 (contacts with the Jesuits).", "Nel 1575 e nel 1576 l'Ammannati fu a Roma", src=src),
], curator_notes="Italian Wikipedia also says he returned to Rome 'several times between 1560 and 1572' without dates; not mapped. Born at Settignano (Wikidata).")

save("daniele-da-volterra", [
    E("rome", 1535, 1566, "final_residence", "long_term", "well_documented",
      "Went to Rome (probably with Peruzzi) in 1535; worked with Perino del Vaga (1538-41) and in Michelangelo's circle; superintendent of the Vatican works until 1549; died in Rome.",
      "He appears to have accompanied the latter to Rome in 1535", sq="circa",
      extra_sources=[S("He died in Rome in 1566.")]),
], curator_notes="Early training with Sodoma and Peruzzi ('Sienese artists') is undated and the place is not stated, so Siena is not mapped.")

save("della-porta", [
    E("genoa", 1559, 1559, "education", "long_term", "approximate",
      "Began in his uncle Bartolomeo's sculpture workshop in 1559; Italian Wikipedia places that workshop in Genoa (Cybo chapel statues in the cathedral).",
      "inizia la sua attività a Genova nella bottega dello zio Bartolomeo", src=IT("Giacomo Della Porta"),
      extra_sources=[S("In 1559, he began working in his uncle Bartolomeo's workshop as a sculptor.")], date_basis="inferred"),
    E("rome", 1560, 1602, "final_residence", "long_term", "confirmed",
      "First architectural work in Rome 1560-61 (portal of the Vigna Grimani); Architetto del Popolo Romano from 1564; completed St Peter's dome; died in Rome.",
      "Between 1560 and 1561, he completed his first architectural work, the portal of the Vigna Grimani on the Quirinale.",
      extra_sources=[S("In 1564, he was elected as Architetto del Popolo Romano"), WD("P20")]),
], associations=[],
   curator_notes="Birthplace: Porlezza (Wikidata, Italian Wikipedia) or 'Genoa or Porlezza' (English Wikipedia); birth year 1532 or 1533. Villa Aldobrandini at Frascati (from 1600) is a design and not mapped.")

save("paul-bril", [
    E("lyon", 1574, 1575, "long_term_residence", "long_term", "approximate",
      "Left Antwerp in 1574 and took up residence in Lyon on his way through France.",
      "Paul left Antwerp in 1574 and first travelled through France where he took op residence in Lyon.", eq="circa", date_basis="inferred"),
    E("rome", 1580, 1626, "final_residence", "long_term", "well_documented",
      "In Rome before 1580, joining his brother Matthijs; lived on Via Babuino, then Via della Croce (1582); married there 1592; died there.",
      "He travelled before 1580 to Rome where he joined his brother Matthijs", sq="before",
      extra_sources=[S("He lived on the Via Babuino before moving to Via della Croce in 1582."), WD("P20")],
      notes="Italian Wikipedia says he moved to Rome in 1574."),
], curator_notes="Birthplace: Antwerp or Breda (both in Wikidata).")

# ---- Baroque -----------------------------------------------------------------------------------------
src = IT("Cavalier d'Arpino")
save("cesari", [
    E("arpino", 1568, 1568, "birth", "point", "disputed",
      "Born at Arpino, then in the Kingdom of Naples (Italian Wikipedia, Wikidata).",
      "Giuseppe Cesari nacque nel febbraio 1568 ad Arpino", src=src, extra_sources=[WD("P19")]),
    E("rome", 1568, 1568, "birth", "point", "disputed",
      "Born in Rome; only his father was from Arpino (English Wikipedia).",
      "Cesari's father, Muzio Cesari, had been a native of Arpino, but Giuseppe himself was born in Rome."),
    E("rome", 1581, 1589, "education", "long_term", "well_documented",
      "Taken to Rome by his mother in 1581-2; colour mixer under Pomarancio; Vatican work 1583; Accademia di San Luca and Virtuosi al Pantheon (1586).",
      "His precocious talent for drawing led his mother to take him to Rome in 1581-2", sq="circa",
      extra_sources=[S("During 1583 Giuseppe worked at the Vatican")], notes="Italian Wikipedia: moved to Rome in 1582."),
    E("naples", 1589, 1591, "professional_activity", "long_term", "well_documented",
      "Decorated the choir vault of the Certosa di San Martino, Naples; returned to Rome in 1591 leaving it unfinished.",
      "Nel 1589 Cesari si trasferì momentaneamente a Napoli", src=src,
      extra_sources=[S("were unfinished when he returned to Rome in 1591")]),
    E("rome", 1591, 1640, "final_residence", "long_term", "confirmed",
      "Back in Rome: Contarelli Chapel vault, St Peter's dome mosaics (1603); arrested by Cardinal Borghese in 1607; bought a palace on the Corso; died in Rome.",
      "were unfinished when he returned to Rome in 1591", extra_sources=[WD("P20")]),
    E("naples", 1596, 1597, "professional_activity", "temporary", "approximate",
      "Frescoed the sacristy of the Certosa di San Martino.",
      "Successivamente, affrescò la sacrestia della certosa di San Martino, a Napoli (1596-1597)", src=src, location_basis="inferred"),
])

src = IT("Sassoferrato (pittore)")
save("sassoferrato", [
    E("perugia", 1630, 1630, "professional_activity", "temporary", "approximate",
      "Painted in the Benedictine monastery of San Pietro, Perugia.",
      "1630 - Dipinge nel monastero benedettino di San Pietro, a Perugia.", src=src),
    E("rome", 1641, 1685, "final_residence", "long_term", "well_documented",
      "Moved to Rome in 1641; portraits and altarpieces for the Pamphili-Aldobrandini circle in the 1640s-50s; 'from 1650 until his death, little is known'; died in Rome.",
      "1641 - Si trasferisce a Roma", src=src,
      extra_sources=[S("In the 1640s and 1650s, portrait painting formed a large part of his work in Rome."), WD("P20")]),
])

save("cignani", [
    E("bologna", 1628, 1662, "education", "long_term", "well_documented",
      "Born and trained in Bologna (Cairo, Albani); Sala Farnese frescoes in Palazzo d'Accursio 1658-60.",
      "Carlo Cignani was born in Bologna on 15 May 1628",
      extra_sources=[S("In 1658-60 he painted two frescoes")]),
    E("rome", 1662, 1665, "temporary_visit", "long_term", "well_documented",
      "Three-year stay in Rome in the entourage of Cardinal Girolamo Farnese (Sant'Andrea della Valle).",
      "There followed a three-year sojourn in Rome (1662-5), in the entourage of Cardinal Girolamo Farnese."),
    E("bologna", 1665, 1686, "workshop", "long_term", "well_documented",
      "Flourishing workshop in Bologna in the 1660s and 1670s (San Michele in Bosco 1665).",
      "Cignani maintained a flourishing workshop in Bologna in the 1660s and 1670s."),
    E("forli", 1672, 1673, "professional_activity", "temporary", "approximate",
      "Frescoes in San Filippo Neri, Forlì.", "frescoes in the church of San Filippo Neri at Forlì (1672-3)", location_basis="inferred"),
    E("parma", 1678, 1680, "professional_activity", "temporary", "approximate",
      "Mythological cycle for Ranuccio II Farnese in the Palazzo del Giardino, Parma.",
      "In 1678-80 Cignani, commissioned by Duke Ranuccio II Farnese, painted a cycle of mythologies in the family's Palazzo del Giardino at Parma.",
      location_basis="inferred"),
    E("forli", 1686, 1719, "final_residence", "long_term", "confirmed",
      "Moved his studio to Forlì for the Madonna del Fuoco cupola; died there.",
      "Cignani moved his studio from Bologna to Forlì in 1686",
      extra_sources=[S("Cignani died in Forlì on 6 September 1719")]),
])

src = IT("Pietro Bernini")
save("pietro-bernini", [
    E("naples", 1584, 1594, "workshop", "long_term", "well_documented",
      "Went to Naples (statues for San Giovanni a Carbonara) and married Angelica Galante there.",
      "Nel 1584 Bernini si recò a Napoli", src=src),
    E("florence", 1594, 1596, "professional_activity", "long_term", "well_documented",
      "Returned to Florence with his wife (façade of Santa Trinita); a short stay.",
      "Fu proprio con la Galante che nel 1594 Bernini fece ritorno a Firenze", src=src),
    E("naples", 1596, 1605, "workshop", "long_term", "well_documented",
      "Back in Naples (Certosa di San Martino; Neptune fountain 1600-01); his son Gian Lorenzo born there in 1598.",
      "nel 1596 Bernini si recò nuovamente a Napoli", src=src,
      extra_sources=[S("He moved to Naples to work on the Certosa di San Martino there, and Gian Lorenzo was born in Naples in 1598.")]),
    E("rome", 1605, 1629, "final_residence", "long_term", "confirmed",
      "The family moved to Rome under Cardinal Scipione Borghese's protection (Pauline Chapel, Barcaccia); died in Rome.",
      "In 1605 the family moved to Rome under the protection of Cardinal Scipione Borghese.",
      extra_sources=[S("He died in Rome, aged 67.")]),
], curator_notes="Italian Wikipedia also mentions training with the Cavalier d'Arpino in Rome, undated; not mapped.")

save("carlo-fontana", [
    E("novazzano", 1638, 1638, "birth", "point", "disputed",
      "Born at Brusato near Como, now part of Novazzano (Ticino) (English Wikipedia; Wikidata gives Novazzano).",
      "Born in Brusato, near Como (now part of the town of Novazzano in Canton Ticino, Switzerland)", extra_sources=[WD("P569")]),
    E("rancate", 1638, 1638, "birth", "point", "disputed",
      "Born at Rancate (Italian Wikipedia).", "Carlo Fontana (Rancate, 22 aprile 1638", src=IT("Carlo Fontana")),
    E("rome", 1655, 1714, "final_residence", "long_term", "confirmed",
      "Went to Rome before 1655 (Cortona, Rainaldi, then Bernini's circle); the leading architect of late Baroque Rome; died there.",
      "Fontana went to Rome before 1655.", sq="before", extra_sources=[WD("P20")]),
], curator_notes="Wikidata also lists 'Switzerland' as a birthplace; a country cannot be mapped as a point, so the curated birth episodes replace the automatic ones. Models sent to Fulda and Vienna are works, not journeys.")

save("caracciolo", [
    E("naples", 1606, 1635, "workshop", "long_term", "well_documented",
      "Leading Neapolitan follower of Caravaggio after the latter's arrival in 1606; worked in Naples (Pio Monte della Misericordia 1615, Certosa di San Martino) until his death there.",
      "importante seguace di Caravaggio a Napoli", src=IT("Battistello Caracciolo"),
      extra_sources=[S("He died in Naples, in the few days between creating his last will"), WD("P20")], sq="circa", date_basis="inferred"),
    E("rome", 1612, 1612, "journey", "temporary", "disputed",
      "Trip to Rome.", "In 1612, he made a trip to Rome.", notes="Italian Wikipedia dates a further Roman stay to 1614."),
    E("rome", 1614, 1614, "journey", "temporary", "disputed",
      "A Roman stay, after which he became the master of the Neapolitan school.",
      "subito dopo un suo ulteriore soggiorno romano, avvenuto nel 1614", src=IT("Battistello Caracciolo"),
      notes="English Wikipedia dates the trip to 1612."),
    E("genoa", 1618, None, "temporary_visit", "temporary", "approximate",
      "Visited Genoa after 1618 (undated).", "After 1618 he visited Genoa, Rome and Florence.", sq="after"),
    E("florence", 1618, None, "temporary_visit", "temporary", "approximate",
      "Visited Florence after 1618 (undated).", "After 1618 he visited Genoa, Rome and Florence.", sq="after"),
])

save("minniti", [
    E("rome", 1593, 1606, "workshop", "long_term", "well_documented",
      "Arrived in Rome in 1593 (workshop of Lorenzo Siciliano); friend, model and collaborator of Caravaggio; left after the 1606 brawl.",
      "he arrived in Rome in 1593", extra_sources=[S("nel 1593 si trasferisce a Roma dove frequenta la bottega di Lorenzo Siciliano", IT("Mario Minniti"))],
      eq="circa"),
    E("syracuse", 1606, 1640, "final_residence", "long_term", "approximate",
      "Returned to Sicily around 1606 and ran a successful workshop; died in Syracuse. The articles do not name his Sicilian base before his death.",
      "Attorno al 1606, Minniti si trasferisce di nuovo in Sicilia", src=IT("Mario Minniti"), sq="circa",
      extra_sources=[S("In Sicily he established a successful workshop producing religious commissions"), WD("P20")], location_basis="inferred"),
], curator_notes="Many works are in Messina and Palermo, but the articles document commissions there, not residence.")

save("assereto", [
    E("genoa", 1612, 1649, "workshop", "long_term", "well_documented",
      "Apprenticed at twelve with Luciano Borzone, then with Ansaldo from c. 1614; one of the leading history painters in Genoa (Annunziata del Vastato vaults c. 1630; Palazzo Negrone 1644); died there.",
      "He initially apprenticed at age 12 with Luciano Borzone", sq="circa", date_basis="inferred",
      extra_sources=[S("He was active in Genoa."), WD("P20")]),
    E("rome", 1639, 1639, "journey", "temporary", "well_documented",
      "Travelled to Rome, visiting painters' studios.", "In 1639, Assereto he travelled to Rome where he visited the studios of various painters."),
])

src = IT("Evaristo Baschenis")
save("baschenis", [
    E("bergamo", 1643, 1677, "workshop", "long_term", "well_documented",
      "Back in Bergamo after his apprenticeship with Barbelli (1639-42); ordained priest in 1643; active mainly in his native city until his death.",
      "Nel 1643, rientrato dall'apprendistato col pittore Barbelli", src=src,
      extra_sources=[S("active mainly around his native city of Bergamo"), WD("P20")]),
    E("rome", 1650, 1650, "temporary_visit", "temporary", "well_documented",
      "Three months in Rome in the Jubilee year.", "a Roma (nel 1650, anno giubilare, vi soggiornò tre mesi)", src=src),
], curator_notes="Apprenticeship 1639-1642 with Gian Giacomo Barbelli of Crema: the place is not stated, so it is not mapped. Undated trips to Venice, Mantua and Milan are also not mapped.")


# ---- Eighteenth century ------------------------------------------------------------------------------
save("ceruti", [
    E("brescia", 1711, 1735, "long_term_residence", "long_term", "well_documented",
      "Moved with his family to Brescia (parish of Sant'Agata) in 1711; married there in 1717; documented there c. 1721-1733 (the 'Pitocchetto' paintings).",
      "In 1711, he moved with his family, comprising his parents, a brother and four little sisters, to the town of Brescia",
      extra_sources=[S("From around 1721 to 1733, the artist is documented in Brescia.")], eq="circa", date_basis="inferred"),
    E("venice", 1736, 1736, "professional_activity", "temporary", "well_documented",
      "Moved first to Venice (frescoes in Palazzo Grassi 1736).", "Nel 1736 l'artista lombardo si trasferì prima a Venezia e poi a Padova",
      src=IT("Giacomo Ceruti")),
    E("padua", 1737, 1739, "professional_activity", "long_term", "well_documented",
      "Activity for the Santo and other Paduan churches documented over the following three years.",
      "dove la sua attività per la basilica del Santo e per altre chiese è documentata nel triennio successivo", src=IT("Giacomo Ceruti")),
    E("milan", 1742, 1745, "documented_presence", "long_term", "well_documented",
      "Back in Milan, documented 1742-1745.", "tornò a Milano, dove è documentata la sua presenza nel triennio dal 1742 al 1745", src=IT("Giacomo Ceruti")),
    E("piacenza", 1745, None, "professional_activity", "unknown", "approximate",
      "Then moved to Piacenza (undated).", "trasferendosi in seguito a Piacenza", src=IT("Giacomo Ceruti"), sq="after"),
], curator_notes="Born and died in Milan (Wikidata, Italian Wikipedia).")

src = IT("Marco Ricci")
save("marco-ricci", [
    E("milan", 1694, 1696, "education", "long_term", "approximate",
      "First instruction from his uncle Sebastiano Ricci, likely in Milan.",
      "received his first instruction in art from his uncle, Sebastiano Ricci, likely in Milan in 1694-6.", location_basis="inferred"),
    E("venice", 1696, 1696, "temporary_visit", "temporary", "well_documented",
      "Went to Venice with his uncle, but had to flee the city after a brawl.", "He left for Venice with his uncle in 1696, but had to flee the city."),
    E("florence", 1706, 1707, "professional_activity", "temporary", "well_documented",
      "Worked with his uncle on the Sala d'Ercole, Palazzo Fenzi (Marucelli), Florence.",
      "In 1706-7, he worked with his uncle on the decoration of the Sala d'Ercole in the Palazzo Fenzi, located in Florence."),
    E("london", 1708, 1710, "professional_activity", "long_term", "well_documented",
      "Went to London with the Earl of Manchester and Pellegrini to paint opera scenery (Queen's Theatre, Haymarket).",
      "Nel 1708 seguì Charles Montagu, Conte di Manchester, a Londra", src=src,
      extra_sources=[S("in late 1708 Ricci traveled to England")]),
    E("venice", 1711, 1711, "temporary_visit", "temporary", "disputed",
      "Returned to Venice (1711, English Wikipedia; end of 1710, Italian Wikipedia).", "Ricci returned to Venice in 1711",
      extra_sources=[S("Rientrato a Venezia alla fine del 1710", src)]),
    E("london", 1712, 1716, "professional_activity", "long_term", "disputed",
      "Back in England with his uncle Sebastiano (1712-1716, English Wikipedia; 1711-1714, Italian Wikipedia).",
      "but came back to England with his uncle Sebastiano the following year",
      extra_sources=[S("dal 1711 al 1714 fu di nuovo a Londra, stavolta in compagnia dello zio Sebastiano", src)]),
    E("venice", 1716, 1730, "final_residence", "long_term", "confirmed",
      "Settled in Venice, living with his uncle until his death (Fraglia dei pittori 1726-27).",
      "Marco Ricci returned to Venice in 1716, living with his uncle there until his death.", extra_sources=[WD("P20")]),
], curator_notes="An undated stay in Rome ('He visited Rome') and a stop in the Netherlands in 1708 are not mapped.")

save("bonito", [
    E("portici", 1736, 1742, "professional_activity", "long_term", "well_documented",
      "Frescoes for the Bourbons in the Royal Palace of Portici.",
      "Tra il 1736 e il 1742 Bonito lavorò per i Borboni per la decorazione a fresco della Reggia di Portici.", src=IT("Giuseppe Bonito"),
      extra_sources=[S("Between the 1736 and 1742 Bonito worked for the House of Borbon in the royal Palace of Portici.")]),
    E("naples", 1751, 1789, "appointment", "long_term", "well_documented",
      "Pittore di camera (1751) and director of the Naples Accademia di Belle Arti from 1755; died in Naples.",
      "He was appointed pittore di camera in 1751", extra_sources=[S("from 1755 onwards was director of the Accademia di Belle Arti di Napoli"), WD("P20")]),
], curator_notes="Pupil of Solimena in Naples (undated). Born at Castellammare di Stabia (Wikidata, Italian Wikipedia); birth date 1 November (Italian) or 11 January (English) 1707.")

src = IT("Pietro Rotari")
save("rotari", [
    E("venice", 1725, 1727, "education", "long_term", "disputed",
      "Lived in Venice (1725-1727, English Wikipedia; 1723-1725, Italian Wikipedia), studying Veronese and meeting Piazzetta.",
      "moved and lived in Venice from 1725 to 1727", extra_sources=[S("Tra il 1723 e il 1725 si trasferì a Venezia", src)]),
    E("rome", 1728, 1732, "education", "long_term", "well_documented",
      "In Francesco Trevisani's studio in Rome (1728-1732; from 1725 according to Italian Wikipedia).",
      "He then joined the studio of Francesco Trevisani in Rome (1728-1732).",
      extra_sources=[S("Dal 1725 al 1729 fu a Roma, alla scuola di Francesco Trevisani, dove rimase sino al 1732", src)]),
    E("naples", 1732, 1734, "education", "long_term", "well_documented",
      "Worked with Francesco Solimena in Naples (from 1731 according to English Wikipedia).",
      "anno in cui si trasferì a Napoli", src=src,
      extra_sources=[S("Between 1731 and 1734, he worked with Francesco Solimena in Naples.")]),
    E("verona", 1734, 1750, "workshop", "long_term", "approximate",
      "Returned to Verona and opened a studio (Four Martyrs altarpiece, 1745).", "He then returned then to Verona, where he started a studio.",
      sq="circa", eq="circa", date_basis="inferred"),
    E("vienna", 1750, 1750, "appointment", "long_term", "well_documented",
      "Moved to Vienna.", "In 1750, he had moved to Vienna.", sq="by"),
    E("dresden", None, None, "appointment", "long_term", "approximate",
      "Worked for the Saxon court of Augustus III in Dresden (undated).",
      "From there he moved to Dresden and to work with the court of Augustus III of Poland."),
    E("saint-petersburg", 1756, 1762, "final_residence", "long_term", "confirmed",
      "Invited to Russia by Empress Elizabeth; court portraitist in St Petersburg; died there.",
      "In 1756, he was invited to Russia by the court of the Tsarina Elizabetta Petrovna.", extra_sources=[WD("P20")]),
])

save("queirolo", [
    E("rome", 1734, 1752, "workshop", "long_term", "well_documented",
      "Trained in Giuseppe Rusconi's studio in Rome; from the mid-1730s decorative sculpture for Roman projects (San Giovanni dei Fiorentini 1734-35, Santa Maria Maggiore 1742-43).",
      "From the mid-1730s Queirolo produced decorative sculptures for important architectural projects in Rome.", sq="circa",
      extra_sources=[S("completed his training in Giuseppe Rusconi's studio in Rome")]),
    E("naples", 1752, 1762, "final_residence", "long_term", "well_documented",
      "Summoned to Naples by Raimondo di Sangro to direct the Cappella Sansevero sculpture (Disinganno 1752-59); died in Naples.",
      "He was summoned to Naples in 1752 by Raimondo di Sangro, Prince of Sansevero",
      extra_sources=[S("Dal 1752 a Napoli lavorò soprattutto alla decorazione", IT("Francesco Queirolo")), WD("P20")]),
], curator_notes="Born in Genoa in 1704 and trained there under Bernardo Schiaffino (undated).")

save("sabatini", [
    E("rome", None, None, "education", "long_term", "approximate",
      "Studied architecture in Rome and married Luigi Vanvitelli's daughter there (undated).", "Born in Palermo, he studied architecture in Rome.",
      extra_sources=[S("Studiò architettura a Roma, dove sposò Maria Cecilia Vanvitelli", IT("Francesco Sabatini (architetto)"))]),
    E("caserta", None, None, "professional_activity", "long_term", "approximate",
      "Took part in building the Palace of Caserta for Charles of Bourbon (undated).",
      "His first contact with the Spanish monarchy occurred when he participated in the construction of the Palace of Caserta"),
    E("madrid", 1760, 1797, "appointment", "long_term", "confirmed",
      "Called to Madrid by Charles III in 1760; royal architect (Royal Palace staircase, Puerta de Alcalá, sewers, customs house); died in Madrid.",
      "he called Sabatini to Madrid in 1760", extra_sources=[S("He died in Madrid on February 19, 1797.")]),
], associations=[A("aranjuez", 1765, "design", "Convent of San Pascual, Aranjuez (1765-1770).", "Convent of San Pascual, in Aranjuez (1765-1770).")],
   curator_notes="Death date: 19 February (English Wikipedia) or 19 December (Italian Wikipedia) 1797.")
