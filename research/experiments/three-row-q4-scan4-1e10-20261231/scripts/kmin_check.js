// kmin_check.js — verify the closed form K_min(m) = min(maxprime(2m), maxprime(2m+1)) - 1
// against exact pattern enumeration (patternsOf, K8270 kit), and derive the K_min=4
// open target list for scan_4@1e10. Fast lane 0930z.
'use strict';
const { patternsOf, isAchievableF5 } = require('./ladder_scan.js');

function maxprime(n) {
  let mp = 0;
  let v = n;
  for (let p = 2; p * p <= v; p++) { if (v % p === 0) { mp = Math.max(mp, p); while (v % p === 0) v /= p; } }
  if (v > 1) mp = Math.max(mp, v);
  return mp; // largest prime factor
}
function kminFormula(m) { return Math.min(maxprime(2 * m), maxprime(2 * m + 1)) - 1; }
function kminPatterns(m) {
  const pats = patternsOf(m);
  let k = Infinity;
  for (const p of pats) { const mx = Math.max(...p.fs); if (mx < k) k = mx; }
  return k;
}

// 1. formula vs exact pattern enumeration, m <= 1000
let bad = 0;
const kminOf = new Map();
for (let m = 1; m <= 1000; m++) {
  const kp = kminPatterns(m), kf = kminFormula(m);
  kminOf.set(m, kf);
  if (kp !== kf) { bad++; console.log('MISMATCH m=' + m + ' patterns=' + kp + ' formula=' + kf); }
}
console.log('formula vs patternsOf, m<=1000: mismatches=' + bad);

// 2. K8270 consistency: isAchievableF5(m) <=> K_min(m) <= 4 (since 3,5 impossible as maxprime+1... check directly)
let bad2 = 0;
for (let m = 1; m <= 1000; m++) {
  const ach = isAchievableF5(m), k = kminOf.get(m);
  if (ach !== (k <= 4)) { bad2++; console.log('ACH MISMATCH m=' + m + ' ach=' + ach + ' K=' + k); }
}
console.log('isAchievableF5 <=> K_min<=4, m<=1000: mismatches=' + bad2);

// 3. K_min value spectrum: which values occur (3 and 5 must be absent)
const spec = new Map();
for (let m = 1; m <= 1000; m++) spec.set(kminOf.get(m), (spec.get(kminOf.get(m)) || 0) + 1);
console.log('K_min spectrum m<=1000: ' + [...spec.entries()].sort((a, b) => a[0] - b[0]).map(([k, c]) => k + ':' + c).join(' '));
console.log('K_min=3 count: ' + (spec.get(3) || 0) + '  K_min=5 count: ' + (spec.get(5) || 0));

// 4. published forced K values (results_summary.txt, 60 mults <= 100) cross-check
const pubK = {11:10,14:6,17:6,19:12,21:6,23:22,26:12,28:6,29:28,31:6,33:10,34:16,35:6,38:10,39:12,41:40,42:6,43:28,44:10,46:22,47:18,49:6,51:16,52:6,53:52,55:10,56:6,57:18,58:12,59:16,61:40,63:6,65:12,66:10,68:16,69:22,70:6,71:12,73:6,74:36,76:16,77:10,78:12,79:52,82:10,83:82,84:6,85:16,86:42,87:6,88:10,89:88,91:12,92:22,93:16,94:6,95:18,97:12,98:6,99:10};
let bad3 = 0;
for (const [m, k] of Object.entries(pubK)) if (kminOf.get(Number(m)) !== k) { bad3++; console.log('PUBK MISMATCH m=' + m + ' pub=' + k + ' formula=' + kminOf.get(Number(m))); }
console.log('published forced K values (60): mismatches=' + bad3);

// 5. K_min=4 mults <= 200, split found (census 1e9) vs open
const censusFound = new Set([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,18,20,24,27,30,32,36,40,48,54,64,72,96,128]); // firstOccurrence <= 1e9 (maxMult 128)
const k4 = [];
for (let m = 1; m <= 200; m++) if (kminOf.get(m) === 4) k4.push(m);
const k4found = k4.filter(m => censusFound.has(m));
const k4open = k4.filter(m => !censusFound.has(m));
console.log('K_min=4 mults <= 200 (' + k4.length + '): ' + k4.join(','));
console.log('  found <= 1e9 (census): ' + k4found.join(','));
console.log('  OPEN (absent <= 1e9): ' + k4open.join(','));
// sanity: open targets <= 128 must not be in census firstOccurrence; > 128 absent by maxMult=128
const censusFO = new Map([[1,3],[2,63],[3,915],[4,309],[5,6984],[6,11319],[7,73923069],[8,14487],[9,149365],[10,2248083],[12,32031],[13,63977712],[14,146335776],[15,21123829],[16,103465],[18,2416377],[20,3250335],[24,1352568],[27,355174883],[30,817162480],[32,912597],[36,14323659],[40,64888833],[48,20227929],[54,916452765],[64,29624367],[72,377204775],[96,340313347],[128,771252495]]);
let bad4 = 0;
for (const m of k4open) if (censusFO.has(m)) { bad4++; console.log('OPEN-BUT-IN-CENSUS m=' + m); }
console.log('open-list vs census: conflicts=' + bad4);
// 6. K_min<=2 mults found <= 1e9 (they are NOT scan_4 targets; their census min-s may have maxf<=3)
const kLow = [];
for (let m = 1; m <= 200; m++) if (kminOf.get(m) <= 2) kLow.push(m);
console.log('K_min<=2 mults <= 200 (' + kLow.length + '): ' + kLow.join(','));
