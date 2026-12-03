"""Phase 4, batch 4: 1530-1600 (Late Renaissance and Mannerism). Curated 2026-12-03.

Candidates from data/candidates/late_renaissance_1530_1600.json (872 candidates, births 1490-1560).
Diana Scultori was added in a targeted way (absent from the scanned categories). Rules as before;
invitations that were declined (Marietta Robusti to the Habsburg courts) are recorded only as notes.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save, wp

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")

# ---- Names from the brief ---------------------------------------------------------------------------
save("tintoretto", [
    E("venice", 1518, 1594, "long_term_residence", "long_term", "well_documented",
      "Born in Venice and worked there throughout his life; buried at the Madonna dell'Orto.",
      "Tintoretto was born in Venice in 1518.", date_basis="inferred",
      extra_sources=[S("He died on 31 May 1594."), S("He was buried in the church of the Madonna dell'Orto")],
      notes="Wikidata gives 1519 as birth year. Continuous residence is the scholarly consensus but not itemised in the cited text."),
])

save("veronese", [
    E("verona", 1541, 1553, "education", "long_term", "well_documented",
      "Apprenticed to Antonio Badile (by 1541), then Giovanni Francesco Caroto (1544).",
      "By 1541, Veronese was apprenticed with Antonio Badile", sq="by", eq="before", location_basis="inferred",
      extra_sources=[S("both were leading painters in Verona")]),
    E("venice", 1553, 1588, "workshop", "long_term", "well_documented",
      "Moved to Venice after his first state commission (Council of Ten ceilings); headed a family workshop; died there.",
      "Veronese moved to Venice in 1553 after obtaining his first state commission", extra_sources=[WD("P20")]),
])

src = IT("Parmigianino")
save("parmigianino", [
    E("viadana", 1521, 1521, "temporary_visit", "temporary", "well_documented",
      "Sent to Viadana for safety during the war.", "Nel 1521, quindi, gli zii decisero in via precauzionale di mandare Francesco in provincia, a Viadana", src=src),
    E("parma", 1522, 1524, "professional_activity", "long_term", "well_documented",
      "Contract for the cathedral crossing; frescoes at Fontanellato (1523-1524).", "Già il 21 novembre 1522 i fabbricieri del duomo di Parma firmarono un contratto coi suoi zii", src=src,
      location_basis="inferred"),
    E("fontanellato", 1523, 1524, "professional_activity", "temporary", "well_documented",
      "Ceiling of a room in the Rocca Sanvitale.", "nel soffitto di una stanza della Rocca Sanvitale di Fontanellato, presso Parma", src=src, sq="circa"),
    E("rome", 1524, 1527, "long_term_residence", "long_term", "confirmed",
      "Went to Rome seeking papal patronage; work interrupted by the Sack of 1527.",
      "Nell'estate del 1524, cessata un'epidemia di peste, partì per Roma", src=src,
      extra_sources=[S("his career was disrupted by war, especially the Sack of Rome in 1527, three years after he moved there")]),
    E("bologna", 1527, 1530, "long_term_residence", "long_term", "well_documented",
      "Settled in Bologna after the Sack (etchings and chiaroscuro prints).",
      "Giunse nel giugno 1527 in Emilia ma, invece di tornare a casa, decise di stabilirsi a Bologna", src=src,
      extra_sources=[S("He made his etchings and chiaroscuro prints between 1527 and 1530, while he was in Bologna.")]),
    E("parma", 1530, 1539, "long_term_residence", "long_term", "well_documented",
      "Returned to Parma.", "By 1530, Parmigianino had returned to Parma.", sq="by", eq="circa", date_basis="inferred"),
    E("casalmaggiore", 1540, 1540, "death", "point", "confirmed",
      "Died of a fever at Casalmaggiore.", "Parmigianino died of a fever in Casalmaggiore on 24 August 1540"),
])

save("pontormo", [
    E("florence", 1512, 1522, "education", "long_term", "well_documented",
      "Trained in Florence with Leonardo, Albertinelli, Piero di Cosimo and, from 1512, Andrea del Sarto; Annunziata Visitation 1514-1516.",
      "and finally, in 1512, with Andrea del", location_basis="inferred", date_basis="inferred",
      extra_sources=[S("a fresco depicting the Visitation of the Virgin and St Elizabeth, with its animated but stable composition, painted from 1514 to 1516")],
      notes="Earlier stays with Leonardo and others are undated."),
    E("poggio-a-caiano", 1519, 1520, "professional_activity", "temporary", "well_documented",
      "Frescoes in the salon of the Medici villa.", "Pontormo took part in the fresco decoration of the salon of the Medici country villa at Poggio a Caiano (1519-20)"),
    E("galluzzo", 1522, 1522, "exile", "temporary", "well_documented",
      "Left plague-stricken Florence for the Certosa del Galluzzo.", "In 1522, when the plague broke out in Florence, Pontormo left for the Certosa di Galluzzo", eq="at_least"),
    E("florence", 1546, 1557, "final_residence", "long_term", "approximate",
      "Last decade on the (lost) choir frescoes of San Lorenzo; died in Florence.",
      "the unfinished frescoes for the choir of the Basilica of San Lorenzo, Florence which consumed the last decade of his life", sq="circa", date_basis="inferred",
      extra_sources=[WD("P20")], notes="Death 1556 or 1557 (Wikidata gives both)."),
])

src = IT("Bronzino")
save("bronzino", [
    E("pesaro", 1531, 1532, "appointment", "long_term", "well_documented",
      "Worked for the Della Rovere at the Villa Imperiale.", "nel 1531 si trasferì a Pesaro dove lavorò per la famiglia Della Rovere", src=src, eq="circa"),
    E("florence", 1539, 1572, "appointment", "long_term", "well_documented",
      "Court painter to Cosimo I de' Medici from the late 1530s; lived his whole life in Florence.",
      "Vissuto tutta la sua vita a Firenze e impegnato sin dalla fine degli anni 1530 alla corte di Cosimo I de' Medici", src=src, sq="circa",
      date_basis="inferred", extra_sources=[S("Venne nominato riformatore dell'Accademia delle arti del disegno nel 1563", src)]),
    E("rome", 1548, 1548, "temporary_visit", "temporary", "well_documented",
      "Went to Rome.", "Nel 1548 si recò a Roma", src=src),
], curator_notes="The Italian article describes him as having lived all his life in Florence, apart from the Pesaro and Rome stays.")

src = IT("Federico Barocci")
save("barocci", [
    E("rome", 1548, 1548, "education", "temporary", "approximate",
      "Went to Rome with his uncle Bartolomeo Genga; worked in the Zuccari studio.",
      "then in 1548 to Rome, where he worked in the pre-eminent studio of the day", eq="circa"),
    E("rome", 1561, 1563, "professional_activity", "long_term", "well_documented",
      "Frescoes in the Casino of Pius IV; left Rome in 1563 believing himself fatally ill.",
      "dove ritornò in seguito incaricato di partecipare alla realizzazione degli affreschi del Casino di Pio IV Medici nel 1561", src=src,
      extra_sources=[S("Fearing his illness was terminal, he left Rome in 1563")]),
    E("urbino", 1565, 1612, "final_residence", "long_term", "confirmed",
      "Retired to his native Urbino, working for patrons all over Italy; died there.",
      "Ritornò alla sua natia Urbino nel 1565 in una sorta di volontario ritiro", src=src, extra_sources=[WD("P20")]),
], curator_notes="Birth year 1528 or 1535.")

# ---- Foreign-born (category B) --------------------------------------------------------------------
save("el-greco", [
    E("heraklion", 1563, 1567, "workshop", "long_term", "well_documented",
      "Documented as a master in Candia, presumably with his own workshop.",
      "In 1563, at the age of twenty-two, El Greco was described in a document as a \"master\"", eq="circa", location_basis="inferred",
      notes="Born at Fodele or Candia (Heraklion), Venetian Crete."),
    E("venice", 1567, 1570, "long_term_residence", "long_term", "approximate",
      "In Venice; described by Giulio Clovio as a 'disciple' of Titian.", "most scholars agree that El Greco went to Venice around 1567",
      sq="circa", extra_sources=[S("He lived in Venice until 1570")]),
    E("rome", 1570, 1576, "workshop", "long_term", "well_documented",
      "Moved to Rome, opened a workshop; joined the Guild of St Luke (1572).", "In 1570, he moved to Rome, where he opened a workshop and executed a series of works.",
      eq="circa", extra_sources=[S("on 18 September 1572, he paid his dues to the Guild of Saint Luke in Rome as a miniature painter")],
      notes="'It is unknown how long he remained in Rome.'"),
    E("venice", 1575, 1576, "uncertain_presence", "temporary", "inferred",
      "Possible return to Venice before leaving for Spain.", "he may have returned to Venice (c. 1575-76) before he left for Spain", sq="circa", eq="circa"),
    E("toledo", 1577, 1614, "final_residence", "long_term", "confirmed",
      "Settled in Toledo (in the city by July 1577), where he lived and worked until his death.",
      "He arrived in Toledo by July 1577", extra_sources=[S("In 1577, he moved to Toledo, Spain, where he lived and worked until his death.")]),
], curator_notes="Born on Venetian Crete (today Greece): foreign-born, category B.")

save("bruegel", [
    E("antwerp", 1545, 1550, "education", "long_term", "approximate",
      "Pupil of Pieter Coecke van Aelst.", "Between 1545 and 1550, he was a pupil of Pieter Coecke", location_basis="inferred"),
    E("mechelen", 1550, 1551, "professional_activity", "long_term", "confirmed",
      "Assisting Peeter Baltens on an altarpiece.", "he is documented between September 1550 and October 1551 assisting Peeter Baltens on an altarpiece"),
    E("reggio-calabria", 1552, 1552, "journey", "temporary", "well_documented",
      "Reached Reggio Calabria on his Italian journey; drew the city in flames.", "by 1552 had reached Reggio Calabria at the southern tip of the mainland", sq="by", eq="by"),
    E("rome", 1553, 1553, "temporary_visit", "temporary", "well_documented",
      "Stayed with Giulio Clovio in Rome.", "Pieter Bruegel the Elder was a personal friend of Giulio Clovio, and stayed with Clovio in Rome during his Italian trip of 1553.",
      src=wp("Giulio Clovio"), extra_sources=[S("He visited Rome and, rather adventurously for the period")]),
    E("antwerp", 1555, 1563, "long_term_residence", "long_term", "confirmed",
      "Lived in Antwerp, designing prints for Hieronymus Cock.", "From 1555 until 1563, Bruegel lived in Antwerp"),
    E("brussels", 1563, 1569, "final_residence", "long_term", "confirmed",
      "Married in Brussels and lived there for the rest of his life.", "In 1563, he married Pieter Coecke van Aelst's daughter Mayken Coecke in Brussels, where he lived for the remainder of his short life."),
], curator_notes="Birth year inferred from his entry into the Antwerp guild in 1551; birthplace Breda per Wikidata. Foreign-born, category B (an Italian journey, c. 1552-1554).")

save("giambologna", [
    E("antwerp", None, 1550, "education", "unknown", "well_documented",
      "Studied with Jacques Du Brœucq.", "After youthful studies in Antwerp with the architect-sculptor Jacques Du Brœucq", eq="before"),
    E("rome", 1550, 1553, "education", "long_term", "well_documented",
      "Moved to Italy and studied antique sculpture in Rome.", "he moved to Italy in 1550 and studied in Rome", eq="before", date_basis="inferred"),
    E("florence", 1553, 1608, "long_term_residence", "long_term", "confirmed",
      "Settled in Florence, his base for the rest of his life (Medici court sculptor).",
      "Giambologna spent his most productive years in Florence, where he had settled in 1553", extra_sources=[WD("P20")]),
], curator_notes="Born at Douai (Habsburg Netherlands, today France): foreign-born, category B.")

save("clovio", [
    E("rome", 1516, 1523, "long_term_residence", "long_term", "approximate",
      "May have lived in Cardinal Domenico Grimani's household in Rome.", "Between 1516 and ca 1523 Clovio may have lived with Marino in the residence of the latter's uncle Cardinal Domenico Grimani in Rome.",
      eq="circa"),
    E("buda", 1524, 1526, "appointment", "long_term", "well_documented",
      "At the Hungarian court of Louis II.", "By 1524 Clovio was at Buda, at the Hungarian court of King Louis II", sq="by", eq="before", date_basis="inferred"),
    E("rome", 1538, 1578, "final_residence", "long_term", "well_documented",
      "Back in Rome by late 1538 (Farnese Hours for Cardinal Alessandro Farnese, 1546); died in Rome.",
      "Clovio likely returned to Rome by the end of 1538", sq="by", extra_sources=[S("Giulio Clovio died in Rome on 5 January 1578.")]),
    E("florence", 1551, 1553, "professional_activity", "long_term", "well_documented",
      "Worked in Florence.", "From 1551 to 1553 Clovio is known to have worked in Florence."),
], curator_notes="Born in Croatia (Grižane): foreign-born, category B. 1527-1538 movements between monasteries and the Grimani household are not located in the cited text.")

save("stradanus", [
    E("antwerp", 1537, 1550, "education", "long_term", "well_documented",
      "Trained with Pieter Aertsen; master in the Antwerp guild (1545).", "He later moved to Antwerp, where he studied from 1537 to 1540 in the workshop of Pieter Aertsen",
      extra_sources=[S("In 1545 he was registered under the name Hans vander Straten as a master painter in the Antwerp guild of Saint Luke.")]),
    E("florence", 1550, 1576, "appointment", "long_term", "well_documented",
      "In the service of the Medici Grand Dukes (Michelangelo's tomb design).", "He followed the advice and reached Florence in 1550, where he entered in the service of the Medici Grand Dukes."),
    E("rome", 1550, 1553, "professional_activity", "unknown", "approximate",
      "Spent time in Rome on commissions.", "During the period from 1550 to 1553, he spent time in Rome to work on commissions."),
    E("naples", 1576, 1580, "appointment", "long_term", "well_documented",
      "Employed by the viceroy John of Austria.", "In 1576 he moved to Naples, where he was employed by the newly appointed vice`roy of Naples John of Austria.",
      eq="circa", extra_sources=[S("resided in Naples from 1576 until about 1580")]),
    E("antwerp", 1578, 1578, "temporary_visit", "temporary", "approximate",
      "Visited Antwerp, possibly with John of Austria; met the publisher Philips Galle.", "He visited around 1578 Antwerp", sq="circa", eq="circa"),
    E("florence", 1583, 1605, "final_residence", "long_term", "well_documented",
      "Back in Florence by 1583; died there.", "By 1583 Stradanus had returned to Florence.", sq="by", extra_sources=[WD("P20")]),
], curator_notes="Born in Bruges: foreign-born, category B.")

# ---- Italians abroad ---------------------------------------------------------------------------------
src = IT("Francesco Primaticcio")
save("primaticcio", [
    E("mantua", 1526, 1530, "education", "long_term", "well_documented",
      "Pupil and collaborator of Giulio Romano at Palazzo Te.", "Allievo di Giulio Romano, del quale fu collaboratore nella decorazione del Palazzo Te a Mantova, tra il 1526 e il 1530", src=src),
    E("fontainebleau", 1532, 1570, "appointment", "long_term", "well_documented",
      "Invited by Francis I to Fontainebleau; led the decoration after Rosso's death.",
      "Nel 1532, ancora ventottenne, si recò al castello di Fontainebleau su invito del re Francesco I di Francia", src=src,
      extra_sources=[WD("P20")], notes="Died in Paris (Wikidata gives 1560 or 1570)."),
    E("rome", 1540, 1540, "journey", "temporary", "well_documented",
      "Sent to Rome by the king to make casts of the Belvedere statues.", "Nel 1540 si recò a Roma su incarico del re per ricavare calchi dalla collezione di statue del Cortile del Belvedere.", src=src),
])

save("niccolo-dellabbate", [
    E("bologna", 1548, 1552, "long_term_residence", "long_term", "well_documented",
      "In Bologna, influenced by Correggio and Parmigianino.", "He spent 1548 through 1552 in Bologna", extra_sources=[S("when he moved to Bologna in 1547")],
      notes="Arrival given as 1547 in one sentence and 1548 in another."),
    E("fontainebleau", 1552, 1571, "appointment", "long_term", "well_documented",
      "Royal decorator at Fontainebleau under Primaticcio; died in France.",
      "In 1552, Niccolò moved to France, where he worked at the royal Château de Fontainebleau", extra_sources=[WD("P20")]),
])

save("arcimboldo", [
    E("milan", 1551, 1562, "workshop", "long_term", "approximate",
      "Working in Lombardy after his father's death (tapestry designs for Como and Monza, 1558).",
      "Arcimboldo's father died in 1551 and Arcimboldo remained working in Lombardy.", location_basis="inferred", place_name="Lombardy"),
    E("vienna", 1562, 1587, "appointment", "long_term", "well_documented",
      "Court portraitist to Ferdinand I and his Habsburg successors.",
      "In 1562, he became court portraitist to Ferdinand I at the Habsburg court in Vienna, Austria",
      notes="The Habsburg court later moved under Rudolf II; the cited text does not locate his later years at court."),
    E("milan", 1587, 1593, "final_residence", "long_term", "confirmed",
      "Retired to Milan.", "Arcimboldo retired to Milan together with his son in 1587", extra_sources=[WD("P20")]),
])

save("federico-zuccari", [
    E("rome", 1550, 1563, "education", "long_term", "approximate",
      "Brought to Rome aged 11; trained with his brother Taddeo.", "In 1550, when he was just 11 years old, his parents brought him to Rome", eq="circa", date_basis="inferred"),
    E("venice", 1563, 1565, "professional_activity", "long_term", "approximate",
      "In Venice; set designs with Palladio; visited Cividale with him (March 1565).", "In 1565, Zuccaro left Venice and traveled to Florence", sq="circa", date_basis="inferred"),
    E("florence", 1565, 1566, "temporary_visit", "temporary", "well_documented",
      "Arrived before the Medici wedding of December 1565.", "He arrived not long before the elaborate wedding of the Grand Duke of Tuscany Francesco I de' Medici with Joanna of Austria in December 1565."),
    E("rome", 1566, 1573, "long_term_residence", "long_term", "well_documented",
      "Returned to Rome (Villa d'Este frescoes).", "After returning to Rome in 1566"),
    E("paris", 1573, 1574, "appointment", "long_term", "confirmed",
      "In the service of the Cardinal of Lorraine.", "He arrived in Paris on 24 August 1573."),
    E("antwerp", 1574, 1575, "temporary_visit", "temporary", "confirmed",
      "Travelled to Antwerp.", "From Paris he traveled on 14 August 1574 to Antwerp where he arrived six days later."),
    E("london", 1575, 1575, "temporary_visit", "temporary", "confirmed",
      "In England (portraits at the Elizabethan court).", "On 16 March 1575 he left Antwerp for England, where he stayed until 8 August 1575.", place_name="England",
      location_basis="inferred", notes="The source says 'England'; mapped to London."),
    E("el-escorial", 1586, 1588, "appointment", "long_term", "confirmed",
      "Decorating the Escorial for Philip II.", "He worked at the palace from January 1586 to end of 1588, when he returned to Rome.",
      extra_sources=[S("In 1585, he accepted an offer by Philip II of Spain to decorate the new Escorial")]),
    E("rome", 1588, 1603, "long_term_residence", "long_term", "well_documented",
      "Back in Rome; first president of the Accademia di San Luca (1595).", "when he returned to Rome", sq="circa", date_basis="inferred",
      extra_sources=[S("approving the establishment in 1595 of the Accademia di San Luca, of which he was the first president")]),
    E("ancona", 1609, 1609, "death", "point", "well_documented",
      "Died in Ancona while staying with a gentleman.", "he died in July or August 1609, in Ancona"),
])

save("tibaldi", [
    E("rome", 1547, 1549, "professional_activity", "long_term", "well_documented",
      "Studied under Perino del Vaga; led large fresco projects after his death.", "In 1547, he went to Rome to study under Perin del Vaga.",
      extra_sources=[S("Tibaldi became the leader in the large-scale fresco painting of the chambers and doorways (1547-1549)")]),
    E("loreto", 1554, 1554, "professional_activity", "temporary", "well_documented",
      "Decorating a chapel in the Santa Casa basilica.", "In 1554 Tibaldi was in Loreto at the command of Cardinal Otto Truchsess von Waldburg"),
    E("bologna", 1555, 1558, "professional_activity", "long_term", "approximate",
      "Summoned back to Bologna by Cardinal Giovanni Poggi.", "Probably early in 1555 he was summoned back to Bologna by Cardinal Giovanni Poggi", eq="before", date_basis="inferred"),
    E("ancona", 1558, 1561, "long_term_residence", "long_term", "confirmed",
      "Lived in Ancona.", "Tibaldi lived in Ancona between 1558 and 1561."),
    E("el-escorial", 1586, 1592, "appointment", "long_term", "well_documented",
      "Main court painter to Philip II, replacing Zuccari (library frescoes).", "In 1586 he went to Spain, where he followed and replaced Federico Zuccari as main court painter.",
      location_basis="inferred", extra_sources=[S("After six years, he returned to Italy")]),
    E("milan", 1592, 1596, "final_residence", "long_term", "disputed",
      "Architect of Milan Cathedral until his death.", "was appointed architect of the Duomo of Milan until his death in Milan in 1592",
      extra_sources=[WD("P570")], notes="The article gives death in 1592; Wikidata gives 1596."),
])

save("cambiaso", [
    E("genoa", 1565, 1565, "professional_activity", "temporary", "approximate",
      "Frescoes for the Villa Imperiale at Genoa-Terralba.", "frescoes for the Villa Imperiale at Genoa-Turalba (also called the Palazzo Imperiali Terralba) with a Rape of the Sabines (c. 1565)",
      sq="circa", eq="circa", location_basis="inferred"),
    E("el-escorial", 1583, 1585, "final_residence", "long_term", "well_documented",
      "Invited by Philip II to complete the Escorial frescoes; died there.", "In 1583, Cambiaso accepted an invitation from Philip II to complete for the Escorial a series of frescoes begun by Castello",
      extra_sources=[WD("P20")]),
], curator_notes="His Genoese career is the core of his work but is dated mainly through works in the cited text.")

save("vignola", [
    E("fontainebleau", 1541, 1543, "appointment", "long_term", "well_documented",
      "Called by Francis I to Fontainebleau.", "Then François I called him to Fontainebleau, where he spent the years 1541-1543."),
    E("piacenza", 1558, 1558, "professional_activity", "temporary", "well_documented",
      "Revising the designs of Palazzo Farnese.", "In 1558, he was in Piacenza to revise the designs of Palazzo Farnese"),
], curator_notes="His long Roman career (Villa Giulia, Gesù) and death in Rome in 1573 are not dated as residence in the cited text.")

save("jacopo-sansovino", [
    E("rome", 1510, 1511, "professional_activity", "long_term", "approximate",
      "Invited by Bramante to copy the Laocoön.", "Around 1510, Sansovino was invited by Bramante, along with three other sculptors to make wax copies of the Laocoön.",
      sq="circa", location_basis="inferred"),
    E("florence", 1511, 1518, "workshop", "long_term", "approximate",
      "Returned to Florence (marble St James for the cathedral; San Lorenzo façade proposals).", "Sansovino returned to Florence in 1511", eq="circa", date_basis="inferred"),
    E("rome", 1518, 1527, "long_term_residence", "long_term", "well_documented",
      "Nine years in Rome until the Sack.", "Sansovino subsequently returned to Rome where he stayed for nine years, leaving for Venice in the year of the Sack of Rome (1527).",
      date_basis="inferred"),
    E("venice", 1527, 1570, "appointment", "long_term", "confirmed",
      "Settled in Venice; Proto to the Procurators of San Marco from 1529; died there.",
      "Career In 1529, Sansovino became chief architect and superintendent of properties (Protomaestro or Proto) to the Procurators of San Marco",
      extra_sources=[WD("P20")]),
])

save("salviati", [
    E("florence", 1529, 1531, "education", "long_term", "well_documented",
      "Final apprenticeship with Andrea del Sarto.", "and finally (in 1529-1530) Andrea del Sarto", location_basis="inferred"),
    E("rome", 1531, 1540, "long_term_residence", "long_term", "well_documented",
      "Travelled to Rome; Annunciation at San Francesco a Ripa (1533-1535); Oratory of San Giovanni Decollato (1538).",
      "In 1531, he travelled to Rome", eq="before", date_basis="inferred",
      extra_sources=[S("In Rome, he frescoed an Annunciation in the church of San Francesco a Ripa (1533-1535).")]),
    E("bologna", 1540, 1540, "professional_activity", "temporary", "well_documented",
      "Painted in Bologna alongside Vasari.", "Salviati painted in Bologna in 1540 alongside Vasari"),
    E("venice", 1540, 1541, "temporary_visit", "temporary", "approximate",
      "Brief stay in Venice; frescoes in Palazzo Grimani.", "stayed for a brief time in Venice, where he frescoed decorations for the Palazzo Grimani", sq="after", date_basis="inferred"),
    E("florence", 1543, 1548, "workshop", "long_term", "well_documented",
      "Returned to Florence.", "In 1543, Salviati returned to Florence.", eq="circa", date_basis="inferred"),
    E("rome", 1548, 1563, "final_residence", "long_term", "approximate",
      "Frequent work in Rome; died there.", "He often travelled to Rome between 1548 and 1563", extra_sources=[S("He died in Rome on 11 November 1563.")]),
])

save("palladio", [
    E("vicenza", 1523, 1523, "temporary_visit", "temporary", "well_documented",
      "Fled his Paduan apprenticeship to Vicenza, then was forced back.", "Palladio fled the workshop in April 1523 and went to Vicenza"),
    E("vicenza", 1524, 1580, "long_term_residence", "long_term", "confirmed",
      "Moved permanently to Vicenza, his residence for most of his life; buried in Santa Corona.",
      "In 1524, when his contract was finished, he moved permanently to Vicenza, where he resided for most of his life.",
      extra_sources=[S("He died on 19 August 1580 at either Vicenza or Maser")], notes="Died at Vicenza or Maser."),
    E("rome", 1549, 1549, "journey", "temporary", "well_documented",
      "Travelled to Rome hoping to become papal architect.", "He had travelled to Rome in 1549, hoping to become a Papal architect"),
])

save("jacopo-bassano", [
    E("venice", 1530, 1539, "professional_activity", "long_term", "approximate",
      "Spent much of the 1530s painting in Venice.", "he spent much of the 1530s painting in Venice", sq="circa", eq="circa"),
    E("bassano-del-grappa", 1539, 1592, "final_residence", "long_term", "confirmed",
      "Returned to Bassano after his father's death and settled permanently.",
      "After his father's death in 1539 he returned to Bassano del Grappa and permanently set up residence there", extra_sources=[WD("P20")]),
])

save("moroni", [
    E("brescia", 1540, 1546, "education", "long_term", "approximate",
      "Main studio assistant of Moretto in Brescia during the 1540s.", "He trained under Alessandro Bonvicino in Brescia, where he was the main studio assistant during the 1540s",
      sq="circa", eq="circa"),
    E("trento", 1546, 1548, "professional_activity", "temporary", "well_documented",
      "Painting during the first session of the Council of Trent.", "His two short periods in Trento coincided with the first two sessions of the Council of Trent, 1546-48 and 1551-53."),
    E("trento", 1551, 1553, "professional_activity", "temporary", "well_documented",
      "Painting during the second session of the Council of Trent.", "His two short periods in Trento coincided with the first two sessions of the Council of Trent, 1546-48 and 1551-53."),
    E("bergamo", 1557, 1562, "workshop", "long_term", "approximate",
      "Fashionable portraitist of Bergamo (dated only through inscribed portraits).",
      "Moroni's period as the fashionable portraitist of Bergamo, nowhere documented but in the inscribed dates of his portraits, is unexpectedly condensed, spanning only the years ca. 1557-62",
      sq="circa", eq="circa", notes="Dated from inscribed portraits, not documents."),
])

# ---- Women -------------------------------------------------------------------------------------------
save("plautilla-nelli", [
    E("florence", 1538, 1588, "long_term_residence", "long_term", "confirmed",
      "Took vows at fourteen (1538) in the Dominican convent of Santa Caterina da Siena, Florence; prioress three times; painted there until her death.",
      "entrò adolescente nel monastero domenicano di Santa Caterina da Siena a Firenze dove pronunciò i voti quattordicenne nel 1538", src=IT("Plautilla Nelli"),
      extra_sources=[S("She became a nun at the age of fourteen, taking on the name Suor Plautilla, at the convent of Santa Caterina di Cafaggio; she would later be prioress on three occasions."),
                     S("Plautilla Nelli al secolo Polissena de' Nelli (Firenze, 1524 - Firenze, 1588)", IT("Plautilla Nelli"))]),
], curator_notes="First known woman Renaissance painter of Florence; self-taught in the convent.")

save("marietta-robusti", [
    E("venice", 1560, 1590, "long_term_residence", "long_term", "well_documented",
      "Lived all her life in Venice, working in her father Tintoretto's workshop; buried at the Madonna dell'Orto.",
      "She lived in Venice all her life.", date_basis="inferred",
      extra_sources=[S("She died during childbirth and was buried in Santa Maria del'Orto in Venice in 1590.")],
      notes="Birth 1555 (Borghini) or 1560 (Ridolfi). Emperor Maximilian II and Philip II invited her to their courts; her father refused - so these are NOT episodes."),
])

save("barbara-longhi", [
    E("ravenna", 1552, 1638, "long_term_residence", "long_term", "confirmed",
      "Born in Ravenna, where she spent her entire life working in her father's workshop.",
      "Barbara Longhi was born on 21 September 1552 in the northern Italian city of Ravenna, where she spent her entire life.", extra_sources=[WD("P570")]),
])

save("diana-scultori", [
    E("rome", 1575, 1612, "final_residence", "long_term", "confirmed",
      "Moved to Rome with her husband Francesco da Volterra; papal privilege to publish her engravings (5 June 1575); died there.",
      "On 5 June 1575, she received a Papal Privilege to make and market her own work.",
      extra_sources=[S("The pair moved to Rome by 1575."), WD("P20")]),
], curator_notes="Trained in Mantua (her birthplace); the cited text does not date her Mantuan years.")
print("phase 4 batch 4 saved")
