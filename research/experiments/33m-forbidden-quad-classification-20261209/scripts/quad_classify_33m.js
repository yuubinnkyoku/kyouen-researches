#!/usr/bin/env node
'use strict';
// quad_classify_33m.js — B(3,3,m) 禁止4点組の構造分類（K1933の(2,3,m)分類の(3,3,m)拡張）
//
// 箱 B(3,3,m) = {0,1,2}×{0,1,2}×{0..m-1}（9列・列 c = x*3+y）。
// 幾何述語は boxlib.js / quad_classify_23m.js と同一のBigInt厳密実装。
//
// 分類モデル（作業仮説・本スクリプトで双方向検証する）:
//   A : 4同列（共線）                       9*C(m,4)
//   3+1 : なし（3共線+円は不可能）
//   B : 2列2+2・対和一致（共円）             C(9,2)=36列対 × Σ_s N_s²
//   C : 2+1+1・3列が同一スライス（x=const or y=const・共円）
//       6スライス × (対列3通り) — 代数条件はK1933と同一:
//         pair@middle: (A−2c)²+(A−2d)² = 2D²−8    （2平方和型）
//         pair@edge  : 2(A−2c)²−(A−2d)² = D²+8    （ペル型・c=近接・d=遠）
//       計 3*C_23(m)（C_23はK1933の計数関数）
//   E : 2+1+1・3列が対角線（xy-collinear・非スライス・共円）— (3,3,m)で新規
//       対角線2本 {(0,0),(1,1),(2,2)}, {(0,2),(1,1),(2,0)} × 対位置3通り
//         pair@end(4構成): 2(A−2c)²−(A−2d)² = D²+16  （c=近接・d=遠）
//         pair@mid(2構成): (A−2c)²+(A−2d)² = 2D²−16
//   E以外の2+1+1（3列がxy非共線・または対列と同一スライス内の失敗パターン）: なし
//   F : 1+1+1+1（4列分散・共円）— 3列以上がxy共線な4列組は禁止組なし。
//       一般位置の4列組のみ条件付きで存在（軌道別に条件を導出・下記mode=forbit）。
//
// モード:
//   full  m=2..7 : 全4点組完全列挙で「幾何述語 ⟺ 分類モデル」を双方向検証
//   comp  m=8..10: 成分直接計数（B/C/E/F幾何）と閉形式・代数条件の照合
//   alg   m=3..30: C/Eを代数条件で計数しQ(3,3,m)表（Fはm≤10幾何・それ以降はF幾何計数）
//
// 実行例: node quad_classify_33m.js full && node quad_classify_33m.js comp && node quad_classify_33m.js alg

