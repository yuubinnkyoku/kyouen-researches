'use strict';
// TAMPER negative controls for claims_off0d7.js: perturb single rule branches,
// expect the census checker (engine H(s,X,s-7), s=1..24) to detect bad>0.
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
for (let s = 1; s <= 24; s++) for (const X of partitions(s)) rows.push({ s, X: X.join(','), v: H(s, X, s - 7) });
const base = fs.readFileSync(__dirname + '/claims_off0d7.js', 'utf8');
function run(mod, name) {
  const m = new module.constructor();
  m._compile(mod(base), '/tmp/tampered_off0d7.js');
  let bad = 0, tot = 0;
  for (const row of rows) {
    const X = row.X.split(',').map(Number);
    tot++;
    if (m.exports.off0d7claim(row.s, X) !== row.v) bad++;
  }
  console.log(name + ': tot=' + tot + ' bad=' + bad + (bad > 0 ? ' [DETECTED]' : ' [!!! NOT DETECTED !!!]'));
}
run(s => s.replace("if (Y.length === 0) return (s === 1 || s === 3) ? 1 : 0;", "if (Y.length === 0) return (s === 1 || s === 3) ? 0 : 1;"), 'T1 ones flip');
run(s => s.replace("if (Y.length === 1 && Y[0] === 2 && r === 3) return 1;", "if (Y.length === 1 && Y[0] === 2 && r === 3) return 0;"), 'T2 m1 m=2 r=3 -> 0');
run(s => s.replace("if (Y.length === 1 && Y[0] === 3) return 1;", "if (Y.length === 1 && Y[0] === 3) return cP(s);"), 'T3 m1 m=3 r>=3 -> cP');
run(s => s.replace("if (r === 0) return (j === 2 || j === 3) ? 0 : 1;", "if (r === 0) return (j === 2 || j === 3) ? 1 : 0;"), 'T4 p2 r0 j23 flip');
run(s => s.replace("if (r === 0 || r === 2) return 1;\n    return 0; // r=1", "if (r === 0 || r === 2) return 1;\n    return cP(s); // r=1"), 'T5 mu4/5 r1 -> cP');
run(s => s.replace("if (r === 2) return 1;\n    return cP(s); // r=0,1", "if (r === 2) return cP(s);\n    return 1; // r=0,1"), 'T6 mu3 r0/1 -> 1, r2 -> cP');
run(s => s.replace("if (m === 4) return 0;", "if (m === 4) return 1;"), 'T7 mu2a r0 m=4 -> 1');
