// xr_independent.js — K2533（circle-primitive-direction-cap・1615z）主張の独立再導出
// xcheck 1605z 長期レーン。kit script（circle_primitive_direction_cap.js）とは独立に書いた実装。
// 構造も意図的に変更:
//   - 殻公式（r2/Möbius）を「列挙からの直接数え上げ」で行い、公式は交叉対照に回す
//   - 固定小数点 2^-60 ではなく 10 進 2 精度（10^12 と 10^18）で相互検証
//   - isqrt はビットごと（ニュートンでない）・Machin 部分和の項数は kit と別
//   - 円列挙は三組外接円・有理キー重複除去（kit の手法とは独立に設計）
"use strict";

// ---------- 独自 isqrt（ビットごと） ----------
function isqrtB(n) {
  if (n < 0n) throw new Error("neg");
  if (n < 2n) return n;
  let shift = 0n, m = n;
  while (m >= 2n) { m >>= 1n; shift++; }
  let bit = 1n << (shift >> 1n), root = 0n;
  while (bit > 0n) {
    const cand = root + bit;
    if (cand * cand <= n) root = cand;
    bit >>= 1n;
  }
  return root;
}
function gcdInt(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function gcdBig(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }

// ---------- 有理数（交叉・K2529 F 再現用） ----------
function Fr(n, d) { const g = gcdBig(n, d); return [n / g, d / g]; }
function fAdd([an, ad], [bn, bd]) { return Fr(an * bd + bn * ad, ad * bd); }
function fMul([an, ad], [bn, bd]) { return Fr(an * bn, ad * bd); }
function fCmp([an, ad], [bn, bd]) { const l = an * bd, r = bn * ad; return l < r ? -1 : l > r ? 1 : 0; }

// ---------- ボックス列挙（原始: gcd(|a|,|c|)=1・有向両向き別要素=ボックス内全数え） ----------
const R = 230;
const mapAll = new Map(), mapPrim = new Map();
let totalAll = 0, totalPrim = 0;
for (let a = -R; a <= R; a++) {
  for (let c = -R; c <= R; c++) {
    if (a === 0 && c === 0) continue;
    const s = a * a + c * c;
    totalAll++;
    mapAll.set(s, (mapAll.get(s) || 0) + 1);
    if (gcdInt(a, c) === 1) { totalPrim++; mapPrim.set(s, (mapPrim.get(s) || 0) + 1); }
  }
}
const shellsP = [...mapPrim.entries()].sort((x, y) => x[0] - y[0]);
const shellsA = [...mapAll.entries()].sort((x, y) => x[0] - y[0]);

// 平坦化接頭和（index k = 先頭 k 本）。cap=Infinity で全数。
function buildFlat(shells, P, cap) {
  const Pb = BigInt(P);
  const lo = [0n], hi = [0n];
  outer: for (const [s, c] of shells) {
    const l = isqrtB(BigInt(s) * Pb * Pb), h = l + 1n;
    for (let j = 0; j < c; j++) {
      if (lo.length - 1 >= cap) break outer;
      lo.push(lo[lo.length - 1] + l);
      hi.push(hi[hi.length - 1] + h);
    }
  }
  return { lo, hi, P: Pb, total: lo.length - 1 };
}
const P12 = buildFlat(shellsP, 10n ** 12n, Infinity);
const P18 = buildFlat(shellsP, 10n ** 18n, Infinity);
const S12 = buildFlat(shellsA, 10n ** 12n, 4000);
const S18 = buildFlat(shellsA, 10n ** 18n, 4000);

// ---------- 定数 ----------
const bnum = 122901n, bden = 23956n;
const numProd = 2n * 355n * 577n * 153n, denProd = 113n * 408n * 265n;

// 独自 Machin 部分和（項数は kit と別）: atan(1/x) = Σ (-1)^k / ((2k+1) x^{2k+1})
function atanPart(x, K) {
  let s = [0n, 1n], xpow = BigInt(x);
  for (let k = 0; k <= K; k++) {
    s = fAdd(s, Fr((k % 2 === 0 ? 1n : -1n), BigInt(2 * k + 1) * xpow));
    xpow *= BigInt(x) * BigInt(x);
  }
  return s;
}
function atanBoundsIndep(x, K) {
  const a = atanPart(x, K), b2 = atanPart(x, K + 1);
  return fCmp(a, b2) <= 0 ? { lo: a, hi: b2 } : { lo: b2, hi: a };
}

// ---------- 記録 ----------
const results = [];
function rec(name, ok, detail) { results.push({ name, ok, detail: detail === undefined ? null : detail }); }

// ==== XR1: 列挙総数・最初の 120 長さ列 ====
rec("XR1-totalAll", totalAll === 212520, `totalAll=${totalAll}`);
rec("XR1-totalPrim", totalPrim === 129232, `totalPrim=${totalPrim}`);
rec("XR1-prim-vs-all", totalPrim < totalAll && shellsP.length <= shellsA.length, "");
const flatS = [];
for (const [s, c] of shellsP) { for (let j = 0; j < c && flatS.length < 120; j++) flatS.push(s); }
const expect120 = [1,1,1,1,2,2,2,2,5,5,5,5,5,5,5,5,10,10,10,10,10,10,10,10,13,13,13,13,13,13,13,13,17,17,17,17,17,17,17,17,25,25,25,25,25,25,25,25,26,26,26,26,26,26,26,26,29,29,29,29,29,29,29,29,34,34,34,34,34,34,34,34,37,37,37,37,37,37,37,37,41,41,41,41,41,41,41,41,50,50,50,50,50,50,50,50,53,53,53,53,53,53,53,53,58,58,58,58,58,58,58,58,61,61,61,61,61,61,61,61];
rec("XR1-first120", flatS.length === 120 && flatS.every((v, i) => v === expect120[i]),
  flatS.length === 120 ? "" : `len=${flatS.length}`);

// ==== XR2: r2 約数公式・Möbius 原始公式との交叉（s ≤ 2000・列挙は完全域） ====
function r2f(s) { // 4·(d1 − d3)
  let d1 = 0, d3 = 0;
  for (let d = 1; d <= s; d++) if (s % d === 0) { const m = d % 4; if (m === 1) d1++; else if (m === 3) d3++; }
  return 4 * (d1 - d3);
}
function mobius(d) {
  let m = d, cnt = 0;
  for (let p = 2; p * p <= m; p++) {
    if (m % p === 0) { m /= p; cnt++; if (m % p === 0) return 0; }
  }
  if (m > 1) cnt++;
  return cnt % 2 === 0 ? 1 : -1;
}
let r2ok = true, r2bad = 0, mobOk = true, mobBad = 0;
for (let s = 1; s <= 2000; s++) {
  const enumAll = mapAll.get(s) || 0, enumPrim = mapPrim.get(s) || 0;
  if (r2f(s) !== enumAll) { r2ok = false; r2bad++; }
  let primF = 0;
  for (let d = 1; d * d <= s; d++) {
    if (s % (d * d) === 0) primF += mobius(d) * r2f(s / (d * d));
  }
  if (primF !== enumPrim) { mobOk = false; mobBad++; }
}
rec("XR2-r2-divisor", r2ok, `mismatches=${r2bad}`);
rec("XR2-mobius-prim", mobOk, `mismatches=${mobBad}`);

// ==== XR3: 定数 ====
rec("XR3-b-reduced", gcdBig(bnum, bden) === 1n, "");
rec("XR3-b-product", numProd * bden === bnum * denProd, "2·355·577·153/(113·408·265) != 122901/23956");
rec("XR3-sqrt2", 577n * 577n > 2n * 408n * 408n, "577/408 <= sqrt2");
rec("XR3-sqrt3", 265n * 265n < 3n * 153n * 153n, "265/153 >= sqrt3");
const a5 = atanBoundsIndep(5, 45), a239 = atanBoundsIndep(239, 22);
const piUB = fAdd(fMul(a5.hi, [16n, 1n]), fMul(a239.lo, [-4n, 1n]));
const piLB = fAdd(fMul(a5.lo, [16n, 1n]), fMul(a239.hi, [-4n, 1n]));
rec("XR3-pi-ub", fCmp(piUB, [355n, 113n]) <= 0, "piUB > 355/113");
rec("XR3-pi-sanity", fCmp(piLB, [314n, 100n]) > 0 && fCmp(piUB, [3142n, 1000n]) < 0, "pi not in (3.14,3.142)");

// ==== XR4: P 閾値（二精度） ====
function scanN0(B, nm1) { // nm1=true: b·(n−1) 規約 / false: b·n 規約
  for (let n = 3; n <= 2000; n++) {
    const rhs = nm1 ? bnum * BigInt(n - 1) : bnum * BigInt(n);
    if (B.lo[n] * bden > B.P * rhs) return n;
  }
  return -1;
}
function wideOK(B, nm1, from, to) {
  for (let n = from; n <= to; n++) {
    const rhs = nm1 ? bnum * BigInt(n - 1) : bnum * BigInt(n);
    if (!(B.lo[n] * bden > B.P * rhs)) return { n };
  }
  return null;
}
function upLE(B, k, rhsN) { // P_up(k) ≤ rhsN·b
  return B.hi[k] * bden <= B.P * bnum * BigInt(rhsN);
}
const n0m1_12 = scanN0(P12, true), n0m1_18 = scanN0(P18, true);
const n0n_12 = scanN0(P12, false), n0n_18 = scanN0(P18, false);
rec("XR4-n0-nm1", n0m1_12 === 116 && n0m1_18 === 116, `P12=${n0m1_12} P18=${n0m1_18}`);
rec("XR4-n0-bn", n0n_12 === 118 && n0n_18 === 118, `P12=${n0n_12} P18=${n0n_18}`);
rec("XR4-minimal-115", upLE(P12, 115, 114) && upLE(P18, 115, 114), "P_up(115) > b·114");
rec("XR4-minimal-117", upLE(P12, 117, 117) && upLE(P18, 117, 117), "P_up(117) > b·117");
const w12 = wideOK(P12, true, 116, 2000), w18 = wideOK(P18, true, 116, 2000);
rec("XR4-wide-nm1", w12 === null && w18 === null, JSON.stringify(w12 || w18));
const wn12 = wideOK(P12, false, 118, 2000), wn18 = wideOK(P18, false, 118, 2000);
rec("XR4-wide-bn", wn12 === null && wn18 === null, JSON.stringify(wn12 || wn18));
// 余裕 float（kit は 2^-60 固定小数点・XR は 10 進 → 桁差 ~1e-16 なので 1e-9 で一致確認）
function floatLo(B, k) { // BigInt→float を桁落としなしで（q·10^9 + r へ分割）
  const v = B.lo[k], q = v / 10n ** 9n, r = v % 10n ** 9n;
  return Number(q) / 1e9 + Number(r) / 1e18;
}
function floatFrac(n, d) { return Number(n) / Number(d); }
const m116 = floatLo(P18, 116) - floatFrac(115n * bnum, bden);
const m118 = floatLo(P18, 118) - floatFrac(118n * bnum, bden);
rec("XR4-margin-116", Math.abs(m116 - 2.0754044438661317) < 1e-9, `m116=${m116}`);
rec("XR4-margin-118", Math.abs(m118 - 2.3050622528509215) < 1e-9, `m118=${m118}`);

// ==== XR5: 接頭平均単調性（k·lo(k+1) ≥ (k+1)·hi(k) の認証形） ====
function monoScan(B) {
  const KMAX = Math.min(100000, B.total - 1);
  let kmin = -1, cert = 0, fail118 = 0;
  for (let k = 1; k <= KMAX; k++) {
    const ok = BigInt(k) * B.lo[k + 1] >= BigInt(k + 1) * B.hi[k];
    if (ok) { cert++; if (kmin < 0) kmin = k; }
    if (!ok && k >= 118) fail118++;
  }
  return { kmin, cert, fail118, KMAX };
}
const mono12 = monoScan(P12), mono18 = monoScan(P18);
rec("XR5-mono-118", mono12.fail118 === 0 && mono18.fail118 === 0,
  `fail@k>=118: ${mono12.fail118}/${mono18.fail118} (kmin ${mono12.kmin}/${mono18.kmin}, cert ${mono12.cert}/${mono18.cert} of ${mono12.KMAX})`);

// ==== XR6: 普遍範囲（n ∈ [118,1e5] で P_lo(n) > b·n） ====
function univScan(B) {
  const to = Math.min(100000, B.total);
  for (let n = 118; n <= to; n++) {
    if (!(B.lo[n] * bden > B.P * bnum * BigInt(n))) return { n };
  }
  return null;
}
const u12 = univScan(P12), u18 = univScan(P18);
rec("XR6-univ", u12 === null && u18 === null, JSON.stringify(u12 || u18));

// ==== XR7: N_k 表（LB'(n) = min{k≥4 : n²−k ≤ C(k,3)(n−3)}・全 n ≥ 17 exact） ====
function LBp(n) {
  for (let k = 4; k <= 400; k++) {
    const C = k * (k - 1) * (k - 2) / 6;
    if (n * n - k <= C * (n - 3)) return k;
  }
  return -1;
}
const expectNk = { 7:17, 8:32, 9:53, 10:82, 11:118, 12:163, 13:218, 14:284, 15:362, 16:453, 17:558, 18:678, 19:814, 20:967, 21:1138, 22:1328, 23:1538, 24:1769, 25:2022, 26:2298, 27:2598, 28:2923, 29:3274, 30:3652, 31:4058, 32:4493, 33:4958, 34:5454, 35:5982, 36:6543, 37:7138, 38:7768, 39:8434, 40:9137 };
const lbArr = [];
for (let n = 17; n <= 10000; n++) lbArr[n] = LBp(n);
let nkOk = true; const nkBad = [];
for (let k = 7; k <= 40; k++) {
  let f = -1;
  for (let n = 17; n <= 10000; n++) { if (lbArr[n] >= k) { f = n; break; } }
  if (f !== expectNk[k]) { nkOk = false; nkBad.push(`N_${k}=${f} != ${expectNk[k]}`); }
}
rec("XR7-Nk-7to40", nkOk, nkBad.join("; ") || "all N_7..N_40 match (33..40 = K2532 tail)");
rec("XR7-LBp-spot", LBp(117) === 10 && LBp(118) === 11 && LBp(163) === 12 && LBp(162) === 11 && LBp(664) === 17 && LBp(4913) === 32,
  `117:${LBp(117)} 118:${LBp(118)} 162:${LBp(162)} 163:${LBp(163)} 664:${LBp(664)} 4913:${LBp(4913)}`);
// 奇数窓 [163,181]: 10 個すべて LB' ≥ 12（旧 safe では 11）
let oddCnt = 0, oddOk = true;
for (let n = 163; n <= 181; n += 2) { oddCnt++; if (lbArr[n] < 12) oddOk = false; }
rec("XR7-odd-window", oddCnt === 10 && oddOk, `count=${oddCnt}`);
// up-set（k=17, 40・n ∈ [N_k, 1e5] で LB' ≥ k・k 単調性から ¬predicate(n,k−1) で判定）
function predGE(n, k) { // LB'(n) ≥ k ⟺ predicate(n, k−1) 不成立（k≥5）
  const kk = k - 1, C = kk * (kk - 1) * (kk - 2) / 6;
  return !(n * n - kk <= C * (n - 3));
}
let holes = 0;
for (let n = 558; n <= 100000; n++) if (!predGE(n, 17)) holes++;
for (let n = 9137; n <= 100000; n++) if (!predGE(n, 40)) holes++;
rec("XR7-upset", holes === 0, `holes=${holes}`);
// 旧複合表（K2482 時代・出版値）との差は k=12 と k=16 のみ
const oldComposite = { 7:17, 8:32, 9:53, 10:82, 11:118, 12:164, 13:218, 14:284, 15:362, 16:454, 17:558, 18:678, 19:814, 20:967, 21:1138, 22:1328, 23:1538, 24:1769, 25:2022, 26:2298, 27:2598, 28:2923, 29:3274, 30:3652, 31:4058, 32:4493 };
const diffs = [];
for (let k = 7; k <= 32; k++) if (expectNk[k] !== oldComposite[k]) diffs.push(`k${k}:${oldComposite[k]}->${expectNk[k]}`);
rec("XR7-old-composite-diff", diffs.length === 2 && diffs[0] === "k12:164->163" && diffs[1] === "k16:454->453", diffs.join(","));

// ==== XR8: K2532 S 交叉（全ベクトル・非原始込み） ====
const s0_12 = scanN0(S12, true), s0_18 = scanN0(S18, true);
const s1_12 = scanN0(S12, false), s1_18 = scanN0(S18, false);
rec("XR8-S-n0", s0_12 === 182 && s0_18 === 182, `P12=${s0_12} P18=${s0_18}`);
rec("XR8-S-n1", s1_12 === 184 && s1_18 === 184, `P12=${s1_12} P18=${s1_18}`);
rec("XR8-S-minimal", upLE(S12, 181, 180) && upLE(S18, 181, 180), "S_up(181) > b·180");
const slo182 = floatLo(S18, 182);
rec("XR8-Slo182", Math.abs(slo182 - 930.5090602332745) < 1e-9, `Slo182=${slo182}`);
const b181 = floatFrac(181n * bnum, bden);
rec("XR8-b181", Math.abs(b181 - 928.5807730839873) < 1e-9, `b·181=${b181}`);

// ==== XR9: K2529 F 交叉（F_n(D) = (355/113)(D+577/816)² + b·n/D・D = k/64・k=256..896） ====
function Fn(n, k) { // BigInt 有理数
  const t = Fr(8n * BigInt(k) * 102n + 36928n, 52224n); // k/64 + 577/816 = (816k+36928)/52224
  const term1 = fMul([355n, 113n], fMul(t, t));
  const term2 = Fr(bnum * 64n * BigInt(n), bden * BigInt(k));
  return fAdd(term1, term2);
}
let best = null, bestK = -1;
for (let k = 256; k <= 896; k++) {
  const f = Fn(664, k);
  if (best === null || fCmp(f, best) < 0) { best = f; bestK = k; }
}
const expMin = [7159223977561343n, 10783042523136n];
rec("XR9-F664-min", fCmp(best, expMin) === 0, `min=${best[0]}/${best[1]} at k=${bestK}`);
rec("XR9-F664-Dstar", bestK === 507, `k*=${bestK}`);
let honOk = true, honBad = null;
for (let n = 600; n <= 663; n++) {
  let mn = null;
  for (let k = 256; k <= 896; k++) { const f = Fn(n, k); if (mn === null || fCmp(f, mn) < 0) mn = f; }
  if (fCmp(mn, [BigInt(n), 1n]) < 0) { honOk = false; honBad = n; break; }
}
rec("XR9-honesty-600-663", honOk, `n=${honBad}`);

// ==== XR10: 小盤円列挙スポット（n=3..8・三組外接円・重複除去） ====
function enumerateCircles(n) {
  const pts = [];
  for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) pts.push([x, y]);
  const circles = new Map(); // key -> center/r2 (reduced)
  const N = pts.length;
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let l = j + 1; l < N; l++) {
    const [x1, y1] = pts[i], [x2, y2] = pts[j], [x3, y3] = pts[l];
    const cross = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1);
    if (cross === 0) continue;
    const D = 2n * BigInt(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2));
    const q1 = BigInt(x1 * x1 + y1 * y1), q2 = BigInt(x2 * x2 + y2 * y2), q3 = BigInt(x3 * x3 + y3 * y3);
    const ux = q1 * BigInt(y2 - y3) + q2 * BigInt(y3 - y1) + q3 * BigInt(y1 - y2);
    const uy = q1 * BigInt(x3 - x2) + q2 * BigInt(x1 - x3) + q3 * BigInt(x2 - x1);
    const dx = BigInt(x1) * D - ux, dy = BigInt(y1) * D - uy;
    const r2n = dx * dx + dy * dy, r2d = D * D;
    // 分母が正になるよう正規化した既約分数キー（同円の符号違い重複を防ぐ）
    function normFr(nn, dd) { let g = gcdBig(nn, dd); let n2 = nn / g, d2 = dd / g; if (d2 < 0n) { n2 = -n2; d2 = -d2; } return [n2, d2]; }
    const [knx, kdx] = normFr(ux, D), [kny, kdy] = normFr(uy, D), [krn, krd] = normFr(r2n, r2d);
    const key = `${knx}/${kdx} ${kny}/${kdy} ${krn}/${krd}`;
    if (!circles.has(key)) circles.set(key, { cx: [knx, kdx], cy: [kny, kdy], r2: [krn, krd] });
  }
  // 各円の盤内格子点数
  const onPts = new Map();
  for (const [key, c] of circles) {
    const arr = [];
    for (const [x, y] of pts) {
      // (x - cx)² + (y - cy)² == r2 ⟺ [((x·cdx−cnx)·cdy)² + ((y·cdy−cny)·cdx)²]·r2d == r2n·(cdx·cdy)²
      const [cnx, cdx] = c.cx, [cny, cdy] = c.cy, [r2n, r2d] = c.r2;
      const ax = (BigInt(x) * cdx - cnx) * cdy, ay = (BigInt(y) * cdy - cny) * cdx;
      if ((ax * ax + ay * ay) * r2d === r2n * cdx * cdx * cdy * cdy) arr.push([x, y]);
    }
    onPts.set(key, arr);
  }
  return { count: circles.size, onPts, pts };
}
// 弦検査（補題V 交叉）: 円周順の弦ベクトル相異 + 有向方向相異 + 予算 Σ|v| ≤ b·n + P(m) ≤ Σ
function chordCheck(n, onPts) {
  let violVec = 0, violDir = 0, violBud = 0, violP = 0, tightEq = 0;
  const bn = Number(bnum), bd = Number(bden);
  for (const arr of onPts.values()) {
    const m = arr.length;
    if (m < 3) continue;
    const c = arr.reduce(([sx, sy], [x, y]) => [sx + x, sy + y], [0, 0]);
    const cx = c[0] / m, cy = c[1] / m; // 重心は順序付け用のみ（角度ソート）
    const sorted = [...arr].sort((p, q) => Math.atan2(p[1] - cy, p[0] - cx) - Math.atan2(q[1] - cy, q[0] - cx));
    const chords = [];
    for (let i = 0; i < m; i++) {
      const p = sorted[i], q = sorted[(i + 1) % m];
      chords.push([q[0] - p[0], q[1] - p[1]]);
    }
    const vecSet = new Set(chords.map(v => `${v[0]},${v[1]}`));
    if (vecSet.size !== m) violVec++;
    const dirSet = new Set(chords.map(([a, b2]) => { const g = gcdInt(a, b2); return g === 0 ? "0,0" : `${a / g},${b2 / g}`; }));
    if (dirSet.size !== m) violDir++;
    let sum = 0;
    for (const [a, b2] of chords) sum += Math.sqrt(a * a + b2 * b2);
    if (sum > (bn / bd) * n + 1e-9) violBud++;
    // P 境界: Σ|v_i| ≥ P(m)（P_lo(m) は 10^18 固定小数点下界）
    const plo = floatLo(P18, m); // = P_lo(m)
    if (sum + 1e-9 < plo) violP++;
    if (Math.abs(sum - plo) < 1e-8) tightEq++; // P(m) との代数等号の候補（kit の tightEq 交叉）
  }
  return { violVec, violDir, violBud, violP, tightEq };
}
const expectPerN = { 3: [34, 4], 4: [223, 8], 5: [997, 8], 6: [3402, 8], 7: [9141, 8], 8: [21665, 12] };
let circOk = true; const circDetail = [];
let aggViol = { violVec: 0, violDir: 0, violBud: 0, violP: 0, tightEq: 0 };
for (let n = 3; n <= 8; n++) {
  const { count, onPts } = enumerateCircles(n);
  let maxM = 0;
  for (const arr of onPts.values()) if (arr.length > maxM) maxM = arr.length;
  const [ec, em] = expectPerN[n];
  if (count !== ec || maxM !== em) { circOk = false; circDetail.push(`n=${n}: ${count}/${maxM} != ${ec}/${em}`); }
  const v = chordCheck(n, onPts);
  for (const k of Object.keys(aggViol)) aggViol[k] += v[k];
}
rec("XR10-circles-3to8", circOk, circDetail.join("; ") || "per-n circles & maxM match (34/223/997/3402/9141/21665, maxM 4/8/8/8/8/12)");
rec("XR10-lemmaV", aggViol.violVec === 0 && aggViol.violDir === 0, JSON.stringify(aggViol));
rec("XR10-budget", aggViol.violBud === 0 && aggViol.violP === 0, `violBud=${aggViol.violBud} violP=${aggViol.violP} tightEq=${aggViol.tightEq}`);

// ---------- 出力 ----------
const bad = results.filter(r => !r.ok);
const summary = {
  verifier: "xr_independent_1605z_k2533",
  checks: results.length, bad: bad.length, allPass: bad.length === 0,
  totalAll, totalPrim, n0m1: n0m1_18, n0bn: n0n_18,
  mono: { kmin: mono18.kmin, cert: mono18.cert, of: mono18.KMAX, fail118: mono18.fail118 },
  margins: { m116, m118 }, Slo182: slo182, b181,
  circles: aggViol,
};
console.log(JSON.stringify({ summary, results }, null, 1));
process.exit(bad.length === 0 ? 0 : 1);
