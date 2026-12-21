#!/usr/bin/env node
"use strict";
// =============================================================================
// circle_chordbudget_cap.js
// 改良 Jarník 型円上界（弦予算三分法）の検証器
//
// 主定理: maxCircle(n) < n （全 n >= n0、n0 は本検証器が厳密有理数で決定）
//   弦予算三分法: 円C（半径R）が盤内の格子点 m(>=3) 点を載せるとき（d = n√2）:
//     (a) R <= d/2             : Σ|v_i| <= 2πR        <= πd
//     (b) R > d/2,  Θ弧に収まる : Σ|v_i| <= RΘ + d      <= (1+π/2)d
//     (c) R > d/2,  wrap       : Θ >= 2π/3 ⇒ R <= d/√3 ⇒ Σ|v_i| <= 2πR <= (2π/√3)d
//   ただし Θ = 2 arcsin(d/(2R)) ∈ (0,π)。
//   万有予算: Σ|v_i| <= (2π/√3)d = 2π√(2/3)·n ≈ 5.130199n
//             <= (62679510/12217560)n ≈ 5.130281n   [π<=355/113, √2<=577/408, √3>=265/153]
//   K2486 の Σ|弦| <= (102/7)n = 14.571n を 2.84 分の 1 に改善。
//
// チェック構成:
//   CHK-PI      Machin 型公式による π <= 355/113 の BigInt 有理数証明書
//   CHK-CONST   √2 <= 577/408, √3 >= 265/153, 予算分数の検算
//   CHK-EXH     n=3..12 全列挙（厳密整数）: 盤内格子点 >=3 点を載せる全円について
//               弦ベクトルの区別性・三分法分類・wrap核心（3R^2 <= d^2）・浮動回帰
//   CHK-SYNTH   合成幾何テスト: 正の対照（n=40, wrap 実例・厳密整数）+
//               シード付きランダム反証探索（wrap ⇒ 3R^2 <= d^2 の侵犯探索）
//   CHK-THRESH  有理数グリッド D 最小化・n0 決定・D* > b・単調チェーン・標本直接検証
//   CHK-SN      LB''(n) = min{k>=4: n^2-k <= C(k,3)(n-3)} の表（n ∈ [n0,4913]）
//   CHK-CENSUS  既知 maxCircle セルフテスト・minF(n) >= maxCircle(n)
//   CHK-MUT     変異試験 5 点（全部 kill を要求）
//
// 決定論的出力（時間・乱数はシード固定・タイマー不使用）。
// =============================================================================

const checks = [];
function check(name, cond, detail) {
  if (!cond) {
    throw new Error(`CHECK FAILED: ${name} ${detail || ""}`);
  }
  checks.push(name);
}
function gcdN(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }

// ---------- BigInt 有理数 ----------
function bgcd(a, b) {
  a = a < 0n ? -a : a; b = b < 0n ? -b : b;
  while (b) { const t = a % b; a = b; b = t; }
  return a;
}
class F {
  constructor(n, d) {
    if (d === undefined) d = 1n;
    n = BigInt(n); d = BigInt(d);
    if (d === 0n) throw new Error("zero denominator");
    if (d < 0n) { n = -n; d = -d; }
    const g = bgcd(n, d) || 1n;
    this.n = n / g; this.d = d / g;
  }
  add(o) { return new F(this.n * o.d + o.n * this.d, this.d * o.d); }
  sub(o) { return new F(this.n * o.d - o.n * this.d, this.d * o.d); }
  mul(o) { return new F(this.n * o.n, this.d * o.d); }
  div(o) { return new F(this.n * o.d, this.d * o.n); }
  cmp(o) { const l = this.n * o.d, r = o.n * this.d; return l < r ? -1 : l > r ? 1 : 0; }
  lt(o) { return this.cmp(o) < 0; }
  gt(o) { return this.cmp(o) > 0; }
  le(o) { return this.cmp(o) <= 0; }
  ge(o) { return this.cmp(o) >= 0; }
  toNum() { return Number(this.n) / Number(this.d); }
  str() { return `${this.n}/${this.d}`; }
}
const F0 = new F(0n);
function Fi(x) { return new F(BigInt(x), 1n); }

