/* Atlas of Artistic Journeys - interface (React 18 + htm, Leaflet). No build step required. */
(function () {
  "use strict";
  const { useState, useEffect, useMemo, useRef, useCallback } = React;
  const html = htm.bind(React.createElement);
  const M = window.AtlasModel;
  const Y0 = 1000, Y1 = 1799;

  const css = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const classColor = (cls) => css((M.CLASS_INFO.find((c) => c[0] === cls) || [, , "--ev-life"])[2]);
  const DISC_VAR = { painter: "--ev-work", sculptor: "--ev-residence", architect: "--ev-travel", engraver: "--ev-training", goldsmith: "--ev-exile", illuminator: "--ev-uncertain", mosaicist: "--ev-uncertain" };
  const CONF_VAR = { confirmed: "--ev-residence", well_documented: "--ev-residence", approximate: "--ev-travel", disputed: "--ev-uncertain", inferred: "--ev-uncertain", unknown: "--ev-uncertain" };
  const PERIOD_VAR = ["--ev-uncertain", "--ev-training", "--ev-work", "--ev-residence", "--ev-travel", "--ev-exile"];

  function markerColor(a, e, colorBy) {
    if (colorBy === "category") return css(a.category === "A" ? "--cat-a" : a.category === "B" ? "--cat-b" : "--ev-life");
    if (colorBy === "event") return classColor(M.EVENT_CLASS[e.event_type]);
    if (colorBy === "discipline") return css(DISC_VAR[a.disciplines[0]] || "--ev-life");
    return css(CONF_VAR[e.confidence]);
  }

  /* ---------------- URL hash state ---------------- */
  function readHash() {
    const p = new URLSearchParams(location.hash.slice(1));
    return { year: p.get("year") ? clamp(+p.get("year"), Y0, Y1) : 1500, artist: p.get("artist") || null, place: p.get("place") || null, view: p.get("view") || "map",
      flow: [p.get("from") ? clamp(+p.get("from"), Y0, Y1) : 1450, p.get("to") ? clamp(+p.get("to"), Y0, Y1) : 1550] };
  }
  function writeHash(s) {
    const p = new URLSearchParams();
    p.set("view", s.view); p.set("year", s.year);
    if (s.artist) p.set("artist", s.artist);
    if (s.place) p.set("place", s.place);
    if (s.view === "flows") { p.set("from", s.flow[0]); p.set("to", s.flow[1]); }
    history.replaceState(null, "", "#" + p.toString());
  }

  /* ---------------- App ---------------- */
  function App() {
    const [ix, setIx] = useState(null);
    const [err, setErr] = useState(null);
    const init = useMemo(readHash, []);
    const [view, setView] = useState(init.view);
    const [year, setYear] = useState(init.year);
    const [artistId, setArtistId] = useState(init.artist);
    const [placeId, setPlaceId] = useState(init.place);
    const [filters, setFilters] = useState(M.DEFAULT_FILTERS);
    const [opts, setOpts] = useState({ layer: "artists", colorBy: "category", normalise: false, trajectory: true, others: true, window: 25 });
    const [playing, setPlaying] = useState(false);
    const [speed, setSpeed] = useState(5);
    const [flowRange, setFlowRange] = useState(init.flow);

    useEffect(() => {
      fetch("data/atlas.json", { cache: "no-cache" }).then((r) => r.json()).then((d) => setIx(M.index(d))).catch((e) => setErr(String(e)));
    }, []);
    useEffect(() => writeHash({ view, year, artist: artistId, place: placeId, flow: flowRange }), [view, year, artistId, placeId, flowRange]);
    useEffect(() => {
      if (!playing) return;
      const t = setInterval(() => setYear((y) => { if (y >= Y1) { setPlaying(false); return Y1; } return Math.min(Y1, y + speed); }), 280);
      return () => clearInterval(t);
    }, [playing, speed]);

    // opening an artist anywhere moves the map to their birth year (or first dated episode), so the
    // trajectory is shown against contemporaries rather than whatever year the map was left at
    const openArtist = useCallback((id) => {
      const start = M.lifeBounds(ix.artistMap.get(id), ix.byArtist.get(id) || [])[0];
      if (start != null) { setPlaying(false); setYear(clamp(start, Y0, Y1)); }
      setArtistId(id); setPlaceId(null); setView("map");
    }, [ix]);
    const openPlace = useCallback((id) => { setPlaceId(id); setArtistId(null); setView("map"); }, []);

    if (err) return html`<div className="loading">Could not load data/atlas.json: ${err}. Serve the web/ folder over HTTP (see README).</div>`;
    if (!ix) return html`<div className="loading">Loading the atlas…</div>`;

    const panel = view === "map" && (artistId || placeId);
    const ctx = { ix, year, setYear, filters, setFilters, opts, setOpts, artistId, setArtistId, placeId, setPlaceId, openArtist, openPlace, playing, setPlaying, speed, setSpeed, setView, flowRange, setFlowRange };
    return html`<div className="app">
      <header className="top">
        <h1>Atlas of Artistic Journeys<span>Italian artists on the move, 1000–1799</span></h1>
        <nav className="tabs">
          ${[["map", "Map"], ["flows", "Flows"], ["centres", "Artistic centres"], ["mobility", "Mobility"], ["data", "Data & method"]].map(([k, l]) =>
            html`<button key=${k} className=${view === k ? "on" : ""} onClick=${() => setView(k)}>${l}</button>`)}
        </nav>
        <div className="spacer"></div>
        <${Search} ix=${ix} onPick=${openArtist} />
      </header>
      ${view === "map" && html`<div className=${"body" + (panel ? " with-panel" : "")}>
        <${Filters} ...${ctx} />
        <main className="stage"><${MapView} ...${ctx} /><${TimeBar} ...${ctx} /></main>
        ${artistId && html`<${ArtistPanel} ...${ctx} />`}
        ${!artistId && placeId && html`<${PlacePanel} ...${ctx} />`}
      </div>`}
      ${view === "flows" && html`<div className="body"><${Filters} ...${ctx} compact=${true} /><${FlowsPage} ...${ctx} /></div>`}
      ${view === "centres" && html`<div className="body"><${Filters} ...${ctx} compact=${true} /><${CentresPage} ...${ctx} /></div>`}
      ${view === "mobility" && html`<div className="body"><${Filters} ...${ctx} compact=${true} /><${MobilityPage} ...${ctx} /></div>`}
      ${view === "data" && html`<${DataPage} ...${ctx} />`}
    </div>`;
  }

  /* ---------------- Search ---------------- */
  function Search({ ix, onPick }) {
    const [q, setQ] = useState("");
    const [hl, setHl] = useState(0);
    const norm = (s) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
    const res = useMemo(() => {
      if (!q.trim()) return [];
      const n = norm(q);
      return ix.artists.filter((a) => norm(a.name).includes(n) || a.aliases.some((x) => norm(x).includes(n))).slice(0, 12);
    }, [q, ix]);
    const pick = (a) => { onPick(a.id); setQ(""); };
    return html`<div className="search">
      <input placeholder="Search artists (name or variant)…" value=${q} onChange=${(e) => { setQ(e.target.value); setHl(0); }}
        onKeyDown=${(e) => {
          if (e.key === "ArrowDown") setHl((h) => Math.min(h + 1, res.length - 1));
          else if (e.key === "ArrowUp") setHl((h) => Math.max(h - 1, 0));
          else if (e.key === "Enter" && res[hl]) pick(res[hl]);
          else if (e.key === "Escape") setQ("");
        }} aria-label="Search artists" />
      ${res.length > 0 && html`<ul>${res.map((a, i) => html`<li key=${a.id} className=${i === hl ? "hl" : ""} onMouseDown=${() => pick(a)}>
        ${a.name} <span className="muted small">${a.birth.display} – ${a.death.display}</span></li>`)}</ul>`}
    </div>`;
  }

  /* ---------------- Filters ---------------- */
  function Filters({ ix, filters, setFilters, opts, setOpts, compact }) {
    const f = filters;
    const set = (k, v) => setFilters({ ...f, [k]: v });
    const toggle = (k, v) => set(k, f[k].includes(v) ? f[k].filter((x) => x !== v) : [...f[k], v]);
    const o = (k, v) => setOpts({ ...opts, [k]: v });
    return html`<aside className="filters">
      ${!compact && html`<h3>Map layer</h3>
        <div className="chips">
          <button className=${"chip" + (opts.layer === "artists" ? " on" : "")} onClick=${() => o("layer", "artists")}>Artists</button>
          <button className=${"chip" + (opts.layer === "density" ? " on" : "")} onClick=${() => o("layer", "density")}>City density</button>
        </div>
        ${opts.layer === "artists" ? html`<label className="row small" style=${{ marginTop: 8 }}>Colour by
          <select className="full" value=${opts.colorBy} onChange=${(e) => o("colorBy", e.target.value)}>
            <option value="category">Inclusion category</option><option value="event">Episode type</option>
            <option value="discipline">Main discipline</option><option value="confidence">Confidence</option>
          </select></label>` : html`<label className="row small"><input type="checkbox" checked=${opts.normalise} onChange=${(e) => o("normalise", e.target.checked)} />
          Normalise (share of artists documented that year)</label>`}
        <label className="row small"><input type="checkbox" checked=${f.mostSpecific} onChange=${(e) => set("mostSpecific", e.target.checked)} />
          One location per artist (most specific episode)</label>`}

      <h3>Inclusion category</h3>
      <div className="chips">
        <button className=${"chip" + (f.categories.includes("A") ? " on" : "")} onClick=${() => toggle("categories", "A")}><span className="sw" style=${{ background: "var(--cat-a)" }}></span>A · Born in Italy</button>
        <button className=${"chip" + (f.categories.includes("B") ? " on" : "")} onClick=${() => toggle("categories", "B")}><span className="sw" style=${{ background: "var(--cat-b)", borderRadius: 2 }}></span>B · Foreign-born, active in Italy</button>
        <button className=${"chip" + (f.categories.includes("U") ? " on" : "")} onClick=${() => toggle("categories", "U")}><span className="sw" style=${{ background: "var(--ev-life)" }}></span>Birthplace unknown</button>
      </div>
      <h3>Research tier</h3>
      <div className="chips">
        <button className=${"chip" + (f.tiers.includes("reviewed") ? " on" : "")} onClick=${() => toggle("tiers", "reviewed")} title="Hand-curated: every location quoted from a source and reviewed">Reviewed (${ix.artists.filter((a) => a.tier === "reviewed").length})</button>
        <button className=${"chip" + (f.tiers.includes("extracted") ? " on" : "")} onClick=${() => toggle("tiers", "extracted")} title="Episodes extracted from Wikipedia (English and Italian) and the Treccani Dizionario Biografico; every quote is checked word for word against the source, but the readings are not individually reviewed">Text-extracted · unreviewed (${ix.artists.filter((a) => a.tier === "extracted").length})</button>
        <button className=${"chip" + (f.tiers.includes("automatic") ? " on" : "")} onClick=${() => toggle("tiers", "automatic")} title="Built automatically from Wikidata birth, death and work-location statements; not reviewed">Automatic · unreviewed (${ix.artists.filter((a) => a.tier === "automatic").length})</button>
      </div>
      <h3>Historical period (artist)</h3>
      <div className="chips">${ix.meta.periods.map((p) => html`<button key=${p.id} className=${"chip" + (f.periods.includes(p.id) ? " on" : "")} onClick=${() => toggle("periods", p.id)}>${p.label}</button>`)}</div>
      <h3>Discipline</h3>
      <div className="chips">${M.DISCIPLINES.map((d) => html`<button key=${d} className=${"chip" + (f.disciplines.includes(d) ? " on" : "")} onClick=${() => toggle("disciplines", d)}>${d}</button>`)}</div>
      <h3>Episode type</h3>
      <div className="chips">${M.CLASS_INFO.map(([k, l, v]) => html`<button key=${k} className=${"chip" + (f.classes.includes(k) ? " on" : "")} onClick=${() => toggle("classes", k)}><span className="sw" style=${{ background: `var(${v})` }}></span>${l}</button>`)}</div>
      <h3>Evidence</h3>
      <label className="row small" title="Between two documented episodes, keep the artist at the last documented location (after a temporary visit: the last residence). Presumed positions are drawn faded.">
        <input type="checkbox" checked=${f.carryForward} onChange=${(e) => set("carryForward", e.target.checked)} /><b>Presume last known location</b></label>
      <label className="row small"><input type="checkbox" checked=${f.includeTemporary} onChange=${(e) => set("includeTemporary", e.target.checked)} />Include temporary visits & journeys</label>
      <label className="row small"><input type="checkbox" checked=${f.includeApproximate} onChange=${(e) => set("includeApproximate", e.target.checked)} />Include approximate dates</label>
      <label className="row small"><input type="checkbox" checked=${f.includeUncertain} onChange=${(e) => set("includeUncertain", e.target.checked)} />Include disputed / inferred episodes</label>
      <label className="row small"><input type="checkbox" checked=${f.includeLifeEvents} onChange=${(e) => set("includeLifeEvents", e.target.checked)} />Include births & deaths</label>
      <h3>Where</h3>
      <select className="full" value=${f.locationCountry} onChange=${(e) => set("locationCountry", e.target.value)}>
        <option value="">Episode location: any country</option>${ix.countries.map((c) => html`<option key=${c} value=${c}>${c} (modern)</option>`)}
      </select>
      <h3>Artist origin</h3>
      <select className="full" value=${f.birthCountry} onChange=${(e) => set("birthCountry", e.target.value)}>
        <option value="">Born in: any modern country</option>${ix.birthCountries.map((c) => html`<option key=${c} value=${c}>${c}</option>`)}
      </select>
      <select className="full" style=${{ marginTop: 6 }} value=${f.birthTerritory} onChange=${(e) => set("birthTerritory", e.target.value)}>
        <option value="">Born in: any historical territory</option>${ix.birthTerritories.map((c) => html`<option key=${c} value=${c}>${c}</option>`)}
      </select>
      <select className="full" style=${{ marginTop: 6 }} value=${f.gender} onChange=${(e) => set("gender", e.target.value)}>
        <option value="">Any gender</option><option value="female">Women artists</option><option value="male">Men</option>
      </select>
      <button className="reset" onClick=${() => setFilters(M.DEFAULT_FILTERS)}>Reset filters</button>
    </aside>`;
  }

  /* ---------------- Time bar ---------------- */
  function TimeBar({ ix, year, setYear, playing, setPlaying, speed, setSpeed, filters }) {
    const coverage = useMemo(() => M.documentedArtistsPerYear(ix, filters, Y0, Y1), [ix, filters]);
    const max = Math.max(1, ...coverage);
    const path = useMemo(() => {
      let d = "M0,8";
      for (let i = 0; i < coverage.length; i += 3) d += ` L${(i / (coverage.length - 1)) * 1000},${8 - (coverage[i] / max) * 8}`;
      return d + " L1000,8 Z";
    }, [coverage, max]);
    const step = (d) => setYear((y) => clamp(y + d, Y0, Y1));
    return html`<div className="timebar">
      <div className="controls">
        <button className="tb" onClick=${() => step(-100)} title="Back one century">−100</button>
        <button className="tb" onClick=${() => step(-10)} title="Back one decade">−10</button>
        <button className="tb" onClick=${() => step(-1)} title="Back one year">−1</button>
        <button className="tb play" onClick=${() => { if (year >= Y1) setYear(Y0); setPlaying(!playing); }}>${playing ? "❚❚ Pause" : "▶ Play"}</button>
        <button className="tb" onClick=${() => step(1)} title="Forward one year">+1</button>
        <button className="tb" onClick=${() => step(10)} title="Forward one decade">+10</button>
        <button className="tb" onClick=${() => step(100)} title="Forward one century">+100</button>
        <input type="number" min=${Y0} max=${Y1} value=${year} onChange=${(e) => setYear(clamp(+e.target.value || Y0, Y0, Y1))} aria-label="Year" />
        <label className="small muted">Speed
          <select value=${speed} onChange=${(e) => setSpeed(+e.target.value)} style=${{ marginLeft: 4 }}>
            <option value="1">1 yr/step</option><option value="2">2 yr/step</option><option value="5">5 yr/step</option><option value="10">10 yr/step</option><option value="25">25 yr/step</option>
          </select></label>
        <span className="spacer"></span>
        <select onChange=${(e) => e.target.value && setYear(+e.target.value)} value="">
          <option value="">Jump to period…</option>
          ${ix.meta.periods.map((p) => html`<option key=${p.id} value=${p.start}>${p.label} (${p.start}–${p.end})</option>`)}
        </select>
      </div>
      <div className="slider">
        <div className="bands">${ix.meta.periods.map((p, i) => html`<div key=${p.id} title=${p.label} onClick=${() => setYear(p.start)}
          style=${{ flex: p.end - p.start, background: `color-mix(in srgb, var(${PERIOD_VAR[i]}) 30%, transparent)` }}></div>`)}</div>
        <svg className="spark" viewBox="0 0 1000 8" preserveAspectRatio="none"><path d=${path} fill="var(--accent)" opacity="0.55"><title>Artists placed on the map per year (documented, plus presumed when that option is on)</title></path></svg>
        <input type="range" min=${Y0} max=${Y1} value=${year} onChange=${(e) => setYear(+e.target.value)} aria-label="Year slider" />
        <div className="ticks">${[1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700, 1799].map((t) => html`<span key=${t} style=${{ left: ((t - Y0) / (Y1 - Y0)) * 100 + "%" }}>${t}</span>`)}</div>
      </div>
    </div>`;
  }

  /* ---------------- Map ---------------- */
  function useScheme() {
    const [scheme, setScheme] = useState(matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    useEffect(() => {
      const mq = matchMedia("(prefers-color-scheme: dark)"), h = (e) => setScheme(e.matches ? "dark" : "light");
      mq.addEventListener("change", h); return () => mq.removeEventListener("change", h);
    }, []);
    return scheme;
  }
  function useBasemap(mapRef, scheme) {
    const tiles = useRef(null);
    useEffect(() => {
      const map = mapRef.current;
      if (tiles.current) map.removeLayer(tiles.current);
      // Esri canvas basemaps: muted, label-light, no API key required (attribution below).
      const svc = scheme === "dark" ? "Dark_Gray_Base" : "Light_Gray_Base";
      tiles.current = L.tileLayer(`https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_${svc}/MapServer/tile/{z}/{y}/{x}`, {
        maxZoom: 16,
        attribution: 'Basemap &copy; Esri, HERE, Garmin, &copy; OpenStreetMap contributors · modern coordinates, no historical borders',
      }).addTo(map);
      tiles.current.bringToBack();
    }, [scheme]);
  }
  function arc(map, a, b, bend) {
    const p1 = map.project(a, 6), p2 = map.project(b, 6);
    const mx = (p1.x + p2.x) / 2, my = (p1.y + p2.y) / 2, dx = p2.x - p1.x, dy = p2.y - p1.y;
    const cx = mx - dy * bend, cy = my + dx * bend;
    const pts = [];
    for (let t = 0; t <= 1.0001; t += 0.05) {
      const x = (1 - t) * (1 - t) * p1.x + 2 * (1 - t) * t * cx + t * t * p2.x;
      const y = (1 - t) * (1 - t) * p1.y + 2 * (1 - t) * t * cy + t * t * p2.y;
      pts.push(map.unproject(L.point(x, y), 6));
    }
    return pts;
  }

  function MapView(props) {
    const { ix, year, filters, opts, artistId, placeId, openArtist, openPlace } = props;
    // (top-centres card is hidden while a side panel is open to keep the map readable)
    const el = useRef(null), mapRef = useRef(null), layers = useRef({}), [zoom, setZoom] = useState(5);
    const active = useMemo(() => M.activePositions(ix, year, filters), [ix, year, filters]);
    const grouped = useMemo(() => M.groupByPlace(active), [active]);
    const totalArtists = active.length;
    const presumedCount = useMemo(() => active.filter((p) => p.presumed).length, [active]);
    const traj = useMemo(() => (artistId ? M.trajectory(ix, artistId, { includeUncertain: filters.includeUncertain }) : null), [ix, artistId, filters.includeUncertain]);
    const scheme = useScheme();

    useEffect(() => {
      const map = L.map(el.current, { zoomControl: false, worldCopyJump: true, minZoom: 2, maxZoom: 11 }).setView([45.2, 11.5], 5);
      L.control.zoom({ position: "bottomright" }).addTo(map);
      mapRef.current = map;
      layers.current = { places: L.layerGroup().addTo(map), traj: L.layerGroup().addTo(map) };
      map.on("zoomend", () => setZoom(map.getZoom()));
      setTimeout(() => map.invalidateSize(), 50);
      return () => map.remove();
    }, []);
    useEffect(() => { const m = mapRef.current; if (m) setTimeout(() => m.invalidateSize(), 60); }, [artistId, placeId]);
    useBasemap(mapRef, scheme);

    // fit to artist trajectory when an artist is opened
    useEffect(() => {
      if (!traj || !traj.stops.length) return;
      const ll = traj.stops.map((s) => [ix.places[s.place_id].lat, ix.places[s.place_id].lon]);
      // wait for the side panel to open and the container to resize before fitting
      const t = setTimeout(() => {
        const m = mapRef.current;
        m.invalidateSize();
        if (ll.length === 1) m.setView(ll[0], 7);
        else m.fitBounds(L.latLngBounds(ll).pad(0.25), { maxZoom: 7 });
      }, 120);
      return () => clearTimeout(t);
    }, [artistId]);
    useEffect(() => {
      if (placeId && ix.places[placeId]) { const p = ix.places[placeId]; mapRef.current.panTo([p.lat, p.lon]); }
    }, [placeId]);

    // draw places / artists / density
    useEffect(() => {
      const map = mapRef.current, lg = layers.current.places;
      lg.clearLayers();
      const showOthers = !artistId || opts.others;
      if (opts.layer === "density") {
        const denom = Math.max(1, totalArtists);
        const vals = [...grouped].map(([pid, byA]) => [pid, byA.size]);
        const maxV = Math.max(1, ...vals.map((v) => v[1]));
        for (const [pid, n] of vals) {
          const p = ix.places[pid];
          const v = opts.normalise ? n / denom : n;
          const r = 6 + 26 * Math.sqrt(n / maxV);
          L.circleMarker([p.lat, p.lon], { radius: r, color: css("--accent"), weight: 1, fillColor: css("--accent"), fillOpacity: 0.35 })
            .bindTooltip(`<b>${p.name}</b><br>${n} artist${n > 1 ? "s" : ""}${opts.normalise ? ` · ${(v * 100).toFixed(0)}% of ${denom} documented` : ""}`)
            .on("click", () => openPlace(pid)).addTo(lg);
          if (n >= 2 || zoom >= 6) L.marker([p.lat, p.lon], { icon: L.divIcon({ className: "clabel", html: `${p.name} · ${opts.normalise ? (v * 100).toFixed(0) + "%" : n}`, iconSize: null, iconAnchor: [-r - 2, 7] }), interactive: false }).addTo(lg);
        }
        return;
      }
      if (!showOthers) return;
      for (const [pid, byA] of grouped) {
        const p = ix.places[pid], n = byA.size, center = map.latLngToLayerPoint([p.lat, p.lon]);
        L.circleMarker([p.lat, p.lon], { radius: 3, color: css("--ink-3"), weight: 1, fillOpacity: 0.6 }).on("click", () => openPlace(pid)).addTo(lg);
        if (n > 14 && zoom < 8) {
          const size = 26 + Math.min(20, n);
          L.marker([p.lat, p.lon], { icon: L.divIcon({ className: "", html: `<div class="cmk" style="width:${size}px;height:${size}px">${n}</div>`, iconSize: [size, size] }) })
            .bindTooltip(`${p.name}: ${n} artists`).on("click", () => openPlace(pid)).addTo(lg);
        } else {
          const items = [...byA];
          const rad = n === 1 ? 0 : 9 + n * 2.2;
          items.forEach(([aid, { position, episodes: eps }], i) => {
            const a = ix.artistMap.get(aid), e = eps[0];
            const ang = (2 * Math.PI * i) / n - Math.PI / 2;
            const pt = L.point(center.x + rad * Math.cos(ang), center.y + rad * Math.sin(ang));
            const ll = map.layerPointToLatLng(pt);
            const col = markerColor(a, e, opts.colorBy);
            const cls = ["amk", a.category === "B" ? "b" : "", a.tier === "automatic" ? "auto" : "", position.presumed ? "presumed" : M.isUncertain(e) ? "unc" : M.isApprox(e) ? "approx" : "", aid === artistId ? "sel" : ""].join(" ");
            const mk = L.marker(ll, { icon: L.divIcon({ className: "", html: `<div class="${cls}" style="background:${col};color:${col}"></div>`, iconSize: [14, 14] }), riseOnHover: true, title: a.name });
            mk.bindPopup(() => popupFor(ix, a, eps, p, openArtist, openPlace, position, year), { maxWidth: 280 });
            mk.addTo(lg);
          });
        }
        if (n >= 2 || zoom >= 6) {
          const off = n === 1 ? 10 : 12 + n * 2.2;
          L.marker([p.lat, p.lon], { icon: L.divIcon({ className: "clabel", html: n > 1 ? `${p.name} (${n})` : p.name, iconSize: null, iconAnchor: [-off, 7] }), interactive: false }).addTo(lg);
        }
      }
    }, [grouped, opts, zoom, artistId, scheme]);

    // trajectory
    useEffect(() => {
      const map = mapRef.current, lg = layers.current.traj;
      lg.clearLayers();
      if (!traj || !opts.trajectory) return;
      const acc = css("--accent"), trav = css("--ev-travel");
      traj.legs.forEach((leg, i) => {
        const a = ix.places[leg.from.place_id], b = ix.places[leg.to.place_id];
        const pts = arc(map, [a.lat, a.lon], [b.lat, b.lon], 0.18);
        const journey = leg.kind === "journey";
        L.polyline(pts, { color: journey ? trav : acc, weight: journey ? 3 : 2.2, opacity: 0.85, dashArray: journey ? "2 6" : "7 6", lineCap: "round" })
          .bindTooltip(`${i + 1} → ${i + 2}: ${a.name} → ${b.name}<br>${journey ? "Documented journey — endpoints known, route not documented" : "Chronological transition between known locations — route unknown"}${leg.uncertainOrder ? "<br><i>Episodes overlap: sequence not strictly established</i>" : ""}`, { sticky: true })
          .addTo(lg);
      });
      traj.stops.forEach((s, i) => {
        const p = ix.places[s.place_id];
        const cur = s.episodes.some((e) => M.covers(e, year));
        L.marker([p.lat, p.lon], { icon: L.divIcon({ className: "", html: `<div class="tnum ${cur ? "cur" : ""}">${i + 1}</div>`, iconSize: [20, 20] }), zIndexOffset: 1000 })
          .bindTooltip(`${i + 1}. ${p.name} · ${s.start}${s.end !== s.start ? "–" + s.end : ""}`).on("click", () => props.setYear(s.start)).addTo(lg);
      });
    }, [traj, opts.trajectory, year, zoom]);

    const top = useMemo(() => [...grouped].map(([pid, byA]) => [pid, byA.size]).sort((a, b) => b[1] - a[1]).slice(0, 8), [grouped]);
    const topMax = top.length ? top[0][1] : 1;
    const a = artistId && ix.artistMap.get(artistId);
    return html`<div className="mapwrap">
      <div id="map" ref=${el}></div>
      <div className="overlay-card yearcard">
        <div className="yr">${year}</div>
        <div className="per">${M.periodOf(ix.meta, year)}</div>
        <div className="cnt">${totalArtists} artist${totalArtists === 1 ? "" : "s"} · ${grouped.size} place${grouped.size === 1 ? "" : "s"}${filters.carryForward ? html`<br />${totalArtists - presumedCount} documented this year · ${presumedCount} presumed` : " (documented only)"}</div>
        ${a && html`<div className="small" style=${{ marginTop: 6 }}>
          <label className="row"><input type="checkbox" checked=${opts.trajectory} onChange=${(e) => props.setOpts({ ...opts, trajectory: e.target.checked })} />${a.name}'s trajectory</label>
          <label className="row"><input type="checkbox" checked=${opts.others} onChange=${(e) => props.setOpts({ ...opts, others: e.target.checked })} />Show other artists</label></div>`}
      </div>
      ${top.length > 0 && !artistId && !placeId && html`<div className="overlay-card topcentres">
        <div className="small muted" style=${{ marginBottom: 4 }}>Largest concentrations in ${year}</div>
        ${top.map(([pid, n]) => html`<div key=${pid} className="r" onClick=${() => openPlace(pid)}><span>${ix.places[pid].name}</span><b>${n}</b>
          <div className="bar" style=${{ width: (n / topMax) * 100 + "%", gridColumn: "1 / 3" }}></div></div>`)}
        <div className="small muted" style=${{ marginTop: 6 }}>Counts of artists in this dataset, not historical populations.</div>
      </div>`}
      <${Legend} opts=${opts} hasTraj=${!!a} />
    </div>`;
  }

  /* ---------------- Flows page: all moves between two years ---------------- */
  const DAMP = 3; // balance damping: places with few moves are pulled towards neutral
  function hexRgb(h) { h = h.replace("#", ""); if (h.length === 3) h = h.split("").map((c) => c + c).join(""); return [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16)); }
  function mixHex(a, b, t) { const p = hexRgb(a), q = hexRgb(b); return "rgb(" + p.map((v, i) => Math.round(v + (q[i] - v) * t)).join(",") + ")"; }
  function balanceColor(b) {
    const mid = css("--flow-mid");
    return b >= 0 ? mixHex(mid, css("--flow-in"), Math.min(1, b)) : mixHex(mid, css("--flow-out"), Math.min(1, -b));
  }

  function FlowsPage(props) {
    const { ix, filters, flowRange, setFlowRange, openArtist } = props;
    const [from, to] = flowRange;
    const [draft, setDraft] = useState([from, to]);
    useEffect(() => setDraft([from, to]), [from, to]);
    const [minN, setMinN] = useState("auto");
    const [spanned, setSpanned] = useState(true);
    const [returns, setReturns] = useState(true);
    const [focus, setFocus] = useState(null);
    const el = useRef(null), mapRef = useRef(null), lg = useRef(null), [zoom, setZoom] = useState(5);
    const scheme = useScheme();

    const allMoves = useMemo(() => M.movements(ix, filters, from, to), [ix, filters, from, to]);
    const moves = useMemo(() => allMoves.filter((m) => (spanned || !m.spanned) && (returns || !m.presumed)), [allMoves, spanned, returns]);
    const sum = useMemo(() => M.flowSummary(moves, DAMP), [moves]);
    const threshold = useMemo(() => {
      if (minN !== "auto") return +minN;
      for (const t of [1, 2, 3, 4, 5, 8, 10, 15, 20]) if (sum.edges.filter((e) => e.moves.length >= t).length <= 250) return t;
      return 25;
    }, [sum, minN]);
    const shown = useMemo(() => sum.edges.filter((e) => e.moves.length >= threshold && (!focus || e.from === focus || e.to === focus)), [sum, threshold, focus]);
    const nArtists = useMemo(() => new Set(moves.map((m) => m.artist_id)).size, [moves]);
    // colour = net surplus (arrivals - departures), scaled to the largest surplus in this range;
    // the square root keeps mid-sized surpluses visible next to the dominant centre
    const maxNet = useMemo(() => Math.max(1, ...[...sum.nodes.values()].map((n) => Math.abs(n.in - n.out))), [sum]);
    const colorOf = (n) => { const d = n.in - n.out; return balanceColor(Math.sign(d) * Math.sqrt(Math.abs(d) / maxNet)); };

    useEffect(() => {
      const map = L.map(el.current, { zoomControl: false, worldCopyJump: true, minZoom: 2, maxZoom: 10, renderer: L.canvas({ padding: 0.3 }) }).setView([45.5, 11.5], 5);
      L.control.zoom({ position: "bottomright" }).addTo(map);
      mapRef.current = map; lg.current = L.layerGroup().addTo(map);
      map.on("zoomend", () => setZoom(map.getZoom()));
      setTimeout(() => map.invalidateSize(), 50);
      return () => map.remove();
    }, []);
    useBasemap(mapRef, scheme);

    useEffect(() => {
      const map = mapRef.current, g = lg.current;
      g.clearLayers();
      const maxN = Math.max(1, ...shown.map((e) => e.moves.length));
      const z = map.getZoom();
      // thinnest first so the busiest vectors sit on top
      [...shown].reverse().forEach((e) => {
        const a = ix.places[e.from], b = ix.places[e.to], n = e.moves.length;
        const c0 = colorOf(sum.nodes.get(e.from)), c1 = colorOf(sum.nodes.get(e.to));
        const w = 1.2 + 6 * Math.sqrt(n / maxN);
        const pts = arc(map, [a.lat, a.lon], [b.lat, b.lon], 0.16);
        const tip = flowTip(ix, e, from, to);
        // the colour runs from the origin's balance to the destination's, segment by segment
        for (let i = 0; i < pts.length - 1; i++) {
          L.polyline([pts[i], pts[i + 1]], { color: mixRgb(c0, c1, i / (pts.length - 2)), weight: w, opacity: 0.8, lineCap: "butt" })
            .bindTooltip(tip, { sticky: true }).on("click", () => setFocus(e.to)).addTo(g);
        }
        // arrowhead just before the destination
        const P = (ll) => map.project(ll, z), k = pts.length - 1;
        const tipP = P(pts[k - 1]), back = P(pts[k - 3]);
        const dx = tipP.x - back.x, dy = tipP.y - back.y, len = Math.hypot(dx, dy) || 1, ux = dx / len, uy = dy / len;
        const s = 4 + w * 1.1;
        const tri = [tipP, L.point(tipP.x - ux * s * 1.6 - uy * s, tipP.y - uy * s * 1.6 + ux * s), L.point(tipP.x - ux * s * 1.6 + uy * s, tipP.y - uy * s * 1.6 - ux * s)];
        L.polygon(tri.map((p) => map.unproject(p, z)), { color: c1, fillColor: c1, fillOpacity: 0.95, weight: 0, interactive: false }).addTo(g);
      });
      const nodes = [...sum.nodes.values()].filter((n) => !focus || n.place_id === focus || shown.some((e) => e.from === n.place_id || e.to === n.place_id));
      const maxV = Math.max(1, ...nodes.map((n) => n.in + n.out));
      const byVol = [...nodes].sort((p, q) => q.in + q.out - (p.in + p.out));
      const labelled = new Set(byVol.slice(0, zoom >= 7 ? 40 : zoom >= 6 ? 22 : 12).map((n) => n.place_id));
      byVol.reverse().forEach((n) => {
        const p = ix.places[n.place_id], r = 3 + 13 * Math.sqrt((n.in + n.out) / maxV);
        L.circleMarker([p.lat, p.lon], { radius: r, color: css("--panel"), weight: n.place_id === focus ? 3 : 1.5, fillColor: colorOf(n), fillOpacity: 0.95 })
          .bindTooltip(`<b>${p.name}</b><br>${n.in} arrival${n.in === 1 ? "" : "s"} · ${n.out} departure${n.out === 1 ? "" : "s"}<br>Net ${n.in - n.out > 0 ? "+" : ""}${n.in - n.out}`)
          .on("click", () => setFocus(focus === n.place_id ? null : n.place_id)).addTo(g);
        if (labelled.has(n.place_id) || n.place_id === focus)
          L.marker([p.lat, p.lon], { icon: L.divIcon({ className: "clabel", html: p.name, iconSize: null, iconAnchor: [-r - 3, 7] }), interactive: false }).addTo(g);
      });
    }, [shown, sum, zoom, scheme, focus, maxNet]);

    const nodeList = [...sum.nodes.values()].filter((n) => n.in + n.out >= 3);
    const sinks = [...nodeList].sort((p, q) => q.in - q.out - (p.in - p.out)).filter((n) => n.in > n.out).slice(0, 10);
    const sources = [...nodeList].sort((p, q) => p.in - p.out - (q.in - q.out)).filter((n) => n.out > n.in).slice(0, 10);
    const fn = focus && sum.nodes.get(focus);
    const apply = () => { let [a, b] = draft.map((v) => clamp(Math.round(+v || Y0), Y0, Y1)); if (a > b) [a, b] = [b, a]; setFlowRange([a, b]); };
    const nSpanned = allMoves.filter((m) => m.spanned).length, nReturns = allMoves.filter((m) => m.presumed).length;

    return html`<main className="stage flows">
      <div className="flowbar">
        <label>From <input type="number" min=${Y0} max=${Y1} value=${draft[0]} onChange=${(e) => setDraft([e.target.value, draft[1]])} onKeyDown=${(e) => e.key === "Enter" && apply()} onBlur=${apply} /></label>
        <label>to <input type="number" min=${Y0} max=${Y1} value=${draft[1]} onChange=${(e) => setDraft([draft[0], e.target.value])} onKeyDown=${(e) => e.key === "Enter" && apply()} onBlur=${apply} /></label>
        <span className="presets">${ix.meta.periods.map((p) => html`<button key=${p.id} className=${from === p.start && to === p.end ? "on" : ""} onClick=${() => setFlowRange([p.start, p.end])} title=${p.label}>${p.label.replace(/ &.*| \(.*/, "")}</button>`)}</span>
        <label>Min. moves per vector <select value=${minN} onChange=${(e) => setMinN(e.target.value)}>
          <option value="auto">auto (${threshold})</option>${[1, 2, 3, 5, 10, 20].map((v) => html`<option key=${v} value=${v}>${v}</option>`)}</select></label>
        <label title="Moves that can only be dated to the gap between two documented years, e.g. automatic-tier artists known only by birth and death places. Kept only when the whole gap lies inside the range."><input type="checkbox" checked=${spanned} onChange=${(e) => setSpanned(e.target.checked)} /> Moves dated only to a span (${nSpanned})</label>
        <label title="Returns to the last place of residence after a temporary visit or journey, as presumed by the map."><input type="checkbox" checked=${returns} onChange=${(e) => setReturns(e.target.checked)} /> Presumed returns from visits (${nReturns})</label>
      </div>
      <div className="flowmain">
        <div className="mapwrap"><div id="flowmap" ref=${el}></div>
          <div className="overlay-card yearcard">
            <div className="yr" style=${{ fontSize: 30 }}>${from}–${to}</div>
            <div className="cnt">${moves.length} move${moves.length === 1 ? "" : "s"} by ${nArtists} artist${nArtists === 1 ? "" : "s"} · ${sum.edges.length} routes<br />showing ${shown.length} route${shown.length === 1 ? "" : "s"} with ≥ ${threshold} move${threshold === 1 ? "" : "s"}${focus ? html`<br /><b>${ix.places[focus].name}</b> only · <a href="#" onClick=${(e) => { e.preventDefault(); setFocus(null); }}>show all</a>` : ""}</div>
          </div>
          <div className="overlay-card legend flowlegend">
            <div className="t">Net arrivals at each place</div>
            <div className="ramp"></div>
            <div className="ramp-l"><span>net departures</span><span>even</span><span>net arrivals</span></div>
            <div className="small muted">Arrivals minus departures, scaled to the largest surplus in this range (${maxNet}). Lines shade from origin to destination; width ∝ moves.</div>
          </div>
        </div>
        <aside className="flowside">
          ${fn ? html`<${FlowPlace} ix=${ix} n=${fn} moves=${moves} openArtist=${openArtist} setFocus=${setFocus} color=${colorOf(fn)} />` : html`
            <h3>Pressure points</h3>
            <p className="small muted">Places with the largest surplus of arrivals over departures, ${from}–${to} (at least 3 moves).</p>
            ${flowRows(ix, sinks, setFocus, colorOf)}
            <h3>Net origins</h3>
            <p className="small muted">Places that artists left more often than they arrived at.</p>
            ${flowRows(ix, sources, setFocus, colorOf)}
            <p className="small muted" style=${{ marginTop: 14 }}>A move is a change of place in the year-by-year positions shown on the Map tab, so the filters on the left apply, including "Presume last known location". It is counted only when it certainly happened within the range. Birthplaces count as origins. Moves record where artists are documented, not their routes, and counts reflect research coverage, not historical populations.</p>`}
        </aside>
      </div>
    </main>`;
  }

  function mixRgb(a, b, t) {
    const p = a.match(/\d+/g).map(Number), q = b.match(/\d+/g).map(Number);
    return "rgb(" + p.map((v, i) => Math.round(v + (q[i] - v) * t)).join(",") + ")";
  }
  function flowTip(ix, e, from, to) {
    const names = [...e.artists].map((id) => ix.artistMap.get(id).name);
    const yrs = e.moves.map((m) => m.arrived);
    return `<b>${ix.places[e.from].name} → ${ix.places[e.to].name}</b><br>${e.moves.length} move${e.moves.length === 1 ? "" : "s"} by ${names.length} artist${names.length === 1 ? "" : "s"}, arrivals ${Math.min(...yrs)}–${Math.max(...yrs)}<br><span class="muted">${names.slice(0, 8).join(", ")}${names.length > 8 ? ` and ${names.length - 8} more` : ""}</span>`;
  }
  function flowRows(ix, list, setFocus, colorOf) {
    if (!list.length) return html`<p className="small muted">None in this range.</p>`;
    return html`<table className="flowtable"><thead><tr><th></th><th>Place</th><th>In</th><th>Out</th><th>Net</th></tr></thead><tbody>
      ${list.map((n) => html`<tr key=${n.place_id} onClick=${() => setFocus(n.place_id)}>
        <td><span className="dot" style=${{ background: colorOf(n) }}></span></td><td>${ix.places[n.place_id].name}</td><td>${n.in}</td><td>${n.out}</td><td><b>${n.in - n.out > 0 ? "+" : ""}${n.in - n.out}</b></td></tr>`)}
    </tbody></table>`;
  }
  function FlowPlace({ ix, n, moves, openArtist, setFocus, color }) {
    const p = ix.places[n.place_id];
    const group = (dir) => {
      const m = new Map();
      for (const mv of moves) {
        if ((dir === "in" ? mv.to : mv.from) !== n.place_id) continue;
        const other = dir === "in" ? mv.from : mv.to;
        if (!m.has(other)) m.set(other, []);
        m.get(other).push(mv);
      }
      return [...m].sort((a, b) => b[1].length - a[1].length);
    };
    const list = (dir) => group(dir).map(([pid, mvs]) => html`<div key=${pid} className="flowgrp">
      <div><b>${dir === "in" ? "from" : "to"} ${ix.places[pid].name}</b> · ${mvs.length}</div>
      <div className="small">${mvs.map((mv, i) => html`<span key=${i}>${i ? ", " : ""}<a href="#" onClick=${(e) => { e.preventDefault(); openArtist(mv.artist_id); }}>${ix.artistMap.get(mv.artist_id).name}</a> <span className="muted">${mv.spanned ? `${mv.left}–${mv.arrived}` : mv.arrived}${mv.presumed ? " (return)" : ""}</span></span>`)}</div></div>`);
    return html`<div>
      <a href="#" className="small" onClick=${(e) => { e.preventDefault(); setFocus(null); }}>← all places</a>
      <h3 style=${{ marginTop: 6 }}>${p.name}</h3>
      <p className="small"><span className="dot" style=${{ background: color }}></span> ${n.in} arrivals · ${n.out} departures · net ${n.in - n.out > 0 ? "+" : ""}${n.in - n.out}</p>
      <h4>Arrivals</h4>${list("in")}
      <h4>Departures</h4>${list("out")}
    </div>`;
  }

  function popupFor(ix, a, eps, p, openArtist, openPlace, position, year) {
    const div = document.createElement("div");
    div.className = "pop";
    const ep = (e) => e ? `${ix.places[e.place_id].name} (${M.EVENT_LABELS[e.event_type].toLowerCase()}, ${M.fmtRange(e)})` : "";
    const lines = position && position.presumed
      ? `<div class="presumed-note"><b>Presumed location in ${year}</b> — no documented location this year.<br>Last documented: ${ep(position.last)}${position.anchor !== position.last ? `<br>Presumed back at the last residence after a temporary stay: ${ep(position.anchor)}` : ""}<br>Next documented: ${position.next ? ep(position.next) : "none before death"}</div>`
      : eps.map((e) => `<div><b>${M.EVENT_LABELS[e.event_type]}</b> · ${M.fmtRange(e)}<br><span class="conf ${e.confidence}">${M.CONF_LABELS[e.confidence]}</span> <span class="small muted">${e.duration_type === "long_term" ? "long-term" : e.duration_type === "temporary" ? "temporary" : e.duration_type === "point" ? "" : "duration unknown"}</span></div>`).join("");
    div.innerHTML = `<h5>${a.name}</h5><div class="small muted">${a.birth.display} – ${a.death.display} · ${a.disciplines.join(", ")} · ${M.CATEGORY_SHORT[a.category]}${a.tier === "automatic" ? " · <i>automatic tier, unreviewed</i>" : ""}</div>
      <div style="margin-top:6px">${p.name}</div>${lines}`;
    const b = document.createElement("button"); b.textContent = "Open profile & trajectory"; b.onclick = () => openArtist(a.id);
    const c = document.createElement("button"); c.textContent = `Who else was in ${p.name}?`; c.style.marginLeft = "6px"; c.onclick = () => openPlace(p.id);
    div.append(b, c);
    return div;
  }

  function Legend({ opts, hasTraj }) {
    const [open, setOpen] = useState(window.innerWidth > 1200);
    let items = [];
    if (opts.layer === "density") items = [];
    else if (opts.colorBy === "category") items = [["var(--cat-a)", "A · Born in Italy (circle)"], ["var(--cat-b)", "B · Foreign-born, active in Italy (diamond)"]];
    else if (opts.colorBy === "event") items = M.CLASS_INFO.map(([, l, v]) => [`var(${v})`, l]);
    else if (opts.colorBy === "discipline") items = [["var(--ev-work)", "Painter"], ["var(--ev-residence)", "Sculptor"], ["var(--ev-travel)", "Architect"], ["var(--ev-training)", "Engraver"], ["var(--ev-exile)", "Goldsmith"], ["var(--ev-uncertain)", "Illuminator / mosaicist"]];
    else items = [["var(--ev-residence)", "Confirmed / well documented"], ["var(--ev-travel)", "Approximate"], ["var(--ev-uncertain)", "Disputed / inferred"]];
    return html`<div className="overlay-card legend">
      <div className="t" style=${{ cursor: "pointer" }} onClick=${() => setOpen(!open)}>Legend ${open ? "▾" : "▸"}</div>
      ${open && html`<div>
        ${opts.layer === "density" ? html`<div className="li"><span className="dot" style=${{ background: "var(--accent)", opacity: 0.5, width: 16, height: 16 }}></span>Circle area ∝ artists documented in the city</div>`
        : html`${items.map(([c, l]) => html`<div className="li" key=${l}><span className="dot" style=${{ background: c }}></span>${l}</div>`)}
          <div className="t">Certainty</div>
          <div className="li"><span className="dot" style=${{ background: "var(--ink-2)" }}></span>Documented dates</div>
          <div className="li"><span className="dot" style=${{ background: "var(--ink-2)", opacity: 0.55 }}></span>Approximate / inferred dates</div>
          <div className="li"><span className="dot" style=${{ border: "2px dashed var(--ink-2)" }}></span>Disputed or inferred presence</div>
          <div className="li"><span className="dot" style=${{ background: "var(--ink-2)", opacity: 0.28, outline: "1px solid var(--ink-3)" }}></span>Presumed: last documented location carried forward</div>
          <div className="t">Research tier</div>
          <div className="li"><span className="dot" style=${{ background: "var(--ink-2)" }}></span>Reviewed or text-extracted (quoted sources)</div>
          <div className="li"><span className="dot" style=${{ background: "var(--ink-2)", width: 7, height: 7, margin: "0 1.5px" }}></span>Automatic (Wikidata, unreviewed)</div>`}
        ${hasTraj && html`<div className="t">Trajectory</div>
          <div className="li"><svg width="30" height="8"><line x1="0" y1="4" x2="30" y2="4" stroke="var(--accent)" stroke-width="2.2" stroke-dasharray="7 6"/></svg>Chronological transition (route unknown)</div>
          <div className="li"><svg width="30" height="8"><line x1="0" y1="4" x2="30" y2="4" stroke="var(--ev-travel)" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round"/></svg>Documented journey (route not documented)</div>`}
      </div>`}
    </div>`;
  }

  /* ---------------- Artist profile ---------------- */
  function Timeline({ ix, artist, eps, year, setYear, filters }) {
    const dated = eps.filter((e) => e.dated);
    const by = artist.birth.year ?? Math.min(...dated.map((e) => e.start_year));
    const dy = artist.death.year ?? Math.max(...dated.map((e) => e.end_year));
    const lo = Math.min(by, ...dated.map((e) => e.start_year)) - 2, hi = Math.max(dy, ...dated.map((e) => e.end_year)) + 2;
    // presumed (carried-forward) years, drawn as a separate strip under the documented rows
    const presumedRuns = [];
    if (filters && filters.carryForward) {
      for (let y = by; y <= dy; y++) {
        const p = M.positionAt(ix, artist.id, y, filters);
        if (!p || !p.presumed) continue;
        const pid = p.items[0].place_id, last = presumedRuns[presumedRuns.length - 1];
        if (last && last.pid === pid && last.end === y - 1) last.end = y; else presumedRuns.push({ pid, start: y, end: y });
      }
    }
    const extra = presumedRuns.length ? 1 : 0;
    const W = 360, LBL = 92, rowH = 15, H = (dated.length + extra) * rowH + 26;
    const x = (y) => LBL + ((y - lo) / (hi - lo)) * (W - LBL - 6);
    const ticks = [];
    const tstep = hi - lo > 60 ? 20 : 10;
    for (let t = Math.ceil(lo / tstep) * tstep; t <= hi; t += tstep) ticks.push(t);
    return html`<svg viewBox=${`0 0 ${W} ${H}`} width="100%" style=${{ display: "block" }} onClick=${(ev) => {
        const r = ev.currentTarget.getBoundingClientRect(); const px = ((ev.clientX - r.left) / r.width) * W;
        if (px > LBL) setYear(clamp(Math.round(lo + ((px - LBL) / (W - LBL - 6)) * (hi - lo)), Y0, Y1));
      }}>
      <rect x=${x(by)} y="0" width=${Math.max(1, x(dy) - x(by))} height=${H - 16} fill="var(--panel-2)" rx="3"><title>Lifespan</title></rect>
      ${dated.map((e, i) => {
        const y = i * rowH + 4, col = classColor(M.EVENT_CLASS[e.event_type]);
        const w = Math.max(3, x(e.end_year + 1) - x(e.start_year));
        const unc = M.isUncertain(e), apx = M.isApprox(e);
        return html`<g key=${e.episode_id}>
          <text x=${LBL - 4} y=${y + 9} textAnchor="end" style=${{ font: "10px var(--font)", fill: "var(--ink-2)" }}>${ix.places[e.place_id].name.slice(0, 15)}</text>
          <rect x=${x(e.start_year)} y=${y} width=${w} height="10" rx="2" fill=${unc ? "none" : col} fillOpacity=${apx ? 0.5 : 0.9} stroke=${col} strokeDasharray=${unc ? "3 2" : null}>
            <title>${ix.places[e.place_id].name}: ${M.EVENT_LABELS[e.event_type]}, ${M.fmtRange(e)} (${M.CONF_LABELS[e.confidence]})</title></rect></g>`;
      })}
      ${extra > 0 && html`<g>
        <text x=${LBL - 4} y=${dated.length * rowH + 13} textAnchor="end" style=${{ font: "italic 10px var(--font)", fill: "var(--ink-3)" }}>presumed</text>
        ${presumedRuns.map((r) => html`<rect key=${r.start} x=${x(r.start)} y=${dated.length * rowH + 6} width=${Math.max(2, x(r.end + 1) - x(r.start))} height="6" rx="1"
          fill="var(--ink-3)" fillOpacity="0.35"><title>Presumed at ${ix.places[r.pid].name}, ${r.start}${r.end > r.start ? "–" + r.end : ""} (carried forward from the last documented location)</title></rect>`)}
      </g>`}
      ${year >= lo && year <= hi && html`<line x1=${x(year)} x2=${x(year)} y1="0" y2=${H - 14} stroke="var(--accent)" strokeWidth="1.5" />`}
      ${ticks.map((t) => html`<text key=${t} x=${x(t)} y=${H - 3} textAnchor="middle" style=${{ font: "10px var(--font)", fill: "var(--ink-3)" }}>${t}</text>`)}
    </svg>`;
  }

  function Evidence({ ix, ev, qid }) {
    return html`<div className="evidence" onClick=${(e) => e.stopPropagation()}>
      ${ev.map((s, i) => { const src = ix.sourceMap.get(s.source);
        const href = src.per_artist && qid ? `https://www.wikidata.org/wiki/${qid}` : src.revision_url || src.url;
        const title = src.per_artist && qid ? `Wikidata ${qid} (automatic tier)` : src.title;
        return html`<div key=${i} style=${{ marginBottom: 4 }}>
        <q>${s.excerpt}</q><br /><span className="muted">— <a href=${href} target="_blank" rel="noopener">${title}</a>${src.revision ? ` (rev. ${src.revision})` : ""}, retrieved ${src.retrieved}</span></div>`; })}
    </div>`;
  }

  function EpisodeItem({ ix, e, year, setYear }) {
    const [open, setOpen] = useState(false);
    const cur = M.covers(e, year);
    return html`<div className=${"ep" + (cur ? " cur" : "")} style=${{ borderLeftColor: classColor(M.EVENT_CLASS[e.event_type]) }} onClick=${() => { setOpen(!open); if (e.dated) setYear(clamp(e.start_year, Y0, Y1)); }}>
      <div className="h"><span>${ix.places[e.place_id].name}${e.place_name_in_source ? html` <span className="muted small">(source: “${e.place_name_in_source}”)</span>` : ""}</span><span className=${"conf " + e.confidence}>${M.CONF_LABELS[e.confidence]}</span></div>
      <div className="ev">${M.EVENT_LABELS[e.event_type]} · ${M.fmtRange(e)} · ${e.duration_type === "long_term" ? "long-term" : e.duration_type === "temporary" ? "temporary" : e.duration_type === "point" ? "single event" : "duration unknown"}${e.date_basis === "inferred" ? " · dates inferred" : ""}${e.location_basis === "inferred" ? " · location inferred" : ""}</div>
      <div className="d">${e.description}</div>
      ${e.historical_territory && html`<div className="ev">${e.historical_territory} · today ${e.modern_country}</div>`}
      ${e.notes && html`<div className="note">⚠ ${e.notes}</div>`}
      ${open ? html`<${Evidence} ix=${ix} ev=${e.evidence} qid=${(ix.artistMap.get(e.artist_id).ids || {}).qid} />` : html`<div className="ev" style=${{ color: "var(--accent)" }}>Show evidence (${e.evidence.length})</div>`}
    </div>`;
  }

  function ArtistPanel({ ix, artistId, setArtistId, year, setYear, openPlace, filters }) {
    const a = ix.artistMap.get(artistId);
    if (!a) return null;
    const eps = ix.byArtist.get(artistId) || [];
    const now = eps.filter((e) => M.covers(e, year));
    const pos = !now.length ? M.positionAt(ix, artistId, year, { ...filters, carryForward: true }) : null;
    const alive = a.birth.year != null && a.death.year != null && year >= a.birth.year && year <= a.death.year;
    const mob = a.mobility;
    const assoc = ix.assocByArtist.get(artistId) || [];
    const excl = ix.exclByArtist.get(artistId) || [];
    const undated = eps.filter((e) => !e.dated);
    return html`<aside className="panel">
      <button className="close" onClick=${() => setArtistId(null)} aria-label="Close">✕</button>
      ${a.image && html`<img className="portrait" src=${a.image} alt=${"Portrait associated with " + a.name} loading="lazy" onError=${(e) => (e.target.style.display = "none")} />`}
      <h2>${a.name}</h2>
      <div className="muted">${a.birth.display} – ${a.death.display}${a.birth.disputed || a.death.disputed ? " (dates disputed)" : ""}</div>
      <div style=${{ margin: "6px 0" }}>
        <span className=${"tag " + (a.category === "A" ? "a" : a.category === "B" ? "b" : "")}>${M.CATEGORY_LABELS[a.category]}</span>
        ${a.tier === "automatic" && html`<span className="tag">automatic · unreviewed</span>`}
        ${a.tier === "extracted" && html`<span className="tag">text-extracted · unreviewed</span>`}
        ${a.disciplines.map((d) => html`<span key=${d} className="tag">${d}</span>`)}
        <span className="tag">${(ix.meta.periods.find((p) => p.id === a.period) || {}).label}</span>
      </div>
      <dl className="kv">
        <dt>Born</dt><dd>${a.birth.places.map((p) => ix.places[p].name).join(" / ") || "unknown"}${a.birth_historical_territory ? html`<span className="muted small"> · ${a.birth_historical_territory}</span>` : ""}</dd>
        <dt>Died</dt><dd>${a.death.places.map((p) => ix.places[p].name).join(" / ") || "unknown"}</dd>
        ${a.aliases.length > 0 && html`<dt>Also known as</dt><dd className="small">${a.aliases.slice(0, 6).join(" · ")}</dd>`}
      </dl>
      ${a.tier === "automatic" ? html`<div className="caveat" style=${{ clear: "both" }}><b>Automatic tier — unreviewed.</b> This artist was added automatically from Wikidata (birth, death and "work location" statements, with the references Wikidata gives). Nothing here has been checked by a curator: dates may be imprecise, and a recorded work location can reflect a commission rather than presence.${a.has_dated_activity ? "" : " Only birth and death are known, so no presumed positions are drawn between them."}</div>
        <p className="small">${a.description || ""}${a.bio_source ? html` <a className="muted" href=${a.bio_source} target="_blank" rel="noopener">Wikipedia</a>` : ""}</p>`
      : html`${a.tier === "extracted" && html`<div className="caveat" style=${{ clear: "both" }}><b>Text-extracted — unreviewed.</b> These episodes were extracted from the English and Italian Wikipedia articles and the Treccani <i>Dizionario Biografico degli Italiani</i>. Every quotation below is checked word for word against its source, but the reading of each passage (presence, dates, place) has not been individually reviewed.</div>`}
        <p className="small" style=${{ clear: "both" }}>${a.bio} <a className="muted" href=${a.bio_source} target="_blank" rel="noopener">Wikipedia (CC BY-SA)</a></p>`}
      ${a.curator_notes && html`<div className="caveat">${a.curator_notes}</div>`}
      <div className="now"><b>In ${year}:</b> ${now.length ? now.map((e, i) => html`<span key=${e.episode_id}>${i ? "; " : " "}<a href="#" onClick=${(ev) => { ev.preventDefault(); openPlace(e.place_id); }}>${ix.places[e.place_id].name}</a> <span className="muted small">(${M.EVENT_LABELS[e.event_type].toLowerCase()}, ${M.CONF_LABELS[e.confidence].toLowerCase()})</span></span>`)
        : pos && pos.presumed ? html` <a href="#" onClick=${(ev) => { ev.preventDefault(); openPlace(pos.items[0].place_id); }}>${ix.places[pos.items[0].place_id].name}</a>${" "}<span className="muted small">(presumed: no documented location this year; last documented ${M.fmtRange(pos.last)} at ${ix.places[pos.last.place_id].name}${pos.anchor !== pos.last ? ", a temporary stay, so presumed back at the last residence" : ""}${pos.next ? `; next documented ${M.fmtRange(pos.next)} at ${ix.places[pos.next.place_id].name}` : ""})${filters.carryForward ? "" : " — not shown on the map because carry-forward is off"}</span>`
        : alive ? html` <span className="muted">whereabouts not documented and no earlier location to carry forward.</span>` : html` <span className="muted">outside the artist's lifetime.</span>`}</div>
      <h4>Timeline of documented locations</h4>
      <${Timeline} ix=${ix} artist=${a} eps=${eps} year=${year} setYear=${setYear} filters=${filters} />
      <div className="small muted">Click the timeline to move the map to that year. Coloured bars are documented episodes; the grey "presumed" strip marks years in which the map carries the last documented location forward.</div>
      <h4>Mobility indicators</h4>
      <div className="mob">
        <div><b>${mob.distinct_places}</b><span>distinct places</span></div>
        <div><b>${mob.distinct_countries}</b><span>modern countries</span></div>
        <div><b>${mob.max_distance_km ?? "–"}</b><span>max km from birthplace</span></div>
        <div><b>${mob.international_transitions}</b><span>international transitions</span></div>
        <div><b>${mob.years_away_from_birthplace}${mob.years_away_precision === "approximate" ? "≈" : ""}</b><span>documented years away from birthplace</span></div>
        <div><b>${mob.documented_lifespan_coverage != null ? Math.round(mob.documented_lifespan_coverage * 100) + "%" : "–"}</b><span>of lifespan with a documented location</span></div>
      </div>
      <div className="small muted" style=${{ marginTop: 4 }}>${mob.long_term_episodes} long-term and ${mob.temporary_episodes} temporary episodes; dispersion ${mob.dispersion_km} km. ≈ marks figures built on approximate dates. Indicators count documented episodes only.</div>
      <h4>Geographical episodes (${eps.length})</h4>
      ${eps.filter((e) => e.dated).map((e) => html`<${EpisodeItem} key=${e.episode_id} ix=${ix} e=${e} year=${year} setYear=${setYear} />`)}
      ${undated.length > 0 && html`<h4>Undated or open-ended (not placed on the year map)</h4>
        ${undated.map((e) => html`<${EpisodeItem} key=${e.episode_id} ix=${ix} e=${e} year=${year} setYear=${setYear} />`)}`}
      ${assoc.length > 0 && html`<h4>Associations — not evidence of presence</h4>
        <div className="small muted">Commissions or works for a place. An artwork made for a city does not show the artist travelled there.</div>
        ${assoc.map((x, i) => html`<div key=${i} className="ep" style=${{ borderLeftStyle: "dotted" }}><div className="h"><span>${ix.places[x.place_id].name} · ${x.year ?? "undated"}</span><span className="ev">${x.kind}</span></div><div className="d">${x.description}</div><${Evidence} ix=${ix} ev=${x.evidence} /></div>`)}`}
      ${excl.length > 0 && html`<h4>Candidates reviewed and not mapped</h4>
        ${excl.map((x, i) => html`<div key=${i} className="caveat">${x.reason}${x.evidence.length ? html`<${Evidence} ix=${ix} ev=${x.evidence} />` : ""}</div>`)}`}
      <h4>Identifiers</h4>
      <div className="small">
        ${a.ids.qid && html`<a href=${"https://www.wikidata.org/wiki/" + a.ids.qid} target="_blank" rel="noopener">Wikidata ${a.ids.qid}</a> · `}
        ${a.ids.ulan && html`<a href=${"http://vocab.getty.edu/page/ulan/" + a.ids.ulan} target="_blank" rel="noopener">ULAN</a> · `}
        ${a.ids.dbi && html`<a href=${"https://www.treccani.it/enciclopedia/" + a.ids.dbi + "_(Dizionario-Biografico)/"} target="_blank" rel="noopener">Treccani DBI</a> · `}
        ${a.ids.treccani && html`<a href=${"https://www.treccani.it/enciclopedia/" + a.ids.treccani + "/"} target="_blank" rel="noopener">Treccani</a> · `}
        ${a.ids.rkd && html`<a href=${"https://rkd.nl/explore/artists/" + a.ids.rkd} target="_blank" rel="noopener">RKD</a> · `}
        ${a.ids.itwiki && html`<a href=${"https://it.wikipedia.org/wiki/" + a.ids.itwiki.replace(/ /g, "_")} target="_blank" rel="noopener">it.wikipedia</a>`}
      </div>
    </aside>`;
  }

  /* ---------------- Place panel (simultaneous presence) ---------------- */
  function PlacePanel({ ix, placeId, setPlaceId, year, setYear, filters, opts, setOpts, openArtist }) {
    const p = ix.places[placeId];
    if (!p) return null;
    const w = opts.window;
    const nowPos = M.activePositions(ix, year, filters).filter((p) => p.items.some((it) => it.place_id === placeId));
    const nowRows = nowPos.map((p) => ({ artist: ix.artistMap.get(p.artist_id), episodes: p.items.find((it) => it.place_id === placeId).episodes, presumed: p.presumed }))
      .sort((p, q) => (p.presumed - q.presumed) || p.artist.name.localeCompare(q.artist.name));
    const rows = M.presentInPlace(ix, placeId, year - w, year + w, filters);
    const terr = (p.territories.find((t) => t.start <= year && year <= t.end) || {}).name;
    const lo = year - w, hi = year + w, W = 360, LBL = 120, rowH = 16;
    const x = (y) => LBL + ((clamp(y, lo, hi + 1) - lo) / (hi + 1 - lo)) * (W - LBL - 4);
    return html`<aside className="panel">
      <button className="close" onClick=${() => setPlaceId(null)} aria-label="Close">✕</button>
      <h2>${p.name}</h2>
      <div className="muted">${terr ? terr + " in " + year : "Historical affiliation not recorded for " + year} · today ${p.modern_country}</div>
      ${p.aliases.length > 0 && html`<div className="small muted">Also: ${p.aliases.join(", ")}</div>`}
      <h4>Here in ${year} (${nowRows.filter((r) => !r.presumed).length} documented${filters.carryForward ? `, ${nowRows.filter((r) => r.presumed).length} presumed` : ""})</h4>
      ${nowRows.length === 0 && html`<div className="muted small">No artist in the dataset is placed here in ${year} with the current filters.</div>`}
      ${nowRows.map(({ artist: a, episodes, presumed }) => html`<div key=${a.id} className="listrow" onClick=${() => openArtist(a.id)} style=${{ opacity: presumed ? 0.7 : 1 }}>
        <span className=${"dot" + (a.category === "B" ? " sq" : "")} style=${{ background: `var(${a.category === "A" ? "--cat-a" : a.category === "B" ? "--cat-b" : "--ev-life"})`, opacity: presumed ? 0.45 : 1 }}></span>
        <span style=${{ flex: 1 }}>${a.name}<br /><span className="ev">${presumed ? `presumed — last documented here: ${M.EVENT_LABELS[episodes[0].event_type].toLowerCase()} ${M.fmtRange(episodes[0])}` : episodes.map((e) => `${M.EVENT_LABELS[e.event_type]} ${M.fmtRange(e)}`).join("; ")}</span></span>
        ${presumed ? html`<span className="conf unknown">Presumed</span>` : html`<span className=${"conf " + episodes[0].confidence}>${M.CONF_LABELS[episodes[0].confidence]}</span>`}</div>`)}
      <h4>Documented simultaneous presence, ${lo}–${hi}</h4>
      <div className="chips" style=${{ marginBottom: 6 }}>${[10, 25, 50].map((v) => html`<button key=${v} className=${"chip" + (w === v ? " on" : "")} onClick=${() => setOpts({ ...opts, window: v })}>±${v} years</button>`)}</div>
      <div className="caveat">Overlap in the same city is a <b>possible geographical intersection</b> only. It is not evidence that these artists met, collaborated or influenced each other.</div>
      ${rows.length > 0 ? html`<svg viewBox=${`0 0 ${W} ${rows.length * rowH + 20}`} width="100%">
        ${rows.map(({ artist: a, episodes }, i) => html`<g key=${a.id} style=${{ cursor: "pointer" }} onClick=${() => openArtist(a.id)}>
          <text x=${LBL - 4} y=${i * rowH + 11} textAnchor="end" style=${{ font: "10.5px var(--font)", fill: "var(--ink-2)" }}>${a.name.length > 20 ? a.name.slice(0, 19) + "…" : a.name}</text>
          ${episodes.map((e) => html`<rect key=${e.episode_id} x=${x(e.start_year)} y=${i * rowH + 3} width=${Math.max(2.5, x(e.end_year + 1) - x(e.start_year))} height="10" rx="2"
            fill=${M.isUncertain(e) ? "none" : classColor(M.EVENT_CLASS[e.event_type])} stroke=${classColor(M.EVENT_CLASS[e.event_type])} strokeDasharray=${M.isUncertain(e) ? "3 2" : null} fillOpacity=${M.isApprox(e) ? 0.5 : 0.9}>
            <title>${a.name}: ${M.EVENT_LABELS[e.event_type]}, ${M.fmtRange(e)}</title></rect>`)}
        </g>`)}
        <line x1=${x(year)} x2=${x(year)} y1="0" y2=${rows.length * rowH + 4} stroke="var(--accent)" strokeWidth="1.5" />
        <text x=${LBL} y=${rows.length * rowH + 16} style=${{ font: "10px var(--font)", fill: "var(--ink-3)" }}>${lo}</text>
        <text x=${W - 4} y=${rows.length * rowH + 16} textAnchor="end" style=${{ font: "10px var(--font)", fill: "var(--ink-3)" }}>${hi}</text>
      </svg>` : html`<div className="muted small">Nobody documented here in this window.</div>`}
      <h4>All artists ever documented here</h4>
      <div className="small">${M.presentInPlace(ix, placeId, Y0, 1900, null).map(({ artist: a, episodes }, i) => html`<span key=${a.id}>${i ? " · " : ""}<a href="#" onClick=${(ev) => { ev.preventDefault(); openArtist(a.id); }}>${a.name}</a> <span className="muted">${Math.min(...episodes.map((e) => e.start_year))}</span></span>`)}</div>
      <div className="small muted" style=${{ marginTop: 10 }}>Coordinates: ${p.lat.toFixed(3)}, ${p.lon.toFixed(3)} (${p.geocoding}). <a href=${"https://www.wikidata.org/wiki/" + p.qid} target="_blank" rel="noopener">${p.qid}</a></div>
    </aside>`;
  }

  /* ---------------- Artistic centres page ---------------- */
  function CentresPage({ ix, filters, setYear, openPlace }) {
    const [step, setStep] = useState(25);
    const [norm, setNorm] = useState(false);
    const [nRows, setNRows] = useState(20);
    const from = 1200, to = 1799;
    const m = useMemo(() => M.centresMatrix(ix, filters, from, to, step), [ix, filters, step]);
    const rows = useMemo(() => [...m.cells].map(([pid, arr]) => [pid, arr, new Set(arr.flatMap((s) => [...s])).size]).sort((a, b) => b[2] - a[2]).slice(0, nRows), [m, nRows]);
    const totals = m.totals.map((s) => s.size);
    // cells stretch to fill the page width; below the minimum the matrix scrolls horizontally
    const box = useRef(null), [boxW, setBoxW] = useState(0);
    useEffect(() => {
      const ro = new ResizeObserver(([e]) => setBoxW(e.contentRect.width));
      ro.observe(box.current); return () => ro.disconnect();
    }, []);
    const LBL = 130, minCw = step <= 10 ? 14 : step <= 25 ? 24 : 40;
    const cw = Math.max(minCw, Math.floor((boxW - LBL - 16) / m.nb)), rh = 20, W = LBL + m.nb * cw + 16, H = (rows.length + 2) * rh + 30;
    let maxV = 0;
    rows.forEach(([, arr]) => arr.forEach((s, b) => { const v = norm ? (totals[b] ? s.size / totals[b] : 0) : s.size; if (v > maxV) maxV = v; }));
    const fill = (v) => `color-mix(in srgb, var(--heat-1) ${Math.round((v / (maxV || 1)) * 100)}%, var(--heat-0))`;
    return html`<div className="page">
      <h2>Artistic centres over time</h2>
      <p className="lede">Distinct artists placed in each city per ${step}-year interval (births and deaths excluded; ${filters.carryForward ? "includes presumed years carried forward from the last documented location — switch off \"Presume last known location\" on the left for documented presence only" : "documented presence only"}). Rows are the ${nRows} places with the most artists overall. The top row shows how many artists the dataset documents at all in each interval: read every cell against it, because the dataset's coverage is uneven and grows towards the Renaissance.</p>
      <div className="toolbar">
        <label>Interval <select value=${step} onChange=${(e) => setStep(+e.target.value)}><option value="10">10 years</option><option value="25">25 years</option><option value="50">50 years</option></select></label>
        <label><input type="checkbox" checked=${norm} onChange=${(e) => setNorm(e.target.checked)} /> Normalise by artists documented in the interval</label>
        <label>Rows <select value=${nRows} onChange=${(e) => setNRows(+e.target.value)}><option>10</option><option>20</option><option>40</option></select></label>
        <span className="muted small">Filters on the left apply. Click a cell to open the map at that time and place.</span>
      </div>
      <div className="heat" ref=${box}><svg width=${W} height=${H}>
        ${Array.from({ length: m.nb }, (_, b) => (b * step) % 100 === 0 ? html`<text key=${b} x=${LBL + b * cw} y="14">${from + b * step}</text>` : null)}
        <text x=${LBL - 6} y=${20 + rh * 0.7} textAnchor="end" style=${{ fontWeight: 600 }}>All places (dataset)</text>
        ${totals.map((t, b) => html`<g key=${b}><rect x=${LBL + b * cw} y="20" width=${cw - 1} height=${rh - 2} fill="var(--panel-2)" /><text x=${LBL + b * cw + cw / 2} y=${20 + rh * 0.68} textAnchor="middle">${t || ""}</text></g>`)}
        ${rows.map(([pid, arr], r) => html`<g key=${pid}>
          <text x=${LBL - 6} y=${20 + (r + 1.3) * rh + rh * 0.2} textAnchor="end" style=${{ cursor: "pointer" }} onClick=${() => openPlace(pid)}>${ix.places[pid].name}</text>
          ${arr.map((s, b) => { const v = norm ? (totals[b] ? s.size / totals[b] : 0) : s.size; return s.size ? html`<rect key=${b} x=${LBL + b * cw} y=${20 + (r + 1.3) * rh - rh * 0.5} width=${cw - 1} height=${rh - 2} rx="2" fill=${fill(v)} style=${{ cursor: "pointer" }}
            onClick=${() => { setYear(from + b * step); openPlace(pid); }}><title>${ix.places[pid].name}, ${from + b * step}–${from + (b + 1) * step - 1}: ${s.size} artist(s)${norm ? ` = ${(v * 100).toFixed(0)}% of ${totals[b]}` : ""}\n${[...s].map((id) => ix.artistMap.get(id).name).join(", ")}</title></rect>` : null; })}
        </g>`)}
      </svg></div>
      <p className="small muted">Before 1200 the pilot dataset documents no artists; the matrix starts in 1200. Counts reflect which artists have been researched so far, not historical populations or the overall importance of a city.</p>
    </div>`;
  }

  /* ---------------- Mobility page ---------------- */
  const MOB_COLS = [
    ["distinct_places", "Places"], ["distinct_countries", "Countries"], ["international_transitions", "Intl. transitions"],
    ["max_distance_km", "Max km from birthplace"], ["years_away_from_birthplace", "Years away"], ["long_term_episodes", "Long-term"],
    ["temporary_episodes", "Temporary"], ["dispersion_km", "Dispersion km"], ["documented_lifespan_coverage", "Lifespan coverage"],
  ];
  function MobilityPage({ ix, filters, openArtist }) {
    const [sort, setSort] = useState(["max_distance_km", -1]);
    const [groupBy, setGroupBy] = useState("period");
    const arts = ix.artists.filter((a) => M.artistPasses(a, filters));
    const [limit, setLimit] = useState(200);
    const sorted = [...arts].sort((a, b) => ((a.mobility[sort[0]] ?? -1) - (b.mobility[sort[0]] ?? -1)) * sort[1] || a.name.localeCompare(b.name));
    const keyOf = (a) => groupBy === "period" ? [(ix.meta.periods.find((p) => p.id === a.period) || {}).label] : groupBy === "category" ? [M.CATEGORY_LABELS[a.category]] : groupBy === "tier" ? [a.tier] : groupBy === "gender" ? [a.gender] : a.disciplines;
    const groups = new Map();
    arts.forEach((a) => keyOf(a).forEach((k) => { if (!groups.has(k)) groups.set(k, []); groups.get(k).push(a); }));
    const order = groupBy === "period" ? ix.meta.periods.map((p) => p.label) : [...groups.keys()].sort();
    const mean = (xs) => xs.length ? xs.reduce((s, v) => s + v, 0) / xs.length : 0;
    const fmt = (k, v) => v == null ? "–" : k === "documented_lifespan_coverage" ? Math.round(v * 100) + "%" : v;
    return html`<div className="page">
      <h2>Mobility indicators</h2>
      <p className="lede">Indicators are computed only from documented, dated episodes (uncertain presences excluded). Automatic-tier artists usually have only birth, death and a few Wikidata work locations, so compare them with reviewed artists with care (group by "Research tier"). They describe the evidence collected so far: a low value can mean a poorly documented life rather than a sedentary one, so read them with the lifespan-coverage column. ≈ marks figures that rest on approximate dates.</p>
      <h3>Compare groups</h3>
      <div className="toolbar">Group by <select value=${groupBy} onChange=${(e) => setGroupBy(e.target.value)}><option value="period">Historical period</option><option value="discipline">Discipline</option><option value="category">Inclusion category</option><option value="gender">Gender</option><option value="tier">Research tier</option></select></div>
      <table className="data"><thead><tr><th>Group</th><th className="n">Artists</th><th className="n">Mean places</th><th className="n">Mean countries</th><th className="n">Mean max km</th><th className="n">Share with intl. transition</th><th className="n">Mean coverage</th></tr></thead>
        <tbody>${order.filter((k) => groups.has(k)).map((k) => { const g = groups.get(k); return html`<tr key=${k}><td>${k}</td><td className="n">${g.length}</td>
          <td className="n">${mean(g.map((a) => a.mobility.distinct_places)).toFixed(1)}</td><td className="n">${mean(g.map((a) => a.mobility.distinct_countries)).toFixed(1)}</td>
          <td className="n">${Math.round(mean(g.map((a) => a.mobility.max_distance_km || 0)))}</td>
          <td className="n">${Math.round((g.filter((a) => a.mobility.international_transitions > 0).length / g.length) * 100)}%</td>
          <td className="n">${Math.round(mean(g.map((a) => a.mobility.documented_lifespan_coverage || 0)) * 100)}%</td></tr>`; })}</tbody></table>
      <p className="small muted">Groups of fewer than five artists do not support meaningful comparison. Means are of documented evidence per artist.</p>
      <h3>Artists (${arts.length})</h3>
      <div style=${{ overflow: "auto" }}><table className="data"><thead><tr><th onClick=${() => setSort(["name", 1])}>Artist</th><th>Period</th><th>Cat.</th>
        ${MOB_COLS.map(([k, l]) => html`<th key=${k} className="n" onClick=${() => setSort([k, sort[0] === k ? -sort[1] : -1])}>${l}${sort[0] === k ? (sort[1] < 0 ? " ▾" : " ▴") : ""}</th>`)}</tr></thead>
        <tbody>${sorted.slice(0, limit).map((a) => html`<tr key=${a.id} className="click" onClick=${() => openArtist(a.id)}><td>${a.name}</td><td>${(ix.meta.periods.find((p) => p.id === a.period) || {}).label}</td><td>${a.category}</td>
          ${MOB_COLS.map(([k]) => html`<td key=${k} className="n">${fmt(k, a.mobility[k])}${k === "years_away_from_birthplace" && a.mobility.years_away_precision === "approximate" ? "≈" : ""}</td>`)}</tr>`)}</tbody></table></div>
      ${sorted.length > limit && html`<p><button className="reset" onClick=${() => setLimit(limit + 500)}>Show ${Math.min(500, sorted.length - limit)} more of ${sorted.length - limit} remaining</button></p>`}
    </div>`;
  }

  /* ---------------- Data & method page ---------------- */
  function Bars({ data, labels }) {
    const entries = Object.entries(data).sort((a, b) => b[1] - a[1]);
    const max = Math.max(1, ...entries.map((e) => e[1]));
    return html`<div>${entries.map(([k, v]) => html`<div key=${k} className="hbar"><span>${(labels && labels[k]) || k}</span><div className="b" style=${{ width: (v / max) * 100 + "%" }}></div><span className="muted">${v}</span></div>`)}</div>`;
  }
  function DataPage({ ix, openArtist }) {
    const q = ix.quality;
    const periodLabels = Object.fromEntries(ix.meta.periods.map((p) => [p.id, p.label]));
    return html`<div className="page"><div className="method">
      <h2>Data & method</h2>
      <p className="lede">Dataset built ${ix.meta.built} (pipeline v${ix.meta.pipeline_version}). This map shows documented and reconstructed geographical biographies. It is not a complete record of every historical movement.</p>
      <div className="cards">
        <div className="card"><b>${q.artists}</b><span>artists (${q.by_category.A || 0} A · ${q.by_category.B || 0} B · ${q.women} women)</span></div>
        <div className="card"><b>${q.episodes}</b><span>geographical episodes</span></div>
        ${q.by_tier && html`<div className="card"><b>${q.by_tier.reviewed || 0} + ${q.by_tier.extracted || 0} + ${q.by_tier.automatic || 0}</b><span>reviewed + text-extracted + automatic artists</span></div>`}
        <div className="card"><b>${q.curated_episodes}</b><span>curated with a verbatim source excerpt</span></div>
        <div className="card"><b>${q.wikidata_episodes}</b><span>birth/death episodes from Wikidata statements</span></div>
        <div className="card"><b>${q.undated_episodes}</b><span>undated episodes (listed, not mapped)</span></div>
        <div className="card"><b>${(q.by_confidence.approximate || 0) + (q.by_confidence.disputed || 0) + (q.by_confidence.inferred || 0)}</b><span>approximate, disputed or inferred</span></div>
      </div>
      ${q.auto_tier && q.auto_tier.included > 0 && html`<h3>Automatic tier</h3>
        <p className="small">Built from Wikidata for every remaining candidate in the period scans (${(q.auto_tier.included || 0)} included). The counts below show what was kept and refused, so the selection can be audited.</p>
        <${Bars} data=${q.auto_tier} />`}
      <h3>Confidence</h3><${Bars} data=${q.by_confidence} labels=${M.CONF_LABELS} />
      <h3>Episode types</h3><${Bars} data=${q.by_event_type} labels=${M.EVENT_LABELS} />
      <h3>Artists by period</h3><${Bars} data=${q.by_period} labels=${periodLabels} />
      <h3>Artists by discipline</h3><${Bars} data=${q.by_discipline} />
      <h3>Artists by modern country of birth</h3><${Bars} data=${q.by_birth_country} />
      <h3>Incomplete trajectories</h3>
      <p className="small">Artists for whom fewer than half the years of their life have a documented location: ${q.artists_low_coverage.map((id, i) => html`<span key=${id}>${i ? ", " : ""}<a href="#" onClick=${(e) => { e.preventDefault(); openArtist(id); }}>${ix.artistMap.get(id).name}</a></span>`)}.</p>
      ${q.auto_places_needing_review.length > 0 && html`<p className="small">Places geocoded automatically from Wikidata and awaiting manual review: ${q.auto_places_needing_review.join(", ")}.</p>`}

      <h3>Methodology</h3>
      <h4 style=${{ margin: "8px 0 4px" }}>Selection</h4>
      <ul>
        <li><b>Category A</b>: artists born in territories that are now part of Italy, whatever their later nationality. <b>Category B</b>: foreign-born artists with substantial documented activity in Italy (e.g. Rubens, van Dyck, Poussin, Dürer; Borromini and Kauffman, born in what is now Switzerland).</li>
        <li>The pilot (44 artists) was chosen to test the method across six periods and seven disciplines. Phase 4 batches are chosen from systematic candidate lists (Wikipedia period categories resolved through Wikidata), ranked by available documentation and selected to widen regional, disciplinary and chronological coverage. Selection is still partial, and several canonical names are yet to be added.</li><li>Where English Wikipedia is thin, Italian Wikipedia (which cites archival documents) is used and quoted in Italian.</li>
        <li><b>Three research tiers.</b> <i>Reviewed</i> artists are hand-curated: every location is quoted from a cited source and judged for physical presence. <i>Text-extracted</i> artists (extracted in batches since December 2026) were known only by birth and death in Wikidata; their episodes were extracted from the English and Italian Wikipedia articles and the Treccani <i>Dizionario Biografico degli Italiani</i> under the same rules (quotes, associations kept apart from presence, contradictions kept). Every quotation is machine-checked against the source text, but the readings are not individually reviewed. Treccani is quoted only in short excerpts with a link to the entry. <i>Automatic</i> artists are every other candidate from the systematic category scans who has a visual-arts occupation in Wikidata and a link to Italy (born there, or a recorded Italian work location; artists with no recorded birthplace are kept only if listed in an Italian category). Their episodes come only from Wikidata statements — place and date of birth and death, and "work location" (P937) with its start/end qualifiers and references — and are not reviewed. Places that are countries or regions are never mapped, and artists known only by birth and death get no presumed positions. Curated batches progressively promote automatic artists to the reviewed tier.</li>
      </ul>
      <h4 style=${{ margin: "8px 0 4px" }}>Identifying geographical episodes</h4>
      <ul>
        <li>Artist identities, birth and death dates and places come from Wikidata through its entity API. Date precision and "circa" qualifiers are kept, and conflicting values become <i>disputed</i> episodes.</li>
        <li>Biographical text is downloaded from the Wikipedia API, with the revision ID recorded. An extraction helper suggests sentences that mention a gazetteer place, a year and a presence verb. A curator then accepts or rejects each one, and the reason for any exclusion is kept.</li>
        <li>An episode is recorded only when the text supports <b>physical presence</b>. Commissions, the location of artworks and stylistic association with a city are stored separately as <i>associations</i> and are never mapped.</li>
        <li>Every episode carries at least one verbatim evidence excerpt. The validator checks each excerpt character by character against the cached revision and rejects the build if any is missing.</li>
      </ul>
      <h4 style=${{ margin: "8px 0 4px" }}>Dates and places</h4>
      <ul>
        <li>Each episode stores a start and end year with qualifiers (exact, c., by, at least, before, after, between). It also records whether the dates and the location are stated explicitly or inferred (e.g. from an age or from "the next year").</li>
        <li>Places come from a curated gazetteer of historical names and aliases, with modern coordinates from Wikidata (P625) and the modern country. A period-by-period historical political affiliation is attached (e.g. Republic of Florence → Duchy of Florence → Grand Duchy of Tuscany). Modern borders are never drawn.</li>
      </ul>
      <h4 style=${{ margin: "8px 0 4px" }}>How the map derives a location for a year</h4>
      <ul>
        <li><b>Documented positions:</b> an artist is shown in a place in year Y if a dated episode there has start ≤ Y ≤ end.</li>
        <li><b>Presumed positions</b> (on by default; switch off with "Presume last known location"): between birth and death, a year with no documented episode keeps the artist at the place of the most recent earlier episode, until the next documented episode begins. Before the first documented place the artist is presumed at the birthplace. After a temporary visit or journey, the artist is presumed back at the most recent non-temporary location rather than left at the destination. Presumed dots are faded, their popups name the last and next documented places, and profiles show presumed years as a separate grey strip. Presumed positions are an interpolation, not evidence: they make journeys visible as continuous movement, but they can hide unrecorded travel. Mobility indicators and the "documented simultaneous presence" view use documented episodes only.</li>
        <li>With "one location per artist", a home-base residence is overridden by a narrower overlapping episode (e.g. Giotto in Padua c. 1305 inside his 1301–1337 Florentine residence). Switch the option off to see every overlapping episode.</li>
        <li>Trajectories connect dated locations in chronological order with curved dashed lines. Endpoints are documented but routes are not, so no line should be read as a route. Legs whose episodes overlap in time are flagged as having an uncertain order.</li>
      </ul>
      <h4 style=${{ margin: "8px 0 4px" }}>What the dataset cannot establish</h4>
      <ul>
        <li>Absence from a city, or a gap in a trajectory, is not evidence that the artist was not there or was inactive; equally, a presumed position is not evidence that the artist stayed put.</li>
        <li>Being in the same city at the same time is not evidence of contact or influence. The "simultaneous presence" view labels it only as a possible geographical intersection.</li>
        <li>City counts reflect which artists have been researched so far. They are not historical populations, and they are not a measure of a city's importance.</li>
        <li>The pilot relies mainly on English Wikipedia and Wikidata. Several episodes flag points where specialist literature (Treccani, Grove, archival studies) should be consulted. Contradictions between sources are kept rather than resolved silently.</li>
      </ul>
      <h3>Sources (${ix.sources.length})</h3>
      <table className="data"><thead><tr><th>Source</th><th>Type</th><th>Revision</th><th>Retrieved</th><th>Licence</th></tr></thead>
        <tbody>${ix.sources.map((s) => html`<tr key=${s.id}><td><a href=${s.revision_url || s.url} target="_blank" rel="noopener">${s.title}</a></td><td>${s.type}</td><td>${s.revision || "–"}</td><td>${s.retrieved}</td><td>${s.licence}</td></tr>`)}</tbody></table>
      <p className="small muted">Licences: code <a href="https://github.com/baiyuxuan96/ita-art-atlas/blob/main/LICENSE" target="_blank" rel="noopener">MIT</a>; compiled data <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>, reusable with credit. Quoted excerpts and short biographies from Wikipedia stay under CC BY-SA 4.0; Wikidata is CC0. Basemap © Esri and © OpenStreetMap contributors. Portraits from Wikimedia Commons.</p>
    </div></div>`;
  }

  ReactDOM.createRoot(document.getElementById("root")).render(html`<${App} />`);
})();
