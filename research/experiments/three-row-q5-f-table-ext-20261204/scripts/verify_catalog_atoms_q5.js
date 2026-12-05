// verify_catalog_atoms_q5.js — atom-level independent verification of the
// three_row_q5 catalog for given m: brute-force ALL cocircular 5-subsets of
// the 3 x m board (exact integer circle-through-3-points test, no catalog
// involved), then compare as SETS with the 5-subsets derived from the
// catalog circles. A 5-subset is cocircular iff its first three points are
// non-collinear (a circle meets a line in <= 2 points, so any 3 collinear
// points kill cocircularity) and the remaining two satisfy the exact
// on-circle equation of the unique circle through the first three.
//
// Usage: node verify_catalog_atoms_q5.js <catalogs.json> <m1,m2,...>
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))['three_row_q5'];
const ms = process.argv[3].split(',').map(Number);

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

function bruteAtoms(m) {
  const cells = [];
  for (let r = 0; r < 3; r++) for (let x = 0; x < m; x++) cells.push([r, x]);
  const n = cells.length;
  const atoms = [];
  for (let a = 0; a < n - 4; a++)
    for (let b = a + 1; b < n - 3; b++)
      for (let c = b + 1; c < n - 2; c++) {
        const cir = circleThrough(cells[a], cells[b], cells[c]);
        if (!cir) continue;
        for (let d = c + 1; d < n - 1; d++) {
          if (!onCircle(cir, cells[d])) continue;
          for (let e = d + 1; e < n; e++)
            if (onCircle(cir, cells[e])) atoms.push([a, b, c, d, e]);
        }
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
    for (let i = 0; i < nn - 4; i++)
      for (let j = i + 1; j < nn - 3; j++)
        for (let k = j + 1; k < nn - 2; k++)
          for (let l = k + 1; l < nn - 1; l++)
            for (let p = l + 1; p < nn; p++)
              atoms.push([pts[i], pts[j], pts[k], pts[l], pts[p]]);
  }
  return atoms;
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
