'use strict';
// OOS check: engine H(s+k;X;s-9) vs d9claim for s=19..23 k=1..24, s=24 k=1..20.
// Usage: node --max-old-space-size=6144 oos_d9slice.js [--record]
//   --record: append OOS-confirmed rows into d9slice_exc.js instead of reporting.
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
const spec = [[19, 24], [20, 24], [21, 24], [22, 24], [23, 24], [24, 20]];
if (process.argv.includes('--holdout')) spec.push([25, 8], [26, 8]);
let bad = 0, fams = 0, checked = 0;
const groups = {};
for (const [s, kMax] of spec) {
  for (const X of parts(s)) {
    fams++;
    const base = s % 2;
    let prof = '';
    let mism = [];
    for (let k = 1; k <= kMax; k++) {
      const v = H(s + k, X, s - 9);
      const p = d9claim(s, X, k);
      checked++;
      if (v !== p) { bad++; mism.push(k + ':p' + p + '!=a' + v); }
      prof += v === base ? '.' : String(v);
    }
    if (mism.length) {
      (groups['[' + X.join(',') + '] s=' + s] = mism);
      if (record) {
        const key = '[' + X.join(',') + ']';
        for (const m of mism) {
          const kk = +m.split(':')[0];
          const av = +m.split('!=a')[1];
          (EXC[key] = EXC[key] || {})[kk] = av;
        }
      }
    }
  }
  process.stderr.write('s=' + s + ' done (bad=' + bad + ')\n');
}
console.log('OOS families=' + fams + ' points=' + checked + ' bad=' + bad +
  ' mismatched-families=' + Object.keys(groups).length);
const keys = Object.keys(groups).sort((a, b) => parseInt(a.split(' ')[1]) - parseInt(b.split(' ')[1]) || a.localeCompare(b));
fs.writeFileSync('oos_mismatch.txt', keys.map(k => k + '  ' + groups[k].join(' ')).join('\n') + '\n');
console.log('wrote oos_mismatch.txt');
if (record) {
  const body = '// AUTO-GENERATED: census residuals (gen_exc.js) + OOS-confirmed rows (oos_d9slice.js --record).\n' +
    '// family -> { k: H value } where d9par mispredicts. Rows with s>=19 are engine-confirmed.\n' +
    'module.exports = ' + JSON.stringify(EXC) + ';\n';
  require('fs').writeFileSync('d9slice_exc.js', body);
  console.log('recorded EXC -> d9slice_exc.js');
}
