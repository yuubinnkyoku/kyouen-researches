'use strict';
// TAMPER negative controls: perturb single rule branches of claims_def1d9.js,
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
for (let s = 10; s <= 30; s++) for (const X of partitions(s)) rows.push({ s, X: X.join(','), v: H(s - 1, X, s - 10) });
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
run(s => s.replace('if (Y.length === 0) return 1;', 'if (Y.length === 0) return par(s);'), 'T1 ones -> par(s)');
run(s => s.replace('if (m === 3) return 0;', 'if (m === 3) return 1;'), 'T2 m1 m=3 -> 1');
run(s => s.replace('if (j === 2) return 0;\n    if (r >= 4) return 1;\n    if (j === 4 && r === 2) return 2;', 'if (j === 2) return 1;\n    if (r >= 4) return 1;\n    if (j === 4 && r === 2) return 2;'), 'T3 p2 j=2 -> 1');
run(s => s.replace('if (j === 4 && r === 2) return 2;', 'if (j === 4 && r === 2) return 0;'), 'T4 p2 j4 r2 -> 0');
run(s => s.replace("if (Y.every(y => y === 3)) return r === 3 ? 0 : 1;", "if (Y.every(y => y === 3)) return r === 3 ? 1 : 0;"), 'T5 p3 flip');
run(s => s.replace("if (mu >= 5) return (r % 2 === 1 && r <= 3) ? 0 : 1;", "if (mu >= 5) return (r % 2 === 1 && r <= 3) ? 1 : 0;"), 'T6 mu5 flip');
run(s => s.replace("if (r === 0 && R.length === 0) return 0; // [4^n4], n4>=3: all 0", "if (r === 0 && R.length === 0) return par(s); // tampered"), 'T7 mu4 [4^n] -> par(s)');
run(s => s.replace("if (key === '5' || key === '4,4') return par(s);", "if (key === '5' || key === '4,4') return 1;"), 'T8 mu3R tight-R -> 1');
run(s => s.replace("if (key === '4' && n3 === 2) return 0;", "if (key === '4' && n3 === 2) return 1;"), 'T9 mu3R [4] n3=2 -> 1');
run(s => s.replace("return (R.includes(4) && R.reduce((a, b) => a + b, 0) % 2 === 1) ? 2 : 0;", "return (R.includes(4) && R.reduce((a, b) => a + b, 0) % 2 === 1) ? 2 : 1;"), 'T10 mu3n1 r0 default -> 1');
run(s => s.replace("if (r >= 4) return 1;\n  const sig", "if (r >= 4) return 0;\n  const sig"), 'T11 mu2 r>=4 -> 0');
run(s => s.replace("vec = (key === '3,3' || key === '4') ? [1, 1, 2, 0] : [1, 0, 2, 0];", "vec = (key === '3,3' || key === '4') ? [1, 0, 2, 0] : [1, 1, 2, 0];"), 'T12 mu2 sig0 j>=2 swap');
run(s => s.replace("if (j === 1) vec = (mn === 3) ? [1, 1, 0, 2] : [0, 1, 0, 2];", "if (j === 1) vec = (mn === 3) ? [0, 1, 0, 2] : [1, 1, 0, 2];"), 'T13 mu2 sig1 j1 swap');
run(s => s.replace("else vec = (key === '5,3') ? [2, 1, 2, 0] : [1, 1, 2, 0]; // mn === 3", "else vec = (key === '5,3') ? [1, 1, 2, 0] : [2, 1, 2, 0]; // mn === 3"), 'T14 mu2 sig0 j1 mn3 swap');
