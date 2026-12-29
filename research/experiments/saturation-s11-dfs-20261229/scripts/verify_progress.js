// Independent verifier for chunked-grind progress files (run_chunks.js output).
// NOT a re-implementation of the runner: coverage is recomputed from the records with
// independently written logic, records are validated for structural consistency, and
// (optionally) a sample of the cheapest DONE chunks is re-executed with the searcher to
// confirm the recorded node counts are faithful deterministic outputs.
//
// No verdict is claimed by this tool alone. It reports:
//   - record validity (fields, prefix monotonicity, root membership, depth bounds)
//   - semantic anomalies (witnesses without WITNESS record, re-run of a subdivided
//     TIMEOUT chunk, records run despite a DONE strict ancestor - the latter two are
//     harmless for correctness but are flagged)
//   - per-root coverage status under the documented semantics:
//       covered(c) = DONE(c) OR DONE(strict prefix of c)
//                 OR (TIMEOUT(c) at depth < MAX_DEPTH AND all children covered)
//     children(c) = { c with next stone = v } for v in lastFixed(c)+1 .. NP-1
//     (span mode only: the searcher enumerates stone m in last+1..NP-1, so the child
//      set is a complete partition of the chunk's remaining space)
//   - WITNESS records are independently rechecked against curves_N.json (no 4-stone
//     curve; every other point lies on a 3-stone curve => maximality)
//
// Usage:
//   node verify_progress.js N K MODE MAX_DEPTH PROG.jsonl [PROG2.jsonl ...] [--sample CHEAPEST_N]
// Example:
//   node verify_progress.js 11 8 span 5 output/progress-11-8-span-r012.jsonl output/progress-11-8-span-r345.jsonl --sample 3
//
// Output verdict lines:
//   VERIFIED-ALL-ROOTS-COVERED  (zero witnesses; UNSAT evidence complete pending
//       searcher correctness, which is anchored separately by the calibration ladder)
//   VERIFIED-PARTIAL  (frontier remains)
//   WITNESS-RECHECK-OK / WITNESS-RECHECK-FAILED
//   SAMPLE-RECHECK-OK / SAMPLE-RECHECK-FAILED (with per-chunk node match details)

'use strict';
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const sampleIdx = args.indexOf('--sample');
let SAMPLE = 0;
if (sampleIdx >= 0) { SAMPLE = parseInt(args[sampleIdx + 1] || '0'); args.splice(sampleIdx, 2); }
const [argN, argK, argMODE, argMaxDepth, ...progFiles] = args;
const N = parseInt(argN), K = parseInt(argK), MODE = argMODE || 'span', MAX_DEPTH = parseInt(argMaxDepth || '5');
if (!(N > 0 && K > 0 && progFiles.length)) {
  console.error('usage: node verify_progress.js N K MODE MAX_DEPTH PROG.jsonl [PROG2...] [--sample CHEAPEST_N]');
  process.exit(2);
}
if (MODE !== 'span') { console.error('verify_progress: only span mode is supported (childrenOf partition argument is span-specific)'); process.exit(2); }
const NP = N * N;
const KEYS = ['s1', 's2', 's3', 's4', 's5'];

// Independent root set (span): first stone in row 0, x <= floor((n-1)/2).
const ROOTS = [];
for (let x = 0; x <= Math.floor((N - 1) / 2); x++) ROOTS.push(x);

// A chunk is canonicalized as [root, s1..s5] with null for unset stones.
// keyOf uses Array.join (null -> ''), exactly like run_chunks.js, so keys are compatible.
const keyOf = (c) => [c.root, c.s1 ?? null, c.s2 ?? null, c.s3 ?? null, c.s4 ?? null, c.s5 ?? null].join(',');
const parseKey = (k) => k.split(',').map(p => (p === '' || p === 'null') ? null : parseInt(p));
const fromArr = (a) => ({ root: a[0], s1: a[1] ?? null, s2: a[2] ?? null, s3: a[3] ?? null, s4: a[4] ?? null, s5: a[5] ?? null });
const fixedCount = (c) => KEYS.reduce((a, k) => a + (c[k] != null ? 1 : 0), 0);
const lastFixed = (c) => { const d = fixedCount(c); return d === 0 ? c.root : c[KEYS[d - 1]]; };
function childrenOf(c) {
  const d = fixedCount(c), last = lastFixed(c), out = [];
  for (let v = last + 1; v < NP; v++) { const cc = { root: c.root, s1: c.s1 ?? null, s2: c.s2 ?? null, s3: c.s3 ?? null, s4: c.s4 ?? null, s5: c.s5 ?? null }; cc[KEYS[d]] = v; out.push(cc); }
  return out;
}
// strict prefixes of chunk c (as keys): [root], [root,s1], ..., up to depth-1 fixed stones
function strictPrefixKeys(c) {
  const arr = [c.root, c.s1 ?? null, c.s2 ?? null, c.s3 ?? null, c.s4 ?? null, c.s5 ?? null];
  const d = fixedCount(c), out = [];
  for (let j = 0; j < d; j++) out.push(arr.slice(0, j + 1).concat(new Array(5 - j).fill(null)).join(','));
  return out;
}

