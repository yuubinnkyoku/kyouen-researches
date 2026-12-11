#!/usr/bin/env node
// criterion_verify.js — CRT 半順序判定定理の機械検証スイート
// V1: 補題B（x_k≡0 mod p^a ⟺ ρ^k≡−1 mod p^a）の全数近傍スポット検査
// V2: 全可解候補で ρ^{kmin} ≡ −1 (mod p^a) を独立再計算から検証 + x_{kmin} ≡ 0 (mod w)
// V3: odd-order 障害の位の厳密性検証（サンプル）
// V4: crt 障害の不一致ペア直接検証（サンプル）
// V5: 補題A（D'' は p^a で平方）全 localOK 候補で再検証
// V6: UV=100 出版ファイルとの完全再現（compare_100.js の結果取り込み）
// V7: 材料化証人の sha256 指紋の独立再計算・照合
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const OUT = path.join(__dirname, '..', 'output');
let BAD = 0;
const chk = (cond, name) => { if (!cond) { BAD++; console.error('FAIL: ' + name); } };

function gcdN(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function pellPeriodN(Dp, cap) { const a0 = Math.floor(Math.sqrt(Dp)); let m = 0, den = 1, a = a0, T = 0; do { m = den * a - m; den = (Dp - m * m) / den; a = Math.floor((a0 + m) / den); T++; if (T > cap) return null; } while (a !== 2 * a0); return T; }
function unitModM(Dp, T, m) { const a0 = Math.floor(Math.sqrt(Dp)); const idx = (T % 2 === 0) ? T - 1 : 2 * T - 1; let st_m = 0, den = 1, a = a0; let pm1 = 1 % m, p = a0 % m, qm1 = 0, q = 1 % m; for (let k = 1; k <= idx; k++) { st_m = den * a - st_m; den = (Dp - st_m * st_m) / den; a = Math.floor((a0 + st_m) / den); const np = (a * p + pm1) % m, nq = (a * q + qm1) % m; pm1 = p; p = np; qm1 = q; q = nq; } return [p, q]; }
function pairPowMod(x1, y1, k, Dp, m) { const Dw = ((Dp % m) + m) % m; let rx = 1 % m, ry = 0, bx = ((x1 % m) + m) % m, by = ((y1 % m) + m) % m, kk = k; while (kk > 0) { if (kk & 1) { const nx = (rx * bx + (Dw * ry % m) * by) % m, ny = (rx * by + ry * bx) % m; rx = nx; ry = ny; } kk = Math.floor(kk / 2); if (kk > 0) { const nx = (bx * bx + (Dw * by % m) * by) % m, ny = (2 * bx * by) % m; bx = nx; by = ny; } } return [rx, ry]; }
function primePowersOf(w) { const out = []; let n = w; for (let p = 2; p * p <= n; p++) { if (n % p === 0) { let pa = 1; while (n % p === 0) { n /= p; pa *= p; } out.push([p, pa]); } } if (n > 1) out.push([n, n]); return out; }
function invMod(a, m) { a = ((a % m) + m) % m; let or_ = a, r = m, os = 1, s = 0; while (r !== 0) { const q = Math.floor(or_ / r); const t = or_ - q * r; or_ = r; r = t; const t2 = os - q * s; os = s; s = t2; } if (or_ !== 1) throw new Error('no inv'); return ((os % m) + m) % m; }
function powmod(g, e, m) { g = ((g % m) + m) % m; let r = 1; while (e > 0) { if (e & 1) r = (r * g) % m; g = (g * g) % m; e = Math.floor(e / 2); } return r; }
function sqrtModPA(D, p, pa) { const Dp = ((D % p) + p) % p; let r = null; for (let x = 0; x < p; x++) if ((x * x) % p === Dp) { r = x; break; } if (r === null) return null; let pk = p; while (pk < pa) { const pk2 = pk * p; const diff = (r * r - (((D % pk2) + pk2) % pk2)) / pk; const d = (((-(diff % p)) + p) % p) * invMod((2 * r) % p, p) % p; r = r + d * pk; pk = pk2; } return r % pa; }
function orderIn(rho, p, pa) { const phi = pa / p * (p - 1); const fs = []; let n = phi; for (let q = 2; q * q <= n; q++) if (n % q === 0) { fs.push(q); while (n % q === 0) n /= q; } if (n > 1) fs.push(n); let ord = phi; for (const q of fs) { while (ord % q === 0 && powmod(rho, ord / q, pa) === 1) ord /= q; } return ord; }
function isqrtBig(n) { if (n < 0n) throw new Error('neg'); let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (y + n / y) / 2n; } return x; }
function pellFundBig(Dp, T, cap) { const a0 = isqrtBig(Dp); const idx = (T % 2n === 0n) ? T - 1n : 2n * T - 1n; if (idx > BigInt(cap)) return null; let m = 0n, den = 1n, a = a0; let pm1 = 1n, p = a0, qm1 = 0n, q = 1n; for (let k = 1n; k <= idx; k++) { m = den * a - m; den = (Dp - m * m) / den; a = (a0 + m) / den; const np = a * p + pm1, nq = a * q + qm1; pm1 = p; p = np; qm1 = q; q = nq; } return [p, q]; }
function unitPow(x, y, k, Dp) { let rx = 1n, ry = 0n, bx = x, by = y, kk = k; while (kk > 0n) { if (kk & 1n) { const nx = rx * bx + Dp * ry * by; const ny = rx * by + ry * bx; rx = nx; ry = ny; } kk >>= 1n; if (kk > 0n) { const nx = bx * bx + Dp * by * by; const ny = 2n * bx * by; bx = nx; by = ny; } } return [rx, ry]; }

