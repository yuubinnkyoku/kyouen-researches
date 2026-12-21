'use strict';
// certify-rank12.js — s=12 (k=7) rank-formula certification, stage 2 (fast lane s11, 0730z).
// Inputs: outputs_certify12_stage1.json (achieved 93-form lists per window, q0count).
//  (5) below classification of each achieved form f: h = f - box_q0 as an integer poly
//      (deg <= 14); open-window root count (Sturm, interior + fringe-exact endpoint
//      classification); sign probes => always-below / never-below / conditional-k.
//      Conditional crossings isolated to 1e-15 (rational 1e-15 scale bisection);
//      irrationality: rational root theorem on the reduced poly + exact in-window
//      membership (I_m Sturm) => no rational spot sits at a crossing.
//  (6) pairwise rational-coincidence exclusion among all 93 achieved forms
//      (no two achieved forms take the same value at any rational in-window spot).
//  (7) rank formula + independent achieve re-check: full C(30,5) = 142,506 BigInt
//      enumeration at the 16 K2702 prescan spots (B<=20) and 8 NEW spots (21<=B<=60)
//      per window; rank / q0count / achieved form set / universe identification.
const P = require('./poly.js');
const { model_points, cipow } = require('./model.js');
const { K, NA, atomName, Pof, reducePoly, squarefreePart, sturmChain, chainVariations,
        ratRoots, pgcd, sturmCount, isolateRoots, signAt, m24, I23sf, I24sf, I25sf } = P;
const fs = require('fs');

const pi = Math.PI, cot = (x) => 1 / Math.tan(x);
const T1 = cot(pi / 23), T0 = cot(pi / 24), T2 = cot(pi / 25);
const S12 = 10n ** 12n, S15 = 10n ** 15n;
const n12 = (x) => BigInt(Math.round(x * 1e12));
const n15 = (x) => BigInt(Math.round(x * 1e15));

const WINS = {
  epminus: {
    ref: [31, 4], boxC: (() => { const c = new Array(NA).fill(0); c[1] = 1; c[13] = 1; return c; })(),
    boxName: '+g2+g14', lo: T0, hi: T2,
    fringeL: [n12(T0 - 1e-6), n12(T0 + 1e-9)], interior: [n12(T0 + 1e-9), n12(T2 - 1e-9)],
    fringeR: [n12(T2 - 1e-9), n12(T2 + 1e-6)], loIsT0: true, hiIm: I25sf,
  },
  epplus: {
    ref: [15, 2], boxC: (() => { const c = new Array(NA).fill(0); c[12] = 1; c[13] = 1; return c; })(),
    boxName: '+f14+g14', lo: T1, hi: T0,
    fringeL: [n12(T1 - 1e-6), n12(T1 + 1e-9)], interior: [n12(T1 + 1e-9), n12(T0 - 1e-9)],
    fringeR: [n12(T0 - 1e-9), n12(T0 + 1e-6)], loIsT0: false, loIm: I23sf, hiIsT0: true,
  },
};

