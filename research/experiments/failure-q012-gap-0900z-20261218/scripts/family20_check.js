'use strict'; // family20_check.js — the m = p^2 (size-20) q0=1 family.
// circle of m^2 = p^4: axis(4) + P1 = p*pi^2 orbit (8) + P2 = pi^4 orbit (8).
// Compute W, D by full C(20,5) brute force; find minimizing 5-subsets; classify.
const fs = require('fs');
function isqrt(n){ let r = Math.floor(Math.sqrt(n)); while (r*r > n) r--; while ((r+1)*(r+1) <= n) r++; return r; }
function isPrime(n){ for (let d = 2; d*d <= n; d++) if (n%d===0) return false; return n > 1; }
function gauss(p){ for (let v = 1; v*v < p; v++){ const u = isqrt(p - v*v); if (u > v && u*u + v*v === p) return [u, v]; } return null; }
function reps(M){ const out = []; for (let x = 0; x*x <= M; x++){ const s = M - x*x, y = isqrt(s); if (y*y !== s) continue;
  if (x === 0){ if (y === 0) out.push([0,0]); else out.push([0,y],[0,-y]); }
  else if (y === 0) out.push([x,0],[-x,0]);
  else if (x === y) out.push([x,x],[x,-x],[-x,x],[-x,-x]);
  else out.push([x,y],[x,-y],[-x,y],[-x,-y]); } return out; }
function bruteWD(pts){
  const n = pts.length; let W = Infinity, D = Infinity; const wwin = [], dwin = [];
  const tp = pts.map(p => [p[0]-p[1], p[0]+p[1]]);
  const idx = [...Array(n).keys()];
  const combs = (arr, k) => { const res = []; const rec = (start, cur) => { if (cur.length === k){ res.push(cur.slice()); return; } for (let i = start; i < arr.length; i++){ cur.push(arr[i]); rec(i+1, cur); cur.pop(); } }; rec(0, []); return res; };
  for (const c of combs(idx, 5)){
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    for (const i of c){ const p = pts[i]; if (p[0]<x0)x0=p[0]; if (p[0]>x1)x1=p[0]; if (p[1]<y0)y0=p[1]; if (p[1]>y1)y1=p[1]; }
    const w = Math.max(x1-x0, y1-y0);
    if (w < W){ W = w; wwin.length = 0; wwin.push(c.slice()); } else if (w === W && wwin.length < 8) wwin.push(c.slice());
    let u0 = Infinity, u1 = -Infinity, v0 = Infinity, v1 = -Infinity;
    for (const i of c){ const p = tp[i]; if (p[0]<u0)u0=p[0]; if (p[0]>u1)u1=p[0]; if (p[1]<v0)v0=p[1]; if (p[1]>v1)v1=p[1]; }
    const d = Math.max(u1-u0, v1-v0);
    if (d < D){ D = d; dwin.length = 0; dwin.push(c.slice()); } else if (d === D && dwin.length < 8) dwin.push(c.slice());
  }
  return { W, D, wwin, dwin };
}
function label(pts, i){ const [x, y] = pts[i]; const ax = Math.abs(x), ay = Math.abs(y);
  if (x === 0 || y === 0) return 'AX';
  return 'P'; }
const PMAX = parseInt(process.env.PMAX || '200', 10);
const rows = [];
for (let p = 5; p <= PMAX; p += 4){
  if (!isPrime(p)) continue;
  const [u, v] = gauss(p);
  const m = p*p, M = m*m;
  const R = reps(M);
  if (R.length !== 20) { rows.push({ p, u, v, size: R.length, note: 'size!=20' }); continue; }
  const { W, D, wwin, dwin } = bruteWD(R);
  const fail = W === D;
  // classify the W-minimizing subset: count axis points and pairs
  const cls = win => win.map(c => { const ax = c.filter(i => label(R, i) === 'AX').length;
    const pr = 5 - ax; return `ax${ax}`; });
  rows.push({ p, u, v, m, W, D, fail, wTypes: [...new Set(cls(wwin))], dTypes: [...new Set(cls(dwin))] });
}
console.log('p u v m W D fail wTypes dTypes');
for (const r of rows){ if (r.note){ console.log(r.p, r.note); continue; }
  console.log(`${r.p} ${r.u} ${r.v} ${r.m} ${r.W} ${r.D} ${r.fail} ${JSON.stringify(r.wTypes)} ${JSON.stringify(r.dTypes)}`); }
fs.writeFileSync(__dirname + '/outputs-family20.json', JSON.stringify(rows, null, 1));
