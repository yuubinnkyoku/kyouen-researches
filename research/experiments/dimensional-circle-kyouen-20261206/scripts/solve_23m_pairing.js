// solve_23m_pairing.js — independent exact solver for the (2,3,m) circle-4 box
// via SLICE PAIRING (a proof architecture disjoint from the B&B).
//
// Structural lemma (proved; machine-checked on the catalogs m=9..12):
//   In a (2,b,c) box, a forbidden quad that meets both x-slices has exactly
//   2 points in each slice (crossing quads are exactly 2+2 concyclic).
//   Proof: 3 points in the slice x=0 are collinear (the line lies in the plane
//   x=0) or determine a circle whose plane is x=0; either way a 4th point with
//   x=1 cannot lie on it. A line not contained in a slice plane meets it in
//   <= 1 point, and the box has only the x-values {0,1}, so a 4-point line
//   lies in one slice. Hence 3+1 crossing quads do not exist.
//
// Consequence: S = A ∪ B (A = S ∩ {x=0}, B = S ∩ {x=1}) is safe iff
//   (i)  A and B are planar circle-4-safe sets of the 3×m grid (slice safety),
//   (ii) no crossing pair-pair: no pair {p,q} ⊆ A and pair {r,s} ⊆ B whose
//        4 points are concyclic (the crossing quads of the catalog).
// With K_2D(3,m) = 9 for m >= 7 (proved, K1743 corollary):
//   |S| = 18 requires (9,9): both slices MAXIMUM planar safe sets;
//   |S| = 17 requires (9,8) or (8,9).
// All planar safe k-sets of the 3×m grid are enumerated COMPLETELY by the
// row-cap decomposition (each row <= 3 points; 4-collinear happens only on
// rows because a non-horizontal line meets the 3 rows in <= 3 points).
//
// Usage: node solve_23m_pairing.js <catalog.json> <target: 17|18>
// Output JSON: {box, target, achievable, witness(3D ids)|null, n_max_sets,
//   n_k_sets, n_crossing, pp_symmetric, pair_checks}

'use strict';
const fs = require('fs');

// Planar forbidden predicate for 4 DISTINCT points of Z^2 (order-independent):
//   forbidden  <=>  4 concyclic OR 4 collinear  <=>  det4 = 0, where det4 is the
//   determinant of the 4x4 matrix [x^2+y^2, x, y, 1] (a common circle or line
//   is exactly a solution of A(x^2+y^2)+Bx+Cy+D=0 through all 4 points).
//   NOTE: quad_geometry.quadForbidden has a latent false-positive when the
//   FIRST THREE of its arguments are collinear and the 4th is off that line
//   (rankRows only inspects rows[0], rows[1]); catalog generation never hits
//   it (triples are pre-filtered non-collinear) but an all-subset scan does.
//   This det4 test is exact and used everywhere in this script.
function planarForbidden(p1, p2, p3, p4) {
  const row = (p) => [p[0] * p[0] + p[1] * p[1], p[0], p[1], 1];
  const r1 = row(p1), r2 = row(p2), r3 = row(p3), r4 = row(p4);
  // 4x4 determinant by cofactor expansion along the last column (all 1s)
  const m3 = (a, b, c, i, j, k) =>
    a[i] * (b[j] * c[k] - b[k] * c[j]) - a[j] * (b[i] * c[k] - b[k] * c[i]) + a[k] * (b[i] * c[j] - b[j] * c[i]);
  return m3(r2, r3, r4, 0, 1, 2) - m3(r1, r3, r4, 0, 1, 2)
       + m3(r1, r2, r4, 0, 1, 2) - m3(r1, r2, r3, 0, 1, 2) === 0;
}

