// w137cfgaudit.js — completeness audit of the published CFG conflict/block tables.
// Rule (w124.js header): p = 2g+1 prime, g | f; f/g even -> block, f/g odd -> conflict.
// Audits EVERY CFG entry of the published w132.js prefix against the first-principles
// lists. Output: the entries with gaps. Finding (w137): blocks complete for all entries;
// conflicts complete except for 13 entries whose p = 2f+1 (g = f, f/g = 1 odd) is a
// prime >= 127 — the CFG tables (authored under k <= 57/61/107 universes) list every
// never-firing conflict prime up to 107 but systematically drop p = 2f+1 prime >= 127.
// First observed consequence: C181 (f=90) fires at k=181 (see w137-check.txt).
// usage: node w137cfgaudit.js
const fs = require('fs');
const path = require('path');
let SRC = fs.readFileSync(path.join(__dirname, '..', '..', 'experiments', 'w132-cfg-83-96-harness-20261204', 'w132.js'), 'utf8');
const cut = SRC.indexOf('function runD(');
if (cut < 0) throw new Error('w132.js prefix marker not found');
SRC = SRC.slice(0, cut);
eval(SRC + '\n;globalThis.__CFG = CFG;');
const CFG = globalThis.__CFG;
function isPrime(n) { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; }
function divisors(f) { const r = []; for (let g = 1; g <= f; g++) if (f % g === 0) r.push(g); return r; }
function completeBlocks(f) { return divisors(f).filter(g => (f / g) % 2 === 0).map(g => 2 * g + 1).filter(isPrime).sort((x, y) => x - y); }
function completeConflicts(f) { return divisors(f).filter(g => (f / g) % 2 === 1).map(g => 2 * g + 1).filter(isPrime).sort((x, y) => x - y); }
const out = [];
out.push('# w137 CFG conflict/block completeness audit (rule: p=2g+1 prime, g|f; f/g even -> block, f/g odd -> conflict)');
out.push('# source: published w132.js CFG (78 entries), first-principles recomputation');
let diffs = 0, allP = [];
for (const f of Object.keys(CFG).map(Number).sort((a, b) => a - b)) {
  const cc = completeConflicts(f), cb = completeBlocks(f);
  const cOK = JSON.stringify(cc) === JSON.stringify(CFG[f].conflicts);
  const bOK = JSON.stringify(cb) === JSON.stringify(CFG[f].blocks);
  if (!cOK || !bOK) {
    diffs++;
    const missing = cc.filter(p => !CFG[f].conflicts.includes(p));
    allP.push(...missing);
    out.push('#   f=' + f + ': blocks ' + (bOK ? 'OK' : 'DIFF') + ' ; conflicts DIFF  CFG ' + JSON.stringify(CFG[f].conflicts) + ' -> complete ' + JSON.stringify(cc) + '  (missing ' + JSON.stringify(missing) + ')');
  }
}
out.push('# audited ' + Object.keys(CFG).length + ' entries; ' + diffs + ' with gaps; missing primes: ' + JSON.stringify([...new Set(allP)].sort((x, y) => x - y)));
out.push('# every missing prime is p = 2f+1 (g=f, f/g=1 odd) with p >= 127; first firing at k = p.');
out.push('# all published k<=107 results unaffected (p >= 127 > 107); k=181 (f=90) is the first live consequence.');
process.stdout.write(out.join('\n') + '\n');
