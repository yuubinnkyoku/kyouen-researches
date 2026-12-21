#!/usr/bin/env node
// pell_calib.js — 9/1 族の n=1..7 予測（キャリブレーション）と F8 シードの検証。
// foliation 正規形 (K0317 / q48-pell-foliation-two-new-families-20261015):
//   a = A L − (3B/g) M,  b = (A/g) M − B L,  c = (A/g) M + B L,  d = A L + (3B/g) M
//   P = A²−B², Q = (A²−9B²)/g², g = gcd(A,3),  Q M² − P L² = 8
// 9/1 族: (A,B,g) = (9,1,3) → P=80, Q=8 → 8M²−80L²=8 ⟺ M²−10L²=1
//   ε = 19+6√10, (L,M)_n = (v_n, u_n) of ε^n.
'use strict';
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
const B = BigInt;
function isqrt(v) { // BigInt isqrt
  if (v < 2n) return v;
  let x = 1n << BigInt(Math.ceil(v.toString(2).length / 2));
  while (true) {
    const y = (x + v / x) >> 1n;
    if (y >= x) break; x = y;
  }
  while (x * x > v) x -= 1n;
  while ((x + 1n) * (x + 1n) <= v) x += 1n;
  return x;
}
// 第2差分系の検査 + 円構成検査
function verifyTuple(t, label) {
  const [a, b, c, d] = t.map(B);
  const e1 = a * a - 2n * b * b + c * c;
  const e2 = b * b - 2n * c * c + d * d;
  const ok = e1 === -8n && e2 === -8n;
  // 円: x²+y²−dx+Cy+E=0, C=(a²−b²)/4−1, E=(d²−a²)/4
  const C = (a * a - b * b) / 4n - 1n, E = (d * d - a * a) / 4n;
  let onCircle = true;
  const pts = [];
  for (let h = 0n; h < 4n; h++) {
    const sh = [a, b, c, d][Number(h)];
    const ch = (d - sh) / 2n;
    pts.push([ch, h], [d - ch, h]);
  }
  for (const [x, y] of pts) if (x * x + y * y - d * x + C * y + E !== 0n) onCircle = false;
  const inc = a > 0n && a < b && b < c && c < d;
  const odd = t.every((s) => B(s) % 2n === 1n);
  console.log(label + ' |s|=(' + t.join(',') + ') 2ndDiff=' + (ok ? 'OK' : 'FAIL') +
    ' circle=' + (onCircle ? 'OK' : 'FAIL') + ' inc=' + inc + ' odd=' + odd);
  return ok && onCircle && inc && odd;
}

// ---- 9/1 族 ----
console.log('== 9/1 family: (A,B,g)=(9,1,3), P=80, Q=8, Pell M²−10L²=1, ε=19+6√10 ==');
let u = 19n, v = 6n; // ε^1
const known = {
  1: [35, 51, 63, 73], 2: [1331, 1935, 2391, 2773], 3: [50543, 73479, 90795, 105301],
  4: [1919303, 2790267, 3447819, 3998665], 5: [72882971, 105956667, 130926327, 151843969],
};
let allOK = true;
for (let n = 1; n <= 7; n++) {
  const L = v, M = u; // (L,M)
  const tuple = [9n * L - M, 3n * M - L, 3n * M + L, 9n * L + M].map(Number);
  const kn = known[n];
  let matchStr = '';
  if (kn) matchStr = (JSON.stringify(tuple) === JSON.stringify(kn) ? '  [matches published n=' + n + ']' : '  [MISMATCH vs published!]');
  const ok = verifyTuple(tuple, '  n=' + n + ' (u,v)=(' + u + ',' + v + ')');
  console.log('    d3=' + tuple[3] + ' firstBoard=' + (tuple[3] + 1) + matchStr);
  if (!ok) allOK = false;
  if (kn && JSON.stringify(tuple) !== JSON.stringify(kn)) allOK = false;
  // ε^{n+1}
  const nu = u * 19n + v * 60n, nv = u * 6n + v * 19n; u = nu; v = nv;
}
console.log('  9/1 calibration: ' + (allOK ? 'ALL OK' : 'SOME FAIL'));

// ---- F8 シード検証 ----
console.log('== F8 seed: (A,B,g,L,M) = (181273,40152,1,223,291) ==');
{
  const A = 181273n, Bb = 40152n, g = 1n, L = 223n, M = 291n;
  const P = A * A - Bb * Bb, Q = (A * A - 9n * Bb * Bb) / (g * g);
  const D = P * Q;
  const resid = Q * M * M - P * L * L;
  const r = isqrt(D);
  const nonSq = r * r !== D;
  const gPQ = gcd(P, Q);
  console.log('  P=' + P + ' Q=' + Q + ' D=PQ=' + D);
  console.log('  QM²−PL²=' + resid + (resid === 8n ? ' OK' : ' FAIL') + '  D nonsquare=' + nonSq + '  gcd(P,Q)=' + gPQ);
  const tuple = [A * L - (3n * Bb / g) * M, (A / g) * M - Bb * L, (A / g) * M + Bb * L, A * L + (3n * Bb / g) * M].map(Number);
  verifyTuple(tuple, '  seed reconstruction');
  // X²−DY²=8Q の検査 (X=QM, Y=L)
  const X = Q * M, Y = L;
  console.log('  X²−DY²=' + (X * X - D * Y * Y) + ' (expect 8Q=' + 8n * Q + ')');
}