const sub = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const cross3 = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const zero3 = (u) => u[0]===0 && u[1]===0 && u[2]===0;
const collinear3 = (p, q, r) => zero3(cross3(sub(q,p), sub(r,p)));
function coplanar4(p1, p2, p3, p4) {
  return dot(cross3(sub(p2,p1), sub(p3,p1)), sub(p4,p1)) === 0;
}
function concyclic4Exact(p1, p2, p3, p4) {
  if (!coplanar4(p1,p2,p3,p4)) return false;
  const pts = [p1,p2,p3,p4];
  for (let i = 0; i < 4; i++)
    if (collinear3(pts[i], pts[(i+1)%4], pts[(i+2)%4])) return false;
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
// 列 c = x*3+y ∈ 0..8、点 (x,y,z) = (floor(c/3), c%3, z)
const P = (c, z) => [Math.floor(c/3), c%3, z];
const CX = (c) => Math.floor(c/3), CY = (c) => c%3;

// ---- C型代数条件（K1933と同一・スライス内3列は間隔1） ----
function condMid(a, b, c, d) { // 対が中央列・単独が両端列 (c: y=0側, d: y=2側 — どちらでも対称)
  const A = a+b, D = b-a;
  const X = 2*c-A, Y = 2*d-A;
  return X*X + Y*Y === 2*D*D - 8;
}
function condEdge(a, b, c, d) { // 対が端列・c=近接単独列の高さ・d=遠単独列の高さ
  const A = a+b, D = b-a;
  const X = 2*c-A, Y = 2*d-A;
  return 2*X*X - Y*Y === D*D + 8;
}
// ---- E型代数条件（対角線・新規） ----
function condDiagEnd(a, b, c, d) { // 対が対角線の端列・c=近接(δ=√2)・d=遠(δ=2√2)
  const A = a+b, D = b-a;
  const X = 2*c-A, Y = 2*d-A;
  return 2*X*X - Y*Y === D*D + 16;
}
function condDiagMid(a, b, c, d) { // 対が対角線の中央列・単独が両端（対称）
  const A = a+b, D = b-a;
  const X = 2*c-A, Y = 2*d-A;
  return X*X + Y*Y === 2*D*D - 16;
}

// ---- 2+1+1の構成とモデル判定 ----
// 3列 {u(対), v, w}。xy共線性と線タイプを判定し、対位置で条件を選ぶ。
// 戻り値: null（禁止組なし）or 'mid'/'edge'/'diagMid'/'diagEnd' + 近接/遠の割当
function twoOneOneModel(u, v, w) {
  const pu = [CX(u), CY(u)], pv = [CX(v), CY(v)], pw = [CX(w), CY(w)];
  // xy共線性（3点）
  const d1 = [pv[0]-pu[0], pv[1]-pu[1]], d2 = [pw[0]-pu[0], pw[1]-pu[1]];
  if (d1[0]*d2[1] - d1[1]*d2[0] !== 0) return null; // 非共線 → なし
  // 線タイプ: 水平(y=const)・垂直(x=const)・対角
  const horiz = pu[1] === pv[1] && pu[1] === pw[1];
  const vert  = pu[0] === pv[0] && pu[0] === pw[0];
  // 対の位置: 3点をパラメータ順に並べ、対列が端か中央か
  // パラメータ: 水平→x・垂直→y・対角→x
  const par = (p) => horiz || vert ? (horiz ? p[0] : p[1]) : p[0];
  const pars = [par(pu), par(pv), par(pw)];
  const sorted = [...pars].sort((x,y)=>x-y);
  const pU = par(pu);
  const isMidPos = (pU === sorted[1]);
  if (horiz || vert) {
    // スライス（水平=yスライス・垂直=xスライス）: K1933条件
    if (isMidPos) return { type: 'mid' };
    // 端: 近接単独列 = 中央位置の列
    // v,wのうち par が sorted[1] に等しい方が近接
    const nearIsV = par(pv) === sorted[1];
    return { type: 'edge', nearIsV };
  }
  // 対角線
  if (isMidPos) return { type: 'diagMid' };
  const nearIsV = par(pv) === sorted[1];
  return { type: 'diagEnd', nearIsV };
}
function twoOneOneCond(model, a, b, c, d) { // c=vの高さ・d=wの高さ
  if (!model) return false;
  switch (model.type) {
    case 'mid': return condMid(a,b,c,d);       // 対称
    case 'diagMid': return condDiagMid(a,b,c,d); // 対称
    case 'edge': return model.nearIsV ? condEdge(a,b,c,d) : condEdge(a,b,d,c);
    case 'diagEnd': return model.nearIsV ? condDiagEnd(a,b,c,d) : condDiagEnd(a,b,d,c);
  }
  return false;
}

// ---- F: 4列組の分類 ----
const ALL_COLS = [];
for (let i = 0; i < 9; i++) for (let j = i+1; j < 9; j++) for (let k = j+1; k < 9; k++) for (let l = k+1; l < 9; l++)
  ALL_COLS.push([i,j,k,l]);
function xyCollinear3(c1, c2, c3) {
  const p1=[CX(c1),CY(c1)], p2=[CX(c2),CY(c2)], p3=[CX(c3),CY(c3)];
  return (p2[0]-p1[0])*(p3[1]-p1[1]) - (p2[1]-p1[1])*(p3[0]-p1[0]) === 0;
}
function hasTripleLine(cols) { // 4列組にxy共線3点を含むか
  return xyCollinear3(cols[0],cols[1],cols[2]) || xyCollinear3(cols[0],cols[1],cols[3]) ||
         xyCollinear3(cols[0],cols[2],cols[3]) || xyCollinear3(cols[1],cols[2],cols[3]);
}

// ---- 閉形式 ----
const C4 = (x) => { let r = 1; for (let t = 0; t < 4; t++) r = r * (x-t) / (t+1); return r; };
const C2 = (x) => x*(x-1)/2;
function sumN2(m) {
  const N = {};
  for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) { const s=a+b; N[s]=(N[s]||0)+1; }
  return Object.values(N).reduce((x,y)=>x+y*y, 0);
}
const Aform = (m) => 9 * C4(m);
const Bform = (m) => 36 * sumN2(m);
// C_23(m)（K1933の計数関数・1スライスあたり2*edge1+mid1）
function countC23_algebraic(m) {
  let edge = 0, mid = 0;
  for (let a = 0; a < m; a++) for (let b = a+1; b < m; b++)
    for (let c = 0; c < m; c++) for (let d = 0; d < m; d++) {
      if (condMid(a,b,c,d)) mid++;
      if (condEdge(a,b,c,d)) edge++;
    }
  return { edge1: edge, mid1: mid, C23: 4*edge + 2*mid };
}
// E: 対角2線 × 対位置3 = 6構成
function countE_algebraic(m) {
  let dend = 0, dmid = 0;
  for (let a = 0; a < m; a++) for (let b = a+1; b < m; b++)
    for (let c = 0; c < m; c++) for (let d = 0; d < m; d++) {
      if (condDiagMid(a,b,c,d)) dmid++;
      if (condDiagEnd(a,b,c,d)) dend++;
    }
  // 構成数: pair@end 4構成・pair@mid 2構成
  return { dend1: dend, dmid1: dmid, E: 4*dend + 2*dmid };
}

