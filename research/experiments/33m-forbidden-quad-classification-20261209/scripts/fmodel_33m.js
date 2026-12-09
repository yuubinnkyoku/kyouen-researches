#!/usr/bin/env node
'use strict';
// fmodel_33m.js — B(3,3,m) 禁止4点組 F成分（4列分散）の完全計数モデルと全成分クロスチェック
//
// 【証明済みの構造】(symbolic_cond_33m.js で P4 = Q·R を厳密割算で確認・Rは正定値)
// 各一般位置4列組（D4軌道15個）について、高さ h=(a, a+b, a+c, a+λb+μc)（zeroJは b=2k）
// のとき共円 ⟺ Q_orbit(b,c) = 0。導出: 共円条件多項式
//   P4 = tt·(uu·vv−uv²) − vv·(uu−uv)·tu − uu·(vv−uv)·tv
// が Q·R と因数分解され、R は ℝ² 上正（例: 2(b²+c²+1)）。
//
// 軌道と条件（size = D4軌道内の4列組個数）:
//   unit  0,1,3,4 size4  λ=μ=1   Q: bc=0
//   tiltA 0,1,3,5 size8  λ=2,μ=1 Q: b(b+2c)=−1      R=2(b²+c²+1)
//   numC  0,1,3,8 size4  λ=μ=2   Q: b²+4bc+c²=−2    R=2(b²+c²+1)   (ペル型 x²−3y²=−2)
//   tiltB 0,1,4,5 size8  λ=μ=1   Q: bc=−1           R=2(b²+(b−c)²+1)
//   linG  0,1,4,6 size8  λ=−2,μ=2 Q: (c−b)(c−3b)=−1  R=同tiltB
//   numF  0,1,5,6 size8  λ=−4,μ=2 Q: 10b²−8bc+c²=1   R=2(b²+(2b−c)²+1) (ペル x²−6y²=1)
//   numD  0,1,5,7 size8  λ=−3,μ=2 Q: c²−6bc+6b²=1    R=同numF        (ペル x²−3y²=1)
//   numE  0,1,5,8 size4  λ=−2,μ=2 Q: (c−b)(c−3b)=0   R=同numF
//   rectL 0,1,6,7 size4  λ=μ=1   Q: bc=0
//   linH  0,1,6,8 size8  λ=2,μ=1 Q: b(b+2c)=−1      R=2(4b²+c²+4)
//   linI  0,1,7,8 size4  λ=μ=1   Q: bc=−1           R=2(4b²+(b−c)²+4)
//   zeroJ 0,2,4,7 size4  b=2k, λ=−1,μ=2: Q: P4'(k,c)=0（4次・整数解は |k|,|c|≤1000 で無し）
//   sqM   0,2,6,8 size1  λ=μ=1   Q: bc=0
//   zeroK 0,4,5,7 size4  λ=3,μ=−1 Q: P4>0 on ℝ²（証明済み・解無し）
//   diaN  1,3,5,7 size1  λ=μ=1   Q: bc=0
//
// N_orbit(m) = #{(a,b,c): Q=0, (a,a+b,a+c,a+λb+μc) ∈ [0,m)⁴} = Σ_{Q=0} max(0, m−span)
// F(m) = Σ size·N_orbit(m) = 10(2m²−m) + 72(m−2) + 4N_C + 8N_D + 4N_E + 8N_F
//
// モード:
//   xcheck  : m=3..12 F軌道別「モデル⟺幾何」双方向 + m=8..12 全成分（B/C/E幾何 vs 式）
//   table   : m=3..30 Q(3,3,m) 表（A/B/C/E式・Fモデル）
//   bigm    : m=31..60 Fモデルのみ（Pell解の寄与が現れる範囲）
//
// 実行: node fmodel_33m.js xcheck && node fmodel_33m.js table && node fmodel_33m.js bigm

