// indep_embed_gen.js — independent reimplementation of embed_gen2.py semantics
// (K2202 open-item-5 closure check). Declarative full-grid scan instead of the
// published incremental propagation loops. Node.js, no shared code with the kit.
// Semantics (from the kit README + published improved_faces.json contract):
//   audit faces: 7<=w<=17, w<=b<=24 (canonical w<=b)
//   baseline(w,b): max T over witnesses whose SOURCE BOARD embeds into (w,b):
//     square a x a source: applies iff w>=a
//     pub (a,b) board: applies iff (w>=a && b>=b) || (w>=b && b>=a)
//   new(w,b): max T over non-pub witnesses' tight boxes (ew,eh) with ew<=w && eh<=b
//     tie-break: earliest (witness index, tightBox index) achieving the max
//   face is emitted iff newT > baselineT, with source/box of the winning new entry.
'use strict';
const fs = require('fs');
const KIT1520Z = process.env.KIT1520Z || '/home/user/kit1520z';
const W = JSON.parse(fs.readFileSync(KIT1520Z + '/output/boxes.json', 'utf8'));
const PUB = [[7,7,14],[7,9,16],[7,12,18],[8,8,15],[8,9,17],[9,9,16]];
const W_MIN = 7, W_MAX = 17, B_MAX = 24;

const witnesses = W.witnesses;
const faces = [];
for (let w = W_MIN; w <= W_MAX; w++) {
  for (let b = Math.max(w, W_MIN); b <= B_MAX; b++) {
    // baseline: square source boards from boxes.json (a x a) — ALL witnesses
    // (the original baseline loop does not skip the pub a=7 entry)
    let bT = 0;
    for (const wit of witnesses) {
      if (w >= wit.a) bT = Math.max(bT, wit.T);
    }
    // baseline: EXTRA_PUB boards
    for (const [a, bb, T] of PUB) {
      if ((w >= a && b >= bb) || (w >= bb && b >= a)) bT = Math.max(bT, T);
    }
    // new: tight-box propagation, earliest-max tie-break
    let nT = -1, src = null, box = null;
    outer:
    for (const wit of witnesses) {
      if (String(wit.source || '').startsWith('pub')) continue;
      for (const [ew, eh] of wit.tightBoxes) {
        if (ew <= w && eh <= b) {
          if (wit.T > nT) { nT = wit.T; src = wit.source; box = [ew, eh]; }
        }
      }
    }
    if (nT > bT && nT >= 0) {
      faces.push({ face: [w, b], newLower: nT, baseline: bT, source: src, box: box });
    }
  }
}
const out = { range: '7<=w<=17, w<=b<=24', count: faces.length, faces: faces };
process.stdout.write(JSON.stringify(out, null, 1) + '\n');
