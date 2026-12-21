#!/usr/bin/env node
'use strict';
// safe27_construct.js — B(3,3,m) 列満杯(27点)安全配置の明示構成探索（K1940 Addendum）
//
// 観察: s(3,3,m) ≤ 27 は容量で常に成立（各縦列 ≤ 3石、4点同一縦直線禁止）。
//   よって高さ maxH の27点安全配置が1つ見つかれば、それを [0,m) に埋め込んで
//   s(3,3,m) = 27 ∀ m ≥ maxH+1 が従う（上界=容量、下界=構成）。
//   予算定理（sbound_33m.js, m ≥ 663）と独立・互いに補強する。
//
// 手法: 各列3石・高さ [0,H) の配置空間で局所探索（違反4点組数を最小化）。
//   違反計算は K1936 の5型分類の高速版:
//   (b) 2+2列: ペア和一致 / (c)(d) 2+1+1列: 8直線×二次条件 / (e) 4列: 480構造×解族条件
//   最終検証は独立2経路: 高速分類器と BigInt 幾何エンジンで全 C(27,4)=17550 組。
//
// 探索: H を小さい方から試み、成功した最小 H の構成を証拠として出力する。

const out = [];
const log = (s) => { out.push(s); console.log(s); };
let FAIL = 0;
const assert = (cond, msg) => { if (!cond) { FAIL++; log('  !! FAIL: ' + msg); } };

// ---------- 座標系 ----------
const colOf = (x, y) => 3 * x + y;
const XY = []; for (let x = 0; x < 3; x++) for (let y = 0; y < 3; y++) XY[colOf(x, y)] = [x, y];

const D4 = [
  (x, y) => [x, y], (x, y) => [y, 2 - x], (x, y) => [2 - x, 2 - y], (x, y) => [2 - y, x],
  (x, y) => [y, x], (x, y) => [2 - y, 2 - x], (x, y) => [2 - x, y], (x, y) => [x, 2 - y],
];

// ---------- 15 軌道（K1936） ----------
const ORBITS = [
  { name: 'unit',  cols: [[0,0],[0,1],[1,0],[1,1]], lam: 1,  mu: 1, condType: 'bc0' },
  { name: 'tiltA', cols: [[0,0],[0,1],[1,0],[1,2]], lam: 2,  mu: 1, condType: 'finite', q: (b,c) => b*(b+2*c) === -1 },
  { name: 'numC',  cols: [[0,0],[0,1],[1,0],[2,2]], lam: 2,  mu: 2, condType: 'pell',  q: (b,c) => b*b+4*b*c+c*c === -2 },
  { name: 'tiltB', cols: [[0,0],[0,1],[1,1],[1,2]], lam: 1,  mu: 1, condType: 'finite', q: (b,c) => b*c === -1 },
  { name: 'linG',  cols: [[0,0],[0,1],[1,1],[2,0]], lam: -2, mu: 2, condType: 'finite', q: (b,c) => (c-b)*(c-3*b) === -1 },
  { name: 'numF',  cols: [[0,0],[0,1],[1,2],[2,0]], lam: -4, mu: 2, condType: 'pell',  q: (b,c) => 10*b*b-8*b*c+c*c === 1 },
  { name: 'numD',  cols: [[0,0],[0,1],[1,2],[2,1]], lam: -3, mu: 2, condType: 'pell',  q: (b,c) => c*c-6*b*c+6*b*b === 1 },
  { name: 'numE',  cols: [[0,0],[0,1],[1,2],[2,2]], lam: -2, mu: 2, condType: 'numE' },
  { name: 'rectL', cols: [[0,0],[0,1],[2,0],[2,1]], lam: 1,  mu: 1, condType: 'bc0' },
  { name: 'linH',  cols: [[0,0],[0,1],[2,0],[2,2]], lam: 2,  mu: 1, condType: 'finite', q: (b,c) => b*(b+2*c) === -1 },
  { name: 'linI',  cols: [[0,0],[0,1],[2,1],[2,2]], lam: 1,  mu: 1, condType: 'finite', q: (b,c) => b*c === -1 },
  { name: 'zeroJ', cols: [[0,0],[0,2],[1,1],[2,1]], lam: -1, mu: 2, condType: 'zeroj', bScale: 2 },
  { name: 'sqM',   cols: [[0,0],[0,2],[2,0],[2,2]], lam: 1,  mu: 1, condType: 'bc0' },
  { name: 'zeroK', cols: [[0,0],[1,1],[1,2],[2,1]], lam: 3,  mu: -1, condType: 'zerok' },
  { name: 'diaN',  cols: [[0,1],[1,0],[1,2],[2,1]], lam: 1,  mu: 1, condType: 'bc0' },
];
const ORB_BY_NAME = {}; ORBITS.forEach(o => ORB_BY_NAME[o.name] = o);
const P4J = (k, c) => 64*k**4 - 120*k**3*c + 100*k*k*c*c - 44*k*c**3 + 8*c**4 - 56*k*c + 56*k*k + 20*c*c + 12;