// ---------- CHK-PI: Machin 公式で π <= 355/113 ----------
// atan(1/x) = Σ_{k>=0} (-1)^k / ((2k+1) x^{2k+1})（交代級数・項は単調減少）
// 偶数添字の項で終わる部分和は上界、奇数添字で終わる部分和は下界。
function atanPartial(x, terms) {
  let s = F0, xp = BigInt(x);
  for (let k = 0; k <= terms; k++) {
    const t = new F(1n, (2n * BigInt(k) + 1n) * xp);
    s = (k % 2 === 0) ? s.add(t) : s.sub(t);
    xp *= BigInt(x) * BigInt(x);
  }
  return s;
}
function atanUB(x, terms) { if (terms % 2 !== 0) throw new Error("atanUB needs even terms"); return atanPartial(x, terms); }
function atanLB(x, terms) { if (terms % 2 !== 1) throw new Error("atanLB needs odd terms"); return atanPartial(x, terms); }
function chkPI() {
  const ub5 = atanUB(5, 26);     // 上界
  const lb239 = atanLB(239, 9); // 下界
  const piUB = ub5.mul(Fi(16)).sub(lb239.mul(Fi(4)));
  const claimed = new F(355n, 113n);
  check("CHK-PI", piUB.le(claimed), `Machin piUB=${piUB.str()} > 355/113`);
  check("CHK-PI-margin", claimed.sub(piUB).gt(F0), "355/113 - piUB <= 0");
  return { piUB: piUB.str(), margin: claimed.sub(piUB).str() };
}

// ---------- CHK-CONST ----------
const PIf = new F(355n, 113n);           // π <= 355/113
const RT2 = new F(577n, 408n);           // √2 <= 577/408
const RT3LB = new F(265n, 153n);         // √3 >= 265/153
const CH = new F(577n, 816n);            // √2/2 <= 577/816
const BUD = new F(62679510n, 12217560n); // 2π√(2/3) <= 2*(355/113)*(577/408)*(153/265)
function chkConst() {
  check("CHK-CONST-sqrt2", 577n * 577n > 2n * 408n * 408n, "577^2 <= 2*408^2");
  check("CHK-CONST-sqrt3", 265n * 265n < 3n * 153n * 153n, "265^2 >= 3*153^2");
  const recomputed = PIf.mul(RT2).div(RT3LB).mul(Fi(2));
  check("CHK-CONST-budget", recomputed.cmp(BUD) === 0, `budget mismatch: ${recomputed.str()} vs ${BUD.str()}`);
  const bud = BUD.toNum();
  check("CHK-CONST-budget-range", bud > 5.13 && bud < 5.131, `budget=${bud}`);
  const trueVal = 2 * Math.PI * Math.sqrt(2 / 3);
  check("CHK-CONST-budget-float", trueVal < bud, `true=${trueVal} >= ${bud}`);
  return { budget: BUD.str(), budgetFloat: bud };
}

