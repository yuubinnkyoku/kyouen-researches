// catalog_pair_enum.js — independent from-scratch verification of the 4 x m
// 8-point-circle catalog via PAIR enumeration (different algorithm from the
// C(n,3) triple enumeration in census_q8.js / below_mu.js).
//
// Key fact: a circle meets each horizontal row in <= 2 points, so an 8-point
// circle has exactly 2 points in each of the 4 rows, and the two points in a
// row have a CONSTANT column sum sigma = -D (Vieta). So every 8-point circle
// is found exactly once by enumerating:
//   sigma in [0, 2m-2], row-0 pair (a, sigma-a), row-1 pair (b, sigma-b),
//   circle through (0,a),(0,sigma-a),(1,b)  [3 non-collinear points],
//   then checking (1,sigma-b) and solving rows y=2,3 for integer roots.
// All arithmetic is exact (integer linear algebra + perfect-square check).
//
// Predictions from the w-parametrization search (catalog_universal.js):
//   m <= 73 : catalog = C_t only, m-3 circles
//   m = 74 : 71 C_t + 2 exotic (w=(35,51,63,73), sigma=73, both reflections)
//   m = 75 : 72 C_t + 4 exotic (sigma=73,75)
//   m = 76 : 73 C_t + 6 exotic (sigma=73,75,77)
//   exotic count for 74 <= m < 2774: 2*(m-73); total 3m-149.
"use strict";

// circle through 3 non-collinear integer points, normalized integer equation
// D*(x^2+y^2) + U*x + V*y + W = 0 with gcd(D,U,V,W)=1, D>0.
function circle3(p1, p2, p3) {
  const [x1, y1] = p1, [x2, y2] = p2, [x3, y3] = p3;
  // rows: [xi^2+yi^2, xi, yi, 1]; null vector via the four 3x3 minors:
  // n_k = (-1)^k * det(minor deleting column k)  — all-integer, exact.
  const r1 = [x1 * x1 + y1 * y1, x1, y1, 1];
  const r2 = [x2 * x2 + y2 * y2, x2, y2, 1];
  const r3 = [x3 * x3 + y3 * y3, x3, y3, 1];
  function det(c0, c1, c2) {
    const a = r1, b = r2, c = r3;
    return a[c0] * (b[c1] * c[c2] - b[c2] * c[c1])
         - a[c1] * (b[c0] * c[c2] - b[c2] * c[c0])
         + a[c2] * (b[c0] * c[c1] - b[c1] * c[c0]);
  }
  const n = [det(1, 2, 3), -det(0, 2, 3), det(0, 1, 3), -det(0, 1, 2)];
  if (n[0] === 0 && n[1] === 0 && n[2] === 0 && n[3] === 0) return null; // rank < 3 (collinear)
  let [D, U, V, W] = n;
  let g = gcd(gcd(gcd(Math.abs(D), Math.abs(U)), Math.abs(V)), Math.abs(W));
  if (g === 0) g = 1;
  D /= g; U /= g; V /= g; W /= g;
  if (D < 0) { D = -D; U = -U; V = -V; W = -W; }
  if (D === 0) return null; // line, not circle
  return [D, U, V, W];
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function isSquare(n) { if (n < 0) return -1; const r = Math.floor(Math.sqrt(n)); for (const d of [r - 1, r, r + 1]) if (d >= 0 && d * d === n) return d; return -1; }

// roots of D*x^2 + U*x + C = 0 in integers within [0, m-1]
function rowRoots(D, U, C, m) {
  if (D === 0) return null;
  const disc = U * U - 4 * D * C;
  const s = isSquare(disc);
  if (s < 0) return null;
  const n1 = -U - s, n2 = -U + s, den = 2 * D;
  if (n1 % den !== 0 || n2 % den !== 0) return null;
  const x1 = n1 / den, x2 = n2 / den;
  if (x1 === x2) return null; // tangent: only 1 point in this row
  for (const x of [x1, x2]) if (x < 0 || x > m - 1) return null;
  return [Math.min(x1, x2), Math.max(x1, x2)];
}

function catalogPairs(m) {
  const circles = [];
  for (let sigma = 1; sigma <= 2 * m - 2; sigma++) {
    for (let a = Math.max(0, sigma - (m - 1)); 2 * a < sigma; a++) {
      const a2 = sigma - a;
      if (a2 > m - 1) continue;
      for (let b = Math.max(0, sigma - (m - 1)); 2 * b < sigma; b++) {
        const b2 = sigma - b;
        if (b2 > m - 1) continue;
        const cir = circle3([a, 0], [a2, 0], [b, 1]);
        if (!cir) continue;
        const [D, U, V, W] = cir;
        // check (b2, 1)
        if (D * (b2 * b2 + 1) + U * b2 + V + W !== 0) continue;
        // rows 2, 3
        const r2 = rowRoots(D, U, 4 * D + 2 * V + W, m);
        if (!r2) continue;
        const r3 = rowRoots(D, U, 9 * D + 3 * V + W, m);
        if (!r3) continue;
        circles.push({ sigma, rows: [[a, a2], [b, b2], r2, r3], eq: [D, U, V, W] });
      }
    }
  }
  return circles;
}

function classify(circ, m) {
  const [[a0, a1], [b0, b1], [c0, c1], [d0, d1]] = circ.rows;
  const isCT = (b1 - b0 === 3) && (a1 - a0 === 1) && a0 === b0 + 1 && c0 === b0 && c1 === b1 && d0 === a0 && d1 === a1;
  return isCT ? "C_t" : "exotic";
}

const out = { meta: { script: "catalog_pair_enum.js", started: new Date().toISOString() }, boards: {} };
for (const m of (process.argv[2] || "73,74,75,76").split(",").map(Number)) {
  const t0 = Date.now();
  const cat = catalogPairs(m);
  const kinds = { "C_t": 0, "exotic": 0 };
  const exotics = [];
  for (const c of cat) {
    const k = classify(c, m);
    kinds[k]++;
    if (k === "exotic") exotics.push({ sigma: c.sigma, rows: c.rows, eq: c.eq });
  }
  const ms = Date.now() - t0;
  console.log("m=" + m + " total=" + cat.length + " C_t=" + kinds["C_t"] + " exotic=" + kinds["exotic"] + " (predicted total " + (m <= 73 ? m - 3 : 3 * m - 149) + ") ms=" + ms);
  for (const e of exotics) console.log("  exotic sigma=" + e.sigma + " rows=" + JSON.stringify(e.rows) + " eq=" + JSON.stringify(e.eq));
  out.boards["m=" + m] = { m, total: cat.length, ct: kinds["C_t"], exotic: kinds["exotic"], ms, exotics };
}
require("fs").writeFileSync("/home/user/q8census/output/catalog_pair_enum.json", JSON.stringify(out, null, 1));
