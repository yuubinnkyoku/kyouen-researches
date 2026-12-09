#!/usr/bin/env node
'use strict';
// quad_classify_23m.js — B(2,3,m) 禁止4点組の構造完全分類（K1932機械検証）
//
// 幾何述語（BigInt厳密・boxlib.jsと同一の整数化外接円判定）により
// (2,3,m) 箱（点 (x,y,z), x∈{0,1}, y∈{0,1,2}, z∈{0..m-1}）の禁止4点組
// （4共線 or 4共円）を次の4型に分類し、閉形式・代数条件と照合する:
//
//   A: 4同列（共線）              個数 6*C(m,4)
//   B: 2列2+2・対和一致（共円）    個数 15*Σ_s N_s²  （N_s=高さ対(a<b)の和sの個数）
//   C: 2+1+1・同一xスライス（共円）個数 C(m)（数論的計数関数・下記代数条件）
//        pair@middle（対がy=1列）: (2c−A)²+(2d−A)² = 2D²−8   （2平方和表現）
//        pair@edge  （対がy=0/2列）: 2(2c−A)²−(2d−A)² = D²+8 （ペル型）
//        ただし A=a+b, D=b−a（対の高さa<b）、c=近接単独列の高さ、d=遠列の高さ
//   D: 1+1+1+1（4列分散・共円）    個数 3*(2m²−m) + 12(m−2) = 6m²+9m−24
//        矩形3構成（2×2副矩形）: 高さ条件 (ha−hb)(ha−hd)=0（対角和一致の下）
//        傾き6構成（2軌道）: 軌道2 (a−b)(a−c)=−1 / 軌道1 (b−a)(b−3a+2c)=−1
//        垂直3列構成（同一xに3列）: 高さ如何によらず禁止組なし
//   その他の列パターン（3+1・2+1+1スライス横断・対和不一致2+2）は禁止組なし。
//
// 検証モード:
//   full   m=3..7  : 全4点組の完全列挙で「幾何述語 ⟺ 分類型」を双方向検証
//   comp   m=8..12 : 成分直接計数（B/C/D幾何）と閉形式の照合・総数予測
//   alg    m=3..30 : C(m)を代数条件で計算し m=3..12 は幾何と照合・Q(m)表
//
// 実行例: node quad_classify_23m.js full && node quad_classify_23m.js comp && node quad_classify_23m.js alg
// 出力先: ../output/quad_classify_23m.log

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
  if (collinear3(p1,p2,p3) && collinear3(p1,p2,p4)) return true; // 4共線
  return concyclic4Exact(p1,p2,p3,p4);
}
// 列 c = x*3+y ∈ 0..5、点 (x,y,z) = (floor(c/3), c%3, z)
const P = (c, z) => [Math.floor(c/3), c%3, z];

// ---- C型代数条件（定理・双方向） ----
// pair@middle: 対が列 y=1、単独が y=0（高さc）と y=2（高さd）
function condMid(a, b, c, d) {
  const A = a+b, D = b-a;
  const X = 2*c-A, Y = 2*d-A;
  return X*X + Y*Y === 2*D*D - 8;
}
// pair@edge: 対が列 y=0（y=2も鏡映で同数）、単独が y=1（高さc）と y=2（高さd）
function condEdge(a, b, c, d) {
  const A = a+b, D = b-a;
  const X = 2*c-A, Y = 2*d-A;
  return 2*X*X - Y*Y === D*D + 8;
}

