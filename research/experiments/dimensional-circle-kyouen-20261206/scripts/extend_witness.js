// extend_witness.js — constructive lower-bound search for K_circ(2,b',m') by
// extending a verified witness of a sub-box B(2,b,m) (b<=b', m<=m') with points
// OUTSIDE the sub-box. Soundness: (i) a safe set of the sub-box is safe in the
// super-box (the sub-box catalog is exactly the target quads entirely inside
// the sub-box); (ii) a target quad Q can only be violated by base∪S if Q's
// points outside base are all in S; (iii) if Q has a point inside the sub-box
// but outside base, Q can never be violated (that point is in neither base nor
// S since S ⊆ exterior). So it suffices to check quads whose outside-base part
// lies entirely in the exterior. Masks use two 32-bit words (<=64 ext pts).
// Every found witness is re-checked against the FULL target catalog before
// being reported (safeFull), so the output is self-verifying.
//
// Usage: node extend_witness.js <target_catalog.json> <base.json...> [--add K] [--max N]
//   base.json: {"box":[2,b,m],"witness":[ids]} (single) or decide report
//   {"box":..,"witnesses":[[..],[..]]} (all tried in order).
//   --base-flush b,m <file.jsonl>: witness flush lines for box (2,b,m).
'use strict';
const fs = require('fs');
const args = process.argv.slice(2);
const cat = JSON.parse(fs.readFileSync(args[0], 'utf8'));
const [A, B, M] = cat.box;
const N = cat.n_points;
const idxOf = (x, y, z) => x + A * y + A * B * z;
const bases = [];
let addK = null, maxWit = 20, dropD = 0;
for (let i = 1; i < args.length; i++) {
  if (args[i] === '--add') { addK = parseInt(args[++i], 10); continue; }
  if (args[i] === '--drop') { dropD = parseInt(args[++i], 10); continue; }
  if (args[i] === '--max') { maxWit = parseInt(args[++i], 10); continue; }
  if (args[i] === '--base-flush') {
    const [bb, mm] = args[++i].split(',').map(Number);
    const file = args[++i];
    const lines = fs.readFileSync(file, 'utf8').split('\n').filter(Boolean);
    for (const ln of lines) {
      const d = JSON.parse(ln);
      bases.push({ box: [2, bb, mm], witness: d.witness, src: file + ':' + (d.type || '') });
    }
    continue;
  }
  const d = JSON.parse(fs.readFileSync(args[i], 'utf8'));
  if (d.witness) bases.push({ box: d.box, witness: d.witness, src: args[i] });
  else if (d.witnesses) d.witnesses.forEach((w, j) => bases.push({ box: d.box, witness: w, src: args[i] + '#' + j }));
  else console.error('no witness in ' + args[i]);
}
// full-catalog safety check (definitive)
function safeFull(gpts) {
  const inS = new Uint8Array(N);
  for (const p of gpts) inS[p] = 1;
  for (const q of cat.quads) {
    let n = 0;
    for (const p of q) n += inS[p];
    if (n >= 4) return false;
  }
  return true;
}
const results = [];
for (const base of bases) {
  const [ba, bb, bm] = base.box;
  if (ba !== A || bb > B || bm > M) { console.error('skip base (does not fit): ' + JSON.stringify(base.box)); continue; }
  const inSub = new Uint8Array(N);
  for (let p = 0; p < N; p++) {
    const x = p % A, y = Math.floor(p / A) % B, z = Math.floor(p / (A * B));
    if (y < bb && z < bm) inSub[p] = 1;
  }
  const baseT = base.witness.map(p => {
    const x = p % ba, y = Math.floor(p / ba) % bb, z = Math.floor(p / (ba * bb));
    const tp = idxOf(x, y, z);
    if (!inSub[tp]) throw new Error('base point outside sub-box?');
    return tp;
  });
  // exterior points: target points not in the sub-box
  const ext = [];
  for (let p = 0; p < N; p++) if (!inSub[p]) ext.push(p);
  if (ext.length > 64) throw new Error('exterior too large for 2-word masks: ' + ext.length);
  const extIdx = new Map();
  ext.forEach((p, i) => extIdx.set(p, i));
  const K = addK;
  if (!K) { console.error('need --add'); continue; }
  const D = dropD;
  const targetSize = base.witness.length + K;
  const n = ext.length;
  let found = 0, tried = 0;
  // enumerate drop-subsets of the base (size D), then add-subsets of exterior (size K+D)
  const dropRec = (ds, dstart) => {
    if (found >= maxWit) return;
    if (ds.length === D) {
      const inBase = new Uint8Array(N);
      for (const p of baseT) inBase[p] = 1;
      for (const p of ds) inBase[p] = 0;
      // quads whose outside-(reduced-)base part is entirely exterior
      const nqLo = [], nqHi = [];
      for (const q of cat.quads) {
        let lo = 0, hi = 0, extCount = 0, bad = false;
        for (const p of q) {
          if (inBase[p]) continue;
          if (inSub[p]) { bad = true; break; }
          const i = extIdx.get(p);
          if (i < 32) lo |= (1 << i); else hi |= (1 << (i - 32));
          extCount++;
        }
        if (bad || extCount === 0) continue;
        nqLo.push(lo); nqHi.push(hi);
      }
      const kept = baseT.filter(p => inBase[p]);
      const addK2 = K + D;
      const rec = (start, cur, clo, chi) => {
        if (found >= maxWit) return;
        if (cur.length === addK2) {
          tried++;
          let ok = true;
          for (let j = 0; j < nqLo.length; j++) {
            if (((nqLo[j] & ~clo) | (nqHi[j] & ~chi)) === 0) { ok = false; break; }
          }
          if (ok) {
            const w = kept.concat(cur).sort((a, b2) => a - b2);
            if (!safeFull(w)) { console.error('INTERNAL ERROR: extension failed full check'); ok = false; }
            if (ok) {
              found++;
              results.push({ box: cat.box, size: targetSize, base: base.src, drop: ds, base_box: base.box, witness: w });
              console.error('FOUND size=' + targetSize + ' base=' + base.src + ' drop=' + JSON.stringify(ds) + ' witness=' + JSON.stringify(w));
            }
          }
          return;
        }
        for (let i = start; i <= n - (addK2 - cur.length); i++) {
          const ei = extIdx.get(ext[i]);
          const bitLo = ei < 32 ? (1 << ei) : 0;
          const bitHi = ei >= 32 ? (1 << (ei - 32)) : 0;
          rec(i + 1, cur.concat([ext[i]]), clo | bitLo, chi | bitHi);
        }
      };
      rec(0, [], 0, 0);
      return;
    }
    for (let i = dstart; i <= baseT.length - (D - ds.length); i++) dropRec(ds.concat([baseT[i]]), i + 1);
  };
  dropRec([], 0);
  console.error('base ' + base.src + ' (' + base.box.join(',') + ') +' + K + ' -' + D + ' -> ' + targetSize + ': tried ' + tried + ' subsets, found ' + found);
  if (results.length >= maxWit) break;
}
console.log(JSON.stringify({ box: cat.box, catalog_quads: cat.quads.length, witnesses: results }, null, 1));
