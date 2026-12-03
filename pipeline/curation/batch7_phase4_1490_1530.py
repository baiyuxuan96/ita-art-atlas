"""Phase 4, batch 3: 1490-1530 (High Renaissance). Curated 2026-12-03.

Candidates from data/candidates/high_renaissance_1490_1530.json (621 candidates, births 1455-1500).
Bramante (b. 1444) and Pinturicchio (b. 1454) were added on the basis of their main activity in this
period. Rules as in earlier batches; artworks sent to a place (e.g. Andrea del Sarto's pictures for the
French court before 1518, Giorgione's Castelfranco altarpiece) are associations, not presence.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save, wp

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")

# ---- Venice and the Veneto -------------------------------------------------------------------------
save("giorgione", [
    E("venice", 1500, 1500, "professional_activity", "unknown", "approximate",
      "Chosen to paint portraits of Doge Agostino Barbarigo and Consalvo Ferrante.",
      "In 1500, when he was in his twenties, he was chosen to paint portraits of the Doge Agostino Barbarigo and the condottiere Consalvo Ferrante.",
      location_basis="inferred"),
    E("venice", 1507, 1508, "professional_activity", "long_term", "well_documented",
      "Exterior frescoes of the Fondaco dei Tedeschi.", "From 1507 to 1508 he was employed, with other artists of his generation, to decorate with frescoes the exterior of the newly rebuilt Fondaco dei Tedeschi (or German Merchants' Hall) at Venice"),
], associations=[
    A("castelfranco-veneto", 1504, "commission", "Castelfranco altarpiece for the cathedral of his native town.",
      "In 1504, he was commissioned to paint an altarpiece in memory of another condottiere, Matteo Costanzo, in the cathedral of his native town, Castelfranco."),
], curator_notes="Very few documents survive; birth is given only as 'the 1470s'. Venice was his base, but continuous residence is not documented in the cited text.")

save("carpaccio", [
    E("venice", 1486, 1486, "childhood", "long_term", "well_documented",
      "Still living with his father in the parish of Arcangelo Raffaele.", "Carpaccio continued to live with his father through 1486",
      location_basis="inferred", extra_sources=[S("the son of Pietro Scarpaza, a Venetian furrier in the parish of Arcangelo Raffaele")]),
    E("koper", None, 1526, "final_residence", "long_term", "well_documented",
      "Final years in Capodistria (Koper), where he died.", "He spent his final years in Capo d'Istria, where he died between 1525 and 1526.",
      place_name="Capo d'Istria", eq="between", notes="Start of the Koper years is not given, so the episode is not placed on the year map."),
], curator_notes="His main Venetian cycles (St Ursula, Scuola di San Giorgio degli Schiavoni) imply long residence in Venice, but the cited text does not date it.")

save("cima", [
    E("vicenza", 1488, 1488, "professional_activity", "unknown", "well_documented",
      "At work in Vicenza (probably a pupil of Bartolomeo Montagna).", "In 1488 the young painter was at work at Vicenza"),
    E("venice", 1492, 1516, "workshop", "long_term", "well_documented",
      "Established himself in Venice.", "in 1492 he established himself at Venice, but by the summer of 1516 he had returned to his native place."),
    E("conegliano", 1516, 1517, "final_residence", "long_term", "approximate",
      "Returned to Conegliano, where he died.", "by the summer of 1516 he had returned to his native place.", eq="circa", extra_sources=[WD("P20")]),
])

save("palma-vecchio", [
    E("venice", 1510, 1528, "workshop", "long_term", "well_documented",
      "First recorded in Venice in 1510; died there 1528.", "He is first recorded in Venice in 1510, but had probably already been there for some time.",
      sq="by", extra_sources=[WD("P20")]),
])

save("lotto", [
    E("treviso", 1503, 1506, "professional_activity", "long_term", "well_documented",
      "Worked in Treviso.", "he worked in Treviso (1503-1506)"),
    E("recanati", 1506, 1508, "professional_activity", "long_term", "well_documented",
      "Recanati Polyptych for San Domenico.", "Recanati (1506-1508) and Rome (1508-1510)"),
    E("rome", 1508, 1510, "professional_activity", "long_term", "well_documented",
      "In Rome, working in the Vatican (later replaced by Raphael).", "in Rome (1508-1510)"),
    E("jesi", 1511, 1513, "professional_activity", "long_term", "well_documented",
      "Back in the Marche: Entombment for Jesi, altarpieces for Recanati.", "In 1511 he was at work for the confraternity of the Buon Gesù in Jesi"),
    E("bergamo", 1513, 1525, "long_term_residence", "long_term", "well_documented",
      "Bergamo period.", "in Bergamo (1513-1525)"),
    E("venice", 1525, 1532, "long_term_residence", "long_term", "well_documented",
      "In Venice, first at the monastery of Santi Giovanni e Paolo.", "Venice (1525-1532) In Venice, Lotto first resided at the Dominican monastery of Santi Giovanni e Paolo",
      notes="The opening summary gives 1525-1549 for Venice; the detailed section shows several departures."),
    E("treviso", 1532, 1532, "temporary_visit", "unknown", "well_documented",
      "Went to Treviso.", "In 1532 he went to Treviso."),
    E("ancona", 1533, 1540, "long_term_residence", "long_term", "approximate",
      "About seven years in the Marche (Ancona, Macerata and Jesi).", "Next he spent about seven years in the Marche (Ancona, Macerata and Jesi), before returning to Venice in 1540.",
      sq="circa", date_basis="inferred", location_basis="inferred", place_name="the Marche",
      notes="The source names three towns; mapped to Ancona."),
    E("venice", 1540, 1542, "long_term_residence", "long_term", "well_documented",
      "Returned to Venice.", "before returning to Venice in 1540."),
    E("treviso", 1542, 1545, "long_term_residence", "long_term", "well_documented",
      "Moved again to Treviso.", "He moved again to Treviso in 1542 and back to Venice in 1545."),
    E("venice", 1545, 1549, "long_term_residence", "long_term", "well_documented",
      "Back in Venice.", "He moved again to Treviso in 1542 and back to Venice in 1545."),
    E("ancona", 1549, 1549, "long_term_residence", "unknown", "well_documented",
      "Went back to Ancona.", "Finally he went back to Ancona in 1549."),
    E("loreto", None, 1556, "final_residence", "long_term", "well_documented",
      "Ended his life as a lay brother at the Santa Casa, Loreto.", "and finally, as a Franciscan lay brother, in Lo",
      eq="circa", extra_sources=[WD("P20")], notes="Arrival at Loreto is not dated in the cited text."),
], curator_notes="One of the best-documented itinerant careers of the period, thanks to his own account book (1538-1556).")

save("pordenone", [
    E("rome", 1514, 1515, "temporary_visit", "temporary", "well_documented",
      "In Rome, in contact with the work of Raphael and Michelangelo.", "Nel 1514-1515 fu a Roma, a contatto con l'opera di Raffaello e Michelangelo.", src=IT("Il Pordenone")),
    E("cremona", None, None, "professional_activity", "unknown", "well_documented",
      "Passion fresco cycle in Cremona Cathedral.", "part of one at Cremona Cathedral, where his Passion scenes have a violence hardly repeated until Goya",
      location_basis="inferred"),
    E("piacenza", None, None, "long_term_residence", "long_term", "well_documented",
      "At one time settled in Piacenza.", "at one time he settled in Piacenza"),
    E("genoa", 1532, 1532, "professional_activity", "temporary", "well_documented",
      "Worked on Andrea Doria's Villa del Principe.", "Nel 1532 fu a Genova per lavorare alla Villa del Principe di Andrea Doria.", src=IT("Il Pordenone")),
    E("ferrara", 1538, 1539, "final_residence", "temporary", "well_documented",
      "Invited to the court of Ercole II; died there (suspicion of poisoning).",
      "He was invited by Duke Ercole II of Ferrara to court; here soon afterwards, in 1539, he died", sq="circa", date_basis="inferred"),
], associations=[
    A("venice", 1528, "competition", "Lost the competition for the St Peter Martyr altarpiece to Titian.", "dove nel 1528 perse contro Tiziano il concorso", src=IT("Il Pordenone")),
])

# ---- Lombardy and Piedmont -------------------------------------------------------------------------
save("bramante", [
    E("milan", 1474, 1499, "appointment", "long_term", "well_documented",
      "Moved to Milan; virtually court architect to Ludovico Sforza from 1476 (Santa Maria presso San Satiro, Santa Maria delle Grazie tribune).",
      "Around 1474, Bramante moved to Milan", sq="circa",
      extra_sources=[S("The Duke, Ludovico Sforza, made him virtually his court architect, beginning in 1476")]),
    E("rome", 1499, 1514, "final_residence", "long_term", "confirmed",
      "Went to Rome after Ludovico's fall; Tempietto (1502), St Peter's (design 1503), Belvedere; died in Rome.",
      "in 1499, with his Sforza patron driven from Milan by an invading French army, Bramante made his way to Rome",
      extra_sources=[WD("P20")]),
], curator_notes="Born 1444 at Fermignano near Urbino; his Urbino formation is not dated in the cited text.")

save("luini", [
    E("milan", 1500, 1500, "childhood", "long_term", "well_documented",
      "Moved to Milan with his father.", "In 1500 he moved to Milan with his father.", eq="at_least"),
    E("milan", 1509, 1521, "workshop", "long_term", "approximate",
      "Returned to Milan; frescoes in and around Milan in the 1510s.", "Luini returned to Milan in 1509", date_basis="inferred",
      notes="End bounded by the Rome journey of 1521."),
    E("rome", 1521, 1521, "journey", "temporary", "approximate",
      "Travelled to Rome.", "In 1521, he travelled to Rome, where he was influenced by Raphael's style."),
    E("saronno", 1525, 1525, "professional_activity", "temporary", "approximate",
      "Fresco cycle in the sanctuary of Santa Maria dei Miracoli.", "Around 1525, he completed a series of frescoes on the life of the Virgin and Christ for the sanctuary of Santa Maria dei Miracoli in Saronno",
      sq="circa", eq="circa", location_basis="inferred"),
    E("lugano", 1529, 1529, "professional_activity", "temporary", "well_documented",
      "Passion and Crucifixion fresco, Santa Maria degli Angeli.", "In 1529, Luini completed one of his masterworks, the grand Passion and Crucifixion fresco at Santa Maria degli Angeli in Lugano",
      location_basis="inferred"),
    E("saronno", 1531, 1531, "professional_activity", "temporary", "well_documented",
      "Returned to complete further frescoes.", "In 1531 he returned to the Saronno sanctuary to complete other frescoes."),
], curator_notes="Wikidata gives Milan and Lugano as places of death.")

save("gaudenzio-ferrari", [
    E("varallo", 1513, 1513, "professional_activity", "temporary", "well_documented",
      "Passion cycle on the screen of Santa Maria delle Grazie, Varallo.", "In 1513 Gaudenzio painted a cycle of frescoes showing scenes from the Passion on the dividing wall of Santa Maria delle Grazie, Varallo.",
      location_basis="inferred"),
    E("varallo", 1524, 1524, "professional_activity", "unknown", "well_documented",
      "Back at work in the Sacro Monte chapels.", "He returned to work in the chapels of the Sacro Monte di Varallo by 1524.", sq="by", eq="by"),
    E("vercelli", 1529, 1532, "professional_activity", "long_term", "well_documented",
      "Altar and fresco cycles in San Cristoforo, Vercelli.", "Between 1529 and 1532 he painted an altar, the Virgin of the Oranges, and frescoed scenes from the Life of Mary Magdalene",
      location_basis="inferred", extra_sources=[S("in the church of San Cristoforo, Vercelli.")]),
    E("saronno", 1534, 1536, "professional_activity", "long_term", "well_documented",
      "Angel Musicians in the dome of the Saronno sanctuary.", "Angel Musicians (1534-6) for the dome of the sanctuary of Santa Maria delle Grazie at Saronno", location_basis="inferred"),
    E("milan", 1539, 1546, "final_residence", "long_term", "confirmed",
      "Lived in Milan with a workshop until his death.", "Gaudenzio lived from 1539 until his death and where he opened a workshop"),
], excluded=[{"place_id": None, "reason": "A journey to 'Central Italy' c. 1505 is inferred from style only, with no destination: not mapped.",
              "sources": [{"excerpt": "possibly as a result of a journey to Central Italy in c. 1505"}]}])

save("melzi", [
    E("milan", 1507, 1513, "education", "long_term", "approximate",
      "Pupil and companion of Leonardo, who stayed with the Melzi family; followed him in Milan.",
      "He accompanied the master painter to Milan, where the French governor of Milan Charles d'Amboise was Leonardo's patron", sq="circa", date_basis="inferred",
      extra_sources=[S("Leonardo returned to Milan for some time around 1505 and stayed with the Melzi family.")]),
    E("rome", 1513, 1516, "long_term_residence", "long_term", "confirmed",
      "Left Milan for Rome with Leonardo on 24 September 1513.",
      "I left Milan for Rome on the 24th day of September 1513, with Giovanni Boltraffio, Francesco de' Melzi",
      extra_sources=[S("After three years in Rome, Francesco accompanied Leonardo to France in 1516")]),
    E("amboise", 1516, 1519, "long_term_residence", "long_term", "confirmed",
      "With Leonardo at the Château de Cloux (Clos Lucé), Amboise.", "Francesco accompanied Leonardo to France in 1516 where they stayed in the Chateau de Cloux in Amboise."),
], curator_notes="The cited revision gives his birth as both 1491 and 1481. After 1519 he 'returned to Italy' (place not stated); Wikidata places his death at Vaprio d'Adda.")

# ---- Emilia ----------------------------------------------------------------------------------------
save("correggio", [
    E("modena", 1503, 1505, "education", "long_term", "approximate",
      "Apprenticed to Francesco Bianchi Ferrari.", "In 1503-1505, he was apprenticed to Francesco Bianchi Ferrara in Modena"),
    E("mantua", 1506, 1506, "temporary_visit", "temporary", "well_documented",
      "Trip to Mantua.", "After a trip to Mantua in 1506, he returned to Correggio, where he stayed until 1510."),
    E("correggio-town", 1506, 1510, "long_term_residence", "long_term", "well_documented",
      "Back in Correggio.", "he returned to Correggio, where he stayed until 1510."),
    E("mantua", 1514, 1514, "professional_activity", "temporary", "approximate",
      "Probably finished three tondos for Sant'Andrea.", "In 1514, he probably finished three tondos for the entrance of the church of Sant'Andrea in Mantua"),
    E("parma", 1516, 1530, "long_term_residence", "long_term", "well_documented",
      "In Parma for most of his career (Camera di San Paolo, cathedral and San Giovanni domes).",
      "By 1516, Correggio was in Parma, where he spent most of the remainder of his career.", sq="by", eq="circa", date_basis="inferred",
      notes="End not dated; he returned to his home town 'in later years'."),
    E("correggio-town", 1530, 1534, "final_residence", "long_term", "approximate",
      "Returned to his home town, where he died suddenly.", "Returning to his home town in later years, Correggio died there suddenly on 5 March 1534.",
      sq="circa", date_basis="inferred"),
])

save("dosso-dossi", [
    E("mantua", 1510, 1510, "appointment", "unknown", "well_documented",
      "In Gonzaga service in Mantua.", "Nel 1510 si trovava a Mantova al servizio dei Gonzaga", src=IT("Dosso Dossi")),
    E("ferrara", 1514, 1542, "appointment", "long_term", "well_documented",
      "Court painter at Ferrara until his death.", "nel 1514 fu nominato pittore di corte a Ferrara", src=IT("Dosso Dossi"), extra_sources=[WD("P20")]),
    E("pesaro", 1530, 1530, "professional_activity", "temporary", "approximate",
      "Frescoes in the Villa Imperiale for the Della Rovere.", "Verso il 1530, per i Della Rovere, affrescò la Villa Imperiale di Pesaro.", src=IT("Dosso Dossi"),
      sq="circa", eq="circa"),
    E("trento", 1531, 1532, "professional_activity", "long_term", "well_documented",
      "Over a year frescoing some twenty rooms of the Castello del Buonconsiglio for Bernardo Cles.",
      "Nel 1531 Il Principe Vescovo di Trento Bernardo Cles richiese ad Alfonso d'Este l'attività del Dosso, che per oltre un anno attese alla decorazione ad affresco",
      src=IT("Dosso Dossi")),
])

save("marcantonio-raimondi", [
    E("bologna", None, 1505, "education", "long_term", "well_documented",
      "Trained with the goldsmith-painter Francesco Francia; first dated engraving 1505.",
      "He trained in the workshop of the leading goldsmith and painter in Bologna, Francesco Francia.", eq="by",
      extra_sources=[S("His first dated engraving, Pyramus and Thisbe, comes from 1505")]),
    E("rome", 1510, 1527, "workshop", "long_term", "well_documented",
      "In Raphael's circle in Rome, engraving his designs; ransomed and ruined in the Sack of 1527.",
      "Around 1510, Marcantonio travelled to Rome and entered the circle of artists surrounding Raphael.", sq="circa",
      extra_sources=[S("During the Sack of Rome, in 1527, he was forced to pay a heavy ransom by the Spaniards and fled in poverty.")]),
], curator_notes="After 1527 his whereabouts are unknown ('It is unclear where he stayed after his departure from Rome until his death in 1534'); no location is assumed.")

save("properzia-de-rossi", [
    E("bologna", 1525, 1530, "final_residence", "long_term", "confirmed",
      "Sculptor for San Petronio (1525) and the Madonna del Baraccano (1526); died in Bologna in 1530.",
      "In 1525, de' Rossi was one of several artists brought in to work for the Cathedral of San Petronio in Bologna",
      extra_sources=[S("In 1529 she is documented as an indigent in the Hospital di San Giobbe"),
                     S("She died in the same week as Charles V's coronation by Clement VII in Bologna on 24 February 1530.")]),
], curator_notes="The first woman sculptor in marble recorded by Vasari. Only her Bolognese years are documented.")

# ---- Florence and Tuscany -----------------------------------------------------------------------------
save("filippino-lippi", [
    E("spoleto", 1469, 1469, "education", "temporary", "approximate",
      "Assistant on his father's Life of the Virgin frescoes in the cathedral.", "Filippino was aged twelve and was among the assistants to his father who completed the frescoes",
      location_basis="inferred", notes="The cathedral is Spoleto's (where Filippo Lippi died)."),
    E("florence", 1472, 1472, "education", "long_term", "confirmed",
      "Botticelli's only assistant, living in his master's house.", "In the 1472 records of the Painters' guild it is noted that Botticelli had only Filippino Lippi as an assistant, and that he was living in his master's house.",
      location_basis="inferred"),
    E("florence", 1483, 1484, "professional_activity", "long_term", "approximate",
      "Completed Masaccio's Brancacci Chapel.", "probably in 1483-84, he was called to complete Masaccio's decoration of the Brancacci Chapel"),
    E("rome", 1488, 1491, "professional_activity", "long_term", "well_documented",
      "Carafa Chapel, Santa Maria sopra Minerva.", "In 1488, now in his early thirties, Lippi went to Rome",
      eq="circa", extra_sources=[S("Lippi returned to Florence some time between 1491 and 1494.")]),
    E("florence", 1494, 1504, "final_residence", "long_term", "approximate",
      "Back in Florence until his death.", "Lippi returned to Florence some time between 1491 and 1494.", sq="by", extra_sources=[WD("P20")]),
])

save("piero-di-cosimo", [
    E("rome", 1482, 1482, "journey", "temporary", "well_documented",
      "Went to Rome with his master Cosimo Rosselli (Sistine Chapel).", "He journeyed to Rome in 1482 with his master, Rosselli."),
], curator_notes="Born and died in Florence, where he was apprenticed to Cosimo Rosselli; the cited text dates little else.")

save("fra-bartolomeo", [
    E("florence", 1483, 1500, "education", "long_term", "approximate",
      "Apprenticed in Cosimo Rosselli's workshop.", "Starting from 1483 or 1484, by recommendation of Benedetto da Maiano, he apprenticed in the workshop of Cosimo Rosselli.",
      location_basis="inferred"),
    E("venice", 1508, 1508, "temporary_visit", "temporary", "well_documented",
      "Moved to Venice to paint for the Dominicans of Murano.", "At the beginning of 1508, Bartolomeo moved to Venice"),
    E("rome", 1513, 1513, "temporary_visit", "temporary", "well_documented",
      "Went to Rome (Peter and Paul).", "In 1513, he went to Rome, where he painted a Peter and Paul"),
], curator_notes="Dominican lay brother from 1500 (San Marco, Florence); died in Florence in 1517.")

save("andrea-del-sarto", [
    E("florence", 1494, 1498, "education", "long_term", "well_documented",
      "Apprenticed to a goldsmith, then to the painter Gian Barile.", "By 1494, Andrea was apprenticed to a goldsmith, and then to a woodcarver and painter named Gian Barile, with whom he remained until 1498.",
      location_basis="inferred"),
    E("paris", 1518, 1519, "appointment", "temporary", "well_documented",
      "Invited by Francis I; journeyed to Paris in June 1518.", "This led to an invitation from François I, in 1518, and he journeyed to Paris in June of that year",
      eq="circa", date_basis="inferred", notes="Return date not stated in the cited text."),
    E("luco-di-mugello", 1523, 1524, "exile", "temporary", "well_documented",
      "Driven from Florence by plague, stayed at Luco di Mugello.", "after Andrea had returned from Luco in Mugello, whence an outbreak of bubonic plague in Florence had driven him and his family",
      sq="circa", date_basis="inferred"),
    E("florence", 1525, 1530, "final_residence", "long_term", "confirmed",
      "Madonna del Sacco in the Annunziata cloister; died of plague in Florence in 1530.",
      "In 1525, he returned to paint in the Annunziata cloister the Madonna del Sacco",
      extra_sources=[S("Andrea died in Florence at age 44 during an outbreak of Bubonic Plague at the end of September 1530.")]),
], associations=[
    A("paris", 1516, "works sent", "A Pietà and a Madonna sent to the French court before his invitation.", "Before the end of 1516, a Pietà of Del Sarto's composition, and afterward a Madonna, were sent to the French Court."),
])

save("sodoma", [
    E("monte-oliveto-maggiore", None, None, "professional_activity", "long_term", "well_documented",
      "First important works: St Benedict frescoes at Monte Oliveto Maggiore.", "His first important works were frescoes in the Benedictine monastery of Monte Oliveto Maggiore"),
    E("rome", 1508, 1510, "appointment", "long_term", "well_documented",
      "Invited by Agostino Chigi; worked in the Stanza della Segnatura for Julius II.", "Sodoma was invited to Rome in 1508 by the celebrated Sienese merchant Agostino Chigi",
      eq="before"),
    E("siena", 1510, 1510, "long_term_residence", "long_term", "well_documented",
      "In Siena before October 1510 (Palazzo Chigi façade).", "Before October 1510 he was in Siena", sq="by", eq="at_least"),
    E("lucca", None, 1549, "professional_activity", "unknown", "approximate",
      "Later sought work in Pisa, Volterra and Lucca.", "From Lucca, he returned to Siena not long before his death on 14 February 1549 (older narratives say 1554).",
      eq="before"),
], curator_notes="Death 1549 (older narratives say 1554).")

save("peruzzi", [
    E("siena", 1527, 1535, "appointment", "long_term", "well_documented",
      "Returned to Siena after the Sack of Rome; architect to the Republic.", "He returned to his native Siena after the Sack of Rome (1527) where he was employed as architect to the Republic."),
    E("rome", 1535, 1536, "final_residence", "long_term", "approximate",
      "Moved back to Rome permanently, where he died.", "He seems to have moved back to Rome permanently by 1535.", sq="by", extra_sources=[WD("P20")]),
], curator_notes="His main Roman career (Villa Farnesina for Agostino Chigi) before 1527 is not dated in the cited text. English Wikipedia gives Ancaiano (Sovicille) as birthplace; Wikidata gives Siena.")

save("andrea-sansovino", [
    E("lisbon", 1493, 1500, "appointment", "long_term", "well_documented",
      "Worked in Portugal for the king.", "From 1493 to 1500 Andrea worked in Portugal for the king", place_name="Portugal", location_basis="inferred",
      notes="The source says 'Portugal'; mapped to Lisbon (the court). Surviving sculpture is at Coimbra."),
    E("florence", 1505, 1505, "professional_activity", "temporary", "approximate",
      "Baptism of Christ statues over the Baptistery east door.", "John Baptizing Christ statues over the east door of the Battistero di San Giovanni in Florence (1505).",
      location_basis="inferred"),
    E("rome", 1504, 1513, "long_term_residence", "long_term", "approximate",
      "Invited to Rome by Julius II (tombs of Cardinals Ascanio Sforza and Basso della Rovere).", "In 1504 Sansovino was invited to Rome by Pope Julius II",
      eq="before", date_basis="inferred"),
    E("loreto", 1513, 1528, "appointment", "long_term", "well_documented",
      "Encased the Santa Casa at Loreto in marble.", "From 1513 to 1528 he was at Loreto"),
], associations=[
    A("coimbra", 1500, "work in place", "Sculpture surviving in the monastic church of Coimbra.", "some pieces of sculpture by him still exist in the monastic church of Coimbra"),
    A("genoa", None, "work in place", "Madonna and Baptist in Genoa Cathedral.", "His first known works after his return to Rome are a Madonna and a Baptist in Genoa Cathedral."),
])

save("torrigiano", [
    E("florence", None, None, "education", "long_term", "well_documented",
      "Studied in Lorenzo de' Medici's circle; broke Michelangelo's nose and fled Florence.",
      "he was one of the group of talented youths who studied art under the patronage of Lorenzo de' Medici in Florence."),
    E("antwerp", 1509, 1510, "professional_activity", "temporary", "well_documented",
      "Worked in Antwerp for Margaret of Austria.", "Fra il 1509 e il 1510 operò ad Anversa per Margherita d'Austria.", src=IT("Pietro Torrigiano")),
    E("london", 1510, 1520, "appointment", "long_term", "well_documented",
      "Called to England by Henry VIII: tomb of Henry VII and Elizabeth of York in Westminster Abbey (completed 1517), Margaret Beaufort's tomb (1511).",
      "Nel 1510 viene chiamato in Inghilterra da Enrico VIII per lavorare nell'Abbazia di Westminster", src=IT("Pietro Torrigiano"), eq="before",
      date_basis="inferred", extra_sources=[S("Nel 1516 scolpì il monumento funebre dell'archivista reale John Young", IT("Pietro Torrigiano"))]),
    E("granada", 1521, 1521, "journey", "temporary", "well_documented",
      "Moved to Spain, first to Granada.", "Nel 1521 si sposta in Spagna, prima a Granada, poi a Siviglia", src=IT("Pietro Torrigiano")),
    E("seville", 1521, 1522, "final_residence", "long_term", "disputed",
      "Seville; imprisoned by the Inquisition in 1522; died in prison (1522 or 1528).",
      "Nel 1522 viene imprigionato e processato dall'Inquisizione spagnola", src=IT("Pietro Torrigiano"),
      extra_sources=[S("Sulla data della sua morte non si hanno notizie certe", IT("Pietro Torrigiano")),
                     S("he died in 1528 in prison")],
      notes="Death 1522 (Italian Wikipedia, possible self-starvation) vs 1528 (English Wikipedia, Wikidata; a Florentine ruling of 1528 supports a 1528 death)."),
])

# ---- Foreign-born ------------------------------------------------------------------------------------
save("gossaert", [
    E("antwerp", 1503, 1508, "workshop", "long_term", "well_documented",
      "Registered in the Antwerp Guild of St Luke.", "He is registered in the Antwerp Guild of Saint Luke in 1503.", eq="circa", date_basis="inferred"),
    E("rome", 1509, 1509, "journey", "temporary", "approximate",
      "Embassy of Philip of Burgundy to Julius II: arrived 14 January 1509, back at The Hague by 28 June.",
      "Philip's party, very likely including Gossaert, left the Netherlands in October 1508, arrived in Rome on 14 January 1509, and was back at The Hague by 28 June 1509.",
      notes="His presence in the party is 'very likely', not documented."),
    E("middelburg", 1509, 1517, "long_term_residence", "long_term", "confirmed",
      "Registered resident of Middelburg.", "In 1509-17 Gossaert was registered as a resident of Middelburg."),
    E("wijk-bij-duurstede", 1517, 1524, "appointment", "long_term", "well_documented",
      "With Philip of Burgundy, Bishop of Utrecht, at Duurstede Castle.", "settled at Duurstede Castle, in 1517, he was accompanied by Gossaert"),
    E("middelburg", 1524, 1532, "appointment", "long_term", "well_documented",
      "Court painter to Adolf of Burgundy.", "From 1524 onwards he returned to Middelburg as court painter to Adolf of Burgundy"),
], curator_notes="Born at Maubeuge (Hainaut, today France): foreign-born, category B. His Italian stay was short but made him a pioneer of 'Romanism'.")

save("pinturicchio", [
    E("rome", 1481, 1481, "professional_activity", "temporary", "well_documented",
      "Assumption fresco on the Sistine Chapel altar wall (destroyed 1535).", "Pinturicchio's fresco, Assumption of Mary, executed in 1481 on the altar wall of the Sistine Chapel"),
    E("orvieto", 1492, 1492, "appointment", "temporary", "well_documented",
      "Summoned to Orvieto Cathedral.", "In 1492, Pinturicchio was summoned to Orvieto Cathedral."),
    E("rome", 1492, 1494, "professional_activity", "long_term", "approximate",
      "Borgia Apartments in the Vatican, worked until about 1494.", "He worked in these rooms until around 1494", eq="circa", date_basis="inferred",
      location_basis="inferred"),
    E("orvieto", 1496, 1496, "temporary_visit", "temporary", "well_documented",
      "Painted two Latin Doctors in the Duomo choir.", "During a visit to Orvieto in 1496, Pinturicchio painted in the choir of the Duomo two more figures of the Latin Doctors."),
    E("spoleto", 1497, 1497, "professional_activity", "temporary", "approximate",
      "Eroli Chapel frescoes, Spoleto Cathedral.", "Eroli Chapel (1497), frescoes, Cathedral of Spoleto, Spoleto", location_basis="inferred"),
    E("siena", 1502, 1508, "professional_activity", "long_term", "well_documented",
      "Piccolomini Library frescoes, Siena Cathedral; died in Siena 1513.", "Piccolomini Library (1502-1507), frescoes, Cathedral of Siena, Siena",
      location_basis="inferred", eq="circa", extra_sources=[S("Coronation of Pius II (c. 1503-1508), fresco, Cathedral of Siena, Siena")]),
], associations=[
    A("perugia", 1496, "commission", "Santa Maria dei Fossi altarpiece (1496-1498).", "Maria de' Fossi at Perugia, painted in 1496-1498"),
])

save("sebastiano-del-piombo", [
    E("venice", None, 1511, "workshop", "long_term", "well_documented",
      "Venetian career before leaving for Rome.", "Venice, where he made significant contributions before he left for Rome in 1511", eq="before"),
    E("rome", 1511, 1547, "final_residence", "long_term", "confirmed",
      "Rome for the rest of his life; ally of Michelangelo; Keeper of the Papal Seal from 1531.",
      "before he left for Rome in 1511, and that of Rome, where he stayed for the rest of his life",
      extra_sources=[S("Vasari records that he died after a short illness on 14 June 1547, at the age of 62.")],
      notes="Absences: possibly away during the plague of 1522; Orvieto 1527; Venice 1528-1529."),
    E("orvieto", 1527, 1527, "exile", "temporary", "approximate",
      "Followed Clement VII through the Sack of Rome and the retreat to Orvieto.", "he seems to have remained with the pope all through the horrors of the Sack of Rome and his nervous retreat to Orvieto"),
    E("venice", 1528, 1529, "temporary_visit", "temporary", "approximate",
      "Spent time in Venice.", "he seems to have spent time in Venice in 1528 and perhaps 1529", notes="1529 uncertain."),
])
print("phase 4 batch 3 saved")