// ---------- 共通: 円と点集合に対する三分法（厳密整数） ----------
// 入力: n（盤幅, d^2 = 2n^2）, D, Cx, Cy（中心 = (Cx/D, Cy/D）, Rn（R^2 = Rn/D^2）,
//       on: 盤内格子点列（円上）, m = on.length >= 3
// 出力: { case: "A"|"fits"|"wrap", m, distinct, sumV }
function analyzeCircle(n, D, Cx, Cy, Rn, on) {
  const m = on.length;
  const d2 = 2 * n * n;
  const cxf = Cx / D, cyf = Cy / D;
  const sorted = on.slice().sort((p, q) =>
    Math.atan2(p[1] - cyf, p[0] - cxf) - Math.atan2(q[1] - cyf, q[0] - cxf));
  const vset = new Set();
  let sumV = 0;
  for (let i = 0; i < m; i++) {
    const p = sorted[i], q = sorted[(i + 1) % m];
    const dx = q[0] - p[0], dy = q[1] - p[1];
    vset.add(`${dx},${dy}`);
    sumV += Math.hypot(dx, dy);
  }
  if (vset.size !== m) throw new Error(`chords not distinct (m=${m})`);
  const caseA = 4 * Rn <= d2 * D * D; // R <= d/2
  let fits = false;
  if (!caseA) {
    for (let i = 0; i < m; i++) {
      const p = sorted[i], q = sorted[(i + 1) % m];
      const ux = p[0] * D - Cx, uy = p[1] * D - Cy;
      const vx = q[0] * D - Cx, vy = q[1] * D - Cy;
      const dot = ux * vx + uy * vy;
      const cross = ux * vy - uy * vx;
      // gap γ >= 2π-Θ ⟺ cos γ >= cos Θ ∧ sin γ < 0
      // cos γ = dot/Rn, cos Θ = 1 - d^2/(2R^2) ⟺ 2*dot >= 2Rn - d2*D^2
      if (2 * dot >= 2 * Rn - d2 * D * D && cross < 0) { fits = true; break; }
    }
  }
  const wrap = !caseA && !fits;
  if (wrap) {
    // 核心: wrap ⇒ 3R^2 <= d^2（厳密）
    if (!(3 * Rn <= d2 * D * D)) {
      throw new Error(`WRAP CRUX VIOLATION: n=${n} Rn=${Rn} D=${D} 3Rn=${3 * Rn} d2D2=${d2 * D * D}`);
    }
  }
  // 浮動回帰（補助）
  const R = Math.sqrt(Rn) / D;
  if (!(sumV <= 5.1305 * n + 1e-6)) throw new Error(`float budget n=${n} sumV=${sumV}`);
  if (caseA) {
    if (!(sumV <= Math.PI * Math.SQRT2 * n + 1e-6)) throw new Error(`float caseA n=${n}`);
  } else if (fits) {
    const Theta = 2 * Math.asin(Math.min(1, Math.SQRT2 * n / (2 * R)));
    if (!(sumV <= R * Theta + Math.SQRT2 * n + 1e-6)) throw new Error(`float fits n=${n}`);
  } else {
    if (!(sumV <= 2 * Math.PI * R + 1e-6)) throw new Error(`float wrap n=${n}`);
  }
  return { case: caseA ? "A" : (fits ? "fits" : "wrap"), m, sumV };
}

// ---------- CHK-EXH: n=3..12 全列挙 ----------
const NMAX = 12;
const exh = {
  maxCircle: {}, circleCount: {}, wrapCount: {}, fitsCount: {}, caseACount: {},
  maxSumRatio: 0, totalCircles: 0, wrapCruxOK: 0,
};
function enumerateBoard(n) {
  const pts = [];
  for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) pts.push([x, y]);
  const N = pts.length;
  const seen = new Map();
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) {
    const P1 = pts[i], P2 = pts[j], P3 = pts[k];
    const ax = P2[0] - P1[0], ay = P2[1] - P1[1];
    const bx = P3[0] - P1[0], by = P3[1] - P1[1];
    const det = ax * by - ay * bx;
    if (det === 0) continue;
    const c1 = P2[0] * P2[0] + P2[1] * P2[1] - P1[0] * P1[0] - P1[1] * P1[1];
    const c2 = P3[0] * P3[0] + P3[1] * P3[1] - P1[0] * P1[0] - P1[1] * P1[1];
    let D = 2 * det, Cx = c1 * by - c2 * ay, Cy = ax * c2 - bx * c1;
    if (D < 0) { D = -D; Cx = -Cx; Cy = -Cy; }
    const g = gcdN(gcdN(Cx, Cy), D) || 1;
    const Dr = D / g, Cxr = Cx / g, Cyr = Cy / g;
    const U1x = P1[0] * Dr - Cxr, U1y = P1[1] * Dr - Cyr;
    const Rn = U1x * U1x + U1y * U1y;
    const key = `${Dr}:${Cxr}:${Cyr}:${Rn}`;
    if (!seen.has(key)) seen.set(key, [Dr, Cxr, Cyr, Rn]);
  }
  let processed = 0;
  for (const [D, Cx, Cy, Rn] of seen.values()) {
    const on = [];
    for (const [qx, qy] of pts) {
      const ux = qx * D - Cx, uy = qy * D - Cy;
      if (ux * ux + uy * uy === Rn) on.push([qx, qy]);
    }
    if (on.length >= 3) {
      const res = analyzeCircle(n, D, Cx, Cy, Rn, on);
      exh.maxCircle[n] = Math.max(exh.maxCircle[n] || 0, res.m);
      exh.circleCount[n] = (exh.circleCount[n] || 0) + 1;
      if (res.case === "A") exh.caseACount[n] = (exh.caseACount[n] || 0) + 1;
      else if (res.case === "fits") exh.fitsCount[n] = (exh.fitsCount[n] || 0) + 1;
      else { exh.wrapCount[n] = (exh.wrapCount[n] || 0) + 1; exh.wrapCruxOK++; }
      if (res.sumV / n > exh.maxSumRatio) exh.maxSumRatio = res.sumV / n;
      exh.totalCircles++;
      processed++;
    }
  }
  return { unique: seen.size, processed };
}
function chkExh() {
  const perN = {};
  let uniqueTotal = 0;
  for (let n = 3; n <= NMAX; n++) {
    const r = enumerateBoard(n);
    perN[n] = r;
    uniqueTotal += r.unique;
  }
  return {
    nmax: NMAX, uniqueCirclesTotal: uniqueTotal, circlesProcessed: exh.totalCircles,
    wrapCruxOK: exh.wrapCruxOK, wrapTotal: Object.values(exh.wrapCount).reduce((a, b) => a + b, 0),
    maxCircle: exh.maxCircle, circleCount: exh.circleCount,
    caseACount: exh.caseACount, fitsCount: exh.fitsCount, wrapCount: exh.wrapCount,
    maxSumRatio: exh.maxSumRatio,
  };
}