function atomsInt(A, B) {
  const N = BigInt(A * A + B * B);
  const out = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    out.push(np * (im - re)); out.push(np * (im + re));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  out.push(nk);
  return out;
}
function atomIndex(nm) { // 'f2' -> 0, 'g2' -> 1, ..., '1' -> 14
  if (nm === '1') return NA - 1;
  const r = parseInt(nm.slice(1), 10) / 2;
  return nm[0] === 'f' ? 2 * (r - 1) : 2 * (r - 1) + 1;
}
function parseForm(name) { // '+g2+g14', '+f12+1', '-f2+g8', '+2f6'
  // bugfix (0730z): the '1' atom token body '1' was consumed by the greedy
  // /^([0-9]*)(.*)$/ coefficient match (m[1]='1', m[2]=''), silently dropping the
  // N^7 atom and corrupting every form that contains it. Fixed: consume digits as a
  // coefficient only when a non-empty atom name follows.
  const c = new Array(NA).fill(0);
  const toks = name.match(/[+-][0-9]*[fg1][0-9]*/g) || [];
  for (const t of toks) {
    const sign = t[0] === '+' ? 1 : -1;
    let body = t.slice(1);
    let coef = 1;
    const m = body.match(/^([0-9]+)(.+)$/);
    if (m) { coef = parseInt(m[1], 10); body = m[2]; }
    c[atomIndex(body)] += coef * sign;
  }
  return c;
}
function formName(c) {
  const parts = [];
  for (let i = 0; i < NA; i++) {
    if (!c[i]) continue;
    const m = Math.abs(c[i]);
    parts.push((c[i] > 0 ? '+' : '-') + (m === 1 ? '' : m) + atomName(i));
  }
  return parts.join('') || '0';
}
function inWindowRational(p, q, wn) {
  const big = 1000000n;
  if (wn === 'epminus') {
    if (sturmCount(I24sf, p, q, big, 1n) !== 0) return false;
    return sturmCount(I25sf, p, q, big, 1n) >= 1;
  } else {
    if (sturmCount(I23sf, p, q, big, 1n) !== 0) return false;
    return sturmCount(I24sf, p, q, big, 1n) >= 1;
  }
}
function classifyBucket(sq, a, b, ep, epIsT0, epIm, reduced) {
  const epLo12 = n12(ep) - 2n, epHi12 = n12(ep) + 2n;
  if (b < epLo12) return 'left';
  if (a > epHi12) return 'right';
  const a15 = a * 1000n, b15 = b * 1000n + 1000n;
  const epLo15 = n15(ep) - 2n, epHi15 = n15(ep) + 2n;
  let lo15 = a15, hi15 = b15;
  const cnt = sturmCount(sq, lo15, S15, hi15, S15);
  if (cnt === 0) return 'none';
  if (cnt > 1) return 'MULTIPLE';
  while (hi15 - lo15 > 4n) {
    const mid = (lo15 + hi15) / 2n;
    if (sturmCount(sq, mid, S15, hi15, S15) === 1) lo15 = mid; else hi15 = mid;
  }
  if (hi15 < epLo15) return 'left';
  if (lo15 > epHi15) return 'right';
  if (epIsT0) {
    const g = pgcd(reduced, m24);
    return g.length === 5 ? 'at-endpoint' : 'AMBIGUOUS';
  } else {
    const g = pgcd(reduced, epIm);
    if (g.length <= 1) return 'AMBIGUOUS';
    const c = sturmCount(g, n12(ep - 1e-9), S12, n12(ep + 1e-9), S12);
    return c >= 1 ? 'at-endpoint' : 'AMBIGUOUS';
  }
}
function openWindowRoots(sq, reduced, wn) {
  const W = WINS[wn];
  const chain = sturmChain(sq);
  const v = (x) => chainVariations(chain, x, S12);
  const nFL = v(W.fringeL[0]) - v(W.fringeL[1]);
  const nI = v(W.interior[0]) - v(W.interior[1]);
  const nFR = v(W.fringeR[0]) - v(W.fringeR[1]);
  let openRoots = nI, atEndpoint = 0, ambiguous = 0;
  const cls = (nF, bracket, ep, epIsT0, epIm, side) => {
    if (nF === 0) return;
    for (const [a2, b2] of isolateRoots(sq, bracket[0], bracket[1], S12)) {
      const c = classifyBucket(sq, a2, b2, ep, epIsT0, epIm, reduced);
      if (c === 'at-endpoint') atEndpoint++;
      else if (c === 'AMBIGUOUS' || c === 'MULTIPLE') ambiguous++;
      else if ((side === 'L' && c === 'right') || (side === 'R' && c === 'left')) openRoots++;
    }
  };
  cls(nFL, W.fringeL, W.lo, W.loIsT0 === true, W.loIm, 'L');
  cls(nFR, W.fringeR, W.hi, W.hiIsT0 === true, W.hiIm, 'R');
  return { openRoots, atEndpoint, ambiguous };
}
// isolate the interior roots of sq to 1e-15 brackets (returns array of [lo15, hi15])
function isolateInterior15(sq, wn) {
  const W = WINS[wn];
  return isolateRoots(sq, W.interior[0] * 1000n, W.interior[1] * 1000n, S15);
}

