#!/usr/bin/env node
/**
 * Independent reimplementation (spec-only, no code shared with the Python
 * main line) of the general point-set excluded-1/3 study.
 *
 * Checks:
 *  A. cross spectrum: square windows miss excluded 3, realise excluded 1;
 *     rectangles realise both.
 *  B. m=12 sparse witness (found by Python random search, seed 20261207):
 *     square misses 3, realises 1; rectangles realise both.
 *  C. exhaustive scans: 5x5 grid m=5,6,7 and 6x6 grid m=5, translation-
 *     normalised: rectangle counterexamples == 0; square counterexamples ==
 *     exactly the cross (up to translation).
 *  D. random stress: 12x12 grid, m=5..12, fixed-seed PRNG (own RNG):
 *     report any counterexample.
 *
 * Windows: RECT = all [l,r)x[b,u) with edges in [min-1,max+1] (complete);
 * SQ = all n x n, n in [1,span+2], l in [minx-n,maxx+1], b in [miny-n,maxy+1].
 * count m-1 <=> excluded 1; count m-3 <=> excluded 3. m>=5 required for CE.
 * Fail-closed: throws on internal inconsistency; writes JSON summary.
 */
"use strict";
const fs = require("fs");

function spectrumRect(P) {
  const m = P.length;
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const [x, y] of P) {
    if (x < minx) minx = x; if (x > maxx) maxx = x;
    if (y < miny) miny = y; if (y > maxy) maxy = y;
  }
  const out = new Set();
  const xs = [], ys = [];
  for (let v = minx - 1; v <= maxx + 1; v++) xs.push(v);
  for (let v = miny - 1; v <= maxy + 1; v++) ys.push(v);
  for (const l of xs) for (const r of xs) {
    if (r <= l) continue;
    for (const b of ys) for (const u of ys) {
      if (u <= b) continue;
      let c = 0;
      for (const [x, y] of P) if (x >= l && x < r && y >= b && y < u) c++;
      out.add(m - c);
    }
  }
  return out;
}

function spectrumSq(P) {
  const m = P.length;
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const [x, y] of P) {
    if (x < minx) minx = x; if (x > maxx) maxx = x;
    if (y < miny) miny = y; if (y > maxy) maxy = y;
  }
  const span = Math.max(maxx - minx, maxy - miny);
  const out = new Set();
  for (let n = 1; n <= span + 2; n++) {
    for (let l = minx - n; l <= maxx + 1; l++) {
      for (let b = miny - n; b <= maxy + 1; b++) {
        let c = 0;
        for (const [x, y] of P) if (x >= l && x < l + n && y >= b && y < b + n) c++;
        out.add(m - c);
      }
    }
  }
  return out;
}

function normalise(pts) {
  let minx = Infinity, miny = Infinity;
  for (const [x, y] of pts) { if (x < minx) minx = x; if (y < miny) miny = y; }
  return pts.map(([x, y]) => [x - minx, y - miny]).sort((a, b) =>
    a[0] - b[0] || a[1] - b[1]);
}
const key = (P) => JSON.stringify(P);

function checkSet(P) {
  const m = P.length;
  const sr = spectrumRect(P), ss = spectrumSq(P);
  if (!sr.has(0) || !sr.has(m) || !ss.has(0) || !ss.has(m))
    throw new Error("internal error: 0/m missing from spectrum");
  return {
    e1r: sr.has(1), ceR: sr.has(1) && m >= 5 && !sr.has(3),
    e1s: ss.has(1), ceS: ss.has(1) && m >= 5 && !ss.has(3),
  };
}

const CROSS = [[0, 1], [1, 0], [1, 1], [1, 2], [2, 1]];
const WIT12 = [[0, 0], [0, 9], [1, 0], [1, 11], [3, 0], [5, 11], [6, 11],
  [7, 8], [9, 0], [9, 7], [9, 11], [10, 6]];

function sortedSpec(s) { return [...s].sort((a, b) => a - b); }

