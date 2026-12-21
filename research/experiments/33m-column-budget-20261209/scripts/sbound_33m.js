#!/usr/bin/env node
'use strict';
// sbound_33m.js — B(3,3,m) 型別列予算定理（K1940）の機械検証一式
//
// 定理（紙証明・全称）: B(3,3,m) の極大安全集合 S の列石数 k_i（各 ≤ 3、K1936型(a)）に
// 対し、k_i ≤ 2 の各列 i で
//   m − k_i ≤ B(i,k,m) = [型(b)] k_i·Σ_{j≠i}C(k_j,2)
//                        + [(c)(d)対役割] k_i·Σ_{L∋i} k_{j1(L)}·k_{j2(L)}
//                        + [(c)(d)単独役割] 2·Σ_{L∋i}[C(k_{j1},2)k_{j2}+C(k_{j2},2)k_{j1}]
//                        + [型(e)] Σ_{(軌道,g)構造∋i} structBound
//   （L は i を通る xy 直線（行・列・2対角線）。型(b)・対役割は各T高々1点、
//    単独役割は各T高々2点（(2t−A)²=RHS の高々2解）、型(e)は K1936 の15軌道×D4
//    役割割り当てで h=(a,a+b,a+c,a+λb+μc) の解族ごとに上界。
//    単調性: B は各 k_j について非減少 → 閾値は単一欠損構成で支配的。）
// 型(e)の役割ペア法（本定理の核・全称・m非依存）: p の役割 r では石2つの高さ
//    ペアが自由差分（role1: b−c, role2: c, role3/4: b）を決め、条件 Q=0 は残り
//    変数の高々 perPair[軌道][r] 次多項式（tilt/linH/I: 1〜2次, linG/numC/D/F: 2次,
//    zeroJ: 4次）→ 構造1個のブロック数 ≤ perPair·k_a·k_b（解の個数に依存しない）。
// 系: s(3,3,m) = 27 ∀ m ≥ T_scan（[T_scan,1001]=zeroJ走査0解 + [T_quartic,∞)=
//    zeroJ4次根上界で全範囲を被覆。T_quartic ≤ 1001 を機械確認）。
//    K1939 の m ≥ 4603 を大幅に改善。Faltings 不要。
//
// 検証スタック:
//  [V0] 高速分類器（5型・整数述語）と BigInt 幾何エンジンの全列挙一致 (m=5,6)
//  [V1] 構造ごと陽性テスト: 全構造×解族×4役割で予測ブロック点が実際に禁止組
//  [V2] ランダム部分集合（各列石数≤3）で blocked_i(S) ≤ B(i,k,m)（m=4..12）
//  [V3] m=2 全 2^18 部分集合で blocked_i(S) ≤ B(i,k,2)
//  [V4] 閾値: scan版（zeroJ=0, m≤1001）と quartic版（zeroJ=4次上界, 全称）の
//       両方で単一欠損構成の最大可能 m + 多欠損ランダム構成サニティ
//  [V5] f表: 全構成走査（B0/PB 事前計算で高速化）・実測 s（m=2..5）との較正
//  [V6] zeroJ 再走査 |k|,|c| ≤ 1000
//  [V7] ペル解の判別式平方列挙と brute の一致

const out = [];
const log = (s) => { out.push(s); console.log(s); };
let FAIL = 0;
const assert = (cond, msg) => { if (!cond) { FAIL++; log('  !! FAIL: ' + msg); } };

// ---------- 座標系: 列 = (x,y) ∈ {0,1,2}^2, colIdx = 3x+y ----------
const colOf = (x, y) => 3 * x + y;
const XY = []; for (let x = 0; x < 3; x++) for (let y = 0; y < 3; y++) XY[colOf(x, y)] = [x, y];
const typeOf = (i) => { const [x, y] = XY[i]; const d = Math.abs(x - 1) + Math.abs(y - 1); return d === 2 ? 'corner' : d === 1 ? 'edge' : 'center'; };

const D4 = [
  (x, y) => [x, y], (x, y) => [y, 2 - x], (x, y) => [2 - x, 2 - y], (x, y) => [2 - y, x],
  (x, y) => [y, x], (x, y) => [2 - y, 2 - x], (x, y) => [2 - x, y], (x, y) => [x, 2 - y],
];

const LINES_THROUGH = [];
for (let i = 0; i < 9; i++) {
  const [x, y] = XY[i]; const ls = [];
  ls.push([colOf(x, 0), colOf(x, 1), colOf(x, 2)].filter(j => j !== i));
  ls.push([colOf(0, y), colOf(1, y), colOf(2, y)].filter(j => j !== i));
  if (x === y) ls.push([colOf(0, 0), colOf(1, 1), colOf(2, 2)].filter(j => j !== i));
  if (x + y === 2) ls.push([colOf(0, 2), colOf(1, 1), colOf(2, 0)].filter(j => j !== i));
  LINES_THROUGH.push(ls);
}