// 4列構造（分類器と同一の構築）
const SET4_STRUCTS = {};
for (const orb of ORBITS) {
  for (const g of D4) {
    const colsByRole = orb.cols.map(([x, y]) => colOf(...g(x, y)));
    if (new Set(colsByRole).size !== 4) continue;
    const key = colsByRole.slice().sort((a,b)=>a-b).join(',');
    (SET4_STRUCTS[key] = SET4_STRUCTS[key] || []).push({ orbName: orb.name, lam: orb.lam, mu: orb.mu, condType: orb.condType, colsByRole });
  }
}
const ALL_STRUCTS = Object.values(SET4_STRUCTS).flat();
log(`4列構造数: ${ALL_STRUCTS.length}（4列組 ${Object.keys(SET4_STRUCTS).length}/126）`);

// 8直線（型(c)(d)用）
const LINES = [];
for (const line of [
  [[0,0],[0,1],[0,2]], [[1,0],[1,1],[1,2]], [[2,0],[2,1],[2,2]],
  [[0,0],[1,0],[2,0]], [[0,1],[1,1],[2,1]], [[0,2],[1,2],[2,2]],
  [[0,0],[1,1],[2,2]], [[0,2],[1,1],[2,0]],
]) {
  const idx = line.map(([x,y]) => colOf(x,y)).sort((a,b)=>a-b);
  const isSlice = (XY[idx[0]][0] === XY[idx[1]][0]) || (XY[idx[0]][1] === XY[idx[1]][1]);
  LINES.push({ cols: idx, mid: idx[1], s2: isSlice ? 8 : 16 });
}

