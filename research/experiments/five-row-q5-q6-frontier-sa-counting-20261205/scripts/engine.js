// engine.js: census of curves (circles + lines) with many integer points on w x m grid.
// Curve key: integer-normalized (A,B,C,D) with A*(x^2+y^2)+B*x+C*y+D=0 (A=0 => line).
'use strict';

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }

function canon4(A, B, C, D) {
  let g = gcd(gcd(gcd(Math.abs(A), Math.abs(B)), Math.abs(C)), Math.abs(D));
  if (g === 0) g = 1;
  let a = A / g, b = B / g, c = C / g, d = D / g;
  const neg = a < 0 || (a === 0 && (b < 0 || (b === 0 && (c < 0 || (c === 0 && d < 0)))));
  if (neg) { a = -a; b = -b; c = -c; d = -d; }
  return a + ',' + b + ',' + c + ',' + d;
}

function circleKey(x1, y1, x2, y2, x3, y3) {
  const a = x2 - x1, b = y2 - y1, c = x3 - x1, d = y3 - y1;
  const det = a * d - b * c;
  if (det === 0) return null; // collinear
  const s1 = x1 * x1 + y1 * y1, s2 = x2 * x2 + y2 * y2, s3 = x3 * x3 + y3 * y3;
  const r2 = -(s2 - s1), r3 = -(s3 - s1);
  // A*(x^2+y^2) + B*x + C*y + D = 0, with A=det, B=r2*d-b*r3, C=a*r3-r2*c
  const A = det, B = r2 * d - b * r3, C = a * r3 - r2 * c;
  const D = -(A * s1 + B * x1 + C * y1);
  return canon4(A, B, C, D);
}

function lineKey(x1, y1, x2, y2) {
  const dx = x2 - x1, dy = y2 - y1;
  if (dx === 0 && dy === 0) return null;
  // (y2-y1)*x - (x2-x1)*y + (x2-x1)*y1 - (y2-y1)*x1 = 0
  const A = 0, B = dy, C = -dx, D = dx * y1 - dy * x1;
  return canon4(A, B, C, D);
}

function buildCensus(w, m, q, minPts) {
  const N = w * m;
  const minPtsEff = minPts === undefined ? q : minPts;
  const cells = [];
  for (let y = 0; y < w; y++) for (let x = 0; x < m; x++) cells.push([x, y]);
  const keys = new Map();
  for (let i = 0; i < N; i++) {
    const [x1, y1] = cells[i];
    for (let j = i + 1; j < N; j++) {
      const [x2, y2] = cells[j];
      const lk = lineKey(x1, y1, x2, y2);
      if (lk !== null && !keys.has(lk)) keys.set(lk, true);
      for (let k = j + 1; k < N; k++) {
        const [x3, y3] = cells[k];
        const ck = circleKey(x1, y1, x2, y2, x3, y3);
        if (ck !== null && !keys.has(ck)) keys.set(ck, true);
      }
    }
  }
  const curves = [], curvePts = [];
  for (const key of keys.keys()) {
    const parts = key.split(',');
    const A = +parts[0], B = +parts[1], C = +parts[2], D = +parts[3];
    const pts = [];
    for (let ci = 0; ci < N; ci++) {
      const x = cells[ci][0], y = cells[ci][1];
      if (A * (x * x + y * y) + B * x + C * y + D === 0) pts.push(ci);
    }
    if (pts.length >= minPtsEff) { curves.push(key); curvePts.push(pts); }
  }
  const cellCurves = Array.from({ length: N }, () => []);
  curvePts.forEach((pts, ci) => { for (const p of pts) cellCurves[p].push(ci); });
  return { w, m, q, N, curves, curvePts, cellCurves };
}

module.exports = { buildCensus, circleKey, lineKey };