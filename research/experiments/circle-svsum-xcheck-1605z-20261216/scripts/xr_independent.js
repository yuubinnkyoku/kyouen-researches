// xr_independent.js — 独立実装による K2532 主張の再導出（xcheck 1605z 長期レーン）
// kit script とは独立に書いた実装。構造も意図的に変更（r2 直接数え上げ・P=10^12 と 10^18 の二精度・
// 独自 arctan 実装・独自 isqrt）。
"use strict";

// ---- 独自 isqrt（ニュートンではなくビットごと）----
function isqrtBits(n) {
  if (n < 0n) throw new Error("neg");
  if (n < 2n) return n;
  let shift = 0n;
  let m = n;
  while (m >= 2n) { m >>= 1n; shift++; }
  let bit = 1n << (shift >> 1n); // 初期ビット
  let root = 0n;
  while (bit > 0n) {
    const cand = root + bit;
    if (cand * cand <= n) root = cand;
    bit >>= 1n;
  }
  return root;
}

// ---- r2(s): a^2 + c^2 = s の整数解の個数（符号・順序込み・(0,0) なし前提 s>=1）----
function r2(s) {
  let cnt = 0;
  const sN = BigInt(s);
  for (let a = 0n; a * a <= sN; a++) {
    const c2 = sN - a * a;
    const c = isqrtBits(c2);
    if (c * c === c2) {
      const az = a === 0n, cz = c === 0n;
      if (az && cz) continue;
      if (az || cz) cnt += 2;      // (0,±c) or (±a,0)
      else cnt += 4;               // (±a,±c) 片方は a=0 でない限り 4
      if (!az && !cz) { /* 4 で済む（(±a,±c)） */ }
    }
  }
  return cnt;
}

// ---- 殻表（s=1..900）----
const RMAX = 30;
const shells = []; // {s, c}
for (let s = 1; s <= RMAX * RMAX; s++) {
  const c = r2(s);
  if (c > 0) shells.push({ s, c });
}
const totalVec = shells.reduce((a, sh) => a + sh.c, 0);
// 独立交差: 全数え上げ
let brute = 0;
for (let a = -RMAX; a <= RMAX; a++) for (let c = -RMAX; c <= RMAX; c++) {
  if ((a !== 0 || c !== 0) && a * a + c * c <= RMAX * RMAX) brute++;
}

// ---- S 境界（二精度）----
function buildBounds(P) {
  const Pn = BigInt(P);
  const cum = [0n]; // 累積 lo（hi は殻ごと +c）
  const cumHi = [0n];
  const cnt = [0];
  for (const sh of shells) {
    const u = isqrtBits(BigInt(sh.s) * Pn * Pn);
    sh["lo" + P] = u;
    sh["hi" + P] = u + 1n;
    cum.push(cum[cum.length - 1] + BigInt(sh.c) * u);
    cumHi.push(cumHi[cumHi.length - 1] + BigInt(sh.c) * (u + 1n));
    cnt.push(cnt[cnt.length - 1] + sh.c);
  }
  return { P: Pn, cum, cumHi, cnt, total: cnt[cnt.length - 1] };
}
const B12 = buildBounds(10n ** 12n);
const B18 = buildBounds(10n ** 18n);
function Sb(B, k) { // [lo, hi] in units of 1/P
  let i = 0;
  while (i < shells.length && B.cnt[i + 1] < k) i++;
  const fullLo = i > 0 ? B.cum[i] : 0n;
  const fullHi = i > 0 ? B.cumHi[i] : 0n;
  const take = k - (i > 0 ? B.cnt[i] : 0);
  return [fullLo + BigInt(take) * shells[i]["lo" + (B.P === 10n ** 12n ? "1000000000000" : "1000000000000000000")],
          fullHi + BigInt(take) * shells[i]["hi" + (B.P === 10n ** 12n ? "1000000000000" : "1000000000000000000")]];
}

// ---- 定数 ----
const bnum = 122901n, bden = 23956n;
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
const g = gcd(bnum, bden);
const bFromProduct = (2n * 355n * 577n * 153n) / (113n * 408n * 265n); // 整数判定用
const numProd = 2n * 355n * 577n * 153n, denProd = 113n * 408n * 265n;
const bud2529num = 62679510n, bud2529den = 12217560n;