// ---- 幾何計数 ----
function countB_geometric(m) {
  let total = 0;
  for (let i = 0; i < 9; i++) for (let j = i+1; j < 9; j++)
    for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let c=0;c<m;c++) for (let d=c+1;d<m;d++) {
      if (forbidden4(P(i,a), P(i,b), P(j,c), P(j,d))) total++;
    }
  return total;
}
function count211_geometric(m) { // 全2+1+1構成の幾何計数（スライス・対角・その他の内訳つき）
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
function countF_geometric(m) { // 4列組ごとの幾何計数
  const per = [];
  let total = 0, tripleLineTotal = 0, genTotal = 0;
  for (const cols of ALL_COLS) {
    let cnt = 0;
    const tl = hasTripleLine(cols);
    for (let h0=0;h0<m;h0++) for (let h1=0;h1<m;h1++) for (let h2=0;h2<m;h2++) for (let h3=0;h3<m;h3++) {
      const pts = [P(cols[0],h0), P(cols[1],h1), P(cols[2],h2), P(cols[3],h3)];
      if (forbidden4(pts[0],pts[1],pts[2],pts[3])) cnt++;
    }
    per.push({ cols, tl, cnt });
    total += cnt;
    if (tl) tripleLineTotal += cnt; else genTotal += cnt;
  }
  return { per, total, tripleLineTotal, genTotal };
}

// ---- モード: full（m=2..7 構成別「幾何⟺モデル」双方向検証 + 全4点組完全列挙総数照合） ----
function runFull() {
  const out = [];
  out.push('=== quad_classify_33m.js mode=full: m=2..7 構成別「幾何⟺モデル」双方向検証 + 完全列挙総数照合 ===');
  let allOk = true;
  for (let m = 2; m <= 7; m++) {
    // (4,0,...): A成分 — 4同列は常に共線
    let cntA = 0;
    for (let c = 0; c < 9; c++) {
      const hs = [];
      for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let d=b+1;d<m;d++) for (let e=d+1;e<m;e++) hs.push([a,b,d,e]);
      for (const h of hs) {
        const pts = h.map(z => P(c, z));
        if (forbidden4(pts[0],pts[1],pts[2],pts[3])) cntA++;
      }
    }
    // (3,1): 禁止組なしの検証
    let v31 = 0;
    for (let i = 0; i < 9; i++) for (let j = 0; j < 9; j++) {
      if (i === j) continue;
      for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let d=b+1;d<m;d++) for (let e=0;e<m;e++) {
        if (forbidden4(P(i,a), P(i,b), P(i,d), P(j,e))) v31++;
      }
    }
    // (2,2): 幾何 ⟺ 対和一致
    let cntB = 0, vB = 0;
    for (let i = 0; i < 9; i++) for (let j = i+1; j < 9; j++) {
      for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let c=0;c<m;c++) for (let d=c+1;d<m;d++) {
        const geo = forbidden4(P(i,a), P(i,b), P(j,c), P(j,d));
        const ps = (a+b === c+d);
        if (geo !== ps) vB++;
        if (geo) cntB++;
      }
    }
    // (2,1,1): 幾何 ⟺ モデル条件（全構成・全高さ・双方向）
    let v211 = 0, cntMid = 0, cntEdge = 0, cntDmid = 0, cntDend = 0, cntNoneGeo = 0;
    for (let u = 0; u < 9; u++) {
      const rest = []; for (let j = 0; j < 9; j++) if (j !== u) rest.push(j);
      for (let x = 0; x < rest.length; x++) for (let y = x+1; y < rest.length; y++) {
        const v = rest[x], w = rest[y];
        const model = twoOneOneModel(u, v, w);
        for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let c=0;c<m;c++) for (let d=0;d<m;d++) {
          const geo = forbidden4(P(u,a), P(u,b), P(v,c), P(w,d));
          const alg = twoOneOneCond(model, a, b, c, d);
          if (geo !== alg) v211++;
          if (geo) {
            if (!model) cntNoneGeo++;
            else if (model.type==='mid') cntMid++;
            else if (model.type==='edge') cntEdge++;
            else if (model.type==='diagMid') cntDmid++;
            else cntDend++;
          }
        }
      }
    }
    // (1,1,1,1): 3共線4列組は禁止組なし（双方向: 幾何trueは違反）
    const gF = countF_geometric(m);
    let vFtl = 0;
    for (const cols of ALL_COLS) {
      if (!hasTripleLine(cols)) continue;
      for (let h0=0;h0<m;h0++) for (let h1=0;h1<m;h1++) for (let h2=0;h2<m;h2++) for (let h3=0;h3<m;h3++) {
        if (forbidden4(P(cols[0],h0), P(cols[1],h1), P(cols[2],h2), P(cols[3],h3))) vFtl++;
      }
    }
    // 完全列挙総数（点番号順・幾何述語のみ）
    const n = 9*m;
    const pts = [];
    for (let c = 0; c < 9; c++) for (let z = 0; z < m; z++) pts.push(P(c,z));
    let geoTotal = 0;
    for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++)
      for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++)
        if (forbidden4(pts[i], pts[j], pts[k], pts[l])) geoTotal++;
    // 集計・照合
    const A = Aform(m), B = Bform(m);
    const c23 = countC23_algebraic(m);
    const eAlg = countE_algebraic(m);
    const Cmodel = 3 * c23.C23; // 6スライス×(2edge+1mid) = 3×(4edge+2mid)
    const cntC = cntMid + cntEdge, cntE = cntDmid + cntDend;
    const compTotal = cntA + cntB + cntC + cntE + gF.total;
    const okA = cntA === A, okB = cntB === B && vB === 0;
    const okC = cntC === Cmodel;
    const okE = cntE === eAlg.E;
    const ok211 = v211 === 0 && cntNoneGeo === 0;
    const ok31 = v31 === 0, okFtl = vFtl === 0 && gF.tripleLineTotal === 0;
    const okTot = geoTotal === compTotal;
    const ok = okA && okB && okC && okE && ok211 && ok31 && okFtl && okTot;
    if (!ok) allOk = false;
    out.push(`m=${m}: geoTotal=${geoTotal} compTotal=${compTotal} | A=${cntA}/${A} B=${cntB}/${B}(vB=${vB})` +
      ` C=${cntC}/${Cmodel}(mid=${cntMid} edge=${cntEdge}) E=${cntE}/${eAlg.E}(dmid=${cntDmid} dend=${cntDend})` +
      ` F=${gF.total}(tl=${gF.tripleLineTotal} gen=${gF.genTotal})`);
    out.push(`  viol: 31=${v31} 211=${v211} noneGeo=${cntNoneGeo} Ftl=${vFtl} | checks A=${okA} B=${okB} C=${okC} E=${okE} 211=${ok211} Ftl=${okFtl} tot=${okTot} ${ok?'EXACT':'MISMATCH'}`);
  }
  out.push(allOk ? 'FULL: ALL_EXACT m=2..7（双方向違反0・総数一致）' : 'FULL: MISMATCH FOUND');
  return out.join('\n');
}

