// runw140.js — runs the 13 first-firing rows (k = 2f+1) with the published (unpatched)
// w132-repaired.js and the C(2f+1)-corrected w140-dNN-patched.js harnesses.
// For each (f, p): node <harness> dF p p > outputs/w140-dF-p-{unpatched,patched}.txt
// Crash-safe: existing outputs are skipped.
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const TARGETS = [
  [63, 127], [65, 131], [69, 139], [74, 149], [75, 151], [78, 157],
  [81, 163], [83, 167], [86, 173], [89, 179], [90, 181], [95, 191], [96, 193],
];
const SRC = path.join(__dirname, '..', 'w132-cfg-83-96-harness-20261204', 'w132-repaired.js');
const t0 = Date.now();
for (const [f, p] of TARGETS) {
  for (const [tag, harness] of [['unpatched', SRC], ['patched', path.join(__dirname, 'w140-d' + f + '-patched.js')]]) {
    const outPath = path.join(__dirname, 'outputs', 'w140-d' + f + '-' + p + '-' + tag + '.txt');
    if (fs.existsSync(outPath) && fs.statSync(outPath).size > 1000) { console.log('skip existing', f, tag); continue; }
    const tc = Date.now();
    const out = execFileSync('node', [harness, 'd' + f, String(p), String(p)], { maxBuffer: 64 * 1024 * 1024 });
    fs.writeFileSync(outPath, out);
    console.log('d' + f + ' k=' + p + ' ' + tag + ' done in ' + ((Date.now() - tc) / 1000).toFixed(1) + 's (total ' + ((Date.now() - t0) / 1000).toFixed(1) + 's)');
  }
}
console.log('ALL W140 ROWS DONE in ' + ((Date.now() - t0) / 1000).toFixed(1) + 's');
