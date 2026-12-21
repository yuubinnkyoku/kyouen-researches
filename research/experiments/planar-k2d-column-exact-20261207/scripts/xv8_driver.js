// xv8_driver.js — cross-validate pack_enum8 (k=3a-6) against structure-free brute force.
// Runs every 6P/4P1S/2P2S/3S/3P1E/P1S1E/2E config for (a,m), collects run results, checks:
//  (1) SOUNDNESS: every run witness is a member of the brute safe set list
//  (2) MODE: witness column-deficit pattern matches the run mode pattern
//  (3) CONFIG-COLUMNS: witness special columns match the config tuple exactly
//  (4) PER-CONFIG COMPLETENESS: let matchCount = number of brute safe sets whose
//      special columns equal the config tuple exactly; then run.found MUST equal
//      (matchCount > 0). A broken DFS that misses witnesses or hallucinates one
//      fails here.
//  (5) ORBIT COVERAGE: every brute safe set's column tuple (or its x-reflection)
//      is in the config list
//  (6) PATTERN CLOSURE: brute patterns ⊆ {111111, 11112, 1122, 222, 1113, 123, 33}
// Control: env TAMPER=1 flips the expected found of the FIRST positive config
// (must produce >=1 FAIL; proves the checks fire).
const { execSync } = require('child_process');
const a = parseInt(process.argv[2], 10), m = parseInt(process.argv[3], 10);
const cat = process.argv[4], bruteFile = process.argv[5];
const TAMPER = process.env.TAMPER === '1';
const brute = require(bruteFile.startsWith('/') ? bruteFile : './' + bruteFile);
const bruteSet = new Set(brute.all_witnesses.map(w => w.join(',')));
const patOf = (w) => { const cnt = new Array(a).fill(0); for (const p of w) cnt[p % a]++; return cnt.map(c => 3 - c).filter(d => d > 0).sort().join(''); };
const colsOf = (w) => { const cnt = new Array(a).fill(0); for (const p of w) cnt[p % a]++; const pair = [], single = [], empty = []; for (let c = 0; c < a; c++) { if (cnt[c] === 2) pair.push(c); else if (cnt[c] === 1) single.push(c); else if (cnt[c] === 0) empty.push(c); } return { pair, single, empty }; };
const brutePat = {}; for (const w of brute.all_witnesses) brutePat[patOf(w)] = (brutePat[patOf(w)] || 0) + 1;
const configs = [];
const F32 = Math.floor(3 * (a - 1) / 2), F52 = Math.floor(5 * (a - 1) / 2);
// 6P: six pair columns, sum <= 3(a-1)
for (let c1 = 0; c1 < a; c1++) for (let c2 = c1 + 1; c2 < a; c2++) for (let c3 = c2 + 1; c3 < a; c3++) for (let c4 = c3 + 1; c4 < a; c4++) for (let c5 = c4 + 1; c5 < a; c5++) for (let c6 = c5 + 1; c6 < a; c6++)
  if (c1 + c2 + c3 + c4 + c5 + c6 <= 3 * (a - 1)) configs.push({ env: { SEXTS: [c1, c2, c3, c4, c5, c6].join(',') }, mode: '6P', pat: '111111', pair: [c1, c2, c3, c4, c5, c6], single: [], empty: [] });
// 4P1S: four pair columns + one single, sum <= floor(5(a-1)/2)
for (let q1 = 0; q1 < a; q1++) for (let q2 = q1 + 1; q2 < a; q2++) for (let q3 = q2 + 1; q3 < a; q3++) for (let q4 = q3 + 1; q4 < a; q4++) for (let s = 0; s < a; s++)
  if (s !== q1 && s !== q2 && s !== q3 && s !== q4 && q1 + q2 + q3 + q4 + s <= F52) configs.push({ env: { QUAD1S: [q1, q2, q3, q4, s].join(',') }, mode: '4P1S', pat: '11112', pair: [q1, q2, q3, q4], single: [s], empty: [] });
// 2P2S: two pair columns + two singles, sum <= 2(a-1)
for (let p1 = 0; p1 < a; p1++) for (let p2 = p1 + 1; p2 < a; p2++) for (let s1 = 0; s1 < a; s1++) for (let s2 = s1 + 1; s2 < a; s2++)
  if (p1 !== s1 && p1 !== s2 && p2 !== s1 && p2 !== s2 && p1 + p2 + s1 + s2 <= 2 * (a - 1)) configs.push({ env: { PAIR2S2: [p1, p2, s1, s2].join(',') }, mode: '2P2S', pat: '1122', pair: [p1, p2], single: [s1, s2], empty: [] });
// 3S: three singles, sum <= floor(3(a-1)/2)
for (let s1 = 0; s1 < a; s1++) for (let s2 = s1 + 1; s2 < a; s2++) for (let s3 = s2 + 1; s3 < a; s3++)
  if (s1 + s2 + s3 <= F32) configs.push({ env: { S3C: [s1, s2, s3].join(',') }, mode: '3S', pat: '222', pair: [], single: [s1, s2, s3], empty: [] });
// 3P1E: three pair columns + one empty, sum <= 2(a-1)
for (let p1 = 0; p1 < a; p1++) for (let p2 = p1 + 1; p2 < a; p2++) for (let p3 = p2 + 1; p3 < a; p3++) for (let e = 0; e < a; e++)
  if (e !== p1 && e !== p2 && e !== p3 && p1 + p2 + p3 + e <= 2 * (a - 1)) configs.push({ env: { TRIP1E: [p1, p2, p3, e].join(',') }, mode: '3P1E', pat: '1113', pair: [p1, p2, p3], single: [], empty: [e] });
// P1S1E: one pair + one single + one empty, sum <= floor(3(a-1)/2)
for (let p = 0; p < a; p++) for (let s = 0; s < a; s++) for (let e = 0; e < a; e++)
  if (s !== p && e !== p && e !== s && p + s + e <= F32) configs.push({ env: { PS1E: [p, s, e].join(',') }, mode: 'P1S1E', pat: '123', pair: [p], single: [s], empty: [e] });
// 2E: two empties, sum <= a-1
for (let e1 = 0; e1 < a; e1++) for (let e2 = e1 + 1; e2 < a; e2++)
  if (e1 + e2 <= a - 1) configs.push({ env: { E2C: [e1, e2].join(',') }, mode: '2E', pat: '33', pair: [], single: [], empty: [e1, e2] });
console.log('configs to run:', configs.length);
// per-config brute match counts (exact special-column equality)
const matchKey = (cfg) => JSON.stringify([cfg.pair, cfg.single, cfg.empty]);
const matchCount = {}; for (const cfg of configs) matchCount[matchKey(cfg)] = 0;
const PATS = new Set(['111111', '11112', '1122', '222', '1113', '123', '33']);
let patternFail = 0;
for (const w of brute.all_witnesses) {
  const c = colsOf(w);
  const key = JSON.stringify([c.pair, c.single, c.empty]);
  if (key in matchCount) matchCount[key]++;
  else if (!PATS.has(patOf(w))) { patternFail++; if (patternFail <= 3) console.log('PATTERN-CLOSURE FAIL', w, patOf(w)); }
}
const covered = new Set(); const runPatCnt = {}; let bad = 0; let tamperDone = false;
for (const cfg of configs) {
  const envStr = Object.entries(cfg.env).map(([k, v]) => k + '=' + v).join(' ');
  const out = execSync(`env ${envStr} node ../scripts/pack_enum8.js ${a} ${m} ${cat} ck_xv8_tmp.json 60000`, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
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
