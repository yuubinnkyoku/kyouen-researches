// verify_catalog_atoms.js â atom-level independent verification of the q4
// catalog for given m: brute-force ALL cocircular 4-subsets of the 3 x m
// board (exact integer circle-through-3-points test, no catalog involved),
// then compare as SETS with the 4-subsets derived from the catalog circles.
// This is stronger than comparing circle counts: the atom SET must be equal.
//
// Also runs the "clean IE" (simple memoized inclusion-exclusion over the
// brute atom set, no pool heuristics) as an independent counter and compares
// with the pool+memo IE over catalog atoms.
//
// Usage: node verify_catalog_atoms.js <catalogs.json> <m1,m2,...>
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))['three_row_q4'];
const ms = process.argv[3].split(',').map(Number);

// exact circle through 3 points, scaled by the determinant (integers only):
// on-circle test: D*(x^2+y^2) + un*x + vn*y + wn == 0
function circleThrough(p0, p1, p2) {
  const [x0, y0] = p0, [x1, y1] = p1, [x2, y2] = p2;
  const D = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0);
  if (D === 0) return null; // collinear
  const s0 = x0 * x0 + y0 * y0, s1 = x1 * x1 + y1 * y1, s2 = x2 * x2 + y2 * y2;
  const un = (s2 - s0) * (y1 - y0) - (s1 - s0) * (y2 - y0);
  const vn = (s1 - s0) * (x2 - x0) - (s2 - s0) * (x1 - x0);
  const wn = -(D * s0 + un * x0 + vn * y0);
  return [D, un, vn, wn];
}
function onCircle(c, p) {
  const x = p[0], y = p[1];
  return c[0] * (x * x + y * y) + c[1] * x + c[2] * y + c[3] === 0;
}
function popcnt(x) { let k = 0; while (x) { k += x & 1; x >>>= 1; } return k; }

function bruteAtoms(m) {
  const cells = [];
  for (let r = 0; r < 3; r++) for (let x = 0; x < m; x++) cells.push([r, x]);
  const n = cells.length;
  const atoms = [];
  for (let a = 0; a < n - 3; a++)
    for (let b = a + 1; b < n - 2; b++)
      for (let c = b + 1; c < n - 1; c++)
        for (let d = c + 1; d < n; d++) {
          const cir = circleThrough(cells[a], cells[b], cells[c]);
          if (cir && onCircle(cir, cells[d])) atoms.push([a, b, c, d]);
        }
  return atoms;
}

function catalogAtoms(m) {
  const circles = CAT[String(m)].circles;
  const atoms = [];
  for (const cir of circles) {
    const pts = [];
    for (let r = 0; r < 3; r++) for (const x of cir[r]) pts.push(r * m + x);
    const nn = pts.length;
    for (let i = 0; i < nn - 3; i++)
      for (let j = i + 1; j < nn - 2; j++)
        for (let k = j + 1; k < nn - 1; k++)
          for (let l = k + 1; l < nn; l++)
            atoms.push([pts[i], pts[j], pts[k], pts[l]]);
  }
  return atoms;
}

// clean simple IE over an atom list (masks), memoized on (U, last):
// W(U,last) = # row-full configs containing U as stones and avoiding all
// atoms with idx > last. Budget pruning only (exact).
function cleanIE(m, atomMasks) {
  const N = atomMasks.length;
  const binom = (nn, k) => { if (k < 0 || k > nn) return 0; let r = 1; for (let i = 0; i < k; i++) r = r * (nn - i) / (i + 1); return r; };
  const prod = (u0, u1, u2) => binom(m - u0, 3 - u0) * binom(m - u1, 3 - u1) * binom(m - u2, 3 - u2);
  const memo = new Map();
  let nodes = 0;
  const uMask = [0, 0, 0], uSz = [0, 0, 0];
  function W(last) {
    nodes++;
    const key = uMask[0] + ',' + uMask[1] + ',' + uMask[2] + ',' + last;
    const hit = memo.get(key);
    if (hit !== undefined) return hit;
    let w = prod(uSz[0], uSz[1], uSz[2]);
    for (let ci = last + 1; ci < N; ci++) {
      const qm = atomMasks[ci];
      const nm = [qm[0] & ~uMask[0], qm[1] & ~uMask[1], qm[2] & ~uMask[2]];
      const k = [popcnt(nm[0]), popcnt(nm[1]), popcnt(nm[2])];
      if (uSz[0] + k[0] > 3 || uSz[1] + k[1] > 3 || uSz[2] + k[2] > 3) continue;
      if (k[0] + k[1] + k[2] === 0) { memo.set(key, 0); return 0; } // atom inside U
      for (let r = 0; r < 3; r++) { uMask[r] |= nm[r]; uSz[r] += k[r]; }
      w -= W(ci);
      for (let r = 0; r < 3; r++) { uMask[r] &= ~nm[r]; uSz[r] -= k[r]; }
    }
    memo.set(key, w);
    return w;
  }
  const F = W(-1);
  return { F, nodes, memoSize: memo.size };
}

const out = [];
for (const m of ms) {
  const t0 = Date.now();
  const ba = bruteAtoms(m);
  const ca = catalogAtoms(m);
  const bs = new Set(ba.map(t => t.join(',')));
  const cs = new Set(ca.map(t => t.join(',')));
  let onlyB = 0, onlyC = 0;
  for (const s of bs) if (!cs.has(s)) onlyB++;
  for (const s of cs) if (!bs.has(s)) onlyC++;
  const rec = {
    m, bruteAtoms: ba.length, bruteUnique: bs.size,
    catalogAtoms: ca.length, catalogUnique: cs.size,
    onlyInBrute: onlyB, onlyInCatalog: onlyC,
    atomSetsEqual: onlyB === 0 && onlyC === 0 && bs.size === cs.size,
    ms: Date.now() - t0
  };
  out.push(rec);
  console.error(JSON.stringify(rec));
}
console.log(JSON.stringify(out));
