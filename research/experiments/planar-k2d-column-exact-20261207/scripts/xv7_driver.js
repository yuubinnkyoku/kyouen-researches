// xv7_driver.js — cross-validate pack_enum7 (k=3a-5) against structure-free brute force.
// Runs every 5P/3P1S/P2S/2P1E/SE config for (a,m), collects run results, checks:
//  (1) SOUNDNESS: every run witness is a member of the brute safe set list
//  (2) MODE: witness column-deficit pattern matches the run mode pattern
//  (3) CONFIG-COLUMNS: witness special columns match the config tuple exactly
//  (4) PER-CONFIG COMPLETENESS (stronger than xv6): let matchCount = number of brute
//      safe sets whose special columns equal the config tuple exactly; then
//      run.found MUST equal (matchCount > 0). A broken DFS that misses witnesses
//      or hallucinates one fails here (xv6 only argued orbit coverage).
//  (5) ORBIT COVERAGE: every brute safe set's column tuple (or its x-reflection)
//      is in the config list (per-pattern bound check as in xv6)
//  (6) PATTERN CLOSURE: brute patterns ⊆ {11111, 1112, 122, 113, 23}
// Control: env TAMPER=1 flips the expected found of the FIRST positive config
// (must produce >=1 FAIL; proves the checks fire).
const { execSync } = require('child_process');
const a = parseInt(process.argv[2], 10), m = parseInt(process.argv[3], 10);
const cat = process.argv[4], bruteFile = process.argv[5];
const TAMPER = process.env.TAMPER === '1';
const brute = require('./' + bruteFile);
const bruteSet = new Set(brute.all_witnesses.map(w => w.join(',')));
const patOf = (w) => { const cnt = new Array(a).fill(0); for (const p of w) cnt[p % a]++; return cnt.map(c => 3 - c).filter(d => d > 0).sort().join(''); };
const colsOf = (w) => { const cnt = new Array(a).fill(0); for (const p of w) cnt[p % a]++; const pair = [], single = [], empty = []; for (let c = 0; c < a; c++) { if (cnt[c] === 2) pair.push(c); else if (cnt[c] === 1) single.push(c); else if (cnt[c] === 0) empty.push(c); } return { pair, single, empty }; };
const brutePat = {}; for (const w of brute.all_witnesses) brutePat[patOf(w)] = (brutePat[patOf(w)] || 0) + 1;
const configs = [];
const F32 = Math.floor(3 * (a - 1) / 2), F52 = Math.floor(5 * (a - 1) / 2);
for (let c1 = 0; c1 < a; c1++) for (let c2 = c1 + 1; c2 < a; c2++) for (let c3 = c2 + 1; c3 < a; c3++) for (let c4 = c3 + 1; c4 < a; c4++) for (let c5 = c4 + 1; c5 < a; c5++)
  if (c1 + c2 + c3 + c4 + c5 <= F52) configs.push({ env: { QUINTS: [c1, c2, c3, c4, c5].join(',') }, mode: '5P', pat: '11111', pair: [c1, c2, c3, c4, c5], single: [], empty: [] });
for (let p1 = 0; p1 < a; p1++) for (let p2 = p1 + 1; p2 < a; p2++) for (let p3 = p2 + 1; p3 < a; p3++) for (let s = 0; s < a; s++)
  if (s !== p1 && s !== p2 && s !== p3 && p1 + p2 + p3 + s <= 2 * (a - 1)) configs.push({ env: { TRIP1S: [p1, p2, p3, s].join(',') }, mode: '3P1S', pat: '1112', pair: [p1, p2, p3], single: [s], empty: [] });
for (let s1 = 0; s1 < a; s1++) for (let s2 = s1 + 1; s2 < a; s2++) for (let p = 0; p < a; p++)
  if (p !== s1 && p !== s2 && p + s1 + s2 <= F32) configs.push({ env: { PAIR2S: [p, s1, s2].join(',') }, mode: 'P2S', pat: '122', pair: [p], single: [s1, s2], empty: [] });
for (let p1 = 0; p1 < a; p1++) for (let p2 = p1 + 1; p2 < a; p2++) for (let e = 0; e < a; e++)
  if (e !== p1 && e !== p2 && p1 + p2 + e <= F32) configs.push({ env: { PAIR1E: [p1, p2, e].join(',') }, mode: '2P1E', pat: '113', pair: [p1, p2], single: [], empty: [e] });
