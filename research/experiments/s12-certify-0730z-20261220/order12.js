'use strict';
// order12.js — s=12 (k=7) coordinate-order invariance (fast lane s11, 0730z, S12-CERTIFY step 1).
// The 30 model points have u = x-y and v = x+y coordinates equal (as multisets) to the
// 30 signed atoms (+-a_i, i = 0..14) — K2701 GEN-K-ATOMID [PROVED], machine-checked in
// certify12.js. The relative order of the 30 u-coords (resp. v-coords) over the window is
// governed by the signs of the C(30,2) = 435 signed-atom pair-difference forms
//   P(t) = (1+t^2)^7 * (s_a * a_p - s_b * a_q) in Z[t], deg <= 14.
// If no P has a root in the OPEN window, the coordinate order is window-invariant
// => per-subset u/v extremes are fixed points => us/vs are fixed forms (certify core).
//
// Windows (K2685 QG pin): ep-: t in (t0, t2) = (cot(pi/24), cot(pi/25));
//                         ep+: t in (t1, t0) = (cot(pi/23), cot(pi/24)).
// Root counting is EXACT (Sturm over Q, squarefree part). For each form and window we count
// roots in three rational sub-intervals (float-derived, margins 1e-6 / 1e-9 are far above
// float error ~1e-15):
//   fringeL = (lo - 1e-6, lo + 1e-9)   interior = (lo + 1e-9, hi - 1e-9)   fringeR = (hi - 1e-9, hi + 1e-6)
// interior > 0  => ORDER VIOLATION (root strictly inside the open window).
// fringe roots are isolated at 1e-12 (refined to 1e-15 if needed) and classified:
//   strictly inside the open window => violation; at the endpoint exactly
//   (t0: m24 | P, m24 = minpoly of cot(pi/24); t1/t2: gcd(P, I_m sf) has a root in the
//   1e-9 fringe around the endpoint, I_m = Im((t+i)^m)) => benign (open window);
//   outside => benign. Ambiguous (within 1e-15 of the endpoint, not at it) => alarm.
const P = require('./poly.js');
const { K, NA, atomName, Pof, reducePoly, squarefreePart, sturmChain, chainVariations,
        ratRoots, pgcd, sturmCount, isolateRoots, m24, I23sf, I24sf, I25sf } = P;

const pi = Math.PI, cot = (x) => 1 / Math.tan(x);
const T1 = cot(pi / 23), T0 = cot(pi / 24), T2 = cot(pi / 25);
const S12 = 10n ** 12n, S15 = 10n ** 15n;
const n12 = (x) => BigInt(Math.round(x * 1e12));
const n15 = (x) => BigInt(Math.round(x * 1e15));

const WINS = {
  epminus: {
    lo: T0, hi: T2, loName: 'cot(pi/24)', hiName: 'cot(pi/25)',
    fringeL: [n12(T0 - 1e-6), n12(T0 + 1e-9)],
    interior: [n12(T0 + 1e-9), n12(T2 - 1e-9)],
    fringeR: [n12(T2 - 1e-9), n12(T2 + 1e-6)],
    loIsT0: true, hiIm: I25sf, hiM: 25,
  },
  epplus: {
    lo: T1, hi: T0, loName: 'cot(pi/23)', hiName: 'cot(pi/24)',
    fringeL: [n12(T1 - 1e-6), n12(T1 + 1e-9)],
    interior: [n12(T1 + 1e-9), n12(T0 - 1e-9)],
    fringeR: [n12(T0 - 1e-9), n12(T0 + 1e-6)],
    loIsT0: false, loIm: I23sf, loM: 23, hiIsT0: true,
  },
};

// classify a fringe root bucket [a,b] (1e-12 scale) against endpoint ep (float)
// returns 'inside' | 'at-endpoint' | 'outside' | 'AMBIGUOUS'
function classifyBucket(sq, a, b, ep, epIsT0, epIm, reduced) {
  const epLo12 = n12(ep) - 2n, epHi12 = n12(ep) + 2n;
  if (b < epLo12) return 'left';
  if (a > epHi12) return 'right';
  // overlaps the endpoint 1e-12 neighborhood: refine to 1e-15
  const a15 = a * 1000n, b15 = b * 1000n + 1000n;
  const epLo15 = n15(ep) - 2n, epHi15 = n15(ep) + 2n;
  let lo15 = a15, hi15 = b15;
  // bisect the 1e-15 bucket around the endpoint
  const cnt = sturmCount(sq, lo15, S15, hi15, S15);
  if (cnt === 0) return 'none';
  if (cnt > 1) return 'MULTIPLE';
  while (hi15 - lo15 > 4n) {
    const mid = (lo15 + hi15) / 2n;
    if (sturmCount(sq, mid, S15, hi15, S15) === 1) lo15 = mid; else hi15 = mid;
  }
  if (hi15 < epLo15) return 'left';
  if (lo15 > epHi15) return 'right';
  // within 1e-15 of the endpoint: decide "at endpoint" exactly
  if (epIsT0) {
    const g = pgcd(reduced, m24);
    return g.length === 5 ? 'at-endpoint' : 'AMBIGUOUS';
  } else {
    const g = pgcd(reduced, epIm);
    if (g.length <= 1) return 'AMBIGUOUS';
    // does the gcd have a root in the 1e-9 fringe around ep?
    const c = sturmCount(g, n12(ep - 1e-9), S12, n12(ep + 1e-9), S12);
    return c >= 1 ? 'at-endpoint' : 'AMBIGUOUS';
  }
}

