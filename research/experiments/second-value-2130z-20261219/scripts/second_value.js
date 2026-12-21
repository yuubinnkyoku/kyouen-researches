// second_value.js — census of the second value of D (nextBox) over the s>=6 domain
// (fast lane s11, 2130z session). Tests the conjecture
//   second(D) = min{minV, F4box},
//   F4 = {Pa@(s/2-2), Pa@p2, Pa@p1, Pb@p1, Pb@p3}   (corrected family; see README)
// on:
//   - rational domain B<=30, A<=130, s even in [6,16]  (526 spots, = 2040z new domain)
//   - integer family t in [4,120], s even >= 6        (60 spots, = 2040z family domain)
// K2680 recorded the F4 family as {Pa@(s/2-2), Pa@p1, Pa@p2, Pa@p3, Pb@p1} with
// box = M*2sin2phi*g(2phi-e); at t=15 the achiever set is
// {Pa@10, Pa@11, Pa@12, Pb@12, Pb@13} = {Pa@(s/2-2), Pa@p2, Pa@p1, Pb@p1, Pb@p3}
// and its box matches the SAME closed form exactly, so the set description in
// K2680 has a typo (Pa@p3 -> Pb@p3); the closed form is correct.
// All box/D/minV/F4 computations exact BigInt. Floats only for phi/e diagnostics.
// Deterministic: no timestamps, no randomness, fixed key order.

const { rung_coords, model_points, WD_core, mags, box5 } = require('./model.js');

function spotInfo(A, B) {
  const phi = Math.atan(B / A);
  const x = Math.PI / (2 * phi);
  const s = Math.round(x);
  if (Math.abs(x - Math.floor(x) - 0.5) < 1e-9) return null;
  if (s % 2 !== 0) return null;
  const k = s / 2 + 1;
  const ep = s * phi - Math.PI / 2;
  const e = Math.abs(ep);
  return { A, B, t: A / B, phi, s, k, ep, e, eps: ep >= 0 ? 1 : -1 };
}

function idxOf(type, r) { return 2 + 4 * (r - 1) + type; } // 0=Pa 1=Pb 2=Pc 3=Pd

// windowed exact enumeration of 5-subsets with box <= lim (u-min/u-max pair method)
function classifyEq(pts, lim) {
  const n = pts.length;
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
  const ord = [...Array(n).keys()].sort((a, b) => U[a] < U[b] ? -1 : U[a] > U[b] ? 1 : a - b);
  const found = new Map();
  for (let ii = 0; ii < n - 1; ii++) {
    const i = ord[ii];
    for (let jj = ii + 1; jj < n; jj++) {
      const j = ord[jj];
      const uspan = U[j] - U[i];
      if (uspan > lim) break;
      if (uspan < 0n) continue;
      const band = [];
      for (const p of ord) { if (U[p] >= U[i] && U[p] <= U[j]) band.push(p); }
      if (band.length < 5) continue;
      const rest = band.filter(p => p !== i && p !== j);
      for (let a = 0; a < rest.length - 2; a++) for (let b = a + 1; b < rest.length - 1; b++) for (let c = b + 1; c < rest.length; c++) {
        const s5 = [i, rest[a], rest[b], rest[c], j].sort((x, y) => x - y);
        const key = s5.join(',');
        if (found.has(key)) continue;
        let ulo = null, uhi = null, vlo = null, vhi = null;
        for (const p of s5) { const u = U[p], v = V[p]; if (ulo === null || u < ulo) ulo = u; if (uhi === null || u > uhi) uhi = u; if (vlo === null || v < vlo) vlo = v; if (vhi === null || v > vhi) vhi = v; }
        const box = (uhi - ulo > vhi - vlo) ? uhi - ulo : vhi - vlo;
        if (box <= lim) found.set(key, { idx: s5, box });
      }
    }
  }
  return { sets: [...found.values()] };
}

function bgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }

// F4 family and its 4 sign variants: {X@rF, X@p2, X@p1, Y@p1, Y@p3}, (X,Y) in
// {(Pa,Pb),(Pb,Pa),(Pc,Pd),(Pd,Pc)} — empirically the 4 second-value achievers.
function f4Variants(rF, p1, p2, p3) {
  const mk = (X, Y) => [idxOf(X, rF), idxOf(X, p2), idxOf(X, p1), idxOf(Y, p1), idxOf(Y, p3)].sort((a, b) => a - b);
  return [mk(0, 1), mk(1, 0), mk(2, 3), mk(3, 2)];
}

