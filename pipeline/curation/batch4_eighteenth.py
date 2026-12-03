"""Pilot batch 4: eighteenth century (c. 1700-1799). Curated 2026-12-03 from cached English Wikipedia revisions."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save, wp

save("tiepolo", [
    E("venice", 1696, 1717, "education", "long_term", "well_documented",
      "Born in Venice; trained with Gregorio Lazzarini until joining the painters' guild.",
      "He probably left Lazzarini's studio in 1717, the year he was received into the Fraglia or guild of painters.",
      date_basis="inferred", location_basis="inferred", extra_sources=[S("Born in Venice, he was the youngest of six children")]),
    E("venice", 1717, 1750, "workshop", "long_term", "approximate",
      "Venetian career (Scuola Grande dei Carmini 1740-1747, Scalzi ceiling 1743-1744).",
      "for the Scuola Grande dei Carmini (1740-1747), in Cannaregio", date_basis="inferred",
      notes="Residence inferred from a continuous series of Venetian commissions; absences for work elsewhere are not all recorded."),
    E("milan", 1740, 1740, "professional_activity", "temporary", "inferred",
      "Ceiling fresco in Palazzo Clerici, Milan.", "Palazzo Clerici, Milan (1740)", location_basis="inferred"),
    E("wurzburg", 1750, 1753, "appointment", "long_term", "confirmed",
      "Frescoes in the Würzburg Residenz for Prince-Bishop Greiffenclau.", "he traveled to Würzburg where he arrived in November 1750",
      extra_sources=[S("He remained there for three years during which he executed ceiling paintings in the New Residenz palace")]),
    E("venice", 1753, 1761, "long_term_residence", "long_term", "well_documented",
      "Returned to Venice and the Veneto.", "Tiepolo returned to Venice in 1753."),
    E("madrid", 1761, 1770, "final_residence", "long_term", "well_documented",
      "Commissioned by Charles III for the Royal Palace throne room; died in Madrid.",
      "In 1761, King Charles III of Spain commissioned Tiepolo to create a ceiling fresco to decorate the throne room of the Royal Palace of Madrid.",
      sq="after", date_basis="inferred", extra_sources=[S("Tiepolo died in Madrid on 27 March 1770.")],
      notes="The cited text does not give his arrival date in Madrid."),
])

save("canaletto", [
    E("rome", 1718, 1719, "temporary_visit", "temporary", "confirmed",
      "Travelled to Rome (theatre-set work, study of vedute).", "Canaletto travelled to Rome.",
      extra_sources=[S("After returning from Rome in 1719, he began painting in his topographical style.")]),
    E("venice", 1719, 1746, "workshop", "long_term", "well_documented",
      "Venetian view-painting career for Grand Tour patrons.", "After returning from Rome in 1719, he began painting in his topographical style."),
    E("london", 1746, 1755, "long_term_residence", "long_term", "well_documented",
      "Worked in England, mainly London (Beak Street, Soho, 1749-1752).",
      "In the period from 1746 to 1756, he worked in England", extra_sources=[
          S("between 1749 and 1752 Canaletto lived at number 41 Beak Street in London's Soho district"),
          S("He remained in England until 1755")],
      notes="End date given as both 1755 and 1756 in the same article."),
    E("venice", 1756, 1768, "final_residence", "long_term", "well_documented",
      "Returned to Venice; elected to the Venetian Academy (1763).", "After his return to Venice, Canaletto was elected to the Venetian Academy in 1763",
      sq="circa", date_basis="inferred", extra_sources=[WD("P20")]),
])

save("bellotto", [
    E("rome", 1742, 1742, "temporary_visit", "temporary", "well_documented",
      "Painted vedute of Rome.", "In 1742 he moved to Rome, where he produced vedute of that city."),
    E("dresden", 1747, 1758, "appointment", "long_term", "confirmed",
      "Court painter to Augustus III in Dresden.", "From 1747 to 1758 he moved to Dresden, following an invitation from King Augustus III of Poland."),
    E("vienna", 1758, 1761, "appointment", "long_term", "well_documented",
      "Painted Vienna at the invitation of Maria Theresa.", "in 1758 he accepted an invitation from Empress Maria Theresa to come to Vienna"),
    E("munich", 1761, 1761, "temporary_visit", "temporary", "well_documented",
      "Almost a year in Munich.", "In 1761 Bellotto left Vienna for Munich, where he spent almost a year."),
    E("dresden", 1761, 1764, "long_term_residence", "long_term", "approximate",
      "Returned to Dresden; left after the death of Augustus III.", "At the end of 1761, Bellotto returned to Dresden.", eq="circa", date_basis="inferred"),
    E("warsaw", 1768, 1780, "final_residence", "long_term", "well_documented",
      "Court painter to King Stanisław August Poniatowski; died in Warsaw.",
      "accepted an invitation in 1764 from Poland's newly elected King Stanisław August Poniatowski to become his court painter in Warsaw from 1768",
      extra_sources=[S("Bernardo Bellotto died in Warsaw in 1780")],
      notes="Invitation 1764; appointment from 1768. Whereabouts 1764-1768 not specified here."),
], curator_notes="Birth date is uncertain (1721 or 1722).")

save("rosalba-carriera", [
    E("venice", 1700, 1720, "workshop", "long_term", "approximate",
      "Venetian career: portraits for diplomats and Grand Tourists.", "Prominent foreign visitors to Venice, such as diplomats and young sons of the nobility on their Grand Tour, sought out her work.",
      sq="circa", date_basis="inferred", notes="Start of independent career not dated in the source."),
    E("paris", 1720, 1721, "professional_activity", "temporary", "confirmed",
      "Worked in Paris, where her work was in great demand.", "Between 1720 and 1721, Carriera worked in Paris"),
    E("venice", 1721, 1757, "final_residence", "long_term", "well_documented",
      "Returned to her home on the Grand Canal.", "she returned to her home on the Grand Canal in Venice in 1721.", extra_sources=[WD("P20")]),
    E("vienna", 1730, 1730, "journey", "temporary", "well_documented",
      "Journey to the imperial court at Vienna.", "In 1730, Carriera made a long journey to the royal court in Vienna, Austria."),
    E("modena", None, None, "temporary_visit", "temporary", "well_documented",
      "Visited the court of Modena.", "Carriera, with her sister Giovanna in tow, visited Modena, Parma, and Vienna"),
    E("parma", None, None, "temporary_visit", "temporary", "well_documented",
      "Visited the court of Parma.", "Carriera, with her sister Giovanna in tow, visited Modena, Parma, and Vienna"),
])

save("kauffman", [
    E("morbegno", 1742, 1752, "childhood", "long_term", "well_documented",
      "Family moved to Morbegno.", "Her family moved to Morbegno in 1742, then to Como in Lombardy in 1752"),
    E("como", 1752, 1757, "childhood", "long_term", "well_documented",
      "Family moved to Como (then under Austrian rule).", "then to Como in Lombardy in 1752 at that time under Austrian rule.",
      extra_sources=[S("In 1757, her mother died, and her father decided to move to Milan.")]),
    E("milan", 1757, 1762, "education", "long_term", "approximate",
      "Moved with her father to Milan.", "In 1757, her mother died, and her father decided to move to Milan.", eq="circa", date_basis="inferred"),
    E("florence", 1762, 1762, "temporary_visit", "temporary", "confirmed",
      "Moved to Florence, where she discovered Neoclassicism.", "Kauffman and her family moved to Florence in June 1762"),
    E("rome", 1763, 1764, "long_term_residence", "long_term", "well_documented",
      "In Rome, introduced to the British community; praised by Winckelmann.", "Moving to Rome in January 1763, Kauffman was introduced to the British community.",
      extra_sources=[S("Writing from Rome in August 1764 to his friend Franke, Johann Joachim Winckelmann refers to her popularity.")]),
    E("london", 1766, 1781, "long_term_residence", "long_term", "confirmed",
      "London career; founding member of the Royal Academy (1768).", "the year before her arrival in June 1766",
      extra_sources=[S("one of two female painters among the founding members of the Royal Academy of Art in London in 1768")]),
    E("dublin", 1771, 1771, "temporary_visit", "temporary", "well_documented",
      "Several months in Ireland as guest of the Lord Lieutenant.", "She spent several months in Ireland in 1771, as a guest of the Lord Lieutenant of Ireland",
      place_name="Ireland", location_basis="inferred", notes="The source says 'Ireland'; mapped to Dublin, seat of the Lord Lieutenant."),
    E("rome", 1782, 1807, "final_residence", "long_term", "well_documented",
      "Retired to Rome after her marriage to Antonio Zucchi; died there.", "Shortly afterwards, she retired to Rome", sq="circa", date_basis="inferred",
      extra_sources=[S("in 1807 she died in Rome, being honoured with a splendid funeral under the direction of Canova.")]),
], curator_notes="Born at Chur (Grisons, today Switzerland): foreign-born, category B.")

save("piranesi", [
    E("rome", 1740, 1743, "professional_activity", "long_term", "well_documented",
      "Draughtsman for the Venetian ambassador Marco Foscarini in Rome.", "From 1740, he had an opportunity to work in Rome as a draughtsman for Marco Foscarini"),
    E("venice", 1743, 1747, "long_term_residence", "long_term", "approximate",
      "Mainly in Venice.", "From 1743 to 1747, he was mainly in Venice"),
    E("rome", 1747, 1778, "workshop", "long_term", "well_documented",
      "Returned to Rome and opened a workshop in Via del Corso; died there.", "He then returned to Rome, where he opened a workshop in Via del Corso.",
      sq="circa", date_basis="inferred", extra_sources=[S("He died in Rome in 1778 after a long illness")]),
], curator_notes="Wikidata lists two birthplaces (Venice / San Moisè parish) and two places of death (Rome / Venice); the article states he died in Rome.")

save("canova", [
    E("venice", 1770, 1780, "education", "long_term", "approximate",
      "Apprenticed in Venice to Giuseppe Bernardi ('Torretto'); early career.", "In 1770, he was an apprentice for two years to Giuseppe Bernardi",
      eq="before", date_basis="inferred"),
    E("rome", 1780, 1822, "long_term_residence", "long_term", "confirmed",
      "Arrived in Rome on 28 December 1780; his base for the rest of his career.", "Canova arrived in Rome, on 28 December 1780."),
    E("vienna", 1797, 1798, "temporary_visit", "temporary", "well_documented",
      "Went to Vienna.", "In 1797, he went to Vienna, but only a year later, in 1798, he returned to Possagno for a year."),
    E("possagno", 1798, 1799, "temporary_visit", "long_term", "well_documented",
      "A year back in his native Possagno.", "in 1798, he returned to Possagno for a year."),
    E("london", 1815, 1815, "temporary_visit", "temporary", "well_documented",
      "Visited London.", "he visited London, and met with Benjamin Haydon."),
    E("naples", 1822, 1822, "journey", "temporary", "well_documented",
      "Journey to Naples for an equestrian statue.", "In 1822, he journeyed to Naples"),
    E("venice", 1822, 1822, "death", "point", "confirmed",
      "Died in Venice.", "on 13 October 1822, he died there at the age of 64."),
])
print("batch 4 saved")
