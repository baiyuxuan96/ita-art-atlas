"""Phase 4, batch 6: 1700-1799 (eighteenth century). Curated 2026-12-03.

Candidates from data/candidates/eighteenth_1700_1799.json (1,206 candidates, births 1640-1765).
The selection deliberately includes careers outside Europe and at the edges of Europe (Beijing, St
Petersburg, Warsaw, Porto, Lisbon, Madrid), as the brief asks the model to support worldwide locations.
Episodes after 1799 are stored (the data model is not limited) but fall outside the map's time slider.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save, wp

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")
REGION = "Wikidata's place is a region/country, too coarse to map as a point."

# ---- Names from the brief -----------------------------------------------------------------------------
save("guardi", [
    E("venice", 1716, 1735, "workshop", "long_term", "approximate",
      "Family workshop, inherited by his brothers after the father's death in 1716.",
      "later inheriting the family workshop after the father's death in 1716", sq="circa", date_basis="inferred", location_basis="inferred"),
    E("venice", 1735, 1743, "education", "long_term", "well_documented",
      "In the workshop of Michele Marieschi.", "In 1735, Guardi moved to the workshop of Michele Marieschi, where he remained until 1743.", location_basis="inferred"),
    E("murano", 1763, 1763, "professional_activity", "temporary", "well_documented",
      "Miracle of a Dominican Saint for San Pietro Martire.", "In 1763 he worked in Murano, in the church of San Pietro Martire"),
    E("venice", 1782, 1793, "final_residence", "long_term", "approximate",
      "Commissioned by the Venetian government (1782); died at Campiello de la Madona, Cannaregio.",
      "In 1782, Guardi was commissioned by the Venetian government six canvases to celebrate the visit of the Russian Grand Dukes",
      sq="by", extra_sources=[S("Guardi died at Campiello de la Madona in Cannaregio (Venice) in 1793.")]),
])

save("batoni", [
    E("rome", 1727, 1787, "final_residence", "long_term", "confirmed",
      "Left Lucca to study in Rome; the leading Grand Tour portraitist (house and studio in Via Bocca di Leone from 1759); died in Rome.",
      "In 1727, he left his native city to study painting in Rome",
      extra_sources=[S("From 1759, Batoni lived in a large house at 25 Via Bocca di Leone in Rome"),
                     S("he died in Rome in 1787, at the age of 79")]),
])

save("crespi", [
    E("bologna", 1681, 1708, "workshop", "long_term", "approximate",
      "In Carlo Cignani's Accademia del Nudo (1681-1686), then an independent Bolognese career.",
      "Maratti's friend, the Bolognese Carlo Cignani invited Crespi in 1681-82 to join an Accademia del Nudo", location_basis="inferred", eq="before", date_basis="inferred"),
    E("florence", 1708, 1708, "temporary_visit", "temporary", "well_documented",
      "Fled to Florence and won the patronage of Grand Prince Ferdinando de' Medici.",
      "Crespi fled in the middle of the night to Florence in 1708, and gained the patronage of the Grand Duke Ferdinand III de' Medici.",
      eq="at_least", notes="The source calls the patron 'Grand Duke Ferdinand III'; Ferdinando was Grand Prince of Tuscany."),
], curator_notes="Died in Bologna in 1747 (Wikidata).")

save("panini", [
    E("rome", 1711, 1765, "final_residence", "long_term", "confirmed",
      "Moved to Rome (studies with Benedetto Luti and Andrea Locatelli); painter of Roman vedute; died there.",
      "In 1711, he moved to Rome, where he studied drawing with Benedetto Luti", extra_sources=[S("Panini died in Rome on 21 October 1765")]),
])

save("solimena", [
    E("naples", 1674, 1747, "long_term_residence", "long_term", "well_documented",
      "Moved to Naples, encouraged by Cardinal Orsini; leading Neapolitan painter after Luca Giordano.",
      "Encouraged by Cardinal Orsini, he moved to Naples in 1674", extra_sources=[S("He died at Barra, near Naples, in 1747 at the age of 89.")]),
    E("rome", 1701, 1701, "uncertain_presence", "temporary", "approximate",
      "Probable visit to Rome.", "It seems probable that Solimena visited Rome in 1701."),
])

# ---- Venetians abroad -----------------------------------------------------------------------------------
save("sebastiano-ricci", [
    E("venice", 1671, 1681, "education", "long_term", "approximate",
      "Apprenticed to Federico Cervelli.", "In 1671, he was apprenticed to Federico Cervelli of Venice.", eq="circa", date_basis="inferred", location_basis="inferred"),
    E("parma", 1686, 1686, "appointment", "unknown", "approximate",
      "Working for Duke Ranuccio II Farnese.", "In 1686, the Duke Ranuccio II Farnese of Parma commissioned a Pietà", location_basis="inferred"),
    E("turin", 1688, 1688, "exile", "temporary", "approximate",
      "Fled from Bologna to Turin.", "Apparently in 1688, Ricci abandoned his wife and daughter, and fled from Bologna to Turin"),
    E("rome", 1692, 1694, "professional_activity", "long_term", "well_documented",
      "Copying Raphael's Coronation of Charlemagne in the Vatican for Louis XIV.", "In 1692, he was commissioned to copy the Coronation of Charlemagne by Raphael in Vatican City",
      location_basis="inferred", extra_sources=[S("forced Ricci to abandon Rome for Milan")]),
    E("milan", 1695, 1695, "professional_activity", "temporary", "well_documented",
      "Frescoes in the Ossuary Chapel.", "forced Ricci to abandon Rome for Milan, where by November 1695 he completed frescoes"),
    E("venice", 1698, 1708, "long_term_residence", "long_term", "well_documented",
      "Returned to the Venetian Republic for a decade.", "In 1698, he returned to the Venetian republic for a decade."),
    E("florence", 1706, 1707, "professional_activity", "temporary", "well_documented",
      "Frescoes in Palazzo Marucelli and Palazzo Pitti.", "In the summer of 1706, he traveled to Florence"),
    E("london", None, 1716, "appointment", "long_term", "well_documented",
      "In London (Lord Burlington's commission) with his nephew Marco.", "He ultimately accepted foreign patronage in London",
      eq="before", notes="Start of the London stay is not dated in the cited text."),
    E("paris", 1716, 1718, "temporary_visit", "temporary", "well_documented",
      "Paris: met Watteau; applied to the Académie royale.", "By the end of 1716, with his nephew, he left England for Paris"),
    E("venice", 1718, 1734, "final_residence", "long_term", "confirmed",
      "Returned a wealthy man; died in Venice.", "He returned to Venice in 1718 a wealthy man", extra_sources=[S("He died in Venice on 15 May 1734.")]),
    E("turin", 1724, 1729, "appointment", "long_term", "well_documented",
      "Worked intensely for the House of Savoy.", "From 1724 to 1729, Ricci worked intensely for the Royal House of Savoy in Turin."),
])

save("amigoni", [
    E("munich", 1717, 1726, "appointment", "long_term", "well_documented",
      "Working in Bavaria (Nymphenburg 1719, Schleissheim 1725-1729, Ottobeuren).",
      "Starting in 1717, he is documented as working in Bavaria in the Castle of Nymphenburg (1719)", place_name="Bavaria",
      location_basis="inferred", notes="Mapped to Munich (Nymphenburg and Schleissheim are at Munich)."),
    E("venice", 1726, 1730, "long_term_residence", "long_term", "approximate", "Returned to Venice.", "He returned to Venice in 1726."),
    E("london", 1730, 1739, "professional_activity", "long_term", "well_documented",
      "Worked in England (Moor Park, Wolterton Hall, Powis House and Covent Garden theatre in London).",
      "From 1730 to 1739, he worked in England, including at Moor Park, Wolterton Hall, and in London at Powis House and the Theatre Royal, Covent Garden."),
    E("montecassino", 1739, 1739, "professional_activity", "temporary", "approximate",
      "Returned to Italy, surely to Montecassino.", "In 1739, he returned to Italy, perhaps to Naples and surely to Montecassino"),
    E("madrid", 1747, 1752, "final_residence", "long_term", "well_documented",
      "Left Italy for Madrid, encouraged by Farinelli; died there.", "In 1747, he left Italy for Madrid, encouraged by Farinelli", extra_sources=[WD("P20")]),
], curator_notes="Born in Naples (1682), despite older claims of a Venetian birth in 1675.")

save("pellegrini", [
    E("vienna", 1690, 1696, "journey", "long_term", "approximate",
      "Travelled with his master to Moravia and Vienna.", "He travelled with his master to Moravia and Vienna in 1690 and was back in Venice in 1696", eq="before"),
    E("venice", 1696, 1699, "workshop", "long_term", "well_documented",
      "Back in Venice; first surviving works.", "was back in Venice in 1696 where he painted his first surviving works."),
    E("rome", 1699, 1701, "long_term_residence", "long_term", "confirmed", "In Rome.", "He was in Rome from 1699 to 1701."),
    E("london", 1708, 1713, "appointment", "long_term", "confirmed",
      "In England at the invitation of the Earl of Manchester.", "Pellegrini visited England from 1708 to 1713 at the invitation of the Earl of Manchester.",
      place_name="England", location_basis="inferred"),
    E("dusseldorf", 1713, 1714, "appointment", "long_term", "confirmed",
      "Allegories of the life of the Elector Johann Wilhelm.", "In 1713-4 he was in Düsseldorf"),
    E("london", 1719, 1719, "temporary_visit", "temporary", "well_documented",
      "Second, less successful visit to England.", "He returned to England in 1719", place_name="England", location_basis="inferred"),
    E("paris", 1720, 1720, "professional_activity", "temporary", "approximate",
      "Ceiling of John Law's bank (destroyed).", "In about 1720 he painted the ceiling of John Law's Bank in Paris", sq="circa", eq="circa"),
], associations=[
    A("the-hague", None, "work in place", "Golden Room of the Mauritshuis.", "He decorated the Golden Room in the Mauritshuis in The Hague"),
])

save("zuccarelli", [
    E("rome", 1713, 1732, "education", "long_term", "approximate",
      "Apprenticed in Rome to Giovanni Maria Morandi and Pietro Nelli.", "Around the age of eleven or twelve, Zuccarelli began his apprenticeship in Rome", sq="circa", date_basis="inferred",
      extra_sources=[S("Rome and Tuscany (1702-32)")]),
    E("bologna", 1732, 1732, "temporary_visit", "temporary", "well_documented",
      "Stay of several months in Bologna.", "In 1732, after a stay of several months in Bologna, Zuccarelli relocated to Venice."),
    E("venice", 1732, 1752, "long_term_residence", "long_term", "well_documented",
      "Twenty years in Venice.", "Twenty years in Venice (1732-52)"),
    E("bergamo", 1748, 1751, "temporary_visit", "temporary", "well_documented",
      "Frequent trips to Bergamo invited by Francesco Maria Tassi.", "In the years 1748 to 1751, Zuccarelli made frequent trips to Bergamo"),
    E("london", 1752, 1762, "long_term_residence", "long_term", "well_documented",
      "First English period.", "First English period (1752-1762)", location_basis="inferred"),
    E("venice", 1762, 1764, "long_term_residence", "long_term", "confirmed",
      "Venetian interlude; member of the Venetian Academy (1763).", "Zuccarelli arrived in Venice in September 1762"),
    E("london", 1765, 1771, "long_term_residence", "long_term", "well_documented",
      "Second English period; founding member of the Royal Academy (1768).", "Second English period (1765-1771)",
      extra_sources=[S("In 1768, Zuccarelli became a founding member of the Royal Academy of Arts")]),
], curator_notes="Died in Florence in 1788 (Wikidata); his final Italian years are only summarised in the cited text.")

save("domenico-tiepolo", [
    E("wurzburg", 1751, 1753, "professional_activity", "long_term", "confirmed",
      "Assisted his father on the Würzburg Residenz stairwell fresco.", "He assisted his father in Würzburg 1751-3"),
    E("vicenza", 1757, 1757, "professional_activity", "temporary", "well_documented",
      "Frescoes at the Villa Valmarana ai Nani.", "in Vicenza at the Villa Valmarana ai Nani in 1757"),
    E("madrid", 1762, 1770, "professional_activity", "long_term", "well_documented",
      "With his father at the Royal Palace of Madrid.", "and at the Royal Palace of Madrid for Charles III of Spain from 17",
      date_basis="inferred", extra_sources=[S("after the death of his father in 1770, at which time he returned to Venice")],
      notes="Start year is truncated in the source sentence; 1762 follows Giambattista Tiepolo's own Madrid episode."),
    E("venice", 1770, 1804, "final_residence", "long_term", "well_documented",
      "Returned to Venice after his father's death; also worked in Genoa and Padua; died in Venice.",
      "after the death of his father in 1770, at which time he returned to Venice, and worked there as well as in Genoa and Padua.", extra_sources=[WD("P20")]),
])

save("carlevarijs", [
    E("venice", 1679, 1730, "final_residence", "long_term", "confirmed",
      "Moved to Venice as a boy with his sister (parish of the Carmini); pioneer of Venetian vedute; died there.",
      "Nel 1679 il piccolo Luca si trasferì a Venezia con la sorella maggiore Cassandra", src=IT("Luca Carlevarijs"),
      extra_sources=[S("He worked principally in Venice, where he also died.")]),
    E("rome", None, None, "temporary_visit", "temporary", "well_documented", "Visited Rome.", "Carlevarijs visited Rome."),
])

save("piazzetta", [
    E("venice", 1697, 1703, "education", "long_term", "approximate",
      "Studied with Antonio Molinari.", "Starting in 1697 he studied with the painter Antonio Molinari.", location_basis="inferred", eq="before", date_basis="inferred"),
    E("bologna", 1703, 1705, "education", "long_term", "approximate",
      "Living in Bologna; by his own account studied under Giuseppe Maria Crespi.",
      "he studied under Giuseppe Maria Crespi while living in Bologna in 1703-05", notes="No record by Crespi of formal tutelage."),
    E("venice", 1710, 1754, "final_residence", "long_term", "well_documented",
      "Returned to Venice around 1710; died there.", "Around 1710, he returned to Venice.", sq="circa", extra_sources=[S("He died in Venice on April 28, 1754.")]),
])

save("pietro-longhi", [
    E("bologna", None, 1732, "education", "unknown", "well_documented",
      "Apprenticed to Giuseppe Maria Crespi in Bologna (after Antonio Balestra).",
      "recommended the young painter to apprentice with the Bolognese Giuseppe Maria Crespi", eq="before", location_basis="inferred"),
    E("venice", 1732, 1785, "final_residence", "long_term", "well_documented",
      "Returned to Venice before 1732 (San Pellegrino altarpiece); genre painter of Venetian life; died 1785.",
      "Longhi returned to Venice before 1732.", sq="by", extra_sources=[S("His first major documented work was an altarpiece for the church of San Pellegrino in 1732.")]),
])

save("giulia-lama", [
    E("venice", 1681, 1747, "long_term_residence", "long_term", "well_documented",
      "Trained in Venice by her father and in Antonio Molinari's workshop alongside Piazzetta; died in Venice (probably of plague).",
      "at the workshop of Antonio Molinari in Venice", date_basis="inferred",
      extra_sources=[S("She died on 7 or 8 October 1747, likely from the bubonic plague."), WD("P19"), WD("P20")]),
])

# ---- Courts across Europe and beyond --------------------------------------------------------------------
save("castiglione", [
    E("coimbra", 1710, 1714, "professional_activity", "long_term", "approximate",
      "On the way to Lisbon, stayed several years in Coimbra decorating a chapel.",
      "In 1710, on the way to Lisbon, he passed through Coimbra where he stayed for several years to decorate the chapel", eq="before", date_basis="inferred"),
    E("macau", 1715, 1715, "journey", "temporary", "confirmed",
      "Arrived in Macau.", "In August 1715, Castiglione arrived in Macau, China, and reached Beijing later in the year."),
    E("beijing", 1715, 1766, "appointment", "long_term", "confirmed",
      "Jesuit painter at the Qing court for half a century; died in Beijing.",
      "In August 1715, Castiglione arrived in Macau, China, and reached Beijing later in the year.",
      extra_sources=[S("Castiglione died in Beijing on 17 July 1766.")]),
], curator_notes="Known in China as Lang Shining. The furthest documented career in the dataset.")

save("quarenghi", [
    E("rome", 1763, 1779, "long_term_residence", "long_term", "well_documented",
      "Arrived in Rome; studied painting with Mengs, then architecture with Paolo Posi (1767-69).",
      "arrived in Rome in 1763", extra_sources=[S("later moving to study architecture (1767-69) with a traditionalist Late Baroque architect Paolo Posi")]),
    E("saint-petersburg", 1780, 1817, "appointment", "long_term", "well_documented",
      "Chosen in 1779 for Catherine II's service; settled at Tsarskoe Selo in 1783; died in St Petersburg.",
      "in 1779 he was selected by the Prussian-born count Rieffenstein, who had been commissioned by Catherine II of Russia",
      sq="circa", date_basis="inferred", extra_sources=[S("In 1783 Quarenghi settled with his family in Tsarskoe Selo"), WD("P20")],
      notes="Arrival year is not stated (selected 1779). Tsarskoe Selo is mapped with St Petersburg."),
])

src = IT("Marcello Bacciarelli")
save("bacciarelli", [
    E("dresden", 1750, 1756, "appointment", "long_term", "approximate",
      "Called to the Dresden court of Frederick Augustus II after studies in Rome.", "venne chiamato a Dresda alla corte dell'elettore di Sassonia Federico Augusto II", src=src,
      sq="circa", date_basis="inferred", notes="Start not dated in the source."),
    E("warsaw", 1756, 1764, "appointment", "long_term", "well_documented",
      "Followed the Saxon court to Warsaw.", "dal 1756 Bacciarelli seguì la corte sassone a Varsavia", src=src),
    E("vienna", 1764, 1766, "appointment", "long_term", "confirmed",
      "Two years in the service of Maria Theresa.", "Nel 1764 si trasferì a Vienna, dove rimase due anni al servizio dell'imperatrice Maria Teresa", src=src),
    E("warsaw", 1766, 1818, "final_residence", "long_term", "confirmed",
      "Returned permanently to Poland: first court painter to Stanisław August, director of royal buildings; died in Warsaw.",
      "Nel 1766 fece ritorno definitivamente in Polonia", src=src, extra_sources=[WD("P20")]),
])

save("juvarra", [
    E("messina", 1701, 1704, "professional_activity", "long_term", "well_documented",
      "Formative years in the family workshop; festive designs for Philip V's coronation (1701).",
      "designing Messina's festive settings for the coronation of Philip V of Spain and Sicily (1701)", eq="before"),
    E("rome", 1704, 1714, "long_term_residence", "long_term", "well_documented", "Moved to Rome.", "Juvarra moved to Rome in 1704.", eq="circa", date_basis="inferred"),
    E("turin", 1714, 1735, "appointment", "long_term", "well_documented",
      "Recruited by Victor Amadeus II of Savoy (Superga, Santa Cristina, Stupinigi).", "In 1714, Juvarra began to design the architectural works for which he is best known, when he was recruited to the Duchy of Savoy"),
    E("lisbon", 1719, 1719, "professional_activity", "temporary", "well_documented",
      "In Portugal planning the Royal Palace of Lisbon.", "in 1719 he was in Portugal, planning the palace a", extra_sources=[S("The project of Filippo Juvarra for the Royal Palace of Lisbon was planned starting in 1719")]),
    E("madrid", 1735, 1736, "final_residence", "long_term", "confirmed",
      "Moved to Madrid to plan the new Royal Palace; died within nine months.", "By April 1735 the architect had moved to Madrid",
      extra_sources=[S("Juvarra however died suddenly by January 1736, less than nine months after arriving in Spain.")]),
])

save("vanvitelli", [
    E("urbino", 1729, 1729, "professional_activity", "temporary", "approximate",
      "Decoration of the Albani Chapel.", "in the 1720s, Vanvitelli went to Urbino, where he participated in the decoration of the Albani Chapel (c. 1729)", sq="circa", eq="circa"),
    E("caserta", 1751, 1773, "final_residence", "long_term", "well_documented",
      "Summoned by Charles VII of Naples; architect of the Royal Palace of Caserta; died at Caserta.",
      "In 1750, Charles VII, King of Naples, later Charles III of Spain, summoned Vanvitelli, and in 1751 the planning of the Royal Palace of Caserta",
      extra_sources=[S("Vanvitelli died at Caserta in 1773.")]),
    E("milan", 1769, 1769, "temporary_visit", "temporary", "well_documented",
      "Replanning of the Palazzo Reale.", "in 1769, he went to Milan for the replanning of the Palazzo Reg"),
], associations=[A("madrid", 1745, "design", "Design for the grand staircase of the Royal Palace of Madrid.", "He was also commissioned to produce a design for the grand staircase (1745) of the Royal Palace of Madrid")],
   curator_notes="Son of Gaspar van Wittel; born in Naples in 1700, raised in Rome. Work in the Marche and Umbria for the Apostolic Camera is undated in the cited text.")

save("giaquinto", [
    E("naples", 1719, 1723, "education", "long_term", "well_documented",
      "Trained in the Neapolitan workshop of Francesco Solimena.", "he trained from 1719 to 1723 in the prolific Neapolitan", location_basis="inferred"),
    E("rome", 1723, 1753, "long_term_residence", "long_term", "well_documented",
      "Rome, in Sebastiano Conca's studio and then independently (with Turin interludes).", "Giaquinto followed a peripatetic career, with long sojourns in Naples, Rome (between 1723 and 1753), Turin (1733 and 1735-39), and Madrid (1753-1761)."),
    E("turin", 1733, 1733, "professional_activity", "temporary", "well_documented",
      "Invited by Juvarra to Turin.", "Giaquinto followed a peripatetic career, with long sojourns in Naples, Rome (between 1723 and 1753), Turin (1733 and 1735-39), and Madrid (1753-1761)."),
    E("turin", 1735, 1739, "professional_activity", "long_term", "approximate",
      "Second Turin sojourn.", "Turin (1733 and 1735-39)", notes="The same article also has him back in Rome in 1738."),
    E("madrid", 1753, 1761, "appointment", "long_term", "well_documented",
      "Court painter in Madrid.", "Madrid (1753-1761)"),
    E("naples", 1762, 1766, "final_residence", "long_term", "well_documented",
      "Returned to Naples (sacristy of San Luigi di Palazzo); died there.", "He returned to Naples in 1762 to decorate the sacristy in San Luigi di Palazzo", extra_sources=[WD("P20")]),
])

save("nasoni", [
    E("siena", 1713, 1720, "education", "long_term", "well_documented",
      "Educated in Siena by Giuseppe Nicolò Nasini.", "he received his education in Siena from Giuseppe Nicolo Nasini (1657-1736) from 1713 and 1720."),
    E("valletta", None, 1723, "professional_activity", "unknown", "approximate",
      "In Malta, where he met Roque de Távora.", "whose brother Roque de Távora, he had met in Malta", place_name="Malta", location_basis="inferred", eq="before"),
    E("porto", 1725, 1773, "final_residence", "long_term", "well_documented",
      "Moved to Porto at the invitation of the cathedral dean (cathedral frescoes 1725; Clérigos church and tower); died there.",
      "Nasoni moved to Porto in 1723 (or 1725)", extra_sources=[S("His first recorded works in Porto were frescoes on the walls of the cathedral in 1725"), WD("P20")],
      notes="Arrival 1723 or 1725."),
])

# ---- Women ----------------------------------------------------------------------------------------------
save("morandi-manzolini", [
    E("bologna", 1714, 1774, "long_term_residence", "long_term", "confirmed",
      "Anatomical wax modeller; Lecturer in Anatomy at the Institute of Bologna from 1755; died in Bologna.",
      "Morandi was born on 21 January 1714 in Bologna, Italy.",
      extra_sources=[S("Morandi was appointed Lecturer in Anatomy in her own name by the Institute of Bologna."),
                     S("Morandi died in the city on 9 July 1774, at the age of 60.")]),
])

save("maria-cosway", [
    E("florence", 1760, 1779, "childhood", "long_term", "approximate",
      "Born and raised in Florence.", "Childhood in Italy She was born in 1760 in Florence", date_basis="inferred"),
    E("london", 1779, 1803, "long_term_residence", "long_term", "well_documented",
      "Settled in London; salon at Schomberg House (from 1784).", "they settled in London in 1779.",
      extra_sources=[S("In 1784, the Cosways moved into Schomberg House, Pall Mall")]),
    E("paris", 1786, 1786, "temporary_visit", "temporary", "confirmed",
      "In Paris, where she met Thomas Jefferson (August 1786).", "At the Grain Market (Halles aux Bleds), in Paris, August 1786, John Trumbull introduced the Cosways to Jefferson"),
    E("paris", 1801, 1803, "long_term_residence", "long_term", "confirmed",
      "Copying Old Masters in the Louvre for etchings.", "While living in Paris between 1801 and 1803"),
    E("lyon", 1803, 1809, "appointment", "long_term", "confirmed",
      "Directed a girls' school she founded in Lyon.", "Cosway founded a girls' school in Lyon, which she directed from 1803 to 1809."),
], curator_notes="Later founded a school at Lodi, where she died in 1838 (Lodi years not dated in the cited text).")

# ---- Foreign-born (category B) ---------------------------------------------------------------------------
save("mengs", [
    E("rome", 1741, 1749, "education", "long_term", "well_documented",
      "Family moved from Dresden to Rome.", "In 1741, Ismael moved his family from Dresden to Rome", eq="circa", date_basis="inferred"),
    E("dresden", 1749, 1749, "appointment", "unknown", "approximate",
      "Appointed first painter to the Elector of Saxony, while continuing to spend much time in Rome.",
      "In 1749, Anton Raphael Mengs was appointed the first painter to Frederick Augustus, Elector of Saxony", location_basis="inferred"),
    E("madrid", 1761, 1761, "appointment", "long_term", "well_documented",
      "First of two invitations from Charles III to Madrid.", "On two occasions he accepted invitations from Charles III of Spain to go to Madrid, first in 1761.", eq="at_least"),
    E("rome", 1777, 1779, "final_residence", "long_term", "confirmed",
      "Returned to Rome, where he died.", "After the completion of this work in 1777, Mengs returned to Rome, where he died two years later"),
], curator_notes="Born at Ústí nad Labem (Bohemia): foreign-born, category B.")

save("jacques-louis-david", [
    E("rome", 1775, 1780, "education", "long_term", "confirmed",
      "Pensionnaire at the French Academy in Rome with Joseph-Marie Vien.", "In October 1775 he made the journey to Italy with his mentor, Joseph-Marie Vien",
      extra_sources=[S("In July 1780, he returned to Paris.")], location_basis="inferred"),
    E("paris", 1780, 1799, "long_term_residence", "long_term", "well_documented",
      "Returned to Paris (revolutionary career).", "In July 1780, he returned to Paris.", eq="at_least",
      notes="Truncated at the end of the project's time span; a later Roman stay (1784) and exile in Brussels are not curated here."),
], curator_notes="Born in Paris: foreign-born, category B.")

save("van-wittel", [
    E("amersfoort", 1672, 1674, "workshop", "long_term", "well_documented",
      "Active in Amersfoort (after a stay in Hoorn) before leaving for Italy.", "He returned to Amersfoort where he was active until 1674"),
    E("rome", 1674, 1736, "final_residence", "long_term", "well_documented",
      "Lived mainly in Rome from 1674 until his death; pioneer of the veduta.",
      "Van Wittel spent almost all his life in Italy where he arrived in 1674 and died in 1736.",
      extra_sources=[S("He lived mainly in Rome")]),
    E("venice", 1697, 1697, "temporary_visit", "temporary", "approximate",
      "Visit to Venice; views anticipating Canaletto.", "the views he painted during his visit to Venice around 1697", sq="circa", eq="circa"),
], curator_notes="Born at Amersfoort: foreign-born, category B. Toured Florence, Bologna, Ferrara, Venice, Milan, Piacenza, Urbino and Naples between 1694 and 1710 (individual visits undated).")

save("gavin-hamilton", [
    E("rome", 1744, 1750, "education", "long_term", "approximate",
      "In Italy by 1744, probably studying with Agostino Masucci in Rome; shared lodgings with Stuart, Brettingham and Revett.",
      "By 1744 he was in Italy, and probably studied in Rome in the studio of Agostino Masucci.", sq="by", location_basis="inferred"),
    E("london", 1751, 1756, "workshop", "long_term", "well_documented",
      "Portrait painting in London.", "he spent several years portrait-painting in London (1751-1756)."),
    E("rome", 1756, 1798, "final_residence", "long_term", "well_documented",
      "Returned to Rome and lived there four decades (painter, excavator and dealer; early adviser to Canova).",
      "He lived there for the next four decades, until his death in 1798.", sq="circa", date_basis="inferred",
      extra_sources=[S("He died in Rome on 4 January 1798.")]),
], suppress_auto=[{"kind": "birth", "reason": REGION}],
   curator_notes="Born in Lanarkshire, Scotland: foreign-born, category B.")
print("phase 4 batch 6 saved")
