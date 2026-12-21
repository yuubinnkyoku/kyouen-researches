#!/usr/bin/env node
'use strict';
// k16probe.js — targeted spot probe INSIDE a thin contamination layer.
//
// inv3's spot sampling (mid + outermost rational spot, B<=20) can MISS a thin
// layer: at k=16 ep- the eq1 layer is [0, w*] with w* ~ 0.0272, and both
// sampled spots fall outside it, so inv3-ext records contam=0 there. This
// script probes a chosen rational spot strictly inside the window AND inside
// the layer, enumerates ALL achieving 5-subsets of the layer's form, and
// classifies each on the 1200-point window grid (achievement intervals +
// branch identity), confirming the layer is populated by boundary-only
// contaminated subsets.
//
// Default: k=16, ep-, form +2g30 (=+2g{X-2}), spot (1377,71):
//   theta = atan(71/1377) ~ 0.0515157 -> w ~ 0.0166 in (0, w*).
// Usage: node k16probe.js [A B]     (default 1377 71)
const PI = Math.PI;
function cipow(z, n) { let x = 1n, y = 0n; for (let i = 0; i < n; i++) { const nx = x*z[0]-y*z[1], ny = x*z[1]+y*z[0]; x = nx; y = ny; } return [x, y]; }
function atoms(K, A, B) { const N = BigInt(A*A+B*B); const z = [BigInt(A), BigInt(B)]; const vals = [];
  for (let r = 1; r <= K; r++) { const w = cipow(z, 2*r); let nk = 1n; for (let i = 0; i < K-r; i++) nk *= N; vals.push(nk*(w[1]-w[0])); vals.push(nk*(w[1]+w[0])); }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N; vals.push(nk); return vals; }
const { model_points } = require('./model.js');
function atomTrig(K, idx, theta) { if (idx === 2*K) return Math.SQRT1_2; const r = (idx>>1)+1; const a = 2*r; return (idx&1)===0 ? Math.sin(a*theta-PI/4) : Math.sin(a*theta+PI/4); }
function pointUV(K, i) { if (i === 0) return [2*K,-1,2*K,1]; if (i === 1) return [2*K,1,2*K,-1]; const t = i-2, r = (t>>2)+1, p = t&3; const fI = 2*(r-1), gI = 2*(r-1)+1;
  if (p === 0) return [gI,-1,fI,-1]; if (p === 1) return [fI,-1,gI,-1]; if (p === 2) return [fI,1,gI,1]; return [gI,1,fI,1]; }
