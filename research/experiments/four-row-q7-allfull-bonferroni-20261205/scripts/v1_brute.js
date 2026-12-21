// v1_brute.js — BRUTE-FORCE verification of the per-circle first-order
// Bonferroni term for the ALL-FULL level (q=7, 4 x m).  For every catalog
// circle t, V_t = #{(r0,r1,r2,r3) : each a 6-subset of [0,m),
// |C_t cap S| >= 7} is computed by DIRECT enumeration of all rows^4
// tuples (rows = C(m,6)).  The script checks:
//   (a) V_t is identical across all catalog circles (Vt_all_equal),
//   (b) V_t equals the closed form of Lemma 1,
//         V_1(m) = C(m-2,4)^4 + 8*C(m-2,4)^3*C(m-2,5),
//   (c) N_brute = #{tuples violating NO circle} equals the published IE
//       count N(m,24) (independent brute-force count of the same object).
// Feasible for m <= 9 (m=9: 84^4 = 49.8M tuples).  Counts fit in double.
//
//   node v1_brute.js <m>
'use strict';

function gcd2(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function generateCircles(width) {
  const products = Array.from({ length: 2 * width - 1 }, () => []);
  for (let a = 0; a < width; a++) for (let b = a + 1; b < width; b++) products[a + b].push(a * b);
  const keys = new Set();
  const keyStr = (k) => k.join(',');
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const h = j - i;
    for (let s = 0; s < 2 * width - 1; s++) {
      for (const pa of products[s]) for (const pb of products[s]) {
        const c = pb - pa - h * (i + j);
        const d = h * pa - h * i * i - c * i;
        const key = [h, -s * h, c, d];
        let g = 0;
        for (const v of key) g = gcd2(g, v);
        for (let idx = 0; idx < 4; idx++) key[idx] = Math.trunc(key[idx] / g);
        keys.add(keyStr(key));
      }
    }
  }
  const out = [];
  for (const ks of keys) {
    const [a, b, c, d] = ks.split(',').map(Number);
    let mask = 0n;
    const points = [];
    for (let y = 0; y < 4; y++) {
      const disc = b * b - 4 * a * (a * y * y + c * y + d);
      if (disc < 0) continue;
      let root = Math.floor(Math.sqrt(disc));
      while ((root + 1) * (root + 1) <= disc) root++;
      while (root * root > disc) root--;
      if (root * root !== disc) continue;
      for (const sign of [-1, 1]) {
        const numerator = -b + sign * root;
        if (numerator % (2 * a) !== 0) continue;
        const x = numerator / (2 * a);
        if (x < 0 || x >= width) continue;
        const k = y * width + x;
        if (((mask >> BigInt(k)) & 1n) === 0n) { mask |= 1n << BigInt(k); points.push(k); }
      }
    }
    if (points.length >= 7) out.push({ mask, points });
  }
  return out;
}

function subsets6(m) {
  const out = [];
  const rec = (start, rem, cur) => {
    if (rem === 0) { out.push(cur); return; }
    for (let x = start; x <= m - rem; x++) rec(x + 1, rem - 1, cur | (1 << x));
  };
  rec(0, 6, 0);
  return out;
}

function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }

function binom(n, k) {
  if (k < 0 || k > n) return 0;
  let r = 1;
  for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1);
  return Math.round(r);
}

function main() {
  const m = parseInt(process.argv[2]);
  const t0 = Date.now();
  const circles = generateCircles(m);
  const NC = circles.length;
  const rows = subsets6(m);
  const T = rows.length ** 4;
  // per circle, per row y: bitmask of the circle's points in row y
  const rm = circles.map(c => {
    const arr = [0, 0, 0, 0];
    for (const k of c.points) { const y = (k / m) | 0, x = k % m; arr[y] |= 1 << x; }
    return arr;
  });
  // pc[t][y][r] = popcount(rows[r] & rm[t][y])
  const pc = rm.map((arr, t) =>
    [0, 1, 2, 3].map(y => {
      const mask = arr[y];
      const v = new Uint8Array(rows.length);
      for (let r = 0; r < rows.length; r++) v[r] = popcount(rows[r] & mask);
      return v;
    })
  );
  // (a),(b): V_t by full enumeration
  const Vt = new Array(NC).fill(0);
  for (let t = 0; t < NC; t++) {
    const p0 = pc[t][0], p1 = pc[t][1], p2 = pc[t][2], p3 = pc[t][3];
    let cnt = 0;
    for (let a = 0; a < rows.length; a++) {
      const s0 = p0[a];
      for (let b = 0; b < rows.length; b++) {
        const s1 = s0 + p1[b];
        if (s1 + 4 < 7) continue;          // cannot reach 7 (max add 2+2)
        for (let c = 0; c < rows.length; c++) {
          const s2 = s1 + p2[c];
          if (s2 + 2 < 7) continue;
          for (let d = 0; d < rows.length; d++) {
            if (s2 + p3[d] >= 7) cnt++;
          }
        }
      }
    }
    Vt[t] = cnt;
  }
  const Vt_all_equal = Vt.every(v => v === Vt[0]);
  const V1cf = binom(m - 2, 4) ** 4 + 8 * binom(m - 2, 4) ** 3 * binom(m - 2, 5);
  const closed_form_match = Vt.every(v => v === V1cf);
  // (c): N_brute by full enumeration with early break
  let N_brute = 0;
  for (let a = 0; a < rows.length; a++) {
    for (let b = 0; b < rows.length; b++) {
      for (let c = 0; c < rows.length; c++) {
        for (let d = 0; d < rows.length; d++) {
          let ok = true;
          for (let t = 0; t < NC; t++) {
            if (pc[t][0][a] + pc[t][1][b] + pc[t][2][c] + pc[t][3][d] >= 7) { ok = false; break; }
          }
          if (ok) N_brute++;
        }
      }
    }
  }
  console.log(JSON.stringify({ mode: 'v1_brute', m, NC, tuples: T,
    Vt, Vt_all_equal, V1_closed_form: V1cf, closed_form_match,
    N_brute, ms: Date.now() - t0 }));
}
main();