// ---- parse + validate ----
const doneKeys = new Set();
const timeoutKeys = new Set();         // keys with >=1 TIMEOUT record
const doneRec = new Map();             // key -> record (first DONE)
const attempts = new Map();            // key -> [{tle, status, ts, file, line, witnesses}]
const witnesses = [];                  // all WITNESS records
const anomalies = [];
let nRec = 0, nBad = 0;
const rootSet = new Set(ROOTS);

for (const f of progFiles) {
  const text = fs.readFileSync(f, 'utf8');
  const lines = text.split('\n');
  for (let li = 0; li < lines.length; li++) {
    const line = lines[li];
    if (!line.trim()) continue;
    nRec++;
    let L; try { L = JSON.parse(line); } catch (e) { nBad++; anomalies.push(`UNPARSEABLE ${f}:${li + 1}`); continue; }
    if (L.status === 'WITNESS') { witnesses.push({ rec: L, file: f, line: li + 1 }); continue; }
    // structural validation
    const problems = [];
    if (L.status !== 'DONE' && L.status !== 'TIMEOUT') problems.push('bad status ' + L.status);
    if (!Number.isInteger(L.root) || !rootSet.has(L.root)) problems.push('root ' + L.root + ' not in span root set');
    let prev = L.root, depth = 0, gap = false;
    for (let ki = 0; ki < KEYS.length; ki++) {
      const k = KEYS[ki];
      const v = L[k] ?? null;
      if (v === null) continue;
      if (!Number.isInteger(v) || v < 0 || v >= NP) problems.push(k + '=' + v + ' out of range');
      else if (v <= prev) problems.push(k + '=' + v + ' not > prev ' + prev);
      else if (ki !== depth) gap = true;
      prev = v; depth++;
    }
    if (gap) problems.push('prefix gap (s* set with earlier s* null)');
    if (depth > MAX_DEPTH) problems.push('depth ' + depth + ' > MAX_DEPTH ' + MAX_DEPTH);
    if (typeof L.nodes !== 'number' || L.nodes < 0) problems.push('bad nodes');
    if (typeof L.witnesses !== 'number' || L.witnesses < 0) problems.push('bad witnesses count');
    if (problems.length) { nBad++; anomalies.push(`INVALID ${f}:${li + 1} key=${keyOf(L)}: ${problems.join('; ')}`); continue; }
    const k = keyOf(L);
    if (!attempts.has(k)) attempts.set(k, []);
    attempts.get(k).push({ tle: L.tle, status: L.status, ts: L.ts, file: f, line: li + 1, witnesses: L.witnesses });
    if (L.status === 'DONE') { doneKeys.add(k); if (!doneRec.has(k)) doneRec.set(k, L); }
    if (L.status === 'TIMEOUT') timeoutKeys.add(k);
  }
}

// witness-count consistency: any record with witnesses>0 must be backed by a WITNESS record
const hasWitnessRecord = witnesses.length > 0;
for (const [k, atts] of attempts) {
  if (atts.some(a => a.witnesses > 0) && !hasWitnessRecord) anomalies.push(`WITNESS-COUNT-WITHOUT-WITNESS-RECORD key=${k}`);
}
// re-run anomaly: a TIMEOUT at depth < MAX_DEPTH must never be attempted again afterwards
for (const [k, atts] of attempts) {
  if (atts.length < 2) continue;
  const c = fromArr(parseKey(k));
  const d = fixedCount(c);
  let sawSubTimeout = false;
  for (const a of atts) {
    if (sawSubTimeout) anomalies.push(`RE-RUN-AFTER-SUBDIVIDED-TIMEOUT key=${k} (${a.file}:${a.line}) [harmless for correctness, wastes work]`);
    if (a.status === 'TIMEOUT' && d < MAX_DEPTH) sawSubTimeout = true;
  }
}
// records run despite a DONE strict ancestor: wasted but harmless
for (const k of attempts.keys()) {
  if (doneKeys.has(k)) continue;
  const c = fromArr(parseKey(k));
  for (const pk of strictPrefixKeys(c)) {
    if (doneKeys.has(pk)) { anomalies.push(`RECORD-DESPITE-DONE-ANCESTOR key=${k} ancestor=${pk} [harmless, wasted work]`); break; }
  }
}

// ---- independent coverage computation ----
const covMemo = new Map();
function covered(c) {
  const k = keyOf(c);
  if (doneKeys.has(k)) return true;
  if (covMemo.has(k)) return covMemo.get(k);
  let r = false;
  for (const pk of strictPrefixKeys(c)) { if (doneKeys.has(pk)) { r = true; break; } }
  if (!r && timeoutKeys.has(k)) {
    const d = fixedCount(c);
    if (d < MAX_DEPTH) {
      r = true;
      for (const cc of childrenOf(c)) { if (!covered(cc)) { r = false; break; } }
    }
  }
  covMemo.set(k, r);
  return r;
}