// ---- D型構成の条件（定理・双方向） ----
// 列4組（組合せ番号 s → 4列）。矩形3構成・傾き6構成・垂直3列6構成の判定。
const D_SETS = [];
for (let a=0;a<6;a++) for (let b=a+1;b<6;b++) for (let c=b+1;c<6;c++) for (let d=c+1;d<6;d++) D_SETS.push([a,b,c,d]);
function dConfig(cols) {
  // cols: 4列の昇順。各列 (x,y)。
  const xs = cols.map(c => Math.floor(c/3)), ys = cols.map(c => c%3);
  const sameX = xs.filter(x => x===xs[0]).length;
  if (sameX >= 3) return 'trio'; // 同一xに3列 → 禁止組なし
  const xset = new Set(xs), yset = new Set(ys);
  if (xset.size===2 && yset.size===2) return 'rect'; // 2×2副矩形
  return 'tilt';
}
// 矩形構成: 対角和一致 + (ha−hb)(ha−hd)=0
// 列順 cols=[c0,c1,c2,c3]（昇順）。矩形の対角ペアは (c0,c3) と (c1,c2)。
// coplanar ⟺ h0+h3 = h1+h2。cyclic ⟺ (h0−h1)(h0−h2)=0（c0を基準）。
function condRect(h) { // h: [h0,h1,h2,h3] 昇順列順
  if (h[0]+h[3] !== h[1]+h[2]) return false;
  return (h[0]-h[1])*(h[0]-h[2]) === 0;
}
// 傾き構成（2軌道・代表で判定）:
// 軌道1代表 {0,1,3,5}=((0,0),(0,1),(1,0),(1,2)): (b−a)(b−3a+2c)=−1, d=c+2b−2a
// 軌道2代表 {0,1,4,5}=((0,0),(0,1),(1,1),(1,2)): (a−b)(a−c)=−1, d=c+b−a
// 実際の各構成は箱の等長対称（x-flip・y-flip）で代表に移るので、
// 機械検証では全15列組について「幾何 ⟺ 条件」を直接照合する
// （条件は構成ごとに座標を正規化して適用）。
function condTilt(cols, h) {
  // 正規化: x-flipで x∈{0,1} に、y-flipで y∈{0,1,2}（順序保持）に写す。
  // まず代表形に対応付けるため、cols を (x,y) で並べ直す。
  const pts = cols.map((c,i) => ({x: Math.floor(c/3), y: c%3, h: h[i]}));
  // x-flip: x→1−x（y不変）, y-flip: y→2−y（x不変）。4通りの像のうち
  // 昇順列が代表集合 {0,1,3,5} or {0,1,4,5} になるものを探す。
  for (const fx of [false, true]) for (const fy of [false, true]) {
    const q = pts.map(p => ({x: fx ? 1-p.x : p.x, y: fy ? 2-p.y : p.y, h: p.h}));
    const cs = q.map(p => p.x*3+p.y);
    const key = [...cs].sort((a,b)=>a-b).join(',');
    if (key === '0,1,3,5') {
      // 軌道1: 列 (0,0)=a,(0,1)=b,(1,0)=c,(1,2)=d
      const g = {};
      for (const p of q) g[p.x+','+p.y] = p.h;
      const a=g['0,0'], b=g['0,1'], c=g['1,0'], d=g['1,2'];
      return d === c+2*b-2*a && (b-a)*(b-3*a+2*c) === -1;
    }
    if (key === '0,1,4,5') {
      // 軌道2: 列 (0,0)=a,(0,1)=b,(1,1)=c,(1,2)=d
      const g = {};
      for (const p of q) g[p.x+','+p.y] = p.h;
      const a=g['0,0'], b=g['0,1'], c=g['1,1'], d=g['1,2'];
      return d === c+b-a && (a-b)*(a-c) === -1;
    }
  }
  return false;
}
function condD(cols, h) {
  const cfg = dConfig(cols);
  if (cfg === 'trio') return false;
  if (cfg === 'rect') return condRect(h);
  return condTilt(cols, h);
}

