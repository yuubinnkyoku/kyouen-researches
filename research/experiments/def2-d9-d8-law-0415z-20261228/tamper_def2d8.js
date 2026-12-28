'use strict';
// TAMPER battery for claims_def2d8.js: inject a perturbation into ONE branch,
// re-run the census+OOS check, and confirm the tampered law is DETECTED (bad > 0).
const fs = require('fs');
const base = fs.readFileSync('claims_def2d8.js', 'utf8');
const rows = [];
for (const f of ['census_def2d8_10_24.jsonl', 'oos_def2d8_25_34.jsonl']) {
  for (const ln of fs.readFileSync(f, 'utf8').trim().split('\n')) rows.push(JSON.parse(ln));
}
const tampers = [
  ['T1 ones -> 1', "if (Y.length === 0) return parp(s);                                // ones", "if (Y.length === 0) return 1;                                // ones"],
  ['T2 m1 m=2 -> 0', "if (m === 2) return 1;              // in-domain r >= 8", "if (m === 2) return 0;              // in-domain r >= 8"],
  ['T3 m1 r13 -> 0', "if (r === 1 || r === 3) return 1;\n    if (r === 0 || r === 2) return 0;", "if (r === 1 || r === 3) return 0;\n    if (r === 0 || r === 2) return 0;"],
  ['T4 m1 r>=4 -> 1', "return parp(s);                      // r >= 4\n  }\n  if (Y.every(y => y === 2)) {", "return 1;                      // r >= 4\n  }\n  if (Y.every(y => y === 2)) {"],
  ['T5 p2 r=3 -> 2', "if (Y.every(y => y === 2)) {                                      // p2\n    if (r === 3) return 1;", "if (Y.every(y => y === 2)) {                                      // p2\n    if (r === 3) return 2;"],
  ['T6 p2 else -> 1', "if (Y.every(y => y === 2)) {                                      // p2\n    if (r === 3) return 1;\n    return parp(s);", "if (Y.every(y => y === 2)) {                                      // p2\n    if (r === 3) return 1;\n    return 1;"],
  ['T7 p3 r=2 -> 1', "if (Y.every(y => y === 3)) {                                      // p3\n    if (r === 2) return 0;", "if (Y.every(y => y === 3)) {                                      // p3\n    if (r === 2) return 1;"],
  ['T8 p3 r=3 -> 0', "if (r === 3) return 1;\n    return parp(s);\n  }\n  if (r >= 5) return parp(s);", "if (r === 3) return 0;\n    return parp(s);\n  }\n  if (r >= 5) return parp(s);"],
  ['T9 tail -> 1', "if (r >= 5) return parp(s);                                        // uniform tail", "if (r >= 5) return 1;                                        // uniform tail"],
  ['T10 mu5 r02 -> 1', "if (mu >= 5) {                                                    // mu5\n    if (r === 0 || r === 2) return 0;", "if (mu >= 5) {                                                    // mu5\n    if (r === 0 || r === 2) return 1;"],
  ['T11 mu5 r4 -> 1', "if (r === 1 || r === 3) return 1;\n    return parp(s);                     // r = 4\n  }\n  if (mu === 4) {", "if (r === 1 || r === 3) return 1;\n    return 1;                     // r = 4\n  }\n  if (mu === 4) {"],
  ['T12 mu4 r02 parp -> par', "if (mu === 4) {                                                   // mu4\n    if (r === 0 || r === 4) return parp(s);", "if (mu === 4) {                                                   // mu4\n    if (r === 0 || r === 4) return (s % 2 === 0 ? 2 : 0);"],
  ['T13 mu4 r=2 -> 1', "if (r === 1 || r === 3) return 1;\n    return 0;                          // r = 2\n  }", "if (r === 1 || r === 3) return 1;\n    return 1;                          // r = 2\n  }"],
  ['T14 mu3n1 r=0 -> 0', "if (n3 === 1) {                                                  // mu3n1\n      if (r === 0) return 1;", "if (n3 === 1) {                                                  // mu3n1\n      if (r === 0) return 0;"],
  ['T15 mu3n1 r=2 -> 1', "if (r === 0) return 1;\n      if (r === 2) return 0;", "if (r === 0) return 1;\n      if (r === 2) return 1;"],
  ['T16 mu3R R=[4] -> parp', "if (rk === '4') return 1;\n      return parp(s);", "if (rk === '4') return parp(s);\n      return parp(s);"],
  ['T17 mu3R r=2 -> 1', "if (r === 2) return 0;\n    if (r === 3) return 1;\n    return parp(s);                     // r = 1, 4\n  }\n  // mu2", "if (r === 2) return 1;\n    if (r === 3) return 1;\n    return parp(s);                     // r = 1, 4\n  }\n  // mu2"],
  ['T18 mu2 r0 j1 mn3 sig -> 1', "if (mn === 3) return sig === 0 ? 0 : 2;\n      return 1;", "if (mn === 3) return 1;\n      return 1;"],
  ['T19 mu2 r0 j>=2 sig0 -> 1', "    // j >= 2\n    if (sig === 0) return 0;", "    // j >= 2\n    if (sig === 0) return 1;"],
  ['T20 mu2 r0 sig1 keys removed', "return (rk === '3,3,3' || rk === '4,3' || rk === '5') ? 2 : 0;", "return 0;"],
  ['T21 mu2 r1 sig0 j>=2 -> 0', "if (r === 1) {\n    if (sig === 1) return 0;\n    return j === 1 ? 0 : 2;\n  }", "if (r === 1) {\n    if (sig === 1) return 0;\n    return 0;\n  }"],
  ['T22 mu2 r2 -> 1', "if (r === 2) return parp(s);\n  if (r === 3) return 1;", "if (r === 2) return 1;\n  if (r === 3) return 1;"],
  ['T23 mu2 r3 -> 0', "if (r === 2) return parp(s);\n  if (r === 3) return 1;", "if (r === 2) return parp(s);\n  if (r === 3) return 0;"],
  ['T24 mu2 r4 -> 1', "if (r === 3) return 1;\n  return parp(s);                         // r = 4\n}", "if (r === 3) return 1;\n  return 1;                         // r = 4\n}"],
];
let allDetected = true;
for (const [name, orig, tampered] of tampers) {
  if (!base.includes(orig)) { console.log(name + ': PATTERN NOT FOUND [SETUP ERROR]'); allDetected = false; continue; }
  const mod = base.replace(orig, tampered);
  fs.writeFileSync('/tmp/claims_tampered_d2d8.js', mod);
  delete require.cache[require.resolve('/tmp/claims_tampered_d2d8.js')];
  const { def2d8claim } = require('/tmp/claims_tampered_d2d8.js');
  let bad = 0;
  for (const { s, X, v } of rows) {
    if (def2d8claim(s, X.split(',').map(Number)) !== v) bad++;
  }
  const flag = bad > 0 ? '[DETECTED]' : '[!!! NOT DETECTED !!!]';
  if (bad === 0) allDetected = false;
  console.log(name + ': tot=' + rows.length + ' bad=' + bad + ' ' + flag);
}
console.log(allDetected ? 'ALL TAMPER CASES DETECTED' : 'TAMPER BATTERY FAILED');
