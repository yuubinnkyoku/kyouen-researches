// quadric_2adic.js — 2-adic (and odd-p) local factors of the quadric
//   Q(a,b,c,d) = a^2 + b^2 - c^2 - d^2 = h
// which is EXACTLY the correlation sum  sum_n r2(n) r2(n+h)
// (n = a^2+b^2 runs over level sets; r2 = #reps as sum of two squares).
//
// Method: G_k(s) = #{(x,y) mod 2^k : x^2+y^2 = s mod 2^k}  (histogram).
//   A(k,h)     = sum_s G(s) G(s-h)   = #{(a,b,c,d) mod 2^k : Q = h mod 2^k}
//   A_odd(k,h) = sum_{s odd} G(s) G(s-h)   (n odd class: (a,b) mixed parity)
// Ratios vs h=1 stabilize to the singular-series local factor ratios.
//
// Predictions from the measured gap-scan constants c_h = kappa(v2(h))*sig1odd(h):
//   A(k,h)/A(k,1)     -> L2(v)  = 2*kappa(v): v=0:1, v=1:1/2, v>=2: 2-3/2^v
//   A_odd(k,h)/A_odd(k,1) -> v=0:1, v=1:0, v>=2:2
// Usage: node quadric_2adic.js kmax
'use strict';
const kmax = parseInt(process.argv[2] || '13', 10);

function histPow2(k) {
  const M = 1 << k, mask = M - 1;
  const sq = new Int32Array(M);
  for (let x = 0; x < M; x++) { const t = (x * x) & mask; sq[x] = t; }
  const G = new Float64Array(M);
  for (let x = 0; x < M; x++) {
    const sx = sq[x];
    for (let y = 0; y < M; y++) G[(sx + sq[y]) & mask]++;
  }
  return G;
}
function histPowP(p, k) {
  const M = Math.pow(p, k);
  const sq = new Int32Array(M);
  for (let x = 0; x < M; x++) sq[x] = (x * x) % M;
  const G = new Float64Array(M);
  for (let x = 0; x < M; x++) {
    const sx = sq[x];
    for (let y = 0; y < M; y++) G[(sx + sq[y]) % M]++;
  }
  return G;
}
function corr(G, M, h, oddOnly) {
  let s = 0;
  for (let t = 0; t < M; t++) {
    const u = (t - h + M) % M; // G(t)*G(t-h): sum over s=t
    if (oddOnly && (t & 1) === 0) continue;
    s += G[t] * G[u];
  }
  return s;
}
function v2(h) { let v = 0, x = h; while ((x & 1) === 0) { v++; x >>= 1; } return v; }
function kappa(v) { return v === 0 ? 0.5 : 1 - 3 / Math.pow(2, v + 1); }
function sig1odd(h) { let s = 0; for (let d = 1; d <= h; d += 2) if (h % d === 0) s += 1 / d; return s; }

// ---- 2-adic ----
const out = { kmax, pow2: [], oddp: [] };
const H_LIST = [1, 2, 4, 6, 8, 12, 16, 20, 24, 32, 48, 64, 96, 128, 3, 5, 9, 15, 7, 192, 256];
for (let k = 8; k <= kmax; k++) {
  const M = 1 << k;
  const G = histPow2(k);
  const A1 = corr(G, M, 1, false), A1o = corr(G, M, 1, true);
  const row = { k, A1, A1odd: A1o, ratios: {} };
  for (const h of H_LIST) {
    const A = corr(G, M, h, false), Ao = corr(G, M, h, true);
    const v = v2(h);
    row.ratios[h] = {
      full: A / A1, full_pred: v === 0 ? 1 : (v === 1 ? 0.5 : 2 - 3 / Math.pow(2, v)),
      odd: Ao / A1o, odd_pred: v === 0 ? 1 : (v === 1 ? 0 : 2),
    };
  }
  out.pow2.push(row);
}

// ---- odd primes (Estermann local factors via Z_p-isomorphism) ----
// prediction: A_p(k,h)/A_p(k,1) -> (1 + 1/p + ... + 1/p^{v_p(h)})
for (const [p, k] of [[3, 6], [5, 4], [7, 3], [11, 3], [13, 3]]) {
  const M = Math.pow(p, k);
  const G = histPowP(p, k);
  const A1 = corr(G, M, 1, false);
  const row = { p, k, A1, ratios: {} };
  const hs = [1, p, p * p, p * p * p, 3, 3 * p, 5, 15].filter(x => x < M && x >= 1);
  for (const h of hs) {
    const A = corr(G, M, h, false);
    let a = 0, t = h; while (t % p === 0) { a++; t /= p; }
    let pred = 0; for (let j = 0; j <= a; j++) pred += 1 / Math.pow(p, j);
    row.ratios[h] = { val: A / A1, pred };
  }
  out.oddp.push(row);
}
console.log(JSON.stringify(out));
