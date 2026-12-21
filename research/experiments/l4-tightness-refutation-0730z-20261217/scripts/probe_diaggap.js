#!/usr/bin/env node
// probe_diaggap.js — 2026-12-17 0730z session (high-speed lane s11), v2
// Full census after the discovery of the slack-2 counterexample
// (q0=3, M=576665: ncut5=153, ndiagMin=300=2n-6, refuting the class-level
//  "ndiagMin <= 2n-8" / slack>=4 claim of the 0530z addendum).
//
// Measurements on the wide corpus (odd q0=3..33, M<=1e6, both M parities):
//  (1) L4 slack histogram: s = 2n-4-ndiagMin (odd-M classes). L4 (proven): s>=0.
//      -8 lemma claimed s>=4: FALSE (s=2 exists). Record full histogram + all
//      classes with s<=4 (s==2: refuters of -8; s==4: equality cases).
//  (2) diagSlack histogram: d-n for odd-M classes (conjecture d>=n+2) and
//      even-M classes (conjecture d>=n+1, equivalent to -6 lemma for odd M
//      via the doubling map; the D-image of the M=576665 class has d-n=1).
//  (3) For every class with s<=4: full detail (points, w0, symmetry flags,
//      minimizing subsets, span-optimal subset analysis).
//  (4) -6 negation config census: classes where some span-optimal 5-subset Q
//      has ndiag(Q) == 2n-4 (configs A/B/C of the -6 negation table), and
//      whether the class is saved by another subset (ndiagMin <= 2n-6).
'use strict';
const V = require('./verify_doubling.js');

function allSubsets5(pts) {
  const out = [];
  const n = pts.length;
  function rec(s, ch) {
    if (ch.length === 5) { out.push(ch.slice()); return; }
    if (n - s < 5 - ch.length) return;
    for (let i = s; i < n; i++) { ch.push(pts[i]); rec(i + 1, ch); ch.pop(); }
  }
  rec(0, []);
  return out;
}
function whuv(Q) {
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  let u0 = Infinity, u1 = -Infinity, v0 = Infinity, v1 = -Infinity;
  for (const p of Q) {
    if (p[0] < x0) x0 = p[0]; if (p[0] > x1) x1 = p[0];
    if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1];
    const u = p[0] - p[1], v = p[0] + p[1];
    if (u < u0) u0 = u; if (u > u1) u1 = u;
    if (v < v0) v0 = v; if (v > v1) v1 = v;
  }
  return { W: x1 - x0, H: y1 - y0, ru: u1 - u0, rv: v1 - v0, x0, y0, x1, y1 };
}
const diag = Q => { const w = whuv(Q); return Math.max(w.ru, w.rv); };

const S = {
  odd: { classes: 0, slackHist: new Map(), diagHist: new Map(), slack2: [], slack4: [], slackMin: 99, diagMin: 1e9, neg6: 0, neg6Examples: [], spanOptEq: 0 },
  even: { classes: 0, diagHist: new Map(), slackHist: new Map(), diagMin: 1e9, slackMin: 1e9, diag1: [], violations: [] },
};

function detail(M, q0, c, n, d) {
  const sym = {
    reflXY: (c.w0[0] + c.w0[1]) % q0 === 0,   // center on x+y = const in Z => rho(x,y)=(c-y,c-x) symmetry
    reflXmY: (c.w0[0] - c.w0[1]) % q0 === 0,   // center on x-y = const in Z => (x,y)->(c-y+x?) other reflection
  };
  const subs = allSubsets5(c.pts);
  // minimizing subsets (ndiag == d)
  const mins = [];
  for (const Q of subs) if (diag(Q) === d && mins.length < 4) mins.push(Q.map(p => p.join(',')).join(' '));
  // span-optimal analysis
  let dOptMax = -1, dOptMin = 1e9, neg6Q = null;
  for (const Q of subs) {
    const w = whuv(Q);
    if (Math.max(w.W, w.H) !== n - 1) continue;
    const dq = diag(Q);
    if (dq > dOptMax) { dOptMax = dq; neg6Q = { W: Math.max(w.W, w.H), H: Math.min(w.W, w.H), ru: w.ru, rv: w.rv, Q: Q.map(p => p.join(',')).join(' ') }; }
    if (dq < dOptMin) dOptMin = dq;
  }
  return { q0, M, w0: c.w0, size: c.pts.length, n, d, sym, mins, dOptMax, dOptMin, neg6Q, pts: c.pts.map(p => p.join(',')).join(' ') };
}

