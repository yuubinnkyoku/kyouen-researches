'use strict';
// TAMPER battery for claims_def3d10.js: inject a perturbation into ONE branch,
// re-run the census+OOS check, and confirm the tampered law is DETECTED (bad > 0).
const fs = require('fs');
const base = fs.readFileSync('claims_def3d10.js', 'utf8');
const rows = [];
for (const f of ['/tmp/cens_d3d10_13_24.jsonl', '/tmp/oos_d3d10_31_34.jsonl']) {
  for (const ln of fs.readFileSync(f, 'utf8').trim().split('\n')) rows.push(JSON.parse(ln));
}
const tampers = [
  ['T1 ones par -> parp', "const par = (s) => 2 * ((s + 1) % 2);", "const par = (s) => 2 * (s % 2);"],
  ['T2 m1 m=2 -> 1', "if (m === 2) return 0;              // in-domain r >= 11", "if (m === 2) return 1;              // in-domain r >= 11"],
  ['T3 m1 m=4 -> 0', "if (m === 4) return 1;              // in-domain r >= 9", "if (m === 4) return 0;              // in-domain r >= 9"],
  ['T4 m1 r13 -> 0', "if (r === 1 || r === 3) return 1;\n    return par(s);                      // r >= 5", "if (r === 1 || r === 3) return 0;\n    return par(s);                      // r >= 5"],
  ['T5 p2 j=3 -> 0', "if (j === 3) return 1;              // in-domain r >= 7", "if (j === 3) return 0;              // in-domain r >= 7"],
  ['T6 p2 r=4 exc removed', "if (r === 4) return 0;              // in-domain j >= 5\n    return par(s);", "return par(s);"],
  ['T7 p3 r=0 -> par', "if (Y.every(y => y === 3)) {                                      // p3\n    if (r === 0) return 0;", "if (Y.every(y => y === 3)) {                                      // p3\n    if (r === 0) return par(s);"],
  ['T8 mu5 r=1 -> 0', "if (mu >= 5) {                                                    // mu5\n    if (r === 1) return 1;", "if (mu >= 5) {                                                    // mu5\n    if (r === 1) return 0;"],
  ['T9 mu5 r0 mn5 -> 0', "if (r === 0) return mu === 5 ? par(s) : 0;", "if (r === 0) return 0;"],
  ['T10 mu4 r0 n4=1 -> par', "if (n4 === 1) return 1;\n      if (R.length === 1 && R[0] === 5) return 1;", "if (n4 === 1) return par(s);\n      if (R.length === 1 && R[0] === 5) return 1;"],
  ['T11 mu3n1 r0 4inR cond removed', "if (r === 0) return R.includes(4) ? par(s) : 1;", "if (r === 0) return par(s);"],
  ['T12 mu3R r0 tight keys -> 0', "if (rk === '6' || rk === '5,4' || rk === '4,4,4') return par(s);  // tight: sum(R)=3|R|+3, parts>=4\n      return 0;", "return 0;"],
  ['T13 mu3R r1 R=4 exc removed', "if (r === 1) {\n      if (rk === '4') return 0;\n      return par(s);\n    }", "if (r === 1) {\n      return par(s);\n    }"],
  ['T14 mu2 r0 j2 -> 1', "if (j === 2) return 0;\n    if (j === 3) return sig === 0 ? 2 : 0;", "if (j === 2) return 1;\n    if (j === 3) return sig === 0 ? 2 : 0;"],
  ['T15 mu2 r0 sig0 exc removed', "if (sig === 0) return (rk === '3,3' || rk === '4') ? 0 : 2;\n    return 0;", "if (sig === 0) return 2;\n    return 0;"],
  ['T16 mu2 r1 j1 mn3 -> 0', "if (sig === 0) return 0;\n      return mn === 3 ? 2 : 0;", "if (sig === 0) return 0;\n      return 0;"],
  ['T17 mu2 r1 tight exc removed', "return (rk === '5' || rk === '4,3' || rk === '3,3,3') ? 2 : 1;  // tight: sum(R)=2|R|+3, parts>=3", "return 1;"],
  ['T18 mu2 r2 j1 -> 0', "if (r === 2) {\n    if (j === 1) return 1;", "if (r === 2) {\n    if (j === 1) return 0;"],
  ['T19 mu2 r4 -> par', "if (r === 4) return 0;\n  if (r >= 8 && j === 1 && rk === '3') return 1;   // [3,2,1^r] exception", "if (r >= 8 && j === 1 && rk === '3') return 1;   // [3,2,1^r] exception"],
  ['T20 mu2 [3,2,1^r] exc removed', "if (r >= 8 && j === 1 && rk === '3') return 1;   // [3,2,1^r] exception\n  return par(s);", "return par(s);"],
  ['T21 mu2 r2 j>=4 R=3 exc removed', "if (j >= 4 && rk === '3') return 1;\n    return 0;", "return 0;"],
  ['T22 mu4 r3 -> 0', "if (mu === 4) {                                                   // mu4\n    if (r === 2) return 0;\n    if (r === 3) return 1;", "if (mu === 4) {                                                   // mu4\n    if (r === 2) return 0;\n    if (r === 3) return 0;"],
  ['T23 mu3n1 r3 -> 0', "if (n3 === 1) {                                                 // mu3n1\n      if (r === 0) return R.includes(4) ? par(s) : 1;\n      if (r === 1) return 0;\n      if (r === 3) return 1;", "if (n3 === 1) {                                                 // mu3n1\n      if (r === 0) return R.includes(4) ? par(s) : 1;\n      if (r === 1) return 0;\n      if (r === 3) return 0;"],
  ['T24 p2 r=1 -> 0', "if (r === 1) return 1;              // in-domain j >= 6\n    if (r === 4) return 0;", "if (r === 1) return 0;              // in-domain j >= 6\n    if (r === 4) return 0;"],
];
let allDetected = true;
for (const [name, orig, tampered] of tampers) {
  if (!base.includes(orig)) { console.log(name + ': PATTERN NOT FOUND [SETUP ERROR]'); allDetected = false; continue; }
  const mod = base.replace(orig, tampered);
  fs.writeFileSync('/tmp/claims_tampered_d3d10.js', mod);
  delete require.cache[require.resolve('/tmp/claims_tampered_d3d10.js')];
  const { def3d10claim } = require('/tmp/claims_tampered_d3d10.js');
  let bad = 0;
  for (const { s, X, v } of rows) {
    if (def3d10claim(s, X.split(',').map(Number)) !== v) bad++;
  }
  const flag = bad > 0 ? '[DETECTED]' : '[!!! NOT DETECTED !!!]';
  if (bad === 0) allDetected = false;
  console.log(name + ': tot=' + rows.length + ' bad=' + bad + ' ' + flag);
}
console.log(allDetected ? 'ALL TAMPER DETECTED' : 'SOME TAMPER MISSED');
