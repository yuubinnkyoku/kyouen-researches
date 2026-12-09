#!/usr/bin/env node
'use strict';
// extract_bc_33m.js — F軌道の(b,c)解集合の抽出（差分座標・並進不変性: a=0で判定）
//
// 各軌道代表 cols=[p0,p1,p2,p3] について h=(a, a+b, a+c, a+λb+μc)（アフィン係数は
// orbit_conditions_33m.js と同じ導出）。共円条件は高さの全体並進で不変なので a=0 で
// 判定してよい。(b,c) ∈ [−R,R]² の解集合を出力する。
//
// 実行例: node extract_bc_33m.js 30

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
  { name: 'zeroJ 0,2,4,7', cols: [[0,0],[0,2],[1,1],[2,1]], bScale: 2 }, // b'=2k, h3 = a−k+2c
  { name: 'zeroK 0,4,5,7', cols: [[0,0],[1,1],[1,2],[2,1]] },
  { name: 'rectL 0,1,6,7', cols: [[0,0],[0,1],[2,0],[2,1]] },
  { name: 'sqM 0,2,6,8',    cols: [[0,0],[0,2],[2,0],[2,2]] },
  { name: 'diaN 1,3,5,7',   cols: [[0,1],[1,0],[1,2],[2,1]] },
  { name: 'unit 0,1,3,4',  cols: [[0,0],[0,1],[1,0],[1,1]] },
];

function affineSub(cols) {
  const [[x0,y0],[x1,y1],[x2,y2]] = cols;
  const det = (x1-x0)*(y2-y0) - (y1-y0)*(x2-x0);
  const [x3,y3] = cols[3];
  function solve3(h0,h1,h2) {
    const a = ((y2-y0)*h1 + (y0-y1)*h2 + (y1-y2)*h0) / det;
    const b = ((x2-x1)*h0 + (x0-x2)*h1 + (x1-x0)*h2) / det;
    const g = h0 - a*x0 - b*y0;
    return g + a*x3 + b*y3;
  }
  // h3 = c0*h0 + c1*h1 + c2*h2（h=(a,a+b,a+c,h3) なら λ=c1, μ=c2, c0=1−λ−μ）
  const c0 = solve3(1,0,0), c1 = solve3(0,1,0), c2 = solve3(0,0,1);
  return { det, c0, c1, c2 };
}

const R = parseInt(process.argv[2] || '30', 10);
for (const rep of REPS) {
  const af = affineSub(rep.cols);
  const D = af.det;
  const C0 = Math.round(af.c0*D), C1 = Math.round(af.c1*D), C2 = Math.round(af.c2*D);
  // h3 = a + (C1·b' + C2·c)/D（b' = 実高さ差 h1−h0・並進不変より a=0 で判定）。
  // bScale 付き軌道（zeroJ）は b' = bs·k。整数整合条件: D | (C1·b' + C2·c)。
  const bs = rep.bScale || 1;
  const sols = [];
  for (let b = -R; b <= R; b++) for (let c = -R; c <= R; c++) {
    const bp = bs * b;
    const num = C1 * bp + C2 * c;
    if (num % D !== 0) continue;
    const h3 = num / D;
    const pts = rep.cols.map((col, i) => [col[0], col[1], [0, bp, c, h3][i]]);
    if (concyclic4Exact(pts[0], pts[1], pts[2], pts[3])) sols.push([b, c]);
  }
  const lamStr = D === 1 ? `${C1}` : `${C1}/${D}`;
  const muStr = D === 1 ? `${C2}` : `${C2}/${D}`;
  const vname = rep.bScale ? '(k,c)' : '(b,c)';
  console.log(`${rep.name}: h3 = a + (${lamStr})b' + (${muStr})c | ${vname} sols in [-${R},${R}]: count=${sols.length}`);
  console.log('  ' + JSON.stringify(sols));
}
