#!/usr/bin/env node
// k3endpt_even.js — ME-EVEN: universal exclusion of the 8 D_x=0 endpoint shapes
// of the K3328 EQ-LOW open core on the even-q0 band (K3329).
//
// Setting (inherited): k=3 type d class at even level q0 >= 4, center
// c = w0x/q0 in (0,1) irreducible (w0x odd), radius^2 M/q0^2, three upper-arc
// integer points. D_x = 0 means {x_p, x_q} = {x_min, x_max} (p = argmax v,
// q = argmin u, x_p > x_q), r is the middle-x point, g1 = x_r - x_q,
// g2 = x_p - x_r, X = g1+g2, z = X - (y_p + y_q), D_y = y_r - min(y_p,y_q).
//
// Necessary conditions (all universal, no q0 parity assumption except where
// noted; Case B (y_q > y_p) reduces to Case A by the mirror x -> -x, which
// swaps g1 <-> g2 and replaces d by y_q - y_p, keeping z, D_y, X invariant):
//   KEY  (from ME, RHS >= 0):  (g1 - D_y)(g2 - D_y) <= D_y*(2*D_y - z)
//   C1   (u_q <= u_r, Case A): D_y <= g1
//   C3   (v_p >= v_r, Case A): D_y - d <= g2
//   ME-A (radius elimination): d*[X*D_y + g1*(X-z)] = X*[D_y*(D_y+X-z) - g1*g2]
//   PAR  (y_q integer >= 1):   d >= 0, d === (X-z) mod 2, X - z - d >= 2
//   LOW  (y_p + y_q >= 2):     X - z >= 2
//   CONC (arc above chord):    d*g1 < D_y*X   (strict)
//   CEN  (center):             c = frac(X/2 + d*(X-z)/(2X)) in (0,1),
//                               denom(c) = q0 even >= 4, (q0/2) | g1, (q0/2) | g2
//                               (EQ-GAP2, K3328: q0 | 2g for every upper-arc
//                               pair x-distance g; q0=2 has no k=3 class, K3326)
//
// The 8 endpoint shapes of the K3328 open core (z, D_x, D_y) with D <= 3:
//   S1 (1,0,1) D=1   S2 (2,0,1) D=2   S3 (2,0,2) D=2   S4 (1,0,2) D=3
//   S5 (3,0,1) D=3   S6 (3,0,2) D=3   S7 (3,0,3) D=3   S8 (-1,0,1) D=3
//
// Modes:
//   candidates GMAX      — enumerate (g1,g2) with KEY (+C1) up to GMAX per
//                          shape; count ME-integer solutions and final
//                          survivors after all conditions. Expected 0
//                          survivors. The bounded part needs only
//                          g <= D_y + K <= 12; larger GMAX additionally
//                          cross-checks the U1/U2/U3 unbounded families
//                          (g1 = D_y; g2 = D_y; D_y=3 & g2 = 2) against the
//                          hand closed forms over a big range.
//   mecheck MMAX Q0MAX   — census of even-q0 k=3 type d classes; on every
//                          D_x=0 class verify ME-A + all conditions against
//                          the real points (Case B mirrored). Expected 0
//                          failures. Validates the implementation.
//   census MMAX Q0MAX    — full even-q0 census regression: D >= 4, violator
//                          list, compact per-z endpoint summary (class
//                          count and min D_y per z). Cross-checks
//                          K3326/K3328 published values.
//
// Deterministic; stdlib only. Usage: node k3endpt_even.js <mode> <args>
'use strict';
const fs = require('fs');
const path = require('path');
const OUT = path.resolve(__dirname, '..', 'outputs');

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function gcd3(a, b, c) { return gcd(gcd(a, b), c); }

// ---------------- shape table ----------------
const SHAPES = [
  { id: 'S1', z: 1, Dy: 1, D: 1 },
  { id: 'S2', z: 2, Dy: 1, D: 2 },
  { id: 'S3', z: 2, Dy: 2, D: 2 },
  { id: 'S4', z: 1, Dy: 2, D: 3 },
  { id: 'S5', z: 3, Dy: 1, D: 3 },
  { id: 'S6', z: 3, Dy: 2, D: 3 },
  { id: 'S7', z: 3, Dy: 3, D: 3 },
  { id: 'S8', z: -1, Dy: 1, D: 3 },
];

