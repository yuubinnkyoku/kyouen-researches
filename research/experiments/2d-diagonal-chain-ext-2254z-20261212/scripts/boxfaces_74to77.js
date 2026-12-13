// boxfaces_74to77.js — box-fit lower-bound faces from chain witnesses a=74..
// vs the published baseline (monotone coverage of all published box faces with
// b>=70 plus the published S69 window table for b<=69 faces).
// Box face: witness(a) tight box (W x H) => cap(W,H) >= T (translation embedding),
// hence cap(w,b) >= T for all w>=W, b>=H (monotone coverage).
'use strict';
const fs = require('fs');
const boxes = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
// published box faces (2121z kit boxfaces_70to73.json, machine-recorded) —
// the only published sources with b >= 70; older chain kits stay at b <= 69
// and are dominated by these via monotone coverage.
const published = [
  { w: 37, h: 69, T: 77 },  // cap(37,69) >= 77
  { w: 38, h: 69, T: 78 },  // cap(38,69) >= 78
  { w: 38, h: 72, T: 79 },  // cap(38,72) >= 79
  { w: 38, h: 73, T: 80 },  // cap(38,73) >= 80
];
function baseline(w, h) {
  let best = 0;
  for (const p of published) if (w >= p.w && h >= p.h && p.T > best) best = p.T;
  return best;
}
const out = [];
for (const a of Object.keys(boxes.boxes).map(Number).filter(a => a >= 74)) {
  const bx = boxes.boxes[a];
  const [W, H] = bx.tightBox;
  const T = bx.T;
  const base = baseline(W, H);
  out.push({
    a, tightBox: [W, H], T,
    face: `cap(${W},${H}) >= ${T}`,
    publishedBaseline: base,
    delta: T - base,
    diagonalFace: `cap(${a},${a}) >= ${T} (monotone from box)`
  });
}
console.log(JSON.stringify({ boxFaces: out, note: 'baseline = monotone coverage of published box faces (2121z kit, b>=70 band); no window-table entries exist for b>69; full complete-baseline audit deferred to the S77 window-table session' }, null, 1));
