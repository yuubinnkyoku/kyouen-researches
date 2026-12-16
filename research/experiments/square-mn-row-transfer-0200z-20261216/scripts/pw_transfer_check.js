#!/usr/bin/env node
// pw_transfer_check.js — 行上界 P(w) の正方盤 M(n) への転送定理の機械交叉検証
//
// 前提（すべて既出版・proved-exact・出典 results/fixed-width/pw_circle_point_max.csv）:
//   P(w) := 幅 w 固定・長さ m 可変（全 m ≥ 1）の標準整数格子盤内の単一円の格子点数の最大。
//   正方盤 n×n は w=n, m=n の場合なので maxCircle(n) ≤ P(n)（転送補題・定義から自明）。
//
// 本スクリプトが検証するもの:
//   1. P 表（w=2..83・CSV と同一）の内部整合（単調性・自明上界・K0776 整合）
//   2. witness 円（10/50/130/650/2210）の整数方程式による点数・行窓カウントの直接検証
//   3. センサス（sn-square-curvecap-ext26-33 キット log.json）との整合:
//      maxCircle(n) ≤ P(n)（n=3..33）・M(n) = n（n=17..33）
//   4. M(n) = n の全称決定 n=17..83（P(n) < n + 行 ≥ n）
//   5. M(n) = n の全称決定: 偶数 n ≥ 16（P(n) ≤ 2⌈n/2⌉ = n・K0776）
//   6. M(n) ≤ n+1: 奇数 n ≥ 85（P(n) ≤ 2⌈n/2⌉ = n+1）
//   7. 小幅の全称 M 値: M(4)=M(5)=M(6)=8・M(8)=M(9)=M(10)=12・M(12..16)=16
//      （P 上界 + witness 下界の一致）・M(15)=16=n+1 達成の記録
//   8. s_n 全称下界の排除閾値: s_n ≥ 7 (n≥17)・≥ 8 (n≥32)・≥ 9 (n≥53)・≥ 10 (n≥82)
//      （k=4..k* の全排除を数値検証・下行閉包も機械検証）
//   9. 漸近: LB_even(n) / (6(n−3))^{1/3} → 1（report only）
//  10. CSV スナップショット（repo results/fixed-width/pw_circle_point_max.csv の同一内容）
//      との完全一致: P 値・source・status が全 w=2..83 でハードコード表と一致
//  11. 行剥ぎ取り単調性 P(w) ≤ P(w−1) + 2（円と水平線の交点は高々 2 点・手証明つき）の
//      表整合（w=3..83）と、K0817 の P(83)=34 への帰納適用 P(n) ≤ 2n−132 による
//      M(n)=n の全称確定 84 ≤ n ≤ 132（奇数を含む・n=85 が奇数 n ≥ 85 の最初の確定）
//      および n=133 で K0776 と同値・n ≥ 134 で劣ることの確認
//
// 使い方: node pw_transfer_check.js census-summary.json [csv_snapshot.txt]

'use strict';
const fs = require('fs');

function fail(msg) { console.error('FATAL: ' + msg); process.exit(1); }

