'use strict';
// TAMPER negative controls for claims_def1d8.js: perturb single rule branches,
// expect the census checker (engine H(s-1,X,s-9), s=11..24) to detect bad>0.
const fs = require('fs');
const { H } = require('./engine.js');
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, [], fams);
  return fams;
}
const rows = [];
for (let s = 11; s <= 24; s++) for (const X of partitions(s)) rows.push({ s, X: X.join(','), v: H(s - 1, X, s - 9) });
const base = fs.readFileSync(__dirname + '/claims_def1d8.js', 'utf8');
function run(mod, name) {
  const m = new module.constructor();
  m._compile(mod(base), '/tmp/tampered_def1d8.js');
  let bad = 0, tot = 0;
  for (const row of rows) {
    const X = row.X.split(',').map(Number);
    tot++;
    if (m.exports.def1d8claim(row.s, X) !== row.v) bad++;
  }
  console.log(name + ': tot=' + tot + ' bad=' + bad + (bad > 0 ? ' [DETECTED]' : ' [!!! NOT DETECTED !!!]'));
}
run(s => s.replace("if (m === 2) return 1;", "if (m === 2) return 0;"), 'T1 m1 m=2 -> 0');
run(s => s.replace("if (r === 0 || r === 1) return 0;", "if (r === 0 || r === 1) return 2;"), 'T2 p2 r01 -> 2');
run(s => s.replace("if (r === 0 || r === 1) return par(s);", "if (r === 0 || r === 1) return 0;"), 'T3 p3 r01 -> 0');
run(s => s.replace("if (r === 0) return 1;\n      if (r === 1) return par(s);", "if (r === 0) return 0;\n      if (r === 1) return 1;"), 'T4 mu3n1 r0/r1 flip');
run(s => s.replace("if (r === 0) return (R.length === 1 && R[0] === 4) ? 1 : par(s);", "if (r === 0) return par(s);"), 'T5 mu3R r0 R=[4] exc removed');
run(s => s.replace("if (k === 1) return minR === 3 ? par(s) : 1;", "if (k === 1) return minR === 3 ? 1 : par(s);"), 'T6 mu2 r0 k=1 flip');
run(s => s.replace("if (R.length === 1 && R[0] === 3) return 0;", "if (R.length === 1 && R[0] === 3) return par(s);"), 'T7 mu2 r1 {3,2^k,1} -> par');
