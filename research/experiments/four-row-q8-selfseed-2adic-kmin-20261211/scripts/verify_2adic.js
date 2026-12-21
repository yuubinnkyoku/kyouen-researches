#!/usr/bin/env node
// verify_2adic.js — K2148 アメンド 1（2進付値判定・kmin 閉形式）の全データ検証
//
// T1: 可解 ⟺ 全 m_p 偶数 ∧ v2(m_p) が全素数冪で一定（CRT 半位相系の可解性の 2進付値特徴付け）
// T2: 可解なら kmin = lcm(m_p)/2（w>1）、解集合は {kmin(2j+1)}
//
// 入力: K2148 キットの出版データ（solvable_2000_slim.json + unsolvable_2000_compact_q1..q5.jsonl）
//   CRT_KIT_DIR 環境変数で K2148 キットの output ディレクトリを指定可
//   （デフォルト: ../four-row-q8-selfseed-crt-criterion-20261211/output）
// 出力: 検証サマリー JSON（stdout）+ exit code（0 = ALL PASS）
// 依存: なし（Node 標準のみ・BigInt）

'use strict';
const fs = require('fs');
const path = require('path');

const CRT_DIR = process.env.CRT_KIT_DIR ||
  path.resolve(__dirname, '..', '..', 'four-row-q8-selfseed-crt-criterion-20261211', 'output');