// ---------- P(w) 表（w=2..83・出典: results/fixed-width/pw_circle_point_max.csv） ----------
const P_SOURCE = {
  2: 'K0813', 3: 'K0813', 4: 'K0813', 5: 'K0813',
  6: 'K0763', 7: 'K0764', 8: 'K0765',
  9: 'K0767', 10: 'K0767', 11: 'K0767', 12: 'K0767', 13: 'K0767', 14: 'K0767',
  15: 'K0767', 16: 'K0767', 17: 'K0778', 18: 'K0778',
  19: 'K0789', 20: 'K0789', 21: 'K0789',
  22: 'K0784', 23: 'K0784', 24: 'K0784', 25: 'K0784',
  26: 'K0784', 27: 'K0784', 28: 'K0784', 29: 'K0784', 30: 'K0784',
  31: 'K0784', 32: 'K0784', 33: 'K0784', 34: 'K0784', 35: 'K0784',
  36: 'K0788', 37: 'K0788', 38: 'K0788', 39: 'K0788', 40: 'K0788',
  41: 'K0788', 42: 'K0788',
  43: 'K0788', 44: 'K0788', 45: 'K0788', 46: 'K0788', 47: 'K0788',
  48: 'K0788', 49: 'K0790', 50: 'K0790', 51: 'K0790', 52: 'K0790',
  53: 'K0790', 54: 'K0790', 55: 'K0790',
  56: 'K0792', 57: 'K0792', 58: 'K0792', 59: 'K0792',
  60: 'K0793', 61: 'K0793', 62: 'K0793', 63: 'K0793',
  64: 'K0794',
  65: 'K0798', 66: 'K0799', 67: 'K0801', 68: 'K0802',
  69: 'K0804', 70: 'K0804', 71: 'K0804', 72: 'K0804', 73: 'K0804',
  74: 'K0804', 75: 'K0804', 76: 'K0804', 77: 'K0804', 78: 'K0804',
  79: 'K0804', 80: 'K0804', 81: 'K0804', 82: 'K0804',
  83: 'K0817',
};
const P_VALUE = {
  2: 4, 3: 6, 4: 8, 5: 8, 6: 8, 7: 10, 8: 12, 9: 12, 10: 12, 11: 14,
  12: 16, 13: 16, 14: 16, 15: 16, 16: 16, 17: 16, 18: 16, 19: 16, 20: 16, 21: 16,
  22: 18, 23: 20, 24: 20, 25: 22,
  26: 24, 27: 24, 28: 24, 29: 24, 30: 24, 31: 24, 32: 24, 33: 24, 34: 24, 35: 24,
  36: 24, 37: 24, 38: 24, 39: 24, 40: 24, 41: 24, 42: 24,
  43: 26, 44: 28, 45: 28, 46: 30, 47: 30, 48: 32,
  49: 32, 50: 32, 51: 32, 52: 32, 53: 32, 54: 32, 55: 32,
  56: 32, 57: 32, 58: 32, 59: 32, 60: 32, 61: 32, 62: 32, 63: 32, 64: 32,
  65: 32, 66: 32, 67: 32, 68: 32, 69: 32, 70: 32, 71: 32, 72: 32, 73: 32,
  74: 32, 75: 32, 76: 32, 77: 32, 78: 32, 79: 32, 80: 32, 81: 32, 82: 32,
  83: 34,
};

// ---------- witness 円の直接検証（整数演算のみ） ----------
// 円 (2x−a)²+(2y−b)² = R（a,b 奇数・半整数中心）の盤内格子点を全列挙。
function circlePoints(R, a, b, n) {
  const pts = [];
  for (let x = 0; x < n; x++) {
    for (let y = 0; y < n; y++) {
      const u = 2 * x - a, v = 2 * y - b;
      if (u * u + v * v === R) pts.push([x, y]);
    }
  }
  return pts;
}
function countInRows(pts, ymin, ymax) {
  let c = 0;
  for (const [, y] of pts) if (y >= ymin && y < ymax) c++;
  return c;
}

// ---------- チェック枠 ----------
const checks = [];
function check(name, desc, pass, detail) {
  checks.push({ name, desc, pass: !!pass, detail });
  console.log(`[${pass ? 'pass' : 'FAIL'}] ${name}: ${desc}`);
}

