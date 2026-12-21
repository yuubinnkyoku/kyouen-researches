#!/usr/bin/env node
// verify_period_parity.js — K2148 アメンド 2（周期偶奇二分法・mod 8 解剖）の全データ検証
//
// 定理E（周期偶奇二分法）: T 奇 ⟹ η = ε²（ε = norm(-1) 基本単元）⟹ η の像は
//   (Z/p^a)* の平方 ⟹ v2(n_p) <= v2(p-1) - 1 ⟹ m_p 偶なら v2(m_p) <= v2(p-1) - 2。
//   帰結D1: T 奇 ∧ p ≡ 5 (mod 8) | w ⟹ m_p 奇（odd-order 障害）。
//   帰結D2: T 奇可解 ⟹ 全 p ≡ 1 (mod 8) ∧ α <= min_p v2(p-1) - 2。
// 補題V1（両偶奇）: m_p 偶 ⟹ v2(m_p) <= v2(p-1) - 1（T 偶でシャープ）。
// 補題V3: localOK ∧ w>1 ⟹ u,v >= 2 ∧ gcd(u,v)=1 ⟹ w は2つ以上の相異なる素因数。
//
// 入力: K2148 キット出版データ（CRT_KIT_DIR の solvable_2000_slim.json +
//   unsolvable_2000_compact_q1..q5.jsonl）
// 出力: 検証サマリー JSON（stdout）+ exit code（0 = ALL PASS）
'use strict';
const fs = require('fs');
const path = require('path');

const CRT_DIR = process.env.CRT_KIT_DIR ||
  path.resolve(__dirname, '..', '..', 'four-row-q8-selfseed-crt-criterion-20261211', 'output');

