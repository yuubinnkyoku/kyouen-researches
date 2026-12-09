#!/usr/bin/env node
'use strict';
// q33m_endtoend.js — Q(3,3,m) 全成分の end-to-end 独立再構成（K1936+K1937+K1934スタックの検証）
//   + B成分（2+2対和一致）の厳密閉形式（次数3の擬多項式・mod 4）
//   + E成分（対角線2+1+1）のランプ分解（mid16/edge16・K1934と同じ構造）
//   + 漸近展開 Q(3,3,m) = (3/8)m⁴ + (15/4)m³ + O(m²) の数値確認
//
// 成分（K1936）:
//   A = 9·C(m,4)（4同列）
//   B = 36·Σ_s N_s²（2+2対和一致・N_s = #{0≤a<b≤m−1: a+b=s}）
//   C = 3·C₂₃(m)（スライス2+1+1・K1934ランプ: mid8: X²+Y²=2D²−8・edge8: 2X²−Y²=D²+8）
//   E = 対角線2+1+1（mid16: X²+Y²=2D²−16・edge16: 2X²−Y²=D²+16・係数2/4）
//   F = 10(2m²−m)+72(m−2)+4N_C+8N_D+4N_E+8N_F（K1936/K1937）
//   h(D,X,Y) = (max(D,X,Y)+max(D,−X,−Y))/2
//
// 実行: node q33m_endtoend.js

const out = [];
const log = (s) => { out.push(s); console.log(s); };
let FAIL = 0;
const check = (cond, label) => { if (!cond) { FAIL++; log(`  !! FAIL: ${label}`); } };

// ---------- A ----------
const comb = (n, k) => { let r = 1; for (let i = 0; i < k; i++) r = r*(n-i)/(i+1); return Math.round(r); };
const A = (m) => 9*comb(m, 4);

// ---------- B: N_s と B₂ ----------
function Ns(m, s) {
  if (s < 1 || s > 2*m-3) return 0;
  return s <= m-1 ? Math.ceil(s/2) : m-1-Math.floor(s/2);
}
function B2direct(m) {
  let t = 0;
  for (let s = 1; s <= 2*m-3; s++) { const n = Ns(m, s); t += n*n; }
  return t;
}
// 擬多項式（r = floor(m/4)）: 導出: B₂ = 2S(m−2)+⌈(m−1)/2⌉², S(2t)=t(t+1)(2t+1)/3, S(2t+1)=S(2t)+(t+1)²
function B2poly(m) {
  const r = Math.floor(m/4);
  switch (m % 4) {
    case 0: return (32*r**3 - 12*r**2 + 4*r)/3;
    case 1: return (32*r**3 + 12*r**2 + 4*r)/3;
    case 2: return (32*r**3 + 36*r**2 + 16*r + 3)/3;
    case 3: return (32*r**3 + 60*r**2 + 40*r + 9)/3;
  }
}
const B = (m) => 36*B2poly(m);

// ---------- C₂₃ / E: ランプ計算 ----------
// mid: X²+Y²=2D²−c0（c0=8 or 16）・edge: 2X²−Y²=D²+c0
// D² = (X²+Y²+c0)/2 または 2X²−Y²−c0。h<m ⟹ |X|,|Y|,D ≤ 2m。
function rampCount(m, c0, coefMid, coefEdge) {
  let total = 0;
  const R = 2*m + 2;
  const isSq = (n) => { if (n < 0) return -1; const r = Math.round(Math.sqrt(n)); return r*r === n ? r : -1; };
  // mid: X²+Y² = 2D²−c0 → D² = (X²+Y²+c0)/2
  for (let X = -R; X <= R; X++) {
    const X2 = X*X;
    for (let Y = -R; Y <= R; Y++) {
      const s = X2 + Y*Y + c0;
      if (s % 2 !== 0) continue;
      const D = isSq(s/2);
      if (D < 2) continue; // D ≥ 2（mid）
      const h = (Math.max(D, X, Y) + Math.max(D, -X, -Y)) / 2;
      if (h < m) total += coefMid * (m - h);
    }
  }
  // edge: 2X²−Y² = D²+c0 → D² = 2X²−Y²−c0
  for (let X = -R; X <= R; X++) {
    const t = 2*X*X - c0;
    for (let Y = -R; Y <= R; Y++) {
      const D = isSq(t - Y*Y);
      if (D < 1) continue; // D ≥ 1（edge）
      const h = (Math.max(D, X, Y) + Math.max(D, -X, -Y)) / 2;
      if (h < m) total += coefEdge * (m - h);
    }
  }
  return total;
}
const C23 = (m) => rampCount(m, 8, 2, 4);   // (2,3,m) C型（スライス2枚分）
const Ediag = (m) => rampCount(m, 16, 2, 4); // (3,3,m) 対角線2本分

