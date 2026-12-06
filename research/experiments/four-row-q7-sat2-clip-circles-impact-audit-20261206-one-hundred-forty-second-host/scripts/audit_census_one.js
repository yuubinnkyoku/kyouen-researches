// Audit one m: sat.js buildCensus circle census vs K1722 corrected catalog.
const S = require('./sat.js');
const m = Number(process.argv[2]);
function correctedCatalog(m) {
  const ct = m - 3;
  const f2clip = m >= 69 ? 4 * Math.min(5, m - 68) : 0;
  const f2full = m >= 74 ? 2 * (m - 73) : 0;
  const f3clip = m >= 2583 ? 4 * Math.min(191, m - 2582) : 0;
  const f3full = m >= 2774 ? 2 * (m - 2773) : 0;
  return { ct, f2clip, f2full, total7: f2clip + f3clip, total8: ct + f2full + f3full };
}
const { curves } = S.buildCensus(4, m, 7);
const circles = curves.filter(c => c.type === 'circle');
const lines = curves.filter(c => c.type === 'line');
const bySize = {};
let maxPts = 0;
for (const c of circles) { bySize[c.pts.length] = (bySize[c.pts.length] || 0) + 1; maxPts = Math.max(maxPts, c.pts.length); }
const cat = correctedCatalog(m);
const n7 = bySize[7] || 0, n8 = bySize[8] || 0;
const ok = (n7 === cat.total7) && (n8 === cat.total8) && maxPts <= 8;
console.log(JSON.stringify({ mode: 'sat2-census-clip-audit', w: 4, q: 7, m,
  circles: circles.length, lines: lines.length, bySize, maxPts,
  expect7: cat.total7, expect8: cat.total8, ok }));
