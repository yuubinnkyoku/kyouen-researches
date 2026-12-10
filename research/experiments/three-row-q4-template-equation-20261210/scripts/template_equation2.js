// template_equation2.js — refined: degenerate filtering, multiplicity s(k),
// fast scan to X=20000, density trends, C(m) predictions m=55..100.
'use strict';
const fs = require('fs');
function solutions(K) {
  const out = [];
  for (let k = 3; k <= K; k++) {
    // D = k^2-8a(k-a)-8 >= 0 needs u=k-2a >= sqrt((k^2+8)/2) -> a <= (k-u_min)/2
    const umin0 = Math.ceil(Math.sqrt((k * k + 8) / 2));
    const umin = (umin0 + k) % 2 !== 0 ? umin0 + 1 : umin0;
    for (let u = umin; u <= k; u += 2) { // u = k-2a, same parity as k
      const a = (k - u) / 2;
      if (a < 0) break;
      const D = 2 * u * u - k * k - 8; // w^2
      if (D < 0) continue;
      const w = Math.round(Math.sqrt(D));
      if (w * w !== D) continue;
      if ((k - w) % 2 !== 0) continue;
      const b = (k - w) / 2;
      if (b < 0 || 2 * b > k) continue;
      if (w === 0) continue; // degenerate: row2 pair collapses (2b=k)
      // u===0 impossible (k^2+w^2+8=2u^2>0)
      out.push({ k, a, b, u, w });
    }
  }
  return out;
}
const sols = solutions(20000);
const sK = new Map(); // k -> #solutions
for (const s of sols) sK.set(s.k, (sK.get(s.k) || 0) + 1);
const ks = Array.from(sK.keys()).sort((x, y) => x - y);
console.log('nondegenerate solutions k<=20000: total=' + sols.length + ' distinct k=' + ks.length);
// density trends: distinct-k and total-solution
for (const X of [50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000]) {
  const nd = ks.filter(k => k <= X).length;
  const tot = sols.filter(s => s.k <= X).length;
  console.log(`  X=${X}: distinct=${nd} (dens ${ (nd / X).toFixed(4) })  total=${tot} (dens ${(tot / X).toFixed(4)})`);
}
// multiplicity histogram
const mult = new Map();
for (const [k, s] of sK) mult.set(s, (mult.get(s) || 0) + 1);
console.log('multiplicity histogram (s -> #k): ' + Array.from(mult.entries()).sort((a, b) => a[0] - b[0]).map(([s, n]) => `${s}:${n}`).join(' '));
// verify against known template spans <=53 (from m=54 dump)
const dump = JSON.parse(fs.readFileSync('output/classes_54.json', 'utf8'));
const tpl = new Set();
for (const e of dump) {
  const rows = e.cls.split('|');
  const prof = rows.map(r => r.length ? r.split(',').length : 0).join(',');
  if (prof === '2,2,2' && e.c[3] > 0) tpl.add(e.span);
}
const pred53 = ks.filter(k => k <= 53);
let ok = pred53.length === tpl.size && pred53.every(k => tpl.has(k));
console.log('template spans <=53 == predicted: ' + (ok ? 'PASS' : 'FAIL') + '  T=' + pred53.join(','));
// C(m) = 2*sum_{k<=m-1} s(k)*(m-k); predictions m=55..100
function Cpred(m) { let s = 0; for (const [k, sk] of sK) if (k <= m - 1) s += sk * (m - k); return 2 * s; }
const pred = [];
for (let m = 55; m <= 100; m++) pred.push(m + ':' + Cpred(m));
console.log('C(m) predictions m=55..100:');
for (let i = 0; i < pred.length; i += 10) console.log('  ' + pred.slice(i, i + 10).join(' '));
// comp2 = 36*C predictions too (the live run logs comp2 directly)
// growth-law fit: C(X)/X^2 trend at large X using the solution density
for (const X of [1000, 2000, 5000, 10000, 20000]) {
  let C = 0; for (const [k, sk] of sK) if (k <= X - 1) C += sk * (X - k);
  C *= 2;
  console.log(`  C(${X}) = ${C}, C/X^2 = ${(C / (X * X)).toFixed(5)}`);
}
fs.writeFileSync('output/template_solutions_20000.json', JSON.stringify(sols));