const K = 16, A = parseInt(process.argv[2] || '1377', 10), B = parseInt(process.argv[3] || '71', 10);
const th = Math.atan2(B, A);
const th0 = PI/(4*K-4), thO = PI/(4*K-3); // ep- window: (thO, th0), w=0 outer / w=1 theta0
const wPos = (th - thO)/(th0 - thO);
console.log(`k=${K} ep- spot (${A},${B}): theta = ${th} w = ${wPos.toFixed(4)} (eq1 layer: [0, w*~0.0272])`);
const pts = model_points(K, A, B); const NP = pts.length;
const vals = atoms(K, A, B);
const g30 = vals[29]; // g_{30}: idx 2(r-1)+1 with 2r=30 -> r=15 -> idx 29
const target = 2n * g30; // form +2g30
const subs = [];
const U = new Array(5), V = new Array(5); const idx = [0,0,0,0,0];
for (idx[0] = 0; idx[0] < NP-4; idx[0]++) { U[0] = pts[idx[0]][0]-pts[idx[0]][1]; V[0] = pts[idx[0]][0]+pts[idx[0]][1];
  let ulo0=U[0],uhi0=U[0],vlo0=V[0],vhi0=V[0];
  for (idx[1] = idx[0]+1; idx[1] < NP-3; idx[1]++) { U[1] = pts[idx[1]][0]-pts[idx[1]][1]; V[1] = pts[idx[1]][0]+pts[idx[1]][1];
    let ulo=ulo0,uhi=uhi0,vlo=vlo0,vhi=vhi0; if(U[1]<ulo)ulo=U[1]; if(U[1]>uhi)uhi=U[1]; if(V[1]<vlo)vlo=V[1]; if(V[1]>vhi)vhi=V[1];
    const ulo1=ulo,uhi1=uhi,vlo1=vlo,vhi1=vhi;
    for (idx[2] = idx[1]+1; idx[2] < NP-2; idx[2]++) { U[2] = pts[idx[2]][0]-pts[idx[2]][1]; V[2] = pts[idx[2]][0]+pts[idx[2]][1];
      ulo=ulo1;uhi=uhi1;vlo=vlo1;vhi=vhi1; if(U[2]<ulo)ulo=U[2]; if(U[2]>uhi)uhi=U[2]; if(V[2]<vlo)vlo=V[2]; if(V[2]>vhi)vhi=V[2];
      const ulo2=ulo,uhi2=uhi,vlo2=vlo,vhi2=vhi;
      for (idx[3] = idx[2]+1; idx[3] < NP-1; idx[3]++) { U[3] = pts[idx[3]][0]-pts[idx[3]][1]; V[3] = pts[idx[3]][0]+pts[idx[3]][1];
        ulo=ulo2;uhi=uhi2;vlo=vlo2;vhi=vhi2; if(U[3]<ulo)ulo=U[3]; if(U[3]>uhi)uhi=U[3]; if(V[3]<vlo)vlo=V[3]; if(V[3]>vhi)vhi=V[3];
        const ulo3=ulo,uhi3=uhi,vlo3=vlo,vhi3=vhi;
        for (idx[4] = idx[3]+1; idx[4] < NP; idx[4]++) { U[4] = pts[idx[4]][0]-pts[idx[4]][1]; V[4] = pts[idx[4]][0]+pts[idx[4]][1];
          let ulo4=ulo3,uhi4=uhi3,vlo4=vlo3,vhi4=vhi3; if(U[4]<ulo4)ulo4=U[4]; if(U[4]>uhi4)uhi4=U[4]; if(V[4]<vlo4)vlo4=V[4]; if(V[4]>vhi4)vhi4=V[4];
          const us = uhi4-ulo4, vs = vhi4-vlo4; const val = us > vs ? us : vs;
          if (val === target) subs.push(idx.slice());
        } } } } }
console.log('achieving 5-subsets of +2g30 at spot:', subs.length);
const nGrid = 1200;
for (const S of subs) {
  const uv = S.map(i => pointUV(K, i));
  const intervals = []; let inInt = false, startW = 0; let uId = true, vId = true;
  for (let g = 0; g <= nGrid; g++) {
    const t = thO + (g/nGrid)*(th0-thO); // w = g/nGrid
    let umax=-1e9,umin=1e9,vmax=-1e9,vmin=1e9;
    for (const [ui,si,vi,sv] of uv) { const u = si*atomTrig(K,ui,t), v = sv*atomTrig(K,vi,t); if(u>umax)umax=u; if(u<umin)umin=u; if(v>vmax)vmax=v; if(v<vmin)vmin=v; }
    const su = umax-umin, sv2 = vmax-vmin, fv = 2*atomTrig(K,29,t);
    if (Math.abs(su-fv) > 1e-9) uId = false; if (Math.abs(sv2-fv) > 1e-9) vId = false;
    const box = Math.max(su,sv2); const ach = Math.abs(box-fv) < 1e-9;
    if (ach && !inInt) { inInt = true; startW = g/nGrid; }
    if (!ach && inInt) { inInt = false; intervals.push([startW, (g-1)/nGrid]); }
  }
  if (inInt) intervals.push([startW, 1]);
  console.log('  sub [' + S.join(',') + '] uId=' + uId + ' vId=' + vId + ' intervals=' + JSON.stringify(intervals));
}
