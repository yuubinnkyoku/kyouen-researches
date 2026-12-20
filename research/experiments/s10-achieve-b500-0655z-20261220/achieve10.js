'use strict';
// achieve10.js — s=10 achieved below-form set invariance scan at higher B (fast lane s11, 0630z task 5)
// For BOTH windows (ep-: (cot(pi/20), cot(pi/21)), box_q0=+g2+g12; ep+: (cot(pi/19), cot(pi/20)),
// box_q0=+f12+g12), enumerate all C(26,5)=65,780 5-subsets of model_points(6,A,B) at every
// in-window spot with B<=BMAX, collect DISTINCT below-box values (exact BigInt), match them
// against all 364 atom-linear candidate forms, and check:
//   (1) every below-value is identified (no unidentified),
//   (2) every identified below-form is in the KNOWN achieved set
//       (ep-: 26 always + 3 conditional = 29; ep+: 22 always + 1 conditional = 23),
//   (3) per-spot rank === predicted rank (base + #{conditional achieved below at t} + 1),
//   (4) the NEW formscan conditionals (ep-: +2f10,+21,+f10+g10; ep+: +2g10) never appear.
// Checkpoints: appends one JSON line per spot to CKPT file; resumes by skipping done spots.
const fs = require('fs');
const { model_points, cipow } = require('./model.js');

