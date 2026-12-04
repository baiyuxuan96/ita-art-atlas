/* Data model for the atlas: pure functions that derive year-specific map states from the
 * event-based episode records. No DOM access here, so the logic can be tested in isolation. */
(function (global) {
  "use strict";

  const EVENT_LABELS = {
    birth: "Birth", childhood: "Childhood / upbringing", education: "Education / apprenticeship",
    long_term_residence: "Long-term residence", workshop: "Workshop / studio", professional_activity: "Professional activity",
    appointment: "Court / institutional appointment", temporary_visit: "Temporary visit", journey: "Documented journey",
    exile: "Exile / forced relocation", final_residence: "Final residence", death: "Death",
    documented_presence: "Documented presence (purpose unspecified)", uncertain_presence: "Uncertain presence",
  };
  // Broad classes used for colour and filtering.
  const EVENT_CLASS = {
    birth: "life", death: "life", childhood: "residence", long_term_residence: "residence", final_residence: "residence",
    workshop: "residence", education: "training", professional_activity: "work", appointment: "work",
    temporary_visit: "travel", journey: "travel", exile: "exile", documented_presence: "uncertain", uncertain_presence: "uncertain",
  };
  const CLASS_INFO = [
    ["residence", "Residence / workshop", "--ev-residence"], ["training", "Education / apprenticeship", "--ev-training"],
    ["work", "Work / appointment", "--ev-work"], ["travel", "Visit / journey", "--ev-travel"],
    ["exile", "Exile / flight", "--ev-exile"], ["life", "Birth / death", "--ev-life"],
    ["uncertain", "Unspecified / uncertain", "--ev-uncertain"],
  ];
  const CONF_LABELS = {
    confirmed: "Confirmed", well_documented: "Well documented", approximate: "Approximate",
    disputed: "Disputed", inferred: "Inferred", unknown: "Unknown",
  };
  const CONF_RANK = { confirmed: 0, well_documented: 1, approximate: 2, disputed: 3, inferred: 4, unknown: 5 };
  const UNCERTAIN_CONF = new Set(["disputed", "inferred", "unknown"]);
  const DISCIPLINES = ["painter", "sculptor", "architect", "engraver", "goldsmith", "illuminator", "mosaicist", "other"];
  const CATEGORY_LABELS = { A: "A · Born in Italy", B: "B · Foreign-born, active in Italy", U: "Birthplace unknown" };
  const CATEGORY_SHORT = { A: "born in Italy", B: "foreign-born, active in Italy", U: "birthplace not recorded" };
  const QUAL = { circa: "c. ", by: "by ", at_least: "", before: "before ", after: "after ", between: "", exact: "" };
  const QUAL_END = { at_least: " (at least)", circa: "", by: "", before: "", after: "", between: "", exact: "" };

  function fmtRange(e) {
    if (e.start_year == null && e.end_year == null) return "undated";
    const s = e.start_year == null ? "?" : (QUAL[e.start_qualifier] || "") + e.start_year;
    if (e.end_year == null) return s + " – ?";
    const en = (e.end_qualifier === "before" ? "before " : e.end_qualifier === "circa" ? "c. " : e.end_qualifier === "by" ? "by " : "") + e.end_year + (QUAL_END[e.end_qualifier] || "");
    if (e.start_year === e.end_year) return s;
    if (e.start_year == null) return en;
    return s + " – " + en;
  }

  function isApprox(e) {
    return e.start_qualifier !== "exact" || e.end_qualifier !== "exact" || e.date_basis !== "explicit";
  }
  function isUncertain(e) {
    return UNCERTAIN_CONF.has(e.confidence) || e.event_type === "uncertain_presence";
  }
  function isTemporary(e) {
    return e.duration_type === "temporary" || e.event_type === "temporary_visit" || e.event_type === "journey";
  }
  function periodOf(meta, year) {
    const p = meta.periods.find((p, i) => year >= p.start && (year < p.end || (i === meta.periods.length - 1 && year <= p.end)));
    return p ? p.label : "";
  }

  /** Restore fields the build omits from the compact dataset (defaults and derivable values). */
  function expand(data) {
    for (const a of data.artists) {
      a.aliases = a.aliases || []; a.bio = a.bio || ""; a.curator_notes = a.curator_notes || ""; a.ids = a.ids || {};
      a.tier = a.tier || "reviewed"; a.disciplines = a.disciplines || [];
    }
    const byId = new Map(data.artists.map((a) => [a.id, a]));
    for (const e of data.episodes) {
      if (e.place_name_in_source === undefined) e.place_name_in_source = null;
      e.notes = e.notes || ""; e.date_basis = e.date_basis || "explicit"; e.location_basis = e.location_basis || "explicit";
      e.origin = e.origin || "curated";
      e.dated = e.start_year != null && e.end_year != null;
      e.modern_country = data.places[e.place_id].modern_country;
      if (!e.description) {
        const a = byId.get(e.artist_id);
        e.description = e.event_type === "birth" ? `Birth (${a.birth.display}).` : e.event_type === "death" ? `Death (${a.death.display}).`
          : e.origin === "wikidata-auto" ? "Work location recorded in Wikidata (unreviewed)." : "";
      }
    }
    return data;
  }

  function index(data) {
    if (data.meta && data.meta.compact) expand(data);
    const artists = new Map(data.artists.map((a) => [a.id, a]));
    const places = data.places;
    const byArtist = new Map();
    for (const e of data.episodes) {
      if (!byArtist.has(e.artist_id)) byArtist.set(e.artist_id, []);
      byArtist.get(e.artist_id).push(e);
    }
    const sources = new Map(data.sources.map((s) => [s.id, s]));
    const assocByArtist = new Map();
    for (const a of data.associations) {
      if (!assocByArtist.has(a.artist_id)) assocByArtist.set(a.artist_id, []);
      assocByArtist.get(a.artist_id).push(a);
    }
    const exclByArtist = new Map();
    for (const x of data.excluded_candidates) {
      if (!exclByArtist.has(x.artist_id)) exclByArtist.set(x.artist_id, []);
      exclByArtist.get(x.artist_id).push(x);
    }
    // only places that carry at least one episode (region-level Wikidata places are kept for profiles but never mapped)
    const usedPlaces = new Set(data.episodes.map((e) => e.place_id));
    const countries = [...new Set([...usedPlaces].map((id) => places[id].modern_country))].sort();
    // missing or unresolved birth countries (null, "?") are shown and filtered as "Unknown", listed last
    for (const a of data.artists) if (!a.birth_modern_country || a.birth_modern_country === "?") a.birth_modern_country = "Unknown";
    const birthCountries = [...new Set(data.artists.map((a) => a.birth_modern_country))].sort((p, q) => (p === "Unknown") - (q === "Unknown") || p.localeCompare(q));
    const birthTerritories = [...new Set(data.artists.map((a) => a.birth_historical_territory).filter(Boolean))].sort();
    return { ...data, artistMap: artists, byArtist, sourceMap: sources, assocByArtist, exclByArtist, countries, birthCountries, birthTerritories };
  }

  const DEFAULT_FILTERS = {
    categories: ["A", "B", "U"], tiers: ["reviewed", "extracted", "automatic"], disciplines: [], periods: [], classes: CLASS_INFO.map((c) => c[0]),
    includeTemporary: true, includeUncertain: true, includeApproximate: true, includeLifeEvents: true,
    mostSpecific: true, carryForward: true, locationCountry: "", birthCountry: "", birthTerritory: "", gender: "",
  };

  function artistPasses(a, f) {
    if (!f.categories.includes(a.category)) return false;
    if (f.tiers && !f.tiers.includes(a.tier || "reviewed")) return false;
    if (f.disciplines.length && !a.disciplines.some((d) => f.disciplines.includes(d))) return false;
    if (f.periods.length && !f.periods.includes(a.period)) return false;
    if (f.birthCountry && a.birth_modern_country !== f.birthCountry) return false;
    if (f.birthTerritory && a.birth_historical_territory !== f.birthTerritory) return false;
    if (f.gender && a.gender !== f.gender) return false;
    return true;
  }

  function episodePasses(e, f, places) {
    if (!f.classes.includes(EVENT_CLASS[e.event_type])) return false;
    if (!f.includeTemporary && isTemporary(e)) return false;
    if (!f.includeUncertain && isUncertain(e)) return false;
    if (!f.includeApproximate && isApprox(e) && !isUncertain(e)) return false;
    if (!f.includeLifeEvents && (e.event_type === "birth" || e.event_type === "death")) return false;
    if (f.locationCountry && places[e.place_id].modern_country !== f.locationCountry) return false;
    return true;
  }

  function covers(e, year) {
    return e.dated && e.start_year <= year && year <= e.end_year;
  }

  /** Documented episodes covering `year` for one artist, after filters. With mostSpecific, keep only
   * the narrowest-span episode(s) (e.g. a 1305 Padua commission over a 1301-1337 Florence home base),
   * so an artist is not double-counted in two cities. */
  function documentedAt(eps, year, f, places) {
    let act = eps.filter((e) => covers(e, year) && episodePasses(e, f, places));
    if (f.mostSpecific && act.length > 1) {
      const nonLife = act.filter((e) => e.event_type !== "birth" && e.event_type !== "death");
      const pool = nonLife.length ? nonLife : act;
      const certain = pool.filter((e) => !isUncertain(e));
      const pool2 = certain.length ? certain : pool;
      const min = Math.min(...pool2.map((e) => e.end_year - e.start_year));
      act = pool2.filter((e) => e.end_year - e.start_year === min);
      const seen = new Set();
      act = act.filter((e) => (seen.has(e.place_id) ? false : seen.add(e.place_id)));
    }
    return act;
  }

  /** Years in which the artist can be placed at all: birth..death (Wikidata), falling back to the
   * first/last dated episode when a date is unknown. */
  function lifeBounds(a, eps) {
    const dated = eps.filter((e) => e.dated);
    const lo = a.birth.year ?? (dated.length ? Math.min(...dated.map((e) => e.start_year)) : null);
    const hi = a.death.year ?? (dated.length ? Math.max(...dated.map((e) => e.end_year)) : null);
    return [lo, hi];
  }

  /** Where an artist is placed in `year`.
   *  - documented: one or more episodes cover the year.
   *  - presumed (only with f.carryForward): no episode covers the year, so the artist is kept at the
   *    place of the most recent earlier episode - except that after a temporary visit or journey the
   *    artist is presumed back at the most recent non-temporary location. Births anchor the years
   *    before the first documented place; deaths never anchor; nothing is shown outside birth..death.
   *  Returns null when the artist cannot be placed. */
  function positionAt(ix, aid, year, f) {
    const a = ix.artistMap.get(aid), eps = ix.byArtist.get(aid) || [];
    const doc = documentedAt(eps, year, f, ix.places);
    if (doc.length) return { artist_id: aid, presumed: false, items: doc.map((e) => ({ place_id: e.place_id, episodes: [e] })) };
    if (!f.carryForward) return null;
    // automatic-tier artists known only by birth and death are never carried across their whole life
    if (a.tier === "automatic" && !a.has_dated_activity) return null;
    const [lo, hi] = lifeBounds(a, eps);
    if (lo == null || hi == null || year < lo || year > hi) return null;
    const eligible = eps.filter((e) => e.dated && e.event_type !== "death" && episodePasses(e, f, ix.places));
    const prior = eligible.filter((e) => e.end_year < year).sort((p, q) => q.end_year - p.end_year || q.start_year - p.start_year);
    if (!prior.length) return null;
    const last = prior[0];
    let anchor = last;
    if (isTemporary(last)) {
      const base = prior.find((e) => !isTemporary(e));
      if (base) anchor = base;
    }
    const next = eligible.filter((e) => e.start_year > year).sort((p, q) => p.start_year - q.start_year)[0] || null;
    return { artist_id: aid, presumed: true, items: [{ place_id: anchor.place_id, episodes: [anchor] }], last, anchor, next };
  }

  /** All artist positions in `year` (one entry per artist; an artist may span several places only
   * when mostSpecific is off and documented episodes overlap). */
  function activePositions(ix, year, f) {
    const out = [];
    for (const aid of ix.byArtist.keys()) {
      if (!artistPasses(ix.artistMap.get(aid), f)) continue;
      const p = positionAt(ix, aid, year, f);
      if (p) out.push(p);
    }
    return out;
  }

  /** place -> artist -> {position, episodes} */
  function groupByPlace(positions) {
    const m = new Map();
    for (const p of positions) {
      for (const it of p.items) {
        if (!m.has(it.place_id)) m.set(it.place_id, new Map());
        m.get(it.place_id).set(p.artist_id, { position: p, episodes: it.episodes });
      }
    }
    return m;
  }

  /** Per-artist list of yearly positions over [from, to], cached per filter object. */
  const _yearCache = new WeakMap();
  function yearlyPositions(ix, f, from, to) {
    const key = `${from}-${to}`;
    let byF = _yearCache.get(f);
    if (!byF) { byF = new Map(); _yearCache.set(f, byF); }
    if (byF.has(key)) return byF.get(key);
    const res = new Map(); // aid -> Map(year -> position)
    for (const aid of ix.byArtist.keys()) {
      const a = ix.artistMap.get(aid);
      if (!artistPasses(a, f)) continue;
      const eps = ix.byArtist.get(aid);
      let [lo, hi] = lifeBounds(a, eps);
      if (!f.carryForward) {
        const d = eps.filter((e) => e.dated);
        if (!d.length) continue;
        lo = Math.min(...d.map((e) => e.start_year)); hi = Math.max(...d.map((e) => e.end_year));
      }
      if (lo == null || hi == null) continue;
      const ys = new Map();
      for (let y = Math.max(from, lo); y <= Math.min(to, hi); y++) {
        const p = positionAt(ix, aid, y, f);
        if (p) ys.set(y, p);
      }
      res.set(aid, ys);
    }
    byF.set(key, res);
    return res;
  }

  /** Artists placed (documented or presumed) in each year: the denominator for normalisation and the coverage strip. */
  function documentedArtistsPerYear(ix, f, from, to) {
    const counts = new Int32Array(to - from + 1);
    for (const ys of yearlyPositions(ix, f, from, to).values()) for (const y of ys.keys()) counts[y - from]++;
    return counts;
  }

  /** place x bucket matrix of distinct artists placed there in the bucket (births/deaths excluded;
   *  presumed years included only when f.carryForward is on). */
  function centresMatrix(ix, f, from, to, step) {
    const nb = Math.ceil((to - from + 1) / step);
    const cells = new Map();
    const totals = Array.from({ length: nb }, () => new Set());
    for (const [aid, ys] of yearlyPositions(ix, f, from, to)) {
      for (const [y, p] of ys) {
        const b = Math.floor((y - from) / step);
        for (const it of p.items) {
          if (it.episodes.every((e) => e.event_type === "birth" || e.event_type === "death") && !p.presumed) continue;
          if (!cells.has(it.place_id)) cells.set(it.place_id, Array.from({ length: nb }, () => new Set()));
          cells.get(it.place_id)[b].add(aid); totals[b].add(aid);
        }
      }
    }
    return { nb, cells, totals };
  }

  /** Every change of place in the artists' year-by-year positions (same rules as the map, so the
   *  filters, "most specific" and "presume last known location" all apply). A move is kept only when
   *  it certainly happened inside [from, to]: the last year at the old place and the first year at the
   *  new one must both fall in the range. With presumed positions on, most moves are dated to a single
   *  year; without them (or for automatic-tier artists known only by birth and death) a move can only
   *  be dated to the gap between two documented years, and is flagged as `spanned`. */
  function movements(ix, f, from, to) {
    const moves = [];
    for (const [aid, ys] of yearlyPositions(ix, f, 1000, 1799)) {
      let prevSet = null, prevPlace = null, prevYear = null;
      for (const [y, p] of ys) { // insertion order = ascending years
        const places = p.items.map((it) => it.place_id);
        if (prevSet && !places.some((pl) => prevSet.has(pl))) {
          if (prevYear >= from && y <= to) {
            moves.push({ artist_id: aid, from: prevPlace, to: places[0], left: prevYear, arrived: y,
              spanned: y - prevYear > 1, presumed: p.presumed, journey: !p.presumed && p.items[0].episodes.some((e) => e.event_type === "journey" || e.event_type === "temporary_visit") });
          }
        }
        if (!prevSet || !places.some((pl) => prevSet.has(pl))) prevPlace = places[0];
        prevSet = new Set(places); prevYear = y;
      }
    }
    return moves;
  }

  /** Aggregate moves into place-to-place vectors and a per-place balance of arrivals and departures.
   *  balance = (in - out) / (in + out + damp): +1 pure destination ("pressure point"), -1 pure origin;
   *  `damp` pulls places with only a handful of moves towards neutral. */
  function flowSummary(moves, damp) {
    const edges = new Map(), nodes = new Map();
    const node = (pid) => { if (!nodes.has(pid)) nodes.set(pid, { place_id: pid, in: 0, out: 0, inArtists: new Set(), outArtists: new Set() }); return nodes.get(pid); };
    for (const m of moves) {
      const k = m.from + ">" + m.to;
      if (!edges.has(k)) edges.set(k, { from: m.from, to: m.to, moves: [], artists: new Set() });
      const e = edges.get(k); e.moves.push(m); e.artists.add(m.artist_id);
      const a = node(m.from), b = node(m.to);
      a.out++; a.outArtists.add(m.artist_id); b.in++; b.inArtists.add(m.artist_id);
    }
    for (const n of nodes.values()) n.balance = (n.in - n.out) / (n.in + n.out + damp);
    return { edges: [...edges.values()].sort((p, q) => q.moves.length - p.moves.length), nodes };
  }

  /** Artists with an episode in `placeId` overlapping [y0, y1]. */
  function presentInPlace(ix, placeId, y0, y1, f) {
    const rows = [];
    for (const [aid, eps] of ix.byArtist) {
      const a = ix.artistMap.get(aid);
      if (f && !artistPasses(a, f)) continue;
      const hits = eps.filter((e) => e.place_id === placeId && e.dated && e.start_year <= y1 && e.end_year >= y0 && (!f || episodePasses(e, f, ix.places)));
      if (hits.length) rows.push({ artist: a, episodes: hits });
    }
    return rows.sort((p, q) => Math.min(...p.episodes.map((e) => e.start_year)) - Math.min(...q.episodes.map((e) => e.start_year)));
  }

  /** Chronological trajectory: dated, non-uncertain episodes ordered by start; consecutive same-place merged. */
  function trajectory(ix, aid, opts) {
    const eps = (ix.byArtist.get(aid) || []).filter((e) => e.dated && (opts.includeUncertain || !isUncertain(e)));
    eps.sort((a, b) => a.start_year - b.start_year || a.end_year - b.end_year);
    const stops = [];
    for (const e of eps) {
      const last = stops[stops.length - 1];
      if (last && last.place_id === e.place_id) { last.episodes.push(e); last.end = Math.max(last.end, e.end_year); continue; }
      stops.push({ place_id: e.place_id, start: e.start_year, end: e.end_year, episodes: [e] });
    }
    const legs = [];
    for (let i = 1; i < stops.length; i++) {
      const to = stops[i];
      const documented = to.episodes.some((e) => e.event_type === "journey");
      const overlapping = stops[i - 1].end >= to.start; // sequence not strictly established
      legs.push({ from: stops[i - 1], to, kind: documented ? "journey" : "transition", uncertainOrder: overlapping });
    }
    return { stops, legs };
  }

  global.AtlasModel = {
    EVENT_LABELS, EVENT_CLASS, CLASS_INFO, CONF_LABELS, CONF_RANK, DISCIPLINES, DEFAULT_FILTERS, CATEGORY_LABELS, CATEGORY_SHORT,
    fmtRange, isApprox, isUncertain, isTemporary, periodOf, index, artistPasses, episodePasses, covers,
    documentedAt, positionAt, activePositions, groupByPlace, yearlyPositions, lifeBounds, documentedArtistsPerYear, centresMatrix, presentInPlace, trajectory, movements, flowSummary,
  };
})(typeof window !== "undefined" ? window : globalThis);
