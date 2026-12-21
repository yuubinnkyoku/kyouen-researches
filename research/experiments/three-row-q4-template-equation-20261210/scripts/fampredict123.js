// fampredict123.js: family attribution of the span table and predicted
// inflows beyond the exhaustion bound (K2076 amend 11 candidate).
// Uses fam123.js family definitions; spans computed with BigInt.
'use strict';
function seqFib(n) { const F = [0n, 1n]; for (let i = 2; i <= n; i++) F.push(F[i - 1] + F[i - 2]); return F; }
function seqLuc(n) { const L = [2n, 1n]; for (let i = 2; i <= n; i++) L.push(L[i - 1] + L[i - 2]); return L; }
function seqPell(n) { const P = [0n, 1n]; for (let i = 2; i <= n; i++) P.push(2n * P[i - 1] + P[i - 2]); return P; }
function seqQC(n) { const Q = [1n, 1n]; for (let i = 2; i <= n; i++) Q.push(2n * Q[i - 1] + Q[i - 2]); return Q; }
const N = 400;
const F = seqFib(N), L = seqLuc(N), P = seqPell(N), Q = seqQC(N);
const fams = [
  { name: 'A', sys: 1, kmin: 0, kmax: 150, span: k => L[2 * k + 4] },
  { name: 'B', sys: 1, kmin: 0, kmax: 150, span: k => 3n * L[2 * k + 2] },
  { name: 'C', sys: 1, kmin: 0, kmax: 150, span: k => Q[2 * k + 4] },
  { name: 'D', sys: 1, kmin: 1, kmax: 150, span: k => Q[2 * k + 2] + Q[2 * k - 2] },
  { name: 'E', sys: 2, kmin: 1, kmax: 150, span: k => Q[2 * k + 2] + Q[2 * k - 2] },
  { name: 'F', sys: 2, kmin: 1, kmax: 50, span: k => 3n * L[6 * k] },
  { name: 'G', sys: 3, kmin: 1, kmax: 150, span: k => 3n * P[2 * k + 1] },
  { name: 'H', sys: 3, kmin: 0, kmax: 50, span: k => 3n * F[6 * k + 9] / 2n },
];
// attribution: span -> family labels (members), for span <= 30000
const LO = BigInt(process.env.LO || '30000');
const HI = BigInt(process.env.HI || '1000000');
const attr = new Map(); // span -> Set(fam_k)
for (const f of fams) {
  for (let k = f.kmin; k <= f.kmax; k++) {
    const s = f.span(k);
    if (s > HI) break;
    if (!attr.has(s)) attr.set(s, new Set());
    attr.get(s).add(f.name + (f.name === 'F' || f.name === 'H' ? '_' + k : '_' + k));
  }
}
attr.set(6n, new Set(['sporadic(z=0,sys1+2)']));
const spans = Array.from(attr.keys()).sort((a, b) => a < b ? -1 : a > b ? 1 : 0);
console.log('# family attribution of (1,2,3) spans (sporadic span 6 included)');
let prev = null;
for (const s of spans) {
  const labs = Array.from(attr.get(s)).sort().join(' ');
  if (s <= LO) console.log('span ' + s + '  ' + labs);
  else console.log('PRED span ' + s + '  ' + labs + (prev && s < prev ? '' : ''));
  prev = s;
}
// per-system span sets
const bySys = { 1: new Set(), 2: new Set(), 3: new Set() };
for (const f of fams) for (let k = f.kmin; k <= f.kmax; k++) { const s = f.span(k); if (s <= LO) bySys[f.sys].add(s); }
bySys[1].add(6n); bySys[2].add(6n);
const arr = st => Array.from(st).sort((a, b) => a < b ? -1 : 1).join(',');
console.log('# sys1 spans <= ' + LO + ': ' + arr(bySys[1]));
console.log('# sys2 spans <= ' + LO + ': ' + arr(bySys[2]));
console.log('# sys3 spans <= ' + LO + ': ' + arr(bySys[3]));
const subset = (a, b) => Array.from(a).every(x => b.has(x));
console.log('# sys2 spans subset of sys1 spans: ' + subset(bySys[2], bySys[1]));
// next inflows beyond LO (predictions from the conjecture)
const nexts = spans.filter(s => s > LO && s <= HI);
console.log('# predicted inflows in (' + LO + ', ' + HI + ']: ' + nexts.map(s => s + '(m=' + (s + 1n) + ')').join(' '));
