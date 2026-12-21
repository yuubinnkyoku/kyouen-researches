'use strict';
// census_4xm.js — assumption-free census of all circles containing >= 8 grid points
// of the 4 x m board, for m in [lo, hi]. Every such circle has exactly 2 points in
// each row (a circle meets a horizontal line in <= 2 points, and 8 points on 4
// rows force exactly 2 per row), so its row-0 chord (x1, x2) determines
// h = (x1+x2)/2, and its row-1 chord (x3, x4) with x3+x4 = x1+x2 determines k:
//   k = ((2*x3-H)^2 - (x2-x1)^2 + 4) / 8,  H = x1+x2.
// A point (x, y) lies on the circle iff  16*(2x-H)^2 + (8y-K8)^2 = 16*(x2-x1)^2 + K8^2,
// K8 = (2*x3-H)^2 - (x2-x1)^2 + 4  (all-integer arithmetic).
// The census is compared against the 3-family catalog used by ie_full_4xm.js.
// Usage: node census_4xm.js <m_lo> <m_hi> [step]

function catalog(m) {
  const circles = [];
  const add = (x) => circles.push(x);
  for (let s = 0; s + 4 <= m; s++) add([s + 1, s + 2, s, s + 3, s, s + 3, s + 1, s + 2]);
  if (m >= 74) {
    for (let j = 36; j <= m - 38; j++) add([j - 17, j + 18, j - 25, j + 26, j - 31, j + 32, j - 36, j + 37]);
    for (let j = 36; j <= m - 38; j++) add([j - 36, j + 37, j - 31, j + 32, j - 25, j + 26, j - 17, j + 18]);
  }
  return circles;
}

function census(m) {
  const found = new Map(); // key -> point list
  for (let x1 = 0; x1 < m; x1++) {
    for (let x2 = x1 + 1; x2 < m; x2++) {
      const H = x1 + x2, W2 = (x2 - x1) * (x2 - x1);
      for (let x3 = 0; 2 * x3 < H; x3++) {
        const x4 = H - x3;
        if (x4 < 0 || x4 >= m || x4 === x3) continue;
        const V = (2 * x3 - H) * (2 * x3 - H);
        const K8 = V - W2 + 4;
        const RHS = 16 * W2 + K8 * K8;
        // count points; early exit on row 2 (needs >= 2)
        let pts = [];
        for (let y = 0; y < 4; y++) {
          let rowPts = 0;
          for (let x = 0; x < m; x++) {
            const dx = 2 * x - H, dy = 8 * y - K8;
            if (16 * dx * dx + dy * dy === RHS) { rowPts++; pts.push(x + y * m); }
          }
          if (rowPts > 2) { pts = null; break; }
        }
        if (!pts) continue;
        if (pts.length >= 8) {
          const key = pts.join(',');
          if (!found.has(key)) found.set(key, pts);
        }
      }
    }
  }
  return found;
}

const mLo = parseInt(process.argv[2] || '74');
const mHi = parseInt(process.argv[3] || '80');
const step = parseInt(process.argv[4] || '1');
for (let m = mLo; m <= mHi; m += step) {
  const t0 = Date.now();
  const cat = catalog(m);
  const catKeys = new Set(cat.map(c => {
    const pts = [];
    for (let r = 0; r < 4; r++) { pts.push(c[2 * r] + r * m, c[2 * r + 1] + r * m); }
    return pts.sort((a, b) => a - b).join(',');
  }));
  const cen = census(m);
  const cenKeys = new Set(cen.keys());
  let missing = [], extra = [];
  for (const k of catKeys) if (!cenKeys.has(k)) missing.push(k);
  for (const k of cenKeys) if (!catKeys.has(k)) extra.push(k);
  const ok = missing.length === 0 && extra.length === 0;
  console.log(JSON.stringify({
    m, catalog_size: cat.length, census_size: cen.size,
    expected_N: (m >= 74) ? (m - 3) + 2 * (m - 73) : m - 3,
    match: ok, missing: missing.length, extra: extra.length, ms: Date.now() - t0
  }));
  if (!ok) { console.log('MISSING:', missing.slice(0, 3)); console.log('EXTRA:', extra.slice(0, 3)); }
}
