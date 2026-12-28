'use strict';
// TAMPER battery for claims_def2d10.js: inject a perturbation into ONE branch,
// re-run the census check, and confirm the tampered law is DETECTED (bad > 0).
const fs = require('fs');
const base = fs.readFileSync('claims_def2d10.js', 'utf8');
const rows = [];
for (const f of ['census_def2d10_12_24.jsonl', 'census_def2d10_25_30.jsonl']) {
  for (const ln of fs.readFileSync(f, 'utf8').trim().split('\n')) rows.push(JSON.parse(ln));
}
const tampers = [
  ['T1 ones -> 0', "if (Y.length === 0) return parp(s);", "if (Y.length === 0) return 0;"],
  ['T2 m1 m=2 -> 1', "if (m === 2) return 0;             // in-domain r>=10", "if (m === 2) return 1;             // in-domain r>=10"],
  ['T3 m1 m=4 -> 0', "if (m === 4) return 1;             // in-domain r>=8", "if (m === 4) return 0;             // in-domain r>=8"],
  ['T4 m1 r0..4 flip', "if (r === 0 || r === 2 || r === 4) return 0;\n    if (r === 1 || r === 3) return 1;\n    return parp(s);                   // r >= 5\n  }\n  const mu = Y[Y.length - 1];", "if (r === 0 || r === 2 || r === 4) return 1;\n    if (r === 1 || r === 3) return 0;\n    return parp(s);                   // r >= 5\n  }\n  const mu = Y[Y.length - 1];"],
  ['T5 p2 j=3 -> 0', "if (j === 3) return 1;             // in-domain r>=6", "if (j === 3) return 0;             // in-domain r>=6"],
  ['T6 p3 r3 -> 0', "if (Y.every(y => y === 3)) {                                     // p3\n    if (r === 0 || r === 4) return 0;\n    if (r === 3) return 1;", "if (Y.every(y => y === 3)) {                                     // p3\n    if (r === 0 || r === 4) return 0;\n    if (r === 3) return 0;"],
  ['T7 tail [3,2,1^r] -> 2', "if (R0.length === 1 && R0[0] === 3 && Y.length - R0.length === 1) return 1; // [3,2,1^r]", "if (R0.length === 1 && R0[0] === 3 && Y.length - R0.length === 1) return 2; // [3,2,1^r]"],
  ['T8 mu5 r0 mn5 -> 0', "if (r === 0) return (s % 2 === 1 && mu === 5) ? 2 : 0;", "if (r === 0) return 0;"],
  ['T9 mu5 r1 -> 0', "if (r === 1 || r === 3) return 1;\n    return 0;                          // r=2,4\n  }\n  if (mu === 4) {", "if (r === 1 || r === 3) return 0;\n    return 0;                          // r=2,4\n  }\n  if (mu === 4) {"],
  ['T10 mu4 n4x1 -> 0', "if (n4 === 1) return 1;", "if (n4 === 1) return 0;"],
  ['T11 mu4 R=[5] -> parp', "if (R4.length === 1 && R4[0] === 5) return 1;               // [5,4^k]", "if (R4.length === 1 && R4[0] === 5) return parp(s);         // [5,4^k]"],
  ['T12 mu4 r0 else -> 0', "      return parp(s);\n    }\n    if (r === 1) return parp(s);", "      return 0;\n    }\n    if (r === 1) return parp(s);"],
  ['T13 mu3n1 4inR -> 1', "return R.some(x => x === 4) ? parp(s) : 1;", "return R.some(x => x === 4) ? 1 : 1;"],
  ['T14 mu3n1 [5,4,3] -> parp', "if (R.length === 2 && R[0] === 5 && R[1] === 4) return 1;  // [5,4,3]", "if (R.length === 2 && R[0] === 5 && R[1] === 4) return parp(s);  // [5,4,3]"],
  ['T15 mu3R r0 keys -> 0', "if (rk === '6' || rk === '5,4' || rk === '4,4,4') return parp(s);\n      return 0;", "if (rk === '6' || rk === '5,4' || rk === '4,4,4') return 0;\n      return 0;"],
  ['T16 mu3R r1 R=[4] -> parp', "if (rk === '4' && n3 >= 4) return 0;", "if (rk === '4' && n3 >= 4) return parp(s);"],
  ['T17 mu2 sig0 j1 mn3 r1 -> 0', "if (mn === 3) return [0, 2, 1][r];\n      if (mn === 4) return [0, 0, 1][r];\n      return [1, 0, 1][r];\n    }\n    return [0, 1, 0][r];               // j >= 2", "if (mn === 3) return [0, 0, 1][r];\n      if (mn === 4) return [0, 0, 1][r];\n      return [1, 0, 1][r];\n    }\n    return [0, 1, 0][r];               // j >= 2"],
  ['T18 mu2 sig1 j1 mn4 r0 -> 0', "if (mn === 4) return [2, 0, 1][r];", "if (mn === 4) return [0, 0, 1][r];"],
  ['T19 mu2 j2 base -> [0,0,2]', "return [0, 1, 2][r];\n  }\n  // j >= 3", "return [0, 0, 2][r];\n  }\n  // j >= 3"],
  ['T20 mu2 j>=3 r1 [4,3] exc removed', "if (r === 1) {\n    if (mn === 3 && (rk === '4,3' || rk === '3,3,3')) return 0;\n    if (mn === 5 && rk === '5') return 0;\n    return 1;\n  }", "if (r === 1) {\n    if (mn === 5 && rk === '5') return 0;\n    return 1;\n  }"],
  ['T21 mu2 j>=3 r2 [3] exc -> 2', "if (mn === 3 && rk === '3' && j >= 4) return 1;\n    return 2;", "if (mn === 3 && rk === '3' && j >= 4) return 2;\n    return 2;"],
  ['T22 mu2 r3 -> 0', "if (r === 3) return parp(s);\n  if (r === 4) return 0;", "if (r === 3) return 0;\n  if (r === 4) return 0;"],
];
let allDetected = true;
for (const [name, orig, tampered] of tampers) {
  if (!base.includes(orig)) { console.log(name + ': PATTERN NOT FOUND [SETUP ERROR]'); allDetected = false; continue; }
  const mod = base.replace(orig, tampered);
  fs.writeFileSync('/tmp/claims_tampered.js', mod);
  delete require.cache[require.resolve('/tmp/claims_tampered.js')];
  const { def2d10claim } = require('/tmp/claims_tampered.js');
  let bad = 0;
  for (const { s, X, v } of rows) {
    if (def2d10claim(s, X.split(',').map(Number)) !== v) bad++;
  }
  const flag = bad > 0 ? '[DETECTED]' : '[!!! NOT DETECTED !!!]';
  if (bad === 0) allDetected = false;
  console.log(name + ': tot=' + rows.length + ' bad=' + bad + ' ' + flag);
}
console.log(allDetected ? 'ALL TAMPER CASES DETECTED' : 'TAMPER BATTERY FAILED');