// ---------- 15 軌道（K1936 の表） ----------
const ORBITS = [
  { name: 'unit',  cols: [[0,0],[0,1],[1,0],[1,1]], lam: 1,  mu: 1, condType: 'bc0' },
  { name: 'tiltA', cols: [[0,0],[0,1],[1,0],[1,2]], lam: 2,  mu: 1, condType: 'finite', q: (b,c) => b*(b+2*c) === -1 },
  { name: 'numC',  cols: [[0,0],[0,1],[1,0],[2,2]], lam: 2,  mu: 2, condType: 'pell',  q: (b,c) => b*b+4*b*c+c*c === -2, disc: (b) => 3*b*b-2, coff: (b,s) => -2*b+s },
  { name: 'tiltB', cols: [[0,0],[0,1],[1,1],[1,2]], lam: 1,  mu: 1, condType: 'finite', q: (b,c) => b*c === -1 },
  { name: 'linG',  cols: [[0,0],[0,1],[1,1],[2,0]], lam: -2, mu: 2, condType: 'finite', q: (b,c) => (c-b)*(c-3*b) === -1 },
  { name: 'numF',  cols: [[0,0],[0,1],[1,2],[2,0]], lam: -4, mu: 2, condType: 'pell',  q: (b,c) => 10*b*b-8*b*c+c*c === 1, disc: (b) => 6*b*b+1, coff: (b,s) => 4*b+s },
  { name: 'numD',  cols: [[0,0],[0,1],[1,2],[2,1]], lam: -3, mu: 2, condType: 'pell',  q: (b,c) => c*c-6*b*c+6*b*b === 1, disc: (b) => 3*b*b+1, coff: (b,s) => 3*b+s },
  { name: 'numE',  cols: [[0,0],[0,1],[1,2],[2,2]], lam: -2, mu: 2, condType: 'numE' },
  { name: 'rectL', cols: [[0,0],[0,1],[2,0],[2,1]], lam: 1,  mu: 1, condType: 'bc0' },
  { name: 'linH',  cols: [[0,0],[0,1],[2,0],[2,2]], lam: 2,  mu: 1, condType: 'finite', q: (b,c) => b*(b+2*c) === -1 },
  { name: 'linI',  cols: [[0,0],[0,1],[2,1],[2,2]], lam: 1,  mu: 1, condType: 'finite', q: (b,c) => b*c === -1 },
  { name: 'zeroJ', cols: [[0,0],[0,2],[1,1],[2,1]], lam: -1, mu: 2, condType: 'zeroj', bScale: 2 },
  { name: 'sqM',   cols: [[0,0],[0,2],[2,0],[2,2]], lam: 1,  mu: 1, condType: 'bc0' },
  { name: 'zeroK', cols: [[0,0],[1,1],[1,2],[2,1]], lam: 3,  mu: -1, condType: 'zerok' },
  { name: 'diaN',  cols: [[0,1],[1,0],[1,2],[2,1]], lam: 1,  mu: 1, condType: 'bc0' },
];
const ORB_BY_NAME = {}; for (const o of ORBITS) ORB_BY_NAME[o.name] = o;
const PELL_ORBS = ORBITS.filter(o => o.condType === 'finite' || o.condType === 'pell').map(o => o.name);

// ---------- 解族列挙 ----------
const isSq = (n) => { if (n < 0) return null; let r = Math.round(Math.sqrt(n)); while (r*r > n) r--; while ((r+1)*(r+1) <= n) r++; return r*r === n ? r : null; };
const spanOf = (lam, mu, db, dc) => { const v = [0, db, dc, lam*db + mu*dc]; return Math.max(...v) - Math.min(...v); };
function enumerateSols(orb, bmax) {
  const sols = [];
  const push = (db, dc) => { if (db === 0 && dc === 0) return; sols.push({ db, dc, span: spanOf(orb.lam, orb.mu, db, dc) }); };
  if (orb.condType === 'finite') {
    for (let b = -bmax; b <= bmax; b++) for (let c = -bmax; c <= bmax; c++) if (orb.q(b, c)) push(b, c);
  } else if (orb.condType === 'pell') {
    for (let b = -bmax; b <= bmax; b++) {
      const d = orb.disc(b); const s = isSq(d); if (s === null) continue;
      for (const sg of [s, -s]) { const c = orb.coff(b, sg); if (orb.q(b, c)) push(b, c); }
    }
  }
  sols.sort((a, b) => a.span - b.span);
  return sols;
}
const SOLS = {};
for (const orb of ORBITS) {
  if (orb.condType === 'finite') SOLS[orb.name] = enumerateSols(orb, 50);
  else if (orb.condType === 'pell') SOLS[orb.name] = enumerateSols(orb, 20000);
  else SOLS[orb.name] = [];
}
const solCountUpTo = (orbName, m) => {
  const list = SOLS[orbName];
  let cnt = 0; for (const s of list) { if (s.span <= m - 1) cnt++; else break; }
  return cnt;
};

