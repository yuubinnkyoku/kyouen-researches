// K8269 kit verification battery.
//   node verify_battery.js 1e5     -> G1+G2+G3 (small-range gates)
//   node verify_battery.js 1e7     -> G4 (census checkpoints vs published)
//   node verify_battery.js 3e7     -> G5 (extension beyond 1e7)
//   node verify_battery.js full    -> all gates, writes verify_report.json
'use strict';
const fm = require('./factor_mult.js');
const cw = require('./combo_windows.js');

function gate(name, fn) {
  const t0 = Date.now();
  const r = fn();
  const pass = r.pass;
  console.log((pass ? "PASS" : "FAIL") + " " + name + " (" + (Date.now() - t0) + "ms) " + (r.detail || ""));
  return { name, pass, detail: r.detail || "", ms: Date.now() - t0, data: r.data || null };
}

// direct canonical brute (independent of diff_brute.js implementation)
function bruteCensus(Smax) {
  const mult = new Map();
  for (let s = 3; s <= Smax; s++) {
    const half = Math.floor((s - 1) / 2);
    let cnt = 0;
    for (let a1 = 0; a1 <= half; a1++) {
      const t = 2 * a1 * (s - a1) + 2;
      const disc = s * s - 4 * t;
      if (disc < 0) continue;
      let r = Math.floor(Math.sqrt(disc));
      while (r * r > disc) r--;
      while ((r + 1) * (r + 1) <= disc) r++;
      if (r * r !== disc) continue;
      for (const c of [(s + r) / 2, (s - r) / 2]) {
        if (Number.isInteger(c) && c > a1 && c <= half) cnt++;
      }
    }
    if (cnt > 0) mult.set(s, cnt);
  }
  return mult;
}

function runSmall(S) {
  const results = [];
  // G1: formula census vs fast_census (root-class), all s <= S
  results.push(gate("G1 formula-vs-rootclass s<=" + S, () => {
    const fc = require('./fast_census.js');
    const { solutions, mult } = fc.enumerate(S);
    const fr = fm.census(S, { dump: true });
    let bad = 0, ex = [];
    for (const [s, d] of fr.dump) {
      const m = mult.get(s) || 0;
      if (m !== d.mult) { bad++; if (ex.length < 5) ex.push([s, m, d.mult]); }
    }
    for (const s of mult.keys()) {
      const d = fr.dump.get(s);
      if (!d || d.mult !== mult.get(s)) { bad++; if (ex.length < 5) ex.push([s, mult.get(s), d ? d.mult : -1]); }
    }
    return { pass: bad === 0, detail: "T=" + solutions.length + "/" + fr.T + " N=" + mult.size + "/" + fr.N + " mismatches=" + bad + (ex.length ? " ex=" + JSON.stringify(ex) : ""), data: { T: fr.T, N: fr.N } };
  }));
  // G2: constructive combo system vs census solution sets, all spans <= S
  results.push(gate("G2 combo-windows-vs-census s<=" + S, () => {
    const fc = require('./fast_census.js');
    const { solutions, mult } = fc.enumerate(S);
    const byS = new Map();
    for (const sol of solutions) { let a = byS.get(sol.s); if (!a) { a = []; byS.set(sol.s, a); } a.push(sol); }
    const fr = fm.census(S, { dump: true });
    const piMemo = new Map();
    const origPE = cw.primeElementAbove;
    cw.primeElementAbove = (p) => { const k = p.toString(); if (!piMemo.has(k)) piMemo.set(k, origPE(p)); return piMemo.get(k); };
    let checked = 0, bad = 0, autoViol = 0, comboBad = 0, ex = [];
    let totalCombos = 0, totalHits = 0, totalLosers = 0, totalSelfConj = 0;
    for (const [s, d] of fr.dump) {
      if (d.mult === 0) continue;
      const r = cw.spanCombos(s, BigInt(s * s + 8), d.f);
      checked++;
      totalCombos += r.combos; totalHits += r.hits.length; totalLosers += r.losers; totalSelfConj += r.selfConj;
      // combo bookkeeping: hits = (D - S)/2, selfConj losers = S
      const D = r.combos, Sh = r.selfConj;
      if (r.hits.length !== (D - Sh) / 2) { comboBad++; if (ex.length < 5) ex.push(["comboCount", s, r.hits.length, (D - Sh) / 2]); }
      // solution set equality
      const censusSet = new Set((byS.get(s) || []).map(x => x.a1 + "," + x.a2));
      const comboSet = new Set(r.hits.map(h => h.a1.toString() + "," + h.a2.toString()));
      if (censusSet.size !== comboSet.size || ![...censusSet].every(k => comboSet.has(k))) {
        bad++; if (ex.length < 5) ex.push(["set", s, [...censusSet], [...comboSet]]);
      }
      // automatic window conditions (theorem): must never be violated
      for (const h of r.hits) {
        const X = h.X, W = h.W, ss = BigInt(s);
        if (W % 2n !== 0n) autoViol++;
        if (W < X - ss) autoViol++;
        if (!(X > ss && X < 2n * ss)) autoViol++;
        if (h.u < 1n || h.a2 < h.u || h.a1 < 0n || h.a2 > BigInt(Math.floor((s - 1) / 2))) autoViol++;
        if (X * X - 2n * W * W !== BigInt(s * s + 8)) autoViol++;
      }
    }
    cw.primeElementAbove = origPE;
    return { pass: bad === 0 && autoViol === 0 && comboBad === 0,
      detail: "spans=" + checked + " combos=" + totalCombos + " hits=" + totalHits + " losers=" + totalLosers + " selfConj=" + totalSelfConj +
        " setMismatch=" + bad + " autoViol=" + autoViol + " comboBad=" + comboBad + (ex.length ? " ex=" + JSON.stringify(ex.slice(0, 3)) : "") };
  }));
  // G3: direct canonical brute vs formula, all s <= min(S, 20000)
  const SB = Math.min(S, 20000);
  results.push(gate("G3 brute-vs-formula s<=" + SB, () => {
    const bm = bruteCensus(SB);
    const fr = fm.census(SB, { dump: true });
    let bad = 0, ex = [];
    for (const [s, d] of fr.dump) {
      const b = bm.get(s) || 0;
      if (b !== d.mult) { bad++; if (ex.length < 5) ex.push([s, b, d.mult]); }
    }
    for (const s of bm.keys()) if ((fr.dump.get(s) || { mult: 0 }).mult !== bm.get(s)) { bad++; if (ex.length < 5) ex.push([s, bm.get(s), fr.dump.get(s)]); }
    return { pass: bad === 0, detail: "bruteT=" + [...bm.values()].reduce((a, b) => a + b, 0) + " mismatches=" + bad + (ex.length ? " ex=" + JSON.stringify(ex) : "") };
  }));
  return results;
}