function runComp() {
  const out = [];
  out.push('=== quad_classify_33m.js mode=comp: m=8..10 成分直接計数（幾何）と閉形式/代数照合 ===');
  let allOk = true;
  for (let m = 8; m <= 10; m++) {
    const B = countB_geometric(m);
    const g211 = count211_geometric(m);
    const gF = countF_geometric(m);
    const A = Aform(m), Bf = Bform(m);
    const c23 = countC23_algebraic(m);
    const eAlg = countE_algebraic(m);
    const okB = B === Bf;
    const okC = (g211.sliceMid+g211.sliceEdge) === 3*c23.C23;
    const okE = (g211.diagMid+g211.diagEnd) === eAlg.E;
    const okOther = g211.other === 0;
    const okFtl = gF.tripleLineTotal === 0;
    if (!(okB&&okC&&okE&&okOther&&okFtl)) allOk = false;
    const Q = A + B + g211.total + gF.total;
    out.push(`m=${m}: A=${A} B=${B}/${Bf} C=${g211.sliceMid+g211.sliceEdge}/${3*c23.C23}` +
      ` E=${g211.diagMid+g211.diagEnd}/${eAlg.E} other=${g211.other} F=${gF.total}(tl=${gF.tripleLineTotal}) | Q=${Q} ${okB&&okC&&okE&&okOther&&okFtl?'OK':'MISMATCH'}`);
  }
  out.push(allOk ? 'COMP: ALL_OK m=8..10' : 'COMP: MISMATCH FOUND');
  return out.join('\n');
}