// ---- 幾何計数 ----
function countC_geometric(m) {
  // 同一xスライス内 2+1+1: x=0,1 × 対列3 × 対高さ C(m,2) × 単独高さ m²
  let edge = 0, mid = 0;
  for (let x = 0; x < 2; x++) {
    for (let yp = 0; yp < 3; yp++) {
      const others = [0,1,2].filter(y => y !== yp);
      const [y1, y2] = others; // y1: 近接側とは限らない→単独1をy1、単独2をy2に
      for (let a = 0; a < m; a++) for (let b = a+1; b < m; b++) {
        for (let c = 0; c < m; c++) for (let d = 0; d < m; d++) {
          const p1 = [x, yp, a], p2 = [x, yp, b], p3 = [x, y1, c], p4 = [x, y2, d];
          if (concyclic4Exact(p1, p2, p3, p4)) { if (yp === 1) mid++; else edge++; }
        }
      }
    }
  }
  return { edge, mid, total: edge + mid };
}
function countD_geometric(m) {
  const per = [];
  let total = 0;
  for (const cols of D_SETS) {
    let cnt = 0;
    for (let h0=0;h0<m;h0++) for (let h1=0;h1<m;h1++) for (let h2=0;h2<m;h2++) for (let h3=0;h3<m;h3++) {
      const pts = cols.map((c,i) => P(c, [h0,h1,h2,h3][i]));
      if (concyclic4Exact(pts[0], pts[1], pts[2], pts[3])) cnt++;
    }
    per.push(cnt); total += cnt;
  }
  return { per, total };
}
function countB_geometric(m) {
  let total = 0;
  for (let i = 0; i < 6; i++) for (let j = i+1; j < 6; j++) {
    for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let c=0;c<m;c++) for (let d=c+1;d<m;d++) {
      const pts = [P(i,a), P(i,b), P(j,c), P(j,d)];
      if (concyclic4Exact(pts[0], pts[1], pts[2], pts[3])) total++;
    }
  }
  return total;
}

// ---- 閉形式 ----
const C4 = (x) => { let r = 1; for (let t = 0; t < 4; t++) r = r * (x-t) / (t+1); return r; };
function sumN2(m) {
  const N = {};
  for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) { const s=a+b; N[s]=(N[s]||0)+1; }
  return Object.values(N).reduce((x,y)=>x+y*y, 0);
}
const Aform = (m) => 6 * C4(m);
const Bform = (m) => 15 * sumN2(m);
const Dform = (m) => 3*(2*m*m - m) + 12*(m-2);
// C型代数計数（定理と同値なので m 任意で高速）
function countC_algebraic(m) {
  let edge = 0, mid = 0;
  for (let a = 0; a < m; a++) for (let b = a+1; b < m; b++) {
    for (let c = 0; c < m; c++) for (let d = 0; d < m; d++) {
      if (condMid(a,b,c,d)) mid++;
      if (condEdge(a,b,c,d)) edge++;
    }
  }
  // 1構成あたり: 対列 y=0（または y=2・鏡映で同数）× 単独 (y=1,y=2)。
  // スライス2本 × 対列2本（y=0,y=2）= 4構成がedge、スライス2本 × 対列1本（y=1）= 2構成がmid。
  return { edge: 4*edge, mid: 2*mid, total: 4*edge + 2*mid };
}
function Qform(m, cTotal) { return Aform(m) + Bform(m) + cTotal + Dform(m); }