// ---------- 幾何述語（quad_classify_33m.js と同一・較正済み） ----------
const sub = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const cross3 = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const zero3 = (u) => u[0]===0 && u[1]===0 && u[2]===0;
const collinear3 = (p, q, r) => zero3(cross3(sub(q,p), sub(r,p)));
function coplanar4(p1, p2, p3, p4) { return dot(cross3(sub(p2,p1), sub(p3,p1)), sub(p4,p1)) === 0; }
function concyclic4Exact(p1, p2, p3, p4) {
  if (!coplanar4(p1,p2,p3,p4)) return false;
  const pts = [p1,p2,p3,p4];
  for (let i = 0; i < 4; i++) if (collinear3(pts[i], pts[(i+1)%4], pts[(i+2)%4])) return false;
  const u = sub(p2,p1), v = sub(p3,p1), t = sub(p4,p1);
  const uu = BigInt(dot(u,u)), vv = BigInt(dot(v,v)), uv = BigInt(dot(u,v));
  const tt = BigInt(dot(t,t)), tu = BigInt(dot(t,u)), tv = BigInt(dot(t,v));
  const det = 4n * (uu * vv - uv * uv);
  const alphaN = 2n * vv * (uu - uv), betaN = 2n * uu * (vv - uv);
  return tt * det - 2n * (alphaN * tu + betaN * tv) === 0n;
}
function forbidden4(p1, p2, p3, p4) {
  if (collinear3(p1,p2,p3) && collinear3(p1,p2,p4)) return true;
  return concyclic4Exact(p1,p2,p3,p4);
}
const P = (c, z) => [Math.floor(c/3), c%3, z];
const CX = (c) => Math.floor(c/3), CY = (c) => c%3;

// ---------- F軌道定義 ----------
const F_ORBITS = [
  { name: 'unit 0,1,3,4',  cols: [[0,0],[0,1],[1,0],[1,1]], lam: 1, mu: 1, size: 4,
    q: (b,c) => b*c === 0 },
  { name: 'tiltA 0,1,3,5', cols: [[0,0],[0,1],[1,0],[1,2]], lam: 2, mu: 1, size: 8,
    q: (b,c) => b*(b+2*c) === -1 },
  { name: 'numC 0,1,3,8',  cols: [[0,0],[0,1],[1,0],[2,2]], lam: 2, mu: 2, size: 4,
    q: (b,c) => b*b + 4*b*c + c*c === -2 },
  { name: 'tiltB 0,1,4,5', cols: [[0,0],[0,1],[1,1],[1,2]], lam: 1, mu: 1, size: 8,
    q: (b,c) => b*c === -1 },
  { name: 'linG 0,1,4,6',  cols: [[0,0],[0,1],[1,1],[2,0]], lam: -2, mu: 2, size: 8,
    q: (b,c) => (c-b)*(c-3*b) === -1 },
  { name: 'numF 0,1,5,6',  cols: [[0,0],[0,1],[1,2],[2,0]], lam: -4, mu: 2, size: 8,
    q: (b,c) => 10*b*b - 8*b*c + c*c === 1 },
  { name: 'numD 0,1,5,7',  cols: [[0,0],[0,1],[1,2],[2,1]], lam: -3, mu: 2, size: 8,
    q: (b,c) => c*c - 6*b*c + 6*b*b === 1 },
  { name: 'numE 0,1,5,8',  cols: [[0,0],[0,1],[1,2],[2,2]], lam: -2, mu: 2, size: 4,
    q: (b,c) => (c-b)*(c-3*b) === 0 },
  { name: 'rectL 0,1,6,7', cols: [[0,0],[0,1],[2,0],[2,1]], lam: 1, mu: 1, size: 4,
    q: (b,c) => b*c === 0 },
  { name: 'linH 0,1,6,8',  cols: [[0,0],[0,1],[2,0],[2,2]], lam: 2, mu: 1, size: 8,
    q: (b,c) => b*(b+2*c) === -1 },
  { name: 'linI 0,1,7,8',  cols: [[0,0],[0,1],[2,1],[2,2]], lam: 1, mu: 1, size: 4,
    q: (b,c) => b*c === -1 },
  { name: 'zeroJ 0,2,4,7', cols: [[0,0],[0,2],[1,1],[2,1]], lam: -1, mu: 2, size: 4, bScale: 2,
    q: (k,c) => { const K = BigInt(k), C = BigInt(c);
      return (64n*K**4n - 120n*K**3n*C + 100n*K*K*C*C - 44n*K*C**3n + 8n*C**4n
             - 56n*K*C + 56n*K*K + 20n*C*C + 12n) === 0n; } },
  { name: 'sqM 0,2,6,8',   cols: [[0,0],[0,2],[2,0],[2,2]], lam: 1, mu: 1, size: 1,
    q: (b,c) => b*c === 0 },
  { name: 'zeroK 0,4,5,7', cols: [[0,0],[1,1],[1,2],[2,1]], lam: 3, mu: -1, size: 4,
    q: (b,c) => false }, // P4 > 0 on ℝ² 証明済み（M'正定値+2次正定値+4）
  { name: 'diaN 1,3,5,7',  cols: [[0,1],[1,0],[1,2],[2,1]], lam: 1, mu: 1, size: 1,
    q: (b,c) => b*c === 0 },
];

