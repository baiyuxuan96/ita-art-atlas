"""Promotion batch 2: the best-documented automatic-tier artists, weighted towards the periods where
the artist population is largest (Baroque, eighteenth century) and balanced by region. Curated 2026-12-03.
Curated records replace the automatic ones by QID. Rules as before.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save, wp

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")

# ---- Medieval / Early Renaissance -------------------------------------------------------------------
save("bernardo-daddi", [
    E("florence", 1319, 1348, "workshop", "long_term", "well_documented",
      "Enrolled in the Arte dei Medici e Speziali by 1319; documented in Florence 1320-1348 (Ognissanti triptych 1328); died of plague 1348.",
      "documentato dal 1320 al 1348 a Firenze", src=IT("Bernardo Daddi"),
      extra_sources=[S("Iscritto all'Arte dei Medici e degli Speziali sin dal 1319", IT("Bernardo Daddi"))], sq="by"),
], curator_notes="Born at Borgo San Lorenzo (Italian Wikipedia) or Florence (Wikidata), c. 1280/1290.")

save("antonio-del-pollaiuolo", [
    E("florence", 1457, 1484, "workshop", "long_term", "well_documented",
      "Goldsmith and painter's workshop in Florence (own shop by 1459; premises opposite Palazzo Vecchio leased from 1464).",
      "By 1459 Antonio had his own workshop, as a goldsmith and painter", sq="circa", location_basis="inferred",
      extra_sources=[S("In 1464 he signed a lease for well-located premises, on the Via Vaccherrechia opposite the Palazzo Vecchio.")]),
    E("rome", 1484, 1498, "final_residence", "long_term", "well_documented",
      "Spent his last years in Rome (papal tombs of Sixtus IV and Innocent VIII); died there.",
      "Antonio trascorse l'ultima fase della sua vita a Roma; partì nel 1484", src=IT("Antonio del Pollaiolo"), extra_sources=[WD("P20")]),
])

src = IT("Carlo Crivelli")
save("carlo-crivelli", [
    E("venice", 1444, 1457, "education", "long_term", "well_documented",
      "Son of a painter in the parish of San Moisè, Venice; trained in Venice (and Padua); imprisoned for adultery in 1457.",
      "Un documento del 13 ottobre 1444 attesta che Carlo Crivelli è figlio del pittore Iachobus de Chriveris, abitante a Venezia nella parrocchia di San Moisè", src=src,
      extra_sources=[S("He was master of his own shop when sent to prison for adultery in 1457.")]),
    E("zadar", 1463, 1465, "long_term_residence", "long_term", "confirmed",
      "Master painter, citizen and resident of Zadar in Venetian Dalmatia.", "Qui Crivelli è citato in due atti notarili del 23 giugno 1463 e dell'11 settembre 1465, come maestro pittore, cittadino e abitante della città dalmata", src=src),
    E("ascoli-piceno", 1468, 1495, "final_residence", "long_term", "approximate",
      "Career in the Marche from 1468 (Ascoli Piceno altarpiece 1473 still in situ); died there (probably) c. 1495.",
      "Carlo Crivelli died in the Marche (probably Ascoli Piceno) around 1495.", sq="circa", eq="circa", date_basis="inferred",
      extra_sources=[S("The dates he signed on the pictures that survive extend from 1468")], location_basis="inferred"),
])

src = IT("Giuliano da Sangallo")
save("giuliano-da-sangallo", [
    E("rome", 1465, 1469, "education", "long_term", "well_documented",
      "Youthful stay in Rome studying and drawing antiquities.", "Durante un giovanile soggiorno romano tra il 1465 e il 1469, studiò e disegnò le antichità", src=src),
    E("florence", 1470, 1494, "workshop", "long_term", "well_documented",
      "Architect in Florence with his brother; Lorenzo de' Medici's favourite architect (Poggio a Caiano villa from 1480/1485).",
      "A partire dal 1470, lavorò come architetto a Firenze, in collaborazione con il fratello", src=src, eq="circa", date_basis="inferred"),
    E("naples", 1488, 1488, "journey", "temporary", "well_documented",
      "Sent by Lorenzo to Naples (palace design for Ferrante of Aragon).", "Nel 1488 Lorenzo", src=src,
      extra_sources=[S("In 1488, after the initial plans were set for the villa in Poggia a Caiano, Lorenzo de' Medici commissioned Giuliano to build a castle for Ferrante of Aragon")]),
    E("rome", 1513, 1515, "appointment", "long_term", "approximate",
      "Recalled to Rome under Leo X to work on St Peter's after Bramante's death.",
      "Giuliano was recalled to Rome from Floren", sq="circa", date_basis="inferred"),
], associations=[A("poggio-a-caiano", 1485, "design", "Medici villa at Poggio a Caiano.", "Construction on the villa began in 1485")],
   curator_notes="Died in Florence in 1516.")

src = IT("Domenico Beccafumi")
save("beccafumi", [
    E("rome", 1510, 1512, "education", "long_term", "approximate",
      "Went to Rome around 1510 to study (Michelangelo, Raphael); soon returned to Siena.",
      "A Roma Intorno al 1510 Domenico andò a Roma", src=src, sq="circa", eq="circa", date_basis="inferred",
      extra_sources=[S("In 1509 he travelled to Rome, where he learned from the artists who had just done their first work in the Vatican, but soon returned to Siena.")],
      notes="1509 (English Wikipedia) or c. 1510 (Italian Wikipedia)."),
    E("siena", 1513, 1551, "workshop", "long_term", "well_documented",
      "Active predominantly in Siena; directed the Cathedral pavement 1517-1544; died there.",
      "he also directed the celebrated pavement of the cathedral of Siena from 1517 to 1544", sq="circa", date_basis="inferred",
      extra_sources=[S("was an Italian Renaissance-Mannerist painter active predominantly in Siena")]),
])

# ---- High / Late Renaissance -------------------------------------------------------------------------
save("sanmicheli", [
    E("orvieto", 1509, 1527, "appointment", "long_term", "well_documented",
      "Went to Orvieto, where he stayed two decades (capomaestro of the Cathedral from 1512).", "Nel 1509 si recò quindi a Orvieto, dove rimase per i successivi due decenni.",
      src=IT("Michele Sanmicheli"), extra_sources=[S("In 1512, a great opportunity presented itself to him: he was offered the role of master builder at the construction site of the Orvieto Cathedral")]),
    E("verona", 1527, 1559, "final_residence", "long_term", "confirmed",
      "Returned to Verona; superintendent of its military works (1530) for the Venetian Republic; died there.",
      "After finishing his service for Clement VII Sanmicheli decided to return, in 1527, to Verona",
      extra_sources=[S("he was officially appointed superintendent of the military factories of Verona (a position he would hold until his death)")]),
    E("zadar", 1534, 1534, "journey", "temporary", "well_documented",
      "Left for Zadar at the request of the Venetian Senate (fortifications).", "In October 1534 Sanmicheli left for Zadar at the request of the Senate of the Republic"),
    E("venice", 1541, 1541, "professional_activity", "unknown", "approximate",
      "Palazzo Corner Mocenigo in Venice.", "In 1541 he designed the Corner Mocenigo Palace in Venice", location_basis="inferred",
      notes="Venetian works are designs; presence in Venice is inferred."),
], curator_notes="Between 1537 and 1540 he 'travelled almost continuously' to inspect the Republic's eastern fortifications (places not itemised).")

save("antonio-da-sangallo-younger", [
    E("rome", 1503, 1546, "long_term_residence", "long_term", "confirmed",
      "Followed his uncles to Rome (1503); assistant to Bramante; architect of St Peter's (1520) and of all papal buildings (1536).",
      "Nel 1503, molto giovane, si recò a Roma con lo zio Giuliano", src=IT("Antonio da Sangallo il Giovane"),
      extra_sources=[S("Fu nominato da papa Paolo III architetto di tutte le fabbriche pontificie nel 1536.", IT("Antonio da Sangallo il Giovane"))]),
    E("terni", 1546, 1546, "death", "point", "confirmed", "Died at Terni.", None, extra_sources=[WD("P20"), WD("P570")]),
])

save("alessandro-allori", [
    E("florence", 1541, 1554, "education", "long_term", "well_documented",
      "Raised and trained by Bronzino after his father's death.", "After the death of his father in 1541, Allori was brought up and trained in art by the mannerist painter Agnolo Bronzino",
      location_basis="inferred"),
    E("rome", 1554, 1560, "education", "long_term", "well_documented",
      "Study trip to Rome.", "Allori supplemented his training with a study trip to Rome between 1554 and 1560"),
    E("florence", 1560, 1607, "final_residence", "long_term", "confirmed",
      "Returned to Florence (Montauto chapel); First Consul of the Accademia del Disegno (1573); head of the Medici tapestry works (1581); died there.",
      "Ritorna a Firenze nel 1560", src=IT("Alessandro Allori"), extra_sources=[S("He served as First Consul of the Accademia del Disegno in 1573")]),
    E("poggio-a-caiano", 1578, 1582, "professional_activity", "temporary", "well_documented",
      "Frescoes at the Medici villa.", "Between 1578 and 1582 he worked in the Medici Villa di Poggio a Caiano"),
])

save("domenico-fontana", [
    E("rome", 1563, 1592, "appointment", "long_term", "well_documented",
      "Joined his brother in Rome (1563); architect to Sixtus V (Vatican obelisk 1586, Lateran Palace); dismissed and driven to Naples.",
      "He went to Rome in 1563, to join his elder brother.", eq="circa", date_basis="inferred",
      extra_sources=[S("In 1586 he erected the 320-ton Vatican obelisk"), S("he was driven to Naples.")]),
    E("naples", 1592, 1607, "final_residence", "long_term", "well_documented",
      "Driven to Naples after his dismissal; worked there until his death.", "caused him to be dismissed from his post, and he was driven to Naples.",
      sq="circa", date_basis="inferred", extra_sources=[WD("P20")], notes="Year of the move not given in the cited text."),
], curator_notes="Born at Melide, then a Swiss bailiwick (today Ticino): foreign-born, category B.")

save("maderno", [
    E("rome", 1576, 1629, "long_term_residence", "long_term", "well_documented",
      "In Rome with his uncle Domenico Fontana from the years of Gregory XIII; Santa Susanna façade (1597-1603), St Peter's façade (completed 1612); died in Rome.",
      "alcuni documenti ne attestano la presenza sin dagli anni del pontificato di papa Gregorio XIII (1572-1", src=IT("Carlo Maderno"),
      sq="circa", date_basis="inferred", extra_sources=[WD("P20")], notes="Arrival 'from the years of Gregory XIII (1572-1585)'; start placed c. 1576."),
], curator_notes="Born at Capolago (Swiss bailiwick, today Ticino): foreign-born, category B.")

save("palma-giovane", [
    E("rome", 1567, 1572, "education", "long_term", "well_documented",
      "Sent to Rome by Guidobaldo II della Rovere, Duke of Urbino.", "sending him to Rome, where he remained until about 1572", eq="circa",
      extra_sources=[S("nel maggio 1567, inviò", IT("Palma il Giovane"))]),
    E("venice", 1572, 1628, "final_residence", "long_term", "well_documented",
      "Venetian career (Doge's Palace after the 1577 fire); dominant painter after Tintoretto's death (1594); died there.",
      "Palma's first major public commission arrived after a 1577 fire in the Doge's Palace", sq="circa", date_basis="inferred",
      extra_sources=[S("After Tintoretto's death (1594), Palma became Venice's dominant artist"), WD("P20")]),
])

save("ligorio", [
    E("rome", 1534, 1568, "long_term_residence", "long_term", "well_documented",
      "Moved to Rome (1534): façade painter, antiquarian, papal architect to Paul IV and Pius IV (Casina of Pius IV, Belvedere).",
      "Nel 1534 si trasferì a Roma", src=IT("Pirro Ligorio"), eq="circa", date_basis="inferred",
      extra_sources=[S("nel 1557 divenne architetto di Paolo IV", IT("Pirro Ligorio"))]),
    E("ferrara", 1568, 1583, "final_residence", "long_term", "approximate",
      "Ducal Antiquary at Ferrara; died there.", "served as the Ducal Antiquary in Ferra", sq="circa", date_basis="inferred", extra_sources=[WD("P20")],
      notes="Start of the Ferrara post is not dated in the cited text."),
])

# ---- Baroque ----------------------------------------------------------------------------------------------
lead = "Francesco Albani or Albano (17 March or 17 August 1578 - 4 October 1660) was an Italian Baroque painter of Albanian descent who was active in Bologna (1591-1600; 1609; 1610; 1618-1622), Rome (1600-1609; 1610-1617; 1623-1625), Viterbo (1609-1610), Mantua (1621-1622) and Florence (1633)."
save("albani", [
    E("bologna", 1591, 1600, "education", "long_term", "confirmed", "Training with Calvaert and in the Carracci academy.", lead),
    E("rome", 1600, 1609, "long_term_residence", "long_term", "confirmed", "First Roman period (San Diego chapel with Annibale's designs).", lead),
    E("viterbo", 1609, 1610, "professional_activity", "temporary", "well_documented", "Active in Viterbo.", lead),
    E("rome", 1610, 1617, "long_term_residence", "long_term", "confirmed", "Second Roman period (Palazzo Verospi, 1616).", lead),
    E("bologna", 1618, 1622, "long_term_residence", "long_term", "confirmed", "Back in Bologna.", lead),
    E("mantua", 1621, 1622, "professional_activity", "temporary", "well_documented", "Active in Mantua.", lead),
    E("rome", 1623, 1625, "long_term_residence", "long_term", "confirmed", "Third Roman period.", lead),
    E("florence", 1633, 1633, "temporary_visit", "temporary", "well_documented", "Active in Florence.", lead),
    E("bologna", 1625, 1660, "final_residence", "long_term", "approximate", "Later career in Bologna; died there.", None, sq="after", date_basis="inferred",
      extra_sources=[WD("P20")], notes="Residence after 1625 inferred from his death in Bologna; the 1633 Florence stay interrupts it."),
])

save("longhena", [
    E("venice", 1621, 1682, "appointment", "long_term", "confirmed",
      "Venetian architect from the early 1620s (Palazzo Malipiero 1621-22; Santa Maria della Salute from 1631); Proto of the Procurators (1640); died at his home at San Severo.",
      "Iniziò poco più che ventenne a mettersi in luce con i rifacimenti del palazzo Malipiero (1621-1622)", src=IT("Baldassare Longhena"),
      extra_sources=[S("On 16 December 1640, Longhena was appointed Proto dei Procuratori"), S("Baldassare Longhena died at his home in Corte Rotto at San Severo in 1682.")]),
], associations=[A("chioggia", 1624, "design", "Chioggia Cathedral (1624-1647).", "One of his largest designs was the Chioggia Cathedral, executed between 1624 and 1647.")])

save("carlo-dolci", [
    E("florence", 1616, 1686, "long_term_residence", "long_term", "confirmed",
      "Born and active in Florence (studio at Casa Zuccari; Accademia del Disegno 1648); died there.",
      "Carlo Dolci was born in Florence on 25 May 1616", extra_sources=[S("aprì un proprio studio a Firenze presso Casa Zuccari e nel 1648 fu ammesso all'Accademia del Disegno", IT("Carlo Dolci"))]),
    E("innsbruck", 1672, 1672, "journey", "temporary", "confirmed",
      "Travelled to Innsbruck to portray Archduchess Claudia de' Medici.", "In 1672 Dolci travelled to Innsbruck to paint the Archduchess Claudia de' Medici"),
])

src = IT("Bartolomeo Manfredi")
save("manfredi", [
    E("mantua", 1596, 1596, "documented_presence", "temporary", "well_documented",
      "Charged in Mantua at fourteen for carrying weapons at night.", "Al 1596 è documentata una denuncia che l'allora quattordicenne ebbe a Mantova", src=src),
    E("rome", 1603, 1622, "final_residence", "long_term", "approximate",
      "In Rome (trained with Pomarancio; Caravaggist career c. 1609-1622); died there.",
      "Nella città pontificia il Manfredi si perfezionò nel disegno al seguito di Cristoforo Roncalli", src=src, sq="circa", date_basis="inferred",
      extra_sources=[S("Manfredi died in Rome in 1622.")], notes="Start bounded by the 1603 trial mention ('may have been a pupil of Caravaggio in Rome')."),
])

save("fetti", [
    E("rome", 1604, 1613, "education", "long_term", "approximate",
      "Born and apprenticed in Rome (Cigoli or Commodi).", "is said to have apprenticed initially under Ludovico Cigoli, or his pupil Andrea Commodi in Rome", sq="circa", date_basis="inferred"),
    E("mantua", 1613, 1622, "appointment", "long_term", "well_documented",
      "Court painter to Ferdinando Gonzaga.", "He then worked in Mantua from 1613 to 1622, patronized by the Cardinal, later Duke Ferdinando I Gonzaga.",
      notes="Italian Wikipedia dates the move to 1614."),
    E("venice", 1622, 1623, "final_residence", "long_term", "well_documented",
      "Moved to Venice after feuds in Mantua; died there.", "In August or September 1622, his feuds with some prominent Mantuans led him to move to Venice"),
])

save("grechetto", [
    E("genoa", 1609, 1632, "education", "long_term", "approximate", "Early career in Genoa (studied van Dyck and Rubens).", "was an Italian Baroque painter, printmaker and draftsman, of the Genoese school", date_basis="inferred"),
    E("rome", 1634, 1645, "long_term_residence", "long_term", "well_documented", "Lived in Rome (Accademia di San Luca 1634).", "He lived in Rome from 1634 to about 1645, then returned to Genoa.", eq="circa",
      extra_sources=[S("viene ammesso nell'Accademia di San Luca (1634)", IT("Giovanni Benedetto Castiglione"))], notes="Italian Wikipedia dates the move to 1632."),
    E("genoa", 1645, 1647, "long_term_residence", "long_term", "approximate", "Returned to Genoa (Nativity for San Luca, 1645).", "then returned to Genoa."),
    E("rome", 1647, 1651, "long_term_residence", "long_term", "well_documented", "Back in Rome.", "He was back in Rome in 1647, before moving in 1651 to be a court artist in Mantua"),
    E("mantua", 1651, 1664, "final_residence", "long_term", "well_documented", "Court artist to Duke Carlo II Gonzaga; died in Mantua.", "before moving in 1651 to be a court artist in Mantua for Duke Carlo II", extra_sources=[WD("P20")]),
])

save("magnasco", [
    E("milan", 1682, 1703, "long_term_residence", "long_term", "approximate",
      "Taken to Milan (c. 1682); trained with Filippo Abbiati.", "Alessandro Magnasco venne affidato ad un mercante della sua città natale che, nel 1682 circa, lo cond", src=IT("Alessandro Magnasco"), sq="circa"),
    E("florence", 1703, 1710, "appointment", "long_term", "well_documented",
      "In the service of Grand Prince Ferdinando de' Medici.", "Dal 1703 al 1710 Magnasco fu a Firenze al servizio del Gran Principe Ferdinando de' Medici", src=IT("Alessandro Magnasco"),
      notes="English Wikipedia gives 1703-09 or 1709-11."),
    E("milan", 1711, 1735, "long_term_residence", "long_term", "well_documented",
      "Back in Milan (triumphal entry of Charles VI; works for Count Colloredo).", "Nel 1711, tornato a Milano", src=IT("Alessandro Magnasco")),
    E("genoa", 1735, 1749, "final_residence", "long_term", "confirmed", "Returned to his native Genoa; died there.", "Magnasco labored in Milan until 1735, when he returned to his native Genoa."),
])

save("valentin", [
    E("rome", 1613, 1632, "final_residence", "long_term", "well_documented",
      "In Rome before the end of 1613 (Sandrart); in the parish of Santa Maria del Popolo in 1620; died there.",
      "Valentin de Boulogne viene menzionato a Roma da Joachim von Sandrart prima della fine del 1613", src=IT("Valentin de Boulogne"), sq="by",
      extra_sources=[S("Valentin is recorded in Italy in the stati d'anime for 1620, when he was living in the parish of Santa Maria del Popolo."), WD("P20")]),
], curator_notes="Born at Coulommiers (France): foreign-born, category B.")

save("sustermans", [
    E("antwerp", 1609, 1616, "education", "long_term", "well_documented", "Pupil of Willem de Vos in the Antwerp guild.", "He was in 1609 registered as a pupil of Willem (or Gilliam) de Vos"),
    E("paris", 1616, 1618, "education", "long_term", "well_documented", "In Frans Pourbus the Younger's workshop.", "He left Antwerp for Paris in 1616, where he spent about two years in the workshop of Frans Pourbus the Younger"),
    E("mantua", 1620, 1621, "professional_activity", "temporary", "approximate", "Active in Mantua.", "In 1620 to early 1621 he was active in Mantua"),
    E("florence", 1620, 1681, "appointment", "long_term", "confirmed",
      "Reached Florence with the Medici tapestry weavers (October 1620); Medici court painter for six decades; died there.",
      "The party likely reached Florence in October 1620.", extra_sources=[S("On 20 April 1621 he is first documented in Florence"), WD("P20")]),
    E("vienna", 1623, 1624, "professional_activity", "temporary", "well_documented", "Commissions for Emperor Ferdinand II.", "In 1623 and 1624 he worked in Vienna on commissions from the Holy Roman Emperor Ferdinand II."),
    E("rome", 1627, 1627, "journey", "temporary", "well_documented", "Portraits of Urban VIII and the cardinals.", "where in 1627 he painted portraits of Pope Urban VIII and most of the cardinals at the Vatican."),
    E("parma", 1639, 1639, "temporary_visit", "temporary", "well_documented", "Stay at the Farnese court.", "Other travels included a 1639 stay at the Farnese court in Parma"),
], curator_notes="Born in Antwerp: foreign-born, category B.")

# ---- Eighteenth century --------------------------------------------------------------------------------------
save("pittoni", [
    E("venice", 1687, 1767, "long_term_residence", "long_term", "confirmed",
      "Born in Venice and 'unwilling to leave Venice'; guild member 1716, president of the Academy 1758; died there.",
      "Pittoni was unwilling to leave Venice and travelled little", extra_sources=[S("Pittoni was born in Venice on 6 June 1687."), WD("P20")]),
], curator_notes="A possible 1720 journey to France is only 'may have' and is not mapped.")

save("appiani", [
    E("milan", 1769, 1783, "education", "long_term", "well_documented",
      "Trained in Milan (Carlo Maria Giudici; Brera Academy from 1776).", "In 1776, he entered the Brera Academy of Fine Arts", sq="circa", date_basis="inferred", location_basis="inferred",
      extra_sources=[S("nel 1769, allocò il giovane figlio dapprima sotto la guida di un «maestro mediocrissimo», e poi nella scuola privata di Carlo Maria Giudici", IT("Andrea Appiani"))]),
    E("caglio", 1776, 1777, "professional_activity", "temporary", "well_documented", "Début fresco of Saints Gervasio and Protasio.", "Appiani made his début with the fresco dedicated to Saints Gervasio and Protasio, executed in 1776-7 for the church at Caglio."),
    E("florence", 1783, 1784, "professional_activity", "temporary", "well_documented", "Stage designer in Florence.", "Between 1783 and 1784, he worked successfully in Florence as a stage designer."),
    E("milan", 1784, 1817, "final_residence", "long_term", "approximate", "Milanese career (director of the Brera Pinacoteca 1807); died in Milan.", "Nel 1807 viene nominato direttore della Pinacoteca di Brera.",
      src=IT("Andrea Appiani"), sq="circa", date_basis="inferred", extra_sources=[WD("P20")]),
])

save("piermarini", [
    E("naples", 1765, 1769, "professional_activity", "long_term", "well_documented",
      "Draughtsman for Luigi Vanvitelli in Naples.", "for whom he worked as a draughtsman after 1765 in Naples", sq="after"),
    E("milan", 1769, 1798, "appointment", "long_term", "well_documented",
      "Followed Vanvitelli to Milan (Palazzo Reale); imperial architect; professor at the Brera Academy (1776).",
      "Nel 1769 Piermarini si recò a Milano al seguito di Vanvitelli", src=IT("Giuseppe Piermarini"), eq="circa", date_basis="inferred",
      extra_sources=[S("Piermarini was appointed professor in the Academy of Fine Arts of Brera")], notes="End of the Milanese years not dated in the cited text; died at Foligno in 1808."),
], associations=[A("pavia", 1771, "commission", "Renovation of the University of Pavia.", "Giuseppe Piermarini fu incaricato nel 1771 dal cancelliere Wenzel Anton von Kaunitz-Rietberg di rinnovare l'università di Pavia", src=IT("Giuseppe Piermarini"))])

save("conca", [
    E("naples", 1693, 1706, "education", "long_term", "well_documented", "Trained in Francesco Solimena's Neapolitan school.", "Si formò alla scuola napoletana di Francesco Solimena a partire dal 1693.", src=IT("Sebastiano Conca")),
    E("rome", 1706, 1752, "long_term_residence", "long_term", "well_documented",
      "Settled in Rome with his brother; academy (1710); Accademia di San Luca (1718), its Principe 1729-31 and 1739-41.",
      "In 1706, along with his brother Giovanni, who acted as his assistant, he settled in Rome",
      extra_sources=[S("Dal 1707 si trasferì a Roma col fratello Giovanni", IT("Sebastiano Conca"))], notes="1706 (English) or 1707 (Italian)."),
    E("turin", 1721, 1726, "professional_activity", "temporary", "approximate",
      "Worked for the Savoy (Venaria 1721-1725, Superga 1726).", "He worked for a period of time for the Savoy family in Turin", location_basis="explicit"),
    E("naples", 1752, 1764, "final_residence", "long_term", "well_documented", "Returned to Naples under Charles III (Santa Chiara frescoes); died there.", "He returned to Naples in 1752"),
])

save("de-mura", [
    E("naples", 1708, 1741, "workshop", "long_term", "well_documented",
      "In Solimena's studio until 1730, then independent Neapolitan career (Nunziatella dome 1732).",
      "a partire dal 1708 entrò a far parte dello studio di Francesco Solimena, dove rimase fino al 1730", src=IT("Francesco De Mura"), location_basis="inferred"),
    E("turin", 1741, 1743, "appointment", "long_term", "confirmed", "Lived in Turin, working in the Royal Palace.", "From 1741 to 1743, de Mura lived in Turin"),
    E("naples", 1743, 1782, "final_residence", "long_term", "approximate", "Back in Naples; died there.", None, sq="after", date_basis="inferred", extra_sources=[WD("P20")]),
])

save("rinaldi", [
    E("saint-petersburg", 1751, 1754, "professional_activity", "long_term", "well_documented",
      "Arrived in St Petersburg (22 June 1751); worked for Hetman Razumovsky.", "Antonio Rinaldi giunse a San Pietroburgo il 22 giugno 1751", src=IT("Antonio Rinaldi (architetto)"),
      notes="Both articles also mention a 1751 trip to England; residences in today's Ukraine are not located in the cited text."),
    E("oranienbaum", 1754, 1784, "appointment", "long_term", "well_documented",
      "Chief architect of the young court of the future Peter III and Catherine II at Oranienbaum (Chinese Palace 1762-1768).",
      "In 1754, he was appointed chief architect of the young court, i.e., the future Peter III and Catherine II, who resided at Oranienbaum.",
      extra_sources=[S("In 1784, the old master resigned his posts on account of bad health and returned to Italy.")]),
    E("rome", 1784, 1794, "final_residence", "long_term", "approximate", "Returned to Italy; died in Rome.", "He died in Rome in 1794.", sq="after", date_basis="inferred"),
])
print("promotion batch 2 saved")