// ---- モード: full（m=3..7 完全列挙・双方向） ----
function runFull() {
  const out = [];
  out.push('=== quad_classify_23m.js mode=full: m=3..7 全4点組完全列挙（幾何⟺分類の双方向検証） ===');
  let allOk = true;
  for (let m = 3; m <= 7; m++) {
    let vA=0, v31=0, vB=0, vC=0, vD=0, cntA=0, cntB=0, cntC=0, cntD=0;
    // (4,0,0,0,0,0): 6列 × C(m,4)
    for (let c = 0; c < 6; c++) {
      const hs = [];
      for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let d=b+1;d<m;d++) for (let e=d+1;e<m;e++) hs.push([a,b,d,e]);
      for (const h of hs) {
        const pts = h.map(z => P(c, z));
        if (forbidden4(pts[0],pts[1],pts[2],pts[3])) cntA++; else vA++;
      }
    }
    // (3,1): 6×5 × C(m,3)×m — 禁止組なしを検証
    for (let i = 0; i < 6; i++) for (let j = 0; j < 6; j++) {
      if (i === j) continue;
      for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let d=b+1;d<m;d++) for (let e=0;e<m;e++) {
        const pts = [P(i,a), P(i,b), P(i,d), P(j,e)];
        if (forbidden4(pts[0],pts[1],pts[2],pts[3])) v31++;
      }
    }
    // (2,2): 15列対 × C(m,2)² — 幾何 ⟺ 対和一致
    for (let i = 0; i < 6; i++) for (let j = i+1; j < 6; j++) {
      for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let c=0;c<m;c++) for (let d=c+1;d<m;d++) {
        const pts = [P(i,a), P(i,b), P(j,c), P(j,d)];
        const geo = forbidden4(pts[0],pts[1],pts[2],pts[3]);
        const ps = (a+b === c+d);
        if (geo !== ps) vB++;
        if (geo) cntB++;
      }
    }
    // (2,1,1): 対列6 × 単独列対 C(5,2)=10 × C(m,2)×m² — 幾何 ⟺ 同一スライス+代数条件
    for (let i = 0; i < 6; i++) {
      const others = [];
      for (let j = 0; j < 6; j++) if (j !== i) others.push(j);
      for (let x = 0; x < others.length; x++) for (let y = x+1; y < others.length; y++) {
        const j = others[x], k = others[y];
        const sameSlice = (Math.floor(i/3) === Math.floor(j/3)) && (Math.floor(i/3) === Math.floor(k/3));
        for (let a=0;a<m;a++) for (let b=a+1;b<m;b++) for (let c=0;c<m;c++) for (let d=0;d<m;d++) {
          const pts = [P(i,a), P(i,b), P(j,c), P(k,d)];
          const geo = forbidden4(pts[0],pts[1],pts[2],pts[3]);
          // 代数条件（対列iのy位置で場合分け・単独列は昇順j<kで yj<yk）
          let alg = false;
          if (sameSlice) {
            const yi = i%3, yj = j%3, yk = k%3;
            if (yi === 1) alg = condMid(a,b,c,d);       // 対が中央列: c=y=0, d=y=2
            else if (yi === 0) alg = condEdge(a,b,c,d); // 対がy=0: c=中間(y=1), d=遠(y=2)
            else alg = condEdge(a,b,d,c);               // 対がy=2: d=中間(y=1), c=遠(y=0)
          }
          if (geo !== alg) vC++;
          if (geo) cntC++;
        }
      }
    }
    // (1,1,1,1): 15列組 × m⁴ — 幾何 ⟺ 矩形/傾き条件
    for (const cols of D_SETS) {
      const cfg = dConfig(cols);
      for (let h0=0;h0<m;h0++) for (let h1=0;h1<m;h1++) for (let h2=0;h2<m;h2++) for (let h3=0;h3<m;h3++) {
        const h = [h0,h1,h2,h3];
        const pts = cols.map((c,i2) => P(c, h[i2]));
        const geo = forbidden4(pts[0],pts[1],pts[2],pts[3]);
        const alg = condD(cols, h);
        if (geo !== alg) vD++;
        if (geo) cntD++;
      }
    }
    const A = Aform(m), B = Bform(m), D = Dform(m);
    const cg = countC_geometric(m);
    const ok = vA===0 && v31===0 && vB===0 && vC===0 && vD===0 && cntA===A && cntB===B && cntC===cg.total && cntD===D;
    if (!ok) allOk = false;
    out.push(`m=${m}: A=${cntA}/${A} B=${cntB}/${B} C=${cntC}/${cg.total}(edge=${cg.edge} mid=${cg.mid}) D=${cntD}/${D}` +
      ` | violA=${vA} viol31=${v31} violB=${vB} violC=${vC} violD=${vD} | ${ok?'EXACT':'MISMATCH'}`);
    out.push(`  total=${cntA+cntB+cntC+cntD} Qform=${Qform(m, cg.total)}`);
  }
  out.push(allOk ? 'FULL: ALL_EXACT m=3..7 (双方向違反0・全成分閉形式一致)' : 'FULL: MISMATCH FOUND');
  return out.join('\n');
}

