'use strict';
// fam20_completeness_numeric.js — check W(X) = min(2B, max(T,B), T+S) numerically over
// ALL 15504 5-subsets x dense t-grid, per V-order regime. Also check which global
// disjuncts hold on R1 (>= B globally or >= T+S globally) to plan the exact proof.
// a=1 scaling: A=s, T=ts, B=2t, S=t^2-1, m=1+t^2, s=sqrt(1+t^2).
const N_SUB = 15504;
function buildSubsets() {
  const subs = [];
  const rec = (start, cur) => {
    if (cur.length === 5) { subs.push(cur.slice()); return; }
    for (let i = start; i < 20; i++) { cur.push(i); rec(i + 1, cur); cur.pop(); }
  };
  rec(0, []);
  return subs;
}
// point coords by index o*4+k, bases o0=(m,0), o1=(A,T), o2=(T,A), o3=(B,S), o4=(S,B)
function coord(o, k, t, s) {
  const m = 1 + t * t, A = s, T = t * s, B = 2 * t, S = t * t - 1;
  const bases = [[m, 0], [A, T], [T, A], [B, S], [S, B]];
  const [x, y] = bases[o];
  return [[x, -y, -x, y][k], [y, x, -y, -x][k]];
}
const subs = buildSubsets();
console.log('subsets:', subs.length);
// regimes: grid of t values
const grids = {
  R1: [], R2: [], R3: [],
};
const SQ3 = Math.sqrt(3), P12 = 1 + Math.sqrt(2), SQ15 = Math.sqrt(15);
for (let i = 0; i <= 4000; i++) {
  const t = 1 + (SQ3 - 1) * i / 4000;
  if (i > 0 && i < 4000) grids.R1.push(t);
}
for (let i = 0; i <= 4000; i++) {
  const t = SQ3 + (P12 - SQ3) * i / 4000;
  if (i > 0 && i < 4000) grids.R2.push(t);
}
for (let i = 0; i <= 8000; i++) {
  const t = P12 * Math.pow(60 / P12, i / 8000); // log grid to 60
  if (i > 0) grids.R3.push(t);
}
// per (subset, regime): track min over grid of [max(xs,ys) - mu]
let viol = 0;
const r1global = { Bonly: 0, TSonly: 0, both: 0, neither: 0 };
for (let si = 0; si < subs.length; si++) {
  const sub = subs[si];
  const stat = { R1: Infinity, R2: Infinity, R3: Infinity };
  const r1B = Infinity, r1TS = Infinity; // per-subset minima of max(xs,ys)-B and -(T+S)
  let r1Bmin = Infinity, r1TSmin = Infinity;
  for (const [reg, ts] of Object.entries(grids)) {
    let worst = Infinity;
    for (const t of ts) {
      const s = Math.sqrt(1 + t * t);
      const B = 2 * t, T = t * s, S = t * t - 1;
      let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
      for (const i of sub) {
        const [x, y] = coord(Math.floor(i / 4), i % 4, t, s);
        if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
      }
      const span = Math.max(x1 - x0, y1 - y0);
      let mu;
      if (reg === 'R1') mu = Math.min(B, T + S);
      else if (reg === 'R2') mu = T;
      else mu = (t < SQ15) ? T : 2 * B;
      const d = span - mu;
      if (d < worst) worst = d;
      if (reg === 'R1') {
        if (span - B < r1Bmin) r1Bmin = span - B;
        if (span - (T + S) < r1TSmin) r1TSmin = span - (T + S);
      }
    }
    stat[reg] = worst;
    if (worst < -1e-9) { viol++; if (viol < 20) console.log('VIOLATION subset ' + sub.join(',') + ' ' + reg + ' margin=' + worst); }
  }
  // R1 global disjunction stats
  if (r1Bmin >= -1e-9 && r1TSmin >= -1e-9) r1global.both++;
  else if (r1Bmin >= -1e-9) r1global.Bonly++;
  else if (r1TSmin >= -1e-9) r1global.TSonly++;
  else r1global.neither++;
}
console.log('violations (margin < -1e-9):', viol);
console.log('R1 global disjuncts: both=' + r1global.both + ' Bonly=' + r1global.Bonly + ' TSonly=' + r1global.TSonly + ' NEITHER=' + r1global.neither);