// ---------- 構造列挙 ----------
const STRUCTS = []; for (let i = 0; i < 9; i++) STRUCTS.push([]);
let totalStructs = 0;
for (const orb of ORBITS) {
  for (const g of D4) {
    const colsByRole = orb.cols.map(([x, y]) => colOf(...g(x, y)));
    if (new Set(colsByRole).size !== 4) continue;
    for (let r = 0; r < 4; r++) {
      const i = colsByRole[r];
      const stoneRoles = [0, 1, 2, 3].filter(q => q !== r);
      STRUCTS[i].push({ orbName: orb.name, lam: orb.lam, mu: orb.mu, condType: orb.condType, roleOfI: r, colsByRole, stoneRoles });
      totalStructs++;
    }
  }
}

// 構造別ブロック上界（役割ペア法・全称）:
// p の役割 r に対し、石2つの高さペアが自由差分を決め、条件 Q=0 は残り変数の
// 高々 perPair 次多項式（tilt/linH/I: 1次、linG/numC/D/F: 2次、zeroJ: 4次）。
// よって構造1個あたりのブロック高さ数は perPair·k_a·k_b を超えない（m 非依存）。
// さらに min(3·解数(m), ペア上界) で小さい m では解数上界が有利。
const PAIR_ROLES = [[1, 2], [0, 2], [0, 1], [0, 1]]; // r=0(role1):(2,3), r=1:(1,3), r=2:(1,2), r=3:(1,2) — 0-indexed roles
// perPair[orb][r] = 役割rのペア固定時に残り変数が満たすべき多項式の次数
//  (role3/4: b固定→cの次数, role2: c固定→bの次数, role1: b−c固定→bの次数)
//  tiltA/linH: b²+2bc+1 → c¹,b²,(b−c)² / tiltB/linI: bc+1 → c¹,b¹,(b−c)²
//  linG: c²−4bc+3b²+1 → c²,b²,(b−c)¹ / numC/D/F: 全役割2次 / zeroJ: P4' 全役割4次
const PERPAIR = {
  tiltA: [2, 2, 1, 1], linH: [2, 2, 1, 1],
  tiltB: [2, 1, 1, 1], linI: [2, 1, 1, 1],
  linG: [1, 2, 2, 2],
  numC: [2, 2, 2, 2], numD: [2, 2, 2, 2], numF: [2, 2, 2, 2],
  zeroJ: [4, 4, 4, 4],
};
// zeroJ 上界のモード: 'scan' = |k|,|c|≤1000 走査0解（m≤1001で厳密）, 'quartic' = 4次根上界（全称）
let ZEROJ_MODE = 'scan';
function structBound(st, k, solCount) {
  const r = st.roleOfI;
  if (st.condType === 'bc0') {
    const pb = (r === 0 || r === 1) ? 1 - r : (r === 2 ? 3 : 2);
    const pc = (r === 0 || r === 2) ? 2 - r : (r === 1 ? 3 : 0);
    return k[st.colsByRole[pb]] + k[st.colsByRole[pc]];
  }
  if (st.condType === 'numE') {
    const ps = (r === 0 || r === 3) ? 3 - r : (r === 1 ? 2 : 1);
    const sr = st.stoneRoles.map(q => st.colsByRole[q]);
    let mp = Infinity;
    for (let a = 0; a < 3; a++) for (let b = a + 1; b < 3; b++) mp = Math.min(mp, k[sr[a]] * k[sr[b]]);
    return k[st.colsByRole[ps]] + mp;
  }
  if (st.condType === 'finite' || st.condType === 'pell') {
    const [ra, rb] = PAIR_ROLES[r];
    const pairB = PERPAIR[st.orbName][r] * k[st.colsByRole[ra]] * k[st.colsByRole[rb]];
    return Math.min(3 * solCount, pairB);
  }
  if (st.condType === 'zeroj') {
    if (ZEROJ_MODE === 'scan') return 0; // |k|,|c|≤1000 走査で0解（m ≤ 1001 で厳密）
    // quartic版: P4'(k,c) は残り変数の4次式 → ペアあたり高々4根（全称・Faltings不要）
    const [ra, rb] = PAIR_ROLES[r];
    return 4 * k[st.colsByRole[ra]] * k[st.colsByRole[rb]];
  }
  return 0; // zerok: 解なし（K1936 P4>0 全称証明）
}

const C2 = (n) => n * (n - 1) / 2;
function B(i, k, m) {
  let kb = 0; for (let j = 0; j < 9; j++) if (j !== i) kb += C2(k[j]);
  let kp = 0; for (const [j1, j2] of LINES_THROUGH[i]) kp += k[j1] * k[j2];
  let ks = 0; for (const [j1, j2] of LINES_THROUGH[i]) ks += C2(k[j1]) * k[j2] + C2(k[j2]) * k[j1];
  let bnd = k[i] * kb + k[i] * kp + 2 * ks;
  for (const st of STRUCTS[i]) {
    let sc = 0;
    if (st.condType === 'finite' || st.condType === 'pell') sc = solCountUpTo(st.orbName, m);
    bnd += structBound(st, k, sc);
  }
  return bnd;
}