const K = 6, NA = 2 * K + 1;
function atomName(i) {
  if (i === NA - 1) return '1';
  const r = Math.floor(i / 2) + 1;
  return (i % 2 === 0 ? 'f' : 'g') + (2 * r);
}
function atomsInt(A, B) {
  const N = BigInt(A * A + B * B);
  const out = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    out.push(np * (im - re)); // f_{2r}
    out.push(np * (im + re)); // g_{2r}
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  out.push(nk);
  return out;
}
function buildForms() { // same 364-candidate enumeration as formscan (names identical)
  const forms = [];
  for (let p = 0; p < NA; p++) for (const s of [1, -1]) {
    const c = new Array(NA).fill(0); c[p] = s;
    forms.push({ c, name: (s > 0 ? '+' : '-') + atomName(p) });
    const c2 = new Array(NA).fill(0); c2[p] = 2 * s;
    forms.push({ c: c2, name: (s > 0 ? '+' : '-') + '2' + atomName(p) });
  }
  for (let p = 0; p < NA; p++) for (let q = p + 1; q < NA; q++)
    for (const sp of [1, -1]) for (const sq of [1, -1]) {
      const c = new Array(NA).fill(0); c[p] = sp; c[q] = sq;
      forms.push({ c, name: (sp > 0 ? '+' : '-') + atomName(p) + (sq > 0 ? '+' : '-') + atomName(q) });
    }
  return forms;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// window configs
const WINDOWS = {
  epminus: {
    lo: 1 / Math.tan(Math.PI / 20), hi: 1 / Math.tan(Math.PI / 21), // (6.3137, 6.6345)
    epCheck: (z10) => z10[0] > 0n, // ep- <=> Re(z^10) > 0
    boxq0: (A, B) => { const z2 = cipow([BigInt(A), BigInt(B)], 2), z12 = cipow([BigInt(A), BigInt(B)], 12); const N = BigInt(A * A + B * B); return N * N * N * N * N * (z2[1] + z2[0]) + (z12[1] + z12[0]); }, // +g2+g12
    // known achieved below-forms (prescan b40 + K2698): 26 always + 3 conditional
    always: ['+f4+g4','+f6+g6','+f8+1','+f8+g8','+g12+1','+g2+f6','+g2+f8','+g4+f6','-f2+f10','-f2+f12','-f2+g10','-f2+g12','-f2+g2','-f2+g8','-f4+f10','-f4+f12','-f4+g10','-f4+g4','-f4+g6','-f4+g8','-f6+f12','-f6+g10','-f6+g6','-f6+g8','-f8+f12','-f8+g8'],
    cond: [ // achieved conditional forms with 1e-15 crossing brackets (K2698): below iff t > cross
      { name: '+f10+1', lo: 6486054846776653n, hi: 6486054846776654n },
      { name: '+g4+f8', lo: 6548211459234561n, hi: 6548211459234562n },
      { name: '+g6+f8', lo: 6571333056963856n, hi: 6571333056963857n },
    ],
    forbidden: ['+2f10', '+21', '+f10+g10'], // new formscan conditionals: must never be achieved
  },
  epplus: {
    lo: 1 / Math.tan(Math.PI / 19), hi: 1 / Math.tan(Math.PI / 20), // (5.9927, 6.3137)
    epCheck: (z10) => z10[0] < 0n, // ep+ <=> Re(z^10) < 0
    boxq0: (A, B) => { const z12 = cipow([BigInt(A), BigInt(B)], 12); return 2n * z12[1]; }, // +f12+g12
    always: ['+f12-g12','+f4+g4','+f6+g6','+f8+1','+g12+1','+g2+f6','+g2+g12','+g4+f6','+g8-g12','-f2+f10','-f2+f8','-f2+g10','-f4+f10','-f4+f12','-f4+g10','-f4+g4','-f4+g6','-f4+g8','-f6+f10','-f6+f12','-f6+g6','-f6+g8'],
    cond: [
      { name: '-f2+g8', lo: 6212146214304908n, hi: 6212146214304909n }, // K2697/K2696 p09
    ],
    forbidden: ['+2g10'],
  },
};

function scanSpot(A, B, W, forms) {
  const pts = model_points(K, A, B);
  const n = pts.length; // 26
  const U = new Array(n), V = new Array(n);
  for (let i = 0; i < n; i++) { U[i] = pts[i][0] - pts[i][1]; V[i] = pts[i][0] + pts[i][1]; }
  const bq0 = W.boxq0(A, B);
  // distinct below values (kept sorted small array)
  const below = []; // BigInt values, sorted ascending
  let q0count = 0;
  function addBelow(v) {
    // binary search insert
    let lo = 0, hi = below.length;
    while (lo < hi) { const mid = (lo + hi) >> 1; if (below[mid] < v) lo = mid + 1; else hi = mid; }
    if (lo < below.length && below[lo] === v) return;
    below.splice(lo, 0, v);
  }
  // incremental subset enumeration: stats = [uMin,uMax,vMin,vMax]
  for (let a = 0; a < n - 4; a++) {
    const sa = [U[a], U[a], V[a], V[a]];
    for (let b = a + 1; b < n - 3; b++) {
      const sb = [sa[0] < U[b] ? sa[0] : U[b], sa[1] > U[b] ? sa[1] : U[b], sa[2] < V[b] ? sa[2] : V[b], sa[3] > V[b] ? sa[3] : V[b]];
      for (let c = b + 1; c < n - 2; c++) {
        const sc = [sb[0] < U[c] ? sb[0] : U[c], sb[1] > U[c] ? sb[1] : U[c], sb[2] < V[c] ? sb[2] : V[c], sb[3] > V[c] ? sb[3] : V[c]];
        for (let d = c + 1; d < n - 1; d++) {
          const sd = [sc[0] < U[d] ? sc[0] : U[d], sc[1] > U[d] ? sc[1] : U[d], sc[2] < V[d] ? sc[2] : V[d], sc[3] > V[d] ? sc[3] : V[d]];
          for (let e = d + 1; e < n; e++) {
            let u0 = sd[0], u1 = sd[1], v0 = sd[2], v1 = sd[3];
            if (U[e] < u0) u0 = U[e]; if (U[e] > u1) u1 = U[e];
            if (V[e] < v0) v0 = V[e]; if (V[e] > v1) v1 = V[e];
            const us = u1 - u0, vs = v1 - v0;
            const v = us > vs ? us : vs;
            if (v < bq0) addBelow(v);
            else if (v === bq0) q0count++;
          }
        }
      }
    }
  }
  // match below values against 364 forms
  const atoms = atomsInt(A, B);
  const formVal = new Map();
  for (const f of forms) {
    let v = 0n;
    for (let i = 0; i < NA; i++) if (f.c[i]) v += BigInt(f.c[i]) * atoms[i];
    const vs = v.toString();
    if (!formVal.has(vs)) formVal.set(vs, []);
    formVal.get(vs).push(f.name);
  }
  const belowForms = [], unidentified = [];
  for (const v of below) {
    const names = formVal.get(v.toString());
    if (names) belowForms.push(...names); else unidentified.push(v.toString());
  }
  belowForms.sort();
  return { belowCount: below.length, belowForms, unidentified, q0count };
}

function main() {
  const BMAX = parseInt(process.argv[2] || '40');
  const CKPT = process.argv[3] || ('achieve-b' + BMAX + '.jsonl');
  const forms = buildForms();
  const done = new Set();
  if (fs.existsSync(CKPT)) {
    for (const line of fs.readFileSync(CKPT, 'utf8').split('\n')) {
      if (!line.trim()) continue;
      try { const j = JSON.parse(line); done.add(j.win + ':' + j.A + '/' + j.B); } catch (e) {}
    }
  }
  const out = fs.createWriteStream(CKPT, { flags: 'a' });
  let t0 = Date.now();
  for (const [winName, W] of Object.entries(WINDOWS)) {
    for (let B = 1; B <= BMAX; B++) {
      for (let A = Math.ceil(W.lo * B - 1e-12); A <= Math.floor(W.hi * B + 1e-12); A++) {
        if (A < 1 || gcd(A, B) !== 1) continue;
        const z10 = cipow([BigInt(A), BigInt(B)], 10);
        if (!W.epCheck(z10)) continue;
        const t = A / B;
        if (!(t > W.lo && t < W.hi)) continue;
        const key = winName + ':' + A + '/' + B;
        if (done.has(key)) continue;
        const r = scanSpot(A, B, W, forms);
        // predicted rank: always-count + #{conditional achieved below at t} + 1 (box achieved)
        let condBelow = 0, bracketHit = 0;
        const S15 = 1000000000000000n;
        const tn = BigInt(A) * S15 / BigInt(B); // floor(t * 1e15)
        for (const c of W.cond) {
          if (tn >= c.hi) condBelow++; // t >= hi/1e15 > cross => below
          else if (tn >= c.lo) bracketHit++; // t inside the 1e-15 bracket: needs exact sign test (should not happen for small B)
        }
        const predicted = W.always.length + condBelow + 1;
        const known = new Set([...W.always, ...W.cond.map(c => c.name)]);
        const newForms = [...new Set(r.belowForms)].filter(f => !known.has(f));
        const forbiddenSeen = [...new Set(r.belowForms)].filter(f => W.forbidden.includes(f));
        const rec = {
          win: winName, A, B, t,
          belowCount: r.belowCount, rank: r.belowCount + 1, predicted,
          rankOK: r.belowCount + 1 === predicted,
          bracketHit,
          unidentified: r.unidentified.length,
          q0count: r.q0count, q0OK: r.q0count > 0,
          newForms, forbiddenSeen,
          belowForms: [...new Set(r.belowForms)],
        };
        out.write(JSON.stringify(rec) + '\n');
        if (!rec.rankOK || rec.bracketHit > 0 || rec.unidentified > 0 || r.q0count === 0 || newForms.length > 0 || forbiddenSeen.length > 0) {
          console.log('ANOMALY', JSON.stringify(rec));
        }
      }
      if (Date.now() - t0 > 100000) { console.log('checkpoint pause at B=' + B + ' win=' + winName); out.end(); return; }
    }
  }
  out.end();
  console.log('DONE B<=' + BMAX);
}
main();
