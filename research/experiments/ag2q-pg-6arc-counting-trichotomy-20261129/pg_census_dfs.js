// pg_census_dfs.js - K1430: exhaustive PG(2,q) 6-arc DFS census with
// PG-completeness classification at size 6, for q = 5, 7, 9 (odd q).
// Directly tests the odd-q conjecture: PG-incomplete 6-arc <=> contained in a conic.
//
// Pre-registered predictions:
//   q=5: total 3,100 (=Theorem 1, =K1422); conic-type = C(6,6)*#conics = 3,100
//        (every conic has q+1=6 points) => complete 3,100 / incomplete 0
//   q=7: total 1,094,856 (=Theorem 1); conic-type = C(8,6)*16758 = 469,224
//        conjecture => complete 625,632 / incomplete 469,224
//   q=9: total 52,009,776 (=Theorem 1); conic-type = C(10,6)*58968 = 12,383,280
//        conjecture => complete 39,626,496 / incomplete 12,383,280
// (conic-type 6-arcs are always PG-incomplete: remaining conic points lie only
//  on tangents; and every 6-arc lies on at most one conic, so no double count.)
const fs = require('fs');

function makeGF(q) {
  if (q === 5 || q === 7) {
    return { mul: (a, b) => (a * b) % q, sub: (a, b) => (a - b + q) % q, add: (a, b) => (a + b) % q };
  }
  let p, h, modArr;
  if (q === 9) { p = 3; h = 2; modArr = [1, 0, 1]; } // t^2+1
  else if (q === 8) { p = 2; h = 3; modArr = [1, 1, 0, 1]; } // t^3+t+1
  else throw new Error('unsupported q ' + q);
  const digits = (v) => { const A = []; for (let i = 0; i < h; i++) { A.push(v % p); v = (v / p) | 0; } return A; };
  const fromDigits = (A) => { let val = 0, pp = 1; for (let i = 0; i < h; i++) { val += A[i] * pp; pp *= p; } return val; };
  const addT = new Int32Array(q * q), subT = new Int32Array(q * q), mulT = new Int32Array(q * q);
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
    const A = digits(a), B = digits(b);
    const S = [], D = [];
    for (let i = 0; i < h; i++) { S.push((A[i] + B[i]) % p); D.push((A[i] - B[i] + p) % p); }
    addT[a * q + b] = fromDigits(S);
    subT[a * q + b] = fromDigits(D);
    const C = new Int32Array(2 * h);
    for (let i = 0; i < h; i++) for (let j = 0; j < h; j++) C[i + j] = (C[i + j] + A[i] * B[j]) % p;
    for (let d = 2 * h - 2; d >= h; d--) {
      const c = C[d];
      if (c) { for (let i = 0; i <= h; i++) C[d - h + i] = (C[d - h + i] - c * modArr[i] % p + p) % p; C[d] = 0; }
    }
    mulT[a * q + b] = fromDigits(Array.from(C.slice(0, h)));
  }
  return { mul: (a, b) => mulT[a * q + b], sub: (a, b) => subT[a * q + b], add: (a, b) => addT[a * q + b] };
}