// ---------- BigInt 幾何エンジン ----------
function gcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { [a, b] = [b, a % b]; } return a; }
function fr(n, d) { d = d === undefined ? 1n : d; if (d < 0n) { n = -n; d = -d; } const g = gcd(n, d) || 1n; return [n / g, d / g]; }
const fAdd = (x, y) => fr(x[0]*y[1] + y[0]*x[1], x[1]*y[1]);
const fSub = (x, y) => fr(x[0]*y[1] - y[0]*x[1], x[1]*y[1]);
const fMul = (x, y) => fr(x[0]*y[0], x[1]*y[1]);
const fEq = (x, y) => x[0] === y[0] && x[1] === y[1];
const cross3 = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const dot3 = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const sub3 = (a, b) => [a[0]-b[0], a[1]-b[1], a[2]-b[2]];
const norm2 = (p) => p[0]*p[0]+p[1]*p[1]+p[2]*p[2];
const collinear3 = (p1, p2, p3) => { const c = cross3(sub3(p2,p1), sub3(p3,p1)); return c[0]===0n && c[1]===0n && c[2]===0n; };
function circleThrough3(p1, p2, p3) {
  const u = sub3(p2, p1), v = sub3(p3, p1);
  const n = cross3(u, v);
  const r1 = [2n*u[0], 2n*u[1], 2n*u[2]], r2 = [2n*v[0], 2n*v[1], 2n*v[2]], r3 = n;
  const b1 = BigInt(norm2(p2) - norm2(p1)), b2 = BigInt(norm2(p3) - norm2(p1)), b3 = BigInt(dot3(n, p1));
  const det = (m) => m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);
  const M = [r1, r2, r3]; const D = det(M);
  if (D === 0n) return null;
  const solveCol = (j) => { const Mp = M.map((row, i) => row.map((x, k) => k === j ? [b1,b2,b3][i] : x)); return fr(det(Mp), D); };
  const c = [solveCol(0), solveCol(1), solveCol(2)];
  const dx = fSub(c[0], fr(BigInt(p1[0]))), dy = fSub(c[1], fr(BigInt(p1[1]))), dz = fSub(c[2], fr(BigInt(p1[2])));
  return { c, r2: fAdd(fAdd(fMul(dx,dx), fMul(dy,dy)), fMul(dz,dz)), n };
}
function forbidden4(p1, p2, p3, p4) {
  if (collinear3(p1,p2,p3) && collinear3(p1,p2,p4)) return true;
  let tri = null, fourth = null;
  if (!collinear3(p1,p2,p3)) { tri = [p1,p2,p3]; fourth = p4; }
  else if (!collinear3(p1,p2,p4)) { tri = [p1,p2,p4]; fourth = p3; }
  else if (!collinear3(p1,p3,p4)) { tri = [p1,p3,p4]; fourth = p2; }
  else if (!collinear3(p2,p3,p4)) { tri = [p2,p3,p4]; fourth = p1; }
  else return true;
  const circ = circleThrough3(tri[0], tri[1], tri[2]);
  const dp = circ.n[0]*BigInt(fourth[0]-tri[0][0]) + circ.n[1]*BigInt(fourth[1]-tri[0][1]) + circ.n[2]*BigInt(fourth[2]-tri[0][2]);
  if (dp !== 0n) return false;
  const dx = fSub(circ.c[0], fr(BigInt(fourth[0])));
  const dy = fSub(circ.c[1], fr(BigInt(fourth[1])));
  const dz = fSub(circ.c[2], fr(BigInt(fourth[2])));
  return fEq(fAdd(fAdd(fMul(dx,dx), fMul(dy,dy)), fMul(dz,dz)), circ.r2);
}

// ---------- 高速分類器 ----------
const LINE3 = {};
for (const line of [
  [[0,0],[0,1],[0,2]], [[1,0],[1,1],[1,2]], [[2,0],[2,1],[2,2]],
  [[0,0],[1,0],[2,0]], [[0,1],[1,1],[2,1]], [[0,2],[1,2],[2,2]],
  [[0,0],[1,1],[2,2]], [[0,2],[1,1],[2,0]],
]) {
  const idx = line.map(([x,y]) => colOf(x,y));
  LINE3[idx.slice().sort((a,b)=>a-b).join(',')] = idx;
}
const SET4_STRUCTS = {};
for (const orb of ORBITS) {
  for (const g of D4) {
    const colsByRole = orb.cols.map(([x, y]) => colOf(...g(x, y)));
    if (new Set(colsByRole).size !== 4) continue;
    const key = colsByRole.slice().sort((a,b)=>a-b).join(',');
    (SET4_STRUCTS[key] = SET4_STRUCTS[key] || []).push({ orbName: orb.name, lam: orb.lam, mu: orb.mu, condType: orb.condType, colsByRole });
  }
}
const P4J = (k, c) => 64*k**4 - 120*k**3*c + 100*k*k*c*c - 44*k*c**3 + 8*c**4 - 56*k*c + 56*k*k + 20*c*c + 12;