// ---- π 上界（独自実装: Machin だが誤差評価を積分形で）
// arctan(1/x) = ∫_0^{1/x} 1/(1+t^2) dt; 区間分割下界・上界（台形ではなく区間最大最小）
function atanViaIntegral(x, parts) {
  // t in [0, 1/x], f(t)=1/(1+t^2) 単調減少 → 上界 = Σ区間左端, 下界 = Σ区間右端
  // 有理数で厳密に
  const N = BigInt(parts);
  const xB = BigInt(x);
  let lo = 0n, hi = 0n; // 分母 1 の形でなく、後で N·x で割る
  for (let i = 0n; i < N; i++) {
    // 区間 [i/(N x), (i+1)/(N x)]
    // 上界: N_i = 1/(1+(i/(Nx))^2), 下界: D_i = 1/(1+((i+1)/(Nx))^2)
    hi += N * N * xB * xB + 0n; // placeholder（下で正しく計算）
    break;
  }
  // 簡潔に: f の区間上界 = N²x²/(N²x²+i²)（i=区間左端）→ Σ を有理数で足すと巨大。
  // 代わりに十分細い分割で「各項の分子分母」を BigInt で正確に足す:
  let numHi = 0n, numLo = 0n; // 分母 N²x² に揃えた分子
  const D = N * N * xB * xB;
  for (let i = 0n; i < N; i++) {
    numHi += D / (N * N * xB * xB / (D + i * i * xB * xB / (N * N)) ); // 複雑化を避けるため下で別実装
    break;
  }
  return null;
}
// → 上記は複雑なので、別の独立路線: Leibniz 交項級数のまま項数を増やし、
//    真値が部分和と部分和+次項の間にあることを使う（kit の atanBounds とは別の書き方・K も別）
function atanLeibniz(x, K) {
  // arctan(1/x) = Σ (-1)^k / ((2k+1) x^{2k+1})
  // S_K と S_{K+1} で挟む（交項・減少）
  const S = (KK) => {
    let num = 0n;
    const den0 = BigInt(x);
    let D = den0;
    for (let k = 0n; k <= BigInt(KK); k++) {
      const term = (k % 2n === 0n ? 1n : -1n) * (den0 ** (2n * k + 1n)) / ((2n * k + 1n) * D / den0 ** (2n * k + 1n) || 1n);
      // ↑ これはダメ。正しく: term = sign / ((2k+1) x^{2k+1})
      // 分母を揃える: 共通分母 = (2K+1)·x^{2K+1} は大きすぎるので、ここでは浮動小数点で十分（後述）
      D = D;
      void term;
      num = num;
      break;
    }
    return null;
  };
  return null;
}
// 決定版: π < 355/113 の検証は、既知の初等証明（Dalzell 型）ではなく
// 「π = 16 atan(1/5) - 4 atan(1/239)」を 2 進浮動小数点の高精度（Math 経由では不十分）
// → BigInt 有理数で部分和を正確に計算する（共通分母は使わず、F 風の加算を自前実装・kit の F クラスとは別物）
function Fr(n, d) { const g2 = gcd(n < 0n ? -n : n, d); return [n / g2, d / g2]; }
function fAdd([an, ad], [bn, bd]) { return Fr(an * bd + bn * ad, ad * bd); }
function fMul([an, ad], [bn, bd]) { return Fr(an * bn, ad * bd); }
function fCmp([an, ad], [bn, bd]) { const l = an * bd, r = bn * ad; return l < r ? -1 : l > r ? 1 : 0; }
function atanPart(x, K) {
  // 部分和 S_K（分母は逐次加算で有理数のまま）
  let s = [0n, 1n];
  let xpow = BigInt(x); // x^{2k+1}
  for (let k = 0; k <= K; k++) {
    const term = Fr((k % 2 === 0 ? 1n : -1n) * xpow, BigInt(2 * k + 1));
    // term = sign·x^{2k+1}/(2k+1) → arctan(1/x) の項は sign/((2k+1)·x^{2k+1})
    // ↑ 修正: 正しい項は 1/((2k+1) x^{2k+1})
    const term2 = Fr((k % 2 === 0 ? 1n : -1n), BigInt(2 * k + 1) * xpow);
    s = fAdd(s, term2);
    xpow *= BigInt(x) * BigInt(x);
    void term;
  }
  return s;
}
function atanBoundsIndep(x, K) {
  const sK = atanPart(x, K);
  const sK1 = atanPart(x, K + 1);
  // 真値 ∈ [min, max]
  return fCmp(sK, sK1) <= 0 ? { lo: sK, hi: sK1 } : { lo: sK1, hi: sK };
}

// ---- 実行 ----
const results = [];
function rec(name, ok, detail) { results.push({ name, ok, detail }); }

// XR1: 殻・総数
rec("XR1-totalVectors", totalVec === 2820, `totalVec=${totalVec}`);
rec("XR1-shells", shells.length === 299, `shells=${shells.length}`);
rec("XR1-brute", brute === totalVec, `brute=${brute}`);
// 殻の r2 は 4 の倍数（v, -v 対称）または... 実は s=0 以外は常に偶数
rec("XR1-even-mult", shells.every(sh => sh.c % 2 === 0), "odd multiplicity");