function v2(n) { let c = 0; while (n % 2 === 0) { n /= 2; c++; } return c; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function lcm(a, b) { return a / gcd(a, b) * b; }

const summary = { generated: new Date().toISOString(), crtDir: CRT_DIR, solvable: {}, unsolvable: {}, bad: [] };

// ---- V-A: 可解 1,412 族（solvable_2000_slim.json）----
(function VA() {
  const data = JSON.parse(fs.readFileSync(path.join(CRT_DIR, 'solvable_2000_slim.json'), 'utf8'));
  const s = { n: data.length, w1: 0, allEven: 0, v2Const: 0, kminHalfLcm: 0, kminCongr: 0, mDivPhi: 0, v2LeV2p1: 0, primePowChecks: 0, alphaDist: {}, nPrimesDist: {} };
  for (const d of data) {
    const ps = d.primes || [];
    if (ps.length === 0) { s.w1++; continue; } // w=1（(1,1,2) = 9/1 傾き）: 全 k で可解・kmin=1
    const ms = ps.map((x) => x[2]);
    const allEven = ms.every((m) => m % 2 === 0);
    const a0 = v2(ms[0]);
    const constv = ms.every((m) => v2(m) === a0);
    if (allEven) s.allEven++;
    if (constv) s.v2Const++;
    s.alphaDist[a0] = (s.alphaDist[a0] || 0) + 1;
    s.nPrimesDist[ps.length] = (s.nPrimesDist[ps.length] || 0) + 1;
    let L = 1; for (const m of ms) L = lcm(L, m);
    if (L / 2 === d.kmin) s.kminHalfLcm++;
    else summary.bad.push('kmin!=L/2 ' + d.u + ',' + d.v + ',' + d.case);
    if (ms.every((m) => ((d.kmin - m / 2) % m) === 0)) s.kminCongr++;
    else summary.bad.push('kmin not half-phase ' + d.u + ',' + d.v + ',' + d.case);
    for (const [p, pa, m] of ps) {
      s.primePowChecks++;
      const phi = pa / p * (p - 1);
      if (phi % m === 0) s.mDivPhi++;
      else summary.bad.push('m !| phi ' + d.u + ',' + d.v + ' p=' + p);
      if (v2(m) <= v2(p - 1)) s.v2LeV2p1++;
      else summary.bad.push('v2(m)>v2(p-1) ' + d.u + ',' + d.v + ' p=' + p);
    }
  }
  summary.solvable = s;
})();

// ---- V-B: 不可解 26,654 族（unsolvable_2000_compact_q1..q5.jsonl）----
(function VB() {
  const u = { n: 0, oddOrder: 0, oddHasOddM: 0, oddAllEvenBad: 0, crt: 0, crtAllEven: 0, crtV2NonConst: 0, parityMismatch: 0, crtV2Pattern: {}, oddNodd: {} };
  for (const q of ['q1', 'q2', 'q3', 'q4', 'q5']) {
    const lines = fs.readFileSync(path.join(CRT_DIR, 'unsolvable_2000_compact_' + q + '.jsonl'), 'utf8').split('\n').filter((l) => l.trim());
    for (const line of lines) {
      const r = JSON.parse(line);
      u.n++;
      const ords = r.ords.split('|').map((tok) => {
        const m = tok.match(/^(\d+)\^(\d+):(\d+)([oe])$/);
        if (!m) throw new Error('bad ords token: ' + tok);
        return { p: +m[1], pa: +m[2], m: +m[3], parity: m[4] };
      });
      for (const o of ords) if ((o.m % 2 === 0 ? 'e' : 'o') !== o.parity) u.parityMismatch++;
      const ms = ords.map((o) => o.m);
      const allEven = ms.every((m) => m % 2 === 0);
      const hasOdd = ms.some((m) => m % 2 === 1);
      if (r.obs === 'odd-order') {
        u.oddOrder++;
        if (hasOdd) u.oddHasOddM++;
        if (allEven) { u.oddAllEvenBad++; summary.bad.push('odd-order but all even ' + r.u + ',' + r.v + ',' + r.cs); }
        const nOdd = ms.filter((m) => m % 2 === 1).length;
        u.oddNodd[nOdd] = (u.oddNodd[nOdd] || 0) + 1;
      } else if (r.obs === 'crt') {
        u.crt++;
        if (allEven) u.crtAllEven++;
        else summary.bad.push('crt but not all even ' + r.u + ',' + r.v + ',' + r.cs);
        const vs = ms.map(v2);
        const constv = vs.every((x) => x === vs[0]);
        if (!constv) u.crtV2NonConst++;
        else summary.bad.push('crt but v2 const ' + r.u + ',' + r.v + ',' + r.cs);
        const pat = vs.slice().sort((a, b) => a - b).join(',');
        u.crtV2Pattern[pat] = (u.crtV2Pattern[pat] || 0) + 1;
      } else throw new Error('unknown obs: ' + r.obs);
    }
  }
  // 整合: localOK 28,066 = 可解 1,412 + 不可解 26,654 / 全偶数 3,799 = 可解 + crt障害
  u.consistency = {
    unsolvableTotal: u.n,
    equalsLocalokMinusSolvable: u.n === 28066 - 1412,
    oddPlusCrt: u.oddOrder + u.crt === u.n,
    allEvenFamilies: 1412 + u.crt, // 可解 1,412（w=1 は空で(i)充足・含む）+ crt 2,387 = 3,799（出版値と一致すべき）
    allEvenFamiliesMatchesPublished: 1412 + u.crt === 3799
  };
  summary.unsolvable = u;
})();

const allPass =
  summary.bad.length === 0 &&
  summary.solvable.allEven === summary.solvable.n - summary.solvable.w1 &&
  summary.solvable.v2Const === summary.solvable.n - summary.solvable.w1 &&
  summary.solvable.kminHalfLcm === summary.solvable.n - summary.solvable.w1 &&
  summary.solvable.kminCongr === summary.solvable.n - summary.solvable.w1 &&
  summary.solvable.mDivPhi === summary.solvable.primePowChecks &&
  summary.solvable.v2LeV2p1 === summary.solvable.primePowChecks &&
  summary.unsolvable.oddHasOddM === summary.unsolvable.oddOrder &&
  summary.unsolvable.oddAllEvenBad === 0 &&
  summary.unsolvable.crtAllEven === summary.unsolvable.crt &&
  summary.unsolvable.crtV2NonConst === summary.unsolvable.crt &&
  summary.unsolvable.parityMismatch === 0 &&
  summary.unsolvable.consistency.equalsLocalokMinusSolvable &&
  summary.unsolvable.consistency.allEvenFamiliesMatchesPublished;

summary.allPass = allPass;
console.log(JSON.stringify(summary, null, 1));
process.exit(allPass ? 0 : 1);
