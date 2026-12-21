// rwit.js — s(2,2,m) 証人のランダム化探索（s11高速レーン _s11g・2026-12-09）
//
// K1931（列構成予算補題・証明済み）により s(2,2,m) ≥ f(m)。f(m)=σ のとき
// サイズ σ の極大安全集合（証人）を1個見つければ s(2,2,m)=σ が確定する
// （負探索不要）。決定論的 DFS（s22m_mid.js scan）は証人が希疏な m で
// 全域に近い時間を要するため、不足（未ブロック空点数）最小化の
// 反復局所探索（iterated local search）で証人を直接狙う。
//
// モデル・幾何述語は s22m_mid.js（m=10 公表 census 全サイズ較正済み）と同一実装:
//   安全 = (S1) 列間 pairsums 互いに素 + (S3) 4列共通高さなし + (S4) 傾き矩形禁止
//   極大 = 各列の各空点が (Ba) k=3 / (Bb) t=b+c−a / (Bc1) 正方形 / (Bc2)(Bc3) 傾き矩形 でブロック
// 発見した証人は幾何述語（collinear4 || concyclic4Exact・BigInt）で安全・極大を独立検証。
//
// 使用法: node rwit.js M SIGMA BUDGET_SECONDS
// 出力: RWIT m=M sigma=SIGMA cfg=... geom=VERIFIED witness=[...] または NONE
'use strict';

// ---------- 幾何述語（s22m_mid.js と同一・verbatim） ----------
const sub = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const cross3 = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const zero3 = (u) => u[0]===0 && u[1]===0 && u[2]===0;
function collinear4(p1, p2, p3, p4) {
  const u = sub(p2, p1);
  return zero3(cross3(u, sub(p3, p1))) && zero3(cross3(u, sub(p4, p1)));
}
function coplanar4(p1, p2, p3, p4) {
  return dot(cross3(sub(p2,p1), sub(p3,p1)), sub(p4,p1)) === 0;
}
function concyclic4Exact(p1, p2, p3, p4) {
  if (!coplanar4(p1,p2,p3,p4)) return false;
  const pts = [p1,p2,p3,p4];
  for (let i = 0; i < 4; i++)
    if (zero3(cross3(sub(pts[(i+1)%4], pts[i]), sub(pts[(i+2)%4], pts[i])))) return false;
  const u = sub(p2,p1), v = sub(p3,p1), t = sub(p4,p1);
  const uu = BigInt(dot(u,u)), vv = BigInt(dot(v,v)), uv = BigInt(dot(u,v));
  const tt = BigInt(dot(t,t)), tu = BigInt(dot(t,u)), tv = BigInt(dot(t,v));
  const det = 4n * (uu * vv - uv * uv);
  const alphaN = 2n * vv * (uu - uv), betaN = 2n * uu * (vv - uv);
  return tt * det - 2n * (alphaN * tu + betaN * tv) === 0n;
}
function forbidden(p1, p2, p3, p4) {
  return collinear4(p1,p2,p3,p4) || concyclic4Exact(p1,p2,p3,p4);
}

// ---------- 列構造（s22m_mid.js と同一） ----------
const COLS = ['00','01','10','11'];
const P1 = [1, 0, 3, 2];
const P2 = [2, 3, 0, 1];
const DIAG = [3, 2, 1, 0];
const XOTHER = [[2,3],[2,3],[0,1],[0,1]];
const YOTHER = [[1,3],[0,2],[1,3],[0,2]];
const C = (n, r) => { let x = 1; for (let i = 0; i < r; i++) x = x * (n - i) / (i + 1); return x; };
function configMaxM(k) {
  let bound = Infinity;
  for (let i = 0; i < 4; i++) {
    if (k[i] === 3) continue;
    let pairSum = 0;
    for (let j = 0; j < 4; j++) if (j !== i) pairSum += C(k[j], 2);
    const Bi = k[i] === 0 ? (k[P1[i]] + k[P2[i]]) : k[i] * pairSum + k[P1[i]] + k[P2[i]];
    bound = Math.min(bound, k[i] + Bi);
  }
  return bound;
}
const popcount = (x) => { let c = 0; while (x) { x &= x - 1; c++; } return c; };

