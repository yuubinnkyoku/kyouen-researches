#!/usr/bin/env node
// debug_mismatch.js — MISMATCH(solvable) 事例の局所化
const u = parseInt(process.env.U2 || '289'), v = parseInt(process.env.V2 || '977'), cs = parseInt(process.env.CS || '1');
function gcdN(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function pellPeriodN(Dp, cap) { const a0 = Math.floor(Math.sqrt(Dp)); let m = 0, den = 1, a = a0, T = 0; do { m = den * a - m; den = (Dp - m * m) / den; a = Math.floor((a0 + m) / den); T++; if (T > cap) return null; } while (a !== 2 * a0); return T; }
function unitModM(Dp, T, m) { const a0 = Math.floor(Math.sqrt(Dp)); const idx = (T % 2 === 0) ? T - 1 : 2 * T - 1; let st_m = 0, den = 1, a = a0; let pm1 = 1 % m, p = a0 % m, qm1 = 0, q = 1 % m; for (let k = 1; k <= idx; k++) { st_m = den * a - st_m; den = (Dp - st_m * st_m) / den; a = Math.floor((a0 + st_m) / den); const np = (a * p + pm1) % m, nq = (a * q + qm1) % m; pm1 = p; p = np; qm1 = q; q = nq; } return [p, q]; }
function pairPowMod(x1, y1, k, Dp, m) { const Dw = ((Dp % m) + m) % m; let rx = 1 % m, ry = 0, bx = ((x1 % m) + m) % m, by = ((y1 % m) + m) % m, kk = k; while (kk > 0) { if (kk & 1) { const nx = (rx * bx + (Dw * ry % m) * by) % m, ny = (rx * by + ry * bx) % m; rx = nx; ry = ny; } kk = Math.floor(kk / 2); if (kk > 0) { const nx = (bx * bx + (Dw * by % m) * by) % m, ny = (2 * bx * by) % m; bx = nx; by = ny; } } return [rx, ry]; }
function primePowersOf(w) { const out = []; let n = w; for (let p = 2; p * p <= n; p++) { if (n % p === 0) { let pa = 1; while (n % p === 0) { n /= p; pa *= p; } out.push([p, pa]); } } if (n > 1) out.push([n, n]); return out; }
function invMod(a, m) { a = ((a % m) + m) % m; let or_ = a, r = m, os = 1, s = 0; while (r !== 0) { const q = Math.floor(or_ / r); const t = or_ - q * r; or_ = r; r = t; const t2 = os - q * s; os = s; s = t2; } if (or_ !== 1) throw new Error('no inv'); return ((os % m) + m) % m; }
function powmod(g, e, m) { g = ((g % m) + m) % m; let r = 1; while (e > 0) { if (e & 1) r = (r * g) % m; g = (g * g) % m; e = Math.floor(e / 2); } return r; }
function sqrtModPA(D, p, pa) { const Dp = ((D % p) + p) % p; let r = null; for (let x = 0; x < p; x++) if ((x * x) % p === Dp) { r = x; break; } if (r === null) return null; let pk = p; while (pk < pa) { const pk2 = pk * p; const diff = (r * r - (((D % pk2) + pk2) % pk2)) / pk; const d = (((-(diff % p)) + p) % p) * invMod((2 * r) % p, p) % p; r = r + d * pk; pk = pk2; } const rr = r % pa; if ((rr * rr) % pa !== ((D % pa) + pa) % pa) throw new Error('sqrt verify'); return rr; }
function orderIn(rho, p, pa) { const phi = pa / p * (p - 1); const fs = []; let n = phi; for (let q = 2; q * q <= n; q++) if (n % q === 0) { fs.push(q); while (n % q === 0) n /= q; } if (n > 1) fs.push(n); let ord = phi; for (const q of fs) { while (ord % q === 0 && powmod(rho, ord / q, pa) === 1) ord /= q; } return ord; }

let Ap, Bb;
if (cs === 1) { Ap = 2 * u * u + v * v; Bb = v * v - 2 * u * u; } else { Ap = u * u + 2 * v * v; Bb = 2 * v * v - u * u; }
const A = 3 * Ap, B = Bb, Q = Ap * Ap - Bb * Bb, P = A * A - B * B, Dpp = P / 8;
const w = u * v;
console.log({ u, v, cs, A, B, Q, P8: P / 8, w, gcdApBb: gcdN(Ap, Bb), Qis8: Q === 8 * u * u * v * v });
const T = pellPeriodN(Dpp, 1e9);
console.log('T=', T);
const [x1, y1] = unitModM(Dpp, T, w);
const Dw = Dpp % w;
console.log('eta mod w =', [x1, y1], 'norm mod w =', (((x1 * x1) % w) - ((Dw * ((y1 * y1) % w)) % w) % w + 2 * w) % w);
// orbit 手動
{
  let x = 1 % w, y = 0, k = 0, hit = null, ret = null;
  while (k < 3000 && hit === null && ret === null) { k++; const nx = (x1 * x + (Dw * y1 % w) * y) % w, ny = (x1 * y + y1 * x) % w; x = nx; y = ny; if (x === 0) hit = k; else if (x === 1 % w && y === 0) ret = k; }
  console.log('orbit: hit=', hit, 'return=', ret);
}
// criterion 詳細
const pps = primePowersOf(w);
console.log('prime powers:', pps);
for (const [p, pa] of pps) {
  const r = sqrtModPA(Dpp, p, pa);
  const xa = ((x1 % pa) + pa) % pa, ya = ((y1 % pa) + pa) % pa;
  const alpha = (xa + ya * r) % pa;
  const rho = (alpha * alpha) % pa;
  const ord = orderIn(rho, p, pa);
  console.log('p=' + p + ' pa=' + pa + ' r=' + r + ' alpha=' + alpha + ' rho=' + rho + ' ord=' + ord + (ord % 2 === 0 ? ' e=' + ord / 2 : ' ODD'));
  // η^e の x を直接確認
  if (ord % 2 === 0) {
    const [ex, ey] = pairPowMod(x1, y1, ord / 2, Dpp, pa);
    console.log('  eta^(ord/2) mod pa: x=' + ex + ' (0 であるべき)', 'rho^(ord/2)=', powmod(rho, ord / 2, pa), '(pa-1=' + (pa - 1) + ')');
    const [ex2, ey2] = pairPowMod(x1, y1, ord / 2, Dpp, w);
    console.log('  eta^(ord/2) mod w : x=' + ex2);
  }
}