for (let s = 0; s < a; s++) for (let e = 0; e < a; e++)
  if (s !== e && s + e <= a - 1) configs.push({ env: { S1E: [s, e].join(',') }, mode: 'SE', pat: '23', pair: [], single: [s], empty: [e] });
console.log('configs to run:', configs.length);
// per-config brute match counts (exact special-column equality)
const matchKey = (cfg) => JSON.stringify([cfg.pair, cfg.single, cfg.empty]);
const matchCount = {}; for (const cfg of configs) matchCount[matchKey(cfg)] = 0;
const PATS = new Set(['11111', '1112', '122', '113', '23']);
let patternFail = 0;
for (const w of brute.all_witnesses) {
  const c = colsOf(w);
  const key = JSON.stringify([c.pair, c.single, c.empty]);
  if (key in matchCount) matchCount[key]++;
  else if (!PATS.has(patOf(w))) { patternFail++; if (patternFail <= 3) console.log('PATTERN-CLOSURE FAIL', w, patOf(w)); }
  // tuple not in config list is fine when the reflection is (orbit coverage check below);
  // pattern closure only requires the deficit partition to be one of the 5 mode types.
}
const covered = new Set(); const runPatCnt = {}; let bad = 0; let tamperDone = false;
for (const cfg of configs) {
  const envStr = Object.entries(cfg.env).map(([k, v]) => k + '=' + v).join(' ');
  const out = execSync(`env ${envStr} node ../scripts/pack_enum7.js ${a} ${m} ${cat} ck_xv7_tmp.json 60000`, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
  const j = JSON.parse(out.trim().split('\n').pop());
  const key = JSON.stringify([j.mode, cfg.env]);
  runPatCnt[key] = { found: j.found, nodes: j.nodes, dead: j.dead };
  const mc = matchCount[matchKey(cfg)];
  let expected = mc > 0;
  if (TAMPER && !tamperDone && expected) { expected = !expected; tamperDone = true; console.log('TAMPER control fired on', key); }
  if (j.found !== expected) { console.log('PER-CONFIG COMPLETENESS FAIL', key, 'found=', j.found, 'bruteMatch=', mc); bad++; }
  if (j.found) {
    const w = j.witness;
    if (!bruteSet.has(w.join(','))) { console.log('SOUNDNESS FAIL', key, w); bad++; }
    if (patOf(w) !== cfg.pat) { console.log('MODE-PATTERN FAIL', key, patOf(w), w); bad++; }
    const c = colsOf(w);
    if (JSON.stringify([c.pair, c.single, c.empty]) !== matchKey(cfg)) { console.log('CONFIG-COLUMNS FAIL', key, JSON.stringify(c)); bad++; }
    covered.add(w.join(','));
  }
}
// orbit coverage: every brute set's tuple (or reflection) must be in the config list
const refl = (cols) => cols.map(c => a - 1 - c).sort((u, v) => u - v);
const configSet = new Set(configs.map(matchKey));
let uncovered = 0;
for (const w of brute.all_witnesses) {
  const c = colsOf(w);
  const t1 = JSON.stringify([c.pair, c.single, c.empty]);
  const t2 = JSON.stringify([refl(c.pair), refl(c.single), refl(c.empty)]);
  if (!configSet.has(t1) && !configSet.has(t2)) { uncovered++; if (uncovered <= 3) console.log('COVERAGE FAIL', w, patOf(w)); }
}
console.log('brute patterns:', JSON.stringify(brutePat));
console.log('positive configs:', Object.values(runPatCnt).filter(r => r.found).length, 'negative:', Object.values(runPatCnt).filter(r => !r.found).length);
console.log('brute sets found as witnesses:', covered.size, '/', brute.all_witnesses.length);
console.log('soundness/mode/config-columns/completeness fails:', bad, 'pattern-closure fails:', patternFail, 'brute sets not orbit-covered:', uncovered);
const pass = bad === 0 && uncovered === 0 && patternFail === 0 && (!TAMPER || tamperDone);
console.log('VERDICT:', pass ? 'PASS' : 'FAIL');
