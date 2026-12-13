// boxfaces_74to80.js — box-fit lower-bound faces from chain witnesses a=74..80
// vs the published baseline (monotone coverage of all published box faces with
// b>=70; no window-table entries exist for b>69).
// Box face: witness(a) tight box (W x H) => cap(W,H) >= T (translation embedding),
// hence cap(w,b) >= T for all w>=W, b>=H (monotone coverage).
// 2312z addendum: the published baseline now includes the 2254z kit faces
// (38,74)>=81, (39,74)>=82, (39,76)>=83, (41,76)>=84, so the a=78 face
// cap(42,76)>=85 is compared against baseline 84 (not 80); the a=79 face cap(42,79)>=86 and a=80 face against baseline 86.
'use strict';
const fs = require('fs');
const boxes = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
// published box faces (2121z kit boxfaces_70to73.json + 2254z kit
// boxfaces_74to77.json, machine-recorded) — the only published sources with
// b >= 70; older chain kits stay at b <= 69 and are dominated by these via
// monotone coverage.
const published = [
  { w: 37, h: 69, T: 77 },  // cap(37,69) >= 77  (2121z)
  { w: 38, h: 69, T: 78 },  // cap(38,69) >= 78  (2121z)
  { w: 38, h: 72, T: 79 },  // cap(38,72) >= 79  (2121z)
  { w: 38, h: 73, T: 80 },  // cap(38,73) >= 80  (2121z)
  { w: 38, h: 74, T: 81 },  // cap(38,74) >= 81  (2254z)
  { w: 39, h: 74, T: 82 },  // cap(39,74) >= 82  (2254z)
  { w: 39, h: 76, T: 83 },  // cap(39,76) >= 83  (2254z)
  { w: 41, h: 76, T: 84 },  // cap(41,76) >= 84  (2254z)
  { w: 42, h: 76, T: 85 },  // cap(42,76) >= 85  (2312z a=78)
  { w: 42, h: 79, T: 86 },  // cap(42,79) >= 86  (2312z a=79)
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
console.log(JSON.stringify({ boxFaces: out, note: 'baseline = monotone coverage of published box faces (2121z + 2254z kits, b>=70 band); no window-table entries exist for b>69; full complete-baseline audit deferred to the S77/S78/S79 window-table session' }, null, 1));