// ---------- F（K1936/K1937 ランプ公式） ----------
const genSeq = (f2, c, n) => { const s = [f2[0], f2[1]]; while (s.length < n) s.push(c*s[s.length-1] - s[s.length-2]); return s; };
const xC = genSeq([5, 19], 4, 60), uD = genSeq([2, 7], 4, 60), uF = genSeq([5, 49], 10, 60), wF = genSeq([2, 18], 10, 60);
const NC = (m) => (m > 2 ? 2*(m-2) : 0) + 4*xC.filter(s => s < m).reduce((t, s) => t + (m-s), 0);
const ND = (m) => 4*uD.filter(s => s < m).reduce((t, s) => t + (m-s), 0);
const NF = (m) => 2*wF.filter(s => s < m).reduce((t, s) => t + (m-s), 0) + 2*uF.filter(s => s < m).reduce((t, s) => t + (m-s), 0);
const NE = (m) => m*m + 2*Array.from({length: Math.ceil(m/4)}, (_, i) => i+1).reduce((t, k) => t + Math.max(0, m-4*k), 0);
const F = (m) => 10*(2*m*m - m) + 72*(m-2) + 4*NC(m) + 8*ND(m) + 4*NE(m) + 8*NF(m);

// ---------- 1. B₂ 擬多項式検証 ----------
log('=== 1. B₂(m) = Σ_s N_s² の擬多項式（mod 4・r=⌊m/4⌋）検証 ===');
log('  B₂(m) ≡ 0: (32r³−12r²+4r)/3 / ≡1: (32r³+12r²+4r)/3 /');
log('         ≡ 2: (32r³+36r²+16r+3)/3 / ≡3: (32r³+60r²+40r+9)/3');
{
  let bad = 0;
  for (let m = 1; m <= 2000; m++) if (B2direct(m) !== B2poly(m)) { bad++; if (bad <= 3) log(`  m=${m}: direct=${B2direct(m)} poly=${B2poly(m)}`); }
  log(`  m=1..2000: 違反 ${bad} 件`);
  check(bad === 0, 'B₂ 擬多項式');
}

// ---------- 2. C₂₃ ランプ vs 出版表（K1934 cm_ramp_23m.log・m=3..40） ----------
log('=== 2. C₂₃(m) ランプ計算 vs 出版表（m=3..40） ===');
{
  const pubC = [10,60,110,160,218,284,382,504,626,756,886,1040,1202,1380,1566,1776,2010,2260,2510,2800,3090,3388,3702,4024,4354,4684,5014,5352,5714,6100,6510,6936,7370,7820,8278,8752,9226,9708];
  let bad = 0;
  for (let m = 3; m <= 40; m++) {
    const c = C23(m);
    if (c !== pubC[m-3]) { bad++; if (bad <= 5) log(`  m=${m}: ramp=${c} pub=${pubC[m-3]}`); }
  }
  log(`  m=3..40: 違反 ${bad} 件（0なら本実装はK1934出版表と完全一致）`);
  check(bad === 0, 'C₂₃ 出版表照合');
}

// ---------- 3. end-to-end Q 再構成 vs 出版Q表（m=3..30） ----------
log('=== 3. Q(3,3,m) = A+B+3C₂₃+E+F の end-to-end 再構成（vs K1936出版表 m=3..30） ===');
{
  const pubQ = [468,1117,1981,3207,4775,6834,9526,12930,17062,22083,28051,35225,43665,53576,65076,78404,93704,111209,131001,153443,178603,206742,238098,272950,311514,354047,400799,452085];
  let bad = 0;
  log('  m : A        B        3C₂₃    E       F       Q再構成  Q出版');
  for (let m = 3; m <= 30; m++) {
    const a = A(m), b = B(m), c = 3*C23(m), e = Ediag(m), f = F(m);
    const q = a+b+c+e+f;
    const ok = q === pubQ[m-3];
    if (!ok) bad++;
    if (m <= 10 || !ok) log(`  ${m} : ${a} ${b} ${c} ${e} ${f} = ${q} vs ${pubQ[m-3]} ${ok?'OK':'NG!'}`);
  }
  log(`  m=3..30: 違反 ${bad} 件`);
  check(bad === 0, 'end-to-end Q再構成');
}