// ---------- 高速分類器（全文面・検証用） ----------
const LINE3 = {};
for (const L of LINES) LINE3[L.cols.join(',')] = L.cols;
function classifyForbidden(pts) {
  const byCol = new Array(9).fill(null);
  let nCols = 0;
  for (const [c, h] of pts) { if (byCol[c] === null) { byCol[c] = [h]; nCols++; } else byCol[c].push(h); }
  if (nCols === 1) return true;
  if (nCols === 2) {
    let a = -1, b = -1;
    for (let c = 0; c < 9; c++) if (byCol[c] !== null) { if (a < 0) a = c; else b = c; }
    if (byCol[a].length !== 2 || byCol[b].length !== 2) return false;
    return (byCol[a][0] + byCol[a][1]) === (byCol[b][0] + byCol[b][1]);
  }
  if (nCols === 3) {
    let u = -1, j1 = -1, j2 = -1;
    for (let c = 0; c < 9; c++) {
      if (byCol[c] === null) continue;
      if (byCol[c].length === 2) u = c;
      else if (j1 < 0) j1 = c; else j2 = c;
    }
    if (u < 0) return false; // 3+1+... 不可能（4点3列なら必ず2+1+1）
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

// ---------- BigInt 幾何エンジン（独立検証経路） ----------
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

// ---------- 高速違反カウンタ（探索用・分類器と同値を最終検証で確認） ----------
// stones[c] = [h0,h1,h2]（昇順・相異）
function violationCount(stones) {
  let cnt = 0;
  // 型(b): 2+2列 — ペア和一致
  for (let a = 0; a < 9; a++) {
    const sa = stones[a];
    for (let b = a + 1; b < 9; b++) {
      const sb = stones[b];
      for (let i = 0; i < 2; i++) for (let j = i + 1; j < 3; j++) {
        const s1 = sa[i] + sa[j];
        for (let k = 0; k < 2; k++) for (let l = k + 1; l < 3; l++) if (s1 === sb[k] + sb[l]) cnt++;
      }
    }
  }
  // 型(c)(d): 2+1+1列 — 8直線×二次条件
  for (const L of LINES) {
    const [l0, l1, l2] = L.cols;
    for (const u of L.cols) {
      const su = stones[u];
      const others = L.cols.filter(c => c !== u);
      const [j1, j2] = others;
      for (let i = 0; i < 2; i++) for (let j = i + 1; j < 3; j++) {
        const A = su[i] + su[j], D = su[j] - su[i];
        const t1 = stones[j1], t2 = stones[j2];
        if (u === L.mid) {
          const rhs = 2*D*D - L.s2;
          for (let p = 0; p < 3; p++) { const c1 = 2*t1[p] - A; for (let q = 0; q < 3; q++) { const d1 = 2*t2[q] - A; if (c1*c1 + d1*d1 === rhs) cnt++; } }
        } else {
          const midCol = l1;
          const farCol = (j1 === midCol) ? j2 : j1;
          const ms = stones[midCol], fs = stones[farCol];
          const rhs = D*D + L.s2;
          for (let p = 0; p < 3; p++) { const c1 = 2*ms[p] - A; const c2 = c1*c1; for (let q = 0; q < 3; q++) { const d1 = 2*fs[q] - A; if (2*c2 - d1*d1 === rhs) cnt++; } }
        }
      }
    }
  }
  // 型(e): 4列 — 構造×解族条件
  for (const st of ALL_STRUCTS) {
    const c0 = st.colsByRole[0], c1 = st.colsByRole[1], c2 = st.colsByRole[2], c3 = st.colsByRole[3];
    const s0 = stones[c0], s1 = stones[c1], s2 = stones[c2], s3 = stones[c3];
    const lam = st.lam, mu = st.mu;
    const ct = st.condType;
    for (let i = 0; i < 3; i++) {
      const h1 = s0[i];
      for (let j = 0; j < 3; j++) {
        const db = s1[j] - h1;
        for (let k = 0; k < 3; k++) {
          const dc = s2[k] - h1;
          let hit = false;
          if (ct === 'bc0') hit = db * dc === 0;
          else if (ct === 'numE') hit = dc === db || dc === 3 * db;
          else if (ct === 'finite' || ct === 'pell') hit = ORB_BY_NAME[st.orbName].q(db, dc);
          else if (ct === 'zeroj') hit = db % 2 === 0 && P4J(db / 2, dc) === 0;
          if (hit && s3.includes(h1 + lam * db + mu * dc)) cnt++;
        }
      }
    }
  }
  return cnt;
}

// ---------- 局所探索 ----------
function mulberry32(seed) {
  let t = seed >>> 0;
  return function () {
    t += 0x6D2B79F5;
    let r = Math.imul(t ^ (t >>> 15), 1 | t);
    r ^= r + Math.imul(r ^ (r >>> 7), 61 | r);
    return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
  };
}

function randomConfig(H, rng) {
  const stones = [];
  for (let c = 0; c < 9; c++) {
    const hs = new Set();
    while (hs.size < 3) hs.add(Math.floor(rng() * H));
    stones.push([...hs].sort((a, b) => a - b));
  }
  return stones;
}

function search(H, seed, restarts, maxSteps, cand) {
  const rng = mulberry32(seed);
  for (let r = 0; r < restarts; r++) {
    const stones = randomConfig(H, rng);
    let v = violationCount(stones);
    let step = 0;
    while (v > 0 && step < maxSteps) {
      step++;
      let bestV = v, bestMove = null;
      for (let t = 0; t < cand; t++) {
        const c = Math.floor(rng() * 9);
        const idx = Math.floor(rng() * 3);
        let nh = Math.floor(rng() * H);
        if (stones[c].includes(nh)) { t--; continue; }
        const old = stones[c][idx];
        stones[c][idx] = nh;
        stones[c].sort((a, b) => a - b);
        const nv = violationCount(stones);
        if (nv < bestV) { bestV = nv; bestMove = [c, old, nh]; }
        // 戻す
        stones[c][stones[c].indexOf(nh)] = old;
        stones[c].sort((a, b) => a - b);
      }
      if (bestMove) {
        const [c, oldH, newH] = bestMove;
        stones[c][stones[c].indexOf(oldH)] = newH;
        stones[c].sort((a, b) => a - b);
        v = bestV;
      } else {
        // 行き詰まり: ランダムキック（1石ランダム移動）
        const c = Math.floor(rng() * 9);
        const idx = Math.floor(rng() * 3);
        let nh = Math.floor(rng() * H);
        let tries = 0;
        while (stones[c].includes(nh) && tries++ < 20) nh = Math.floor(rng() * H);
        if (!stones[c].includes(nh)) { stones[c][idx] = nh; stones[c].sort((a, b) => a - b); v = violationCount(stones); }
      }
    }
    if (v === 0) return { stones, steps: step, restart: r };
  }
  return null;
}

// ---------- 最終検証（独立2経路） ----------
function verifyWitness(stones) {
  const pts = [];
  for (let c = 0; c < 9; c++) {
    assert(stones[c].length === 3, `列${c}の石数≠3`);
    for (let i = 0; i < 3; i++) {
      assert(stones[c][i] >= 0, `列${c}に負の高さ`);
      pts.push([c, stones[c][i]]);
    }
  }
  assert(pts.length === 27, '石数≠27');
  let clsBad = 0, geoBad = 0, disagree = 0;
  for (let a = 0; a < 27; a++) for (let b = a + 1; b < 27; b++) for (let c = b + 1; c < 27; c++) for (let d = c + 1; d < 27; d++) {
    const quad = [pts[a], pts[b], pts[c], pts[d]];
    const f1 = classifyForbidden(quad);
    const big = quad.map(p => [BigInt(XY[p[0]][0]), BigInt(XY[p[0]][1]), BigInt(p[1])]);
    const f2 = forbidden4(big[0], big[1], big[2], big[3]);
    if (f1 !== f2) disagree++;
    if (f1) clsBad++;
    if (f2) geoBad++;
  }
  log(`  最終検証: 分類器違反=${clsBad} 幾何違反=${geoBad} 経路間不一致=${disagree}（全て0であるべき・C(27,4)=17550組）`);
  assert(clsBad === 0 && geoBad === 0 && disagree === 0, '検証失敗');
  return clsBad === 0 && geoBad === 0 && disagree === 0;
}

// ---------- メイン: H を昇順に試す ----------
log('=== safe27 構成探索: 各列3石・高さ [0,H) の27点安全配置 ===');
const HLIST = [6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 28, 32, 40, 48, 64, 96, 128, 200, 300, 662];
let witness = null, witnessH = null;
for (const H of HLIST) {
  const t0 = Date.now();
  const res = search(H, 20261209 + H, 5, 3000, 8);
  const dt = Date.now() - t0;
  if (res) {
    log(`H=${H}: 成功（restart=${res.restart} steps=${res.steps} ${dt}ms）`);
    witness = res.stones; witnessH = H;
    break;
  } else {
    log(`H=${H}: 失敗（5 restarts × 3000 steps, ${dt}ms）`);
  }
}
// 最初の成功Hより下を精密に探る（最小性は主張しない・参考値）
if (witness && witnessH > 6) {
  for (let H = witnessH - 1; H >= Math.max(6, witnessH - 6); H--) {
    const res = search(H, 777000 + H, 8, 3500, 8);
    if (res) { log(`精密化 H=${H}: 成功（steps=${res.steps}）`); witness = res.stones; witnessH = H; }
    else { log(`精密化 H=${H}: 失敗`); break; }
  }
}
if (witness) {
  let maxH = 0; for (const s of witness) maxH = Math.max(maxH, ...s);
  log(`>>> 証拠構成（高さ範囲 [0, ${maxH}]）:`);
  for (let c = 0; c < 9; c++) log(`  列${c} (x=${XY[c][0]},y=${XY[c][1]}): 高さ ${witness[c].join(', ')}`);
  verifyWitness(witness);
  log(`>>> 主張: s(3,3,m) = 27 ∀ m ≥ ${maxH + 1}（上界=容量27、下界=この構成の埋め込み）`);
  log(`    （参考: 予算定理の閾値 663。maxH+1 ≤ 663 なら本構成がより強い。）`);
} else {
  log('>>> H=662 でも構成未発見（探索予算不足の可能性）');
}
log(FAIL === 0 ? 'ALL_CHECKS_PASS' : `FAILED: ${FAIL}`);
require('fs').writeFileSync(__dirname + '/../output/safe27_construct.log', out.join('\n') + '\n');