function run(q) {
  const t0 = Date.now();
  const gf = makeGF(q);
  // PG points: canonical nonzero triples (first nonzero coord = 1)
  const pts = [];
  const seen = new Set();
  for (let z = 0; z < q; z++) for (let y = 0; y < q; y++) for (let x = 0; x < q; x++) {
    if (x === 0 && y === 0 && z === 0) continue;
    let first = 0;
    if (x !== 0) first = x; else if (y !== 0) first = y; else first = z;
    let inv = 0;
    for (let u = 1; u < q; u++) if (gf.mul(u, first) === 1) { inv = u; break; }
    const key = [gf.mul(inv, x), gf.mul(inv, y), gf.mul(inv, z)].join(',');
    if (seen.has(key)) continue;
    seen.add(key);
    pts.push(key.split(',').map(Number));
  }
  const N = pts.length; // q^2+q+1
  const W = Math.ceil(N / 32);
  // line masks: for each ordered pair of distinct points, mask of the PG line through them
  // line through P1,P2 = {P : (P1 x P2) . P = 0}
  const lm = new Array(N * N);
  for (let i = 0; i < N; i++) {
    const [x1, y1, z1] = pts[i];
    for (let j = 0; j < N; j++) {
      if (i === j) continue;
      const [x2, y2, z2] = pts[j];
      const a = gf.sub(gf.mul(y1, z2), gf.mul(z1, y2));
      const b = gf.sub(gf.mul(z1, x2), gf.mul(x1, z2));
      const c = gf.sub(gf.mul(x1, y2), gf.mul(y1, x2));
      const m = new Uint32Array(W);
      let cnt = 0;
      for (let k = 0; k < N; k++) {
        const [x, y, z] = pts[k];
        const d = gf.add(gf.add(gf.mul(a, x), gf.mul(b, y)), gf.mul(c, z));
        if (d === 0) { m[(k / 32) | 0] |= 1 << (k % 32); cnt++; }
      }
      if (cnt !== q + 1) throw new Error(`line size ${cnt} != q+1 for q=${q}`);
      lm[i * N + j] = m;
    }
  }
  const full = new Uint32Array(W);
  for (let i = 0; i < N; i++) full[(i / 32) | 0] |= 1 << (i % 32);
  const caps = [0, 0, 0, 0, 0, 0, 0];
  let complete6 = 0;
  const chosen = new Int32Array(6);
  function dfs(start, depth, forb) {
    for (let p = start; p < N; p++) {
      const w = (p / 32) | 0, bit = 1 << (p % 32);
      if (forb[w] & bit) continue;
      caps[depth + 1]++;
      if (depth + 1 === 6) {
        // completeness: OR of 15 secant line masks over all PG points
        const words = new Uint32Array(W);
        const P = [chosen[0], chosen[1], chosen[2], chosen[3], chosen[4], p];
        for (let a = 0; a < 6; a++) {
          for (let b = a + 1; b < 6; b++) {
            const m = lm[P[a] * N + P[b]];
            for (let wq = 0; wq < W; wq++) words[wq] |= m[wq];
          }
        }
        let complete = true;
        for (let wq = 0; wq < W; wq++) if (words[wq] !== full[wq]) { complete = false; break; }
        if (complete) complete6++;
        continue;
      }
      chosen[depth] = p;
      const nf = new Uint32Array(W);
      for (let wq = 0; wq < W; wq++) nf[wq] = forb[wq];
      for (let k = 0; k < depth; k++) {
        const m = lm[p * N + chosen[k]];
        for (let wq = 0; wq < W; wq++) nf[wq] |= m[wq];
      }
      dfs(p + 1, depth + 1, nf);
    }
  }
  dfs(0, 0, new Uint32Array(W));
  return { q, N, caps: caps.slice(1, 7), complete6, wall_ms: Date.now() - t0 };
}

function main() {
  const expected = {
    5: { caps6: 3100, incomplete6: 0 },
    7: { caps6: 1094856, incomplete6: 469224 },
    9: { caps6: 52009776, incomplete6: 12383280 },
    8: { caps6: 8928192, incomplete6: 6867840 },
  };
  const checks = [];
  let all = true;
  for (const q of [5, 7, 8, 9]) {
    const r = run(q);
    const e = expected[q];
    const incomplete6 = r.caps[5] - r.complete6;
    const ok = r.caps[5] === e.caps6 && incomplete6 === e.incomplete6;
    if (!ok) all = false;
    checks.push({ check: `pg_dfs_q${q}`, pass: ok, detail: { q, N: r.N, caps: r.caps, complete6: r.complete6, incomplete6, expected_caps6: e.caps6, expected_incomplete6: e.incomplete6, wall_ms: r.wall_ms } });
    console.log(`[PASS? ${ok}] PG q=${q} N=${r.N} caps=${r.caps} complete6=${r.complete6} incomplete6=${incomplete6} (${r.wall_ms}ms)`);
  }
  const out = { all_pass: all, total: checks.length, failed: checks.filter(c => !c.pass).length, checks };
  fs.writeFileSync('out/pg_census_dfs.json', JSON.stringify(out, null, 1));
  console.log('ALL_PASS:', all);
}
main();
