// guard.js — 極大安全集合のguardセンサス（K1918二分法の検証つき）。
// 各極大集合Sの各ブロック点p（p∉S・blockCount[p]>0）について:
//   b = blockCount[p]（ブロッキング三つ組数）
//   triples = {Q\{p} : 禁止組Q, Q\{p}⊆S}
//   G = ∩triples, τ = min hitting size
// 検証: |G|∈{0,1,3}・τ=1⟺G≠∅（K1918二分法）を全ブロック点で機械検査。
// 出力: ブロック点総数・τ_hist・G_hist・b_hist・b_max・size×ρ・ρ証人・dichotomy_pass。
// 使用法: node guard.js a b c [output.json]
'use strict';
const fs = require('fs');
const { points, enumerateQuads, buildPerPoint } = require('./boxlib.js');

const [A, B, C] = [parseInt(process.argv[2]), parseInt(process.argv[3]), parseInt(process.argv[4])];
const BUDGET = parseFloat(process.argv[5]);   // seconds; <=0 means single-prefix mode
const PROGDIR = process.argv[6];                 // progress dir for prefix files
let P1LO = 0, P1HI = 1 << 30, STRIDE = 1, OFFSET = 0;
if (process.argv[7] === 'stride') { STRIDE = parseInt(process.argv[8]); OFFSET = parseInt(process.argv[9]); }
else if (process.argv[7] !== undefined) { P1LO = parseInt(process.argv[7]); P1HI = process.argv[8] !== undefined ? parseInt(process.argv[8]) : 1 << 30; }
const pts = points(A, B, C);
const n = pts.length;
if (n > 64) throw new Error('n>64 unsupported');
const t0 = Date.now();
const quads = enumerateQuads(pts);
const qn = quads.length;
const { qArr, restLo, restHi } = buildPerPoint(pts, quads);

const inS = new Uint8Array(n);
const blockCount = new Int32Array(n);
let SLo = 0, SHi = 0, size = 0, unblockedFree = n;
let maximalTotal = 0, blockPoints = 0, dichotomyOk = true;
const tauHist = {}, GHist = {}, bHist = {}, sizeRho = {};
let bMax = 0, tauMax = 0;
const tauWitness = {};   // tau -> {S, p, b, triples}
const scratch = new Int32Array(64);

function addPoint(p) {
  if (blockCount[p] === 0) unblockedFree--;
  inS[p] = true;
  if (p < 32) SLo |= (1 << p); else SHi |= (1 << (p - 32));
  size++;
  const qs = qArr[p], rlo = restLo[p], rhi = restHi[p], m = qs.length;
  for (let e = 0; e < m; e++) {
    if ((SLo & rlo[e]) === rlo[e] && (SHi & rhi[e]) === rhi[e]) {
      const q = qs[e];
      if (blockCount[q]++ === 0 && !inS[q]) unblockedFree--;
    }
  }
}
function removePoint(p) {
  const qs = qArr[p], rlo = restLo[p], rhi = restHi[p], m = qs.length;
  for (let e = 0; e < m; e++) {
    if ((SLo & rlo[e]) === rlo[e] && (SHi & rhi[e]) === rhi[e]) {
      const q = qs[e];
      if (--blockCount[q] === 0 && !inS[q]) unblockedFree++;
    }
  }
  inS[p] = false;
  if (p < 32) SLo &= ~(1 << p); else SHi &= ~(1 << (p - 32));
  size--;
  if (blockCount[p] === 0) unblockedFree++;
}