// N_orbit(m): 高さ4つが [0,m) に収まる (a,b,c) の数（Q=0 のみ）
function Norbit(orb, m) {
  const bs = orb.bScale || 1;
  let cnt = 0;
  for (let b = -(m-1); b <= m-1; b++) for (let c = -(m-1); c <= m-1; c++) {
    if (!orb.q(b, c)) continue;
    // 実高さ差: h1−h0 = bs·b（zeroJ）、h2−h0 = c、h3−h0 = lam·(bs·b) + mu·c
    const db = bs*b, dc = c, dh = orb.lam*db + orb.mu*dc;
    const hi = Math.max(0, db, dc, dh), lo = Math.min(0, db, dc, dh);
    const span = hi - lo;
    if (span < m) cnt += m - span;
  }
  return cnt;
}
function Fmodel(m) {
  let total = 0; const per = {};
  for (const orb of F_ORBITS) { const n = Norbit(orb, m); per[orb.name] = n; total += orb.size * n; }
  return { total, per };
}

// ---------- 幾何計数（クロスチェック用） ----------
const ALL_COLS = [];
for (let i = 0; i < 9; i++) for (let j = i+1; j < 9; j++) for (let k = j+1; k < 9; k++) for (let l = k+1; l < 9; l++)
  ALL_COLS.push([i,j,k,l]);
function xyCollinear3(c1, c2, c3) {
  const p1=[CX(c1),CY(c1)], p2=[CX(c2),CY(c2)], p3=[CX(c3),CY(c3)];
  return (p2[0]-p1[0])*(p3[1]-p1[1]) - (p2[1]-p1[1])*(p3[0]-p1[0]) === 0;
}
function hasTripleLine(cols) {
  return xyCollinear3(cols[0],cols[1],cols[2]) || xyCollinear3(cols[0],cols[1],cols[3]) ||
         xyCollinear3(cols[0],cols[2],cols[3]) || xyCollinear3(cols[1],cols[2],cols[3]);
}
function countF_geometric(m) {
  const per = [];
  let total = 0, tl = 0, gen = 0;
  for (const cols of ALL_COLS) {
    let cnt = 0;
    const t = hasTripleLine(cols);
    for (let h0=0;h0<m;h0++) for (let h1=0;h1<m;h1++) for (let h2=0;h2<m;h2++) for (let h3=0;h3<m;h3++) {
      if (forbidden4(P(cols[0],h0), P(cols[1],h1), P(cols[2],h2), P(cols[3],h3))) cnt++;
    }
    per.push({ cols, tl: t, cnt });
    total += cnt; if (t) tl += cnt; else gen += cnt;
  }
  return { per, total, tl, gen };
}
// D4正準化（forbitと同一）
const flips = [];
for (const fx of [0,1]) for (const fy of [0,1]) for (const tr of [0,1]) flips.push({fx,fy,tr});
const img = (p, f) => { let x = f.fx ? 2-p[0] : p[0], y = f.fy ? 2-p[1] : p[1]; if (f.tr) { const t = x; x = y; y = t; } return [x,y]; };
function canon(cols) {
  let best = null;
  for (const f of flips) {
    const q = cols.map(c => img([CX(c),CY(c)], f)).map(p => p[0]*3+p[1]).sort((a,b)=>a-b);
    const k = q.join(',');
    if (best === null || k < best) best = k;
  }
  return best;
}
// 軌道代表 → 正準キー（F_ORBITS の cols から）
const orbKey = (orb) => canon(orb.cols.map(([x,y]) => x*3+y));