// ---------- モデル（較正済み実装と同一ロジック） ----------
function masksOf(colsArr) {
  const masks = [0,0,0,0];
  for (let i = 0; i < 4; i++) for (const t of colsArr[i]) masks[i] |= (1 << t);
  return masks;
}
function safeModel(colsArr) {
  for (let a = 0; a < 4; a++) for (let b = a+1; b < 4; b++) {
    const A = colsArr[a], B = colsArr[b];
    for (let x = 0; x < A.length; x++) for (let y = x+1; y < A.length; y++)
      for (let u = 0; u < B.length; u++) for (let v = u+1; v < B.length; v++)
        if (A[x] + A[y] === B[u] + B[v]) return false;
  }
  const masks = masksOf(colsArr);
  if (masks[0] & masks[1] & masks[2] & masks[3]) return false;
  const cx0 = masks[0] & masks[1], cx1 = masks[2] & masks[3];
  if (cx0 && cx1 && cx0 !== cx1) return false;
  const cy0 = masks[0] & masks[2], cy1 = masks[1] & masks[3];
  if (cy0 && cy1 && cy0 !== cy1) return false;
  return true;
}
// 不足 = 未ブロック空点数（モデル）。極大 ⟺ 不足 0。
function deficitOf(colsArr, m) {
  const masks = masksOf(colsArr);
  const full = (1 << m) - 1;
  let def = 0;
  const perCol = [0,0,0,0];
  for (let i = 0; i < 4; i++) {
    if (colsArr[i].length === 3) continue; // Ba: k=3 は全空点ブロック
    const Si = colsArr[i];
    let bmask = 0;
    for (let j = 0; j < 4; j++) {
      if (j === i) continue;
      const Sj = colsArr[j];
      for (let a = 0; a < Sj.length; a++) for (let b = a+1; b < Sj.length; b++) {
        const p = Sj[a] + Sj[b];
        for (const aa of Si) { const v = p - aa; if (v >= 0 && v < m) bmask |= (1 << v); }
      }
    }
    bmask |= masks[P1[i]] & masks[P2[i]] & masks[DIAG[i]];
    if (masks[XOTHER[i][0]] & masks[XOTHER[i][1]]) bmask |= masks[P1[i]];
    if (masks[YOTHER[i][0]] & masks[YOTHER[i][1]]) bmask |= masks[P2[i]];
    perCol[i] = popcount(full & ~masks[i] & ~bmask);
    def += perCol[i];
  }
  return { def, perCol };
}

// ---------- 幾何検証（s22m_mid.js と同一・verbatim） ----------
function verifyWitnessGeometric(colsArr, m) {
  const pts = [];
  for (let i = 0; i < 4; i++) for (const t of colsArr[i]) pts.push([+COLS[i][0], +COLS[i][1], t]);
  const n = pts.length;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++)
    for (let a = j+1; a < n; a++) for (let b = a+1; b < n; b++)
      if (forbidden(pts[i], pts[j], pts[a], pts[b])) return { ok: false, why: 'unsafe' };
  for (let ci = 0; ci < 4; ci++) {
    const x = +COLS[ci][0], y = +COLS[ci][1];
    for (let t = 0; t < m; t++) {
      if (colsArr[ci].includes(t)) continue;
      const q = [x, y, t];
      let blocked = false;
      for (let i = 0; i < n && !blocked; i++) for (let j = i+1; j < n && !blocked; j++)
        for (let a = j+1; a < n && !blocked; a++)
          if (forbidden(q, pts[i], pts[j], pts[a])) blocked = true;
      if (!blocked) return { ok: false, why: 'unblocked:' + COLS[ci] + ':' + t };
    }
  }
  return { ok: true };
}

// ---------- 探索 ----------
const M = +process.argv[2];
const SIGMA = +process.argv[3];
const BUDGET_S = +process.argv[4] || 300;

function arrangementsOf(sigma, m) {
  const res = [];
  for (let a = 0; a <= 3; a++) for (let b = 0; b <= 3; b++) for (let c = 0; c <= 3; c++) for (let d = 0; d <= 3; d++) {
    if (a + b + c + d !== sigma) continue;
    const k = [a,b,c,d];
    // configMaxM は列の役割（P1/P2）に依存するため、multiset の重複順序もすべて保持する。
    res.push(k);
  }
  return res.filter(k => configMaxM(k) >= m);
}

