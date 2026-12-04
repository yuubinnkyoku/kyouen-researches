#!/usr/bin/env node
// w142patch.js — regenerate the w142 engines from the published w132-repaired.js.
//
// Two independent one-line edits:
//   (P1) w140 conflicts patch (reproduces the published w140 engine):
//        f=96 config `conflicts: []` -> `conflicts: [193]`
//   (P2) w142 tw2Lists universe-cap removal (THE fix of this experiment):
//        npgl branch `while (d <= 57 && Math.log2(d) <= cfg.depth2)`
//        -> `while (Math.log2(d) <= cfg.depth2)`
//        The `d <= 57` guard is a relic of the old k<=57 universe. Lemma TW2
//        (see README): for even f every f-power residue r=x^f satisfies
//        r = 1 mod 2^(v2(f)+2), so a '0' at split coordinate d=2^a with
//        a <= v2(f)+2 = depth2 is always dead — no upper bound is needed.
//
// Outputs:
//   w140-d96-patched.js  = base + P1   (must reproduce published w140 bytes)
//   w142-d96.js          = base + P1 + P2
//   w142-fixed.js        = base + P2   (general battery engine)
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const base = fs.readFileSync(path.join(__dirname, 'w132-repaired.js'));
const blobSha = (b) => {
  const h = crypto.createHash('sha1');
  h.update('blob ' + b.length + '\0'); h.update(b);
  return h.digest('hex');
};
const BASE_SHA = '0b6f04a34e3ac1cebedbd24c8bdf8cc1b4d19505';
if (blobSha(base) !== BASE_SHA) {
  console.error('FATAL: w132-repaired.js blob sha mismatch: ' + blobSha(base));
  process.exit(1);
}
let src = base.toString('utf8');

// --- P1: w140 2-list patch (conflicts AND witAllow += 193) on f=96 -------
// (w140patch.js pattern: add p=2f+1=193 to both lists; verified there by the
//  completeConflicts first-principles self-check for all 13 CFG entries)
const cfg96 = '96: { f: 96, even: true, v2f: 5, depth2: 7, blocks: [3, 5, 7, 13, 17, 97], conflicts: [], slack: [], partners: [2, 3, 4, 6, 8, 12, 16, 24, 32, 48], witAllow: [2, 3, 5, 7, 13, 17, 97] },';
const cfg96p = cfg96
  .replace('conflicts: []', 'conflicts: [193]')
  .replace('witAllow: [2, 3, 5, 7, 13, 17, 97]', 'witAllow: [2, 3, 5, 7, 13, 17, 97, 193]');
if (src.split(cfg96).length !== 2) { console.error('FATAL: f=96 config line not unique'); process.exit(1); }
const p1 = src.replace(cfg96, cfg96p);

// --- P2: tw2Lists npgl cap removal ---------------------------------------
const capOld = 'while (d <= 57 && Math.log2(d) <= cfg.depth2) { npgl.push(d); d *= 2; }';
const capNew = 'while (Math.log2(d) <= cfg.depth2) { npgl.push(d); d *= 2; }';
if (src.split(capOld).length !== 2) { console.error('FATAL: npgl cap line not unique'); process.exit(1); }
const p2 = src.replace(capOld, capNew);

// sanity: the gsplit branch must have no k<=57 cap (unchanged)
if (!/while \(2 \* g <= Math\.pow\(2, cfg\.depth2\)\) \{ gsplit\.push/.test(p2)) {
  console.error('FATAL: gsplit branch shape unexpected'); process.exit(1);
}

fs.writeFileSync(path.join(__dirname, 'w140-d96-patched.js'), p1);
fs.writeFileSync(path.join(__dirname, 'w142-d96.js'), p1.replace(capOld, capNew));
fs.writeFileSync(path.join(__dirname, 'w142-fixed.js'), p2);
console.log('OK: base blob sha verified ' + BASE_SHA);
console.log('OK: w140-d96-patched.js (P1)   ' + blobSha(Buffer.from(p1, 'utf8')));
console.log('OK: w142-d96.js (P1+P2)       ' + blobSha(Buffer.from(p1.replace(capOld, capNew), 'utf8')));
console.log('OK: w142-fixed.js (P2)         ' + blobSha(Buffer.from(p2, 'utf8')));