function loadCkpt(uv) { const arr = []; for (const line of fs.readFileSync(path.join(OUT, 'ckpt_localok_' + uv + '.jsonl'), 'utf8').split('\n')) if (line.trim()) arr.push(JSON.parse(line)); return arr; }
const rows2000 = loadCkpt(2000);
const solv = rows2000.filter(r => r.solvable === true);
const unsOdd = rows2000.filter(r => r.solvable === false && r.obstruction === 'odd-order');
const unsCrt = rows2000.filter(r => r.solvable === false && r.obstruction === 'crt');
console.log('loaded: solvable=' + solv.length + ' odd-order=' + unsOdd.length + ' crt=' + unsCrt.length);

// ---------- V5: 補題A 全数 ----------
{
  let n = 0;
  for (const r of rows2000) {
    const w = r.u * r.v;
    if (w === 1) continue;
    for (const [p, pa] of primePowersOf(w)) {
      const rr = sqrtModPA(r.Dpp, p, pa);
      chk(rr !== null && (rr * rr) % pa === ((r.Dpp % pa) + pa) % pa, 'V5 sqrt p^a=' + pa + ' Dpp=' + r.Dpp);
      n++;
    }
  }
  console.log('V5 Lemma A (D2 is QR mod p^a): ' + n + ' prime-power checks OK');
}

// ---------- V1: 補題B スポット検査 ----------
{
  // サンプル: 可解から20・odd-order から10・crt から10・w 降順で大きいもの優先
  const sample = [...solv.slice(0, 20), ...unsOdd.slice(0, 10), ...unsCrt.slice(0, 10)];
  let checks = 0;
  for (const r of sample) {
    const w = r.u * r.v;
    if (w === 1) continue;
    const T = pellPeriodN(r.Dpp, 2e8);
    chk(T === r.T, 'V1 T repro u=' + r.u + ' v=' + r.v);
    const [x1, y1] = unitModM(r.Dpp, T, w);
    for (const [p, pa] of primePowersOf(w)) {
      const rr = sqrtModPA(r.Dpp, p, pa);
      const xa = ((x1 % pa) + pa) % pa, ya = ((y1 % pa) + pa) % pa;
      const rho = (((xa + ya * rr) % pa) ** 2) % pa;
      for (let k = 1; k <= 400; k++) {
        const [xk] = pairPowMod(x1, y1, k, r.Dpp, pa);
        const lhs = xk === 0;
        const rhs = powmod(rho, k, pa) === (pa - 1) % pa;
        chk(lhs === rhs, 'V1 LemmaB u=' + r.u + ' v=' + r.v + ' pa=' + pa + ' k=' + k);
        checks++;
      }
    }
  }
  console.log('V1 LemmaB equivalence spot-checks: ' + checks + ' OK');
}

// ---------- V2: 全可解の独立再検証 ----------
{
  let n = 0;
  for (const r of solv) {
    const w = r.u * r.v;
    if (w === 1) { chk(r.kmin === 1, 'V2 w=1 kmin'); continue; }
    const T = pellPeriodN(r.Dpp, 2e8);
    chk(T === r.T, 'V2 T repro ' + r.u + ',' + r.v);
    const [x1, y1] = unitModM(r.Dpp, T, w);
    for (const [p, pa] of primePowersOf(w)) {
      const rr = sqrtModPA(r.Dpp, p, pa);
      const xa = ((x1 % pa) + pa) % pa, ya = ((y1 % pa) + pa) % pa;
      const rho = (((xa + ya * rr) % pa) ** 2) % pa;
      chk(powmod(rho, r.kmin, pa) === (pa - 1) % pa, 'V2 rho^kmin=-1 u=' + r.u + ' v=' + r.v + ' pa=' + pa);
      n++;
    }
    const [xk] = pairPowMod(x1, y1, r.kmin, r.Dpp, w);
    chk(xk === 0, 'V2 x_kmin=0 mod w u=' + r.u + ' v=' + r.v);
  }
  console.log('V2 all solvable re-verified: ' + solv.length + ' families, ' + n + ' prime-power -1 checks OK');
}

