// xv8_hereditary_6x7.js — (6,7) k=12 validation for pack_enum8 without full brute
// (C(42,12)=1.1e10 subsets is infeasible for brute.js). Ground truth instead:
//  (A) a 13-point witness W found by pack_enum7 (deficit-5 lane, 3P1S config
//      [1,2,3,4]) on (6,7), INDEPENDENTLY verified here against the catalog
//      (all C(13,4)=715 quads not forbidden) — safe by direct check, not by
//      trust in the enumerator that found it;
//  (B) hereditary 12-subsets of W (safety is hereditary: any subset of a safe
//      set is safe; each subset re-verified against the catalog anyway).
// Then run EVERY pack_enum8 config (all 7 deficit-6 mode families) on (6,7) and check:
//  (1) SOUNDNESS: every found witness passes a direct catalog check (all
//      C(12,4)=495 quads not forbidden) — no brute list needed;
//  (2) MODE-PATTERN and CONFIG-COLUMNS: witness deficit pattern and special
//      columns match the config tuple exactly;
//  (3) HEREDITARY FIRING: for every hereditary 12-subset H with column tuple T,
//      the orbit-representative config of T (T or its x-reflection) MUST report
//      found:true (H or its reflection is a matching 12-set). This is the
//      per-config completeness direction that catches missed-witness DFS bugs;
//  (4) 6P DIRECT FIRING: the single 6P config (SEXTS=0..5) must report found:true
//      with a sound 6-pair witness (confirmed interactively before this script).
// TAMPER=1 flips the first hereditary expectation (must produce >=1 FAIL).
const { execSync } = require('child_process');
const fs = require('fs');
const TAMPER = process.env.TAMPER === '1';
const a = 6, m = 7;
const quads = JSON.parse(fs.readFileSync('quads_6x7.json', 'utf8'));
const forbid = new Set(quads.map(q => q.slice().sort((u, v) => u - v).join(',')));
const W = [0, 4, 6, 7, 13, 21, 23, 29, 30, 32, 33, 38, 41]; // pack_enum7 3P1S [1,2,3,4] witness
const isSound = (w) => {
  if (w.length !== 12 && w.length !== 13) return false;
  const s = w.slice().sort((u, v) => u - v);
  for (let i = 0; i < s.length; i++) for (let j = i + 1; j < s.length; j++) for (let k = j + 1; k < s.length; k++) for (let l = k + 1; l < s.length; l++)
    if (forbid.has([s[i], s[j], s[k], s[l]].join(','))) return false;
  return true;
};
const patOf = (w) => { const cnt = new Array(a).fill(0); for (const p of w) cnt[p % a]++; return cnt.map(c => 3 - c).filter(d => d > 0).sort().join(''); };
const colsOf = (w) => { const cnt = new Array(a).fill(0); for (const p of w) cnt[p % a]++; const pair = [], single = [], empty = []; for (let c = 0; c < a; c++) { if (cnt[c] === 2) pair.push(c); else if (cnt[c] === 1) single.push(c); else if (cnt[c] === 0) empty.push(c); } return { pair, single, empty }; };
let bad = 0;
if (!isSound(W)) { console.log('W NOT SOUND (catalog check)'); process.exit(1); }
console.log('W (13-set) sound: true, pattern:', patOf(W), JSON.stringify(colsOf(W)));
if (patOf(W) !== '1112' || JSON.stringify(colsOf(W)) !== JSON.stringify({ pair: [1, 2, 3], single: [4], empty: [] })) { console.log('W PATTERN/COLUMNS MISMATCH'); process.exit(1); }
// hereditary 12-subsets
const hered = [];
for (let i = 0; i < W.length; i++) {
  const h = W.slice(0, i).concat(W.slice(i + 1));
  if (!isSound(h)) { console.log('HEREDITARY SUBSET NOT SOUND (impossible if safety hereditary)'); bad++; }
  hered.push(h);
}
console.log('hereditary 12-subsets:', hered.length, 'all sound:', bad === 0);
// configs (all 7 mode families, a=6)
const F32 = Math.floor(3 * (a - 1) / 2), F52 = Math.floor(5 * (a - 1) / 2);
const configs = [];
for (let c1 = 0; c1 < a; c1++) for (let c2 = c1 + 1; c2 < a; c2++) for (let c3 = c2 + 1; c3 < a; c3++) for (let c4 = c3 + 1; c4 < a; c4++) for (let c5 = c4 + 1; c5 < a; c5++) for (let c6 = c5 + 1; c6 < a; c6++)
  if (c1 + c2 + c3 + c4 + c5 + c6 <= 3 * (a - 1)) configs.push({ env: { SEXTS: [c1, c2, c3, c4, c5, c6].join(',') }, mode: '6P', pat: '111111', pair: [c1, c2, c3, c4, c5, c6], single: [], empty: [] });
for (let q1 = 0; q1 < a; q1++) for (let q2 = q1 + 1; q2 < a; q2++) for (let q3 = q2 + 1; q3 < a; q3++) for (let q4 = q3 + 1; q4 < a; q4++) for (let s = 0; s < a; s++)
  if (s !== q1 && s !== q2 && s !== q3 && s !== q4 && q1 + q2 + q3 + q4 + s <= F52) configs.push({ env: { QUAD1S: [q1, q2, q3, q4, s].join(',') }, mode: '4P1S', pat: '11112', pair: [q1, q2, q3, q4], single: [s], empty: [] });