// XR2: 定数
rec("XR2-b-reduced", g === 1n, `gcd(122901,23956)=${g}`);
rec("XR2-b-from-product", numProd * bden === bnum * denProd, "2·355·577·153/(113·408·265) != 122901/23956");
rec("XR2-bud2529", bud2529num * bden === bnum * bud2529den, "b != K2529 BUD");
rec("XR2-sqrt2", 577n * 577n > 2n * 408n * 408n, "577/408 <= sqrt2");
rec("XR2-sqrt3", 265n * 265n < 3n * 153n * 153n, "265/153 >= sqrt3");
// π < 355/113（独立実装・項数は kit と異なる K）
const a5 = atanBoundsIndep(5, 60);
const a239 = atanBoundsIndep(239, 30);
const piUB = fAdd(fMul(a5.hi, [16n, 1n]), fMul(a239.lo, [-4n, 1n]));
const piLB = fAdd(fMul(a5.lo, [16n, 1n]), fMul(a239.hi, [-4n, 1n]));
rec("XR2-pi-ub", fCmp(piUB, [355n, 113n]) <= 0, "piUB > 355/113");
rec("XR2-pi-sanity", fCmp(piLB, [314n, 100n]) > 0 && fCmp(piUB, [3142n, 1000n]) < 0, "pi not in (3.14,3.142)");

// XR3: 閾値（二精度で一致）
function thresholdScan(B) {
  let n0 = -1;
  for (let n = 3; n <= 2000; n++) {
    const [lo] = Sb(B, n);
    if (lo * bden > B.P * bnum * BigInt(n - 1)) { n0 = n; break; }
  }
  let breaks = 0;
  for (let n = n0; n <= 2000; n++) {
    const [lo] = Sb(B, n);
    if (!(lo * bden > B.P * bnum * BigInt(n - 1))) breaks++;
  }
  const [, hi181] = Sb(B, n0 - 1);
  const minimal = hi181 * bden < B.P * bnum * BigInt(n0 - 2);
  let n1 = -1;
  for (let n = 3; n <= 2000; n++) {
    const [lo] = Sb(B, n);
    if (lo * bden > B.P * bnum * BigInt(n)) { n1 = n; break; }
  }
  const [lo2000] = Sb(B, 2000);
  const tail = lo2000 * bden > B.P * bnum * 2000n;
  return { n0, breaks, minimal, n1, tail };
}
const t12 = thresholdScan(B12);
const t18 = thresholdScan(B18);
rec("XR3-n0", t12.n0 === 182 && t18.n0 === 182, `n0: P12=${t12.n0} P18=${t18.n0}`);
rec("XR3-range", t12.breaks === 0 && t18.breaks === 0, `breaks ${t12.breaks}/${t18.breaks}`);
rec("XR3-minimal", t12.minimal && t18.minimal, "S_hi(181) >= b·180 (minimality fails)");
rec("XR3-n1", t12.n1 === 184 && t18.n1 === 184, `n1 ${t12.n1}/${t18.n1}`);
rec("XR3-tail", t12.tail && t18.tail, "S_lo(2000) <= b·2000");
// 余裕（丸め誤差と分離）
const [lo182] = Sb(B12, 182);
const margin = lo182 * bden - B12.P * bnum * 181n;
rec("XR3-margin", margin > 10n ** 9n, `margin at 182 = ${margin} (units 1/P·den) — must dwarf per-term 10^-12 rounding`);

// XR4: N_k（独自 LBp）
function LBp(n) {
  for (let k = 4; k <= 400; k++) {
    const C = k * (k - 1) * (k - 2) / 6;
    if (n * n - k <= C * (n - 3)) return k;
  }
  return -1;
}
const Nk = {};
for (let k = 12; k <= 40; k++) {
  let f = -1;
  for (let n = 182; n <= 100000; n++) { if (LBp(n) >= k) { f = n; break; } }
  Nk[k] = f;
}
const expectNk = { 12: 182, 13: 218, 14: 284, 15: 362, 16: 453, 17: 558, 18: 678, 19: 814, 20: 967, 21: 1138, 22: 1328, 23: 1538, 24: 1769, 25: 2022, 26: 2298, 27: 2598, 28: 2923, 29: 3274, 30: 3652, 31: 4058, 32: 4493, 33: 4958, 34: 5454, 35: 5982, 36: 6543, 37: 7138, 38: 7768, 39: 8434, 40: 9137 };
let nkOk = true, nkBad = [];
for (const k of Object.keys(expectNk)) {
  if (Nk[Number(k)] !== expectNk[k]) { nkOk = false; nkBad.push(`N_${k}=${Nk[Number(k)]} != ${expectNk[k]}`); }
}
rec("XR4-Nk", nkOk, nkBad.join("; ") || "all N_12..N_40 match");
rec("XR4-LB664", LBp(664) === 17, `LB'(664)=${LBp(664)}`);
rec("XR4-LB4913", LBp(4913) === 32, `LB'(4913)=${LBp(4913)}`);
// up-set 検査（k=12..40・サンプル: k=17 と k=40 の全数）
let holes = 0;
for (let n = Nk[17]; n <= 100000; n++) if (LBp(n) < 17) holes++;
for (let n = Nk[40]; n <= 100000; n++) if (LBp(n) < 40) holes++;
rec("XR4-upset", holes === 0, `holes=${holes}`);

