'use strict';
// D9-SLICE k=31..40 gap fill: engine H(s+k;X;s-9) vs d9claim for s=1..18.
// Residuals (parametric misses) are reported; EXC rows at k>=31 are NOT
// recorded into d9slice_exc.js by default (they extend the envelope; use
// --record to append). This measures law quality in the k-extension band.
const fs = require('fs');
const { H } = require('./engine.js');
const { d9claim } = require('./claims_d9slice.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const record = process.argv.includes('--record');
let EXC = {};
try { EXC = require('./d9slice_exc.js'); } catch (e) {}
let tot = 0, bad = 0, badfam = 0;
const groups = {};
const profs = [];
for (let s = 1; s <= 18; s++) {
  for (const X of parts(s)) {
    const base = s % 2;
    let prof = '';
    let mism = [];
    for (let k = 61; k <= 100; k++) {
      const v = H(s + k, X, s - 9);
      const p = d9claim(s, X, k);
      tot++;
      prof += v === base ? '.' : String(v);
      if (v !== p) { bad++; mism.push(k + ':p' + p + '!=e' + v); }
    }
    profs.push({ s, X, base, prof });
    if (mism.length) {
      badfam++;
      groups['[' + X.join(',') + '] s=' + s] = mism;
      if (record) {
        const key = '[' + X.join(',') + ']';
        for (const m of mism) {
          const kk = +m.split(':')[0];
          const av = +m.split('!=e')[1];
          (EXC[key] = EXC[key] || {})[kk] = av;
        }
      }
    }
  }
  process.stderr.write('s=' + s + ' done (bad=' + bad + ')\n');
}
console.log('k61-100: points=' + tot + ' bad=' + bad + ' mismatched-families=' + badfam);
const keys = Object.keys(groups).sort((a, b) => parseInt(a.split(' ')[1]) - parseInt(b.split(' ')[1]) || a.localeCompare(b));
for (const k of keys.slice(0, 50)) console.log('  ' + k + '  ' + groups[k].join(' '));
if (keys.length > 50) console.log('  ... +' + (keys.length - 50) + ' more');
fs.writeFileSync('d9slice_census_k61_100.json', '[\n' + profs.map(r => JSON.stringify(r)).join(',\n') + '\n]');
console.log('wrote d9slice_census_k61_100.json (' + profs.length + ' families)');
if (record) {
  const body = '// AUTO-GENERATED: census residuals (gen_exc.js) + OOS-confirmed rows (oos_d9slice.js --record).\n' +
    '// family -> { k: H value } where d9par mispredicts. Rows with s>=19 are engine-confirmed.\n' +
    'module.exports = ' + JSON.stringify(EXC) + ';\n';
  fs.writeFileSync('d9slice_exc.js', body);
  fs.writeFileSync('d9slice_exc.json', JSON.stringify(EXC));
  console.log('recorded EXC -> d9slice_exc.js');
}
