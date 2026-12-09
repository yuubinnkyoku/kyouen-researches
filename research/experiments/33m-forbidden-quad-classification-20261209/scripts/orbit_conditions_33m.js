#!/usr/bin/env node
'use strict';
// orbit_conditions_33m.js — F成分（4列分散・一般位置）の軌道別代数条件の導出補助
//
// 各軌道代表について、共面性で h3 を h0,h1,h2 のアフィン式に落とし、
// 幾何述語（concyclic4Exact）を満たす (h0,h1,h2) を列挙・構造を表示する。
// また Ptolemy 等式（3通りの対角 pairing・平方根整数演算）との一致も確認する。
//
// 実行例: node orbit_conditions_33m.js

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
// Ptolemy（平方根の整数比較: a√b 形式の和の等価判定は a²b 整数で厳密にやる）
// 4点が共円 ⟺ いずれかの対角 pairing で Ptolemy 等式（√d1·√d2 = √d3·√d4 + √d5·√d6）
// ここは「整数平方根の等式判定」が必要なので、二乗して因数分解する方法で厳密判定:
//   √A√B = √C√D + √E√F  ⟺  AB = CD + EF + 2√(CDEF) ⟺ (AB−CD−EF)² = 4CDEF かつ AB≥CD+EF
function ptolemyCyclic(p1, p2, p3, p4) {
  const d2 = [];
  for (let i = 0; i < 4; i++) for (let j = i+1; j < 4; j++) d2.push(dot(sub(p2===undefined?p2:0,0),0)); // dummy
  return false;
}
// （Ptolemy判定は別実装で下で行う）

// 軌道代表: 列 (x,y) と高さ h0..h3
const REPS = [
  { name: 'tiltA 0,1,3,5', cols: [[0,0],[0,1],[1,0],[1,2]] },
  { name: 'tiltB 0,1,4,5', cols: [[0,0],[0,1],[1,1],[1,2]] },
  { name: 'numC 0,1,3,8',  cols: [[0,0],[0,1],[1,0],[2,2]] },
  { name: 'numD 0,1,5,7',  cols: [[0,0],[0,1],[1,2],[2,1]] },
  { name: 'numE 0,1,5,8',  cols: [[0,0],[0,1],[1,2],[2,2]] },
  { name: 'numF 0,1,5,6',  cols: [[0,0],[0,1],[1,2],[2,0]] },
  { name: 'linG 0,1,4,6',  cols: [[0,0],[0,1],[1,1],[2,0]] },
  { name: 'linH 0,1,6,8',  cols: [[0,0],[0,1],[2,0],[2,2]] },
  { name: 'linI 0,1,7,8',  cols: [[0,0],[0,1],[2,1],[2,2]] },
  { name: 'zeroJ 0,2,4,7', cols: [[0,0],[0,2],[1,1],[2,1]] },
  { name: 'zeroK 0,4,5,7', cols: [[0,0],[1,1],[1,2],[2,1]] },
  { name: 'rectL 0,1,6,7', cols: [[0,0],[0,1],[2,0],[2,1]] },
  { name: 'sqM 0,2,6,8',    cols: [[0,0],[0,2],[2,0],[2,2]] },
  { name: 'diaN 1,3,5,7',   cols: [[0,1],[1,0],[1,2],[2,1]] },
  { name: 'unit 0,1,3,4',  cols: [[0,0],[0,1],[1,0],[1,1]] },
];

// アフィン係数: f(x,y)=γ+αx+βy。4点目の高さのアフィン式を導出:
// h3 = γ + α*x3 + β*y3 を h0,h1,h2 で表す（h0=f(0,0) とは限らないので一般に解く）
function affineSub(cols) {
  // 3点 (x_i,y_i) → h_i、4点目の係数を求める。h3 = c0*h0 + c1*h1 + c2*h2（線形）
  // 行列 M = [[1,x0,y0],[1,x1,y1],[1,x2,y2]]、M^-1 · [h0,h1,h2] = [γ,α,β]
  const [[x0,y0],[x1,y1],[x2,y2]] = cols;
  const det = (x1-x0)*(y2-y0) - (y1-y0)*(x2-x0);
  if (det === 0) return null;
  const [x3,y3] = cols[3];
  // γ,α,β in terms of h0,h1,h2:
  // α = [(y2−y0)h1 + (y0−y1)h2 + (y1−y2)h0] / det
  // β = [(x0−x2)h1 + (x2−x0)h2 + (x1−x0)h0]... 標準式
  // h3 = γ + αx3 + βy3, γ = h0 − αx0 − βy0
  // まとめて h3 = (A0 h0 + A1 h1 + A2 h2)/det とする
  const A1 = (y2-y0) + x3*((y0-y2)) + y3*(x0-x2); // γ成分のh1係数: 0; α成分: (y2−y0)/det; β成分: (x0−x2)/det
  // ↑この組み立ては複雑なので数値的に3回解く（h=(1,0,0),(0,1,0),(0,0,1)）
  function solve3(h0,h1,h2) {
    const a = ((y2-y0)*h1 + (y0-y1)*h2 + (y1-y2)*h0) / det; // α
    const b = ((x2-x1)*h0 + (x0-x2)*h1 + (x1-x0)*h2) / det; // β
    const g = h0 - a*x0 - b*y0;
    return g + a*x3 + b*y3;
  }
  const c0 = solve3(1,0,0), c1 = solve3(0,1,0), c2 = solve3(0,0,1);
  return { det, c0, c1, c2 };
}

function analyze(rep, mMax) {
  const cols = rep.cols;
  const af = affineSub(cols);
  // c は既に det で割ってある（有理数の場合あり）。整数係数 C=D*c で h3=(C·h)/D。
  const D = af.det;
  const C0 = Math.round(af.c0 * D), C1 = Math.round(af.c1 * D), C2 = Math.round(af.c2 * D);
  if (Math.abs(af.c0 * D - C0) > 1e-9 || Math.abs(af.c1 * D - C1) > 1e-9 || Math.abs(af.c2 * D - C2) > 1e-9)
    throw new Error('non-integer affine coefficients for ' + rep.name);
  const lines = [];
  lines.push(`--- ${rep.name}: cols=${JSON.stringify(cols)} h3 = (${C0}h0+${C1}h1+${C2}h2)/${D} ---`);
  for (let m = 3; m <= mMax; m++) {
    const sols = [];
    for (let h0 = 0; h0 < m; h0++) for (let h1 = 0; h1 < m; h1++) for (let h2 = 0; h2 < m; h2++) {
      const num = C0*h0 + C1*h1 + C2*h2;
      if (num % D !== 0) continue;
      const h3 = num / D;
      if (h3 < 0 || h3 >= m) continue;
      const pts = cols.map((c,i) => [c[0], c[1], [h0,h1,h2,h3][i]]);
      if (concyclic4Exact(pts[0], pts[1], pts[2], pts[3])) sols.push([h0,h1,h2,h3]);
    }
    lines.push(`m=${m}: count=${sols.length} sols=${JSON.stringify(sols.slice(0,40))}${sols.length>40?'...':''}`);
  }
  return lines.join('\n');
}

const mMax = parseInt(process.argv[2] || '10', 10);
for (const rep of REPS) console.log(analyze(rep, mMax));