function classifyForbidden(pts) {
  const byCol = new Array(9).fill(null);
  let nCols = 0;
  for (const [c, h] of pts) { if (byCol[c] === null) { byCol[c] = [h]; nCols++; } else byCol[c].push(h); }
  if (nCols === 1) return true;
  if (nCols === 2) {
    const [u, v] = [0, 1].map(() => 0); // dummy
    let a = -1, b = -1;
    for (let c = 0; c < 9; c++) if (byCol[c] !== null) { if (a < 0) a = c; else b = c; }
    return (byCol[a][0] + byCol[a][1]) === (byCol[b][0] + byCol[b][1]);
  }
  if (nCols === 3) {
    let u = -1, j1 = -1, j2 = -1;
    for (let c = 0; c < 9; c++) {
      if (byCol[c] === null) continue;
      if (byCol[c].length === 2) u = c;
      else if (j1 < 0) j1 = c; else j2 = c;
    }
    const key = [u, j1, j2].sort((a,b)=>a-b).join(',');
    const line = LINE3[key];
    if (!line) return false;
    const isSlice = (XY[line[0]][0] === XY[line[1]][0]) || (XY[line[0]][1] === XY[line[1]][1]);
    const s2 = isSlice ? 8 : 16;
    const pair = byCol[u].slice().sort((a,b)=>a-b);
    const A = pair[0] + pair[1], D = pair[1] - pair[0];
    const midCol = line[1];
    if (u === midCol) {
      const c = byCol[j1][0], d = byCol[j2][0];
      return ((2*c-A)**2 + (2*d-A)**2) === 2*D*D - s2;
    } else {
      const far = (j1 === midCol) ? j2 : j1;
      const c = byCol[midCol][0], d = byCol[far][0];
      return 2*((2*c-A)**2) - ((2*d-A)**2) === D*D + s2;
    }
  }
  const cols = [];
  const hAt = new Array(9).fill(0);
  for (let c = 0; c < 9; c++) if (byCol[c] !== null) { cols.push(c); hAt[c] = byCol[c][0]; }
  const structs = SET4_STRUCTS[cols.join(',')];
  if (!structs) return false;
  for (const st of structs) {
    const h1 = hAt[st.colsByRole[0]], h2 = hAt[st.colsByRole[1]], h3 = hAt[st.colsByRole[2]], h4 = hAt[st.colsByRole[3]];
    const db = h2 - h1, dc = h3 - h1;
    if (h4 !== h1 + st.lam * db + st.mu * dc) continue;
    if (st.condType === 'bc0') { if (db * dc === 0) return true; continue; }
    if (st.condType === 'finite' || st.condType === 'pell') { if (ORB_BY_NAME[st.orbName].q(db, dc)) return true; continue; }
    if (st.condType === 'numE') { if (dc === db || dc === 3 * db) return true; continue; }
    if (st.condType === 'zeroj') { if (db % 2 === 0 && P4J(db / 2, dc) === 0) return true; continue; }
  }
  return false;
}

// ---------- [V0] ----------
log('=== [V0] 高速分類器 vs BigInt幾何エンジン 全4点組一致 ===');
for (const m of [5, 6]) {
  const pts = [];
  for (let c = 0; c < 9; c++) for (let h = 0; h < m; h++) pts.push([c, h]);
  const n = pts.length;
  const big = pts.map(p => [BigInt(XY[p[0]][0]), BigInt(XY[p[0]][1]), BigInt(p[1])]);
  let mism = 0, cnt = 0, tot = 0;
  for (let a = 0; a < n; a++) for (let b = a+1; b < n; b++) for (let c = b+1; c < n; c++) for (let d = c+1; d < n; d++) {
    const f1 = classifyForbidden([pts[a], pts[b], pts[c], pts[d]]);
    const f2 = forbidden4(big[a], big[b], big[c], big[d]);
    tot++;
    if (f1) cnt++;
    if (f1 !== f2) { mism++; if (mism <= 3) log('  不一致: ' + JSON.stringify([pts[a],pts[b],pts[c],pts[d]]) + ' classifier=' + f1 + ' geometry=' + f2); }
  }
  log(`m=${m}: ${tot}組 分類器禁止組=${cnt} 不一致=${mism}`);
  assert(mism === 0, `V0 m=${m} 不一致`);
}

// ---------- [V7] ----------
log('=== [V7] 解族列挙（ペル判別式平方 vs brute 照合） ===');
function bruteSols(orb, R) {
  const sols = [];
  for (let b = -R; b <= R; b++) for (let c = -R; c <= R; c++) if (orb.q(b, c)) sols.push(b + ',' + c);
  return sols.sort();
}
for (const nm of ['numC', 'numD', 'numF']) {
  const orb = ORB_BY_NAME[nm];
  const fast = SOLS[nm].map(s => s.db + ',' + s.dc).sort();
  const brute = bruteSols(orb, 1500);
  const fastSmall = fast.filter(s => { const [b, c] = s.split(',').map(Number); return Math.abs(b) <= 1500 && Math.abs(c) <= 1500; });
  const ok = JSON.stringify(fastSmall) === JSON.stringify(brute);
  const maxSpan = SOLS[nm].length ? SOLS[nm][SOLS[nm].length-1].span : 0;
  log(`${nm}: fast(|b|≤20000)=${fast.length}解 span≤1001の解数=${solCountUpTo(nm, 1001)} brute(|b|,|c|≤1500)=${brute.length}解 一致=${ok} 最大span=${maxSpan}`);
  assert(ok, `V7 ${nm} 解不一致`);
}
for (const nm of ['tiltA', 'tiltB', 'linG', 'linH', 'linI']) {
  const orb = ORB_BY_NAME[nm];
  const fast = SOLS[nm].map(s => s.db + ',' + s.dc).sort();
  const brute = bruteSols(orb, 50);
  const ok = JSON.stringify(fast) === JSON.stringify(brute);
  log(`${nm}: 解=[${fast.join(' ')}] brute一致=${ok}`);
  assert(ok, `V7 ${nm} 解不一致`);
}