// triples: 長さb×3のflat配列（各3点）。Gとτを計算。
function analyzeBlockPoint(p, Sidx) {
  const qs = qArr[p], rlo = restLo[p], rhi = restHi[p];
  const nq = qs.length / 3;
  // ブロッキング三つ組を収集
  let b = 0;
  const tripFlat = [];
  for (let t = 0; t < nq; t++) {
    const e = 3 * t;
    const q0 = qs[e];
    if (inS[q0] && (SLo & rlo[e]) === rlo[e] && (SHi & rhi[e]) === rhi[e]) {
      tripFlat.push(q0, qs[e + 1], qs[e + 2]);
      b++;
    }
  }
  if (b !== blockCount[p]) throw new Error(`b mismatch p=${p} b=${b} bc=${blockCount[p]}`);
  // G = ∩triples
  let G = -2; // -2 = 未初期化
  const gset = [];
  for (let t = 0; t < b; t++) {
    const a = tripFlat[3 * t], c = tripFlat[3 * t + 1], d = tripFlat[3 * t + 2];
    if (G === -2) { gset.push(a, c, d); G = 3; }
    else {
      for (let i = gset.length - 1; i >= 0; i--) {
        const v = gset[i];
        if (v !== a && v !== c && v !== d) gset.splice(i, 1);
      }
    }
  }
  const gLen = b === 0 ? -1 : gset.length;
  // 二分法検証
  if (gLen !== 0 && gLen !== 1 && gLen !== 3) dichotomyOk = false;
  // τ: min hitting set
  let tau = -1;
  if (gLen >= 1) tau = 1;
  else {
    // union
    const u = [];
    const seenU = new Uint8Array(n);
    for (let t = 0; t < 3 * b; t++) { const v = tripFlat[t]; if (!seenU[v]) { seenU[v] = 1; u.push(v); } }
    const nu = u.length;
    const hit = (hs) => { // hs: scratch上のr点が全tripleに当たるか
      const r = hs.length;
      for (let t = 0; t < b; t++) {
        let ok = false;
        for (let i = 0; i < r; i++) {
          const v = hs[i];
          if (v === tripFlat[3 * t] || v === tripFlat[3 * t + 1] || v === tripFlat[3 * t + 2]) { ok = true; break; }
        }
        if (!ok) return false;
      }
      return true;
    };
    // r=2..6
    outer:
    for (let r = 2; r <= 6; r++) {
      const hs = [];
      const choose = (start) => {
        if (hs.length === r) { if (hit(hs)) { tau = r; return true; } return false; }
        for (let i = start; i < nu; i++) {
          hs.push(u[i]);
          if (choose(i + 1)) { hs.pop(); return true; }
          hs.pop();
        }
        return false;
      };
      if (choose(0)) break outer;
    }
    if (tau === -1) throw new Error(`tau>6 p=${p} b=${b}`);
  }
  if ((tau === 1) !== (gLen >= 1)) dichotomyOk = false;
  blockPoints++;
  tauHist[tau] = (tauHist[tau] || 0) + 1;
  GHist[gLen] = (GHist[gLen] || 0) + 1;
  bHist[b] = (bHist[b] || 0) + 1;
  if (b > bMax) bMax = b;
  if (tau > tauMax) {
    tauMax = tau;
    const S = [];
    for (let i = 0; i < n; i++) if (inS[i]) S.push(pts[i]);
    tauWitness[tau] = { S, p: pts[p], b, triples: b <= 30 ? Array.from(tripFlat) : '(too many)' };
  }
  return tau;
}

function dfs(next) {
  if (unblockedFree === 0) {
    maximalTotal++;
    let rho = 0;
    for (let p = 0; p < n; p++) {
      if (!inS[p] && blockCount[p] > 0) {
        const tau = analyzeBlockPoint(p);
        if (tau > rho) rho = tau;
      }
    }
    const key = size + ',' + rho;
    sizeRho[key] = (sizeRho[key] || 0) + 1;
  }
  for (let p = next; p < n; p++) {
    if (!inS[p] && blockCount[p] === 0) {
      addPoint(p);
      dfs(p + 1);
      removePoint(p);
    }
  }
}


// ---- split driver: partition the canonical DFS by the two smallest stones (p1,p2) ----
// Every maximal safe set in these boxes has >=2 stones, so the (p1,p2) prefixes partition
// the enumeration exactly. Per-prefix stats are additive (counts), maxima/witnesses mergeable,
// dichotomy_pass is a conjunction. Search behavior inside a prefix subtree is identical to
// guard.js (same addPoint/removePoint/dfs code path).
function zeroStats() {
  maximalTotal = 0; blockPoints = 0; dichotomyOk = true; bMax = 0; tauMax = 0;
  for (const k of Object.keys(tauHist)) delete tauHist[k];
  for (const k of Object.keys(GHist)) delete GHist[k];
  for (const k of Object.keys(bHist)) delete bHist[k];
  for (const k of Object.keys(sizeRho)) delete sizeRho[k];
  for (const k of Object.keys(tauWitness)) delete tauWitness[k];
}
function statsObj() {
  return {
    maximal_total: maximalTotal, block_points: blockPoints,
    tau_hist: { ...tauHist }, G_hist: { ...GHist }, b_hist: { ...bHist },
    b_max: bMax, tau_max: tauMax, size_x_rho: { ...sizeRho },
    dichotomy_pass: dichotomyOk, tau_witnesses: JSON.parse(JSON.stringify(tauWitness)),
  };
}
fs.mkdirSync(PROGDIR, { recursive: true });
const tStart = Date.now();
let done = 0, skipped = 0, emptyPrefix = 0, gIdx = 0;
outer:
for (let p1 = 0; p1 < n; p1++) {
  if (p1 < P1LO || p1 >= P1HI) continue;
  for (let p2 = p1 + 1; p2 < n; p2++) {
    if (gIdx % STRIDE !== OFFSET) { gIdx++; continue; } gIdx++;
    const f = PROGDIR + '/p_' + p1 + '_' + p2 + '.json';
    if (fs.existsSync(f)) { skipped++; continue; }
    // prefix validity: p2 must be addable after p1 (same condition as the dfs loop)
    zeroStats();
    addPoint(p1);
    if (blockCount[p2] !== 0) {
      // no safe set has two smallest stones (p1,p2)
      removePoint(p1);
      fs.writeFileSync(f, JSON.stringify(statsObj()));
      emptyPrefix++; done++;
    } else {
      addPoint(p2);
      dfs(p2 + 1);
      removePoint(p2);
      removePoint(p1);
      fs.writeFileSync(f, JSON.stringify(statsObj()));
      done++;
    }
    if (BUDGET > 0 && (Date.now() - tStart) / 1000 > BUDGET) break outer;
  }
}
console.log(JSON.stringify({ prefixes_done: done, prefixes_skipped_existing: skipped, empty_prefixes: emptyPrefix, wall_s: (Date.now() - tStart) / 1000 }));