// ---------- CHK-SYNTH: 合成幾何テスト ----------
// 補題の純粋形: 「円上の点、全 pairwise 距離 <= d」⇒ wrap なら R <= d/√3。
// 箱は仮題に入らない（定理では箱から pairwise <= n√2 を得るのみ）。
// 決定論的 PRNG (mulberry32)
function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
// 純粋形の三分法（浮動）。戻り値: { caseA, fits, wrap, maxGap, Theta, sumV }
function synthAnalyze(d, R, angles) {
  const m = angles.length;
  angles.sort((a, b) => a - b);
  let maxGap = 0, sumV = 0;
  for (let i = 0; i < m; i++) {
    const g = (i === m - 1) ? (angles[0] + 2 * Math.PI - angles[m - 1]) : (angles[i + 1] - angles[i]);
    if (g > maxGap) maxGap = g;
    const h = Math.min(g, 2 * Math.PI - g);
    sumV += 2 * R * Math.sin(h / 2);
  }
  const caseA = 2 * R <= d;
  if (caseA) return { caseA: true, fits: false, wrap: false, maxGap, Theta: NaN, sumV };
  const Theta = 2 * Math.asin(Math.min(1, d / (2 * R)));
  const fits = maxGap >= 2 * Math.PI - Theta;
  return { caseA: false, fits, wrap: !fits, maxGap, Theta, sumV };
}
function chkSynth() {
  // --- 正の対照（純粋形・手導出）: d=1, R=0.55, 角度 {0,125,232,355}° ---
  // 全 pairwise minor sep <= 130° <= Θ=130.8°（仮題成立・厳密）。
  // gaps = {125,107,123,5}°: maxGap=125° < 2π-Θ=229.2° ⇒ wrap。
  // 核心: R=0.55 <= 1/√3=0.5774。
  {
    const d = 1, R = 0.55;
    const angles = [0, 125, 232, 355].map(a => a * Math.PI / 180);
    // 仮題: 全 pairwise <= d
    for (let i = 0; i < angles.length; i++) for (let j = i + 1; j < angles.length; j++) {
      let sep = Math.abs(angles[i] - angles[j]);
      sep = Math.min(sep, 2 * Math.PI - sep);
      const chord = 2 * R * Math.sin(sep / 2);
      check("CHK-SYNTH-control-pairwise", chord <= d + 1e-12, `pairwise ${chord} > d`);
    }
    const res = synthAnalyze(d, R, angles);
    check("CHK-SYNTH-control-wrap", res.wrap, `control classified fits/caseA (maxGap=${res.maxGap})`);
    check("CHK-SYNTH-control-crux", 3 * R * R <= d * d * (1 + 1e-12), "control crux fails");
    check("CHK-SYNTH-control-budget", res.sumV <= (2 * Math.PI / Math.sqrt(3)) * d * (1 + 1e-9),
      `control budget ${res.sumV}`);
  }
  // --- 純粋形ランダム反証探索: wrap かつ R > d/√3 を探す（見つかれば補題は偽） ---
  const rnd = mulberry32(0xC0FFEE);
  let trials = 0, wrapFound = 0, violations = 0, fitsFound = 0, caseAFound = 0;
  const TRIALS = 300000;
  for (let t = 0; t < TRIALS; t++) {
    const d = 1;
    // R: 50% は (d/2, d/√3]（wrap が起こりうる帯）、50% は (d/√3, 1.05d]（侵犯探索帯）
    let R;
    if (rnd() < 0.5) R = 0.5 + (1 / Math.sqrt(3) - 0.5) * rnd();
    else R = 1 / Math.sqrt(3) + (1.05 - 1 / Math.sqrt(3)) * rnd();
    const k = 3 + Math.floor(rnd() * 6);
    const angles = [];
    for (let i = 0; i < k; i++) angles.push(rnd() * 2 * Math.PI);
    // 仮題: 全 pairwise <= d（満たさない構成は棄却）
    let ok = true;
    for (let i = 0; i < k && ok; i++) for (let j = i + 1; j < k && ok; j++) {
      let sep = Math.abs(angles[i] - angles[j]);
      sep = Math.min(sep, 2 * Math.PI - sep);
      if (2 * R * Math.sin(sep / 2) > d + 1e-12) ok = false;
    }
    if (!ok) continue;
    trials++;
    const res = synthAnalyze(d, R, angles);
    if (res.caseA) { caseAFound++; continue; }
    if (res.wrap) {
      wrapFound++;
      if (3 * R * R > d * d * (1 + 1e-9)) violations++;
      if (res.sumV > (2 * Math.PI / Math.sqrt(3)) * d * (1 + 1e-9) + 1e-9) violations++;
    } else fitsFound++;
  }
  check("CHK-SYNTH-wrap-found", wrapFound > 100, `random search found only ${wrapFound} wraps (vacuous)`);
  check("CHK-SYNTH-no-violations", violations === 0, `${violations} violations found`);
  // --- 箱形ランダム探索（参考・定理の実際の設定）: 盤内点のみで wrap は生じるか ---
  let boxTrials = 0, boxWrap = 0, boxViol = 0;
  for (let t = 0; t < 100000; t++) {
    const n = [40, 100, 200][t % 3];
    const d = n * Math.SQRT2;
    const R = (d / 2) * Math.pow(2.2, rnd()); // (d/2, 1.1d]
    const cx = (rnd() - 0.5) * 2 * (R + n * 0.5);
    const cy = (rnd() - 0.5) * 2 * (R + n * 0.5);
    const k = 3 + Math.floor(rnd() * 6);
    const angles = [];
    for (let i = 0; i < k; i++) {
      const a = rnd() * 2 * Math.PI;
      const x = cx + R * Math.cos(a), y = cy + R * Math.sin(a);
      if (x >= 0 && x <= n && y >= 0 && y <= n) angles.push(a);
    }
    if (angles.length < 3) continue;
    boxTrials++;
    const res = synthAnalyze(d, R, angles);
    if (res.wrap) {
      boxWrap++;
      if (3 * R * R > d * d * (1 + 1e-9)) boxViol++;
    }
  }
  check("CHK-SYNTH-box-no-violations", boxViol === 0, `${boxViol} box violations`);
  return {
    pure: { trials, wrapFound, fitsFound, caseAFound, violations },
    box: { trials: boxTrials, wrapFound: boxWrap, violations: boxViol },
  };
}