function randInt(n) { return Math.floor(Math.random() * n); }
function shuffled(arr) {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) { const j = randInt(i+1); const t = a[i]; a[i] = a[j]; a[j] = t; }
  return a;
}
function randomSafe(k, m) {
  for (let attempt = 0; attempt < 200; attempt++) {
    const cols = [null, null, null, null];
    for (let i = 0; i < 4; i++) {
      const pool = shuffled(Array.from({length: m}, (_, t) => t)).slice(0, k[i]).sort((x,y)=>x-y);
      cols[i] = pool;
    }
    if (safeModel(cols)) return cols;
  }
  return null;
}

const t0 = Date.now();
const cfgs = arrangementsOf(SIGMA, M);
console.log('RWIT-START m=' + M + ' sigma=' + SIGMA + ' budget=' + BUDGET_S + 's cfgs=' + cfgs.length);
let restarts = 0, bestDef = Infinity;
let cfgIdx = 0;
while ((Date.now() - t0) / 1000 < BUDGET_S) {
  const k = cfgs[cfgIdx % cfgs.length]; cfgIdx++;
  let cur = randomSafe(k, M);
  if (!cur) continue;
  restarts++;
  let { def } = deficitOf(cur, M);
  if (def < bestDef) { bestDef = def; console.log('RWIT-PROG restart=' + restarts + ' cfg=' + k.join(',') + ' bestDef=' + bestDef + ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)'); }
  let stall = 0;
  while (def > 0 && stall < 60 && (Date.now() - t0) / 1000 < BUDGET_S) {
    // 最不足列を狙った局所探索: 1石交換の最良改善（同値はランダム受理）
    const { perCol } = deficitOf(cur, M);
    let order = [0,1,2,3].sort((a,b) => perCol[b] - perCol[a]);
    let improved = false;
    for (const i of order) {
      const Si = cur[i];
      const cand = [];
      for (let idx = 0; idx < Si.length; idx++) {
        for (let t = 0; t < M; t++) {
          if (Si.includes(t)) continue;
          const trial = cur.map((c, ci) => ci === i ? Si.filter((_, x) => x !== idx).concat([t]).sort((x,y)=>x-y) : c);
          if (!safeModel(trial)) continue;
          const d = deficitOf(trial, M).def;
          cand.push({ trial, d });
        }
      }
      if (!cand.length) continue;
      cand.sort((a,b) => a.d - b.d);
      const best = cand[0];
      if (best.d <= def) {
        cur = best.trial;
        if (best.d < def) { def = best.d; stall = 0; improved = true; if (def < bestDef) { bestDef = def; console.log('RWIT-PROG restart=' + restarts + ' cfg=' + k.join(',') + ' bestDef=' + bestDef + ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)'); } break; }
        else { def = best.d; stall++; improved = true; break; } // 同値受理（plateau walk）
      }
    }
    if (!improved) {
      // 停滞: ランダム摂動（安全な2交換）
      for (let s = 0; s < 3; s++) {
        const i = randInt(4);
        const Si = cur[i];
        if (!Si.length) continue;
        const idx = randInt(Si.length);
        const t = randInt(M);
        if (Si.includes(t)) continue;
        const trial = cur.map((c, ci) => ci === i ? Si.filter((_, x) => x !== idx).concat([t]).sort((x,y)=>x-y) : c);
        if (safeModel(trial)) { cur = trial; break; }
      }
      stall++;
    }
  }
  if (def === 0) {
    const ver = verifyWitnessGeometric(cur, M);
    console.log('RWIT m=' + M + ' sigma=' + SIGMA + ' cfg=' + k.join(',') +
      ' geom=' + (ver.ok ? 'VERIFIED' : 'FAIL:' + ver.why) +
      ' witness=' + JSON.stringify(cur) + ' restarts=' + restarts +
      ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)');
    process.exit(ver.ok ? 0 : 2);
  }
}
console.log('RWIT m=' + M + ' sigma=' + SIGMA + ' NONE budget=' + BUDGET_S + 's restarts=' + restarts + ' bestDef=' + bestDef);
process.exit(1);