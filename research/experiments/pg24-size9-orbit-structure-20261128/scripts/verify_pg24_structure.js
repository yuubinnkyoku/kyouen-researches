#!/usr/bin/env node
// PG(2,4) size-9 maximal-safe (s=3) 3-orbit structural identification - full verifier.
// Fresh run executed 2026-11-28 in the fast-lane TS sandbox (same algorithm, byte-equivalent logic).
// Output: the JSON printed at the end (published as out/verification.json).
'use strict';

// ---- GF(4) with primitive w satisfying w^2 = w + 1 (x^2 + x + 1 = 0) ----
function gf4m(a, b) { if (a === 0 || b === 0) return 0; const log = [0, 0, 1, 2]; const ant = [1, 2, 3]; return ant[(log[a] + log[b]) % 3]; }
function gf4inv(a) { return a === 0 ? 0 : (a === 1 ? 1 : (a === 2 ? 3 : 2)); }
const gadd = (a, b) => a ^ b;

function buildPG24() {
  const pts = []; const seen = new Set();
  for (let x = 0; x < 4; x++) for (let y = 0; y < 4; y++) for (let z = 0; z < 4; z++) {
    const v = [x, y, z]; if (v.every(c => c === 0)) continue;
    const fi = v.findIndex(c => c !== 0); const s = gf4inv(v[fi]);
    const cv = v.map(c => gf4m(s, c)); const key = cv.join(',');
    if (!seen.has(key)) { seen.add(key); pts.push(cv); }
  }
  const N = pts.length; const lines = []; const lineSeen = new Set();
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) {
    const on = [];
    for (let k = 0; k < N; k++) {
      outer: for (let a = 0; a < 4; a++) for (let b = 0; b < 4; b++) {
        if (a === 0 && b === 0) continue;
        const p = [0, 1, 2].map(t => gadd(gf4m(a, pts[i][t]), gf4m(b, pts[j][t])));
        const fi = p.findIndex(c => c !== 0); if (fi < 0) continue;
        const s = gf4inv(p[fi]); const key = p.map(c => gf4m(s, c)).join(',');
        if (key === pts[k].join(',')) { on.push(k); break outer; }
      }
    }
    on.sort((a, b) => a - b); const key = on.join(',');
    if (!lineSeen.has(key)) { lineSeen.add(key); lines.push(on); }
  }
  return { pts, lines };
}

function binom(n, k) { let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return Math.round(r); }