// ---------- A/B/C/E（quad_classify_33m.js と同一の式・代数条件） ----------
const C4 = (x) => { let r = 1; for (let t = 0; t < 4; t++) r = r * (x-t) / (t+1); return r; };
function sumN2(m) {
  const N = {};
  for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) { const s=a+b; N[s]=(N[s]||0)+1; }
  return Object.values(N).reduce((x,y)=>x+y*y, 0);
}
const Aform = (m) => 9 * C4(m);
const Bform = (m) => 36 * sumN2(m);
function condMid(a, b, c, d) { const A = a+b, D = b-a, X = 2*c-A, Y = 2*d-A; return X*X + Y*Y === 2*D*D - 8; }
function condEdge(a, b, c, d) { const A = a+b, D = b-a, X = 2*c-A, Y = 2*d-A; return 2*X*X - Y*Y === D*D + 8; }
function condDiagEnd(a, b, c, d) { const A = a+b, D = b-a, X = 2*c-A, Y = 2*d-A; return 2*X*X - Y*Y === D*D + 16; }
function condDiagMid(a, b, c, d) { const A = a+b, D = b-a, X = 2*c-A, Y = 2*d-A; return X*X + Y*Y === 2*D*D - 16; }
function countC23_algebraic(m) {
  let edge = 0, mid = 0;
  for (let a = 0; a < m; a++) for (let b = a+1; b < m; b++)
    for (let c = 0; c < m; c++) for (let d = 0; d < m; d++) {
      if (condMid(a,b,c,d)) mid++;
      if (condEdge(a,b,c,d)) edge++;
    }
  return { edge1: edge, mid1: mid, C23: 4*edge + 2*mid };
}
function countE_algebraic(m) {
  let dend = 0, dmid = 0;
  for (let a = 0; a < m; a++) for (let b = a+1; b < m; b++)
    for (let c = 0; c < m; c++) for (let d = 0; d < m; d++) {
      if (condDiagMid(a,b,c,d)) dmid++;
      if (condDiagEnd(a,b,c,d)) dend++;
    }
  return { dend1: dend, dmid1: dmid, E: 4*dend + 2*dmid };
}
// 幾何計数（B・2+1+1）
function countB_geometric(m) {
  let total = 0;
  for (let i = 0; i < 9; i++) for (let j = i+1; j < 9; j++)
    for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let c=0;c<m;c++) for (let d=c+1;d<m;d++) {
      if (forbidden4(P(i,a), P(i,b), P(j,c), P(j,d))) total++;
    }
  return total;
}
function twoOneOneModel(u, v, w) {
  const pu = [CX(u), CY(u)], pv = [CX(v), CY(v)], pw = [CX(w), CY(w)];
  const d1 = [pv[0]-pu[0], pv[1]-pu[1]], d2 = [pw[0]-pu[0], pw[1]-pu[1]];
  if (d1[0]*d2[1] - d1[1]*d2[0] !== 0) return null;
  const horiz = pu[1] === pv[1] && pu[1] === pw[1];
  const vert  = pu[0] === pv[0] && pu[0] === pw[0];
  const par = (p) => horiz || vert ? (horiz ? p[0] : p[1]) : p[0];
  const pars = [par(pu), par(pv), par(pw)];
  const sorted = [...pars].sort((x,y)=>x-y);
  const pU = par(pu);
  const isMidPos = (pU === sorted[1]);
  if (horiz || vert) {
    if (isMidPos) return { type: 'mid' };
    const nearIsV = par(pv) === sorted[1];
    return { type: 'edge', nearIsV };
  }
  if (isMidPos) return { type: 'diagMid' };
  const nearIsV = par(pv) === sorted[1];
  return { type: 'diagEnd', nearIsV };
}
function twoOneOneCond(model, a, b, c, d) {
  if (!model) return false;
  switch (model.type) {
    case 'mid': return condMid(a,b,c,d);
    case 'diagMid': return condDiagMid(a,b,c,d);
    case 'edge': return model.nearIsV ? condEdge(a,b,c,d) : condEdge(a,b,d,c);
    case 'diagEnd': return model.nearIsV ? condDiagEnd(a,b,c,d) : condDiagEnd(a,b,d,c);
  }
  return false;
}
function count211_geometric(m) {
  let sliceMid=0, sliceEdge=0, diagMid=0, diagEnd=0, other=0;
  for (let u = 0; u < 9; u++) {
    const rest = []; for (let j = 0; j < 9; j++) if (j !== u) rest.push(j);
    for (let x = 0; x < rest.length; x++) for (let y = x+1; y < rest.length; y++) {
      const v = rest[x], w = rest[y];
      const model = twoOneOneModel(u, v, w);
      for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let c=0;c<m;c++) for (let d=0;d<m;d++) {
        if (forbidden4(P(u,a), P(u,b), P(v,c), P(w,d))) {
          if (!model) other++;
          else if (model.type==='mid') sliceMid++;
          else if (model.type==='edge') sliceEdge++;
          else if (model.type==='diagMid') diagMid++;
          else diagEnd++;
        }
      }
    }
  }
  return { sliceMid, sliceEdge, diagMid, diagEnd, other,
    total: sliceMid+sliceEdge+diagMid+diagEnd+other };
}