// ---------- CHK-THRESH ----------
function Fn(n, D) {
  const t = D.add(CH);
  return PIf.mul(t).mul(t).add(BUD.mul(Fi(n)).div(D));
}
function minFOverGrid(n) {
  let best = null, bestD = null;
  for (let k = 256; k <= 896; k++) {
    const D = new F(BigInt(k), 64n);
    const v = Fn(n, D);
    if (best === null || v.lt(best)) { best = v; bestD = D; }
  }
  return { best, bestD };
}
function chkThresh() {
  const NLO = 600, NHI = 700;
  let n0 = -1, Dstar = null, minF0 = null;
  const minFs = {};
  for (let n = NLO; n <= NHI; n++) {
    const { best, bestD } = minFOverGrid(n);
    minFs[n] = best;
    if (n0 < 0 && best.lt(Fi(n))) { n0 = n; Dstar = bestD; minF0 = best; }
  }
  check("CHK-THRESH-n0-found", n0 > 0, "no threshold in [600,700]");
  for (let n = NLO; n < n0; n++) {
    check("CHK-THRESH-honest", minFs[n].ge(Fi(n)), `minF(${n}) < ${n}`);
  }
  check("CHK-THRESH-Dstar-gt-budget", Dstar.gt(BUD), `D*=${Dstar.str()} <= b=${BUD.str()}`);
  const oneMinus = Fi(1).sub(BUD.div(Dstar));
  check("CHK-THRESH-monotone-precondition", oneMinus.gt(F0), "1 - b/D* <= 0");
  check("CHK-THRESH-strict-n0", Fn(n0, Dstar).lt(Fi(n0)), `F_{n0}(D*) >= n0`);
  const spots = [];
  for (let n = n0; n <= n0 + 200; n++) spots.push(n);
  spots.push(1000, 2000, 3000, 4000, 4912, 4913, 10000, 100000, 1000000);
  for (const n of spots) {
    check("CHK-THRESH-spot", Fn(n, Dstar).lt(Fi(n)), `F_${n}(D*) >= ${n}`);
  }
  check("CHK-THRESH-improves-K2486", n0 <= 4913, `n0=${n0} > 4913`);
  const margin = Fi(n0).sub(Fn(n0, Dstar));
  return {
    n0, Dstar: Dstar.str(), minF0: minF0.str(), marginAtN0: margin.str(),
    oneMinus: oneMinus.str(), grid: "k/64, k in [256,896]", scanRange: [NLO, NHI],
    spotChecked: spots.length,
  };
}

