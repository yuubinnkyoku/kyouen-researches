'use strict';
// fam20_analyze.js — structural analysis of W/D-minimizing 5-subsets for m=p^2 family
// Points: 20 lattice points on x^2+y^2=p^4, grouped in 5 orbits under units:
//  o0: (m,0); o1: (A,T); o2: (T,A); o3: (B,S); o4: (S,B)
// W = min over C(20,5) of max(xrange,yrange); D = same in (x-y,x+y) coords.
const fs = require('fs');
const rows = JSON.parse(fs.readFileSync('/home/user/work/fam20-pmax3000.json', 'utf8'));

function buildPoints(m, A, T, B, S) {
  const bases = [[m, 0], [A, T], [T, A], [B, S], [S, B]];
  const pts = []; const label = [];
  // unit^k * (x,y): k=0:(x,y) k=1:(-y,x) k=2:(-x,-y) k=3:(y,-x)
  for (let o = 0; o < 5; o++) for (let k = 0; k < 4; k++) {
    const [x, y] = bases[o];
    const px = [x, -y, -x, y][k], py = [y, x, -y, -x][k];
    pts.push([px, py]); label.push('o' + o + 'u' + k);
  }
  const lookup = {};
  for (let i = 0; i < 20; i++) lookup[pts[i][0] + ',' + pts[i][1]] = label[i];
  return { pts, lookup };
}
function transforms() {
  // 8 D4 transforms as functions (x,y)->(x',y')
  const rots = [
    (x, y) => [x, y], (x, y) => [-y, x], (x, y) => [-x, -y], (x, y) => [y, -x],
  ];
  const out = [];
  for (const r of rots) { out.push(r); out.push((x, y) => { const [a, b] = r(x, -y); return [a, -b]; }); }
  return out;
}
const TF = transforms();
function canonKey(sub, lookup) {
  let best = null;
  for (const tf of TF) {
    const labs = sub.map(p => { const [x, y] = tf(p[0], p[1]); return lookup[x + ',' + y]; }).sort();
    const k = labs.join(' ');
    if (best === null || k < best) best = k;
  }
  return best;
}
function measure(pts) {
  const n = pts.length;
  const tp = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const idx = [...Array(n).keys()];
  let W = Infinity, D = Infinity; const wwin = [], dwin = [];
  const rec = (start, cur) => {
    if (cur.length === 5) {
      let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
      for (const i of cur) { const p = pts[i]; if (p[0] < x0) x0 = p[0]; if (p[0] > x1) x1 = p[0]; if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1]; }
      const w = Math.max(x1 - x0, y1 - y0);
      if (w < W) { W = w; wwin.length = 0; wwin.push(cur.slice()); } else if (w === W && wwin.length < 12) wwin.push(cur.slice());
      let u0 = Infinity, u1 = -Infinity, v0 = Infinity, v1 = -Infinity;
      for (const i of cur) { const p = tp[i]; if (p[0] < u0) u0 = p[0]; if (p[0] > u1) u1 = p[0]; if (p[1] < v0) v0 = p[1]; if (p[1] > v1) v1 = p[1]; }
      const d = Math.max(u1 - u0, v1 - v0);
      if (d < D) { D = d; dwin.length = 0; dwin.push(cur.slice()); } else if (d === D && dwin.length < 12) dwin.push(cur.slice());
      return;
    }
    for (let i = start; i < n; i++) { cur.push(i); rec(i + 1, cur); cur.pop(); }
  };
  rec(0, []);
  return { W, D, wwin, dwin };
}

const out = [];
for (const r of rows) {
  if (r.W === undefined) continue;
  const p = r.p, u = r.u, v = r.v;
  const q = Math.abs(u * u - v * v), rr = 2 * u * v;
  const m = p * p;
  const A = p * Math.min(q, rr), T = p * Math.max(q, rr);
  const B = 2 * q * rr, S = Math.abs(q * q - rr * rr);
  const { pts, lookup } = buildPoints(m, A, T, B, S);
  const { W, D, wwin, dwin } = measure(pts);
  if (W !== r.W || D !== r.D) { console.error('MISMATCH vs published p=' + p); }
  const wkeys = [...new Set(wwin.map(c => canonKey(c.map(i => pts[i]), lookup)))];
  const dkeys = [...new Set(dwin.map(c => canonKey(c.map(i => pts[i]), lookup)))];
  out.push({ p, u, v, q, r: rr, m, A, T, B, S, W, D, fail: W === D, wkeys, dkeys });
}
fs.writeFileSync('/home/user/work/fam20-struct.json', JSON.stringify(out));
// summary: group by (wkey-set, dkey-set)
const groups = {};
for (const o of out) {
  const k = o.wkeys.join('|') + ' ## ' + o.dkeys.join('|');
  (groups[k] = groups[k] || []).push(o.p);
}
console.log('num distinct (Wclass,Dclass) groups:', Object.keys(groups).length);
for (const [k, ps] of Object.entries(groups)) {
  console.log('---');
  console.log('count=' + ps.length + ' primes(sample): ' + ps.slice(0, 12).join(','));
  console.log('W-classes: ' + k.split(' ## ')[0]);
  console.log('D-classes: ' + k.split(' ## ')[1]);
}