// ---------- モード ----------
function runXcheck() {
  const out = [];
  out.push('=== fmodel_33m.js xcheck: F軌道別「モデル⟺幾何」双方向検証 m=3..12 + 全成分照合 m=8..12 ===');
  let allOk = true;
  for (let m = 3; m <= 12; m++) {
    const gF = countF_geometric(m);
    const fm = Fmodel(m);
    // 軌道別照合
    const geoByOrbit = {};
    for (const r of gF.per) {
      if (r.tl) continue;
      const k = canon(r.cols);
      (geoByOrbit[k] = geoByOrbit[k] || []).push(r.cnt);
    }
    let orbOk = true; const lines = [];
    for (const orb of F_ORBITS) {
      const k = orbKey(orb);
      const geoCnts = geoByOrbit[k];
      if (!geoCnts) { lines.push(`  ${orb.name}: 軌道なし!`); orbOk = false; continue; }
      const geoTotal = geoCnts.reduce((x,y)=>x+y,0);
      const geoPerSet = geoTotal / geoCnts.length;
      const modelN = fm.per[orb.name];
      const ok = geoCnts.length === orb.size && geoCnts.every(v => v === modelN);
      if (!ok) orbOk = false;
      lines.push(`  ${orb.name}: size ${geoCnts.length}/${orb.size} geo/set=${geoPerSet} model N=${modelN} ${ok?'OK':'*** MISMATCH ***'}`);
    }
    // 軌道の全体被覆も確認（幾何の一般位置組が全てモデル軌道に割当たる）
    const modelSets = F_ORBITS.reduce((s,o)=>s+o.size,0);
    const geoSets = Object.values(geoByOrbit).reduce((s,a)=>s+a.length,0);
    const coverOk = modelSets === geoSets;
    const totOk = fm.total === gF.gen && gF.tl === 0;
    if (!(orbOk && coverOk && totOk)) allOk = false;
    out.push(`m=${m}: F model=${fm.total} geo(gen)=${gF.gen} tl=${gF.tl} sets=${geoSets}/${modelSets} ${orbOk&&coverOk&&totOk?'OK':'MISMATCH'}`);
    if (!(orbOk && coverOk && totOk)) out.push(...lines);
  }
  // 全成分照合 m=8..12
  for (let m = 8; m <= 12; m++) {
    const A = Aform(m), Bf = Bform(m);
    const Bg = countB_geometric(m);
    const c23 = countC23_algebraic(m);
    const eAlg = countE_algebraic(m);
    const g211 = count211_geometric(m);
    const fm = Fmodel(m);
    const Cg = g211.sliceMid + g211.sliceEdge, Eg = g211.diagMid + g211.diagEnd;
    const okB = Bg === Bf, okC = Cg === 3*c23.C23, okE = Eg === eAlg.E, okO = g211.other === 0;
    const Q = A + Bf + 3*c23.C23 + eAlg.E + fm.total;
    const ok = okB && okC && okE && okO;
    if (!ok) allOk = false;
    out.push(`m=${m}: A=${A} B=${Bg}/${Bf} C=${Cg}/${3*c23.C23} E=${Eg}/${eAlg.E} other=${g211.other} F=${fm.total} | Q=${Q} ${ok?'OK':'MISMATCH'}`);
  }
  out.push(allOk ? 'XCHECK: ALL_OK' : 'XCHECK: MISMATCH FOUND');
  return out.join('\n');
}

function runTable() {
  const out = [];
  out.push('=== fmodel_33m.js table: Q(3,3,m) m=3..30（A/B/E式・C/E代数・F完全モデル） ===');
  out.push('m : A B C E F | Q(3,3,m)');
  for (let m = 3; m <= 30; m++) {
    const A = Aform(m), B = Bform(m);
    const c23 = countC23_algebraic(m);
    const eAlg = countE_algebraic(m);
    const fm = Fmodel(m);
    const C = 3*c23.C23, E = eAlg.E, F = fm.total;
    out.push(`${m} : ${A} ${B} ${C} ${E} ${F} | ${A+B+C+E+F}`);
  }
  return out.join('\n');
}

function runBigm() {
  const out = [];
  out.push('=== fmodel_33m.js bigm: m=31..60 F成分内訳（Pell解の新規出現に注意） ===');
  out.push('m : N(unit) N(tiltA) N(numC) N(tiltB) N(linG) N(numF) N(numD) N(numE) N(rectL) N(linH) N(linI) N(zeroJ) N(sqM) N(zeroK) N(diaN) | F(m)');
  for (let m = 31; m <= 60; m++) {
    const fm = Fmodel(m);
    const vals = F_ORBITS.map(o => fm.per[o.name]);
    out.push(`${m} : ${vals.join(' ')} | F=${fm.total}`);
  }
  return out.join('\n');
}

const mode = process.argv[2] || 'xcheck';
if (mode === 'xcheck') console.log(runXcheck());
else if (mode === 'table') console.log(runTable());
else if (mode === 'bigm') console.log(runBigm());
else { console.error('usage: node fmodel_33m.js [xcheck|table|bigm]'); process.exit(1); }
