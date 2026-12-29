'use strict';
// Exact integer curve census for fixed-width q-point boards (w rows x m cols).
// Circle through 3 non-collinear grid points: A(x^2+y^2)+Bx+Cy+D=0, integers,
// gcd-normalized, A>0. Line: ax+by+c=0, gcd-normalized, canonical sign.
// All arithmetic exact (magnitudes << 2^53 for m<=64, w<=8).

function igcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function igcd4(a, b, c, d) { return igcd(igcd(igcd(a, b), c), d); }

function det3(r) { // r = 9 numbers, rows [0..2] x cols [0..2]
  return r[0] * (r[4] * r[8] - r[5] * r[7])
       - r[1] * (r[3] * r[8] - r[5] * r[6])
       + r[2] * (r[3] * r[7] - r[4] * r[6]);
}

function circleKey(x1, y1, s1, x2, y2, s2, x3, y3, s3) {
  const A = det3([x1, y1, 1, x2, y2, 1, x3, y3, 1]);
  if (A === 0) return null; // collinear
  const B = -det3([s1, y1, 1, s2, y2, 1, s3, y3, 1]);
  const C = det3([s1, x1, 1, s2, x2, 1, s3, x3, 1]);
  const D = -det3([s1, x1, y1, s2, x2, y2, s3, x3, y3]);
  const g = igcd4(A, B, C, D) || 1;
  let a = A / g, b = B / g, c = C / g, d = D / g;
  if (a < 0) { a = -a; b = -b; c = -c; d = -d; }
  return a + ',' + b + ',' + c + ',' + d;
}

function lineKey(x1, y1, x2, y2) {
  let a = y2 - y1, b = x1 - x2, c = x2 * y1 - x1 * y2;
  if (a === 0 && b === 0) return null;
  const g = igcd(igcd(a, b), c) || 1;
  a /= g; b /= g; c /= g;
  if (a < 0 || (a === 0 && b < 0)) { a = -a; b = -b; c = -c; }
  return a + ',' + b + ',' + c;
}

// Census all circles and/or lines with >= minPts grid points.
function census(w, m, minPts, opts) {
  opts = opts || {};
  const pts = [];
  for (let y = 0; y < w; y++) for (let x = 0; x < m; x++) pts.push([x, y]);
  const n = pts.length;
  const S = pts.map(p => p[0] * p[0] + p[1] * p[1]);

  const circleMap = new Map(), lineMap = new Map();
  if (opts.lines !== false) {
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
      const k = lineKey(pts[i][0], pts[i][1], pts[j][0], pts[j][1]);
      if (k === null) continue;
      let set = lineMap.get(k); if (!set) { set = new Set(); lineMap.set(k, set); }
      set.add(i); set.add(j);
    }
  }
  if (opts.circles !== false) {
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
      const key = circleKey(pts[i][0], pts[i][1], S[i], pts[j][0], pts[j][1], S[j], pts[k][0], pts[k][1], S[k]);
      if (key === null) continue;
      let set = circleMap.get(key); if (!set) { set = new Set(); circleMap.set(key, set); }
      set.add(i); set.add(j); set.add(k);
    }
  }
  const curves = [];
  for (const [key, set] of circleMap) if (set.size >= minPts)
    curves.push({ kind: 'circle', key: 'C' + key, pts: [...set].sort((a, b) => a - b) });
  for (const [key, set] of lineMap) if (set.size >= minPts)
    curves.push({ kind: 'line', key: 'L' + key, pts: [...set].sort((a, b) => a - b) });
  return { w, m, pts, curves };
}

function censusCounts(w, m, minPts) {
  const cOnly = census(w, m, minPts, { lines: false }).curves.length;
  const all = census(w, m, minPts, {});
  let lines = 0; for (const c of all.curves) if (c.kind === 'line') lines++;
  return { circlesOnly: cOnly, lines, total: all.curves.length };
}

module.exports = { census, censusCounts, circleKey, lineKey, igcd };