function recordClass(M, q0, c) {
  if (c.pts.length < 5) return;
  const n = V.ncut5(c.pts);
  const d = V.ndiagMin(c.pts);
  const slack = 2 * n - 4 - d;
  const dgap = d - n;
  const evenM = M % 2 === 0;
  const T = evenM ? S.even : S.odd;
  T.classes++;
  T.slackHist.set(slack, (T.slackHist.get(slack) || 0) + 1);
  T.diagHist.set(dgap, (T.diagHist.get(dgap) || 0) + 1);
  if (slack < T.slackMin) T.slackMin = slack;
  if (dgap < T.diagMin) T.diagMin = dgap;
  if (!evenM) {
    if (slack < 0) throw new Error('L4 violated q0=' + q0 + ' M=' + M);
    if (slack === 2 && S.odd.slack2.length < 30) S.odd.slack2.push(detail(M, q0, c, n, d));
    if (slack === 4 && S.odd.slack4.length < 30) S.odd.slack4.push(detail(M, q0, c, n, d));
    // -6 negation: some span-optimal subset with ndiag == 2n-4
    const subs = allSubsets5(c.pts);
    let hit = null;
    for (const Q of subs) {
      const w = whuv(Q);
      if (Math.max(w.W, w.H) !== n - 1) continue;
      if (diag(Q) === 2 * n - 4) { hit = { W: Math.max(w.W, w.H), H: Math.min(w.W, w.H), ru: w.ru, rv: w.rv, Q: Q.map(p => p.join(',')).join(' ') }; break; }
    }
    if (hit) {
      S.odd.spanOptEq++;
      if (d <= 2 * n - 6) { /* saved by another subset */ }
      else {
        S.odd.neg6++;
        if (S.odd.neg6Examples.length < 10) S.odd.neg6Examples.push({ q0, M, n, d, hit });
      }
      if (S.odd.neg6Examples.length < 10 && hit && d > 2 * n - 6) { /* recorded above */ }
    }
  } else {
    if (dgap <= 1 && S.even.diag1.length < 30) S.even.diag1.push({ q0, M, w0: c.w0, size: c.pts.length, n, d, dgap });
    if (dgap < 1) S.even.violations.push({ q0, M, n, d, dgap });
  }
}

function main() {
  const t0 = Date.now();
  for (let q0 = 3; q0 <= 33; q0 += 2) {
    for (let M = 2; M <= 1000000; M += 1) {
      if (M % 4 === 3) continue;
      for (const c of V.classesOf(M, q0)) recordClass(M, q0, c);
    }
    process.stderr.write('q0=' + q0 + ' done t=' + ((Date.now() - t0) / 1000 | 0) + 's odd=' + S.odd.classes + ' even=' + S.even.classes + '\n');
  }
  const out = {
    odd: {
      classes: S.odd.classes,
      slackHist: Object.fromEntries([...S.odd.slackHist.entries()].sort((a, b) => a[0] - b[0])),
      slackMin: S.odd.slackMin,
      diagHist: Object.fromEntries([...S.odd.diagHist.entries()].sort((a, b) => a[0] - b[0])),
      diagMin: S.odd.diagMin,
      spanOptimal_ndiagEq_2n4: S.odd.spanOptEq,
      neg6Violations: S.odd.neg6,
      neg6Examples: S.odd.neg6Examples,
      slack2: S.odd.slack2,
      slack4: S.odd.slack4,
    },
    even: {
      classes: S.even.classes,
      slackHist: Object.fromEntries([...S.even.slackHist.entries()].sort((a, b) => a[0] - b[0])),
      slackMin: S.even.slackMin,
      diagHist: Object.fromEntries([...S.even.diagHist.entries()].sort((a, b) => a[0] - b[0])),
      diagMin: S.even.diagMin,
      diag1: S.even.diag1,
      violations: S.even.violations,
    },
  };
  const fs = require('fs');
  fs.writeFileSync(__dirname + '/../outputs/probe-diaggap.json', JSON.stringify(out, null, 1));
  console.log('seconds:', ((Date.now() - t0) / 1000 | 0));
  console.log('odd classes:', S.odd.classes, 'slackMin:', S.odd.slackMin, 'diagMin:', S.odd.diagMin,
    'spanOptEq2n4:', S.odd.spanOptEq, 'neg6Viol:', S.odd.neg6);
  console.log('even classes:', S.even.classes, 'slackMin:', S.even.slackMin, 'diagMin:', S.even.diagMin, 'violations:', S.even.violations.length);
  console.log('seconds:', out.seconds);
}
main();