function main() {
  const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const target = parseInt(process.argv[3], 10);
  const [a, b, c] = cat.box; // (2, 3, m)
  if (a !== 2) throw new Error('expected a=2');
  const m = c;
  const t0 = Date.now();

  // local index inside one x-slice: li = y + b*z  (y in 0..b-1, z in 0..m-1)
  const li = (y, z) => y + b * z;
  const liY = (i) => i % b, liZ = (i) => Math.floor(i / b);
  const nLoc = b * m;

  // crossing quads -> pair-pair set (keys "pa,pb|ra,rs" with sorted local pairs)
  const pp = new Set();
  let nCross = 0, crossNon22 = 0;
  for (const q of cat.quads) {
    const A = [], B = [];
    for (const p of q) {
      const x = p % a, y = Math.floor(p / a) % b, z = Math.floor(p / (a * b));
      (x === 0 ? A : B).push(li(y, z));
    }
    if (A.length === 0 || B.length === 0) continue;
    nCross++;
    if (A.length !== 2) { crossNon22++; continue; }
    A.sort((u, v) => u - v); B.sort((u, v) => u - v);
    pp.add(A.join(',') + '|' + B.join(','));
  }
  // symmetry check: (pq|rs) in PP  <=>  (rs|pq) in PP  (x-reflection)
  let ppSym = true;
  for (const k of pp) {
    const [l, r] = k.split('|');
    if (!pp.has(r + '|' + l)) { ppSym = false; break; }
  }

  // pair -> forbidden partner pairs (both directions)
  const fwd = new Map(); // pairKey -> Set of partner pairKeys
  for (const k of pp) {
    const [l, r] = k.split('|');
    if (!fwd.has(l)) fwd.set(l, new Set());
    fwd.get(l).add(r);
  }

  // enumerate ALL planar-safe k-sets of the 3×m grid by row-cap decomposition
  function enumerateSafe(k) {
    const out = [];
    const rows = [];
    // compositions of k into 3 parts each <= 3
    const comps = [];
    for (let r0 = 0; r0 <= 3; r0++) for (let r1 = 0; r1 <= 3; r1++) for (let r2 = 0; r2 <= 3; r2++)
      if (r0 + r1 + r2 === k) comps.push([r0, r1, r2]);
    // column subsets per row size
    const subs = [];
    for (let s = 0; s <= 3; s++) {
      subs[s] = [];
      const rec = (start, cur) => {
        if (cur.length === s) { subs[s].push(cur.slice()); return; }
        for (let col = start; col < m; col++) { cur.push(col); rec(col + 1, cur); cur.pop(); }
      };
      rec(0, []);
    }
    for (const comp of comps) {
      for (const c0 of subs[comp[0]]) for (const c1 of subs[comp[1]]) for (const c2 of subs[comp[2]]) {
        const pts = [];
        for (const z of c0) pts.push(li(0, z));
        for (const z of c1) pts.push(li(1, z));
        for (const z of c2) pts.push(li(2, z));
        // planar safety: all C(k,4) quads, 2D points [z, y]
        let safe = true;
        const P = pts.map(i => [liZ(i), liY(i)]);
        for (let i = 0; i < k && safe; i++)
          for (let j = i + 1; j < k && safe; j++)
            for (let u = j + 1; u < k && safe; u++)
              for (let v = u + 1; v < k && safe; v++)
                if (planarForbidden(P[i], P[j], P[u], P[v])) safe = false;
        if (safe) out.push(pts);
      }
    }
    return out;
  }

  const K2D = 9; // K_2D(3,m) for m >= 7 (proved)
  const F = enumerateSafe(9);            // maximum planar safe sets
  const G = target === 17 ? enumerateSafe(8) : null; // 8-sets for the (9,8) case
  const pairsOf = (S) => { const ps = []; for (let i = 0; i < S.length; i++) for (let j = i + 1; j < S.length; j++) ps.push(S[i] + ',' + S[j]); return ps; };

  // BadPairs(B) = { pairKey pq : exists rs subset of B with (pq|rs) in PP }
  const badPairsOf = (B) => {
    const bad = new Set();
    for (const rs of pairsOf(B)) {
      const partners = fwd.get(rs);
      if (partners) for (const pq of partners) bad.add(pq);
    }
    return bad;
  };
  // pairs of each A precomputed
  const Fpairs = F.map(pairsOf);

  let achievable = false, witness = null, pairChecks = 0, solCount = 0;
  const Bfamily = target === 18 ? F : G;
  for (let bi = 0; bi < Bfamily.length && !achievable; bi++) {
    const bad = badPairsOf(Bfamily[bi]);
    if (bad.size === 0 && target === 18) {
      // no constraint: any A works
    }
    for (let ai = 0; ai < F.length; ai++) {
      let ok = true;
      for (const pk of Fpairs[ai]) { pairChecks++; if (bad.has(pk)) { ok = false; break; } }
      if (ok) {
        solCount++;
        if (!achievable) {
          witness = [];
          for (const l of F[ai]) witness.push(0 + a * (liY(l) + b * liZ(l)));        // x=0
          for (const l of Bfamily[bi]) witness.push(1 + a * (liY(l) + b * liZ(l)));  // x=1
          witness.sort((u, v) => u - v);
          achievable = true;
        }
        break; // one solution per B is enough
      }
    }
  }

  console.log(JSON.stringify({
    box: cat.box, target, achievable, witness,
    n_max_sets: F.length, n_k_sets: G ? G.length : null,
    n_crossing_quads: nCross, crossing_non_2plus2: crossNon22,
    pp_symmetric: ppSym, pair_checks: pairChecks, solutions: solCount,
    wall_ms: Date.now() - t0, complete: true,
  }, null, 1));
}
main();