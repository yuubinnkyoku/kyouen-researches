'use strict';
// TAMPER battery for claims_def2d9.js: inject a perturbation into ONE branch,
// re-run the census+OOS check, and confirm the tampered law is DETECTED (bad > 0).
const fs = require('fs');
const base = fs.readFileSync('claims_def2d9.js', 'utf8');
const rows = [];
for (const f of ['census_def2d9_11_24.jsonl', 'oos_def2d9_25_30.jsonl']) {
  for (const ln of fs.readFileSync(f, 'utf8').trim().split('\n')) rows.push(JSON.parse(ln));
}
const tampers = [
  ['T1 ones -> 0', "if (Y.length === 0) return 1;                                      // ones", "if (Y.length === 0) return 0;                                      // ones"],
  ['T2 m1 m=3 -> 1', "if (m === 3) return 0;              // in-domain r >= 8", "if (m === 3) return 1;              // in-domain r >= 8"],
  ['T3 m1 r13 -> 1', "if (r === 1 || r === 3) return 0;\n    return 1;\n  }\n  if (Y.every(y => y === 2)) {", "if (r === 1 || r === 3) return 1;\n    return 1;\n  }\n  if (Y.every(y => y === 2)) {"],
  ['T4 p2 j=2 -> 1', "if (j === 2) return 0;              // in-domain r >= 7", "if (j === 2) return 1;              // in-domain r >= 7"],
  ['T5 p2 r13 -> 1', "if (r === 1 || r === 3) return 2;\n    return 1;\n  }\n  if (Y.every(y => y === 3)) {", "if (r === 1 || r === 3) return 1;\n    return 1;\n  }\n  if (Y.every(y => y === 3)) {"],
  ['T6 p2 r=2 -> 1', "if (r === 2) return 0;\n    if (r === 1 || r === 3) return 2;", "if (r === 2) return 1;\n    if (r === 1 || r === 3) return 2;"],
  ['T7 p3 r=3 -> 1', "if (Y.every(y => y === 3)) {                                      // p3\n    if (r === 3) return 0;", "if (Y.every(y => y === 3)) {                                      // p3\n    if (r === 3) return 1;"],
  ['T8 tail r>=5 -> 0', "if (r >= 5) return 1;                                              // uniform tail", "if (r >= 5) return 0;                                              // uniform tail"],
  ['T9 mu5 r13 -> 1', "if (mu >= 5) {                                                    // mu5\n    if (r === 1 || r === 3) return 0;\n    return 1;\n  }", "if (mu >= 5) {                                                    // mu5\n    if (r === 1 || r === 3) return 1;\n    return 1;\n  }"],
  ['T10 mu4 r01 parp -> par', "if (r === 0 || r === 1) return parp(s);\n    if (r === 3) return 0;", "if (r === 0 || r === 1) return (s % 2 === 0 ? 2 : 0);\n    if (r === 3) return 0;"],
  ['T11 mu4 r=3 -> 1', "if (r === 0 || r === 1) return parp(s);\n    if (r === 3) return 0;\n    return 1;                         // r = 2, 4", "if (r === 0 || r === 1) return parp(s);\n    if (r === 3) return 1;\n    return 1;                         // r = 2, 4"],
  ['T12 mu3n1 is44 exc removed', "return (sig === 0 && has4 && !is44) ? 2 : 0;", "return (sig === 0 && has4) ? 2 : 0;"],
  ['T13 mu3n1 has4 cond removed', "return (sig === 0 && has4 && !is44) ? 2 : 0;", "return (sig === 0 && !is44) ? 2 : 0;"],
  ['T14 mu3n1 r=3 -> 1', "return (sig === 0 && has4 && !is44) ? 2 : 0;\n      }\n      if (r === 3) return 0;", "return (sig === 0 && has4 && !is44) ? 2 : 0;\n      }\n      if (r === 3) return 1;"],
  ['T15 mu3R keys -> 1', "if (rk === '5' || rk === '4,4') return parp(s);\n      return 1;", "if (rk === '5' || rk === '4,4') return 1;\n      return 1;"],
  ['T16 mu3R default -> 0', "if (rk === '5' || rk === '4,4') return parp(s);\n      return 1;\n    }\n    if (r === 3) return 0;", "if (rk === '5' || rk === '4,4') return parp(s);\n      return 0;\n    }\n    if (r === 3) return 0;"],
  ['T17 mu3R r=3 -> 1', "if (rk === '5' || rk === '4,4') return parp(s);\n      return 1;\n    }\n    if (r === 3) return 0;\n    return 1;                         // r = 1, 2, 4\n  }", "if (rk === '5' || rk === '4,4') return parp(s);\n      return 1;\n    }\n    if (r === 3) return 1;\n    return 1;                         // r = 1, 2, 4\n  }"],
  ['T18 mu2 r23 parp -> par', "if (r === 2 || r === 3) return parp(s);\n  if (r === 4) return 1;", "if (r === 2 || r === 3) return (s % 2 === 0 ? 2 : 0);\n  if (r === 4) return 1;"],
  ['T19 mu2 r=4 -> 0', "if (r === 2 || r === 3) return parp(s);\n  if (r === 4) return 1;", "if (r === 2 || r === 3) return parp(s);\n  if (r === 4) return 0;"],
  ['T20 mu2 r0 j1 mn3 -> 0', "if (j === 1) {\n      if (mn === 3) return 1;\n      if (sig === 0) return 0;\n      return mn === 4 ? 2 : 0;\n    }", "if (j === 1) {\n      if (mn === 3) return 0;\n      if (sig === 0) return 0;\n      return mn === 4 ? 2 : 0;\n    }"],
  ['T21 mu2 r0 j1 sig1 mn4 -> 0', "return mn === 4 ? 2 : 0;", "return mn === 4 ? 0 : 0;"],
  ['T22 mu2 r1 sig1 j2 -> 1', "if (sig === 1) return j === 1 ? 1 : 0;\n  if (j === 1) return 1;", "if (sig === 1) return j === 1 ? 1 : 1;\n  if (j === 1) return 1;"],
  ['T23 mu2 r1 sig0 exc removed', "return (rk === '3,3' || rk === '4') ? 1 : 2;", "return 2;"],
  ['T24 mu2 r1 sig0 default -> 1', "return (rk === '3,3' || rk === '4') ? 1 : 2;", "return (rk === '3,3' || rk === '4') ? 1 : 1;"],
];
let allDetected = true;
for (const [name, orig, tampered] of tampers) {
  if (!base.includes(orig)) { console.log(name + ': PATTERN NOT FOUND [SETUP ERROR]'); allDetected = false; continue; }
  const mod = base.replace(orig, tampered);
  fs.writeFileSync('/tmp/claims_tampered_d2d9.js', mod);
  delete require.cache[require.resolve('/tmp/claims_tampered_d2d9.js')];
  const { def2d9claim } = require('/tmp/claims_tampered_d2d9.js');
  let bad = 0;
  for (const { s, X, v } of rows) {
    if (def2d9claim(s, X.split(',').map(Number)) !== v) bad++;
  }
  const flag = bad > 0 ? '[DETECTED]' : '[!!! NOT DETECTED !!!]';
  if (bad === 0) allDetected = false;
  console.log(name + ': tot=' + rows.length + ' bad=' + bad + ' ' + flag);
}
console.log(allDetected ? 'ALL TAMPER CASES DETECTED' : 'TAMPER BATTERY FAILED');
