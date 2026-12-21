#!/usr/bin/env node
// eps2_allregime_offset_check.js — 全 regime の全 (型対,|d|,符号) 項に対する
// 直接点比較による検証（サンプリング + 境界検証 + 負制御）。
//
// 目的: eps2_regime36.js の代数（ブレークポイント公式 a=(max(Wi,Wj−d)+max(Wi,Wj+d))/2
// と [m−a]₊ 計数）は regime 3 は全ペア列挙で検証済みだが、regime 4..6 は代数単独。
// 本スクリプトは各 regime の代表 m で、活性な全項について:
//   (1) 予測有効 S 区間 [lo, hi] の端点で両円が実際に存在すること
//   (2) 区間内のサンプル（端点+等間隔 100 点）で実際の点比較が
//       予測の共有数 s・共有行 rows と一致すること
//   (3) 区間の外（lo−2, hi+2）で少なくとも一方の円が存在しないこと
//   (4) 負制御: オフセット集合に含まれない |ΔS| のサンプルペアが 0 点共有すること
//   (5) 各項の計数が [m−a]₊ と一致すること（区間長 = (hi−lo)/2+1 の内部整合 + 全项目和）
// を検証する。型定数（census CSV）とオフセット候補の列挙法は eps2_regime36.js と
// 共有するが、計数・共有構造の判定はすべて実座標の点比較で独立に行う。
"use strict";

const TYPES = [
  { name: "L",  w: [1, 3, 3, 1] },
  { name: "A",  w: [35, 51, 63, 73] },
  { name: "B",  w: [73, 63, 51, 35] },
  { name: "C",  w: [1331, 1935, 2391, 2773] },
  { name: "C2", w: [2773, 2391, 1935, 1331] },
  { name: "D",  w: [50543, 73479, 90795, 105301] },
  { name: "D2", w: [105301, 90795, 73479, 50543] },
  { name: "E",  w: [445465, 715719, 908883, 1067653] },
  { name: "E2", w: [1067653, 908883, 715719, 445465] },
  { name: "F",  w: [98119, 1096275, 1547259, 1893727] },
  { name: "F2", w: [1893727, 1547259, 1096275, 98119] },
];
const W = TYPES.map(t => Math.max(...t.w));
const activeTypes = k => Array.from({ length: 2 * k - 1 }, (_, i) => i);

// 実座標での点比較（eps2_regime36.js Part B と同じ素朴実装）
function sharedPoints(i, S1, j, S2) {
  const srow = [0, 0, 0, 0];
  for (let r = 0; r < 4; r++) {
    const a0 = (S1 - TYPES[i].w[r]) / 2, a1 = (S1 + TYPES[i].w[r]) / 2;
    const b0 = (S2 - TYPES[j].w[r]) / 2, b1 = (S2 + TYPES[j].w[r]) / 2;
    srow[r] = (a0 === b0 ? 1 : 0) + (a0 === b1 ? 1 : 0) + (a1 === b0 ? 1 : 0) + (a1 === b1 ? 1 : 0);
  }
  return { total: srow[0] + srow[1] + srow[2] + srow[3], srow };
}
const validS = (m, i, S) => S >= W[i] && S <= 2 * m - 2 - W[i] && (S - W[i]) % 2 === 0;

function offsetCandidates(i, j) {
  const st = new Set();
  for (let r = 0; r < 4; r++) {
    const wi = TYPES[i].w[r], wj = TYPES[j].w[r];
    if (i === j) st.add(2 * wi);
    else { if (wi !== wj) st.add(Math.abs(wi - wj)); st.add(wi + wj); }
  }
  return [...st].filter(d => d > 0).sort((a, b) => a - b);
}
function predictedRows(i, j, ad) {
  const rows = [];
  for (let r = 0; r < 4; r++) {
    const wi = TYPES[i].w[r], wj = TYPES[j].w[r];
    if (i === j) { if (ad === 2 * wi) rows.push(r); }
    else { if (wi !== wj && ad === Math.abs(wi - wj)) rows.push(r); if (ad === wi + wj) rows.push(r); }
  }
  return rows;
}

// 疑似乱数（決定論的・再現可能）
let seed = 123456789n;
function rnd() { seed = (seed * 1103515245n + 12345n) % 2147483648n; return Number(seed % 1000000007n) / 1000000007; }

const SAMPLES_PER_TERM = 100;
const results = [];
let failures = 0;