function main() {
  const out = { generated: new Date().toISOString(), script: 'order12.js', windows: {}, forms: [], allOK: true };
  // startup soundness: endpoint polys have no rational roots near the windows
  const rr23 = ratRoots(I23sf), rr24 = ratRoots(I24sf), rr25 = ratRoots(I25sf);
  out.endpointRationalRoots = { I23sf: rr23.map(String), I24sf: rr24.map(String), I25sf: rr25.map(String) };
  // 30 signed atoms, C(30,2) = 435 pairs
  const signed = [];
  for (let i = 0; i < NA; i++) for (const s of [1, -1]) signed.push({ s, i });
  const pairs = [];
  for (let p2 = 0; p2 < 30; p2++) for (let q2 = p2 + 1; q2 < 30; q2++) pairs.push([signed[p2], signed[q2]]);
  out.pairsTotal = pairs.length;
  let violations = 0, fringeAtEndpoint = 0, ambiguous = 0, maxDeg = 0;
  const tStart = Date.now();
  for (let idx = 0; idx < pairs.length; idx++) {
    const [a, b] = pairs[idx];
    const c = new Array(NA).fill(0);
    if (a.i === b.i) c[a.i] = 2 * a.s;
    else { c[a.i] = a.s; c[b.i] = -b.s; }
    const name = (a.s > 0 ? '+' : '-') + atomName(a.i) + '|' + (b.s > 0 ? '+' : '-') + atomName(b.i);
    const Pp = Pof(c);
    const { reduced } = reducePoly(Pp);
    if (!reduced.length) { out.forms.push({ name, zero: true }); continue; }
    const sq = squarefreePart(reduced);
    maxDeg = Math.max(maxDeg, sq.length - 1);
    const chain = sturmChain(sq);
    const rec = { name, deg: sq.length - 1, roots: {} };
    for (const [wn, W] of Object.entries(WINS)) {
      const v = (x) => chainVariations(chain, x, S12);
      const vFLa = v(W.fringeL[0]), vFLb = v(W.fringeL[1]);
      const vIa = v(W.interior[0]), vIb = v(W.interior[1]);
      const vFRa = v(W.fringeR[0]), vFRb = v(W.fringeR[1]);
      const nFL = vFLa - vFLb, nI = vIa - vIb, nFR = vFRa - vFRb;
      rec.roots[wn] = { fringeL: nFL, interior: nI, fringeR: nFR };
      if (nI > 0) { violations++; rec.roots[wn].VIOLATION = true; }
      // fringe classification
      const classifySide = (nF, bracket, ep, epIsT0, epIm, side) => {
        if (nF === 0) return;
        const buckets = isolateRoots(sq, bracket[0], bracket[1], S12);
        for (const [a2, b2] of buckets) {
          const cls = classifyBucket(sq, a2, b2, ep, epIsT0, epIm, reduced);
          rec.roots[wn][side + 'Class'] = (rec.roots[wn][side + 'Class'] || []).concat(cls);
          if (cls === 'at-endpoint') fringeAtEndpoint++;
          else if (cls === 'AMBIGUOUS' || cls === 'MULTIPLE') { ambiguous++; rec.roots[wn].AMBIGUOUS = true; }
          else if ((side === 'fringeL' && cls === 'right') || (side === 'fringeR' && cls === 'left')) {
            // strictly inside the open window
            violations++; rec.roots[wn].VIOLATION = true;
          }
        }
      };
      classifySide(nFL, W.fringeL, W.lo, W.loIsT0 === true, W.loIm, 'fringeL');
      classifySide(nFR, W.fringeR, W.hi, W.hiIsT0 === true, W.hiIm, 'fringeR');
    }
    out.forms.push(rec);
    if ((idx + 1) % 87 === 0) console.error('  order12: ' + (idx + 1) + '/' + pairs.length + ' forms (' + (Date.now() - tStart) + 'ms)');
  }
  for (const wn of Object.keys(WINS)) {
    out.windows[wn] = {
      interiorRootForms: out.forms.filter(f => f.roots && f.roots[wn] && f.roots[wn].VIOLATION).map(f => f.name),
      fringeAtEndpointForms: out.forms.filter(f => f.roots && f.roots[wn] &&
        Object.values(f.roots[wn]).flat ? false : false).length, // placeholder, computed below
    };
    const atEp = [];
    for (const f of out.forms) {
      if (!f.roots || !f.roots[wn]) continue;
      const r = f.roots[wn];
      const classes = [].concat(r.fringeLClass || [], r.fringeRClass || []);
      if (classes.includes('at-endpoint')) atEp.push(f.name);
    }
    out.windows[wn].fringeAtEndpointForms = atEp;
    out.windows[wn].interiorRootCount = out.windows[wn].interiorRootForms.length;
  }
  out.maxSqDeg = maxDeg;
  out.violations = violations;
  out.fringeAtEndpoint = fringeAtEndpoint;
  out.ambiguous = ambiguous;
  out.allOK = violations === 0 && ambiguous === 0;
  out.elapsedMs = Date.now() - tStart;
  console.log(JSON.stringify(out));
}
main();