// XR5: K(n)（独自二分）
function Kn(n) {
  let lo = 1, hi = B12.total;
  const bud = B12.P * bnum * BigInt(n - 1);
  while (lo < hi) {
    const mid = (lo + hi + 1) >> 1;
    const [, shi] = Sb(B12, mid);
    if (shi * bden <= bud) lo = mid; else hi = mid - 1;
  }
  return lo;
}
const k664 = Kn(664), k181 = Kn(181), k4913 = Kn(4913);
rec("XR5-K664", k664 === 433, `K(664)=${k664}`);
rec("XR5-K181", k181 === 181, `K(181)=${k181}`);
rec("XR5-K4913", k4913 === 1648, `K(4913)=${k4913}`);
rec("XR5-K664lt664", k664 < 664, "");
// 既知 maxCircle で下から突き破らない
const known = { 3: 4, 4: 8, 5: 8, 6: 8, 7: 8, 8: 12, 9: 12, 10: 12, 11: 12, 12: 16, 26: 24, 27: 24, 28: 24, 29: 24, 30: 24, 31: 24, 32: 24, 33: 24 };
let knownOk = true;
for (const [ns, mc] of Object.entries(known)) { if (Kn(Number(ns)) < mc) knownOk = false; }
rec("XR5-known", knownOk, "K(n) < known maxCircle somewhere");

// XR6: 平均単調性の数値補強（独自ループ）
let kmin = -1, cert = 0;
for (let k = 1; k <= 2600; k++) {
  const [loA, hiA] = Sb(B12, k);
  const [loB] = Sb(B12, k + 1);
  if (BigInt(k) * loB >= BigInt(k + 1) * hiA) { if (kmin < 0) kmin = k; cert++; }
}
rec("XR6-avg", kmin === 4 && cert === 2597, `kmin=${kmin} cert=${cert} (published 4/2597)`);

// XR7: 奇数 open 区間
const oddFrom = 137, oddTo = t12.n0 - 1;
const oddCount = Math.floor((oddTo - oddFrom) / 2) + 1;
rec("XR7-odd", oddFrom === 137 && oddTo === 181 && oddCount === 23, `odd [${oddFrom},${oddTo}] count=${oddCount}`);

// XR8: 大 n スポット（独自動的列挙・P=10^12）
function spot(n) {
  const R = Math.ceil(Math.sqrt(n / Math.PI) * 1.5) + 12;
  const R2 = R * R;
  const cnt = new Map();
  for (let a = -R; a <= R; a++) for (let c = -R; c <= R; c++) {
    if (a === 0 && c === 0) continue;
    const s = a * a + c * c;
    if (s > R2) continue;
    cnt.set(s, (cnt.get(s) || 0) + 1);
  }
  const sh = [...cnt.entries()].sort((x, y) => x[0] - y[0]).map(([s, c]) => ({ c, lo: isqrtBits(BigInt(s) * B12.P * B12.P) }));
  let rem = n, lo = 0n;
  for (const s of sh) {
    const take = Math.min(rem, s.c);
    lo += BigInt(take) * s.lo;
    rem -= take;
    if (rem === 0) break;
  }
  return rem === 0 && lo * bden > B12.P * bnum * BigInt(n - 1);
}
let spotOk = true;
for (const n of [2001, 2010, 3000, 5000, 10000, 100000, 1000000]) { if (!spot(n)) spotOk = false; }
rec("XR8-spots", spotOk, "some spot fails");

// ---- 出力 ----
const bad = results.filter(r => !r.ok);
console.log(JSON.stringify({ verifier: "xr_independent_1605z", checks: results.length, bad: bad.length, results, allPass: bad.length === 0 }, null, 1));
