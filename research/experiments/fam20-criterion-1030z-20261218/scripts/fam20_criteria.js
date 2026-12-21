'use strict';
// fam20_criteria.js — closed-form candidate windows; verify completeness; derive criterion
const fs = require('fs');
const rows = JSON.parse(fs.readFileSync('/home/user/work/fam20-pmax3000.json', 'utf8'));

// candidates as coordinate templates over the 20-point label set
// points: (m,0),(A,T),(T,A),(B,S),(S,B) and unit images
function mk(m, A, T, B, S) {
  const P = {
    m0: [m, 0],
    AT: [A, T], TA: [T, A], BS: [B, S], SB: [S, B],
    AT_: [A, -T], TA_: [T, -A], BS_: [B, -S], SB_: [S, -B],
  };
  const F = [P.m0, P.TA_, P.TA, P.SB_, P.SB];            // {(m,0),(T,±A),(S,±B)}
  const VTB = [P.m0, P.TA_, P.TA, P.BS, P.BS_];           // {(m,0),(T,±A),(B,±S)}
  const St1 = [P.m0, P.AT, P.TA, P.BS, P.SB];             // all PQ + axis
  const St3 = [P.m0, P.AT, P.TA, P.BS, P.BS_];            // {(m,0),(A,T),(T,A),(B,±S)}
  const D1 = [P.m0, P.TA_, P.TA, P.BS, P.SB];             // {(m,0),(T,±A),(B,S),(S,B)}
  return { F, VTB, St1, St3, D1 };
}
function WD(pts) {
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  let u0 = Infinity, u1 = -Infinity, v0 = Infinity, v1 = -Infinity;
  for (const [x, y] of pts) {
    if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
    const u = x - y, v = x + y;
    if (u < u0) u0 = u; if (u > u1) u1 = u; if (v < v0) v0 = v; if (v > v1) v1 = v;
  }
  return { W: Math.max(x1 - x0, y1 - y0), D: Math.max(u1 - u0, v1 - v0) };
}
const out = [];
let bad = 0;
for (const r of rows) {
  if (r.W === undefined) continue;
  const p = r.p, u = r.u, v = r.v;
  const qq = Math.abs(u * u - v * v), rr = 2 * u * v;
  const a = Math.min(qq, rr), b = Math.max(qq, rr);
  const m = p * p, A = p * a, T = p * b, B = 2 * a * b, S = b * b - a * a;
  const C = mk(m, A, T, B, S);
  const wF = WD(C.F).W, dF = WD(C.F).D;
  const wVTB = WD(C.VTB).W, dVTB = WD(C.VTB).D;
  const wSt1 = WD(C.St1).W, dSt1 = WD(C.St1).D;
  const wSt3 = WD(C.St3).W, dSt3 = WD(C.St3).D;
  const wD1 = WD(C.D1).W, dD1 = WD(C.D1).D;
  const Wc = Math.min(wF, wSt1, wSt3), Dc = Math.min(dF, dVTB, dSt3, dD1);
  const ok = (Wc === r.W && Dc === r.D);
  if (!ok) { bad++; console.log('CANDIDATE MISMATCH p=' + p + ' cand W=' + Wc + ' D=' + Dc + ' vs brute W=' + r.W + ' D=' + r.D); }
  out.push({
    p, u, v, a, b, m, A, T, B, S,
    SgeA: S >= A, BgT: B > T, BgS: B > S,
    wF, wSt1, wSt3, dF, dVTB, dSt3, dD1,
    W: r.W, D: r.D, fail: r.fail,
    wArg: [wF === r.W ? 'F' : '', wSt1 === r.W ? 'St1' : '', wSt3 === r.W ? 'St3' : ''].filter(Boolean),
    dArg: [dF === r.D ? 'F' : '', dVTB === r.D ? 'VTB' : '', dSt3 === r.D ? 'St3' : '', dD1 === r.D ? 'D1' : ''].filter(Boolean),
  });
}
console.log('candidate-formula mismatches:', bad, 'of', out.length);
fs.writeFileSync('/home/user/work/fam20-cand.json', JSON.stringify(out));
// analysis: cross-tab of fail vs S>=A and vs candidate argmin patterns
const fails = out.filter(o => o.fail), nonf = out.filter(o => !o.fail);
console.log('failures with S<A:', fails.filter(o => !o.SgeA).length);
console.log('nonfailures with S<A:', nonf.filter(o => !o.SgeA).length);
console.log('failures with S>=A:', fails.filter(o => o.SgeA).length);
// for nonfailures with S>=A: which condition fails (wSt1<4ab or wSt3<4ab or some d<4ab)?
const nfS = nonf.filter(o => o.SgeA);
const c = { wSt1: 0, wSt3: 0, dVTB: 0, dSt3: 0, dD1: 0, dF: 0 };
for (const o of nfS) {
  const v4 = 4 * o.a * o.b;
  if (o.wSt1 < v4) c.wSt1++;
  if (o.wSt3 < v4) c.wSt3++;
  if (o.dVTB < v4) c.dVTB++;
  if (o.dSt3 < v4) c.dSt3++;
  if (o.dD1 < v4) c.dD1++;
  if (o.dF < v4) c.dF++;
}
console.log('nonfail S>=A count:', nfS.length, 'below-4ab counts:', JSON.stringify(c));
// failures: check all candidates >= 4ab
let fbad = 0;
for (const o of fails) {
  const v4 = 4 * o.a * o.b;
  if (!(o.wSt1 >= v4 && o.wSt3 >= v4 && o.dVTB >= v4 && o.dSt3 >= v4 && o.dD1 >= v4 && o.dF >= v4)) fbad++;
}
console.log('failures violating all>=4ab:', fbad);