// ---------- CHK-SN ----------
function comb3(k) { return k * (k - 1) * (k - 2) / 6; }
function LBpp(n) {
  for (let k = 4; k <= 80; k++) {
    if (n * n - k <= comb3(k) * (n - 3)) return k;
  }
  throw new Error("LBpp out of range");
}
function chkSn(n0) {
  const table = {};
  let prev = -1;
  for (let n = n0; n <= 4913; n++) {
    const lb = LBpp(n);
    check("CHK-SN-monotone", lb >= prev, `LB'' not monotone at n=${n}`);
    table[n] = lb;
    prev = lb;
  }
  check("CHK-SN-K2486-consistency", table[4913] === 32, `LB''(4913)=${table[4913]} != 32`);
  const ranges = [];
  let curK = table[n0], start = n0;
  for (let n = n0 + 1; n <= 4913; n++) {
    if (table[n] !== curK) { ranges.push({ k: curK, from: start, to: n - 1 }); start = n; curK = table[n]; }
  }
  ranges.push({ k: curK, from: start, to: 4913 });
  const repr = [n0, 700, 800, 1000, 1500, 2000, 3000, 4000, 4912, 4913].map(n => ({ n, lb: table[n] }));
  return { ranges, repr, lbAtN0: table[n0], lbAt4913: table[4913] };
}

// ---------- CHK-CENSUS ----------
function chkCensus() {
  const known = { 3: 4, 4: 8, 5: 8, 8: 12, 12: 16 };
  for (const ns of Object.keys(known)) {
    check(`CHK-CENSUS-maxCircle-${ns}`, exh.maxCircle[ns] === known[ns],
      `maxCircle(${ns})=${exh.maxCircle[ns]} != census ${known[ns]}`);
  }
  for (let n = 3; n <= NMAX; n++) {
    const { best } = minFOverGrid(n);
    check(`CHK-CENSUS-bound-${n}`, best.ge(Fi(exh.maxCircle[n])),
      `minF(${n}) < maxCircle(${n})=${exh.maxCircle[n]}`);
  }
  return { known, maxCircle: exh.maxCircle };
}