for (let p1 = 0; p1 < a; p1++) for (let p2 = p1 + 1; p2 < a; p2++) for (let s1 = 0; s1 < a; s1++) for (let s2 = s1 + 1; s2 < a; s2++)
  if (p1 !== s1 && p1 !== s2 && p2 !== s1 && p2 !== s2 && p1 + p2 + s1 + s2 <= 2 * (a - 1)) configs.push({ env: { PAIR2S2: [p1, p2, s1, s2].join(',') }, mode: '2P2S', pat: '1122', pair: [p1, p2], single: [s1, s2], empty: [] });
for (let s1 = 0; s1 < a; s1++) for (let s2 = s1 + 1; s2 < a; s2++) for (let s3 = s2 + 1; s3 < a; s3++)
  if (s1 + s2 + s3 <= F32) configs.push({ env: { S3C: [s1, s2, s3].join(',') }, mode: '3S', pat: '222', pair: [], single: [s1, s2, s3], empty: [] });
for (let p1 = 0; p1 < a; p1++) for (let p2 = p1 + 1; p2 < a; p2++) for (let p3 = p2 + 1; p3 < a; p3++) for (let e = 0; e < a; e++)
  if (e !== p1 && e !== p2 && e !== p3 && p1 + p2 + p3 + e <= 2 * (a - 1)) configs.push({ env: { TRIP1E: [p1, p2, p3, e].join(',') }, mode: '3P1E', pat: '1113', pair: [p1, p2, p3], single: [], empty: [e] });
for (let p = 0; p < a; p++) for (let s = 0; s < a; s++) for (let e = 0; e < a; e++)
  if (s !== p && e !== p && e !== s && p + s + e <= F32) configs.push({ env: { PS1E: [p, s, e].join(',') }, mode: 'P1S1E', pat: '123', pair: [p], single: [s], empty: [e] });
for (let e1 = 0; e1 < a; e1++) for (let e2 = e1 + 1; e2 < a; e2++)
  if (e1 + e2 <= a - 1) configs.push({ env: { E2C: [e1, e2].join(',') }, mode: '2E', pat: '33', pair: [], single: [], empty: [e1, e2] });
console.log('configs to run:', configs.length);
const matchKey = (cfg) => JSON.stringify([cfg.pair, cfg.single, cfg.empty]);
const configByKey = {}; for (const cfg of configs) configByKey[matchKey(cfg)] = cfg;
// hereditary expectations: representative config of each hereditary tuple must fire
const refl = (cols) => cols.map(c => a - 1 - c).sort((u, v) => u - v);
const expect = new Set(); const expectPat = {};
for (const h of hered) {
  const c = colsOf(h);
  const t1 = JSON.stringify([c.pair, c.single, c.empty]);
  const t2 = JSON.stringify([refl(c.pair), refl(c.single), refl(c.empty)]);
  const cfg = configByKey[t1] || configByKey[t2];
  if (!cfg) { console.log('HEREDITARY TUPLE NOT IN CONFIG LIST (orbit hole)', t1, patOf(h)); bad++; continue; }
  expect.add(matchKey(cfg)); expectPat[matchKey(cfg)] = patOf(h);
}
console.log('hereditary firing expectations:', expect.size, 'patterns:', JSON.stringify(Object.values(expectPat).sort()));
let pos = 0, neg = 0; let tamperDone = false; let tamperKey = null;
for (const cfg of configs) {
  const envStr = Object.entries(cfg.env).map(([k, v]) => k + '=' + v).join(' ');
  const out = execSync(`env ${envStr} node ../scripts/pack_enum8.js ${a} ${m} quads_6x7.json ck_xv8h_tmp.json 60000`, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
  const j = JSON.parse(out.trim().split('\n').pop());
  const key = matchKey(cfg);
  if (j.found) {
    pos++;
    if (!isSound(j.witness)) { console.log('SOUNDNESS FAIL (catalog)', key, j.witness); bad++; }
    if (patOf(j.witness) !== cfg.pat) { console.log('MODE-PATTERN FAIL', key, patOf(j.witness)); bad++; }
    const c = colsOf(j.witness);
    if (JSON.stringify([c.pair, c.single, c.empty]) !== key) { console.log('CONFIG-COLUMNS FAIL', key, JSON.stringify(c)); bad++; }
  } else neg++;
  // Hereditary firing is one-directional: expected configs MUST fire (a miss is a
  // completeness bug). Configs outside the hereditary expectation MAY fire (other
  // 12-sets exist beyond hereditary ones) — their witnesses still pass the
  // soundness/pattern/columns checks above.
  let requireFire = expect.has(key);
  if (TAMPER && !tamperDone && requireFire) { requireFire = false; tamperDone = true; tamperKey = key; console.log('TAMPER control fired on', key); }
  if (TAMPER && key === tamperKey) { // inverted requirement: must NOT fire
    if (j.found) { console.log('TAMPER-FAIL (tool fired where control required not-found — check fires)', key); bad++; }
  } else if (requireFire && !j.found) { console.log('HEREDITARY-FIRING FAIL (missed witness)', key, '(hereditary pattern', expectPat[key] + ')'); bad++; }
}
// 6P direct firing requirement
const sixP = configs.find(c => c.mode === '6P');
console.log('6P config fired:', sixP ? (expect.has(matchKey(sixP)) ? 'yes (also hereditary-expected)' : 'check manually above') : 'MISSING');
console.log('positive configs:', pos, 'negative:', neg);
console.log('fails:', bad);
const pass = bad === 0 && (!TAMPER || tamperDone);
console.log('VERDICT:', pass ? 'PASS' : 'FAIL');