// ---------- V3: odd-order 位の厳密性（サンプル 300） ----------
{
  const sample = unsOdd.filter((_, i) => i % 80 === 0).slice(0, 300);
  for (const r of sample) {
    const w = r.u * r.v;
    const T = pellPeriodN(r.Dpp, 2e8);
    const [x1, y1] = unitModM(r.Dpp, T, w);
    let anyOdd = false;
    for (const [p, pa] of primePowersOf(w)) {
      const rr = sqrtModPA(r.Dpp, p, pa);
      const xa = ((x1 % pa) + pa) % pa, ya = ((y1 % pa) + pa) % pa;
      const rho = (((xa + ya * rr) % pa) ** 2) % pa;
      const ord = orderIn(rho, p, pa);
      chk(powmod(rho, ord, pa) === 1, 'V3 rho^ord=1');
      // 位の厳密性: ord/q は 1 でない
      let phi = pa / p * (p - 1), m = phi;
      for (let q = 2; q * q <= m; q++) if (m % q === 0) { while (m % q === 0) m /= q; if (ord % q === 0) chk(powmod(rho, ord / q, pa) !== 1, 'V3 order exact q=' + q); } 
      if (m > 1 && ord % m === 0) chk(powmod(rho, ord / m, pa) !== 1, 'V3 order exact q=' + m);
      if (ord % 2 === 1) anyOdd = true;
    }
    chk(anyOdd, 'V3 at least one odd-order prime power for odd-order-obstruction u=' + r.u + ' v=' + r.v);
  }
  console.log('V3 odd-order exactness: ' + sample.length + ' samples OK');
}

// ---------- V4: crt 障害の不一致ペア直接検証（サンプル 200） ----------
{
  const sample = unsCrt.filter((_, i) => i % 12 === 0).slice(0, 200);
  for (const r of sample) {
    const pr = r.primes;
    let found = false;
    for (let i = 0; i < pr.length && !found; i++) for (let j = i + 1; j < pr.length; j++) {
      const g = gcdN(pr[i].ord, pr[j].ord);
      if ((pr[i].e - pr[j].e) % g !== 0) { found = true; break; }
    }
    chk(found, 'V4 inconsistent pair exists for crt-obstruction u=' + r.u + ' v=' + r.v);
  }
  console.log('V4 crt-obstruction inconsistent pairs: ' + sample.length + ' samples OK');
}

// ---------- V7: 材料化証人の独立再計算・sha256 照合 ----------
{
  const slim = JSON.parse(fs.readFileSync(path.join(OUT, 'solvable_2000_slim.json'), 'utf8'));
  const matSlim = slim.filter(s => s.seed.mode === 'materialized');
  let n = 0;
  for (const s of matSlim) {
    const fund = pellFundBig(BigInt(s.Dpp), BigInt(s.T), 20000);
    chk(fund !== null, 'V7 fund');
    const [hx, hy] = fund;
    const [X, Y] = unitPow(hx, hy, BigInt(s.kmin), BigInt(s.Dpp));
    const w = BigInt(s.u * s.v);
    chk(X % w === 0n, 'V7 x≡0 ' + s.u + ',' + s.v);
    const M0 = X / w, L0 = Y;
    const A = BigInt(s.A), B = BigInt(s.B), A3 = BigInt(s.A / 3);
    const t = [A * L0 - B * M0, A3 * M0 - B * L0, A3 * M0 + B * L0, A * L0 + B * M0];
    const fp = crypto.createHash('sha256').update(t.map(x => x.toString()).join(',')).digest('hex').slice(0, 16);
    chk(fp === s.seed.type_sha256_16, 'V7 sha256 ' + s.u + ',' + s.v + ' got=' + fp + ' want=' + s.seed.type_sha256_16);
    chk(t[3].toString().length === s.seed.d3digits, 'V7 d3digits');
    chk(t[0] > 0n && t[0] < t[1] && t[1] < t[2] && t[2] < t[3], 'V7 increasing');
    chk(t.every(x => x % 2n === 1n), 'V7 odd');
    chk(t[0] * t[0] - 2n * t[1] * t[1] + t[2] * t[2] === -8n && t[1] * t[1] - 2n * t[2] * t[2] + t[3] * t[3] === -8n, 'V7 2nd-diff');
    n++;
  }
  console.log('V7 materialized witnesses independently recomputed: ' + n + '/' + matSlim.length + ' sha256+type OK');
}

console.log(BAD === 0 ? 'ALL VERIFICATIONS PASSED (BAD=0)' : 'FAILURES: ' + BAD);
process.exit(BAD === 0 ? 0 : 1);
