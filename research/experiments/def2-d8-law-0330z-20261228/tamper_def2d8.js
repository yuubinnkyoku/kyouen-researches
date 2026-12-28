'use strict';
// TAMPER battery: mutate the law in ~20 ways; each mutation MUST produce bads
// on the census s=10..24 (detection). A mutation with 0 bads = silent corruption.
const fs = require('fs');
const { execSync } = require('child_process');
const rows = fs.readFileSync('census_def2d8_10_24.jsonl', 'utf8').trim().split('\n').map(JSON.parse);
const base = fs.readFileSync('claims_def2d8.js', 'utf8');
const muts = [
  ['ones parp->par', "if (Y.length === 0) return parp(s);", "if (Y.length === 0) return s % 2;"],
  ['m1 m=2 1->0', "if (m === 2) return 1;", "if (m === 2) return 0;"],
  ['m1 r13 1->0', "if (r === 1 || r === 3) return 1;\n    if (m % 2 === 1", "if (r === 1 || r === 3) return 0;\n    if (m % 2 === 1"],
  ['m1 oddm r02 0->1', "if (m % 2 === 1 && (r === 0 || r === 2)) return 0;", "if (m % 2 === 1 && (r === 0 || r === 2)) return 1;"],
  ['p2 r3 1->0', "if (Y.every(y => y === 2)) {                                     // p2\n    if (r === 3) return 1;", "if (Y.every(y => y === 2)) {                                     // p2\n    if (r === 3) return 0;"],
  ['p3 r2sodd 0->2', "if (r === 2 && s % 2 === 1) return 0;", "if (r === 2 && s % 2 === 1) return 2;"],
  ['mu5 r0 0->1', "if (mu >= 5) {                                                   // mu5\n    if (r === 0) return 0;", "if (mu >= 5) {                                                   // mu5\n    if (r === 0) return 1;"],
  ['mu5 r1 1->0', "if (r === 1 || r === 3) return 1;\n    if (r === 2) return 0;\n    return parp(s);                   // r >= 4", "if (r === 1 || r === 3) return 0;\n    if (r === 2) return 0;\n    return parp(s);                   // r >= 4"],
  ['mu4 r1 1->0', "if (mu === 4) {                                                  // mu4\n    if (r === 1 || r === 3) return 1;", "if (mu === 4) {                                                  // mu4\n    if (r === 1 || r === 3) return 0;"],
  ['mu4 r2 0->1', "if (r === 2) return 0;\n    return parp(s);                   // r=0, r>=4", "if (r === 2) return 1;\n    return parp(s);                   // r=0, r>=4"],
  ['mu3 r0 n3==1 1->0', "if (n3 === 1 || R3.join(',') === '4') return 1;", "if (n3 === 1 || R3.join(',') === '4') return 0;"],
  ['mu3 r0 R4 parp->1', "if (n3 === 1 || R3.join(',') === '4') return 1;\n      return parp(s);", "if (n3 === 1) return 1;\n      return 1;"],
  ['mu3 r2 0->1', "if (r === 2) return 0;\n    if (r === 3) return 1;\n    return parp(s);                   // r=1, r>=4", "if (r === 2) return 1;\n    if (r === 3) return 1;\n    return parp(s);                   // r=1, r>=4"],
  ['mu3 r3 1->0', "if (r === 2) return 0;\n    if (r === 3) return 1;\n    return parp(s);                   // r=1, r>=4", "if (r === 2) return 0;\n    if (r === 3) return 0;\n    return parp(s);                   // r=1, r>=4"],
  ['mu2 r3 1->0', "if (r === 3) return 1;\n  if (r === 0) {", "if (r === 3) return 0;\n  if (r === 0) {"],
  ['mu2 r0 j1 mn4 1->0', "if (j === 1) return mn >= 4 ? 1 : parp(s);", "if (j === 1) return mn >= 4 ? 0 : parp(s);"],
  ['mu2 r0 tight drop', "if (rk === '5' || rk === '4,3' || rk === '3,3,3') return 2;", ""],
  ['mu2 r0 j>=2 0->1', "return 0;                        // j >= 2", "return 1;                        // j >= 2"],
  ['mu2 r1 j1 0->1', "if (r === 1) {\n    if (j === 1) return 0;", "if (r === 1) {\n    if (j === 1) return 1;"],
  ['mu2 r1 j>=2 parp->0', "if (r === 1) {\n    if (j === 1) return 0;\n    return parp(s);                  // j >= 2", "if (r === 1) {\n    if (j === 1) return 0;\n    return 0;                  // j >= 2"],
  ['mu2 r2 parp->0', "return parp(s);                     // r=2, r>=4", "return 0;                     // r=2, r>=4"],
  ['parp inverted', "const parp = (s) => 2 * (s % 2);", "const parp = (s) => 2 * (1 - s % 2);"],
];
let pass = 0, fail = 0;
for (const [name, a, b] of muts) {
  if (!base.includes(a)) { console.log('SKIP-NOMATCH ' + name); fail++; continue; }
  const mutated = base.replace(a, b);
  fs.writeFileSync('claims_tamper_tmp.js', mutated);
  const src = fs.readFileSync('claims_tamper_tmp.js', 'utf8').replace('claims_def2d8', 'claims_tamper_tmp');
  fs.writeFileSync('claims_tamper_tmp.js', src);
  // check via a fresh process
  const out = execSync('node -e "const fs=require(\'fs\');const {def2d8claim}=require(\'./claims_tamper_tmp.js\');let bad=0;for(const ln of fs.readFileSync(\'census_def2d8_10_24.jsonl\',\'utf8\').trim().split(\'\\n\')){const {s,X,v}=JSON.parse(ln);if(def2d8claim(s,X.split(\',\').map(Number))!==v)bad++;}console.log(bad);"').toString().trim();
  const n = parseInt(out, 10);
  if (n > 0) { console.log('DETECTED ' + name + ' bad=' + n); pass++; }
  else { console.log('!!! SILENT ' + name); fail++; }
}
fs.unlinkSync('claims_tamper_tmp.js');
console.log('TAMPER pass=' + pass + ' fail=' + fail);