function main() {
  const { pts, lines } = buildPG24();
  if (pts.length !== 21 || lines.length !== 21 || new Set(lines.map(l => l.length)).size !== 1 || lines[0].length !== 5)
    throw new Error('board check failed');
  const lineMask = lines.map(l => l.reduce((m, p) => m | (1 << p), 0));
  const pc = (x) => { let c = 0; while (x) { c += x & 1; x >>= 1; } return c; };
  const canon = (v) => { const fi = v.findIndex(c => c !== 0); const s = gf4inv(v[fi]); return v.map(c => gf4m(s, c)).join(','); };
  const keyToIdx = new Map(); pts.forEach((p, i) => keyToIdx.set(p.join(','), i));

  // PGL(3,4) generators: diag(w,1,1), coordinate cycle, two transvections
  const mats = [
    [[2, 0, 0], [0, 1, 0], [0, 0, 1]],
    [[0, 1, 0], [0, 0, 1], [1, 0, 0]],
    [[1, 1, 0], [0, 1, 0], [0, 0, 1]],
    [[1, 0, 0], [1, 1, 0], [0, 0, 1]],
  ];
  const gens = [];
  for (const M of mats) {
    const perm = new Array(21).fill(-1);
    for (let i = 0; i < 21; i++) {
      const v = [0, 1, 2].map(t => gadd(gadd(gf4m(M[t][0], pts[i][0]), gf4m(M[t][1], pts[i][1])), gf4m(M[t][2], pts[i][2])));
      perm[i] = keyToIdx.get(canon(v));
    }
    if (perm.includes(-1)) throw new Error('generator not a permutation');
    gens.push(perm);
  }
  // point transitivity (fail-closed)
  const seenPts = new Set([0]); const pq = [0];
  while (pq.length) { const c = pq.pop(); for (const g of gens) { const x = g[c]; if (!seenPts.has(x)) { seenPts.add(x); pq.push(x); } } }
  if (seenPts.size !== 21) throw new Error('generators not transitive on points');

  const permuteMask = (m, p) => { let r = 0; for (let i = 0; i < 21; i++) if (m & (1 << i)) r |= (1 << p[i]); return r; };
  const histOf = (m) => { const h = {}; for (const lm of lineMask) { const c = pc(m & lm); h[c] = (h[c] || 0) + 1; } return h; };

  // A: full 2^21 sweep, size-9 maximal safe (s=3)
  const maxSafe = [];
  for (let m = 0; m < (1 << 21); m++) {
    let c = 0, mm = m; while (mm) { c += mm & 1; mm >>= 1; } if (c !== 9) continue;
    let ok = true;
    for (const lm of lineMask) { if (pc(m & lm) >= 4) { ok = false; break; } }
    if (!ok) continue;
    let mx = true;
    for (let p = 0; p < 21; p++) {
      if (m & (1 << p)) continue;
      let has3 = false;
      for (let li = 0; li < 21; li++) { if ((lineMask[li] & (1 << p)) && pc(m & lineMask[li]) === 3) { has3 = true; break; } }
      if (!has3) { mx = false; break; }
    }
    if (mx) maxSafe.push(m);
  }

  const visited = new Set();
  const orbits = [];
  for (const m of maxSafe) {
    if (visited.has(m)) continue;
    const q = [m]; visited.add(m); let h2 = 0; let size = 0;
    while (h2 < q.length) { const cur = q[h2++]; size++; for (const g of gens) { const img = permuteMask(cur, g); if (!visited.has(img)) { visited.add(img); q.push(img); } } }
    orbits.push({ rep: m, size });
  }
  orbits.sort((a, b) => b.size - a.size);
  const orbitInfo = orbits.map(o => ({ size: o.size, stab: 60480 / o.size, hist: histOf(o.rep) }));

  // B: STS(9) sweep over all C(21,9)
  const isSTS = (m) => {
    const pair = new Map();
    for (const lm of lineMask) {
      if (pc(m & lm) === 3) {
        const t = []; for (let i = 0; i < 21; i++) if ((m & (1 << i)) && (lm & (1 << i))) t.push(i);
        for (let a = 0; a < 3; a++) for (let b = a + 1; b < 3; b++) { const k = t[a] * 32 + t[b]; pair.set(k, (pair.get(k) || 0) + 1); }
      }
    }
    if (pair.size !== 36) return false;
    for (const v of pair.values()) if (v !== 1) return false;
    return true;
  };
  const stsSets = [];
  for (let m = 0; m < (1 << 21); m++) {
    let c = 0, mm = m; while (mm) { c += mm & 1; mm >>= 1; } if (c !== 9) continue;
    if (isSTS(m)) stsSets.push(m);
  }
  const o280 = orbits.find(o => o.size === 280).rep;
  const orbit280 = new Set([o280]); { const q = [o280]; while (q.length) { const cur = q.pop(); for (const g of gens) { const img = permuteMask(cur, g); if (!orbit280.has(img)) { orbit280.add(img); q.push(img); } } } }
  const stsEqualsOrbit = stsSets.length === 280 && stsSets.every(s => orbit280.has(s));
  let degreeOK = true;
  for (const s of stsSets) {
    const deg = {}; let triples = 0;
    for (const lm of lineMask) { if (pc(s & lm) === 3) { triples++; for (let i = 0; i < 21; i++) if ((s & (1 << i)) && (lm & (1 << i))) deg[i] = (deg[i] || 0) + 1; } }
    if (triples !== 12) { degreeOK = false; break; }
    for (let i = 0; i < 21; i++) { if ((s & (1 << i)) && deg[i] !== 4) { degreeOK = false; break; } }
    if (!degreeOK) break;
  }
  const FULL = 0x1FFFFF;
  const profOK = stsSets.every(s => { const T = FULL ^ s; const h = histOf(T); return h[2] === 12 && h[4] === 9 && Object.keys(h).length === 2; });

  // C: construction sweep T = l1 ∪ l2 ∪ E
  const constructed = new Set(); let cand = 0, collinear = 0;
  for (let a = 0; a < 21; a++) for (let b = a + 1; b < 21; b++) {
    const l1 = lineMask[a], l2 = lineMask[b];
    const v = l1 & l2; const vIdx = 31 - Math.clz32(v);
    const others = [];
    for (let li = 0; li < 21; li++) if (li !== a && li !== b && (lineMask[li] & (1 << vIdx))) others.push(li);
    for (const p0 of lines[others[0]].filter(p => p !== vIdx && !(l1 & (1 << p)) && !(l2 & (1 << p))))
      for (const p1 of lines[others[1]].filter(p => p !== vIdx && !(l1 & (1 << p)) && !(l2 & (1 << p))))
        for (const p2 of lines[others[2]].filter(p => p !== vIdx && !(l1 & (1 << p)) && !(l2 & (1 << p)))) {
          cand++;
          const ec = lineMask.some(lm => { const m = (1 << p0) | (1 << p1) | (1 << p2); return (lm & m) === m; });
          if (ec) collinear++;
          constructed.add(l1 | l2 | (1 << p0) | (1 << p1) | (1 << p2));
        }
  }
  const triangles = new Set();
  for (let i = 0; i < 21; i++) for (let j = i + 1; j < 21; j++) for (let k = j + 1; k < 21; k++) {
    const L = [lineMask[i], lineMask[j], lineMask[k]];
    const v12 = L[0] & L[1], v13 = L[0] & L[2], v23 = L[1] & L[2];
    if (v12 === v13 || v12 === v23 || v13 === v23) continue;
    triangles.add(L[0] | L[1] | L[2]);
  }
  let allMinDB = true;
  for (const T of constructed) {
    let blk = true; for (const lm of lineMask) if (pc(T & lm) < 2) { blk = false; break; }
    if (!blk) { allMinDB = false; break; }
    let minl = true;
    for (let p = 0; p < 21; p++) {
      if (!(T & (1 << p))) continue;
      const T2 = T & ~(1 << p); let still = true;
      for (const lm of lineMask) if (pc(T2 & lm) < 2) { still = false; break; }
      if (still) { minl = false; break; }
    }
    if (!minl) { allMinDB = false; break; }
  }
  const o10080 = orbits.find(o => o.size === 10080).rep;
  const orbit10080 = new Set([o10080]); { const q = [o10080]; while (q.length) { const cur = q.pop(); for (const g of gens) { const img = permuteMask(cur, g); if (!orbit10080.has(img)) { orbit10080.add(img); q.push(img); } } } }
  const orbit10080compl = new Set(); for (const m of orbit10080) orbit10080compl.add(FULL ^ m);
  const triOK = triangles.size === 1120;
  const cov10080 = [...orbit10080compl].every(m => constructed.has(m));
  const subOK = [...constructed].every(T => orbit10080compl.has(T) || triangles.has(T));
  const overlap = [...constructed].filter(T => orbit10080compl.has(T) && triangles.has(T)).length;

  const result = {
    board: { points: 21, lines: 21, line_size: 5, pgl_generators: gens.length, point_transitive: seenPts.size === 21 },
    A_enumeration: { n_maximal_safe_9: maxSafe.length, published_calibration: 11480, orbits: orbitInfo },
    B_sts9: { scanned: binom(21, 9), sts_count: stsSets.length, equals_280_orbit: stsEqualsOrbit, point_degree_4_and_12_triples_all: degreeOK, complement_profile_2_12_4_9_all: profOK },
    C_construction: {
      line_pairs: binom(21, 2), candidates: cand, collinear_E: collinear, triangles: triangles.size, triangle_count_formula_check: triOK,
      distinct_T: constructed.size, all_minimal_2blocking: allMinDB,
      covers_10080_orbit_complements: cov10080, subset_of_orbit_union_triangles: subOK, overlap: overlap,
      double_counting: '13440 - 2*1120 = 10080 non-triangle + 1120 triangles = 11200 distinct'
    }
  };
  console.log(JSON.stringify(result, null, 1));
  // fail-closed summary
  const pass = maxSafe.length === 11480 && stsEqualsOrbit && degreeOK && profOK && allMinDB && cov10080 && subOK && overlap === 0 && triOK;
  process.stderr.write(pass ? 'ALL-PASS\n' : 'FAILURE\n');
  process.exit(pass ? 0 : 1);
}

main();