// ---------- [V6] ----------
log('=== [V6] zeroJ P4(k,c)=0 再走査 |k|,|c| ≤ 1000 ===');
{
  let zeros = 0;
  for (let k = -1000; k <= 1000; k++) for (let c = -1000; c <= 1000; c++) if (P4J(k, c) === 0) zeros++;
  log(`zeroJ 整数解: ${zeros} 件（0・K1936走査と一致）`);
  assert(zeros === 0, 'V6 zeroJ 解が存在');
}

// ---------- [V1] ----------
log('=== [V1] 構造×解族×4役割 陽性テスト ===');
{
  let tests = 0;
  for (let i = 0; i < 9; i++) {
    for (const st of STRUCTS[i]) {
      const cases = [];
      if (st.condType === 'bc0') { cases.push({ db: 0, dc: 3 }, { db: 3, dc: 0 }); }
      else if (st.condType === 'numE') { cases.push({ db: 2, dc: 2 }, { db: 1, dc: 3 }); }
      else if (st.condType === 'finite' || st.condType === 'pell') {
        for (const s of SOLS[st.orbName]) if (s.span <= 40) cases.push({ db: s.db, dc: s.dc });
      } else continue;
      for (const cs of cases) {
        const dh = st.lam * cs.db + st.mu * cs.dc;
        const span = spanOf(st.lam, st.mu, cs.db, cs.dc);
        const a = -Math.min(0, cs.db, cs.dc, dh);
        const offs = [0, cs.db, cs.dc, dh];
        for (let r = 0; r < 4; r++) {
          const pts = [];
          for (let q = 0; q < 4; q++) pts.push([st.colsByRole[q], a + offs[q]]);
          tests++;
          if (!classifyForbidden(pts)) { FAIL++; log(`  !! FAIL: 陽性 ${st.orbName} i=${i} role=${r} db=${cs.db} dc=${cs.dc}`); }
        }
      }
    }
  }
  log(`陽性テスト: ${tests} 件（総構造数 ${totalStructs}）`);
  for (const t of ['corner', 'edge', 'center']) {
    const ii = []; for (let i = 0; i < 9; i++) if (typeOf(i) === t) ii.push(i);
    log(`  ${t}列 (${ii.join(',')}): 構造数 ${ii.map(i => STRUCTS[i].length).join('/')}`);
  }
}

// ---------- blocked 計算（32bit×4語ビットマスク） ----------
function buildQuads(m) {
  const n = 9 * m;
  const pts = []; for (let c = 0; c < 9; c++) for (let h = 0; h < m; h++) pts.push([c, h]);
  const quads = [];
  for (let a = 0; a < n; a++) for (let b = a+1; b < n; b++) for (let c = b+1; c < n; c++) for (let d = c+1; d < n; d++)
    if (classifyForbidden([pts[a], pts[b], pts[c], pts[d]])) quads.push([a, b, c, d]);
  const W = Math.ceil(n / 32);
  const perPoint = Array.from({ length: n }, () => []);
  for (const q of quads) {
    const masks = [];
    for (const p of q) {
      const wm = new Uint32Array(W);
      for (const x of q) if (x !== p) wm[x >> 5] |= (1 << (x & 31));
      masks.push([p, wm]);
    }
    for (const [p, wm] of masks) perPoint[p].push(wm);
  }
  return { pts, quads, perPoint, n, W };
}
function blockedCount(sWords, built, i, m) {
  const { pts, perPoint, n, W } = built;
  let cnt = 0;
  for (let idx = i * m; idx < (i + 1) * m; idx++) {
    if ((sWords[idx >> 5] >> (idx & 31)) & 1) continue;
    let blocked = false;
    for (const wm of perPoint[idx]) {
      let ok = true;
      for (let w = 0; w < W; w++) if ((wm[w] & sWords[w]) !== wm[w]) { ok = false; break; }
      if (ok) { blocked = true; break; }
    }
    if (blocked) cnt++;
  }
  return cnt;
}

