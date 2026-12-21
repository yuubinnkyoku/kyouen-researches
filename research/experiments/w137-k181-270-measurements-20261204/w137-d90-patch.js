// w137-d90-patch.js — reproducible generator of the C181-corrected d90 harness.
// Applies the minimal 2-list patch to the published w132-repaired.js CFG entry for f=90:
//   conflicts: [5,13,37,61]        -> [5,13,37,61,181]   (p=181=2*90+1, g=90, 90/90=1 odd)
//   witAllow:  [...,37,61]         -> [...,37,61,181]
// and writes w137-d90-patched.js next to the source. Verification output (k=181):
//   unpatched: 8 D90-VIOLATIONS, 60 witness violations, collisions 0
//   patched:   0 violations, collisions 181:60, refined form gains tw181c(A181 & nsA181 off & 181|k)
// usage: node w137-d90-patch.js   (run inside the w137 experiment dir; source path relative ../w132-...)
const fs = require('fs');
const path = require('path');
const srcPath = path.join(__dirname, '..', '..', 'experiments', 'w132-cfg-83-96-harness-20261204', 'w132-repaired.js');
let src = fs.readFileSync(srcPath, 'utf8');
const m = src.match(/^  90: \{.*$/m);
if (!m) throw new Error('CFG[90] line not found');
const oldLine = m[0];
const newLine = oldLine
  .replace('conflicts: [5, 13, 37, 61]', 'conflicts: [5, 13, 37, 61, 181]')
  .replace('witAllow: [2, 3, 5, 7, 11, 13, 19, 31, 37, 61]', 'witAllow: [2, 3, 5, 7, 11, 13, 19, 31, 37, 61, 181]');
if (oldLine === newLine) throw new Error('patch did not apply (source line drifted)');
fs.writeFileSync(path.join(__dirname, 'w137-d90-patched.js'), src.replace(oldLine, newLine));
console.log('w137-d90-patched.js written (single CFG line changed; no engine logic touched)');