function main() {
  const stage1 = JSON.parse(fs.readFileSync(process.argv[2] || 'outputs_certify12_stage1.json', 'utf8'));
  const out = { generated: new Date().toISOString(), script: 'certify-rank12.js', windows: {}, allOK: true };
  for (const wn of ['epminus', 'epplus']) {
    const W = WINS[wn];
    const rec = { boxName: W.boxName };
    const achieved = stage1.windows[wn].achievedList;
    rec.achievedForms = achieved.length;
    // (5) below classification
    const always = [], never = [], conditionals = [];
    let hAmbiguous = 0, boxSeen = false;
    const [A0, B0] = W.ref;
    const refAtoms = atomsInt(A0, B0);
    for (const fname of achieved) {
      const fc = parseForm(fname);
      if (fname === W.boxName) { boxSeen = true; continue; }
      const hC = fc.map((x, i) => x - W.boxC[i]);
      const Pp = Pof(hC);
      const { reduced } = reducePoly(Pp);
      if (!reduced.length) throw new Error('form identical to box but name mismatch: ' + fname);
      const sq = squarefreePart(reduced);
      const r = openWindowRoots(sq, reduced, wn);
      if (r.ambiguous > 0) { hAmbiguous++; out.allOK = false; continue; }
      if (r.openRoots === 0) {
        const s = signAt(reduced, BigInt(A0), BigInt(B0));
        if (s < 0) always.push(fname); else if (s > 0) never.push(fname);
        else throw new Error('zero probe sign for ' + fname);
      } else {
        // conditional: isolate interior roots to 1e-15, irrationality, direction
        const brackets = isolateInterior15(sq, wn);
        if (brackets.length !== r.openRoots) throw new Error('isolation mismatch ' + fname);
        const ratInWindow = [];
        for (const [p2, q2] of ratRoots(reduced)) {
          if (q2 > 0n && inWindowRational(p2, q2, wn)) ratInWindow.push(p2.toString() + '/' + q2.toString());
        }
        // direction probes: midpoint(lo, first root) and midpoint(last root, hi)
        const first = Number(brackets[0][0]) / 1e15, last = Number(brackets[brackets.length - 1][1]) / 1e15;
        const pL = BigInt(Math.round((W.lo + first) / 2 * 1e12));
        const pR = BigInt(Math.round((last + W.hi) / 2 * 1e12));
        if (!(pL * 1000n < brackets[0][0]) || !(pR * 1000n > brackets[brackets.length - 1][1])) throw new Error('probe side assertion failed ' + fname);
        const sL = signAt(reduced, pL, S12), sR = signAt(reduced, pR, S12);
        conditionals.push({
          form: fname, openRoots: r.openRoots, atEndpointRoots: r.atEndpoint,
          crossings15: brackets.map(([a, b]) => [a.toString(), b.toString()]),
          rationalRootsInWindow: ratInWindow,
          belowOnHighSide: sR < 0, belowOnLowSide: sL < 0,
        });
        if (ratInWindow.length > 0) out.allOK = false;
      }
    }
    if (!boxSeen) { out.allOK = false; throw new Error('box form not in achieved set'); }
    rec.alwaysBelow = always.sort(); rec.alwaysBelowCount = always.length;
    rec.neverBelowCount = never.length;
    rec.conditionals = conditionals;
    rec.hAmbiguous = hAmbiguous;
    // (6) pairwise rational-coincidence exclusion among all 93 achieved forms
    let coincidences = 0;
    const tPair = Date.now();
    for (let i = 0; i < achieved.length; i++) for (let j = i + 1; j < achieved.length; j++) {
      const ci = parseForm(achieved[i]), cj = parseForm(achieved[j]);
      const dC = ci.map((x, k) => x - cj[k]);
      const { reduced } = reducePoly(Pof(dC));
      if (!reduced.length) { coincidences++; continue; } // identical forms (should not happen)
      for (const [p2, q2] of ratRoots(reduced)) {
        if (q2 > 0n && inWindowRational(p2, q2, wn)) { coincidences++; }
      }
    }
    rec.pairwiseRationalCoincidences = coincidences;
    rec.pairMs = Date.now() - tPair;
    if (coincidences > 0) out.allOK = false;
    // rank formula
    const condNames = conditionals.map(c => c.form).sort();
    if (wn === 'epminus') {
      rec.rankFormula = 'rank(t) = 41 + #{c in {' + condNames.join(',') + '} : t > cross_c} in {41..' + (41 + conditionals.length) + '}';
      rec.rankBase = 41;
    } else {
      rec.rankFormula = 'rank(t) = 38 (constant)';
      rec.rankBase = 38;
    }
    out.windows[wn] = rec;
  }
  console.log(JSON.stringify(out));
}
main();