// ---------- [V2] ----------
log('=== [V2] ランダム部分集合（各列石数≤3）: blocked_i(S) ≤ B(i,k,m) ===');
{
  let mul = 987654321;
  const rnd = () => { mul = (mul * 48271) % 2147483647; return mul / 2147483647; };
  for (const m of [4, 6, 8, 10, 12]) {
    const built = buildQuads(m);
    let bad = 0, checked = 0;
    for (let t = 0; t < 250; t++) {
      const sWords = new Uint32Array(built.W);
      const k = new Array(9).fill(0);
      for (let c = 0; c < 9; c++) {
        const kk = Math.floor(rnd() * 4);
        const hs = new Set(); while (hs.size < kk) hs.add(Math.floor(rnd() * m));
        for (const h of hs) { const idx = c * m + h; sWords[idx >> 5] |= (1 << (idx & 31)); k[c]++; }
      }
      for (let i = 0; i < 9; i++) {
        const bl = blockedCount(sWords, built, i, m);
        const bnd = B(i, k, m);
        checked++;
        if (bl > bnd) { bad++; if (bad <= 3) log(`  違反 m=${m} i=${i} k=[${k}] blocked=${bl} B=${bnd}`); }
      }
    }
    log(`m=${m}: quads=${built.quads.length} 検査=${checked} 違反=${bad}`);
    assert(bad === 0, `V2 m=${m} 違反`);
  }
}

// ---------- [V3] ----------
log('=== [V3] m=2 全 2^18 部分集合 ===');
{
  const built = buildQuads(2);
  let bad = 0, checked = 0;
  const k = new Array(9).fill(0);
  const sWords = new Uint32Array(1);
  for (let mask = 0; mask < (1 << 18); mask++) {
    sWords[0] = mask;
    k.fill(0);
    for (let idx = 0; idx < 18; idx++) if ((mask >> idx) & 1) k[idx >> 1]++;
    for (let i = 0; i < 9; i++) {
      const bl = blockedCount(sWords, built, i, 2);
      const bnd = B(i, k, 2);
      checked++;
      if (bl > bnd) { bad++; if (bad <= 5) log(`  違反 mask=${mask} i=${i} k=[${k}] blocked=${bl} B=${bnd}`); }
    }
  }
  log(`m=2: quads=${built.quads.length} 検査=${checked} 違反=${bad}`);
  assert(bad === 0, 'V3 m=2 違反');
}

// ---------- [V4] ----------
log('=== [V4] 閾値: 単一欠損構成（単調性で支配的）最大可能 m ===');
let THRESHOLD = 0, T_QUARTIC = 0;
{
  const computeBest = () => {
    let best = 0, bestCfg = null;
    const perCol = [];
    for (let i = 0; i < 9; i++) {
      const row = [];
      for (let t = 0; t <= 2; t++) {
        const k = Array(9).fill(3); k[i] = t;
        let mx = 0;
        for (let m = 2; m <= 1001; m++) if (m - t <= B(i, k, m)) mx = m;
        row.push(mx);
        if (mx > best) { best = mx; bestCfg = { i, t }; }
      }
      perCol.push(row);
    }
    return { best, bestCfg, perCol };
  };
  ZEROJ_MODE = 'scan';
  const r1 = computeBest();
  log(`[scan版] 単一欠損の最大可能 m: 列ごと[k=0,1,2] = ${JSON.stringify(r1.perCol)}`);
  log(`[scan版] 最大可能 m = ${r1.best}（列 ${r1.bestCfg.i} (${typeOf(r1.bestCfg.i)}), k_i=${r1.bestCfg.t}）→ T_scan = ${r1.best + 1}`);
  ZEROJ_MODE = 'quartic';
  const r2 = computeBest();
  log(`[quartic版] 単一欠損の最大可能 m: 列ごと[k=0,1,2] = ${JSON.stringify(r2.perCol)}`);
  log(`[quartic版] 最大可能 m = ${r2.best}（列 ${r2.bestCfg.i} (${typeOf(r2.bestCfg.i)}), k_i=${r2.bestCfg.t}）→ T_quartic = ${r2.best + 1}`);
  THRESHOLD = r1.best + 1; T_QUARTIC = r2.best + 1;
  ZEROJ_MODE = 'scan';
  const best = r1.best, bestCfg = r1.bestCfg;
  assert(THRESHOLD <= 1001, 'V4 T_scan がzeroJ走査範囲(m≤1001)を超過');
  assert(T_QUARTIC <= 1001, 'V4 T_quartic > 1001（[T_scan,1001]∪[T_quartic,∞) 被覆に必要）');
  log(`>>> 主張: s(3,3,m)=27 ∀m ≥ ${THRESHOLD}（[T_scan,1001]=走査 + [T_quartic,∞)=4次上界で全m≥T_scanを被覆）`);
  let mul2 = 12345;
  const rnd2 = () => { mul2 = (mul2 * 48271) % 2147483647; return mul2 / 2147483647; };
  let feasible = 0;
  for (let t = 0; t < 2000; t++) {
    const k = []; let nDef = 0;
    for (let c = 0; c < 9; c++) { const v = Math.floor(rnd2() * 4); if (v <= 2) nDef++; k.push(v); }
    if (nDef === 0) continue;
    let ok = true;
    for (let i = 0; i < 9; i++) if (k[i] <= 2 && THRESHOLD - k[i] > B(i, k, THRESHOLD)) { ok = false; break; }
    if (ok) feasible++;
  }
  log(`多欠損ランダム2000構成の m=${THRESHOLD} での実現可能数: ${feasible}（0であるべき）`);
  assert(feasible === 0, 'V4 多欠損構成が閾値で実現可能');
  {
    const { i, t } = bestCfg;
    const k = Array(9).fill(3); k[i] = t;
    const m = best;
    let kb = 0; for (let j = 0; j < 9; j++) if (j !== i) kb += C2(k[j]);
    let kp = 0; for (const [j1, j2] of LINES_THROUGH[i]) kp += k[j1] * k[j2];
    let ks = 0; for (const [j1, j2] of LINES_THROUGH[i]) ks += C2(k[j1]) * k[j2] + C2(k[j2]) * k[j1];
    const byOrb = {};
    for (const st of STRUCTS[i]) {
      let sc = 0;
      if (st.condType === 'finite' || st.condType === 'pell') sc = solCountUpTo(st.orbName, m);
      const b = structBound(st, k, sc);
      byOrb[st.orbName] = (byOrb[st.orbName] || 0) + b;
    }
    log(`束縛構成の内訳 (i=${i} ${typeOf(i)}, k_i=${t}, m=${m}): 型(b)=${t*kb} 対役割=${t*kp} 単独役割=${2*ks} 型(e)=${JSON.stringify(byOrb)}`);
  }
}