// ---------- 4. E成分の構造（ランプ点・啓動） ----------
log('=== 4. E(m)（対角線2+1+1）のランプ構造 ===');
{
  // E のランプ点（h値）を m=200 まで列挙（mid16/edge16 の (D,X,Y)）
  const m = 200, R = 2*m + 2, c0 = 16;
  const isSq = (n) => { if (n < 0) return -1; const r = Math.round(Math.sqrt(n)); return r*r === n ? r : -1; };
  const pts = [];
  for (let X = -R; X <= R; X++) for (let Y = -R; Y <= R; Y++) {
    const s = X*X + Y*Y + c0;
    if (s % 2 !== 0) continue;
    const D = isSq(s/2);
    if (D < 2) continue;
    const h = (Math.max(D, X, Y) + Math.max(D, -X, -Y)) / 2;
    if (h < m) pts.push({ type: 'mid', D, X, Y, h });
  }
  for (let X = -R; X <= R; X++) { const t = 2*X*X - c0;
    for (let Y = -R; Y <= R; Y++) {
      const D = isSq(t - Y*Y);
      if (D < 1) continue;
      const h = (Math.max(D, X, Y) + Math.max(D, -X, -Y)) / 2;
      if (h < m) pts.push({ type: 'edge', D, X, Y, h });
    }
  }
  const midPts = pts.filter(p => p.type === 'mid'), edgePts = pts.filter(p => p.type === 'edge');
  log(`  mid16 (X²+Y²=2D²−16): h<m=200 で ${midPts.length} 点・最小h: ${Math.min(...midPts.map(p=>p.h))}`);
  log(`  edge16 (2X²−Y²=D²+16): h<m=200 で ${edgePts.length} 点・最小h: ${Math.min(...edgePts.map(p=>p.h))}`);
  log(`  E(m) = 2·Σ_mid16 (m−h)⁺ + 4·Σ_edge16 (m−h)⁺（h は K1934 と同一の高さ関数）`);
  log(`  E(30) = ${Ediag(30)}（end-to-end 再構成から導かれる値: Q(30)−A−B−3C−F = 7424 と一致すべき）`);
  check(Ediag(30) === 7424, 'E(30) 導出値');
  // ΔE の段差サンプル
  let prev = 0;
  const jumps = [];
  for (let mm = 3; mm <= 60; mm++) { const d = Ediag(mm) - prev; if (d !== (mm === 3 ? d : (Ediag(mm-1)-Ediag(mm-2) || 0))) {} prev = Ediag(mm); }
  const dE = []; for (let mm = 4; mm <= 60; mm++) dE.push(Ediag(mm)-Ediag(mm-1));
  log(`  ΔE(m) m=4..60: ${dE.join(',')}`);
}

// ---------- 5. 漸近展開 ----------
log('=== 5. 漸近展開 Q(3,3,m) = (3/8)m⁴ + (15/4)m³ + O(m²) の数値確認 ===');
{
  for (const m of [100, 200, 500, 1000, 2000]) {
    const q = A(m) + B(m) + 3*C23(m) + Ediag(m) + F(m);
    const lead = (3/8)*m**4 + (15/4)*m**3;
    log(`  m=${m}: Q=${q} (Q−主2項)/m² = ${((q-lead)/m/m).toFixed(4)}`);
  }
  log('  （(Q−主2項)/m² が有界に留まれば O(m²) が数値裏付けされる）');
}

// ---------- 6. B₂ の主項と m³ 係数 ----------
log('=== 6. 成分別漸近（B₂ ~ m³/6 → 36B₂ ~ 6m³・A = (3/8)m⁴−(9/4)m³+…） ===');
{
  for (const m of [500, 2000]) {
    log(`  m=${m}: B₂/m³ = ${(B2poly(m)/m**3).toFixed(6)} (→1/6≈0.166667)・36B₂/m³ = ${(36*B2poly(m)/m**3).toFixed(4)} (→6)`);
  }
  log('  よって Q の m³ 係数 = −9/4 + 6 = 15/4（C₂₃・E・F は O(m²) 以下）');
}

log(FAIL === 0 ? '\nALL_CHECKS_PASS' : `\nFAILURES: ${FAIL}`);
if (FAIL !== 0) process.exitCode = 1;
require('fs').writeFileSync(__dirname + '/../output/q33m_endtoend.log', out.join('\n') + '\n');
