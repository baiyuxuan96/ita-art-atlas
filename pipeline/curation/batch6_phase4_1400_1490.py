"""Phase 4, batch 2: 1400-1490 (Early Renaissance). Curated 2026-12-03.

Candidates from data/candidates/early_renaissance_1400_1490.json (Wikipedia period categories ->
Wikidata, 448 candidates). Catherine of Bologna (Caterina Vigri) was added in a targeted way because
the categories surfaced no 15th-century women artists.
Same rules as batch 1: in-situ murals, building sites and documented stays support presence;
commissions for movable works and designs supervised from afar (e.g. Alberti's Tempio Malatestiano)
are associations.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from authoring import A, E, S, WD, save, wp

IT = lambda t: "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")
REGION = "Wikidata's place is a region/country, too coarse to map as a point."

# ---- Florence ----------------------------------------------------------------------------------
save("uccello", [
    E("florence", 1412, 1416, "education", "long_term", "well_documented",
      "Apprenticed to Lorenzo Ghiberti; joined the painters' guilds (1414, 1415).",
      "From 1412 until 1416 he was apprenticed to the famous sculptor Lorenzo Ghiberti.", location_basis="inferred",
      extra_sources=[S("in 1415, he joined the official painter's guild of Florence Arte dei Medici e degli Speziali")]),
    E("venice", 1425, 1430, "professional_activity", "long_term", "approximate",
      "Mosaics (lost) for the façade of San Marco.", "In 1425, Uccello travelled to Venice, where he worked on the mosaics for the façade of San Marco",
      eq="before", notes="End bounded by his return to Florence in 1431."),
    E("rome", None, 1431, "uncertain_presence", "unknown", "inferred",
      "Possible visit to Rome with Donatello.", "Some suggest he visited Rome with his friend Donatello before returning to Florence in 1431.", eq="before"),
    E("florence", 1431, 1465, "long_term_residence", "long_term", "well_documented",
      "Back in Florence; the base for his later career.", "before returning to Florence in 1431", eq="circa", date_basis="inferred",
      notes="End bounded by the Urbino stay; absences in Prato and Padua."),
    E("prato", 1435, 1440, "uncertain_presence", "unknown", "inferred",
      "Likely visit to Prato for the Cappella dell'Assunta frescoes (attributed).",
      "so he likely visited nearby Prato sometime between 1435 and 14", sq="after", eq="circa"),
    E("padua", 1444, 1445, "professional_activity", "temporary", "well_documented",
      "At work in Padua; returned in 1445 at Donatello's invitation.", "In 1444 he was also at work in Padua, and he travelled to Padua again in 1445 at Donatello's invitation."),
    E("urbino", 1465, 1469, "professional_activity", "long_term", "confirmed",
      "Worked for the Confraternity of Corpus Domini with his son Donato.", "From 1465 to 1469, Uccello was in Urbino with his son Donato"),
    E("florence", 1469, 1475, "final_residence", "long_term", "confirmed",
      "Florentine tax return of 1469; died at the hospital of Florence.", "In his Florentine tax return of August 1469",
      extra_sources=[S("died shortly afterwards on 10 December 1475 at the hospital of Florence")]),
], curator_notes="His daughter Antonia Uccello (1456-1491), a Carmelite nun recorded as a painter, has no Wikipedia article of her own; she is a candidate for future research.")

save("ghiberti", [
    E("pelago", 1378, 1378, "birth", "point", "disputed",
      "Born at Pelago according to English Wikipedia.", "Ghiberti was born in 1378 in Pelago", notes="Wikidata gives Florence; both kept."),
    E("florence", 1378, 1378, "birth", "point", "disputed",
      "Born in Florence according to Wikidata.", None, extra_sources=[WD("P19"), WD("P569")], notes="Alternative to Pelago."),
    E("rimini", 1400, 1400, "temporary_visit", "temporary", "well_documented",
      "Left Florence for Rimini during the plague.", "When the bubonic plague struck Florence in 1400, Ghiberti moved to Rimini."),
    E("florence", 1403, 1455, "workshop", "long_term", "well_documented",
      "Workshop for the Baptistery doors (contract 1403), later the Gates of Paradise; died in Florence.",
      "In 1403, the formal contract was signed with Bartolo di Michele's workshop", location_basis="inferred",
      extra_sources=[S("A surviving tax return of 1427 shows he owned a considerable amount of land both in Florence and outside the city.")]),
])

save("filippo-lippi", [
    E("florence", 1420, 1432, "education", "long_term", "confirmed",
      "Novice, then priest, at the Carmine priory, where Masaccio's frescoes were being painted.",
      "In 1420, he was admitted to the novitiate of the Order of the Brothers of the Blessed Virgin Mary of Mount Carmel",
      extra_sources=[S("He was ordained as a priest in approximately 1425 and remained in residence at the priory until 1432.")]),
    E("florence", 1452, 1452, "appointment", "unknown", "confirmed",
      "Chaplain to the nuns of Santa Maria Maddalena.", "In 1452, Lippi was appointed chaplain to the nuns at the Monastery of Santa Maria Maddalena in Florence."),
    E("prato", 1456, 1456, "long_term_residence", "long_term", "confirmed",
      "Recorded as living in Prato to paint the cathedral choir frescoes.", "Fra Filippo is recorded as living in Prato (near Florence) in June 1456",
      eq="at_least"),
    E("spoleto", 1467, 1469, "final_residence", "long_term", "well_documented",
      "Frescoes of the Life of the Virgin in Spoleto Cathedral; died there.",
      "Filippo Lippi died in 1469 while working on the frescoes of scenes from the Life of the Virgin (1467-1469) in the apse of Spoleto Cathedral."),
])

save("verrocchio", [
    E("florence", 1467, 1483, "workshop", "long_term", "approximate",
      "Workshop in Florence (Leonardo, Lorenzo di Credi among apprentices).", "His workshop was in Florence where he was a member of the Guild of St Luke.",
      date_basis="inferred", extra_sources=[S("In 1467 the Tribunale della Mercanzia, the judicial organ of the Guilds in Florence, commissioned from Verrocchio")],
      notes="Dates bracketed by the 1467 Mercanzia commission and the 1483 Colleoni contract."),
    E("rome", 1472, 1472, "temporary_visit", "temporary", "approximate",
      "Journey to Rome (Tornabuoni monument relief).", "In the early 1470s he made a voyage to Rome", sq="circa", eq="circa", date_basis="inferred"),
    E("venice", 1483, 1488, "final_residence", "long_term", "approximate",
      "Opened a workshop in Venice for the Colleoni monument; died there.",
      "At the end of his life, Verrocchio opened a new workshop in Venice, where he was working on the statue of Bartolomeo Colleoni",
      sq="after", date_basis="inferred", extra_sources=[S("The three models were exhibited in Venice in 1483 and the contract was awarded to Verrocchio.")]),
], associations=[
    A("pistoia", 1474, "commission", "Forteguerri monument, Pistoia Cathedral (unfinished).", "In 1474 he executed the Funerary Monument to Cardinal Niccolo Forteguerri for the Cathedral of Pistoia"),
])

save("alberti", [
    E("florence", 1428, 1431, "long_term_residence", "long_term", "approximate",
      "Lived for a time in Florence after his family's exile was lifted.", "He lived for a time in Florence, then in 1431 travelled to Rome",
      sq="after", date_basis="inferred", extra_sources=[S("had been exiled from his own city but was allowed to return in 1428")]),
    E("rome", 1431, 1472, "appointment", "long_term", "well_documented",
      "Took holy orders and entered the papal court; died in Rome.",
      "in 1431 travelled to Rome, where he took holy orders and entered the service of the papal court.",
      extra_sources=[S("Alberti died in Rome on 25 April 1472 at the age of 68.")], notes="Base during frequent travel for patrons; journeys are not individually dated in the source."),
], associations=[
    A("ferrara", 1438, "design", "Arch for the equestrian statue of Niccolò III d'Este.", "for whom he built a small triumphal arch to support an equestrian statue of Leonello's father"),
    A("florence", 1446, "design", "Façade of Palazzo Rucellai.", "His first major architectural commission was in 1446 for the façade of the Rucellai Palace in Florence."),
    A("rimini", 1450, "design", "Tempio Malatestiano (designed for Sigismondo Malatesta).", "This was followed in 1450 by a commission from Sigismondo Malatesta"),
    A("mantua", 1460, "design", "San Sebastiano (1460) and Sant'Andrea (1472).", "the churches of San Sebastiano (1460) and Sant'Andrea (1472), both in Mantua"),
])

save("ghirlandaio", [
    E("san-gimignano", 1475, 1475, "professional_activity", "temporary", "approximate",
      "Chapel of Santa Fina frescoes, commissioned by the commune.",
      "An early commission came to him in the 1470s from the Commune of San Gimignano to decorate the Chapel of Santa Fina", sq="circa", eq="circa",
      date_basis="inferred", location_basis="inferred"),
    E("rome", 1481, 1481, "appointment", "temporary", "confirmed",
      "Summoned by Sixtus IV for the Sistine Chapel frescoes.", "In 1481, Ghirlandaio was summoned to Rome by Pope Sixtus IV", eq="at_least"),
    E("florence", 1485, 1490, "workshop", "long_term", "well_documented",
      "Tornabuoni Chapel frescoes, Santa Maria Novella, with his large family workshop (Michelangelo an apprentice).",
      "The Tornabuoni Chapel frescoes were painted in four courses around the three walls between 1485 and 1490",
      location_basis="inferred", extra_sources=[S("Many apprentices passed through Ghirlandaio's workshop, including Michelangelo.")]),
])

save("benozzo-gozzoli", [
    E("florence", 1427, 1447, "childhood", "long_term", "approximate",
      "Family moved to Florence; trained there.", "His family moved to nearby Florence in 1427.", eq="before", date_basis="inferred"),
    E("rome", 1447, 1448, "professional_activity", "long_term", "confirmed",
      "With Fra Angelico in Rome (Vatican chapel; Niccoline Chapel until June 1448).",
      "On 23 May 1447, Benozzo was with Fra Angelico in Rome",
      extra_sources=[S("the pair worked for Nicholas V in the Niccoline Chapel until June 1448")]),
    E("orvieto", 1447, 1447, "temporary_visit", "temporary", "confirmed",
      "With Fra Angelico at Orvieto Cathedral.", "In 1447, Angelico and his pupil, Benozzo Gozzoli, travelled to Orvieto", src=wp("Fra Angelico")),
    E("montefalco", 1449, 1456, "professional_activity", "long_term", "approximate",
      "Moved to Umbria; probably based at Montefalco (with an interval at Viterbo).",
      "Gozzoli probably remained at Montefalco (with an interval at Viterbo) until 1456",
      extra_sources=[S("In 1449, Gozzoli left Fra Angelico and moved to Umbria.")]),
    E("florence", 1459, 1461, "professional_activity", "long_term", "well_documented",
      "Frescoes of the Magi Chapel, Palazzo Medici.", "Between 1459 and 1461, Gozzoli painted what may be considered his most important works, the frescoes in the Magi Chapel of the Palazzo Medici-Riccardi."),
    E("san-gimignano", 1463, 1467, "long_term_residence", "long_term", "confirmed",
      "Left Florence for San Gimignano, probably fearing the plague.", "In 1463, likely in fear of the plague, Gozzoli left Florence for San Gimignano",
      extra_sources=[S("He stayed in San Gimignano until 1467")]),
    E("pisa", 1469, 1495, "long_term_residence", "long_term", "approximate",
      "Moved to Pisa for the Camposanto mural cycle.", "In 1469, Gozzoli moved to Pisa and began working on his most extensive commission",
      eq="circa", date_basis="inferred", notes="End of the Pisa residence is not stated; he died at Pistoia in 1497."),
])

save("andrea-del-castagno", [
    E("florence", 1440, 1442, "long_term_residence", "long_term", "well_documented",
      "Moved to Florence under Bernadetto de' Medici's protection.", "In 1440 he moved to Florence under the protection of Bernadetto de' Medici."),
    E("venice", 1442, 1443, "professional_activity", "temporary", "well_documented",
      "Frescoes in San Zaccaria (San Tarasio chapel) and St Mark's.", "In 1442 he was in Venice where he executed frescoes in the San Tarasio Chapel of the church of San Zaccaria.",
      extra_sources=[S("leaving a fresco of the Death of the Virgin (1442-1443)")]),
    E("florence", 1445, 1457, "workshop", "long_term", "well_documented",
      "Florentine career: guild member 1445, Sant'Apollonia Last Supper (1447), Sant'Egidio (1451-1453), Santissima Annunziata (1455).",
      "On 30 May 1445 he became a member of the Guild of the Medicians.",
      extra_sources=[S("In 1447 Castagno worked in the refectory of the Benedictine nuns at Sant'Apollonia in Florence")]),
])

save("caterina-vigri", [
    E("ferrara", None, 1426, "childhood", "long_term", "well_documented",
      "Raised at the Este court as lady-in-waiting to Parisina Malatesta.",
      "She was raised at Niccolo III's court as a lady-in-waiting to his wife Parisina Malatesta", eq="before", location_basis="inferred"),
    E("ferrara", 1426, 1456, "long_term_residence", "long_term", "confirmed",
      "Religious community in Ferrara; at Corpus Domini 1431-1456 as Mistress of Novices (illuminated breviary).",
      "Catherine lived at Corpus Domini, Ferrara most of her life from 1431 to 1456, serving as Mistress of Novices.",
      extra_sources=[S("In 1426, after Niccolo III's execution of Parisina d'Este for infidelity, Catherine left court and joined a lay community of beguines")]),
    E("bologna", 1456, 1463, "final_residence", "long_term", "confirmed",
      "Abbess of the new Corpus Domini convent in Bologna until her death.",
      "She left Ferrara in July 1456 with 12 sisters to start the new community and remained abbess there until her death on 9 March 1463.",
      extra_sources=[S("which was to be established under the name of Corpus Domini in Bologna")]),
])

# ---- Siena / Umbria / Marche -------------------------------------------------------------------
save("signorelli", [
    E("rome", 1478, 1484, "professional_activity", "long_term", "approximate",
      "Worked in Rome, including a (lost) section of the Sistine Chapel.",
      "after working in Florence, Siena and Rome (1478-84, painting a now lost section of the Sistine Chapel)",
      notes="The same sentence mentions Florence and Siena without dates."),
    E("cortona", 1490, 1498, "long_term_residence", "long_term", "approximate",
      "Returned to live in his native Cortona in his early forties.", "In his early 40s he returned to live in Cortona", sq="circa", eq="before",
      date_basis="inferred"),
    E("monte-oliveto-maggiore", 1498, 1498, "professional_activity", "temporary", "well_documented",
      "Frescoes of the life of St Benedict at the monastery.", "In 1498, Signorelli moved to the Monastery of Monte Oliveto Maggiore south of Siena"),
    E("orvieto", 1499, 1502, "professional_activity", "long_term", "confirmed",
      "San Brizio chapel frescoes, Orvieto Cathedral (contract of 5 April 1499, with lodging).",
      "He undertook the task of completing the ceiling on April 5, 1499", extra_sources=[S("Signorelli's first stay in Orvieto lasted no more than two years.")]),
    E("cortona", 1502, 1502, "long_term_residence", "unknown", "well_documented",
      "Returned to Cortona, later going back to Orvieto.", "In 1502 he returned to Cortona, later returning to Orvieto to continue the lower walls."),
    E("rome", 1508, 1508, "appointment", "temporary", "well_documented",
      "Summoned by Julius II to the Vatican rooms.", "In 1508 Pope Julius II summoned artists to Rome, including Signorelli"),
    E("arezzo", 1520, 1520, "temporary_visit", "temporary", "well_documented",
      "Went to Arezzo with one of his pictures.", "In 1520 Signorelli went with one of his pictures to Arezzo."),
])

save("francesco-di-giorgio", [
    E("siena", 1471, 1475, "professional_activity", "long_term", "well_documented",
      "Early career as artist, architect and engineer in Siena.", "Early work in Siena (1471-1475)"),
    E("urbino", 1475, 1484, "appointment", "long_term", "well_documented",
      "In the service of Federico da Montefeltro.", "Urbino (1475-1484) During the mid-1470s, Di Giorgio came into the employ of Federico da Montefeltro, Duke of Urbino."),
    E("siena", 1486, 1501, "appointment", "long_term", "confirmed",
      "Returned as official city engineer of Siena; died near Siena.", "He did return to the city in 1486 and began receiving an annual salary of 800 florins"),
    E("naples", 1494, 1498, "appointment", "unknown", "approximate",
      "War engineer for Ferdinand II of Naples.", "when he was in the employ of Ferdinand II of Naples", sq="circa", eq="circa",
      location_basis="inferred", notes="Employment does not establish continuous presence in Naples; overlaps the Siena post."),
], associations=[
    A("milan", 1490, "commission", "Model for the dome (tiburio) of Milan Cathedral.", "In 1490, he was commissioned by the government of Milan to produce a model for the dome of the Milan Cathedral."),
])

save("melozzo", [
    E("urbino", 1465, 1474, "professional_activity", "long_term", "approximate",
      "Moved to Urbino.", "Melozzo then moved to Urbino, probably between 1465 and 1474.", sq="between", eq="between"),
    E("rome", 1474, 1484, "long_term_residence", "long_term", "well_documented",
      "Roman career under Sixtus IV: Platina fresco (1477), founding member of the Academy of St Luke (1478).",
      "Around 1472-74, Melozzo transferred to Rome", sq="circa",
      extra_sources=[S("In 1478, he was one of the original members of the Academy of St Luke")],
      notes="Some authorities place him in Rome 5-10 years earlier."),
    E("loreto", 1484, 1489, "professional_activity", "long_term", "well_documented",
      "Moved from Rome to Loreto after the death of Sixtus IV.", "After the death of Sixtus IV in 1484, Melozzo moved from Rome to Loreto."),
    E("rome", 1489, 1489, "long_term_residence", "unknown", "well_documented",
      "Returned to Rome.", "In 1489 Melozzo returned to Rome.", eq="at_least"),
])

# ---- Venice, Veneto, Ferrara --------------------------------------------------------------------
save("jacopo-bellini", [
    E("foligno", 1411, 1412, "education", "temporary", "well_documented",
      "With Gentile da Fabriano on the Palazzo Trinci frescoes.", "In 1411-1412, he was in Foligno, where with Gentile, he worked at the Palazzo Trinci frescoes."),
    E("florence", 1423, 1423, "temporary_visit", "temporary", "well_documented",
      "In Florence, where he saw new works by Brunelleschi, Donatello and Masaccio.", "In 1423 Bellini was in Florence"),
    E("venice", 1424, 1470, "workshop", "long_term", "well_documented",
      "Opened a workshop in Venice, run until his death; trained his sons.", "In 1424, he opened a workshop in Venice, which he ran right up until his death"),
    E("padua", 1460, 1460, "temporary_visit", "unknown", "approximate",
      "Sojourn in Padua (contact with the young Mantegna).", "Later, he sojourned in Padua, where he trained a young Andrea Mantegna in perspective and classicist themes and where, in 1460, he finished a portrait",
      notes="Only the 1460 portrait is dated; the sojourn's length is unknown."),
])

save("gentile-bellini", [
    E("venice", 1466, 1507, "workshop", "long_term", "well_documented",
      "Venetian career: Scuola Grande di San Marco (from 1466); official portraitist of the doges (1474).",
      "Dal 1466 proseguì la decorazione della Scuola Grande di San Marco", src=IT("Gentile Bellini"),
      extra_sources=[S("Nel 1474 è nominato ritrattista ufficiale dei dogi", IT("Gentile Bellini"))]),
    E("constantinople", 1479, 1480, "appointment", "temporary", "confirmed",
      "Sent by the Venetian government to the court of Mehmed II.",
      "In 1479, he was sent to Constantinople by the Venetian government when the Ottoman Sultan Mehmed II requested an artist; he returned the next year."),
], associations=[
    A("padua", 1460, "commission", "Altarpiece for the Gattamelata chapel, Basilica del Santo (with Jacopo and Giovanni).",
      "Nel 1460 col padre e col fratello Giovanni, Gentile dipinse la pala per la cappella del Gattamelata", src=IT("Gentile Bellini")),
])

save("giovanni-bellini", [
    E("venice", 1479, 1516, "appointment", "long_term", "well_documented",
      "Conservator of the paintings in the Great Council hall, Doge's Palace; died in Venice.",
      "After 1479-1480, much of Giovanni's time and energy were devoted to his duties as conservator of the paintings in the great hall of the Doge's Palace.",
      sq="after", extra_sources=[S("Bellini died on 29 November 1516")]),
    E("venice", 1506, 1506, "documented_presence", "unknown", "confirmed",
      "Described by the visiting Dürer as 'very old, but still the best in painting'.",
      "Albrecht Dürer, visiting Venice for a second time in 1506, describes Giovanni Bellini"),
], associations=[
    A("pesaro", None, "commission", "Coronation of the Virgin altarpiece, Pesaro (undated in the source).", "the altarpiece of the Coronation of the Virgin at Pesaro"),
], curator_notes="Early life and training (in his father Jacopo's Venetian workshop) are not dated in the cited text.")

save("cosimo-tura", [
    E("ferrara", 1451, 1452, "appointment", "temporary", "well_documented",
      "First documents: decorative work for the Este court.", "The first historical documents concerning him are dated to the years 1451-1452"),
    E("venice", 1452, 1456, "uncertain_presence", "unknown", "inferred",
      "Possible journey to Venice during a gap in the Ferrarese documents.",
      "no other documents attest to Tura's presence in Ferrara, which has led to the suggestion that he may have undertaken a journey, perhaps spending time in Venice or in Padua."),
    E("padua", 1452, 1456, "uncertain_presence", "unknown", "inferred",
      "Possible journey to Padua during the same gap.",
      "no other documents attest to Tura's presence in Ferrara, which has led to the suggestion that he may have undertaken a journey, perhaps spending time in Venice or in Padua."),
    E("ferrara", 1456, 1486, "appointment", "long_term", "confirmed",
      "Court painter on the salary rolls, residing in the Castle; court portraitist under Ercole I until 1486.",
      "In 1456, Tura returned to Ferrara, where he became a painter in the full sense, appearing on the court salary rolls, even with residence in the Castle.",
      extra_sources=[S("Tura was appointed court portraitist, a role he devoted himself to until 1486")]),
])

# ---- Naples, Dalmatia, abroad ---------------------------------------------------------------------
save("colantonio", [
    E("naples", 1440, 1460, "workshop", "long_term", "approximate",
      "Active in Naples; teacher of Antonello da Messina (c. 1445-1455).", "Colantonio was active in Naples between about 1440 and 1460 or later.",
      sq="circa", eq="at_least"),
], curator_notes="Biography rests largely on Pietro Summonte's letter of 1524.")

save("francesco-laurana", [
    E("naples", None, 1458, "professional_activity", "unknown", "well_documented",
      "Began his solo career on the Castel Nuovo triumphal arch for Alfonso V.",
      "he began his solo career at Naples, where he was one of the team of sculptors finishing the triumphal arch of Castel Nuovo for Alfonso V of Aragon.", eq="before"),
    E("aix-en-provence", 1458, 1466, "appointment", "long_term", "approximate",
      "Called to René d'Anjou's court; portrait medals.", "After the death of Alfonso (1458) he was called to Aix-en-Provence to the court of René d'Anjou",
      sq="after", eq="before", date_basis="inferred"),
    E("palermo", 1466, 1471, "professional_activity", "long_term", "well_documented",
      "In Sicily.", "From 1466 to 1471 Laurana was in Sicily.", place_name="Sicily", location_basis="inferred",
      notes="The source says only 'Sicily'; mapped to Palermo."),
    E("naples", 1471, 1471, "professional_activity", "temporary", "well_documented",
      "Returned to Naples.", "In 1471 he traveled to Naples"),
    E("urbino", 1474, 1477, "professional_activity", "long_term", "well_documented",
      "Three years in Urbino.", "From 1474 to 1477 Laurana spent three years in Urbino"),
    E("marseille", None, 1502, "final_residence", "long_term", "disputed",
      "Last years in southern France; died at Marseille or Avignon.", "Laurana died at Marseille or Avignon, in 1502.",
      extra_sources=[WD("P20")], notes="Wikidata gives Avignon."),
], suppress_auto=[{"kind": "birth", "reason": REGION}],
   curator_notes="Born at Vrana in Dalmatia (then Venetian), today Croatia: foreign-born, category B.")

save("giorgio-da-sebenico", [
    E("venice", 1441, 1441, "long_term_residence", "long_term", "well_documented",
      "Resident in Venice before his call to Šibenik.", "In 1441, when still resident in Venice", eq="before"),
    E("sibenik", 1441, 1450, "appointment", "long_term", "confirmed",
      "Master of works of Šibenik Cathedral, bound to reside there at least six years.",
      "Giorgio was summoned to Šibenik in order to take charge of the construction of the Šibenik Cathedral of St James.",
      extra_sources=[S("in 1443 was awarded the title of master under the condition set in the contract with the procurators of the Cathedral to take up residence there for at least six years")]),
    E("ancona", 1450, 1473, "professional_activity", "long_term", "approximate",
      "Worked in Ancona as well as Šibenik.", "After 1450, he worked in both Ancona and Sebenico", sq="after", eq="before", date_basis="inferred"),
    E("dubrovnik", 1464, 1465, "professional_activity", "temporary", "confirmed",
      "Fortification works in Dubrovnik.", "with a period in Dubrovnik between June 1464 and November 1465, mostly working on the fortifications"),
    E("rome", 1470, 1471, "journey", "temporary", "well_documented",
      "Travelled to Rome.", "He travelled to Rome in 1470-71."),
], curator_notes="Born at Zadar (Dalmatia, then Venetian), today Croatia: foreign-born, category B.")

save("michelozzo", [
    E("florence", 1420, 1425, "education", "long_term", "well_documented",
      "Studied under Lorenzo Ghiberti.", "Beginning in 1420, Michelozzo studied under Lorenzo Ghiberti.", location_basis="inferred"),
    E("florence", 1425, 1433, "workshop", "long_term", "well_documented",
      "Shared a workshop with Donatello.", "Nel 1425 iniziò un sodalizio artistico con Donatello condividendo con lui una bottega (1425-1433).", src=IT("Michelozzo"),
      location_basis="inferred"),
    E("venice", 1433, 1434, "exile", "temporary", "well_documented",
      "Accompanied Cosimo de' Medici into exile in Venice.", "Michelozzo accompagnò Cosimo il Vecchio nel suo esilio a Venezia nel 1433", src=IT("Michelozzo"),
      eq="circa", date_basis="inferred", notes="End follows Cosimo's return in 1434 (not stated in this source)."),
    E("florence", 1444, 1464, "professional_activity", "long_term", "well_documented",
      "Built the Medici palace in Via Larga.", "Tra il 1444 e il 1464 realizzò la residenza medicea in via Larga", src=IT("Michelozzo"), location_basis="inferred"),
    E("ston", 1461, 1464, "professional_activity", "long_term", "approximate",
      "Fortifications of Ston (Stagno) in the Republic of Ragusa.",
      "Dal 1461 al 1464 Michelozzo si occupò della costruzione delle fortificazioni di Stagno", src=IT("Michelozzo"), place_name="Stagno",
      location_basis="inferred", notes="Overlaps the Florentine palace project."),
])

save("filarete", [
    E("florence", None, 1433, "education", "unknown", "approximate",
      "Trained in Lorenzo Ghiberti's workshop (bronze casting).", "si formò nella bottega di Lorenzo Ghiberti", src=IT("Filarete"), eq="before"),
    E("rome", 1433, 1447, "professional_activity", "long_term", "well_documented",
      "Bronze doors of St Peter's for Eugene IV (1433-1445); left Rome after a theft accusation.",
      "intorno al 1433 si trasferì a Roma, dove papa Eugenio IV lo incaricò di realizzare i battenti bronzei per la porta centrale della Basilica di San Pietro",
      src=IT("Filarete"), sq="circa", eq="circa",
      extra_sources=[S("Tra il 1447 ed il 1448 lasciò Roma in seguito alle disavventure per un'accusa di furto", IT("Filarete"))]),
    E("bassano-del-grappa", 1449, 1449, "uncertain_presence", "temporary", "approximate",
      "Probably at Bassano for a processional cross commissioned by the commune.", "Nel 1449 fu probabilmente a Bassano del Grappa", src=IT("Filarete")),
    E("milan", 1451, 1465, "appointment", "long_term", "approximate",
      "In Sforza service: Ospedale Maggiore (c. 1456), Castello Sforzesco and the Duomo.",
      "he moved to Venice and then eventually to Milan", sq="circa", eq="circa", date_basis="inferred",
      extra_sources=[S("In Milan Filarete built the Ospedale Maggiore (c. 1456)")],
      notes="Years not stated in the source; bracketed by his departure from Rome and his treatise (c. 1465)."),
])

save("fioravanti", [
    E("florence", 1458, 1467, "professional_activity", "unknown", "approximate",
      "Worked for Cosimo de' Medici.", "Between 1458 and 1467, he worked in Florence for Cosimo de' Medici the Elder and in Milan"),
    E("milan", 1458, 1467, "professional_activity", "unknown", "approximate",
      "Worked in Milan.", "Between 1458 and 1467, he worked in Florence for Cosimo de' Medici the Elder and in Milan",
      notes="Shares a date range with Florence; the split between the two cities is not documented here."),
    E("buda", 1467, 1467, "appointment", "temporary", "inferred",
      "Worked for King Matthias Corvinus in Hungary.", "In 1467, he worked for King Matthias Corvinus in Hungary.", place_name="Hungary",
      location_basis="inferred", notes="The source says 'Hungary'; mapped to the royal seat at Buda."),
    E("moscow", 1475, 1486, "final_residence", "long_term", "well_documented",
      "Invited by Ivan III; built the Dormition Cathedral (1475-1479); died around 1486.",
      "In 1475, at the invitation of Ivan III, he went to Moscow where he built the Dormition Cathedral from 1475 to 1479",
      eq="circa", extra_sources=[S("He died around 1486."), WD("P20")]),
])

save("luca-della-robbia", [
    E("florence", 1431, 1482, "workshop", "long_term", "well_documented",
      "Florentine career from the Cathedral cantoria (1431-1438); elected guild president 1471; died in Florence.",
      "His first documented commission was the Cantoria (\"Singing Gallery\"; 1431-1438) for the Cathedral of Florence",
      extra_sources=[S("In 1471, Luca della Robbia was elected president of the Florentine Guild of Sculptors"),
                     S("He died in Florence during February 1482")]),
], associations=[
    A("pistoia", 1445, "work in place", "Glazed terracotta Visitation, San Giovanni Fuorcivitas, Pistoia.", "the white tin-glazed terracotta Visitation in the church of San Giovanni Fuoricivitas of Pistoia, dating to 1445"),
])

save("foppa", [
    E("pavia", 1456, 1463, "long_term_residence", "long_term", "well_documented",
      "Independent artist living in Pavia by 1458.", "By 1456, Vincenzo Foppa was working independently as an artist and had likely moved to Pavia, where he was living by 1458 at the latest.",
      sq="circa"),
    E("genoa", 1461, 1462, "temporary_visit", "temporary", "well_documented",
      "Went to Genoa to escape the plague in Pavia.", "Foppa had gone to Genoa in 1461 to evade the plague present in Pavia at the time"),
    E("milan", 1463, 1490, "appointment", "long_term", "well_documented",
      "Called to Milan by Francesco Sforza.", "In 1463, Foppa was called to Milan by Francesco Sforza to work on various projects.",
      extra_sources=[S("but had returned to Milan by 1473")]),
    E("brescia", 1472, 1472, "temporary_visit", "temporary", "well_documented",
      "Returned to Brescia for an altarpiece.", "Foppa returned to Brescia to paint an altarpiece for the Church of Saint Maria Maddalena in 1472"),
    E("brescia", 1490, 1515, "final_residence", "long_term", "well_documented",
      "Yearly allowance from Brescia marking his return home; died there.", "In 1490, Foppa was granted a yearly allowance of 100 lire by Brescia",
      eq="circa", extra_sources=[S("he is believed to have died in 1515 or 1516 in Brescia")]),
], curator_notes="Wikidata lists two birthplaces (Bagnolo Mella and Brescia).")

save("pisanello", [
    E("mantua", 1422, 1422, "appointment", "unknown", "well_documented",
      "In the service of Ludovico Gonzaga.", "In 1422, Pisanello was reported to be in Mantua in the service of young Ludovico Gonzaga"),
    E("verona", 1424, 1424, "documented_presence", "unknown", "well_documented",
      "Again in Verona.", "Pisanello stayed again in Verona in 1424."),
    E("rome", 1431, 1432, "professional_activity", "long_term", "well_documented",
      "Completed Gentile da Fabriano's frescoes in St John Lateran (destroyed).", "Pisanello completed the frescoes of his former master between 1431 and 1432.",
      location_basis="inferred"),
    E("verona", 1433, 1438, "long_term_residence", "long_term", "well_documented",
      "Returned to Verona.", "Pisanello returned to Verona between 1433 and 1438."),
    E("milan", 1440, 1441, "temporary_visit", "temporary", "well_documented",
      "Stay in Milan.", "After a stay in Milan between 1440 and 1441, Pisanello went back to Ferrara in 1441."),
    E("ferrara", 1441, 1441, "appointment", "unknown", "well_documented",
      "Back at the Este court in Ferrara.", "Pisanello went back to Ferrara in 1441.", eq="at_least"),
    E("naples", 1448, 1455, "final_residence", "long_term", "well_documented",
      "Lived in Naples at the Aragonese court until the end of his life.",
      "From December 1448 until the end of his life he lived in Naples, where he enjoyed great repute at the Aragon court.",
      notes="Wikidata gives Rome and Naples as places of death."),
], curator_notes="Birth (1380-1395) and death (1450-1455) are uncertain.")
print("phase 4 batch 2 saved")
