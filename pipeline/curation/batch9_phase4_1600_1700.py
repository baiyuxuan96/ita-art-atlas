"""Phase 4, batch 5: 1600-1700 (Baroque). Curated 2026-12-03.

Candidates from data/candidates/baroque_1600_1700.json (1,667 candidates, births 1550-1650).
Candidate category 'B' there only means 'born outside Italy'; foreign-born artists were selected only
where substantial Italian activity is documented. Velázquez, Elsheimer and Duquesnoy were added in a
targeted way (not reached by the scanned categories).
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save, wp

# ---- The Carracci and Bologna ----------------------------------------------------------------------
save("annibale-carracci", [
    E("bologna", 1582, 1595, "workshop", "long_term", "well_documented",
      "Opened the Carracci academy (Incamminati) with Agostino and Ludovico; Palazzo Fava and Magnani cycles.",
      "In 1582, the Annibale, Agostino, and Ludovico opened a painters' studio", location_basis="inferred",
      extra_sources=[S("From 1589 to 1592, the three Carracci brothers completed the frescoes on the Founding of Rome for Palazzo Magnani in Bologna.")]),
    E("parma", 1587, 1587, "journey", "temporary", "well_documented",
      "Travelled to Parma.", "In 1587-88, Annibale is known to have travelled to Parma and then Venice, where he joined his brother Agostino."),
    E("venice", 1588, 1588, "journey", "temporary", "well_documented",
      "Joined Agostino in Venice.", "In 1587-88, Annibale is known to have travelled to Parma and then Venice, where he joined his brother Agostino."),
    E("rome", 1595, 1609, "final_residence", "long_term", "confirmed",
      "Went to Rome to decorate the Palazzo Farnese (Camerino, then Galleria); died in Rome.",
      "In November-December 1595, Annibale and Agostino traveled to Rome to begin decorating the Camerino", extra_sources=[WD("P20")]),
])

save("agostino-carracci", [
    E("bologna", 1582, 1597, "workshop", "long_term", "well_documented",
      "Carracci academy and joint fresco cycles in Bologna (Palazzo Fava 1584, Palazzo Magnani 1590-1592).",
      "Together with Annibale and Ludovico he worked in Bologna on the fresco cycles in Palazzo Fava", sq="circa", date_basis="inferred",
      extra_sources=[S("In 1582, the Annibale, Agostino, and Ludovico opened a painters' studio", wp("Annibale Carracci"))]),
    E("venice", 1582, 1582, "journey", "temporary", "well_documented", "Travelled to Venice.", "He travelled to Venice (1582, 1587-1589) and Parma (1586-1587)."),
    E("parma", 1586, 1587, "journey", "temporary", "well_documented", "In Parma.", "He travelled to Venice (1582, 1587-1589) and Parma (1586-1587)."),
    E("venice", 1587, 1589, "professional_activity", "long_term", "well_documented", "Second Venetian stay (engraving).", "He travelled to Venice (1582, 1587-1589) and Parma (1586-1587)."),
    E("rome", 1598, 1600, "professional_activity", "long_term", "well_documented",
      "Collaborated with Annibale on the Farnese Gallery.", "In 1598, Carracci joined his brother Annibale in Rome to collaborate on the decoration of the Gallery in Palazzo Farnese.",
      eq="circa", notes="Annibale's article has both brothers travelling to Rome in 1595."),
    E("parma", 1600, 1602, "final_residence", "long_term", "approximate",
      "Last years in Parma, where he died.", None, sq="circa", date_basis="inferred", extra_sources=[WD("P20"), WD("P570")],
      notes="Wikidata gives death at Parma in 1602; the start of his Parma stay is not stated in the cited text."),
])

save("ludovico-carracci", [
    E("bologna", 1582, 1619, "workshop", "long_term", "well_documented",
      "Remained in Bologna leading the Carracci academy; died there.", "While Ludovico remained in Bologna",
      sq="circa", date_basis="inferred", extra_sources=[S("He died in Bologna in 1619."),
                                                          S("In 1582, the Annibale, Agostino, and Ludovico opened a painters' studio", wp("Annibale Carracci"))]),
], curator_notes="Apprenticed to Prospero Fontana in Bologna and travelled to Florence, Parma and Venice before returning home (undated in the cited text).")

save("guercino", [
    E("cento", 1615, 1621, "workshop", "long_term", "approximate",
      "Early career in his native Cento (Casa Pannini frescoes, 1615-1616).", "An early commission was for the decoration with frescoes (1615-1616) of Casa Pannini in Cento",
      location_basis="inferred", date_basis="inferred"),
    E("rome", 1621, 1623, "appointment", "long_term", "confirmed",
      "Called to Rome by the Bolognese pope Gregory XV (Aurora, Casino Ludovisi).", "The years he spent in Rome, 1621-23, were very productive."),
    E("cento", 1623, 1642, "workshop", "long_term", "well_documented",
      "Returned to Cento after Gregory XV's death.", "Following the death of Gregory XV in 1623, Guercino returned to his hometown of Cento."),
    E("bologna", 1642, 1666, "final_residence", "long_term", "confirmed",
      "Moved his workshop to Bologna after Guido Reni's death; died there.", "In 1642, following the death of his commercial rival Guido Reni, Guercino moved his busy workshop to Bologna",
      extra_sources=[WD("P20")]),
])

save("algardi", [
    E("bologna", None, 1625, "education", "long_term", "well_documented",
      "Apprenticed in Agostino Carracci's studio; early statues in Bologna.", "Algardi was born in Bologna, where at a young age, he was apprenticed in the studio of Agostino Carracci.", eq="before"),
    E("venice", None, 1625, "temporary_visit", "temporary", "well_documented",
      "Short residence in Venice before Rome.", "After a short residence in Venice, he went to Rome in 1625", eq="before"),
    E("rome", 1625, 1654, "final_residence", "long_term", "confirmed",
      "Went to Rome with an introduction to Cardinal Ludovico Ludovisi; died there.", "he went to Rome in 1625 with an introduction from the Duke of Mantua", extra_sources=[WD("P20")]),
], curator_notes="Commissions from Ferdinando I Gonzaga of Mantua by his twenties do not by themselves establish a stay in Mantua.")

save("elisabetta-sirani", [
    E("bologna", 1638, 1665, "long_term_residence", "long_term", "confirmed",
      "Born, trained and active in Bologna (records of her works from 1655); died there at 27.",
      "Elisabetta Sirani was born in Bologna on 8 January 1638", extra_sources=[S("Sirani died suddenly in August 1665, in Bologna.")]),
])

# ---- Rome, Florence, Naples ----------------------------------------------------------------------------
save("pietro-da-cortona", [
    E("florence", None, 1612, "education", "unknown", "well_documented",
      "Trained under Andrea Commodi in Florence.", "He trained in painting in Florence under Andrea Commodi", eq="before"),
    E("rome", 1612, 1637, "long_term_residence", "long_term", "well_documented",
      "Moved to Rome c. 1612/13: Santa Bibiana (1624-1626), Barberini ceiling (from 1633); director of the Accademia di San Luca 1634-1638.",
      "soon he departed for Rome at around 1612/3", sq="circa",
      extra_sources=[S("Cortona was a prominent member of the Accademia di San Luca and served as its director from 1634 to 1638.")]),
    E("florence", 1637, 1647, "professional_activity", "long_term", "well_documented",
      "Frescoes in the Palazzo Pitti, begun when passing through Florence in 1637.",
      "when he was passing through Florence in 1637, that he should be a", extra_sources=[S("Pietro left Florence in 1647 to return to Rome")],
      notes="The Pitti work was interrupted; continuous residence 1637-1647 is not documented."),
    E("rome", 1647, 1669, "final_residence", "long_term", "confirmed",
      "Returned to Rome, where he died.", "Pietro left Florence in 1647 to return to Rome", extra_sources=[WD("P20")]),
])

save("salvator-rosa", [
    E("rome", 1634, 1636, "long_term_residence", "long_term", "well_documented",
      "First Roman stay, on Lanfranco's advice.", "advised him to relocate to Rome, where he stayed from 1634 until 1636."),
    E("rome", 1638, 1640, "long_term_residence", "long_term", "well_documented",
      "Back in Rome, housed by Cardinal Brancaccio.", "He returned to Rome in 1638-39, where he was housed by Cardinal Francesco Maria Brancaccio", eq="circa", date_basis="inferred"),
    E("florence", 1640, 1649, "appointment", "long_term", "well_documented",
      "In Florence at the invitation of Giovanni Carlo de' Medici.", "Around 1640, he accepted an invitation from Giovanni Carlo de' Medici to relocate to Florence, where he stayed until 1649.", sq="circa"),
    E("volterra", 1641, 1641, "uncertain_presence", "temporary", "approximate",
      "Son Rosalvo probably born at Volterra.", "Their first son, Rosalvo, was born in August 1641, probably in Volterra"),
    E("rome", 1649, 1673, "final_residence", "long_term", "confirmed",
      "Returned to stay in Rome; died there.", "He returned to stay in Rome in 1649.", extra_sources=[WD("P20")]),
])

save("domenichino", [
    E("rome", 1602, 1617, "long_term_residence", "long_term", "well_documented",
      "Left Bologna for Rome; apprentice in Annibale Carracci's workshop (San Luigi dei Francesi frescoes 1612-1615).",
      "He left Bologna for Rome in 1602"),
    E("bologna", 1617, 1621, "professional_activity", "long_term", "well_documented",
      "Absent from Rome, working in Bologna and Fano.", "From 1617 until 1621, Domenichino was absent from Rome, working in Bologna and at Fano"),
    E("fano", 1618, 1619, "professional_activity", "temporary", "well_documented",
      "Nolfi chapel frescoes, Fano Cathedral.", "during 1618-19 he frescoed the Nolfi chapel of the Fano Cathedral"),
    E("rome", 1621, 1631, "appointment", "long_term", "well_documented",
      "Returned under Gregory XV; Papal Architect; Sant'Andrea della Valle.", "With the election of a Bolognese pope (Gregory XV) in 1621, Domenichino returned to Rome."),
    E("naples", 1631, 1641, "final_residence", "long_term", "well_documented",
      "Left Rome for the Cappella del Tesoro commission in Naples; died there.",
      "Domenichino decided to leave the city in 1631 to take up the most prestigious, and very lucrative, commission in Naples", extra_sources=[WD("P20")]),
])

save("lanfranco", [
    E("rome", 1602, 1609, "education", "long_term", "well_documented",
      "Joined Annibale Carracci's Roman workshop (Farnese Gallery).", "When Agostino died in 1602, both young artists moved to Annibale's large and prominent Roman workshop"),
    E("parma", 1609, 1611, "long_term_residence", "long_term", "approximate",
      "Returned to his native duchy for two years.", "Lanfranco returned to his native Duchy of Parma and Piacenza for two year",
      place_name="Duchy of Parma and Piacenza", location_basis="inferred", date_basis="inferred"),
    E("rome", 1612, 1647, "final_residence", "long_term", "well_documented",
      "Back in Rome by 1612; Principe of the Accademia di San Luca (1631); died in Rome.", "After his return to Rome by 1612", sq="by",
      extra_sources=[S("He died in Rome in 1647")],
      notes="His Neapolitan years (1630s-1646, the Gesù Nuovo and Cappella del Tesoro) are not covered in the cited text."),
])

save("plautilla-bricci", [
    E("rome", 1630, 1692, "long_term_residence", "long_term", "well_documented",
      "Roman painter and the only female architect of her day; moved in 1677 to a house given by Elpidio Benedetti.",
      "Plautilla Bricci (Italian pronunciation: [plauˈtilla ˈbrittʃi]; or Plautilla Brizio; 1616-1705) was a 17th-century Roman architect, painter, and sculptor",
      sq="circa", date_basis="inferred", extra_sources=[S("Her earliest painting is a miraculous Virgin and Child made in the early 1630s, which was given to the Church of Santa Maria in Monte Santo, Rome.")]),
    E("rome", 1692, 1705, "final_residence", "long_term", "confirmed",
      "Moved to the monastery of Santa Margherita in Trastevere, where she died.",
      "When her brother died in 1692, she moved to the monastery of Santa Margherita in Trastevere where she died in 1705."),
])

save("maratta", [
    E("rome", 1636, 1713, "final_residence", "long_term", "confirmed",
      "Moved to Rome aged eleven; leading painter under Alexander VII; Director of Antiquities (1702); died in Rome.",
      "He moved to Rome in 1636 in the company of family friend Don Corintio Benicampi", extra_sources=[S("He died in 1713 in Rome")]),
    E("camerano", 1646, 1648, "journey", "temporary", "approximate",
      "Journey to Camerano and Ancona in the Marche.", "It was probably around 1646 to 1648 that Maratta undertook a journey to Camerano and Ancona in the Marche", sq="circa", eq="circa"),
    E("loreto", 1672, 1672, "temporary_visit", "temporary", "well_documented",
      "Travelled to Loreto to restore works by Annibale Carracci, Barocci and Lotto.", "In 1672 Maratta travelled to Loreto to restore works"),
])

save("gaulli", [
    E("rome", 1657, 1709, "final_residence", "long_term", "approximate",
      "Settled in Rome, promoted by Bernini; Accademia di San Luca (1662); Gesù vault; died in Rome.",
      "In 1662, he was accepted into the Roman artists' guild, the Accademia di San Luca", sq="by", date_basis="inferred",
      extra_sources=[S("Gaulli died in Rome, shortly after 26 March 1709")],
      notes="Arrival after his parents' death in the 1654 plague; the cited text gives no arrival year, so the episode starts at his 1662 admission (qualifier 'by')."),
    E("parma", 1669, 1669, "temporary_visit", "temporary", "well_documented",
      "Visited Parma (Correggio's dome).", "after a visit to Parma, Correggio's frescoed dome-ceiling"),
])

save("pozzo", [
    E("milan", 1668, 1676, "appointment", "long_term", "approximate",
      "Jesuit lay brother at the Casa Professa of San Fedele, Milan.", "In 1668, he was assigned to the Casa Professa of San Fidele in Milan", eq="before", date_basis="inferred"),
    E("mondovi", 1676, 1676, "professional_activity", "temporary", "well_documented",
      "Decorated the church of San Francesco Saverio.", "In 1676, he decorated the interior of San Francis Xavier church in Mondovì."),
    E("turin", 1678, 1678, "professional_activity", "temporary", "well_documented",
      "Ceiling of the Jesuit church of the Martyrs.", "In Turin (1678), Pozzo painted the ceiling of the Jesuit church of SS."),
    E("rome", 1681, 1702, "appointment", "long_term", "confirmed",
      "Called to Rome by the Jesuit General Oliva (Sant'Ignazio ceiling).", "In 1681, Pozzo was called to Rome by Giovanni Paolo Oliva, Superior General of the Jesuits."),
    E("vienna", 1702, 1709, "final_residence", "long_term", "well_documented",
      "Moved to Vienna at Leopold I's invitation; died there.", "on the invitation of Leopold I, moved in 1702 (1703?) to Vienna.",
      extra_sources=[S("Pozzo died in Vienna in 1709")], notes="Arrival 1702 or 1703."),
])

save("mattia-preti", [
    E("rome", 1630, 1653, "long_term_residence", "long_term", "confirmed",
      "Lived in Rome with his brother Gregorio (at San Biagio a Montecitorio by 1636; near Piazza di Spagna 1646-1651).",
      "In 1630, Mattia Preti moved to Rome, where he lived with his older brother Gregorio",
      extra_sources=[S("remained based in Rome until 1653")]),
    E("venice", 1644, 1646, "uncertain_presence", "temporary", "inferred",
      "May have spent time in Venice.", "Between 1644 and 1646, Preti may have spent time in Venice"),
    E("modena", 1651, 1652, "appointment", "temporary", "confirmed",
      "Summoned to the court of Francesco I d'Este.", "On 4 October 1651, Mattia Preti was summoned to the court of Modena by Francesco I d'Este"),
    E("naples", 1653, 1660, "long_term_residence", "long_term", "approximate",
      "Naples period: plague ex-voto frescoes on the city gates (1656).",
      "Preti's major works from this period include a series of large fresco ex-votos depicting the Virgin or saints delivering people from the plague, which were painted on seven city gates",
      sq="circa", date_basis="inferred", extra_sources=[S("The plague that struck Naples in 1656 decimated the local population")]),
    E("valletta", 1661, 1699, "final_residence", "long_term", "well_documented",
      "Knight of the Order of St John (1660); Malta 1661-1699, decorating St John's Co-Cathedral; died in Valletta.",
      "Malta, 1661-1699", extra_sources=[S("John (Knights of Malta) in 1660."), WD("P20")]),
])

save("guarini", [
    E("rome", 1639, 1648, "education", "long_term", "confirmed",
      "Theatine novice at San Silvestro al Quirinale, studying Borromini's architecture.",
      "At the age of 15 he became a novice and was sent at the monastery of San Silvestro al Quirinale in Rome (1639-48)"),
    E("modena", 1648, 1656, "appointment", "long_term", "well_documented",
      "Returned to Modena as a priest; lecturer in philosophy at the Theatine College.", "In 1648 he returned to Modena as an ordained priest", eq="circa", date_basis="inferred"),
    E("guastalla", 1656, 1656, "temporary_visit", "temporary", "well_documented",
      "Short sojourn in Guastalla (after Parma).", "After short sojourns in Parma and Guastalla (1656), Guarini's movements are unknown until his arrival in Messina in 1660."),
    E("messina", 1660, 1662, "professional_activity", "long_term", "well_documented",
      "In Messina.", "until his arrival in Messina in 1660", extra_sources=[S("In June 1662, Guarini received word that his mother was gravely ill and swiftly departed from Sicily to Modena")]),
    E("modena", 1662, 1662, "temporary_visit", "temporary", "well_documented",
      "With his dying mother in Modena.", "swiftly departed from Sicily to Modena to stay with her at the end of her life"),
    E("paris", 1662, 1666, "professional_activity", "long_term", "well_documented",
      "In Paris to design Sainte-Anne-la-Royale for his Order.", "In November 1662 Guarini travelled to Paris at the invitation of his Order", eq="before", date_basis="inferred"),
    E("turin", 1666, 1683, "appointment", "long_term", "well_documented",
      "Ducal architect in Turin (San Lorenzo, Holy Shroud chapel, Palazzo Carignano).", "When Guarini arrived in Turin towards the end of 1666",
      extra_sources=[S("Work was begun on Guarini's scheme in 1668, when he was appointed the architect.")]),
    E("milan", 1683, 1683, "death", "point", "confirmed", "Died in Milan.", "Guarini died in Milan on 6 March 1683."),
], curator_notes="'Guarini's movements are unknown' between 1656 and 1660 - no location is assumed.")

save("bernardo-strozzi", [
    E("genoa", 1598, 1630, "long_term_residence", "long_term", "approximate",
      "Trained in Genoa (with Pietro Sorri, in Genoa 1596-1598); Capuchin friar; left the monastery c. 1608 but remained a Genoese painter.",
      "He subsequently joined the workshop of Pietro Sorri, an innovative Sienese painter residing in Genoa from 1596 to 1598.",
      sq="circa", eq="circa", date_basis="inferred", location_basis="inferred"),
    E("rome", 1625, 1625, "temporary_visit", "temporary", "approximate",
      "Believed to have resided in Rome from April to July 1625, summoned by his order.", "It is believed that from the end of April until the end of July 1625 he resided in Rome"),
    E("venice", 1632, 1644, "final_residence", "long_term", "well_documented",
      "Re-emerged in Venice, where he was allowed to work and live; died there.", "By 1632-1633 the artist had reemerged in Venice where he had been allowed to work and live.",
      extra_sources=[S("The artist died in Venice in 1644.")]),
])

# ---- Women ---------------------------------------------------------------------------------------------
save("fede-galizia", [
    E("milan", 1630, 1630, "death", "point", "approximate",
      "Made her will in Milan (21 June 1630); thought to have died of plague there shortly afterwards.",
      "On June 21, 1630, she made her will, and is thought to have died of the plague in Milan shortly afterward."),
], curator_notes="Wikidata lists Milan and Trento as birthplaces. Her career in Milan is not dated as residence in the cited text.")

save("giovanna-garzoni", [
    E("florence", 1618, 1620, "temporary_visit", "temporary", "approximate",
      "Visited the Medici court.", "Garzoni visited the Medici court in Florence sometime between 1618 and 1620", sq="between", eq="between"),
    E("venice", 1620, 1630, "long_term_residence", "long_term", "well_documented",
      "In Venice (St Andrew for the Incurabili).", "Four years later in 1620 Garzoni arrived in Venice",
      extra_sources=[S("Garzoni and her brother Mattio left Venice in 1630 for Naples")]),
    E("naples", 1630, 1631, "appointment", "long_term", "well_documented",
      "Worked for the Spanish viceroy, the Duke of Alcalá.", "Garzoni and her brother Mattio left Venice in 1630 for Naples where she worked for the Spanish viceroy, the Duke of Alcalá."),
    E("rome", 1631, 1632, "long_term_residence", "temporary", "well_documented",
      "Returned to Rome.", "Garzoni remained in Naples for a year before returning to Rome in 1631."),
    E("turin", 1632, 1637, "appointment", "long_term", "confirmed",
      "Lived in Turin (Savoy court).", "Garzoni reached Turin in 1632 and lived there until 1637."),
    E("paris", 1640, 1642, "long_term_residence", "long_term", "well_documented",
      "In Paris.", "A few years later in 1640, Garzoni arrived in Paris and stayed there until 1642 when she went to Rome."),
    E("rome", 1642, 1670, "final_residence", "long_term", "well_documented",
      "Rome, travelling to Florence for Medici clients until 1651; died in Rome.", "Garzoni traveled back and forth from Rome to Florence until 1651",
      extra_sources=[WD("P20")]),
], curator_notes="One of the most mobile careers in the dataset: Ascoli Piceno, Florence, Venice, Naples, Rome, Turin, Paris.")

# ---- Foreign-born (category B) ----------------------------------------------------------------------
save("claude-lorrain", [
    E("rome", 1622, 1625, "uncertain_presence", "long_term", "inferred",
      "Apprenticed to Agostino Tassi (c. 1622/23-1625), after Goffredo Wals (c. 1620-1622).",
      "most modern scholars agree that he was apprenticed to Wals around 1620-1622, and to Tassi from circa 1622/23 to 1625", sq="circa",
      location_basis="inferred", notes="The source does not say where either apprenticeship took place; Rome is a tentative placement for the Tassi years only."),
    E("nancy", 1625, 1627, "education", "temporary", "approximate",
      "Voyage back to Lorraine to train with Claude Deruet (per Baldinucci).", "in 1625 Claude undertook a voyage back to Lorraine to train with Claude Deruet",
      eq="between", place_name="Lorraine", location_basis="inferred", notes="Source says 'Lorraine'; Deruet worked in Nancy."),
    E("rome", 1627, 1682, "final_residence", "long_term", "confirmed",
      "Settled near the Spanish Steps (Via Margutta, then Via Paolina from 1650) for the rest of his life.",
      "He returned to Rome and settled in a house in the Via Margutta, near the Spanish Steps and Trinità dei Monti, remaining in that neighbourhood for the rest of his life.",
      sq="circa", date_basis="inferred", extra_sources=[S("In 1650, Claude moved to a neighboring house in Via Paolina (today Via del Babuino), where he lived until his death.")]),
], curator_notes="Born at Chamagne in the Duchy of Lorraine: foreign-born, category B.")

save("velazquez", [
    E("seville", 1610, 1622, "education", "long_term", "confirmed",
      "Six-year apprenticeship with Francisco Pacheco in Seville.", "A contract signed on 17 September 1611, formalized a six-year apprenticeship with Pacheco, backdated to 10 December 1610",
      location_basis="inferred"),
    E("madrid", 1623, 1629, "appointment", "long_term", "well_documented",
      "Court painter to Philip IV after leaving Seville in August 1623.", "He returned to Seville in January 1623 and remained there until August.",
      eq="before", date_basis="inferred", extra_sources=[S("He traveled to Madrid in April 1622")]),
    E("rome", 1629, 1630, "journey", "long_term", "approximate",
      "First Italian journey (a year and a half): Joseph's Coat, Forge of Vulcan.", "In 1629, Velázquez was given permission to spend a year and a half in Italy.",
      place_name="Italy", location_basis="inferred", notes="The source says 'Italy'; Rome was the main destination (not stated in this sentence)."),
    E("naples", 1630, 1630, "temporary_visit", "temporary", "well_documented",
      "Visited Naples to portray Maria Anna of Spain; probably met Ribera.", "In 1630, he visited Naples to paint the portrait of Maria Anna of Spain"),
    E("madrid", 1631, 1649, "appointment", "long_term", "confirmed",
      "Back at court in Madrid.", "Velázquez returned to Madrid in January 1631."),
    E("rome", 1649, 1651, "journey", "long_term", "well_documented",
      "Second Italian journey: in Rome in 1650 (portraits of Juan de Pareja and Innocent X).", "In 1650 in Rome Velázquez also painted a portrait of Juan de Pareja",
      extra_sources=[S("When he set out in 1649, he was accompanied by his assistant Juan de Pareja")]),
    E("naples", 1651, 1651, "temporary_visit", "temporary", "well_documented",
      "Visited Naples (Ribera) on the way home.", "after visiting Naples-where he saw his old friend Jose Ribera-and Venice, Velázquez returned to Spain via Barcelona in 1651"),
    E("venice", 1651, 1651, "temporary_visit", "temporary", "well_documented",
      "Visited Venice on the way home.", "after visiting Naples-where he saw his old friend Jose Ribera-and Venice, Velázquez returned to Spain via Barcelona in 1651"),
    E("madrid", 1651, 1660, "final_residence", "long_term", "confirmed",
      "Returned to Spain and court; died in Madrid.", "Velázquez returned to Spain via Barcelona in 1651", extra_sources=[WD("P20")]),
], curator_notes="Born in Seville: foreign-born, category B (two documented Italian journeys).")

save("ribera", [
    E("parma", 1611, 1611, "professional_activity", "temporary", "confirmed",
      "In Parma in June 1611 (St Martin for San Prospero).", "Records show Ribera was in Parma, Italy in June 1611"),
    E("rome", 1613, 1616, "long_term_residence", "long_term", "confirmed",
      "Member of the Accademia di San Luca by October 1613; lived in Via Margutta 1615-16.",
      "Documents show he was a member of the Accademia di San Luca in Rome by October 1613 and living in a house in the Via Margutta in 1615-16", sq="by"),
    E("naples", 1616, 1652, "final_residence", "long_term", "confirmed",
      "Moved permanently to Naples (then Spanish), married Caterina Azzolino; died there.", "In 1616, Ribera moved to Naples permanently",
      extra_sources=[S("was in dire financial straits by the time of his death in September 1652.")]),
], curator_notes="Born at Xàtiva (Valencia): foreign-born, category B.")

save("vouet", [
    E("constantinople", 1611, 1612, "journey", "temporary", "well_documented",
      "With the French ambassador Baron de Sancy to the Ottoman court.", "in 1611 was part of the entourage of the Baron de Sancy, French ambassador to the Ottoman Empire"),
    E("venice", 1612, 1613, "temporary_visit", "temporary", "well_documented",
      "Went from Constantinople to Venice.", "From Constantinople he went to Venice in 1612 and was in Rome by 1614."),
    E("rome", 1614, 1627, "long_term_residence", "long_term", "confirmed",
      "Mostly in Rome; president of the Accademia di San Luca (1624).", "He remained in Italy until 1627, mostly in Rome",
      sq="by", extra_sources=[S("led to his election as president of the Accademia di San Luca in 1624")]),
    E("genoa", 1620, 1622, "appointment", "long_term", "well_documented",
      "Worked for the Doria princes.", "Genoa (where, from 1620 to 1622, he worked for the Doria princes)"),
    E("paris", 1627, 1649, "final_residence", "long_term", "confirmed",
      "Summoned by Louis XIII; returned to Paris, where he died.", "When Vouet returned to Paris in 1627"),
], curator_notes="Born in Paris: foreign-born, category B. Also visited Bologna and Naples (undated). An early trip to England at 14 is undated in exact terms.")

save("honthorst", [
    E("rome", 1616, 1620, "long_term_residence", "long_term", "well_documented",
      "In Italy (Rome), first recorded in 1616; known as 'Gherardo delle Notti'.", "Honthorst went to Italy, where he is first recorded in 1616.",
      place_name="Italy", location_basis="inferred", notes="Source says 'Italy'; his Italian patrons were Roman."),
    E("utrecht", 1620, 1628, "workshop", "long_term", "well_documented",
      "Returned to Utrecht; president of the Guild of St Luke (1623).", "Honthorst returned to Utrecht in 1620"),
    E("london", 1628, 1628, "appointment", "temporary", "well_documented",
      "Invited to England by Charles I.", "who invited him to England in 1628", place_name="England", location_basis="inferred"),
    E("berlin", 1646, 1646, "appointment", "unknown", "approximate",
      "Court painter to Louise-Henriette of Brandenburg.", "In 1646 he went to Berlin, where he became court painter to Louise-Henriette", eq="at_least"),
    E("utrecht", None, None, "final_residence", "long_term", "disputed",
      "Returned to Utrecht (dated 1664 in the article, after his recorded death in 1656).", "He returned to Utrecht in 1664.",
      notes="Internal contradiction: the article dates his return to 1664, but he died in 1656 (Wikidata, and the same article's 'before 1656'). Kept as disputed; not mappable as a range."),
], curator_notes="Born in Utrecht: foreign-born, category B.")

save("elsheimer", [
    E("munich", 1598, 1598, "journey", "temporary", "confirmed",
      "Documented in Munich on the way to Italy.", "he travelled to Italy via Munich, where he was documented in 1598."),
    E("venice", 1598, 1600, "uncertain_presence", "unknown", "inferred",
      "Undocumented stay in Venice, probably assisting Rottenhammer.", "His stay in Venice is undocumented, but the influence on his style is clear.", eq="before"),
    E("rome", 1600, 1610, "final_residence", "long_term", "confirmed",
      "Arrived in Rome early 1600; Accademia di San Luca (1606); died there.", "In early 1600, Elsheimer arrived in Rome",
      extra_sources=[S("He was admitted to the Accademia di San Luca, the Roman painters' Guild, in 1606"), WD("P20")]),
], curator_notes="Born in Frankfurt: foreign-born, category B.")

save("duquesnoy", [
    E("rome", 1618, 1643, "long_term_residence", "long_term", "well_documented",
      "Arrived in Rome in 1618 and was active there for most of his career (lodged with Poussin from 1624).",
      "when Duquesnoy arrived in Rome in 1618", extra_sources=[S("In 1624, Nicolas Poussin, who shared his classicly styled, emotionally detached manner of depiction, arrived in Rome, and the two foreign artists lodged together.")]),
    E("livorno", 1643, 1643, "death", "point", "confirmed",
      "Died at Livorno, about to sail (for France).", "Duquesnoy was about to sail from Livorno, when he died"),
], curator_notes="Born in Brussels: foreign-born, category B.")
print("phase 4 batch 5 saved")