// ---- モード: comp（m=8..12 成分直接計数） ----
function runComp() {
  const out = [];
  out.push('=== quad_classify_23m.js mode=comp: m=8..12 成分直接計数（幾何）と閉形式照合 ===');
  let allOk = true;
  for (let m = 8; m <= 12; m++) {
    const B = countB_geometric(m);
    const cg = countC_geometric(m);
    const dg = countD_geometric(m);
    const A = Aform(m), Bf = Bform(m), Df = Dform(m);
    const okB = B === Bf, okD = dg.total === Df;
    // D内訳: 矩形3構成・傾き6構成・trio6構成のper-set検証
    const perCfg = D_SETS.map((cols, i) => ({ i, cfg: dConfig(cols), cnt: dg.per[i] }));
    const rectSum = perCfg.filter(p => p.cfg==='rect').reduce((x,p)=>x+p.cnt,0);
    const tiltSum = perCfg.filter(p => p.cfg==='tilt').reduce((x,p)=>x+p.cnt,0);
    const trioSum = perCfg.filter(p => p.cfg==='trio').reduce((x,p)=>x+p.cnt,0);
    const okRect = rectSum === 3*(2*m*m-m), okTilt = tiltSum === 6*2*(m-2), okTrio = trioSum === 0;
    // C: 代数条件との照合
    const ca = countC_algebraic(m);
    const okC = ca.total === cg.total && ca.edge === cg.edge && ca.mid === cg.mid;
    if (!(okB && okD && okC)) allOk = false;
    const Q = A + B + cg.total + dg.total;
    out.push(`m=${m}: A=${A} B=${B}/${Bf} C=${cg.total}(edge=${cg.edge} mid=${cg.mid} alg=${ca.total}) D=${dg.total}/${Df}` +
      ` (rect=${rectSum}/${3*(2*m*m-m)} tilt=${tiltSum}/${6*2*(m-2)} trio=${trioSum}/0) | Q=${Q} ${okB&&okD&&okC?'OK':'MISMATCH'}`);
  }
  out.push(allOk ? 'COMP: ALL_OK m=8..12 (B/C/D幾何=閉形式・C幾何=代数)' : 'COMP: MISMATCH FOUND');
  return out.join('\n');
}

// ---- モード: alg（m=3..30 代数条件でC(m)・Q(m)表） ----
function runAlg() {
  const out = [];
  out.push('=== quad_classify_23m.js mode=alg: C(m)代数計数 m=3..30（m=3..12は幾何と照合）・Q(m)表 ===');
  const rows = [];
  for (let m = 3; m <= 30; m++) {
    const ca = countC_algebraic(m);
    const Q = Qform(m, ca.total);
    rows.push({ m, edge: ca.edge, mid: ca.mid, C: ca.total, Q });
  }
  out.push('m : edge(4列分) mid(2列分) C(m) Q(2,3,m)=A+B+C+D');
  for (const r of rows) out.push(`${r.m} : ${r.edge} ${r.mid} ${r.C} ${r.Q}`);
  // m=3..12 幾何照合
  let ok = true;
  for (let m = 3; m <= 12; m++) {
    const cg = countC_geometric(m);
    const ca = countC_algebraic(m);
    if (cg.total !== ca.total || cg.edge !== ca.edge || cg.mid !== ca.mid) { ok = false; out.push(`m=${m}: C alg/geometric MISMATCH`); }
  }
  out.push(ok ? 'ALG: C(m) 代数=幾何 m=3..12 ALL_OK' : 'ALG: MISMATCH FOUND');
  return out.join('\n');
}

const mode = process.argv[2] || 'full';
if (mode === 'full') console.log(runFull());
else if (mode === 'comp') console.log(runComp());
else if (mode === 'alg') console.log(runAlg());
else { console.error('usage: node quad_classify_23m.js [full|comp|alg]'); process.exit(1); }
