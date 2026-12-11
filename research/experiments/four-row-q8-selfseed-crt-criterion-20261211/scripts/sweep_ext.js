#!/usr/bin/env node
// sweep_ext.js — 自己増殖（Pell-integral）傾き掃引の拡張（K2146 T4'' → u,v ≤ UV）
// 2つの独立した厳密可解性判定を相互検証する:
//   (a) mod-w 単元軌道: η^k mod w の x≡0 を (1,0) 帰還まで反復（V8b と同じ原理）
//   (b) CRT 半順序判定（新規・定理）: 素数冪 p^a || w ごとに ρ_p=(x1+y1√D'')² mod p^a
//       の位 m_p を計算。可解 ⟺ 全 m_p 偶数 ∧ k≡m_p/2 (mod m_p) が CRT 可解。
// リセット耐性: localOK 候補の結果を JSONL に逐次追記し、RESUME=1 で再開。
const fs = require('fs');
const path = require('path');

const UV = parseInt(process.env.UV || '300', 10);
const ORBIT_CAP = parseInt(process.env.ORBIT_CAP || '100000000', 10);
const CF_CAP = parseInt(process.env.CF_CAP || '200000000', 10);
const ORBIT_MAX_W = parseInt(process.env.ORBIT_MAX_W || String(UV * UV), 10); // これ超の w は軌道スキップ（CRT で決定）
const RESUME = process.env.RESUME === '1';
const OUTDIR = process.env.OUTDIR || path.join(__dirname, '..', 'output');
const CKPT = path.join(OUTDIR, 'ckpt_localok_' + UV + '.jsonl');

fs.mkdirSync(OUTDIR, { recursive: true });