// ---- per-root report + frontier ----
let totalDoneNodes = 0, nDoneChunks = 0;
for (const [, rec] of doneRec) { totalDoneNodes += rec.nodes; nDoneChunks++; }
const nTimeoutChunks = timeoutKeys.size;
const perRoot = [];
const frontier = [];
for (const r of ROOTS) {
  const c0 = { root: r, s1: null, s2: null, s3: null, s4: null, s5: null };
  const cov = covered(c0);
  let fr = 0;
  for (const k of timeoutKeys) {
    const arr = parseKey(k);
    if (arr[0] !== r) continue;
    const cc = fromArr(arr);
    if (!covered(cc)) { fr++; if (frontier.length < 50) frontier.push(k); }
  }
  perRoot.push({ root: r, covered: cov, frontier: fr });
}

// ---- independent witness recheck (only if any WITNESS record exists) ----
let witnessVerdict = 'none';
if (witnesses.length > 0) {
  const data = JSON.parse(fs.readFileSync(path.join(__dirname, '..', `curves_${N}.json`), 'utf8'));
  const curves = data.curves.map(c => c.pts);
  const S = witnesses[0].rec.witness;
  const inS = new Set(S);
  let bad = null;
  if (S.length !== K) bad = `witness length ${S.length} != k ${K}`;
  for (let ci = 0; ci < curves.length && !bad; ci++) {
    let c = 0; for (const p of curves[ci]) if (inS.has(p)) c++;
    if (c >= 4) bad = `unsafe curve ${ci} has ${c} stones`;
  }
  for (let p = 0; p < NP && !bad; p++) {
    if (inS.has(p)) continue;
    let cov = false;
    for (let ci = 0; ci < curves.length && !cov; ci++) {
      const pts = curves[ci];
      if (!pts.includes(p)) continue;
      let c = 0; for (const q of pts) if (inS.has(q)) c++;
      if (c >= 3) cov = true;
    }
    if (!cov) bad = `point ${p} uncovered (not maximal)`;
  }
  witnessVerdict = bad ? ('FAILED: ' + bad) : 'OK';
}

// ---- optional sample recheck: re-run the CHEAPEST_N cheapest DONE chunks ----
let sampleVerdict = 'not-requested';
const sampleDetails = [];
if (SAMPLE > 0) {
  const { makeSearcher } = require('./search.js');
  const sorted = [...doneRec.entries()].sort((a, b) => a[1].nodes - b[1].nodes).slice(0, SAMPLE);
  let allOk = true;
  for (const [k, rec] of sorted) {
    const filters = fromArr(parseKey(k));
    const searcher = makeSearcher(N, K, MODE);
    const res = searcher.runChunk(filters, 0); // no TLE: DONE chunks complete deterministically
    const ok = res.status === 'DONE' && res.nodes === rec.nodes && res.witnesses.length === rec.witnesses;
    if (!ok) allOk = false;
    sampleDetails.push({ key: k, recNodes: rec.nodes, recWitnesses: rec.witnesses, rerunNodes: res.nodes, rerunWitnesses: res.witnesses.length, rerunStatus: res.status, ok });
  }
  sampleVerdict = allOk ? 'OK' : 'FAILED';
}

// ---- report ----
console.log(`VERIFY-PROGRESS n=${N} k=${K} mode=${MODE} maxDepth=${MAX_DEPTH}`);
console.log(`files=${progFiles.length} records=${nRec} badRecords=${nBad} doneChunks=${nDoneChunks} timeoutChunks=${nTimeoutChunks} doneNodes=${totalDoneNodes} witnesses=${witnesses.length}`);
for (const pr of perRoot) console.log(`root ${pr.root}: covered=${pr.covered ? 'YES' : 'NO '} frontierTimeoutChunks=${pr.frontier}`);
if (frontier.length) console.log(`frontier (up to 50): ${frontier.join(' | ')}`);
if (anomalies.length) { console.log(`anomalies=${anomalies.length}`); for (const a of anomalies.slice(0, 30)) console.log('  ANOMALY ' + a); }
else console.log('anomalies=0');
console.log(`witness-recheck=${witnessVerdict}`);
console.log(`sample-recheck=${sampleVerdict}` + (sampleDetails.length ? ' ' + sampleDetails.map(d => `${d.key}:${d.ok ? 'MATCH' : 'MISMATCH'}(${d.recNodes}->${d.rerunNodes})`).join(' ') : ''));
const allCov = perRoot.every(pr => pr.covered);
if (witnesses.length > 0) {
  console.log(`VERDICT: WITNESS PRESENT (${witnesses.length} record(s)) - SAT candidate; recheck=${witnessVerdict}`);
} else if (allCov && nBad === 0) {
  console.log(`VERDICT: VERIFIED-ALL-ROOTS-COVERED zero witnesses, records valid - UNSAT evidence complete (pending searcher correctness; anchored by the calibration ladder; sample-recheck=${sampleVerdict})`);
} else {
  console.log(`VERDICT: VERIFIED-PARTIAL rootsCovered=${perRoot.filter(p => p.covered).length}/${ROOTS.length} badRecords=${nBad} - no claim possible yet`);
}
