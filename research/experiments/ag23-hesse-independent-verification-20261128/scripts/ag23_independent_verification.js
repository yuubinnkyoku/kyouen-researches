#!/usr/bin/env node
// Independent verification of K1383 (AG(2,3)/Hesse 9_4_12_3 embedding q-sweep).
// Two methods, deliberately different from research/experiments/ag23-hesse-embedding-q-sweep-20261128:
//   Method A (structurally different): brute-force over ALL 9-point subsets of PG(2,q)
//     (q=3,4,5); a subset counts iff its induced collinearity is STS(9) (every pair of
//     the 9 points has exactly one third set-point on their line). This counts image SETS,
//     so it also empirically validates K1383's labeled/432 = set-count division.
//   Method B (independent code path): the anchored c,g,e derivation declared in 99c706f3,
//     but with a log/antilog-table GF and full-coefficient-sweep plane construction
//     (different implementation from the repo's pair-span builder), for
//     q=3,4,5,7,8,9,11,13, adding the per-(c,g) uniformity histogram and the
//     degenerate-solution counter (solutions passing all incidence checks but failing
//     the every-line-meets-S-in-{0,1,3} check).
// Environment note: first executed in the Vibe isolated TS sandbox (deterministic replay
// environment, plain ECMAScript, no Node APIs used at runtime). Runs identically under
// plain Node (the process guard below calls main() only when run as a script).
// No 32-bit point bitmasks (lesson from the repo); array-based set ops only.
'use strict';
function makeGF(p, modPoly, k) {
  const mulPoly = (a, b) => {
    const A = [], B = [];
    for (let i = 0; i < k; i++) { A.push((a >> (4 * i)) & 15); B.push((b >> (4 * i)) & 15); }
    const c = new Array(2 * k - 1).fill(0);
    for (let i = 0; i < k; i++) for (let j = 0; j < k; j++) c[i + j] = (c[i + j] + A[i] * B[j]) % p;
    for (let d = c.length - 1; d >= k; d--) {
      const v = c[d]; if (v === 0) continue;
      for (let t = 0; t <= k; t++) c[d - k + t] = (c[d - k + t] - (v * modPoly[t] % p) + p * 16) % p;
    }
    let n = 0; for (let i = 0; i < k; i++) n |= (c[i] & 15) << (4 * i);
    return n;
  };
  const q = Math.pow(p, k);
  const els = [];
  { const cur = []; const gen = d => { if (d === k) { let n = 0; for (let i = 0; i < k; i++) n |= cur[i] << (4 * i); els.push(n); return; } for (let v = 0; v < p; v++) { cur.push(v); gen(d + 1); cur.pop(); } }; gen(0); }
  let g = -1;
  for (const cand of els) {
    if (cand === 0 || cand === 1) continue;
    const seen = new Set(); let cur = 1; let ok = true;
    for (let i = 0; i < q - 1; i++) { if (seen.has(cur)) { ok = false; break; } seen.add(cur); cur = mulPoly(cur, cand); }
    if (ok && seen.size === q - 1 && cur === 1) { g = cand; break; }
  }
  if (g < 0) throw new Error('no primitive element');
  const log = new Map(), antilog = new Array(2 * q).fill(0);
  let cur = 1;
  for (let i = 0; i < q - 1; i++) { log.set(cur, i); antilog[i] = cur; antilog[i + q - 1] = cur; cur = mulPoly(cur, g); }
  const el = x => { const a = []; for (let i = 0; i < k; i++) a.push((x >> (4 * i)) & 15); return a; };
  const add = (x, y) => { const A = el(x), B = el(y); let n = 0; for (let i = 0; i < k; i++) n |= ((A[i] + B[i]) % p) << (4 * i); return n; };
  const mul = (x, y) => (x === 0 || y === 0) ? 0 : antilog[log.get(x) + log.get(y)];
  const inv = x => x === 1 ? 1 : antilog[q - 1 - log.get(x)];
  return { p, k, q, add, mul, inv, els };
}
function buildPG(F) {
  const { q, add, mul, inv, els } = F;
  const N = q * q + q + 1;
  const pts = []; const pkey = new Set();
  for (const x of els) for (const y of els) for (const z of els) {
    if (x === 0 && y === 0 && z === 0) continue;
    const lead = x !== 0 ? x : (y !== 0 ? y : z);
    const l = inv(lead);
    const key = [mul(l, x), mul(l, y), mul(l, z)].join(',');
    if (!pkey.has(key)) { pkey.add(key); pts.push([mul(l, x), mul(l, y), mul(l, z)]); }
  }
  if (pts.length !== N) throw new Error('pts ' + pts.length);
  const dot = (P, l) => add(add(mul(P[0], l[0]), mul(P[1], l[1])), mul(P[2], l[2]));
  const lines = []; const lkey = new Set();
  for (const a of els) for (const b of els) for (const c of els) {
    if (a === 0 && b === 0 && c === 0) continue;
    const lead = a !== 0 ? a : (b !== 0 ? b : c);
    const l = inv(lead);
    const key = [mul(l, a), mul(l, b), mul(l, c)].join(',');
    if (!lkey.has(key)) { lkey.add(key); lines.push([mul(l, a), mul(l, b), mul(l, c)]); }
  }
  if (lines.length !== N) throw new Error('lines ' + lines.length);
  const linePts = lines.map(l => { const arr = []; for (let i = 0; i < N; i++) if (dot(pts[i], l) === 0) arr.push(i); return arr; });
  linePts.forEach(a => { if (a.length !== q + 1) throw new Error('line size ' + a.length); });
  const pIdx = new Map(); pts.forEach((P, i) => pIdx.set(P.join(','), i));
  return { N, pts, pIdx, linePts };
}
function subsetBruteForce(F) {
  const plane = buildPG(F);
  const { N, linePts } = plane;
  const mates = new Array(N * N).fill(null);
  for (const lp of linePts) for (let u = 0; u < lp.length; u++) for (let v = u + 1; v < lp.length; v++)
    mates[lp[u] * N + lp[v]] = lp.filter(pp => pp !== lp[u] && pp !== lp[v]);
  let count = 0, reached9 = 0;
  const inSet = new Uint8Array(N);
  const idx = new Array(9);
  function rec(start, depth) {
    if (depth === 9) {
      reached9++;
      for (let a = 0; a < 9; a++) for (let b = a + 1; b < 9; b++) {
        let m = 0; const arr = mates[idx[a] * N + idx[b]];
        for (const pp of arr) m += inSet[pp];
        if (m !== 1) return;
      }
      count++; return;
    }
    for (let v = start; v < N; v++) {
      let ok = true;
      for (let a = 0; a < depth; a++) {
        const arr = mates[Math.min(idx[a], v) * N + Math.max(idx[a], v)];
        let m = 0; for (const pp of arr) m += inSet[pp];
        if (m > 1) { ok = false; break; }
      }
      if (!ok) continue;
      idx[depth] = v; inSet[v] = 1;
      rec(v + 1, depth + 1);
      inSet[v] = 0;
    }
  }
  rec(0, 0);
  return { q: F.q, hesse_set_count: count, subsets_no_line_ge4: reached9 };
}
function anchoredSearch(F) {
  const plane = buildPG(F);
  const { N, pIdx, linePts } = plane;
  const lineOf = (i, j) => { for (const lp of linePts) if (lp.includes(i) && lp.includes(j)) return lp; throw new Error('no line'); };
  const A = pIdx.get('1,0,0'), B = pIdx.get('0,1,0'), D = pIdx.get('0,0,1');
  let sol = 0, degenerate = 0;
  const cgHist = new Map();
  const lBD = lineOf(B, D);
  for (const c of lineOf(A, B)) { if (c === A || c === B) continue;
    for (const g of lineOf(A, D)) { if (g === A || g === D || g === c) continue;
      let perCG = 0;
      for (const e of lineOf(c, g)) { if (e === c || e === g || e === A || e === B || e === D) continue;
        const f = lineOf(B, g).filter(x => lineOf(D, e).includes(x));
        if (f.length !== 1) continue;
        const fp = f[0];
        const h = lineOf(A, fp).filter(x => lineOf(B, e).includes(x));
        if (h.length !== 1) continue;
        const hp = h[0];
        const i = lineOf(A, e).filter(x => lineOf(c, fp).includes(x));
        if (i.length !== 1) continue;
        const ip = i[0];
        if (!lBD.includes(ip)) continue;
        if (!lineOf(g, hp).includes(ip)) continue;
        const set = [A, B, c, D, e, fp, g, hp, ip];
        if (new Set(set).size !== 9) continue;
        const inSet = new Uint8Array(N); set.forEach(s => inSet[s] = 1);
        let typeOK = true;
        for (const lp of linePts) { let cnt = 0; for (const pp of lp) cnt += inSet[pp]; if (cnt !== 0 && cnt !== 1 && cnt !== 3) { typeOK = false; break; } }
        if (!typeOK) { degenerate++; continue; }
        sol++; perCG++;
      }
      cgHist.set(perCG, (cgHist.get(perCG) || 0) + 1);
    }
  }
  const triples = N * (N - 1) * (N - F.q - 1);
  return { q: F.q, anchored_solutions: sol, derived_total: sol * triples / 432, degenerate_solutions: degenerate, per_cg_histogram: Object.fromEntries([...cgHist.entries()].sort()) };
}
function main() {
  const cfg = [[3, [0, 1], 1], [2, [1, 1, 1], 2], [5, [0, 1], 1], [7, [0, 1], 1], [2, [1, 0, 1, 1], 3], [3, [1, 0, 1], 2], [11, [0, 1], 1], [13, [0, 1], 1]];
  const subsetQ = new Set([3, 4, 5]);
  const out = { method_A_subset_bruteforce: [], method_B_anchored_replication: [] };
  for (const [p, mod, k] of cfg) {
    const F = makeGF(p, mod, k);
    if (subsetQ.has(F.q)) out.method_A_subset_bruteforce.push(subsetBruteForce(F));
    out.method_B_anchored_replication.push(anchoredSearch(F));
  }
  console.log(JSON.stringify(out));
}
if (typeof process !== 'undefined' && process.argv && process.argv[1] && String(process.argv[1]).endsWith('ag23_independent_verification.js')) main();
