'use strict';
// tamper.js — falsifiability check: each listed branch edit must produce bad>0
// somewhere in kappa=1..5, s<=22 (i.e. no tampers are value-equivalent in-domain).
const fs = require('fs');
const { H } = require('./engine.js');
const { partitions } = require('./shape_d10.js');
const src = fs.readFileSync('shape_d10.js', 'utf8');
const TAMPERS = [
  ['ones P->1-P',            'if (Y.length === 0) return P(s);',                       'if (Y.length === 0) return 1 - P(s);'],
  ['m1 m=2 ->1',             'if (m === 2) return 0;',                                 'if (m === 2) return 1;'],
  ['m1 m=4 ->0',             'if (m === 4) return 1;',                                 'if (m === 4) return 0;'],
  ['m1 r<5 flip',            'if (r < 5) return r % 2;',                               'if (r < 5) return 1 - (r % 2);'],
  ['p2 j=3 ->0',             'if (j === 3) return 1;',                                 'if (j === 3) return 0;'],
  ['p2 r=1 ->0',             'if (r === 1) return 1;',                                 'if (r === 1) return 0;'],
  ['p3 r=0 ->1',             'if (r === 0) return 0;',                                 'if (r === 0) return 1;'],
  ['tail [3,2]->P',          'R0[0] === 3 && Y.length - R0.length === 1) return 1;',   'R0[0] === 3 && Y.length - R0.length === 1) return P(s);'],
  ['mu5 r=1 ->0',            'if (r === 1) return 1;\n    if (r === 2) return 0;\n    if (r === 3) return 1;\n    return 0; // r === 4',  'if (r === 1) return 0;\n    if (r === 2) return 0;\n    if (r === 3) return 1;\n    return 0; // r === 4'],
  ['mu4 n4=1 ->0',           'if (n4 === 1) return 1;',                                'if (n4 === 1) return 0;'],
  ['mu4 r=2 ->P',            'if (r === 2) return 0;\n    if (r === 3) return 1;\n    if (r === 4) return 0;\n    return P(s); // r = 1',  'if (r === 2) return P(s);\n    if (r === 3) return 1;\n    if (r === 4) return 0;\n    return P(s); // r = 1'],
  ['mu3n1 r=1 ->P',          'if (r === 1) return 0;\n      if (r === 3) return 1;',                              'if (r === 1) return P(s);\n      if (r === 3) return 1;'],
  ['mu3R r=1 [4]->P',        'if (rk === \'4\') return 0;',                             'if (rk === \'4\') return P(s);'],
  ['mu2 r=3 ->0',            'if (r === 3) return P(s);',                              'if (r === 3) return 0;'],
  ['mu2 r0 j1 mn3 ->1',      'if (mn === 3) return 0;',                                'if (mn === 3) return 1;'],
  ['mu2 r0 j2 ->1',          'if (j === 2) return 0;',                                 'if (j === 2) return 1;'],
  ['mu2 r0 [3,3]->P',        'if (rk === \'3,3\') return 0;',                           'if (rk === \'3,3\') return P(s);'],
  ['mu2 r1 default ->0',     'if (sig === 1 && mn === 5 && rk === \'5\') return P(s);\n    return 1;',  'if (sig === 1 && mn === 5 && rk === \'5\') return P(s);\n    return 0;'],
  ['mu2 r2 j1 ->0',          'if (j === 1) return 1;\n  if (rk === \'3\') return 1;',                            'if (j === 1) return 0;\n  if (rk === \'3\') return 1;'],
];
let allBadPositive = true;
for (const [name, from, to] of TAMPERS) {
  const n = src.split(from).length - 1;
  if (n !== 1) { console.log(`${name}: SKIP (pattern count ${n})`); allBadPositive = false; continue; }
  const tsrc = src.replace(from, to);
  fs.writeFileSync('_tampered.js', tsrc);
  delete require.cache[require.resolve('./_tampered.js')];
  const { s10 } = require('./_tampered.js');
  let bad = 0, ex = '';
  outer: for (let kap = 1; kap <= 5; kap++) {
    const P = kap % 2 === 1 ? require('./shape_d10.js').par : require('./shape_d10.js').parp;
    for (let s = 10 + kap; s <= 22 && bad === 0; s++) {
      for (const X of partitions(s)) {
        if (H(s - kap, X, s - kap - 10) !== s10(s, X, P)) {
          bad++; ex = `k=${kap} s=${s} X=[${X}]`; break;
        }
      }
    }
  }
  console.log(`${name}: bad=${bad}${bad ? ' first ' + ex : ''}`);
  if (bad === 0) allBadPositive = false;
}
fs.unlinkSync('_tampered.js');
console.log(allBadPositive ? 'ALL TAMPERS FALSIFIABLE (bad>0)' : 'SOME TAMPERS VALUE-EQUIVALENT');