// Check all necessary conditions for one candidate (g1, g2) of shape (z, Dy).
// Returns {stage, dead} where stage names the first failed condition, or
// {stage: 'survivor', q0, c_num, c_den} when everything passes.
function checkCandidate(z, Dy, g1, g2) {
  const X = g1 + g2;
  // LOW: y_p + y_q = X - z >= 2
  if (X - z < 2) return { stage: 'low' };
  // KEY inequality (necessary; machine enumerates under it, re-verify)
  if ((g1 - Dy) * (g2 - Dy) > Dy * (2 * Dy - z)) return { stage: 'key' };
  // C1: D_y <= g1 (Case A)
  if (Dy > g1) return { stage: 'c1' };
  // ME-A: solve for d = num/den
  const den = X * Dy + g1 * (X - z);
  const num = X * (Dy * (Dy + X - z) - g1 * g2);
  if (den <= 0) return { stage: 'me-den' };
  if (num < 0) return { stage: 'me-neg' };
  if (num % den !== 0) return { stage: 'me-int' };
  const d = num / den;
  // PAR: d integer >= 0, parity, y_q = (X-z-d)/2 >= 1
  if (d % 2 !== (X - z) % 2) return { stage: 'par' };
  if (X - z - d < 2) return { stage: 'yq' };
  // C3: D_y - d <= g2
  if (Dy - d > g2) return { stage: 'c3' };
  // CONC: d*g1 < D_y*X (strict)
  if (d * g1 >= Dy * X) return { stage: 'conc' };
  // CEN: c = frac(X/2 + d*(X-z)/(2X)) = frac((X*X + d*(X-z)) / (2X))
  const tot = X * X + d * (X - z);
  const m = 2 * X;
  let cn = tot % m;
  if (cn < 0) cn += m;
  if (cn === 0) return { stage: 'cen0' };
  const g = gcd(cn, m);
  const cnum = cn / g, cden = m / g;
  if (cden % 2 !== 0) return { stage: 'cen-odd' };
  if (cden < 4) return { stage: 'cen-small' };
  const q0 = cden;
  if ((q0 / 2) % 1 !== 0) return { stage: 'cen-half' };
  if (g1 % (q0 / 2) !== 0 || g2 % (q0 / 2) !== 0) return { stage: 'gap2' };
  return { stage: 'survivor', q0, cnum, cden, d };
}

function candidatesMode(GMAX) {
  const per = [];
  for (const S of SHAPES) {
    let pairs = 0, meInt = 0, survivors = 0;
    const survDetail = [];
    const K = S.Dy * (2 * S.Dy - S.z);
    for (let g1 = Math.max(S.Dy, 2); g1 <= GMAX; g1++) {
      // g1 >= D_y by C1. Determine the g2 range allowed by KEY:
      //  factor1 = g1 - Dy (>= 0 here).
      const f1 = g1 - S.Dy;
      let lo2 = 2, hi2;
      if (f1 === 0) {
        hi2 = GMAX;                 // U1 line: g2 unbounded (key holds always)
      } else {
        // f1 >= 1: g2 = D_y (U2 point, key holds), g2 < D_y (U3, key holds),
        // and g2 in [D_y+1, D_y + floor(K/f1)] when K >= f1.
        hi2 = S.Dy;
        if (K >= f1) hi2 = S.Dy + Math.floor(K / f1);
        if (hi2 > GMAX) hi2 = GMAX;
      }
      for (let g2 = lo2; g2 <= hi2; g2++) {
        pairs++;
        const r = checkCandidate(S.z, S.Dy, g1, g2);
        if (r.stage === 'low' || r.stage === 'key' || r.stage === 'c1' || r.stage === 'me-int' || r.stage === 'me-neg' || r.stage === 'me-den') { /* not ME-integer */ }
        else meInt++;
        if (r.stage === 'survivor') {
          survivors++;
          if (survDetail.length < 20) survDetail.push({ g1, g2, d: r.d, q0: r.q0, c: r.cnum + '/' + r.cden });
        }
      }
    }
    per.push({ id: S.id, shape: [S.z, 0, S.Dy], D: S.D, K, pairs, meIntSolutions: meInt, survivors, survDetail });
  }
  return { mode: 'candidates', GMAX, shapes: per };
}

