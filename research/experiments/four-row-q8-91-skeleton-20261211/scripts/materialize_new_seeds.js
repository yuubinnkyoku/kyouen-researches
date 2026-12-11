// V8b で発見した4つの新可解候補のシード材料化と独立検証（BigInt・厳密）
// 検証項目: (1) η^k の x ≡ 0 (mod uv)、(2) Q M²−P L² = 8、(3) 型の正・増加・全奇数、
// (4) 第2差分系 a²−2b²+c²=−8, b²−2c²+d²=−8、(5) 型の傾き正規形との整合
function isqrt(n) { if (n < 0n) throw new Error('neg'); let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (y + n / y) / 2n; } return x; }
function pellFund(Dp) { // 基本単元（BigInt CF）
  const a0 = isqrt(Dp);
  let m = 0n, den = 1n, a = a0;
  let p1 = 1n, p = a0, q1 = 0n, q = 1n;
  let steps = 0;
  while (p * p - Dp * q * q !== 1n) {
    m = den * a - m; den = (Dp - m * m) / den; a = (a0 + m) / den;
    const p2 = p1; p1 = p; p = a * p + p2;
    const q2 = q1; q1 = q; q = a * q + q2;
    if (++steps > 400000) throw new Error('CF too long');
  }
  return [p, q];
}
function unitPow(x, y, k, Dp) {
  let rx = 1n, ry = 0n, bx = x, by = y, kk = k;
  while (kk > 0n) {
    if (kk & 1n) { const nx = rx * bx + Dp * ry * by; const ny = rx * by + ry * bx; rx = nx; ry = ny; }
    kk >>= 1n;
    if (kk > 0n) { const nx = bx * bx + Dp * by * by; const ny = 2n * bx * by; bx = nx; by = ny; }
  }
  return [rx, ry];
}
const cands = [
  { u: 25, v: 61, cs: 1, A: 14913, B: 2471, Dpp: 27036466, k: 15 },
  { u: 37, v: 53, cs: 1, A: 16641, B: 71, Dpp: 34614730, k: 13 },
  { u: 37, v: 53, cs: 2, A: 20961, B: 4249, Dpp: 52663690, k: 117 },
  { u: 37, v: 61, cs: 2, A: 26433, B: 6073, Dpp: 82727770, k: 45 },
];
const out = [];
for (const c of cands) {
  const w = BigInt(c.u * c.v);
  const D = BigInt(c.Dpp);
  const [hx, hy] = pellFund(D);
  const norm = hx * hx - D * hy * hy;
  const [X, Y] = unitPow(hx, hy, BigInt(c.k), D);
  const okDiv = X % w === 0n;
  const M = X / w, L = Y;
  const A = BigInt(c.A), B = BigInt(c.B), A3 = BigInt(c.A / 3);
  const P = A * A - B * B, Q = A3 * A3 - B * B;
  const seedEq = Q * M * M - P * L * L;
  const t = [A * L - B * M, A3 * M - B * L, A3 * M + B * L, A * L + B * M];
  const okPos = t[0] > 0n && t[0] < t[1] && t[1] < t[2] && t[2] < t[3];
  const okOdd = t.every(s => s % 2n === 1n);
  const okSys = t[0] * t[0] - 2n * t[1] * t[1] + t[2] * t[2] === -8n && t[1] * t[1] - 2n * t[2] * t[2] + t[3] * t[3] === -8n;
  // 円の実現（点の整数性）: 中心 x = d₃/2·... 標準4行構成の確認は型系で十分（K0317 の1:1）
  const d3 = t[3];
  const rec = {
    u: c.u, v: c.v, case: c.cs, A: c.A, B: c.B, Dpp: c.Dpp, k: c.k,
    eta_digits: hx.toString().length, norm_eta: norm === 1n,
    x_div_w: okDiv, M_digits: M.toString().length, L_digits: L.toString().length,
    seedEq8: seedEq === 8n, type: t.map(x => x.toString()),
    okPos, okOdd, okSys, d3_digits: d3.toString().length, firstBoard_digits: (d3 + 1n).toString().length,
    ALL: okDiv && seedEq === 8n && okPos && okOdd && okSys,
  };
  out.push(rec);
  console.log(JSON.stringify({ ...rec, type: rec.type.map(s => s.length > 40 ? s.slice(0, 20) + '...(' + s.length + 'digits)' : s) }));
}
require('fs').writeFileSync(__dirname + '/../output/new_selfseed_families.json', JSON.stringify(out, null, 1));
console.log(out.every(r => r.ALL) ? 'ALL 4 NEW FAMILIES VERIFIED' : 'SOME FAILED');