function studySpot(A, B) {
  const info = spotInfo(A, B);
  if (!info || info.s < 6) return null;
  const k = info.k, s = info.s;
  const rc = rung_coords(k, A, B);
  const pts = model_points(k, A, B);
  const [X, H, f, g] = mags(rc);
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const [W, D] = WD_core(xs, ys);
  const betas = [];
  for (let r = 0; r <= k; r++) betas.push(Math.abs(2 * r * info.phi - Math.PI / 2) > Math.abs(2 * r * info.phi - 3 * Math.PI / 2)
    ? Math.abs(2 * r * info.phi - 3 * Math.PI / 2) : Math.abs(2 * r * info.phi - Math.PI / 2));
  const p1 = s / 2;
  const cands = [s / 2 - 1, s / 2 + 1].filter(r => r >= 0 && r <= k);
  let p2, p3;
  if (cands.length === 2) { p2 = betas[cands[0]] < betas[cands[1]] ? cands[0] : cands[1]; p3 = p2 === cands[0] ? cands[1] : cands[0]; }
  else { p2 = cands[0]; p3 = cands[0]; }
  const DT = (g[p2] - f[p3] > g[p3] - f[p2]) ? g[p2] - f[p3] : g[p3] - f[p2];
  const DeqDT = D === DT;
  const minV = 2n * H[p3];
  // F4 family (s >= 6 => s/2-2 >= 1, rungs rF,p2,p1,p3 distinct)
  const rF = s / 2 - 2;
  const F4idx = f4Variants(rF, p1, p2, p3)[0];
  const F4box = box5(pts, F4idx);
  // second value within window 2*minV
  const sec = classifyEq(pts, 2n * minV);
  let second = null;
  for (const x of sec.sets) { if (x.box > DT) { if (second === null || x.box < second) second = x.box; } }
  const achievers = second === null ? [] : sec.sets.filter(x => x.box === second);
  const secondCount = achievers.length;
  const pred = F4box < minV ? F4box : minV; // min{minV, F4box}
  const M0 = H[0];
  const r18 = (v) => Number(v * 10n ** 18n / DT) / 1e18;
  // achiever structure: F4 4 variants?
  const expKeys = f4Variants(rF, p1, p2, p3).map(v => v.join(',')).sort();
  const gotKeys = achievers.map(a => a.idx.join(',')).sort();
  const achieversAreF4variants = secondCount === 4 && JSON.stringify(gotKeys) === JSON.stringify(expKeys);
  return {
    A, B, s, k, p1, p2, p3, eps: info.eps, e_over_phi: info.e / info.phi,
    D_eq_DT: DeqDT, minV_gt_D: minV > D,
    second_is_minV: second !== null && second === minV,
    second_is_F4: second !== null && second === F4box,
    second_eq_pred: second !== null && second === pred,
    F4_lt_minV: F4box < minV,
    achieversAreF4variants,
    secondCount,
    // closed-form check (hand-derived, see proof.md):
    //   ep>0: F4box = M*2sin(2phi)*g~(2phi-e)   (v-span; u-span = 2sin2phi*f~(2phi-e) < v-span)
    //   ep<0: F4box = M*2sin(3phi+e)*g~(phi)    (v-span; u-span = 2sin(3phi+e)*f~(phi) < v-span)
    formulaMatch: Math.abs(
      Number(F4box * 10n ** 18n / M0) / 1e18
      - (info.eps === 1
        ? 2 * Math.sin(2 * info.phi) * (Math.cos(2 * info.phi - info.e) + Math.sin(2 * info.phi - info.e))
        : 2 * Math.sin(3 * info.phi + info.e) * (Math.cos(info.phi) + Math.sin(info.phi)))
    ) <= 1e-12,
  };
}