function gcdN(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function smallestFactor(n) { for (let p = 2; p * p <= n; p++) if (n % p === 0) return p; return n; }
function localOK(uv) {
  if (uv % 2 === 0) return false;
  let n = uv;
  while (n > 1) { const p = smallestFactor(n); if (p % 4 !== 1) return false; do { n /= p; } while (n % p === 0); }
  return true;
}
function isqrtBig(n) { if (n < 0n) throw new Error('neg'); let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (y + n / y) / 2n; } return x; }
// CF 周期（Number・状態は厳密）+ 1周期の Σlog10(a)（単元桁数推定用）
function pellPeriodN(Dp, cap) {
  const a0 = Math.floor(Math.sqrt(Dp));
  let m = 0, den = 1, a = a0, T = 0, S = 0;
  do {
    m = den * a - m; den = (Dp - m * m) / den; a = Math.floor((a0 + m) / den); T++;
    S += Math.log10(a + 1);
    if (T > cap) return null;
  } while (a !== 2 * a0);
  return { T, S };
}
// 基本単元 mod m（CF 漸化式を mod m で・Number 厳密・ノルムは (−1)^idx = +1）
function unitModM(Dp, T, m) {
  const a0 = Math.floor(Math.sqrt(Dp));
  const idx = (T % 2 === 0) ? T - 1 : 2 * T - 1;
  let st_m = 0, den = 1, a = a0;
  let pm1 = 1 % m, p = a0 % m, qm1 = 0, q = 1 % m;
  for (let k = 1; k <= idx; k++) {
    st_m = den * a - st_m; den = (Dp - st_m * st_m) / den; a = Math.floor((a0 + st_m) / den);
    const np = (a * p + pm1) % m, nq = (a * q + qm1) % m;
    pm1 = p; p = np; qm1 = q; q = nq;
  }
  return [p, q];
}
// 軌道: η^k mod w の x≡0 を (1,0) 帰還まで（純周期・全単射）。返り値 {kmin, ord}
function orbitMinK(w, Dp, x1, y1, cap) {
  if (w === 1) return { kmin: 1, ord: 1 };
  const Dw = Dp % w;
  let x = 1 % w, y = 0, k = 0;
  while (k < cap) {
    k++;
    const nx = (x1 * x + (Dw * y1 % w) * y) % w, ny = (x1 * y + y1 * x) % w;
    x = nx; y = ny;
    if (x === 0) return { kmin: k, ord: null };
    if (x === 1 % w && y === 0) return { kmin: null, ord: k };
  }
  return { kmin: null, ord: 'INCOMPLETE' };
}
// ---- CRT 半順序判定 ----
function primePowersOf(w) { const out = []; let n = w; for (let p = 2; p * p <= n; p++) { if (n % p === 0) { let pa = 1; while (n % p === 0) { n /= p; pa *= p; } out.push([p, pa]); } } if (n > 1) out.push([n, n]); return out; }
function invMod(a, m) { a = ((a % m) + m) % m; let or_ = a, r = m, os = 1, s = 0; while (r !== 0) { const q = Math.floor(or_ / r); const t = or_ - q * r; or_ = r; r = t; const t2 = os - q * s; os = s; s = t2; } if (or_ !== 1) throw new Error('no inv ' + a + ' mod ' + m); return ((os % m) + m) % m; }
function powmod(g, e, m) { g = ((g % m) + m) % m; let r = 1; while (e > 0) { if (e & 1) r = (r * g) % m; g = (g * g) % m; e = Math.floor(e / 2); } return r; }
// √D mod p^a（p と D 互いに素・桁上げ Hensel）
function sqrtModPA(D, p, pa) {
  const Dp = ((D % p) + p) % p;
  let r = null;
  for (let x = 0; x < p; x++) if ((x * x) % p === Dp) { r = x; break; }
  if (r === null) return null;
  let pk = p;
  while (pk < pa) {
    const pk2 = pk * p;
    const diff = (r * r - (((D % pk2) + pk2) % pk2)) / pk; // (r²−D)/p^k（整数）
    const d = (((-(diff % p)) + p) % p) * invMod((2 * r) % p, p) % p;
    r = r + d * pk;
    pk = pk2;
  }
  const rr = r % pa;
  if ((rr * rr) % pa !== ((D % pa) + pa) % pa) throw new Error('sqrtModPA verify failed');
  return rr;
}
function orderIn(rho, p, pa) {
  const phi = pa / p * (p - 1);
  const fs = []; let n = phi;
  for (let q = 2; q * q <= n; q++) if (n % q === 0) { fs.push(q); while (n % q === 0) n /= q; }
  if (n > 1) fs.push(n);
  let ord = phi;
  for (const q of fs) { while (ord % q === 0 && powmod(rho, ord / q, pa) === 1) ord /= q; }
  return ord;
}
function criterionK(w, Dp, x1, y1) {
  if (w === 1) return { solvable: true, kmin: 1, primes: [], obstruction: null };
  const pps = primePowersOf(w);
  const infos = [];
  for (const [p, pa] of pps) {
    const r = sqrtModPA(Dp, p, pa);
    if (r === null) throw new Error('LEMMA A VIOLATED: no sqrt D2=' + Dp + ' pa=' + pa);
    const x = ((x1 % pa) + pa) % pa, y = ((y1 % pa) + pa) % pa;
    const alpha = (x + y * r) % pa;
    const rho = (alpha * alpha) % pa; // ρ = α/β = α²（αβ = norm ≡ 1 mod pa）
    const ord = orderIn(rho, p, pa);
    const ok = ord % 2 === 0;
    infos.push({ p, pa, rho, ord, e: ok ? ord / 2 : null, ok });
  }
  if (infos.some(i => !i.ok)) return { solvable: false, kmin: null, primes: infos, obstruction: 'odd-order' };
  let k = infos[0].e, M = infos[0].ord;
  for (let i = 1; i < infos.length; i++) {
    const e2 = infos[i].e, m2 = infos[i].ord;
    const g = gcdN(M, m2);
    if ((e2 - k) % g !== 0) return { solvable: false, kmin: null, primes: infos, obstruction: 'crt' };
    const Mg = M / g, m2g = m2 / g;
    const diff = (((e2 - k) / g) % m2g + m2g) % m2g;
    const t = diff * invMod(Mg % m2g, m2g) % m2g;
    k = k + M * t;
    M = M / g * m2;
    k = ((k % M) + M) % M;
  }
  if (k === 0) k = M; // 理論上不起きないが念のため
  return { solvable: true, kmin: k, primes: infos, obstruction: null };
}
// ---- 材料化（BigInt・V8 と同じ） ----
function pellFundBig(Dp, T, cap) {
  const a0 = isqrtBig(Dp);
  const idx = (T % 2n === 0n) ? T - 1n : 2n * T - 1n;
  if (idx > BigInt(cap)) return null;
  let m = 0n, den = 1n, a = a0;
  let pm1 = 1n, p = a0, qm1 = 0n, q = 1n;
  for (let k = 1n; k <= idx; k++) {
    m = den * a - m; den = (Dp - m * m) / den; a = (a0 + m) / den;
    const np = a * p + pm1, nq = a * q + qm1;
    pm1 = p; p = np; qm1 = q; q = nq;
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
// ペアの冪 mod m（(x,y) を ℤ[√D'']/m の元として冪算）
function pairPowMod(x1, y1, k, Dp, m) {
  const Dw = ((Dp % m) + m) % m;
  let rx = 1 % m, ry = 0, bx = ((x1 % m) + m) % m, by = ((y1 % m) + m) % m, kk = k;
  while (kk > 0) {
    if (kk & 1) { const nx = (rx * bx + (Dw * ry % m) * by) % m, ny = (rx * by + ry * bx) % m; rx = nx; ry = ny; }
    kk = Math.floor(kk / 2);
    if (kk > 0) { const nx = (bx * bx + (Dw * by % m) * by) % m, ny = (2 * bx * by) % m; bx = nx; by = ny; }
  }
  return [rx, ry];
}

// ---------- 候補列挙（valid のみ） ----------
console.log('[' + new Date().toISOString() + '] enumerating candidates UV=' + UV);
const validList = [];
for (let u = 1; u <= UV; u++) for (let v = 1; v <= UV; v++) {
  if (gcdN(u, v) !== 1) continue;
  for (const cs of [1, 2]) {
    let Ap, Bb;
    if (cs === 1) { Ap = 2 * u * u + v * v; Bb = v * v - 2 * u * u; }
    else { Ap = u * u + 2 * v * v; Bb = 2 * v * v - u * u; }
    if (Bb <= 0) continue;
    if (gcdN(Ap, Bb) !== 1) continue;
    const A = 3 * Ap, B = Bb;
    if (A <= 3 * B) continue;
    const Q = Ap * Ap - Bb * Bb, P = A * A - B * B;
    if (Q !== 8 * u * u * v * v) throw new Error('param check failed u=' + u + ' v=' + v + ' cs=' + cs);
    if (P % 8 !== 0) throw new Error('P%8 failed');
    const Dpp = P / 8;
    const sq = isqrtBig(BigInt(Dpp));
    if (sq * sq === BigInt(Dpp)) continue; // D'' 平方は除外
    // 有効性区間（BigInt・厳密）
    const Ab = BigInt(A), Bg = BigInt(B), Pb = BigInt(P), Qb = BigInt(Q);
    const valid1 = Pb * Bg * Bg < Qb * Ab * Ab;
    const valid2 = Pb * (Ab - 3n * Bg) * (Ab - 3n * Bg) < 9n * Qb * (Ab - Bg) * (Ab - Bg);
    const valid3 = 9n * Qb * (Ab + Bg) * (Ab + Bg) < Pb * (Ab + 3n * Bg) * (Ab + 3n * Bg);
    if (!(valid1 && valid2 && valid3)) continue;
    validList.push({ u, v, cs, A, B, Ap, Q, P, Dpp });
  }
}
console.log('[' + new Date().toISOString() + '] valid candidates: ' + validList.length);

// ---------- localOK 候補の厳密決定（ckpt つき） ----------
const done = new Map();
if (RESUME && fs.existsSync(CKPT)) {
  for (const line of fs.readFileSync(CKPT, 'utf8').split('\n')) {
    if (!line.trim()) continue;
    const o = JSON.parse(line);
    done.set(o.u + ',' + o.v + ',' + o.cs, o);
  }
  console.log('resume: ' + done.size + ' localOK candidates already done');
}
let mismatch = 0, incompleteOrbit = 0, cfCapHit = 0, solvableCount = 0;
const localTargets = validList.filter(c => localOK(c.u * c.v));
console.log('localOK valid candidates: ' + localTargets.length);
let processed = 0;
const t0 = Date.now();
for (const c of localTargets) {
  const key = c.u + ',' + c.v + ',' + c.cs;
  if (done.has(key)) { if (done.get(key).solvable) solvableCount++; continue; }
  const w = c.u * c.v;
  if (gcdN(c.Dpp, w) !== 1) throw new Error('gcd(D2,w)!=1 lemma A violated ' + key);
  const per = pellPeriodN(c.Dpp, CF_CAP);
  let rec;
  if (per === null) { cfCapHit++; rec = { u: c.u, v: c.v, cs: c.cs, A: c.A, B: c.B, Dpp: c.Dpp, solvable: null, kmin: null, T: null, note: 'CF period exceeded cap ' + CF_CAP }; }
  else {
    const T = per.T;
    const [x1, y1] = unitModM(c.Dpp, T, w);
    // ノルム検証（定理: +1）
    const Dw = c.Dpp % w;
    const nchk = (((x1 * x1) % w) - ((Dw * ((y1 * y1) % w)) % w) % w + 2 * w) % w;
    if (nchk !== 1 % w) throw new Error('unitModM norm check failed D2=' + c.Dpp);
    const crit = criterionK(w, c.Dpp, x1, y1);
    // 軌道（相互検証）: w ≤ ORBIT_MAX_W または可解のとき実行
    let orb = null;
    if (w === 1 || w <= ORBIT_MAX_W || crit.solvable) {
      orb = orbitMinK(w, c.Dpp, x1, y1, crit.solvable ? Math.max(crit.kmin + 10, 1000) : ORBIT_CAP);
      if (crit.solvable) {
        if (orb.kmin !== crit.kmin) { mismatch++; console.error('MISMATCH(solvable) ' + key + ' orbit=' + orb.kmin + ' crit=' + crit.kmin); }
      } else if (orb.ord !== 'INCOMPLETE') {
        if ((orb.kmin ?? null) !== crit.kmin) { mismatch++; console.error('MISMATCH ' + key + ' orbit=' + orb.kmin + ' crit=' + crit.kmin); }
      } else incompleteOrbit++;
    } else incompleteOrbit++;
    rec = {
      u: c.u, v: c.v, cs: c.cs, A: c.A, B: c.B, Dpp: c.Dpp, T,
      solvable: crit.solvable, kmin: crit.kmin,
      obstruction: crit.obstruction, primes: crit.primes,
      orbitKmin: orb ? (orb.kmin ?? null) : null, orbitOrd: orb ? orb.ord : 'skipped',
      estEtaDigits: Math.round(per.S * ((T % 2 === 0) ? (T - 1) : (2 * T - 1)) / T),
      note: ''
    };
    if (crit.solvable) {
      const kmin = crit.kmin;
      solvableCount++;
      // 種の厳密検証（材料化可能なとき BigInt・それ以外は評価的厳密検証）
      const fund = pellFundBig(BigInt(c.Dpp), BigInt(T), 20000);
      if (fund) {
        const [hx, hy] = fund;
        const est = kmin * (hx.toString().length + 1);
        if (est <= 300000) {
          const [X, Y] = unitPow(hx, hy, BigInt(kmin), BigInt(c.Dpp));
          if (X % BigInt(w) !== 0n) throw new Error('materialized unit fails x≡0 mod w ' + key);
          const M0 = X / BigInt(w), L0 = Y;
          const t = [BigInt(c.A) * L0 - BigInt(c.B) * M0, BigInt(c.Ap) * M0 - BigInt(c.B) * L0, BigInt(c.Ap) * M0 + BigInt(c.B) * L0, BigInt(c.A) * L0 + BigInt(c.B) * M0];
          const okType = t[0] > 0n && t[0] < t[1] && t[1] < t[2] && t[2] < t[3] && t.every(s => s % 2n === 1n) &&
            t[0] * t[0] - 2n * t[1] * t[1] + t[2] * t[2] === -8n && t[1] * t[1] - 2n * t[2] * t[2] + t[3] * t[3] === -8n;
          rec.seedInfo = { mode: 'materialized', k: kmin, M: M0.toString(), L: L0.toString(), type: t.map(x => x.toString()), validType: okType, d3digits: t[3].toString().length };
        } else {
          rec.seedInfo = { mode: 'bounds', reason: 'seed ~' + est + ' digits (not materialized)' };
          rec.note = 'solvable k=' + kmin + ' seed ~' + est + ' digits';
        }
      } else {
        rec.seedInfo = { mode: 'bounds', reason: 'CF period too long for materialization (T=' + T + ')' };
        rec.note = 'solvable k=' + kmin + ' T=' + T + ' (not materialized)';
      }
      // 評価的厳密検証（材料化の有無にかかわらず実施）:
      // (i) 奇偶: A,A₃,B 全奇（uv 奇）より t 全奇 ⟺ L+M 奇 ⟺ (M 偶奇) ≠ (L 偶奇)
      const m2w = 2 * w;
      const [px2, py2] = unitModM(c.Dpp, T, m2w);
      const [fx, fy] = pairPowMod(px2, py2, kmin, c.Dpp, m2w);
      const seedOdd = ((fx === w % m2w ? 1 : 0) ^ (fy % 2)) === 1;
      // (i) t0>0 の厳密十分条件: M² > 8A²/(A²Q−B²P)、M ≥ (√D'')^k/(2w) より
      //     D''^min(k,2)/(4w²)·(A²Q−B²P) > 8A² なら十分（D''>1 で単調）
      // (ii) t1>0 ⟺ M²(A₃²P−B²Q) > −8B²: A₃²P ≥ B²Q なら自動成立
      // (iii) t1>t0 ⟸ L/M < √(Q/P) ≤ (A₃+B)/(A−B)（厳密比較）
      const Ab = BigInt(c.A), Bg = BigInt(c.B), Apb = BigInt(c.Ap), Pb = BigInt(c.P), Qb = BigInt(c.Q), Dpb = BigInt(c.Dpp), wb = BigInt(w), kb = BigInt(kmin);
      const kEff = kmin >= 2 ? 2n : 1n;
      const M2LB = Dpb ** kEff / (4n * wb * wb); // ((√D'')^k/(2w))² の床（k≥2 は D''² で下から抑え）
      const cond_t0 = M2LB * (Ab * Ab * Qb - Bg * Bg * Pb) > 8n * Ab * Ab;
      const cond_t1 = Apb * Apb * Pb >= Bg * Bg * Qb;
      const cond_t1gt0 = Qb * (Ab - Bg) * (Ab - Bg) <= Pb * (Apb + Bg) * (Apb + Bg);
      rec.boundsCheck = { seedOdd, cond_t0, cond_t1, cond_t1gt0, allPass: seedOdd && cond_t0 && cond_t1 && cond_t1gt0 };
    }
  }
  fs.appendFileSync(CKPT, JSON.stringify(rec) + '\n');
  done.set(key, rec);
  processed++;
  if (processed % 200 === 0) console.log('[' + new Date().toISOString() + '] processed ' + processed + ' new, elapsed ' + ((Date.now() - t0) / 1000).toFixed(1) + 's');
}

// ---------- 集計・出力 ----------
const validOut = validList.map(c => {
  const key = c.u + ',' + c.v + ',' + c.cs;
  const lok = localOK(c.u * c.v);
  let rec = null;
  if (lok) rec = done.get(key) || null;
  const base = { u: c.u, v: c.v, case: c.cs, A: c.A, B: c.B, Dpp: c.Dpp, localOK: lok };
  if (!lok) { base.solvable = false; base.kmin = null; base.T = null; base.note = 'by local lemma (paper proof)'; }
  else if (rec) {
    base.solvable = rec.solvable; base.kmin = rec.kmin; base.T = rec.T;
    base.note = rec.note || (rec.solvable ? '' : 'unsolvable: ' + rec.obstruction);
    if (rec.primes) base.crit = { obstruction: rec.obstruction, primes: rec.primes };
    if (rec.orbitKmin !== undefined) { base.orbitKmin = rec.orbitKmin; base.orbitOrd = rec.orbitOrd; }
    if (rec.estEtaDigits) base.estEtaDigits = rec.estEtaDigits;
    if (rec.seedInfo) base.seedInfo = rec.seedInfo;
    if (rec.boundsCheck) base.boundsCheck = rec.boundsCheck;
  } else { base.solvable = null; base.kmin = null; base.T = null; base.note = 'NOT PROCESSED (cf cap or crash)'; }
  return base;
});
const summary = {
  UV,
  validCount: validList.length,
  localOKCount: localTargets.length,
  solvableCount: validOut.filter(r => r.solvable === true).length,
  undecided: validOut.filter(r => r.solvable === null).length,
  mismatch, incompleteOrbit, cfCapHit,
  solvable: validOut.filter(r => r.solvable === true).map(r => ({ u: r.u, v: r.v, case: r.case, A: r.A, B: r.B, Dpp: r.Dpp, T: r.T, kmin: r.kmin, seedInfo: r.seedInfo ? { mode: r.seedInfo.mode } : null, boundsCheck: r.boundsCheck || null })),
  obstructionStats: (() => {
    const s = { 'odd-order': 0, 'crt': 0 };
    for (const r of validOut) if (r.solvable === false && r.localOK && r.crit) s[r.crit.obstruction] = (s[r.crit.obstruction] || 0) + 1;
    return s;
  })(),
};
fs.writeFileSync(path.join(OUTDIR, 'sweep_' + UV + '.json'), JSON.stringify({ summary, valid: validOut }, null, 1));
console.log('[' + new Date().toISOString() + '] DONE UV=' + UV + ' valid=' + summary.validCount + ' localOK=' + summary.localOKCount + ' solvable=' + summary.solvableCount + ' undecided=' + summary.undecided + ' mismatch=' + mismatch + ' cfCapHit=' + cfCapHit + ' elapsed=' + ((Date.now() - t0) / 1000).toFixed(1) + 's');
console.log(JSON.stringify(summary.solvable, null, 1));
