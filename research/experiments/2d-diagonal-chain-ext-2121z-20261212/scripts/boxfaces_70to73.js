// boxfaces_70to73.js — box-fit lower-bound faces from chain witnesses a=70..73
// vs the published S69 window table (strongest published source for w>=36,b>=59).
// Box face: witness(a) tight box (W x H) => cap(W,H) >= T (translation embedding),
// hence cap(w,b) >= T for all w>=W, b>=H (monotone coverage).
'use strict';
const fs = require('fs');
const sw69 = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const boxes = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const out = [];
for (const a of [70, 71, 72, 73]) {
  const bx = boxes.boxes[a];
  const [W, H] = bx.tightBox;
  const T = bx.T;
  const key = W + ',' + H;
  const pub = sw69[key] ? sw69[key][0] : null; // S69 table value (b<=69 only)
  out.push({
    a, tightBox: [W, H], T,
    face: `cap(${W},${H}) >= ${T}`,
    s69tableValue: pub,
    deltaVsS69: pub === null ? 'b>69 (no S69 entry; monotone baseline via (38,69)>=76)' : T - pub,
    diagonalFace: `cap(${a},${a}) >= ${T} (monotone from box)`
  });
}
console.log(JSON.stringify({ boxFaces: out, note: 'baseline for b>69 faces = monotone coverage of published cap(38,69)>=76 (S69 table); full complete-baseline audit deferred to the S73 window-table session' }, null, 1));