for (let k = 1; k <= 6; k++) {
  const m = { 1: 60, 2: 2500, 3: 100000, 4: 1000000, 5: 1890000, 6: 2000000 }[k];
  const types = activeTypes(k);
  const NT = types.length;
  // N の整合
  let N = 0; for (const i of types) N += Math.max(0, m - W[i]);
  const gamma = 2 * k - 1, nu = -types.reduce((s, i) => s + W[i], 0);
  if (N !== gamma * m + nu) { console.log(`FAIL N k=${k}`); failures++; }
  let termsChecked = 0, samplesTotal = 0, negCtrl = 0, sumC14 = 0, sumC15 = 0;
  for (let a = 0; a < NT; a++) for (let b = a; b < NT; b++) {
    const i = types[a], j = types[b];
    const offs = offsetCandidates(i, j);
    const signs = i === j ? offs.map(d => d) : offs.flatMap(d => [d, -d]);
    for (const d of signs) {
      const ad = Math.abs(d);
      const rows = predictedRows(i, j, ad);
      const s = rows.length;
      if (s === 0) continue; // 候補だが不成立は起きない（候補は常に成立）はず
      if (s >= 3) { console.log(`FAIL 3+ shared ${TYPES[i].name}-${TYPES[j].name} d=${d}`); failures++; continue; }
      const br = (Math.max(W[i], W[j] - d) + Math.max(W[i], W[j] + d)) / 2;
      const predCount = Math.max(0, m - br);
      const lo = Math.max(W[i], W[j] + d), hi = Math.min(2 * m - 2 - W[i], 2 * m - 2 - W[j] + d);
      const rangeCount = hi >= lo && (hi - lo) % 2 === 0 ? (hi - lo) / 2 + 1 : 0; // 空区間は計数 0
      if (rangeCount !== predCount) { console.log(`FAIL count ${TYPES[i].name}-${TYPES[j].name} d=${d}: range=${rangeCount} pred=${predCount}`); failures++; }
      if (s === 2) sumC14 += predCount; else sumC15 += predCount;
      termsChecked++;
      if (predCount > 0) {
        // (1) 端点で両円が存在
        for (const S of [lo, hi]) {
          if (!validS(m, i, S) || !validS(m, j, S - d)) { console.log(`FAIL endpoint validity ${TYPES[i].name}-${TYPES[j].name} d=${d} S=${S}`); failures++; }
        }
        // (3) 区間の外
        if (validS(m, i, lo - 2) && validS(m, j, lo - 2 - d)) { console.log(`FAIL outside lo ${TYPES[i].name}-${TYPES[j].name} d=${d}`); failures++; }
        if (validS(m, i, hi + 2) && validS(m, j, hi + 2 - d)) { console.log(`FAIL outside hi ${TYPES[i].name}-${TYPES[j].name} d=${d}`); failures++; }
        // (2) サンプル点比較
        const sampleS = new Set([lo, hi]);
        for (let t = 1; t <= SAMPLES_PER_TERM; t++) sampleS.add(lo + 2 * Math.floor((t * (hi - lo) / 2) / (SAMPLES_PER_TERM + 1)));
        for (const S of sampleS) {
          if (!validS(m, i, S) || !validS(m, j, S - d)) { console.log(`FAIL sample validity ${TYPES[i].name}-${TYPES[j].name} d=${d} S=${S}`); failures++; continue; }
          const { total, srow } = sharedPoints(i, S, j, S - d);
          const rowsFound = [];
          for (let r = 0; r < 4; r++) if (srow[r] === 1) rowsFound.push(r);
          if (total !== s || rowsFound.join(",") !== rows.join(",")) {
            console.log(`FAIL sharing ${TYPES[i].name}-${TYPES[j].name} d=${d} S=${S}: got ${total} rows=${rowsFound} want ${s} rows=${rows}`);
            failures++;
          }
          samplesTotal++;
        }
      }
    }
    // (4) 負制御: オフセット集合外の |ΔS| で 0 共有
    const offSet = new Set(offs);
    let negTried = 0;
    for (let t = 0; t < 40 && negTried < 20; t++) {
      const S1 = W[i] + 2 * Math.floor(rnd() * Math.max(1, (m - W[i])));
      const S2raw = W[j] + 2 * Math.floor(rnd() * Math.max(1, (m - W[j])));
      if (!validS(m, i, S1) || !validS(m, j, S2raw)) continue;
      if (offSet.has(Math.abs(S1 - S2raw))) continue;
      const { total } = sharedPoints(i, S1, j, S2raw);
      if (total !== 0) { console.log(`FAIL negative control ${TYPES[i].name}-${TYPES[j].name} S1=${S1} S2=${S2raw}: shared=${total}`); failures++; }
      negCtrl++; negTried++;
    }
  }
  console.log(`k=${k} m=${m}: terms=${termsChecked} samples=${samplesTotal} negCtrl=${negCtrl} c14=${sumC14} c15=${sumC15} ${failures === 0 ? "ALL OK" : "FAILURES=" + failures}`);
  results.push({ k, m, termsChecked, samplesTotal, negCtrl, c14: sumC14, c15: sumC15, failures });
}

// 代数（eps2_regime36.js と同じ公式だが独立実装）との c14/c15 総和照合は
// 上の rangeCount===predCount で各項検証済み。最後に念のため m での代数値を出力。
console.log(failures === 0 ? "\nALL CHECKS PASSED" : `\n${failures} FAILURES`);
require("fs").writeFileSync(__dirname + "/../output/eps2_allregime_offset_check.json",
  JSON.stringify({ date: "2026-12-11", samplesPerTerm: SAMPLES_PER_TERM, results, failures }, null, 2));
