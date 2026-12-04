// w140patch.js — generator of the 13 C(2f+1)-corrected dNN harnesses (K1635 program,
// f=63..96 CFG audit extension from 1 verified instance to all 13).
//
// Background (w137/K1635): the published CFG conflict lists for f=63..96 systematically
// omit the p = 2f+1 entries (13 values: 63→127, 65→131, 69→139, 74→149, 75→151, 78→157,
// 81→163, 83→167, 86→173, 89→179, 90→181, 95→191, 96→193), because the w128/w130/w132
// convention omitted 2f+1-type conflicts whose firing window k=p is outside the k<=61
// universe ("inert anyway" there). w137 verified the FIRST instance (f=90, k=181):
// unpatched 8 D90-VIOLATIONS / 60 witness violations; patched (add 181 to conflicts and
// witAllow) 0 violations, collisions 181:60.
//
// This script applies the same minimal 2-list patch to each of the 13 CFG entries of the
// published w132-repaired.js (blob 0b6f04a3) and writes w140-dNN-patched.js next to the
// source. Self-check before patching each entry:
//   completeConflicts(f) (w137 first-principles rule) == published conflicts + [p]
// (i.e. the audit claim "the only missing entries are the 2f+1 ones" is re-verified
// mechanically per entry; any mismatch aborts).
// usage: node w140patch.js   (run inside the w140 experiment dir)
const fs = require('fs');
const path = require('path');
const srcPath = path.join(__dirname, '..', 'w132-cfg-83-96-harness-20261204', 'w132-repaired.js');
let src = fs.readFileSync(srcPath, 'utf8');

function isPrime(n) { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; }
function divisors(f) { const r = []; for (let g = 1; g <= f; g++) if (f % g === 0) r.push(g); return r; }
function completeConflicts(f) { return divisors(f).filter(g => (f / g) % 2 === 1).map(g => 2 * g + 1).filter(isPrime).sort((x, y) => x - y); }

const TARGETS = [
  [63, 127], [65, 131], [69, 139], [74, 149], [75, 151], [78, 157],
  [81, 163], [83, 167], [86, 173], [89, 179], [90, 181], [95, 191], [96, 193],
];
const report = [];
for (const [f, p] of TARGETS) {
  const m = src.match(new RegExp('^  ' + f + ': \\{.*$', 'm'));
  if (!m) throw new Error('CFG[' + f + '] line not found');
  const oldLine = m[0];
  // extract published conflicts and witAllow lists
  const cMatch = oldLine.match(/conflicts: \[([^\]]*)\]/);
  const wMatch = oldLine.match(/witAllow: \[([^\]]*)\]/);
  if (!cMatch || !wMatch) throw new Error('CFG[' + f + '] lists not parseable');
  const pubConf = cMatch[1].split(',').map(s => s.trim()).filter(Boolean).map(Number);
  const pubWit = wMatch[1].split(',').map(s => s.trim()).filter(Boolean).map(Number);
  // self-check: complete conflicts == published + [p]
  const comp = completeConflicts(f);
  const pubPlus = [...pubConf, p].sort((x, y) => x - y);
  const same = comp.length === pubPlus.length && comp.every((v, i) => v === pubPlus[i]);
  if (!same) throw new Error('CFG[' + f + '] self-check FAILED: complete=' + JSON.stringify(comp) + ' published+p=' + JSON.stringify(pubPlus));
  if (pubConf.includes(p)) throw new Error('CFG[' + f + '] already contains ' + p);
  // minimal 2-list patch (w137-d90-patch.js pattern)
  const newLine = oldLine
    .replace('conflicts: [' + cMatch[1] + ']', 'conflicts: [' + (cMatch[1] ? cMatch[1] + ', ' : '') + p + ']')
    .replace('witAllow: [' + wMatch[1] + ']', 'witAllow: [' + wMatch[1] + ', ' + p + ']');
  if (newLine === oldLine) throw new Error('CFG[' + f + '] patch did not apply');
  const patched = src.replace(oldLine, newLine);
  const outName = 'w140-d' + f + '-patched.js';
  fs.writeFileSync(path.join(__dirname, outName), patched);
  report.push({ f, p, pubConf, pubWit, comp, outName });
  console.log('written ' + outName + '  (conflicts ' + JSON.stringify(pubConf) + ' -> +' + p + '; witAllow +' + p + '; self-check completeConflicts OK)');
}
fs.writeFileSync(path.join(__dirname, 'outputs', 'w140-patch-report.json'), JSON.stringify(report, null, 1) + '\n');
console.log('ALL 13 PATCHED HARNESSSES WRITTEN; self-checks passed (completeConflicts == published + [2f+1] for every entry).');