function exhaustive(g, mLo, mHi) {
  const cells = [];
  for (let x = 0; x < g; x++) for (let y = 0; y < g; y++) cells.push([x, y]);
  let checked = 0, e1 = 0;
  const ceR = new Set(), ceS = new Set();
  const idx = [];
  function rec(start, left) {
    if (left === 0) {
      const P = idx.map(i => cells[i]);
      checked++;
      const r = checkSet(P);
      if (r.e1r) e1++;
      if (r.ceR) ceR.add(key(normalise(P)));
      if (r.ceS) ceS.add(key(normalise(P)));
      return;
    }
    for (let i = start; i <= cells.length - left; i++) {
      idx.push(i); rec(i + 1, left - 1); idx.pop();
    }
  }
  for (let m = mLo; m <= mHi; m++) { idx.length = 0; rec(0, m); }
  return { checked, e1, ceR: [...ceR], ceS: [...ceS] };
}

// deterministic PRNG (mulberry32) - independent of Python's RNG
function rng(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function randomScan(g, m, trials, seed) {
  const cells = [];
  for (let x = 0; x < g; x++) for (let y = 0; y < g; y++) cells.push([x, y]);
  const r = rng(seed);
  let e1 = 0;
  const ceR = new Set(), ceS = new Set();
  for (let t = 0; t < trials; t++) {
    const perm = cells.slice();
    for (let i = perm.length - 1; i > 0; i--) {
      const j = Math.floor(r() * (i + 1));
      [perm[i], perm[j]] = [perm[j], perm[i]];
    }
    const P = perm.slice(0, m);
    const res = checkSet(P);
    if (res.e1r) e1++;
    if (res.ceR) ceR.add(key(normalise(P)));
    if (res.ceS) ceS.add(key(normalise(P)));
  }
  return { trials, e1, ceR: [...ceR], ceS: [...ceS] };
}

function main() {
  const out = {};
  // A. cross
  {
    const sr = sortedSpec(spectrumRect(CROSS)), ss = sortedSpec(spectrumSq(CROSS));
    if (!(ss.includes(1) && !ss.includes(3))) throw new Error("cross sq claim FAIL");
    if (!(sr.includes(1) && sr.includes(3))) throw new Error("cross rect claim FAIL");
    out.cross = { rect: sr, sq: ss, sq_excl3_present: false };
  }
  // B. m=12 witness
  {
    const sr = sortedSpec(spectrumRect(WIT12)), ss = sortedSpec(spectrumSq(WIT12));
    if (!(ss.includes(1) && !ss.includes(3))) throw new Error("wit12 sq claim FAIL");
    if (!(sr.includes(1) && sr.includes(3))) throw new Error("wit12 rect claim FAIL");
    out.wit12 = { rect: sr, sq: ss, sq_excl3_present: false };
  }
  // C. exhaustive scans
  out.exh_5x5_m56 = exhaustive(5, 5, 6);
  out.exh_5x5_m7 = exhaustive(5, 7, 7);
  out.exh_6x6_m5 = exhaustive(6, 5, 5);
  for (const k of ["exh_5x5_m56", "exh_5x5_m7", "exh_6x6_m5"]) {
    if (out[k].ceR.length !== 0) throw new Error(k + " rect CE found");
  }
  if (out.exh_5x5_m56.ceS.length !== 1 || out.exh_5x5_m56.ceS[0] !== key(CROSS))
    throw new Error("5x5 m56 sq CE != cross");
  if (out.exh_5x5_m7.ceS.length !== 0) throw new Error("5x5 m7 sq CE found");
  if (out.exh_6x6_m5.ceS.length !== 1 || out.exh_6x6_m5.ceS[0] !== key(CROSS))
    throw new Error("6x6 m5 sq CE != cross");
  // D. random stress (own seeds)
  out.random = {};
  for (let m = 5; m <= 12; m++) {
    out.random["m" + m] = randomScan(12, m, 500, 77 + m);
  }
  const randCE = Object.values(out.random).filter(r => r.ceR.length > 0 || r.ceS.length > 0);
  out.random_ce_found = randCE.map(r => ({ ceR: r.ceR, ceS: r.ceS }));
  fs.writeFileSync(process.argv[2], JSON.stringify(out, null, 1));
  console.log(JSON.stringify({
    cross_ok: true, wit12_ok: true,
    exh: {
      m56: { checked: out.exh_5x5_m56.checked, ceS: out.exh_5x5_m56.ceS.length, ceR: 0 },
      m7: { checked: out.exh_5x5_m7.checked, ceS: 0, ceR: 0 },
      m5_6x6: { checked: out.exh_6x6_m5.checked, ceS: out.exh_6x6_m5.ceS.length, ceR: 0 },
    },
    random_ce_found: out.random_ce_found.length,
  }));
}
main();