function runCensus(S, published) {
  const results = [];
  results.push(gate("G4/G5 formula-census s<=" + S, () => {
    const r = fm.census(S, { checkpoints: [2000, 10000, 50000, 100000, 1000000, 10000000, 30000000, S] });
    const det = [];
    let pass = true;
    if (published) {
      // published checkpoints (K8267/K8268, from the root-class census)
      const pubT = { 2000: 492, 10000: 2480 };
      for (const [S2, T2] of Object.entries(pubT)) {
        const c = r.cp.find(c => c.S === Number(S2));
        if (!c || c.T !== T2) { pass = false; det.push("T(" + S2 + ")=" + (c ? c.T : "?") + " != " + T2); }
      }
      const pubMu = { 50000: 0.2478, 1000000: 0.24788, 10000000: 0.24795 };
      for (const [S2, m] of Object.entries(pubMu)) {
        const c = r.cp.find(c => c.S === Number(S2));
        if (!c || Math.abs(c.mu_rho - m) > 5e-5) { pass = false; det.push("mu(" + S2 + ")=" + (c ? c.mu_rho.toFixed(5) : "?") + " != " + m); }
      }
      const pubN = { 10000: 0.1622, 1000000: 0.1303, 10000000: 0.1199 };
      for (const [S2, v] of Object.entries(pubN)) {
        const c = r.cp.find(c => c.S === Number(S2));
        if (!c || Math.abs(c.N / c.S - v) > 5e-5) { pass = false; det.push("N/S(" + S2 + ")=" + (c ? (c.N / c.S).toFixed(4) : "?") + " != " + v); }
      }
      // published first occurrences (K8268 item): all must match; 3@915 is the erratum
      const pub = { 4: 309, 5: 6984, 6: 11319, 8: 14487, 9: 149365, 10: 2248083, 12: 32031, 16: 103465, 18: 2416377, 20: 3250335, 24: 1352568, 32: 912597 };
      for (const [m, s] of Object.entries(pub)) {
        if (r.firstOcc.get(Number(m)) !== s) { pass = false; det.push("first(" + m + ")=" + r.firstOcc.get(Number(m)) + " != " + s); }
      }
      if (r.firstOcc.get(3) !== 915) { pass = false; det.push("first(3)=" + r.firstOcc.get(3) + " != 915 (erratum value)"); }
    }
    const fo = [...r.firstOcc.entries()].sort((a, b) => a[0] - b[0]);
    return { pass, detail: "T=" + r.T + " N=" + r.N + " maxMult=" + r.maxMult +
      " firstOcc=" + fo.map(([m, s]) => m + "@" + s).join(",") + " " + det.join("; "),
      data: { Smax: r.Smax, T: r.T, N: r.N, maxMult: r.maxMult, firstOcc: Object.fromEntries(fo), multCount: Object.fromEntries([...r.multCount.entries()].sort((a, b) => a[0] - b[0])), cp: r.cp, timings: r.timings } };
  }));
  return results;
}

if (require.main === module) {
  const mode = process.argv[2] || "full";
  const all = [];
  if (mode === "1e5" || mode === "full") all.push(...runSmall(100000));
  if (mode === "1e7" || mode === "full") all.push(...runCensus(10000000, true));
  if (mode === "3e7" || mode === "full") all.push(...runCensus(30000000, false));
  const summary = { all: all.every(g => g.pass), gates: all };
  console.log("ALL " + (summary.all ? "PASS" : "FAIL"));
  if (process.argv[3] === "json") {
    require('fs').writeFileSync(process.argv[4] || "verify_report.json", JSON.stringify(summary, null, 1));
    console.log("written " + (process.argv[4] || "verify_report.json"));
  }
}