function census() {
  const rows = [];
  const seen = new Set();
  for (let B = 1; B <= 30; B++) for (let A = B + 1; A <= 130; A++) {
    if (bgcd(BigInt(A), BigInt(B)) !== 1n) continue;
    const info0 = spotInfo(A, B);
    if (!info0 || info0.s < 6 || info0.s > 16) continue;
    seen.add(A + '/' + B);
    const r = studySpot(A, B);
    if (r) { r.domain = 'rational'; rows.push(r); }
  }
  for (let t = 4; t <= 120; t++) {
    const info0 = spotInfo(t, 1);
    if (!info0 || info0.s < 6) continue;
    if (seen.has(t + '/1')) {
      const row = rows.find(r => r.A === t && r.B === 1);
      if (row) row.domain = 'rational+family';
      continue;
    }
    seen.add(t + '/1');
    const r = studySpot(t, 1);
    if (r) { r.domain = 'family'; rows.push(r); }
  }
  const byS = {};
  for (const r of rows) {
    if (!byS[r.s]) byS[r.s] = { s: r.s, n: 0, nSecondPred: 0, nF4second: 0, nMinVsecond: 0, nF4ltMinV: 0,
      nEpPos: 0, nEpNeg: 0, nEpPosF4second: 0, nEpNegF4second: 0,
      maxEphi_minVsecond: 0, minEphi_F4second: 1,
      maxEphi_F4geMinV: 0, minEphi_F4ltMinV: 1,
      // ep>0-only threshold split (clean iff maxEphi_epos_minVsecond < minEphi_epos_F4second)
      maxEphi_epos_minVsecond: 0, minEphi_epos_F4second: 1 };
    const a = byS[r.s];
    a.n++;
    if (r.second_eq_pred) a.nSecondPred++;
    if (r.second_is_F4) { a.nF4second++; if (r.eps === 1) a.nEpPosF4second++; else a.nEpNegF4second++; if (r.e_over_phi < a.minEphi_F4second) a.minEphi_F4second = r.e_over_phi; }
    if (r.second_is_minV) { a.nMinVsecond++; if (r.e_over_phi > a.maxEphi_minVsecond) a.maxEphi_minVsecond = r.e_over_phi; }
    if (r.eps === 1) {
      if (r.second_is_minV && r.e_over_phi > a.maxEphi_epos_minVsecond) a.maxEphi_epos_minVsecond = r.e_over_phi;
      if (r.second_is_F4 && r.e_over_phi < a.minEphi_epos_F4second) a.minEphi_epos_F4second = r.e_over_phi;
    }
    if (r.F4_lt_minV) { a.nF4ltMinV++; if (r.e_over_phi < a.minEphi_F4ltMinV) a.minEphi_F4ltMinV = r.e_over_phi; }
    else { if (r.e_over_phi > a.maxEphi_F4geMinV) a.maxEphi_F4geMinV = r.e_over_phi; }
    if (r.eps === 1) a.nEpPos++; else a.nEpNeg++;
  }
  const F4formulaMaxErr = Math.max(...rows.map(r => r.formulaMatch ? 0 : 1));
  const allFormulaMatch = rows.every(r => r.formulaMatch);
  return {
    mode: 'census', generated_by: 'second_value.js',
    n: rows.length,
    allD_eq_DT: rows.every(r => r.D_eq_DT),
    allMinV_gt_D: rows.every(r => r.minV_gt_D),
    allSecondEqPred: rows.every(r => r.second_eq_pred),
    nSecondPred: rows.filter(r => r.second_eq_pred).length,
    nSecondIsMinV: rows.filter(r => r.second_is_minV).length,
    nSecondIsF4: rows.filter(r => r.second_is_F4).length,
    nF4ltMinV: rows.filter(r => r.F4_lt_minV).length,
    nF4ltMinV_epos: rows.filter(r => r.F4_lt_minV && r.eps === 1).length,
    nF4ltMinV_eneg: rows.filter(r => r.F4_lt_minV && r.eps === -1).length,
    secondIsF4_implies_F4ltMinV: rows.every(r => !r.second_is_F4 || r.F4_lt_minV),
    F4ltMinV_implies_secondIsF4: rows.every(r => !r.F4_lt_minV || r.second_is_F4),
    epneg_implies_minVsecond: rows.every(r => r.eps !== -1 || r.second_is_minV),
    eposF4ltMinV_implies_F4second: rows.every(r => !(r.eps === 1 && r.F4_lt_minV) || r.second_is_F4),
    allF4second_achieversAre4variants: rows.every(r => !r.second_is_F4 || r.achieversAreF4variants),
    allMinVsecond_count8: rows.every(r => !r.second_is_minV || r.secondCount === 8),
    // per-s clean threshold split among ep>0 spots: F4second ⟺ e/phi > tau_s
    byS_cleanSplit_epos: Object.values(byS).every(a => a.nEpPos === 0 || a.nEpPosF4second === 0 || a.maxEphi_epos_minVsecond < a.minEphi_epos_F4second),
    allFormulaMatch,
    byS: Object.values(byS),
    rows,
  };
}

