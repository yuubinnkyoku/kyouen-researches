// fifthrank.js — 第五値構造 kit: 第五値法則 (fifth = min(far, apex2), s>=8) / s=6 chain,
//   EMIRROR (E1-E2 = -2Re(z^s)(A^2-B^2-2AB)), 整数多項式恒等式 (E1/E2 vs apex2, cross, sr_j),
//   mod-p 既約性 (pairwise distinct), 系FIFTH (q0 rank >= 7 / >= 8 / s=6 ep+ chain)。
// 規約: index apex 0,1; rung r: a=4r-2,b=4r-1,c=4r,d=4r+1。epSign: Re(z^s)<0 → ep=+1。
//   k = s/2+1, M = N^k, atoms (u,v)=(x-y,x+y): a=(-Mg,-Mf), b=(-Mf,-Mg), c=(+Mf,+Mg), d=(+Mg,+Mf)
//   ただし角度は 2rφ (g=sin+cos, f=sin-cos), apex+=(-M,+M), apex-=(+M,-M)。
// 依存: Node.js BigInt 標準のみ + model.js (2150z kit verbatim)。
const { model_points, box5, cipow } = require('./model.js');
const fs = require('fs');

function sOf(A, B) { return Math.round(Math.PI / (2 * Math.atan(B / A))); }
function epSign(A, B, s) {
  const re = cipow([BigInt(A), BigInt(B)], s)[0];
  if (re === 0n) throw new Error('ep=0 impossible (Niven)');
  return re < 0n ? 1 : -1;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// ---------------- named values (BigInt, per spot) ----------------
// E1 = [Im-Re](z^{s+2}) - N^3[Im-Re](z^{s-4})   = M[f((s+2)φ) - f((s-4)φ)]
// E2 = N^2[Im+Re](z^{s-2}) - N^3[Im-Re](z^{s-4}) = M[g((s-2)φ) - f((s-4)φ)]
// apex2 = 2N^{k-2} Im(z^4)                       = 2M sin4φ
// sr_j = 2N^{k-j} Re(z^{2j})                     = 2M cos(2jφ)
// cross  = N[Im+Re](z^s) - N^4[Im-Re](z^{s-6})   = M[g(sφ) - f((s-6)φ)]
// crossF = N[Im-Re](z^s) - N^4[Im-Re](z^{s-6})   = M[f(sφ) - f((s-6)φ)]
// box_q0: ep>0: 2Im(z^{s+2}); ep<0: [Im+Re](z^{s+2}) + N^{k-1}(A^2-B^2+2AB)
function fifthForms(A, B, s, k) {
  const N = BigInt(A * A + B * B), Ab = BigInt(A), Bb = BigInt(B);
  const AA = BigInt(A * A), BB = BigInt(B * B);
  const ep = epSign(A, B, s);
  const out = { ep, N };
  const [reSp2, imSp2] = cipow([Ab, Bb], s + 2);
  const [reSm2, imSm2] = cipow([Ab, Bb], s - 2);
  const [reSm4, imSm4] = cipow([Ab, Bb], s - 4);
  const t4 = N ** 3n * (imSm4 - reSm4); // = M*f((s-4)φ)
  out.E1 = (imSp2 - reSp2) - t4;
  out.E2 = N ** 2n * (reSm2 + imSm2) - t4;
  out.apex2 = 2n * N ** BigInt(k - 2) * cipow([Ab, Bb], 4)[1];
  out.near = ep > 0 ? out.E2 : out.E1; // 第四値 Y (K2688)
  out.far = ep > 0 ? out.E1 : out.E2;
  if (ep > 0) out.box = 2n * imSp2;
  else out.box = (reSp2 + imSp2) + N ** BigInt(k - 1) * (AA - BB + 2n * Ab * Bb);
  out.reZs = cipow([Ab, Bb], s)[0];
  out.emirror = out.E1 - out.E2 === -2n * out.reZs * (AA - BB - 2n * Ab * Bb); // 恒等式 [PROVED]: E1-E2 = -2Re(z^s)(A^2-B^2-2AB)
  if (s >= 8) {
    const [reS, imS] = cipow([Ab, Bb], s);
    const [reSm6, imSm6] = cipow([Ab, Bb], s - 6);
    const t6 = N ** 4n * (imSm6 - reSm6);
    out.cross = N * (imS + reS) - t6;
    out.crossF = N * (imS - reS) - t6;
    out.sr = {};
    for (let j = 1; j <= 3; j++) out.sr[j] = 2n * N ** BigInt(k - j) * cipow([Ab, Bb], 2 * j)[0];
  }
  if (s === 6) {
    out.sr = { 1: 2n * N ** BigInt(k - 1) * cipow([Ab, Bb], 2)[0],
               2: 2n * N ** BigInt(k - 2) * cipow([Ab, Bb], 4)[0] };
  }
  return out;
}
// 第五値法則 [COMPUTED 仮説]: fifth = s===6 ? near : min(far, apex2)
// 第六値法則 [COMPUTED 仮説]: s=6: sr1 (両分岐); s=8 ep+: sr2; s=8 ep-: max(far,apex2);
//   s=10 ep+: min(cross, sr3, apex2); s=10 ep-: max(far,apex2); s=12 ep+: cross; s=12 ep-: apex2
function sixthExpect(s, ep, f) {
  if (s === 6) return f.sr[1];
  const maxFA = f.far > f.apex2 ? f.far : f.apex2;
  if (s === 8) return ep > 0 ? f.sr[2] : maxFA;
  if (s === 10) return ep > 0 ? (f.cross < f.sr[3] ? (f.cross < f.apex2 ? f.cross : f.apex2) : (f.sr[3] < f.apex2 ? f.sr[3] : f.apex2))
    : maxFA;
  if (s === 12) return ep > 0 ? f.cross : f.apex2;
  return null; // s>=14: 法則なし (崩壊, enum/sweep で観察)
}

// canonical 達成集合 (index): s>=8 far-set = ep>0: E1set, ep<0: E2set。s=6 は近傍も本項の認証対象。
function farSets(k, ep) { // 5 点集合 (角度表記 a(m) = rung m/2 の a 原子)
  return ep > 0
    ? [[4 * (k - 3) - 2, 4 * (k - 2) - 2, 4 * (k - 2) - 1, 4 * (k - 1) - 2, 4 * k - 2]] // E1set ep+
    : [[4 * (k - 3) - 2, 4 * (k - 2) - 2, 4 * (k - 2) - 1, 4 * (k - 1) - 2, 4 * (k - 1) - 1]]; // E2set ep-
}
function apex2Sets() { return [[0, 2, 4, 6, 8], [1, 3, 5, 7, 9]]; } // rungs 1,2 の a,c ペア (全 s 共通)
function sr1Sets6(ep) { // s=6, k=4: rung は角度 2rφ
  return ep > 0
    ? [[4 * 1 - 2, 4 * 1 - 1, 4 * 2 - 2, 4 * 2 - 1, 4 * 3 - 2]] // {a1,b1,a2,b2,a3} ep+
    : [[4 * 1 - 2, 4 * 1 - 1, 4 * 3 - 2, 4 * 3 - 1, 4 * 4 - 2]]; // {a1,b1,a3,b3,a4} ep-
}
function nearSets6(ep) { // s=6: ep-: E1set(ep-) (第五値), ep+: E2set (第五値)
  return ep > 0
    ? [[4 * 1 - 2, 4 * 2 - 2, 4 * 2 - 1, 4 * 3 - 2, 4 * 3 - 1]] // {a1,a2,b2,a3,b3} ep+
    : [[4 * 1 - 2, 4 * 2 - 2, 4 * 3 - 2, 4 * 3 - 1, 4 * 4 - 2]]; // {a1,a2,a3,b3,a4} ep-
}

// ---------------- poly mode: 整数多項式恒等式 + mod-p 既約性 + 代数的閾値 ----------------
// bivariate poly: Map "i,j" -> BigInt coeff (A^i B^j)。z = A+Bi のべきは (re,im) 2つ組。
function pNew() { return new Map(); }
function pAddTo(p, i, j, c) { const k = i + ',' + j; p.set(k, (p.get(k) || 0n) + c); if (p.get(k) === 0n) p.delete(k); }
function pMul(a, b) {
  const r = pNew();
  for (const [ka, ca] of a) { const [ia, ja] = ka.split(',').map(Number);
    for (const [kb, cb] of b) { const [ib, jb] = kb.split(',').map(Number);
      pAddTo(r, ia + ib, ja + jb, ca * cb); } }
  return r;
}
function pAdd(a, b) { const r = new Map(a); for (const [k, c] of b) { const [i, j] = k.split(',').map(Number); pAddTo(r, i, j, c); } return r; }
function pSub(a, b) { const r = new Map(a); for (const [k, c] of b) { const [i, j] = k.split(',').map(Number); pAddTo(r, i, j, -c); } return r; }
function pScale(a, c) { const r = pNew(); for (const [k, v] of a) r.set(k, v * c); return r; }
const ONE = () => { const p = pNew(); p.set('0,0', 1n); return p; };
const A1 = () => { const p = pNew(); p.set('1,0', 1n); return p; };
const B1 = () => { const p = pNew(); p.set('0,1', 1n); return p; };
// complex pow: returns [re, im] polys of z^m
function cpowP(m) {
  let re = ONE(), im = pNew();
  const zr = A1(), zi = B1();
  for (let t = 0; t < m; t++) {
    const nre = pSub(pMul(re, zr), pMul(im, zi));
    const nim = pAdd(pMul(re, zi), pMul(im, zr));
    re = nre; im = nim;
  }
  return [re, im];
}
function pEval(p, A, B) { let r = 0n; for (const [k, c] of p) { const [i, j] = k.split(',').map(Number); r += c * BigInt(A) ** BigInt(i) * BigInt(B) ** BigInt(j); } return r; }
function pIsZero(p) { return p.size === 0; }
function pEqual(a, b) {
  if (a.size !== b.size) return false;
  for (const [k, v] of a) if (!b.has(k) || b.get(k) !== v) return false;
  return true;
}
// homogeneous poly → univariate g(t) = G(t, 1) (係数配列, 低次→高次)
function pUnivariate(p) {
  let deg = 0, minj = Infinity, off = 0;
  const terms = [];
  for (const [k, c] of p) { const [i, j] = k.split(',').map(Number); deg = Math.max(deg, i + j); minj = Math.min(minj, j); terms.push([i, j, c]); }
  // A^i B^j → t^i (B=1)。定数倍の t^j 因子 (全因子が j>=minj を含む) を分離
  const coeffs = new Array(deg + 1).fill(0n);
  for (const [i, j, c] of terms) coeffs[i] += c; // B=1 代入
  // 両端の 0 を削除 (t^lo 因子 = A 因子, 末尾 0 = B 因子)
  let lo = 0; while (lo < coeffs.length && coeffs[lo] === 0n) lo++;
  let hi = coeffs.length; while (hi > lo && coeffs[hi - 1] === 0n) hi--;
  return { coeffs: coeffs.slice(lo, hi), tFactor: lo, bFactor: coeffs.length - hi };
}
// bigint abs
function babs(x) { return x < 0n ? -x : x; }
// bigint の素因数分解 (試行割り, 小さい数向け — poly 係数は数百~数千程度)
function primeFactors(n) {
  n = babs(n); const out = [];
  let x = n;
  for (let p = 2n; p * p <= x && p < 100000n; p++) { while (x % p === 0n) { out.push(p); x /= p; } }
  if (x > 1n) out.push(x);
  return out;
}
function divisors(n) {
  const fs = primeFactors(n); const out = [1n];
  for (const f of fs) { const cur = [...out]; for (const d of cur) out.push(d * f); }
  return [...new Set(out.map(String))].map(BigInt);
}
// 有理根候補 (rational root theorem): ±p/q, p | c0, q | clead
// 正の有理根判定 (rational root theorem): spot は t = A/B 有理かつ t > 1。
// 斉次性より G(A,B) = B^deg g(A/B)。g が (1,∞) に有理根を持たない ⟺ 全 spot で G(A,B) ≠ 0。
function rationalRootCheck(coeffs) {
  const c0 = coeffs[0], cl = coeffs[coeffs.length - 1];
  if (c0 === 0n) return { note: 'c0=0 (t factor)', roots: [] };
  const ps = divisors(c0), qs = divisors(cl);
  const found = new Map(); // reduced p/q -> true
  const D = coeffs.length - 1;
  for (const p of ps) for (const q of qs) {
    let val = 0n; // 正候補のみ
    for (let i = 0; i <= D; i++) val += coeffs[i] * p ** BigInt(i) * q ** BigInt(D - i);
    if (val === 0n) { const g = gcd(p, q); found.set(`${p / g}/${q / g}`, p > q); }
  }
  const roots = [...found.keys()];
  return { note: 'checked-positive-only', roots, rootsGt1: roots.filter(r => found.get(r)) };
}
// mod-p 既約性: G(A,B) ≡ 0 (mod p) ⟹ A≡B≡0 (mod p) なら正整数解なし (gcd(A,B)=1 で)
function modPIrreducible(p, prime) {
  const P = BigInt(prime);
  const evals = [];
  for (let a = 0; a < prime; a++) for (let b = 0; b < prime; b++) {
    if (a === 0 && b === 0) continue;
    let v = 0n;
    for (const [k, c] of p) { const [i, j] = k.split(',').map(Number);
      v = (v + (c % P + P) % P * BigInt(a) ** BigInt(i) % P * BigInt(b) ** BigInt(j)) % P; }
    if (v === 0n) return { ok: false, witness: [a, b] };
  }
  return { ok: true };
}
// float 実根 (概算, 開示用): grid + bisection
function realRootsApprox(coeffs) {
  const f = t => { let r = 0; for (let i = coeffs.length - 1; i >= 0; i--) r = r * t + Number(coeffs[i]); return r; };
  const roots = [];
  // 相対ステップ対数走査: t ∈ (0, 2000]。step = max(1e-6, t*1e-4)。
  // 符号変化のみ検出 (偶数重根は符号不変なのでParityに影響しない)。
  let prevT = 1e-9, prev = f(prevT);
  for (let t = 1e-6; t <= 2000; ) {
    const step = Math.max(1e-6, t * 1e-4);
    const next = t + step;
    const cur = f(next);
    if (prev * cur < 0) {
      let lo = prevT, hi = next;
      for (let it = 0; it < 200; it++) { const mid = (lo + hi) / 2; if (f(lo) * f(mid) <= 0) hi = mid; else lo = mid; }
      roots.push((lo + hi) / 2);
    }
    prevT = next; prev = cur;
    t = next;
  }
  // 重根簡併
  const dedup = [];
  for (const r of roots) if (!dedup.some(x => Math.abs(x - r) < 1e-5)) dedup.push(r);
  return dedup;
}

function polyRun() {
  const out = { perS: {}, identities: {}, emirrorSymbolic: null };
  // EMIRROR 記号検証: E1 - E2 === 2 Re(z^s) * (A^2 - B^2 - 2AB) (斉次整数多項式として)
  {
    const ok = [];
    for (const s of [6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]) {
      const [reSp2, imSp2] = cpowP(s + 2), [reSm2, imSm2] = cpowP(s - 2), [reSm4, imSm4] = cpowP(s - 4);
      const N = pAdd(pMul(A1(), A1()), pMul(B1(), B1()));
      const imreSp2 = pSub(imSp2, reSp2), imreSm4 = pSub(imSm4, reSm4);
      const N3 = pMul(pMul(N, N), N);
      const E1p = pSub(imreSp2, pMul(N3, imreSm4));
      const E2p = pSub(pMul(pMul(N, N), pAdd(reSm2, imSm2)), pMul(N3, imreSm4));
      const [reS] = cpowP(s);
      const q = pSub(pMul(A1(), A1()), pMul(B1(), B1()));
      const qq = pSub(q, pMul(pScale(A1(), 2n), B1()));
      const rhs = pScale(pMul(reS, qq), -2n);
      ok.push({ s, equal: pEqual(pSub(E1p, E2p), rhs) });
      // 整数評価でも検証
      const A = 7, B = 2;
      const ff = fifthForms(A, B, s, s / 2 + 1);
      ok[ok.length - 1].bigint = ff.E1 - ff.E2 === -2n * ff.reZs * (BigInt(A * A - B * B - 2 * A * B));
    }
    out.emirrorSymbolic = ok;
  }
  const namedPolys = (s) => {
    const k = s / 2 + 1;
    const [reSp2, imSp2] = cpowP(s + 2), [reSm2, imSm2] = cpowP(s - 2), [reSm4, imSm4] = cpowP(s - 4);
    const N = pAdd(pMul(A1(), A1()), pMul(B1(), B1()));
    const imreSp2 = pSub(imSp2, reSp2), imreSm4 = pSub(imSm4, reSm4);
    const Npow = e => { let r = ONE(); for (let i = 0; i < e; i++) r = pMul(r, N); return r; };
    const N3 = Npow(3);
    const E1 = pSub(imreSp2, pMul(N3, imreSm4));
    const E2 = pSub(pMul(Npow(2), pAdd(reSm2, imSm2)), pMul(N3, imreSm4));
    const apex2 = pScale(pMul(Npow(k - 2), cpowP(4)[1]), 2n);
    const res = { E1, E2, apex2 };
    if (s >= 8) {
      const [reS, imS] = cpowP(s), [reSm6, imSm6] = cpowP(s - 6);
      const imreSm6 = pSub(imSm6, reSm6);
      const N4 = Npow(4);
      res.cross = pSub(pMul(N, pAdd(imS, reS)), pMul(N4, imreSm6));
      res.crossF = pSub(pMul(N, pSub(imS, reS)), pMul(N4, imreSm6));
      res.sr2 = pScale(pMul(Npow(k - 2), cpowP(4)[0]), 2n);
      res.sr3 = pScale(pMul(Npow(k - 3), cpowP(6)[0]), 2n);
    }
    if (s === 6) {
      res.sr1 = pScale(pMul(Npow(k - 1), cpowP(2)[0]), 2n);
      // box_q0 (両分岐)
      res.boxP = imSp2; // ep>0: 2Im(z^{s+2}) → 2*imSp2
      res.boxN = pAdd(pAdd(imSp2, reSp2), pMul(Npow(k - 1), pAdd(pSub(pMul(A1(), A1()), pMul(B1(), B1())), pMul(pScale(A1(), 2n), B1()))));
    }
    return res;
  };
  for (const s of (process.env.KY_POLYS ? process.env.KY_POLYS.split(',').map(Number) : [6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30])) {
    const k = s / 2 + 1;
    const P = namedPolys(s);
    const rec = { s, pairs: {} };
    const pairs = [
      ['E2minusApex2', pSub(P.E2, P.apex2)],
      ['E1minusApex2', pSub(P.E1, P.apex2)],
      ['E1minusE2', pSub(P.E1, P.E2)],
    ];
    if (s >= 8) {
      pairs.push(['crossMinusE1', pSub(P.cross, P.E1)], ['crossMinusE2', pSub(P.cross, P.E2)],
        ['crossFMinusE1', pSub(P.crossF, P.E1)], ['crossFMinusE2', pSub(P.crossF, P.E2)],
        ['crossMinusApex2', pSub(P.cross, P.apex2)], ['sr2MinusE1', pSub(P.sr2, P.E1)],
        ['sr2MinusE2', pSub(P.sr2, P.E2)], ['sr3MinusE1', pSub(P.sr3, P.E1)], ['sr3MinusE2', pSub(P.sr3, P.E2)]);
    }
    if (s === 6) {
      pairs.push(['sr1MinusE1', pSub(P.sr1, P.E1)], ['sr1MinusE2', pSub(P.sr1, P.E2)],
        ['sr1MinusApex2', pSub(P.sr1, P.apex2)], ['boxMinusE1N', pSub(P.boxN, P.E1)],
        ['boxMinusE2N', pSub(P.boxN, P.E2)], ['boxMinusE1P', pSub(pScale(P.boxP, 2n), P.E1)],
        ['boxMinusE2P', pSub(pScale(P.boxP, 2n), P.E2)], ['boxMinusSr1P', pSub(pScale(P.boxP, 2n), P.sr1)],
        ['boxMinusApex2N', pSub(P.boxN, P.apex2)]);
    }
    for (const [nm, D] of pairs) {
      if (pIsZero(D)) { rec.pairs[nm] = { zero: true }; continue; }
      const uv = pUnivariate(D);
      const rr = rationalRootCheck(uv.coeffs);
      // 無害な正因子の検出: A, B, (A+B) 因子 (spot では正で消えない)
      const fA = pEval(D, 0n, 1n) === 0n, fB = pEval(D, 1n, 0n) === 0n, fAB = pEval(D, 1n, -1n) === 0n;
      const roots = realRootsApprox(uv.coeffs);
      // 検証: BigInt で D(A,B) を数点評価し多項式構築が正しいか (fifthForms と比較)
      let idOK = true;
      for (const [A, B] of [[5, 1], [16, 3], [7, 2]]) {
        if (gcd(A, B) !== 1) continue;
        if (sOf(A, B) !== s) continue;
        const ff = fifthForms(A, B, s, k);
        const lhs = pEval(D, A, B);
        const name2val = { E1: ff.E1, E2: ff.E2, apex2: ff.apex2, cross: ff.cross, crossF: ff.crossF, sr1: ff.sr && ff.sr[1], sr2: ff.sr && ff.sr[2], sr3: ff.sr && ff.sr[3], boxN: ff.ep < 0 ? ff.box : null, boxP: ff.ep > 0 ? ff.box : null };
        // pair name → 値差
        const map = { E2minusApex2: () => ff.E2 - ff.apex2, E1minusApex2: () => ff.E1 - ff.apex2, E1minusE2: () => ff.E1 - ff.E2,
          crossMinusE1: () => ff.cross - ff.E1, crossMinusE2: () => ff.cross - ff.E2, crossFMinusE1: () => ff.crossF - ff.E1, crossFMinusE2: () => ff.crossF - ff.E2,
          crossMinusApex2: () => ff.cross - ff.apex2, sr2MinusE1: () => ff.sr[2] - ff.E1, sr2MinusE2: () => ff.sr[2] - ff.E2,
          sr3MinusE1: () => ff.sr[3] - ff.E1, sr3MinusE2: () => ff.sr[3] - ff.E2,
          sr1MinusE1: () => ff.sr[1] - ff.E1, sr1MinusE2: () => ff.sr[1] - ff.E2, sr1MinusApex2: () => ff.sr[1] - ff.apex2,
          boxMinusE1N: () => (ff.ep < 0 ? ff.box - ff.E1 : null), boxMinusE2N: () => (ff.ep < 0 ? ff.box - ff.E2 : null),
          boxMinusE1P: () => (ff.ep > 0 ? ff.box - ff.E1 : null), boxMinusE2P: () => (ff.ep > 0 ? ff.box - ff.E2 : null),
          boxMinusSr1P: () => (ff.ep > 0 ? ff.box - ff.sr[1] : null), boxMinusApex2N: () => (ff.ep < 0 ? ff.box - ff.apex2 : null) };
        const expect = map[nm] ? map[nm]() : null;
        if (expect === null) continue;
        if (lhs !== expect) idOK = false;
      }
      rec.pairs[nm] = {
        deg: uv.coeffs.length - 1, tFactor: uv.tFactor, bFactor: uv.bFactor, nTerms: D.size,
        rationalRoots: rr.roots, rootsGt1: rr.rootsGt1 || [], factors: { A: fA, B: fB, AmB1: fAB },
        realRoots: roots, identityOK: idOK,
        coeffs: uv.coeffs.map(String),
      };
    }
    out.perS['s' + s] = rec;
  }
  return out;
}

module.exports = { sOf, epSign, gcd, fifthForms, sixthExpect, farSets, apex2Sets, sr1Sets6, nearSets6,
  polyRun, pNew, pAddTo, pMul, pAdd, pSub, pScale, ONE, A1, B1, cpowP, pEval, pIsZero, pEqual, pUnivariate, rationalRootCheck, modPIrreducible, realRootsApprox };

if (require.main === module) {
  const mode = process.argv[2];
  if (mode === 'poly') {
    const r = polyRun();
    fs.mkdirSync('outputs', { recursive: true });
    const path = require('path');
    fs.writeFileSync(path.join(__dirname, '..', 'outputs', 'fifth-poly.json'), JSON.stringify(r, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1));
    const summary = {};
    for (const [sk, rec] of Object.entries(r.perS)) {
      summary[sk] = {};
      for (const [pn, pd] of Object.entries(rec.pairs)) {
        summary[sk][pn] = { idOK: pd.identityOK, ratPos: (pd.rationalRoots || []).length, factors: pd.factors, roots: (pd.realRoots || []).map(x => x.toFixed(6)) };
      }
    }
    console.log(JSON.stringify({ emirror: r.emirrorSymbolic, summary }, null, 1));
  } else {
    console.log('modes: poly (more modes in fifthrank2.js)');
  }
}