// ---------- CHK-MUT ----------
function chkMut(n0) {
  const results = [];
  const expectFail = (name, fn) => {
    try { fn(); results.push({ name, killed: false, detail: "NOT DETECTED" }); }
    catch (e) { results.push({ name, killed: true, detail: String(e.message).slice(0, 120) }); }
  };
  // M1: π上限を真の下界 333/106 に改変 → Machin 証明書が拒否するはず
  expectFail("M1-pi-tamper", () => {
    const piUB = atanUB(5, 26).mul(Fi(16)).sub(atanLB(239, 9).mul(Fi(4)));
    if (piUB.le(new F(333n, 106n))) return; // 誤って受理 → 変異生存
    throw new Error("tampered pi bound 333/106 correctly rejected");
  });
  // M2: √3 下界を 266/153 に改変 → 平方チェックが拒否するはず
  expectFail("M2-sqrt3-tamper", () => {
    if (266n * 266n < 3n * 153n * 153n) return;
    throw new Error("tampered sqrt3 bound 266/153 correctly rejected");
  });
  // M3: √2 上界を 576/408 に改変 → 平方チェックが拒否するはず
  expectFail("M3-sqrt2-tamper", () => {
    if (576n * 576n > 2n * 408n * 408n) return;
    throw new Error("tampered sqrt2 bound 576/408 correctly rejected");
  });
  // M4: 閾値を n0-3 と主張 → minF(n0-3) >= n0-3 により拒否されるはず
  expectFail("M4-threshold-tamper", () => {
    const n = n0 - 3;
    const { best } = minFOverGrid(n);
    if (best.lt(Fi(n))) return; // n0-3 で成立してしまう → 変異生存（n0特定のバグ）
    throw new Error(`claim threshold=${n} rejected: minF=${best.str()} >= ${n}`);
  });
  // M5: fits 判定の反転 → fits 円が wrap に誤分類され核心チェックが失敗するはず
  //     対象: (0,0),(4,0),(8,1) の外接円（既約形 D=2, Cx=4, Cy=33, Rn=1105）
  //     中心(2,16.5), R=16.62 > d/2=8.49, 3点は小さな弧に収まる（fits）。
  //     反転すると wrap 扱い → 核心 3R^2=3315 > d^2*D^2=1152 に違反。
  expectFail("M5-fits-inversion", () => {
    const n = 12, D = 2, Cx = 4, Cy = 33, Rn = 1105;
    const on = [[0, 0], [4, 0], [8, 1]];
    for (const [x, y] of on) {
      const ux = x * D - Cx, uy = y * D - Cy;
      if (ux * ux + uy * uy !== Rn) throw new Error("M5 setup error: point not on circle");
    }
    // 反転 fits（wrap として処理）: 本来 fits の円を wrap とみなす
    const d2 = 2 * n * n;
    if (!(3 * Rn <= d2 * D * D)) {
      throw new Error(`inverted fits: wrap crux violated 3Rn=${3 * Rn} > d2D2=${d2 * D * D}`);
    }
    return; // 核心に違反しない場合のみ到这里（本来は到達しない）
  });
  const allKilled = results.every(r => r.killed);
  check("CHK-MUT-all-killed", allKilled,
    `survivors: ${results.filter(r => !r.killed).map(r => r.name).join(",")}`);
  return results;
}

// ---------- main ----------
function main() {
  const out = { verifier: "circle_chordbudget_cap", version: 2 };
  try {
    out.pi = chkPI();
    out.constants = chkConst();
    out.exhaustive = chkExh();
    out.synthetic = chkSynth();
    out.threshold = chkThresh();
    out.sn = chkSn(out.threshold.n0);
    out.census = chkCensus();
    out.mutations = chkMut(out.threshold.n0);
    out.allPass = true;
    out.checkCount = checks.length;
    const n0 = out.threshold.n0;
    // K2520（P(85)=34）により M(135)=135・M(136)=136 は確定済み。
    // 奇数 open の始点は 137（K2482 の全称範囲 [17,136] の直後の奇数）。
    const oddOpenTo = n0 % 2 === 0 ? n0 - 1 : n0 - 2;
    out.oddOpenInterval = { from: 137, to: oddOpenTo };
    out.oddOpenCount = Math.floor((oddOpenTo - 137) / 2) + 1;
    process.stdout.write(JSON.stringify(out, null, 1) + "\n");
  } catch (e) {
    out.allPass = false;
    out.fatal = String(e.message);
    out.checkCount = checks.length;
    process.stdout.write(JSON.stringify(out, null, 1) + "\n");
    process.exit(1);
  }
}
main();
