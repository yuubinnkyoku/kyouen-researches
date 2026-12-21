// predict_first_child.js -- for each key in keys-11735.txt, compute the exact-replay
// root's first-explored child (ordering: pris, then count-asc, then canonical key lex),
// and group keys by the first child's canonical position. Keys sharing a first-child
// position are predicted to produce identical gate node counts (convergence mechanism:
// both roots dive into the shared child and, if it refutes (LOSS), stop there).
// Usage: node predict_first_child.js
'use strict';
const path = require('path');
const fs = require('fs');
const { Solver, buildCompletionTable } = require(path.join(__dirname, 'jsreplay.js'));
const { wob } = buildCompletionTable();
const solver = new Solver(22, wob); // TT unused for legalFor; fresh instance per key not needed

function lanesOf(loS, hiS) {
  const lo = BigInt(loS), hi = BigInt(hiS);
  return [
    Number(lo & 0xffffffffn), Number((lo >> 32n) & 0xffffffffn),
    Number(hi & 0xffffffffn), Number((hi >> 32n) & 0xffffffffn),
  ];
}
function canonicalKeyOf(occ) {
  // replicate genInto's ts construction + canonicalRow for a single added stone
  const state = [0, 0, 0, 0];
  const s = occ.slice();
  const verts = [];
  while ((s[0] | s[1] | s[2] | s[3]) !== 0) {
    // take lsb
    let p = -1;
    if (s[0] !== 0) { p = 31 - Math.clz32((s[0] & -s[0]) | 0); s[0] = (s[0] - 1) & s[0]; }
    else if (s[1] !== 0) { p = 32 + (31 - Math.clz32((s[1] & -s[1]) | 0)); s[1] = (s[1] - 1) & s[1]; }
    else if (s[2] !== 0) { p = 64 + (31 - Math.clz32((s[2] & -s[2]) | 0)); s[2] = (s[2] - 1) & s[2]; }
    else { p = 96 + (31 - Math.clz32((s[3] & -s[3]) | 0)); s[3] = (s[3] - 1) & s[3]; }
    verts.push(p);
  }
  const tbit = solver.tbit;
  for (const v of verts) {
    for (let kk = 0; kk < 8; kk++) {
      const b = kk * 4, t = (kk * 121 + v) * 4;
      state[b] = (state[b] | tbit[t]) >>> 0;
      state[b + 1] = (state[b + 1] | tbit[t + 1]) >>> 0;
      state[b + 2] = (state[b + 2] | tbit[t + 2]) >>> 0;
      state[b + 3] = (state[b + 3] | tbit[t + 3]) >>> 0;
    }
  }
  const kb = [0, 0, 0, 0];
  solver.canonicalRow(state, kb);
  return kb.map((x) => x >>> 0).join(',');
}

const lines = fs.readFileSync(path.join(__dirname, '..', 'input', 'keys-11735.txt'), 'utf8').trim().split('\n');
const rows = [];
for (const line of lines) {
  const [kid, key, legalExp] = line.trim().split(/\s+/);
  const [loS, hiS] = key.split(':');
  const occ = lanesOf(loS, hiS);
  const { legal, count } = solver.legalFor(occ);
  if (count !== +legalExp) { console.log('LEGAL_MISMATCH ' + kid + ' derived=' + count + ' expected=' + legalExp); }
  // enumerate children in root order: pris (no TT at fresh root: open=1, terminal=0), count-asc, key lex
  let best = null;
  const sMoves = [legal[0] >>> 0, legal[1] >>> 0, legal[2] >>> 0, (legal[3] & solver.tbit ? legal[3] : legal[3]) >>> 0];
  // iterate all legal cells
  for (let cell = 0; cell < 121; cell++) {
    const lane = cell >> 5, bv = (1 << (cell & 31)) >>> 0;
    if (!((sMoves[lane] & bv) !== 0 && (lane < 3 || true))) {
      if ((legal[lane] & bv) === 0) continue;
    }
    const childOcc = occ.slice();
    childOcc[lane] = (childOcc[lane] | bv) >>> 0;
    const { legal: cl, count: cc } = solver.legalFor(childOcc);
    const terminal = (cl[0] | cl[1] | cl[2] | cl[3]) === 0;
    const pris = terminal ? 0 : 1; // terminal child at stones=6: even -> ST_LOSS -> pris 0 at AND root
    const kkey = canonicalKeyOf(childOcc);
    const cand = { kid, cell, cc, pris, kkey, terminal };
    if (!best) { best = cand; continue; }
    const pa = best.pris, pb = cand.pris;
    if (pb < pa) { best = cand; continue; }
    if (pb > pa) continue;
    if (cand.cc < best.cc) { best = cand; continue; }
    if (cand.cc > best.cc) continue;
    // lessB: lexicographic on (b3, b2, b1, b0)
    const A = best.kkey.split(',').map(Number), B = kkey.split(',').map(Number);
    let cmp = 0;
    for (let li = 3; li >= 0; li--) { if (B[li] !== A[li]) { cmp = B[li] < A[li] ? -1 : 1; break; } }
    if (cmp < 0) best = cand;
  }
  rows.push({ kid, legal: count, first: best });
}
// group by first-child canonical key
const groups = new Map();
for (const r of rows) {
  const g = groups.get(r.first.kkey) || [];
  g.push(r);
  groups.set(r.first.kkey, g);
}
for (const [kkey, g] of groups) {
  if (g.length > 1) {
    console.log('PREDICTED_COLLISION firstChild=' + kkey + ' cells=' + g.map((r) => r.first.cell).join('/') + ' keys=' + g.map((r) => r.kid).join(',') + ' childLegal=' + g[0].first.cc + (g[0].first.terminal ? ' TERMINAL' : ''));
  }
}
console.log('done: ' + rows.length + ' keys, ' + groups.size + ' distinct first-child positions');
// per-key CSV for the evidence record
const csv = ['kid,key,legal,first_child_cell,first_child_legal,first_child_canonical_key,first_child_terminal'];
for (const r of rows) {
  csv.push([r.kid, r.kid, r.legal, r.first.cell, r.first.cc, r.first.kkey.split(',').join('|'), r.first.terminal ? 1 : 0].join(','));
}
fs.writeFileSync(path.join(__dirname, '..', 'output', 'firstchild-predictions-58.csv'), csv.join('\n') + '\n');
console.log('wrote output/firstchild-predictions-58.csv');
