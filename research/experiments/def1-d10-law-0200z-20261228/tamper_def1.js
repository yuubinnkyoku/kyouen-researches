'use strict';
// TAMPER negative controls: perturb single rule branches of claims_def1.js,
// expect the census checker to detect (bad>0) for every perturbation.
const fs = require('fs');
const { H } = require('./engine.js');
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const rows = [];
for (let s = 11; s <= 30; s++) for (const X of partitions(s)) rows.push({ s, X: X.join(','), v: H(s - 1, X, s - 11) });
const base = fs.readFileSync(__dirname + '/claims_def1.js', 'utf8');
function run(mod, name) {
  const m = new module.constructor();
  m._compile(mod(base), '/tmp/tampered_def1.js');
  let bad = 0, tot = 0;
  for (const row of rows) {
    const X = row.X.split(',').map(Number);
    tot++;
    if (m.exports.def1d10claim(row.s, X) !== row.v) bad++;
  }
  console.log(name + ': tot=' + tot + ' bad=' + bad + (bad > 0 ? ' [DETECTED]' : ' [!!! NOT DETECTED !!!]'));
}
run(s => s.replace('if (n4 === 1) return 1;', 'if (n4 === 1) return par(s);'), 'T1 mu4 n4=1 -> par');
run(s => s.replace('if (R.length && Math.min(...R) >= 5) return 1;', 'if (R.length && Math.min(...R) >= 5) return par(s);'), 'T2 mu3n1 min>=5 -> par');
run(s => s.replace("      if (R.length === 1 && R[0] === 5 && n3 === 2) return 1;\n      return 0;", "      if (R.length === 1 && R[0] === 5 && n3 === 2) return 1;\n      return par(s);"), 'T3 mu3R default -> par');
run(s => s.replace('    if (j === 2) return [0,1,2];', '    if (j === 2) return [0,1,0];'), 'T4 mu2 sigEven j2 012->010');
run(s => s.replace('    if (j === 3) return 1;', '    if (j === 3) return 0;'), 'T5 p2 j=3 -> 0');
run(s => s.replace('if (R.length === 1 && R[0] === 5) return 1;\n      if (R.length === 0 && n4 === 3) return 1;', 'if (R.length === 1 && R[0] === 5) return par(s);\n      if (R.length === 0 && n4 === 3) return 1;'), 'T6 mu4 R=[5] -> par');
run(s => s.replace("      if (R.length === 1 && R[0] === 6) return par(s);", "      if (R.length === 1 && R[0] === 6) return 0;"), 'T7 mu3R [6] -> 0');