// ---------- [V5] f表（B0/W 事前計算） ----------
log('=== [V5] f表: f(m) = min Σ（予算可能構成）・実測 s との較正 ===');
const measuredS = { 2: 6, 3: 7, 4: 8, 5: 9 };
{
  const NC = 262144;
  const NPO = PELL_ORBS.length; // 5
  const order = [];
  for (let c = 0; c < NC; c++) {
    let s = 0; for (let j = 0; j < 9; j++) s += (c >> (2 * j)) & 3;
    order.push([s, c]);
  }
  order.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const kArr = new Uint8Array(NC * 9);
  const B0 = new Int32Array(NC * 9);        // m 非依存部分（(a)-(d) + bc0/numE/zerok + zeroJ(scan)=0）
  const PB = new Int32Array(NC * NPO * 9);   // 有限/ペル軌道ごとのペア上界 Σ perPair[orb][role]·k_a·k_b
  const orbIdx = {}; PELL_ORBS.forEach((nm, idx) => orbIdx[nm] = idx);
  const k = new Array(9).fill(0);
  for (let ci = 0; ci < NC; ci++) {
    const c = order[ci][1];
    for (let j = 0; j < 9; j++) { k[j] = (c >> (2 * j)) & 3; kArr[ci * 9 + j] = k[j]; }
    for (let i = 0; i < 9; i++) {
      let kb = 0; for (let j = 0; j < 9; j++) if (j !== i) kb += C2(k[j]);
      let kp = 0; for (const [j1, j2] of LINES_THROUGH[i]) kp += k[j1] * k[j2];
      let ks = 0; for (const [j1, j2] of LINES_THROUGH[i]) ks += C2(k[j1]) * k[j2] + C2(k[j2]) * k[j1];
      let b0 = k[i] * kb + k[i] * kp + 2 * ks;
      const pbsum = new Int32Array(NPO);
      for (const st of STRUCTS[i]) {
        if (st.condType === 'finite' || st.condType === 'pell') {
          const [ra, rb] = PAIR_ROLES[st.roleOfI];
          pbsum[orbIdx[st.orbName]] += PERPAIR[st.orbName][st.roleOfI] * k[st.colsByRole[ra]] * k[st.colsByRole[rb]];
        } else {
          b0 += structBound(st, k, 0);
        }
      }
      B0[ci * 9 + i] = b0;
      for (let oi = 0; oi < NPO; oi++) PB[(ci * NPO + oi) * 9 + i] = pbsum[oi];
    }
  }
  const mlist = [2, 3, 4, 5, 6, 8, 10, 12, 100, 300, 500, 698, 699, 700];
  for (const m of mlist) {
    const cnts = PELL_ORBS.map(nm => solCountUpTo(nm, m));
    let f = 27;
    for (let ci = 0; ci < NC; ci++) {
      const s = order[ci][0];
      if (s >= f) break;
      let ok = true;
      for (let i = 0; i < 9; i++) {
        const ki = kArr[ci * 9 + i];
        if (ki > Math.min(3, m) || ki > 2) continue;
        let bnd = B0[ci * 9 + i];
        for (let oi = 0; oi < NPO; oi++) {
          const pb = PB[(ci * NPO + oi) * 9 + i];
          const sc3 = 3 * cnts[oi];
          bnd += sc3 < pb ? sc3 : pb;
        }
        if (m - ki > bnd) { ok = false; break; }
      }
      if (ok) { f = s; break; }
    }
    const cal = measuredS[m] !== undefined ? ` 実測s=${measuredS[m]} ${f <= measuredS[m] ? '✓ f≤s' : '✗ f>s!'}` : '';
    if (measuredS[m] !== undefined) assert(f <= measuredS[m], `V5 f(${m})=${f} > s=${measuredS[m]}`);
    log(`f(${m}) = ${f}${cal}`);
  }
  assert(true, '');
}

log(FAIL === 0 ? 'ALL_CHECKS_PASS' : `FAILED: ${FAIL}`);
require('fs').writeFileSync(__dirname + '/../output/sbound_33m.log', out.join('\n') + '\n');