if (!process.argv[2] || process.argv[2] === 'census') {
  const out = census();
  console.log(JSON.stringify(out, null, 1));
}

// ---------------- threshold mode ----------------
// For fixed even s, ep>0 branch: phi in (pi/(2s), pi/(2s-1)), e = s*phi - pi/2.
// F4box < minV ⟺ h(phi) = sin2phi*g~(2phi-e) - sin(2phi+e) < 0.
// Bisect the root tau_s (in e/phi units); verify h monotone decreasing on a grid.
function modeThreshold(smax) {
  const g = (x) => Math.cos(x) + Math.sin(x);
  const rows = [];
  for (let s = 6; s <= smax; s += 2) {
    const lo = Math.PI / (2 * s) + 1e-15, hi = Math.PI / (2 * s - 1) - 1e-15;
    const h = (phi) => {
      const e = s * phi - Math.PI / 2;
      return Math.sin(2 * phi) * g(2 * phi - e) - Math.sin(2 * phi + e);
    };
    // grid monotonicity check (201 points)
    let monoOK = true, hPrev = h(lo);
    for (let i = 1; i <= 200; i++) {
      const phi = lo + (hi - lo) * i / 200;
      const hv = h(phi);
      if (hv > hPrev + 1e-15) { monoOK = false; }
      hPrev = hv;
    }
    const hLo = h(lo), hHi = h(hi);
    if (hLo <= 0 || hHi >= 0) { rows.push({ s, root: null, monoOK, hLo, hHi }); continue; }
    // bisect
    let a = lo, b = hi;
    for (let i = 0; i < 80; i++) {
      const m = (a + b) / 2;
      if (h(m) > 0) a = m; else b = m;
    }
    const phiR = (a + b) / 2, eR = s * phiR - Math.PI / 2;
    rows.push({ s, root: eR / phiR, phiR, monoOK, hLo, hHi });
  }
  return { mode: 'threshold', smax, rows };
}

if (process.argv[2] === 'threshold') {
  console.log(JSON.stringify(modeThreshold(parseInt(process.argv[3])), null, 1));
}

// ---------------- crosscheck mode ----------------
// Join census rows with threshold roots: verify for every spot
//   second_is_F4 ⟺ (eps > 0 && e/phi > tau_s)   and   second_is_minV otherwise.
function modeCrosscheck() {
  const g = (x) => Math.cos(x) + Math.sin(x);
  function tauOf(s) {
    const lo = Math.PI / (2 * s) + 1e-15, hi = Math.PI / (2 * s - 1) - 1e-15;
    const h = (phi) => {
      const e = s * phi - Math.PI / 2;
      return Math.sin(2 * phi) * g(2 * phi - e) - Math.sin(2 * phi + e);
    };
    if (h(lo) <= 0 || h(hi) >= 0) return null;
    let a = lo, b = hi;
    for (let i = 0; i < 80; i++) {
      const m = (a + b) / 2;
      if (h(m) > 0) a = m; else b = m;
    }
    const phiR = (a + b) / 2;
    return (s * phiR - Math.PI / 2) / phiR;
  }
  const tauCache = {};
  const rows = census().rows;
  let allOK = true, nChecked = 0;
  for (const r of rows) {
    if (!(r.s in tauCache)) tauCache[r.s] = tauOf(r.s);
    const tau = tauCache[r.s];
    const expectF4 = r.eps === 1 && tau !== null && r.e_over_phi > tau;
    const ok = r.second_is_F4 === expectF4 && r.second_is_minV === !expectF4;
    if (!ok) allOK = false;
    nChecked++;
  }
  return { mode: 'crosscheck', n: nChecked, allOK };
}

if (process.argv[2] === 'crosscheck') {
  console.log(JSON.stringify(modeCrosscheck(), null, 1));
}