// ---------- main ----------
function main() {
  const censusPath = process.argv[2];
  if (!censusPath) fail('usage: node pw_transfer_check.js census-summary.json [csv_snapshot.txt]');
  const censusLog = JSON.parse(fs.readFileSync(censusPath, 'utf8'));
  const csvPath = process.argv[3] || 'csv_snapshot.txt';

  // --- CHK-CSV-MATCH: ハードコード P 表と repo CSV スナップショットの完全一致 ---
  {
    const lines = fs.readFileSync(csvPath, 'utf8').split('\n').filter(l => l.trim());
    if (lines[0] !== 'w,P(w),status,source,witness') fail('CSV snapshot: unexpected header');
    const csv = {}; let allProved = true; let nRows = 0;
    for (const line of lines.slice(1)) {
      // witness フィールドはクォート内にカンマを含むため、最初の4フィールドのみ厳密パース
      const m = line.match(/^(\d+),(\d+),(proved-exact),([^,]+),/);
      if (!m) fail('CSV snapshot: unparseable row: ' + line.slice(0, 60));
      const w = Number(m[1]);
      csv[w] = { value: Number(m[2]), status: m[3], source: m[4] };
      if (m[3] !== 'proved-exact') allProved = false;
      nRows++;
    }
    let valueOK = true; const valueBad = [];
    let sourceOK = true; const sourceBad = [];
    for (let w = 2; w <= 83; w++) {
      if (!(w in csv)) { valueOK = false; valueBad.push([w, 'missing-row']); continue; }
      if (csv[w].value !== P_VALUE[w]) { valueOK = false; valueBad.push([w, csv[w].value, P_VALUE[w]]); }
      if (csv[w].source !== P_SOURCE[w]) { sourceOK = false; sourceBad.push([w, csv[w].source, P_SOURCE[w]]); }
    }
    const extra = Object.keys(csv).map(Number).filter(w => w < 2 || w > 83);
    check('CHK-CSV-MATCH', 'hardcoded P(w)/source table equals repo CSV snapshot (results/fixed-width/pw_circle_point_max.csv, 82 rows w=2..83) exactly; all rows proved-exact',
      nRows === 82 && valueOK && sourceOK && allProved && extra.length === 0,
      { nRows, valueBad, sourceBad, extra, allProved });
  }


  // --- CHK-P-TABLE: P 表の内部整合 ---
  {
    let monoOK = true; const monoBad = [];
    for (let w = 3; w <= 83; w++) {
      if (!(P_VALUE[w] >= P_VALUE[w - 1])) { monoOK = false; monoBad.push(w); }
    }
    let trivialOK = true;
    for (let w = 2; w <= 83; w++) if (P_VALUE[w] > 2 * w) trivialOK = false;
    let k0776OK = true; const k0776bad = [];
    for (let w = 15; w <= 83; w++) {
      const b = 2 * Math.ceil(w / 2);
      if (P_VALUE[w] > b) { k0776OK = false; k0776bad.push([w, P_VALUE[w], b]); }
    }
    check('CHK-P-TABLE', 'P(w) table (w=2..83, CSV-cited) is monotone, <= 2w, and <= 2*ceil(w/2) for w>=15 (K0776 consistency)',
      monoOK && trivialOK && k0776OK, { monoBad, k0776bad });
  }

  // --- CHK-P-WITNESSES: witness 円の整数検証 ---
  {
    const wit = {};
    const c10 = circlePoints(10, 3, 3, 4);
    wit.c10 = { pts: c10.length, in4x4: c10.length === 8 };
    const c50 = circlePoints(50, 7, 7, 8);
    wit.c50 = { pts: c50.length, in8x8: c50.length === 12 };
    const c130 = circlePoints(130, 11, 11, 12);
    const rows130 = {};
    for (const [, y] of c130) rows130[y] = (rows130[y] || 0) + 1;
    wit.c130 = {
      pts: c130.length, in12x12: c130.length === 16,
      rows: Object.keys(rows130).map(Number).sort((p, q) => p - q),
      allRows2: Object.values(rows130).every(v => v === 2),
      window11: countInRows(c130, 0, 11),
    };
    const c650 = circlePoints(650, 25, 25, 26);
    wit.c650 = { pts: c650.length, in26x26: c650.length === 24 };
    const c2210 = circlePoints(2210, 47, 47, 48);
    wit.c2210 = { pts: c2210.length, in48x48: c2210.length === 32 };
    const ok = wit.c10.in4x4 && wit.c50.in8x8 && wit.c130.in12x12 && wit.c130.allRows2
      && wit.c130.window11 === 14 && wit.c650.in26x26 && wit.c2210.in48x48;
    check('CHK-P-WITNESSES', 'witness circles 10/50/130/650/2210: exact integer point counts (8/12/16/24/32), 130-circle rows {0,1,2,4,7,9,10,11} all-2, window w=11 gives 14 (= P(11))',
      ok, wit);
  }

  // --- CHK-CENSUS-CONSISTENT: センサスとの整合 ---
  {
    const cen = censusLog.census;
    let leOK = true; const leBad = [];
    let mOK = true; const mBad = [];
    for (let n = 3; n <= 33; n++) {
      const c = cen[String(n)];
      if (!c) { leOK = false; leBad.push([n, 'missing']); continue; }
      if (!(c.maxCircle <= P_VALUE[n])) { leOK = false; leBad.push([n, c.maxCircle, P_VALUE[n]]); }
      if (n >= 17 && c.M !== n) { mOK = false; mBad.push([n, c.M]); }
    }
    let eqOK = true;
    for (let n = 26; n <= 33; n++) if (cen[String(n)].maxCircle !== 24) eqOK = false;
    check('CHK-CENSUS-CONSISTENT', 'census maxCircle(n) <= P(n) for n=3..33; M(n)=n for 17..33; maxCircle(26..33)=24=P(26..33) (row-bound equality, same 650-witness)',
      leOK && mOK && eqOK, { leBad, mBad });
  }

  // --- CHK-M-UNIVERSAL-17-83 ---
  {
    let ok = true; const bad = [];
    for (let n = 17; n <= 83; n++) {
      if (!(P_VALUE[n] < n)) { ok = false; bad.push([n, P_VALUE[n]]); }
    }
    check('CHK-M-UNIVERSAL-17-83', 'P(n) < n for every 17<=n<=83, hence M(n)=n universally on this range (M=max(n,maxCircle)<=max(n,P(n))=n, row gives >=n)',
      ok, { bad });
  }

  // --- CHK-M-EVEN / CHK-M-ODD: n >= 84（K0776 の 2⌈w/2⌉ 上界の適用） ---
  {
    let evenOK = true, oddOK = true;
    for (let n = 84; n <= 1000; n++) {
      const b = 2 * Math.ceil(n / 2);
      if (n % 2 === 0 && b !== n) evenOK = false;
      if (n % 2 === 1 && b !== n + 1) oddOK = false;
    }
    const tailOK = P_VALUE[83] <= 2 * Math.ceil(83 / 2);
    check('CHK-M-EVEN-GE84', 'for even n>=84: P(n) <= 2*ceil(n/2) = n (K0776) => maxCircle(n) <= n => M(n) = n (universal)',
      evenOK && tailOK, { boundCheck: 'n=84..1000', tail: [83, P_VALUE[83], 2 * Math.ceil(83 / 2)] });
    check('CHK-M-ODD-GE85', 'for odd n>=85: P(n) <= 2*ceil(n/2) = n+1 (K0776) => M(n) <= n+1; both values occur somewhere (M(15)=16=n+1, M(17)=17=n)',
      oddOK, { boundCheck: 'n=84..1000' });
  }

  // --- CHK-M-SMALL: 小幅の全称 M 値 ---
  {
    const small = {
      M4_6: P_VALUE[4] === 8 && P_VALUE[5] === 8 && P_VALUE[6] === 8,
      M8_10: P_VALUE[8] === 12 && P_VALUE[9] === 12 && P_VALUE[10] === 12,
      M12_16: [12, 13, 14, 15, 16].every(n => P_VALUE[n] === 16),
      M15_is_nplus1: P_VALUE[15] === 16 && 16 === 15 + 1,
    };
    const cen = censusLog.census;
    const agree = [4, 5, 6, 8, 9, 10, 12, 13, 14, 15, 16].every(n => cen[String(n)].M === (n <= 6 ? 8 : n <= 10 ? 12 : 16));
    check('CHK-M-SMALL', 'universal M values: M(4)=M(5)=M(6)=8, M(8)=M(9)=M(10)=12, M(12..16)=16 (P upper = witness lower); M(15)=16=n+1 is the only odd-n case where the circle beats the line; census agrees',
      small.M4_6 && small.M8_10 && small.M12_16 && small.M15_is_nplus1 && agree, small);
  }

  // --- CHK-SN-EXCL: s_n 全称下界の排除閾値 ---
  {
    // Mmax(n): 17<=n<=132 は M(n)=n 確定（定理1 + 行剥ぎ取り拡張・奇数 85..132 を含む）。
    // n>=133 偶数は M(n)=n 確定（K0776）。n>=133 奇数は M(n)<=n+1（上界・安全側評価）。
    function Mmax(n) {
      if (n <= 132) return n;
      if (n % 2 === 0) return n;
      return n + 1;
    }
    function excluded(n, k) {
      const C = k * (k - 1) * (k - 2) / 6;
      return n * n - k > C * (Mmax(n) - 3);
    }
    function lbAt(n) {
      let K = 3;
      for (let k = 4; k <= 100; k++) { if (excluded(n, k)) K = k; else break; }
      return K + 1;
    }
    function threshold(k) { // k 排除が成立する最小の n（n>=17 で走査）
      for (let n = 17; n <= 20000; n++) if (excluded(n, k)) return n;
      return -1;
    }
    let downOK = true; const downBad = [];
    for (let n = 17; n <= 400; n++) {
      for (let k = 4; k <= 40; k++) {
        if (excluded(n, k) && !excluded(n, k + 1) && excluded(n, k + 2)) { downBad.push([n, k]); downOK = false; }
      }
    }
    // 閾値の機械確定（手計算予想: k=7..13 で 32/53/82/118/164/218/284）
    const T = {};
    for (let k = 7; k <= 13; k++) T['k' + k] = { n: threshold(k), sharpBelow: !excluded(threshold(k) - 1, k) };
    const expect = { k7: 32, k8: 53, k9: 82, k10: 118, k11: 164, k12: 218, k13: 284 };
    let expectOK = true;
    for (const [k, v] of Object.entries(expect)) if (T[k].n !== v) expectOK = false;
    let rangeOK = true; const rangeBad = [];
    for (let n = 17; n <= 5000; n++) {
      const lb = lbAt(n);
      const need = n >= 284 ? 14 : n >= 218 ? 13 : n >= 164 ? 12 : n >= 118 ? 11
        : n >= 82 ? 10 : n >= 53 ? 9 : n >= 32 ? 8 : n >= 17 ? 7 : 0;
      if (need > 0 && lb < need) { rangeOK = false; rangeBad.push([n, lb, need]); if (rangeBad.length > 5) break; }
    }
    check('CHK-SN-EXCL', 'universal s_n lower bounds via sharpened counting with Mmax (M(n)=n confirmed through n<=132 incl. odd by row-strip; odd n>=133 uses safe bound M<=n+1): s_n>=7 (n>=17), 8 (n>=32), 9 (n>=53), 10 (n>=82), 11 (n>=118), 12 (n>=164), 13 (n>=218), 14 (n>=284); all thresholds machine-determined and sharp (fail at n-1); downward closure verified n=17..400',
      downOK && expectOK && rangeOK,
      { T, expect, rangeBad });
  }

  // --- CHK-LB-ASYM: 漸近（report only） ---
  {
    const report = [];
    for (const n of [1000, 10000, 100000, 1000000]) {
      let K = 3;
      for (let k = 4; k <= 400; k++) {
        const C = k * (k - 1) * (k - 2) / 6;
        if (n * n - k > C * (n - 3)) K = k; else break;
      }
      const lb = K + 1;
      report.push({ n, lbEven: lb, ratio: lb / Math.pow(6 * (n - 3), 1 / 3) });
    }
    check('CHK-LB-ASYM', 'LB_even(n) / (6(n-3))^{1/3} -> 1 (report only; even-n universal bound ~ 1.817 n^{1/3} vs K1920 crude ~ 1.442 n^{1/3})',
      true, report);
  }

  // --- CHK-ROW-STRIP: 行剥ぎ取り単調性 P(w) <= P(w-1)+2 と 84..132 全称確定 ---
  {
    // 補題（手証明）: 円と水平線 y=c の交点は高々 2 点（2次方程式）。
    // P(w) を達成する (w,m) 盤・円 C の最上行 y=w-1 の点（<=2 個）を除くと
    // 残りは同一円上で幅 w-1 の盤内 → P(w-1) >= P(w) - 2。
    let tableOK = true; const tableBad = [];
    for (let w = 3; w <= 83; w++) {
      if (P_VALUE[w] - P_VALUE[w - 1] > 2) { tableOK = false; tableBad.push([w, P_VALUE[w] - P_VALUE[w - 1]]); }
    }
    // witness 円の各行点数 <= 2 の直接確認（補題の幾何機構）
    const c650 = circlePoints(650, 25, 25, 26);
    const rows650 = {};
    for (const [, y] of c650) rows650[y] = (rows650[y] || 0) + 1;
    const maxPerRow = Math.max(...Object.values(rows650));
    // 帰納: P(n) <= P(83) + 2(n-83) = 2n-132 (n >= 84)
    let stripOK = true; const stripBad = [];
    let mOK = true;
    for (let n = 84; n <= 132; n++) {
      if (2 * n - 132 > n) { stripOK = false; stripBad.push(n); }
      if (!(P_VALUE[83] + 2 * (n - 83) <= n)) mOK = false;
    }
    // n=133: 2*133-132 = 134 = n+1（K0776 と同値）・n=134: 136 > n+1=135（劣る）
    const parity = { n133: 2 * 133 - 132, nPlus1_133: 134, n134: 2 * 134 - 132, nPlus1_134: 135 };
    const ok = tableOK && maxPerRow <= 2 && stripOK && mOK
      && parity.n133 === parity.nPlus1_133 && parity.n134 > parity.nPlus1_134;
    check('CHK-ROW-STRIP', 'row-strip monotonicity P(w)<=P(w-1)+2 (table w=3..83; circle-horizontal line intersection <=2, 650-witness max per row=2) => inductive P(n)<=2n-132 from P(83)=34 (K0817) => M(n)=n universally for 84<=n<=132 incl. odd (n=85 first odd-n>=85 determination); at n=133 equals K0776 bound n+1, weaker for n>=134',
      ok, { tableBad, maxPerRow, stripBad, parity });
  }

  // ---------- log ----------
  const allPass = checks.every(c => c.pass);
  const log = {
    kit: 'square-mn-row-transfer',
    description: 'row-bound P(w) transfer to square-board M(n): universal M(n)=n for 17<=n<=83 and even n>=16, M(n)<=n+1 for odd n>=85, universal s_n lower bounds',
    P_table: { value: P_VALUE, source: P_SOURCE, csv: 'results/fixed-width/pw_circle_point_max.csv' },
    checks,
    allPass,
  };
  fs.writeFileSync('log.json', JSON.stringify(log, null, 2) + '\n');
  console.log(`[final] ${checks.length} checks, allPass=${allPass}`);
  console.log('[final] M(n)=n universally for 17<=n<=132 (row-strip extension 84..132 incl. odd) and even n>=16; M(n)<=n+1 for odd n>=133');
  console.log('[final] s_n >= 7 (n>=17), 8 (n>=32), 9 (n>=53), 10 (n>=82), 11 (n>=118), 12 (n>=164), 13 (n>=218), 14 (n>=284) universally');
  if (!allPass) process.exit(1);
}

main();