// ---- モード: forbit（F成分の軌道別解析） ----
function runForbit() {
  const out = [];
  out.push('=== quad_classify_33m.js mode=forbit: F成分（4列分散）の軌道別解析 ===');
  // D4軌道: x-flip・y-flip・転置
  const flips = [];
  for (const fx of [0,1]) for (const fy of [0,1]) for (const tr of [0,1]) flips.push({fx,fy,tr});
  const img = (p, f) => {
    let x = f.fx ? 2-p[0] : p[0], y = f.fy ? 2-p[1] : p[1];
    if (f.tr) { const t = x; x = y; y = t; }
    return [x,y];
  };
  const key = (cols) => cols.join(',');
  const canon = (cols) => {
    let best = null;
    for (const f of flips) {
      const q = cols.map(c => img([CX(c),CY(c)], f)).map(p => p[0]*3+p[1]).sort((a,b)=>a-b);
      const k = key(q);
      if (best === null || k < best) best = k;
    }
    return best;
  };
  for (let m = 3; m <= 8; m++) {
    const gF = countF_geometric(m);
    const byOrbit = {};
    for (const r of gF.per) {
      if (r.tl) continue;
      const k = canon(r.cols);
      (byOrbit[k] = byOrbit[k] || []).push(r.cnt);
    }
    const keys = Object.keys(byOrbit).sort();
    out.push(`--- m=${m}: 一般位置4列組軌道数=${keys.length}（F総数=${gF.genTotal}・3共線組は全て0確認済み tl=${gF.tripleLineTotal}） ---`);
    for (const k of keys) {
      const cnts = byOrbit[k];
      const uniq = [...new Set(cnts)];
      out.push(`  orbit ${k}: size=${cnts.length} counts=${uniq.join('/')} ${uniq.length===1?'':'*** INCONSISTENT ***'}`);
    }
  }
  return out.join('\n');
}

// ---- モード: alg（Q表） ----
function runAlg() {
  const out = [];
  out.push('=== quad_classify_33m.js mode=alg: Q(3,3,m)表 m=3..12（A+B+C+Eは式/代数・Fは幾何計数） ===');
  out.push('m : A B C E F | Q(3,3,m)');
  for (let m = 3; m <= 12; m++) {
    const A = Aform(m), B = Bform(m);
    const c23 = countC23_algebraic(m);
    const eAlg = countE_algebraic(m);
    const gF = countF_geometric(m);
    const C = 3*c23.C23, E = eAlg.E, F = gF.total;
    out.push(`${m} : ${A} ${B} ${C} ${E} ${F} | ${A+B+C+E+F}`);
  }
  return out.join('\n');
}


const mode = process.argv[2] || 'full';
if (mode === 'full') console.log(runFull());
else if (mode === 'comp') console.log(runComp());
else if (mode === 'forbit') console.log(runForbit());
else if (mode === 'alg') console.log(runAlg());
else { console.error('usage: node quad_classify_33m.js [full|comp|forbit|alg]'); process.exit(1); }