// ---------------- census core (verbatim port of K3326 k3evenq0.js) ----------------
function buildBuckets(mmax) {
  const xs = [], ys = [], ss = [];
  const ymax = Math.floor(Math.sqrt(mmax));
  for (let x = 0; x <= ymax; x++) {
    const x2 = x * x;
    for (let y = x; y <= ymax; y++) {
      const s = x2 + y * y;
      if (s > mmax) break;
      xs.push(x); ys.push(y); ss.push(s);
    }
  }
  const N = ss.length;
  const cnt = new Int32Array(mmax + 1);
  for (let i = 0; i < N; i++) cnt[ss[i]]++;
  const start = new Int32Array(mmax + 2);
  for (let s = 0; s <= mmax; s++) start[s + 1] = start[s] + cnt[s];
  const pos = start.slice(0, mmax + 1);
  const bx = new Int32Array(N), by = new Int32Array(N);
  for (let i = 0; i < N; i++) { const s = ss[i]; const p = pos[s]++; bx[p] = xs[i]; by[p] = ys[i]; }
  return { start, bx, by, mmax };
}
function repsOf(B, M) {
  const out = [];
  for (let i = B.start[M]; i < B.start[M + 1]; i++) {
    const x = B.bx[i], y = B.by[i];
    if (x === 0) { out.push([0, y], [0, -y], [y, 0], [-y, 0]); }
    else if (y === 0) { out.push([x, 0], [-x, 0], [0, x], [0, -x]); }
    else if (x === y) { out.push([x, x], [x, -x], [-x, x], [-x, -x]); }
    else { out.push([x, y], [x, -y], [-x, y], [-x, -y], [y, x], [y, -x], [-y, x], [-y, -x]); }
  }
  return out;
}
function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const T = ysort[0] + ysort[1];
  const S = Math.max(X, T);
  const b = xs.map((x, i) => x + ys[i]);
  const a = xs.map((x, i) => x - ys[i]);
  const Ufull = Math.max(...b) - Math.min(...a);
  const D = 2 * S - Ufull;
  let pi = 0; for (let i = 1; i < 3; i++) if (b[i] > b[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (a[i] < a[qi]) qi = i;
  const Dx = X - (xs[pi] - xs[qi]);
  const Dy = T - (ys[pi] + ys[qi]);
  const z = a[pi] - b[qi];
  const Dpred = 2 * Math.max(Dy, Dx + z) - z;
  return { X, T, D, Dx, Dy, z, Dpred, Ufull, pi, qi };
}

// Verify ME-A and all necessary conditions on a REAL D_x=0 class.
// pts: 3 upper-arc integer points; q0, w0x: class level and center numerator.
function endpointCheck(pts, q0, w0x) {
  // order by x
  const s = pts.slice().sort((p, r) => p[0] - r[0]);
  const q = s[0], r = s[1], p = s[2];   // q = x-min, p = x-max
  const X = p[0] - q[0];
  const g1 = r[0] - q[0], g2 = p[0] - r[0];
  const z = X - (p[1] + q[1]);
  const an = analyze(pts);
  // D_y from y_r vs min(y_p, y_q)
  const Dy = r[1] - Math.min(p[1], q[1]);
  if (Dy !== an.Dy) return { fail: 'dy-mismatch' };
  if (z !== an.z) return { fail: 'z-mismatch' };
  // Case A (y_p >= y_q) directly; Case B mirrored (swap gaps, d = y_q - y_p)
  let gg1, gg2, d;
  if (p[1] >= q[1]) { gg1 = g1; gg2 = g2; d = p[1] - q[1]; }
  else { gg1 = g2; gg2 = g1; d = q[1] - p[1]; }
  // ME-A
  const den = X * Dy + gg1 * (X - z);
  const num = X * (Dy * (Dy + X - z) - gg1 * gg2);
  if (den <= 0 || num < 0 || num % den !== 0) return { fail: 'me', X, z, Dy, gg1, gg2, d: num + '/' + den };
  const dme = num / den;
  if (dme !== d) return { fail: 'me-d', dme, d };
  // parity / y_low
  if (d % 2 !== (X - z) % 2) return { fail: 'par' };
  if (X - z - d < 2) return { fail: 'yq' };
  // C1 / C3 / CONC / KEY
  if (Dy > gg1) return { fail: 'c1' };
  if (Dy - d > gg2) return { fail: 'c3' };
  if (d * gg1 >= Dy * X) return { fail: 'conc' };
  if ((gg1 - Dy) * (gg2 - Dy) > Dy * (2 * Dy - z)) return { fail: 'key' };
  // CEN: frac(X/2 + d(X-z)/(2X)) must equal the center numerator exactly.
  // Case A frame = the class itself (center w0x/q0); Case B frame = the
  // mirrored class, whose center is (q0 - w0x)/q0 (mirror x -> -x maps the
  // class to the kx' = (q0-kx) mod q0 class with w0x' = q0 - w0x).
  const tot = X * X + d * (X - z);
  const m = 2 * X;
  let cn = tot % m; if (cn < 0) cn += m;
  const g = gcd(cn, m);
  const cnum = cn / g, cden = m / g;
  const wantNum = (p[1] >= q[1]) ? w0x : q0 - w0x;
  if (cnum !== wantNum || cden !== q0) return { fail: 'cen', c: cnum + '/' + cden, want: wantNum + '/' + q0 };
  // EQ-GAP2
  if (gg1 % (q0 / 2) !== 0 || gg2 % (q0 / 2) !== 0) return { fail: 'gap2' };
  return { ok: true, X, z, Dy, g1: gg1, g2: gg2, d, c: cnum + '/' + cden };
}

function censusCore(MMAX, Q0MAX, doEndpointCheck) {
  const B = buildBuckets(MMAX);
  let nclass = 0, idfail = 0, evenLowViol = 0, meFail = 0, condFail = 0, nEndpt = 0, nD45 = 0;
  const violators = []; const d45 = [];
  const endptHist = new Map(); // per-z endpoint summary, |z| <= 5 only (shape-relevant band)
  const perQ0 = new Map();
  for (let M = 5; M <= MMAX; M += 4) {
    const reps = repsOf(B, M);
    const upper = reps.filter(r => r[1] > 0);
    for (let q0 = 2; q0 <= Q0MAX; q0 += 2) {
      const map = new Map();
      for (const r of upper) {
        const kx = ((r[0] % q0) + q0) % q0, ky = ((r[1] % q0) + q0) % q0;
        if (ky !== 0) continue;
        if (!map.has(kx)) map.set(kx, []);
        map.get(kx).push(r);
      }
      for (const [kx, rs] of map) {
        if (gcd3(kx, 0, q0) !== 1) continue;
        if (rs.length !== 3) continue;
        const w0x = (q0 - kx) % q0;
        if (w0x === 0) continue;
        const pts = rs.map(r => [(r[0] + w0x) / q0, r[1] / q0]);
        if (!pts.every(p => Number.isInteger(p[0]) && Number.isInteger(p[1]))) continue;
        const an = analyze(pts);
        nclass++;
        if (an.Dpred !== an.D) idfail++;
        let st = perQ0.get(q0);
        if (!st) { st = { k3: 0, minD: Infinity, viol: 0 }; perQ0.set(q0, st); }
        st.k3++;
        if (an.D < st.minD) st.minD = an.D;
        if (an.D < 4) { evenLowViol++; if (violators.length < 50) violators.push({ M, q0, kx, w0x, pts, ...an }); }
        if (an.D <= 5) { nD45++; d45.push({ M, q0, kx, w0x, D: an.D, z: an.z, Dx: an.Dx, Dy: an.Dy }); }
        if (an.Dx === 0) {
          nEndpt++;
          if (Math.abs(an.z) <= 5) {
            let zs = endptHist.get(an.z);
            if (!zs) { zs = { n: 0, minDy: Infinity }; endptHist.set(an.z, zs); }
            zs.n++;
            if (an.Dy < zs.minDy) zs.minDy = an.Dy;
          }
          if (doEndpointCheck) {
            const ec = endpointCheck(pts, q0, w0x);
            if (ec.fail === 'me' || ec.fail === 'me-d' || ec.fail === 'dy-mismatch' || ec.fail === 'z-mismatch') meFail++;
            else if (ec.fail) condFail++;
            if (ec.fail && violators.length < 50 && M % 1000 === 1) violators.push({ M, q0, w0x, ec });
          }
        }
      }
    }
  }
  return {
    nclass, idfail, evenLowViol, meFail, condFail, nEndpt, nD45, d45,
    perQ0: [...perQ0.entries()].sort((a, b) => a[0] - b[0]).map(([q0, st]) => `q0=${q0}:k3=${st.k3},minD=${st.minD}`),
    endptZ: [...endptHist.entries()].sort((a, b) => a[0] - b[0]).map(([z, s]) => `z=${z}:n=${s.n},minDy=${s.minDy}`),
    violators: violators.slice(0, 20),
  };
}

function main() {
  const mode = process.argv[2] || 'candidates';
  const t0 = Date.now();
  let res;
  if (mode === 'candidates') {
    const GMAX = parseInt(process.argv[3] || '1000000', 10);
    res = candidatesMode(GMAX);
  } else if (mode === 'mecheck') {
    const MMAX = parseInt(process.argv[3] || '2000000', 10);
    const Q0MAX = parseInt(process.argv[4] || '48', 10);
    res = { mode: 'mecheck', MMAX, Q0MAX, ...censusCore(MMAX, Q0MAX, true) };
  } else if (mode === 'census') {
    const MMAX = parseInt(process.argv[3] || '10000000', 10);
    const Q0MAX = parseInt(process.argv[4] || '48', 10);
    res = { mode: 'census', MMAX, Q0MAX, ...censusCore(MMAX, Q0MAX, false) };
  } else {
    console.error('unknown mode ' + mode);
    process.exit(2);
  }
  res.elapsedSec = ((Date.now() - t0) / 1000) | 0;
  fs.mkdirSync(OUT, { recursive: true });
  const fname = `${mode}-${(process.argv[3] || '')}${mode !== 'candidates' ? '-' + (process.argv[4] || '') : ''}.json`.replace(/-+\.json$/, '.json');
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1));
  const brief = { ...res };
  if (brief.violators) brief.violators = brief.violators.length;
  console.log(JSON.stringify(brief));
}
main();