function v2(n) { let c = 0; while (n % 2 === 0) { n /= 2; c++; } return c; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function distinctPrimes(n) { const ps = []; let x = n; for (let p = 2; p * p <= x; p++) { if (x % p === 0) { ps.push(p); do { x /= p; } while (x % p === 0); } } if (x > 1) ps.push(x); return ps; }

const S = { generated: new Date().toISOString(), crtDir: CRT_DIR, bad: [] };
const V = { // 検証カウンタ（全族共通）
  e_t2_tOdd_pairs: 0, e_t2_tOdd_viol: 0,
  e_todd_alpha_viol: 0, e_todd_5mod8_viol: 0,
  v1_even_pairs: 0, v1_viol: 0,
  v3_u1v1: 0, v3_gcdne1: 0, v3_primepow: 0, v3_uvlt2: 0,
  pat12: 0, pat12_viol: 0,
  oddOrder_bad: 0
};
const ST = { // 統計
  evenRate: {}, v2mGivenEven: {},
  artin: 0, artinTot: 0, artinCrtEven: 0, artinCrtEvenTot: 0, artinSol: 0, artinSolTot: 0,
  epsSquare: { tOdd: { n: 0, sq: 0 }, tEven: { n: 0, sq: 0 } },
  alpha1_forced: 0, alpha1_free: 0, alphaGe2: 0,
  alphaByTpar: {}, tParSolvable: { odd: 0, even: 0 },
  modelSolNaive: 0, modelSolSquareAware: 0, nWg1: 0
};

function modelSol(types, tOdd) {
  // 系の可解確率（ランダム模型・非条件付き）:
  //   P(m_p 偶 ∧ v2(m_p) = c) = P(v2(n_p) = c+1)。
  //   T 偶: n_p = ord(eta 像) はランダム ⟹ P = 2^(c-t)   (1 <= c <= t-1)
  //   T 奇: n_p = ord(e^2) = ord(e)/2（e = norm(-1) 基本単元の像・ランダムと仮定）
  //         ⟹ P(v2(n_p) = c+1) = P(v2(ord e) = c+2) = 2^(c+1-t)  (1 <= c <= t-2)
  // 族可解確率 = sum_c prod_p P(m_p 偶 ∧ v2(m_p) = c)（c は全 p で達成可能範囲）
  const T = Math.min(...types);
  const dists = types.map((t) => {
    const d = {};
    if (tOdd) { for (let c = 1; c <= t - 2; c++) d[c] = Math.pow(2, c + 1 - t); }
    else { for (let c = 1; c <= t - 1; c++) d[c] = Math.pow(2, c - t); }
    return d;
  });
  let pConst = 0;
  for (let c = 1; c <= T - (tOdd ? 2 : 1); c++) {
    let pc = 1;
    for (const d of dists) pc *= (d[c] || 0);
    pConst += pc;
  }
  return pConst;
}

function pairStats(p, pa, m, tOdd, isCrtEven, isSolvable) {
  const t = v2(p - 1);
  const k = t + '|' + (tOdd ? 1 : 0);
  ST.evenRate[k] = ST.evenRate[k] || { n: 0, e: 0 };
  ST.evenRate[k].n++; if (m % 2 === 0) ST.evenRate[k].e++;
  if (m % 2 === 0) {
    V.v1_even_pairs++;
    if (v2(m) > t - 1) { V.v1_viol++; }
    ST.v2mGivenEven[k] = ST.v2mGivenEven[k] || {};
    ST.v2mGivenEven[k][v2(m)] = (ST.v2mGivenEven[k][v2(m)] || 0) + 1;
    const phi = pa / p * (p - 1);
    ST.artinTot++; if (2 * m === phi) ST.artin++;
    if (isCrtEven) { ST.artinCrtEvenTot++; if (2 * m === phi) ST.artinCrtEven++; }
    if (isSolvable) { ST.artinSolTot++; if (2 * m === phi) ST.artinSol++; }
  }
  if (tOdd && t === 2) { V.e_t2_tOdd_pairs++; if (m % 2 === 0) V.e_t2_tOdd_viol++; }
  if (t === 3) { // ε/η の平方率（定理Eの残差分析・t=3 で m 偶 ⟺ 非平方）
    if (tOdd) { ST.epsSquare.tOdd.n++; if (m % 2 !== 0) ST.epsSquare.tOdd.sq++; }
    else { ST.epsSquare.tEven.n++; if (m % 2 !== 0) ST.epsSquare.tEven.sq++; }
  }
}

function famChecks(u, v, w) {
  if (u === 1 || v === 1) V.v3_u1v1++;
  if (gcd(u, v) !== 1) V.v3_gcdne1++;
  if (u < 2 || v < 2) V.v3_uvlt2++;
  if (distinctPrimes(w).length < 2) V.v3_primepow++;
}

// ---------- 可解 1,412 族 ----------
const solvable = JSON.parse(fs.readFileSync(path.join(CRT_DIR, 'solvable_2000_slim.json'), 'utf8'));
let nSol = 0, w1 = 0;
for (const d of solvable) {
  nSol++;
  const w = d.u * d.v;
  if (w === 1) { w1++; continue; }
  famChecks(d.u, d.v, w);
  const tOdd = d.T % 2 === 1;
  ST.tParSolvable[tOdd ? 'odd' : 'even']++;
  const ms = d.primes.map((x) => x[2]);
  const alpha = v2(ms[0]);
  ST.alphaByTpar[tOdd ? 'odd' : 'even'] = ST.alphaByTpar[tOdd ? 'odd' : 'even'] || {};
  ST.alphaByTpar[tOdd ? 'odd' : 'even'][alpha] = (ST.alphaByTpar[tOdd ? 'odd' : 'even'][alpha] || 0) + 1;
  const ts = d.primes.map((x) => v2(x[0] - 1));
  let has5mod8 = false;
  for (let i = 0; i < d.primes.length; i++) {
    const [p, pa, m] = d.primes[i];
    pairStats(p, pa, m, tOdd, false, true);
    if (ts[i] === 2) has5mod8 = true;
  }
  if (tOdd) {
    if (alpha > Math.min(...ts) - 2) V.e_todd_alpha_viol++;
    if (ts.some((t) => t < 3)) V.e_todd_5mod8_viol++;
  }
  if (alpha === 1) { if (has5mod8) ST.alpha1_forced++; else ST.alpha1_free++; }
  if (alpha >= 2) ST.alphaGe2++;
  ST.nWg1++;
  ST.modelSolNaive += modelSol(ts, false);
  ST.modelSolSquareAware += modelSol(ts, tOdd);
}

// ---------- 不可解 26,654 族 ----------
let nUns = 0, nCrt = 0, nOdd = 0;
for (const q of ['q1', 'q2', 'q3', 'q4', 'q5']) {
  const lines = fs.readFileSync(path.join(CRT_DIR, 'unsolvable_2000_compact_' + q + '.jsonl'), 'utf8').split('\n').filter((l) => l.trim());
  for (const line of lines) {
    const r = JSON.parse(line);
    nUns++;
    const w = r.u * r.v;
    famChecks(r.u, r.v, w);
    const ords = r.ords.split('|').map((tok) => { const m = tok.match(/^(\d+)\^(\d+):(\d+)([oe])$/); return { p: +m[1], pa: +m[2], m: +m[3] }; });
    const tOdd = r.T % 2 === 1;
    const types = ords.map((o) => v2(o.p - 1));
    let anyOdd = false;
    const isCrt = r.obs !== 'odd-order';
    for (const o of ords) {
      pairStats(o.p, o.pa, o.m, tOdd, isCrt, false);
      if (o.m % 2 !== 0) anyOdd = true;
    }
    if (!isCrt) { nOdd++; if (!anyOdd) V.oddOrder_bad++; }
    else {
      nCrt++;
      const vs = ords.filter((o) => o.m % 2 === 0).map((o) => v2(o.m)).sort((a, b) => a - b);
      if (vs.join(',') === '1,2') {
        V.pat12++;
        for (const o of ords) if (v2(o.m) === 2 && v2(o.p - 1) < 3) V.pat12_viol++;
      }
    }
    ST.nWg1++;
    ST.modelSolNaive += modelSol(types, false);
    ST.modelSolSquareAware += modelSol(types, tOdd);
  }
}

S.counts = { solvable: nSol, w1, unsolvable: nUns, crt: nCrt, oddOrder: nOdd, total: nSol + nUns };
S.checks = V;
S.stats = ST;
S.consistency = {
  expectTotal: 28066, totalOK: nSol + nUns === 28066,
  expectSolvable: 1412, expectCrt: 2387, expectOdd: 24267,
  solvableOK: nSol === 1412, crtOK: nCrt === 2387, oddOK: nOdd === 24267,
  artinRateAllEven: +(ST.artin / ST.artinTot).toFixed(4),
  artinRateSolvable: +(ST.artinSol / ST.artinSolTot).toFixed(4),
  artinRateCrtEven: +(ST.artinCrtEven / ST.artinCrtEvenTot).toFixed(4),
  modelSolNaive: +ST.modelSolNaive.toFixed(1),
  modelSolSquareAware: +ST.modelSolSquareAware.toFixed(1),
  observedSolvableWg1: 1411,
  epsSquareRateToddT3: +(ST.epsSquare.tOdd.sq / ST.epsSquare.tOdd.n).toFixed(4),
  epsSquareRateTevenT3: +(ST.epsSquare.tEven.sq / ST.epsSquare.tEven.n).toFixed(4)
};
S.allPass =
  V.e_t2_tOdd_viol === 0 && V.e_todd_alpha_viol === 0 && V.e_todd_5mod8_viol === 0 &&
  V.v1_viol === 0 && V.pat12_viol === 0 && V.oddOrder_bad === 0 &&
  V.v3_primepow === 0 && V.v3_uvlt2 === 0 && V.v3_gcdne1 === 0 && V.v3_u1v1 === 0 &&
  S.consistency.totalOK && S.consistency.solvableOK && S.consistency.crtOK && S.consistency.oddOK;
console.log(JSON.stringify(S, null, 1));
process.exit(S.allPass ? 0 : 1);
