'use strict';
// TAMPER negative controls for claims_def1d9.js: perturb single rule branches,
// expect the census checker (engine H(s-1,X,s-10), s=11..30) to detect bad>0.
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
for (let s = 11; s <= 30; s++) for (const X of partitions(s)) rows.push({ s, X: X.join(','), v: H(s - 1, X, s - 10) });
const base = fs.readFileSync(__dirname + '/claims_def1d9.js', 'utf8');
function run(mod, name) {
  const m = new module.constructor();
  m._compile(mod(base), '/tmp/tampered_def1d9.js');
  let bad = 0, tot = 0;
  for (const row of rows) {
    const X = row.X.split(',').map(Number);
    tot++;
    if (m.exports.def1d9claim(row.s, X) !== row.v) bad++;
  }
  console.log(name + ': tot=' + tot + ' bad=' + bad + (bad > 0 ? ' [DETECTED]' : ' [!!! NOT DETECTED !!!]'));
}
run(s => s.replace('if (m === 3 && r >= 8) return 0;', 'if (m === 3 && r >= 9) return 0;'), 'T1 m1 m=3 r>=8 -> r>=9');
run(s => s.replace('if (j === 2 && r >= 7) return 0;', 'if (j === 2 && r >= 8) return 0;'), 'T2 p2 j=2 r>=7 -> r>=8');
run(s => s.replace('if (Y.every(y => y === 4)) return 0;', 'if (Y.every(y => y === 4)) return par(s);'), 'T3 mu4 r0 all-4s -> par');
run(s => s.replace('if (r === 0) return Y.includes(4) ? par(s) : 0;', 'if (r === 0) return 0;'), 'T4 mu3n1 r0 -> 0 always');
run(s => s.replace('if (fam && n3 >= 2) return par(s);', 'if (fam && n3 >= 3) return par(s);'), 'T5 mu3R fam n3>=2 -> n3>=3');
run(s => s.replace('if (k === 1) return 1;\n    if (R.length === 1 && R[0] === 4) return 1;', 'if (k === 1) return 1;\n    if (R.length === 1 && R[0] === 4) return par(s);'), 'T6 mu2 r1 {4,2^k} -> par');
run(s => s.replace('if (k === 1) return minR === 3 ? 1 : minR === 4 ? par(s) : 0;', 'if (k === 1) return minR === 3 ? 1 : minR === 4 ? 0 : par(s);'), 'T7 mu2 r0 k=1 minR4 -> 0');
