#!/usr/bin/env node
// K2718 COND-MIGRATION: aggregation of the always/never/conditional
// classification of achieved box forms across the six published full-window
// q0 rank prescans k=8..13 (s=14..24), with family probes (famA..famE) and
// cross-k migration structure. Fast lane s11 0830z task 10.
//
// Pure aggregation: NO search, NO new enumeration. The only inputs are the
// published prescan JSONs of the source kits:
//   s{14,16,18,20,22,24}-prescan-0830z-20261220 (K2708/K2709/K2710/K2715/K2716/K2717)
//
// Usage: node condmig.js   (from this kit directory; reads sibling prescan kits)
// Output: outputs/condmig.json (pretty rendering, JSON.stringify(out, null, 1))
//         + determinism hashes on stdout.
//
// Classification semantics (inherited from the source kits):
//   always  = form is achieved (attains the spot minimum) and box < pin at
//             every spot of the window
//   never   = achieved but box >= pin at every spot of the window
//   cond    = achieved and below at some but not all spots (cross inside the
//             window); belowAt = number of below spots, monotoneBelow flags
//             t-monotonicity of the below set, bracket = published cross bracket
//   notAchieved = form not among the 2k^2-5 achieved forms of this k
// For a monotone high-t-side form, always means the cross lies below the
// window, never means the cross lies above the window, so the three classes
// locate the cross point relative to the window.
'use strict';
const fs = require('fs');
const path = require('path');

const SOURCES = [14, 16, 18, 20, 22, 24].map(function (s) {
  return path.join(__dirname, '..', 's' + s + '-prescan-0830z-20261220', 'outputs', 'prescan' + s + '.json');
});
const REPO_SOURCES = [14, 16, 18, 20, 22, 24].map(function (s) {
  return 'research/experiments/s' + s + '-prescan-0830z-20261220/outputs/prescan' + s + '.json';
});

function classify(W, form) {
  if (W.alwaysBelow.includes(form)) return { c: 'always' };
  if (W.neverBelowAchieved.includes(form)) return { c: 'never' };
  const cc = W.conditionalCandidates;
  for (let i = 0; i < cc.length; i++) if (cc[i].form === form) return { c: 'cond', n: cc[i].belowAt, mono: cc[i].monotoneBelow, br: cc[i].bracket };
  return { c: 'notAchieved' };
}

function aggregate(js) {
  const out = { task: 'K2718 COND-MIGRATION aggregation', scope: 'k=8..13 (s=14..24) published prescan kits s{14,16,18,20,22,24}-prescan-0830z-20261220, always/never/conditional classification of achieved forms per window', sources: REPO_SOURCES, perK: {}, families: {} };
  let partitionAllOK = true;
  for (let i = 0; i < js.length; i++) {
    const j = js[i]; const K = j.k; const s = j.s;
    const pk = { s: s, K: K };
    for (const w of ['epminus', 'epplus']) {
      const W = j.windows[w];
      pk[w] = { spots: W.spots, always: W.alwaysBelow.length, never: W.neverBelowAchieved.length,
        cond: W.conditionalCandidates.map(function (c) { return { f: c.form, n: c.belowAt, mono: c.monotoneBelow, br: c.bracket }; }) };
      const sum = W.alwaysBelow.length + W.neverBelowAchieved.length + W.conditionalCandidates.length;
      pk[w].partitionSum = sum;
      if (sum !== 2 * K * K - 5) partitionAllOK = false;
    }
    out.perK[String(K)] = pk;
    const fam = {};
    const famA = {}; const famB = {}; const famE = {};
    for (const w of ['epminus', 'epplus']) {
      const W = j.windows[w];
      const A = {}; const B = {}; const E = {};
      for (let g = 2; g <= 2 * K; g += 2) {
        A['+g' + g + '+f' + (2 * K - 6)] = classify(W, '+g' + g + '+f' + (2 * K - 6));
        B['-f4+g' + g] = classify(W, '-f4+g' + g);
        if (2 * K - 8 >= 2) E['+g' + g + '+f' + (2 * K - 8)] = classify(W, '+g' + g + '+f' + (2 * K - 8));
      }
      famA[w] = A; famB[w] = B; if (2 * K - 8 >= 2) famE[w] = E;
    }
    out.families[String(K)] = {
      famA_gXplus_f2Km6: { fAtom: 'f' + (2 * K - 6), windows: famA },
      famB_mf4plus_gX: { windows: famB },
      famC_g2Km2plus1: { form: '+g' + (2 * K - 2) + '+1', epminus: classify(j.windows.epminus, '+g' + (2 * K - 2) + '+1'), epplus: classify(j.windows.epplus, '+g' + (2 * K - 2) + '+1') },
      famD_f2Km2plus1: { form: '+f' + (2 * K - 2) + '+1', epminus: classify(j.windows.epminus, '+f' + (2 * K - 2) + '+1'), epplus: classify(j.windows.epplus, '+f' + (2 * K - 2) + '+1') },
      famE_gXplus_f2Km8: (2 * K - 8 >= 2) ? { fAtom: 'f' + (2 * K - 8), windows: famE } : null
    };
  }
  out.partitionCheck = { expectedPerWindow: '2k^2-5 (achieved invariant)', allOK: partitionAllOK };
  return out;
}

const js = SOURCES.map(function (p) { return JSON.parse(fs.readFileSync(p, 'utf8')); });
const out = aggregate(js);
const compact = JSON.stringify(out);
const pretty = JSON.stringify(out, null, 1);
fs.mkdirSync(path.join(__dirname, 'outputs'), { recursive: true });
fs.writeFileSync(path.join(__dirname, 'outputs', 'condmig.json'), pretty);
// FNV-1a dual-lane hash over the compact rendering (determinism marker, NOT cryptographic)
let h1 = 0x811c9dc5, h2 = 0x01000193;
for (let i = 0; i < compact.length; i++) {
  h1 ^= compact.charCodeAt(i); h1 = Math.imul(h1, 0x01000193) >>> 0;
  h2 ^= (compact.charCodeAt(i) + i) & 0xff; h2 = Math.imul(h2, 0x85ebca6b) >>> 0;
}
const compactHash = (h1 >>> 0).toString(16).padStart(8, '0') + (h2 >>> 0).toString(16).padStart(8, '0');
console.log(JSON.stringify({ compactHash: compactHash, compactBytes: Buffer.byteLength(compact), prettyBytes: Buffer.byteLength(pretty), partitionAllOK: out.partitionCheck.allOK }));
