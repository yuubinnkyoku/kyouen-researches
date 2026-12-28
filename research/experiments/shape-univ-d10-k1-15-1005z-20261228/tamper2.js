'use strict';
const fs = require('fs');
const { H } = require('./engine.js');
const { partitions, par, parp } = require('./shape_d10.js');
const src = fs.readFileSync('shape_d10.js', 'utf8');
const TAMPERS = [
  ['p2 r=1 ->0',  'if (j === 3) return 1;\n    if (r === 1) return 1;\n    if (r === 4) return 0;', 'if (j === 3) return 1;\n    if (r === 1) return 0;\n    if (r === 4) return 0;'],
  ['mu3R r=1 [4]->P', 'if (r === 1) {\n      if (rk === \'4\') return 0;\n      return P(s);\n    }', 'if (r === 1) {\n      if (rk === \'4\') return P(s);\n      return P(s);\n    }'],
];
let ok = true;
for (const [name, from, to] of TAMPERS) {
  const n = src.split(from).length - 1;
  if (n !== 1) { console.log(`${name}: SKIP (pattern count ${n})`); ok = false; continue; }
  fs.writeFileSync('_tampered2.js', src.replace(from, to));
  delete require.cache[require.resolve('./_tampered2.js')];
  const { s10 } = require('./_tampered2.js');
  let bad = 0, ex = '';
  for (let kap = 1; kap <= 5 && !bad; kap++) {
    const P = kap % 2 === 1 ? par : parp;
    for (let s = 10 + kap; s <= 22 && !bad; s++) {
      for (const X of partitions(s)) {
        if (H(s - kap, X, s - kap - 10) !== s10(s, X, P)) { bad++; ex = `k=${kap} s=${s} X=[${X}]`; break; }
      }
    }
  }
  console.log(`${name}: bad=${bad}${bad ? ' first ' + ex : ''}`);
  if (!bad) ok = false;
}
fs.existsSync('_tampered2.js') && fs.unlinkSync('_tampered2.js');
console.log(ok ? 'BOTH TAMPERS FALSIFIABLE (bad>0)' : 'STILL PROBLEMATIC');
