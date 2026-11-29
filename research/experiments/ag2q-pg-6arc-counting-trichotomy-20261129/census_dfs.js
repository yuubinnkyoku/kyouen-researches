// census_dfs.js - K1430: exhaustive AG(2,q) cap DFS census up to size 6,
// with completeness classification at size 6, for q = 5, 7, 8, 9.
// Deterministic counting; no randomness.
//
// Expected (pre-registered / published calibrations):
//   q=5: 6-caps 1,000, complete 1,000                      [K1423]
//   q=7: 6-caps 460,992, complete 271,656                  [K1427]
//   q=8: 6-caps 4,158,336, complete 959,616                [K1429]
//   q=9: 6-caps 26,290,656 (K1430 prediction), complete 20,030,976
//        (all non-conic complete; incomplete = 6,259,680 = all conic-type)
//
// Dev bugs fixed in this version (to be disclosed in completion log):
//  (1) coverage words accumulated with |= keep JS int32 sign; compared
//      against unsigned Uint32 full mask -> complete6 always 0 for q>=7.
//      Fixed with >>> 0.
//  (2) extension-field addition was integer (x1 + t*dx) % q; GF(8)/GF(9)
//      addition is digit-wise. Fixed with proper add/sub/mul tables.
const fs = require('fs');

function makeGF(q) {
  if (q === 5 || q === 7) {
    return { mul: (a, b) => (a * b) % q, sub: (a, b) => (a - b + q) % q, add: (a, b) => (a + b) % q };
  }
  let p, h, modArr;
  if (q === 8) { p = 2; h = 3; modArr = [1, 1, 0, 1]; } // t^3+t+1
  else if (q === 9) { p = 3; h = 2; modArr = [1, 0, 1]; } // t^2+1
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
  const N = q * q;
  const W = Math.ceil(N / 32);
  // line masks: lm[i*N+j] = Uint32Array(W) of affine points on AG-line through i,j
  const lm = new Array(N * N);
  for (let i = 0; i < N; i++) {
    for (let j = 0; j < N; j++) {
      if (i === j) continue;
      const x1 = i % q, y1 = (i / q) | 0, x2 = j % q, y2 = (j / q) | 0;
      const dx = gf.sub(x2, x1), dy = gf.sub(y2, y1);
      const m = new Uint32Array(W);
      for (let t = 0; t < q; t++) {
        const x = gf.add(x1, gf.mul(t, dx));
        const y = gf.add(y1, gf.mul(t, dy));
        const id = y * q + x;
        m[(id / 32) | 0] |= 1 << (id % 32);
      }
      lm[i * N + j] = m;
    }
  }
  const full = new Uint32Array(W);
  for (let i = 0; i < N; i++) full[(i / 32) | 0] |= 1 << (i % 32);
  const caps = [0, 0, 0, 0, 0, 0, 0];
  let complete6 = 0;
  const chosen = new Int32Array(6);
  const pts = [0, 0, 0, 0, 0, 0];
  function dfs(start, depth, forb) {
    for (let p = start; p < N; p++) {
      const w = (p / 32) | 0, bit = 1 << (p % 32);
      if (forb[w] & bit) continue;
      caps[depth + 1]++;
      if (depth + 1 === 6) {
        pts[5] = p;
        // completeness: OR of the 15 secant line masks (unsigned compare)
        const words = new Uint32Array(W);
        for (let a = 0; a < 6; a++) {
          pts[a] = a < 5 ? chosen[a] : p;
          for (let b = a + 1; b < 6; b++) {
            const m = lm[pts[a] * N + (b === 5 ? p : chosen[b])];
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
  return { q, caps: caps.slice(1, 7), complete6, wall_ms: Date.now() - t0 };
}

function main() {
  const expected = {
    5: { caps6: 1000, complete6: 1000 },
    7: { caps6: 460992, complete6: 271656 },
    8: { caps6: 4158336, complete6: 959616 },
    9: { caps6: 26290656, complete6: 20030976 },
  };
  const checks = [];
  let all = true;
  const results = [];
  for (const q of [5, 7, 8, 9]) {
    const r = run(q);
    results.push(r);
    const e = expected[q];
    const ok = r.caps[5] === e.caps6 && r.complete6 === e.complete6;
    if (!ok) all = false;
    checks.push({ check: `dfs_q${q}`, pass: ok, detail: { q, caps: r.caps, complete6: r.complete6, expected_caps6: e.caps6, expected_complete6: e.complete6, wall_ms: r.wall_ms } });
    console.log(`[PASS? ${ok}] q=${q} caps=${r.caps} complete6=${r.complete6} (${r.wall_ms}ms)`);
  }
  const out = { all_pass: all, total: checks.length, failed: checks.filter(c => !c.pass).length, checks };
  fs.writeFileSync('out/census_dfs.json', JSON.stringify(out, null, 1));
  console.log('ALL_PASS:', all);
}
main();
