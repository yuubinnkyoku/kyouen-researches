// Adaptive cross-session chunk runner for span-mode maximal-safe-set decisions.
// Splits the search into prefix chunks (root, s1..s5); a chunk that times out is
// subdivided one level deeper (complete: every solution has exactly one prefix per level);
// a chunk that times out at max depth is retried with a doubled TLE (same session while
// budget remains, and again by later sessions - the progress file is the only persistence).
//
// Coverage semantics (the part that must be exactly right):
//   covered(c) = DONE record for c
//             OR DONE record for a strict prefix of c
//             OR (TIMEOUT record for c at depth < MAX_DEPTH AND all children covered)
//   children(c) = {c with next stone fixed to v} for v in lastFixed(c)+1 .. NP-1
//   (search.js enumerates exactly these candidates for that stone, so the child set is
//   a complete partition of c's remaining search space).
// A chunk with a TIMEOUT record at depth < MAX_DEPTH is never re-run: it is replaced by
// its children (re-running it would duplicate the children's work).
// NO verdict is claimed here: UNSAT requires every root covered with zero witnesses,
// re-verified by the operator against the progress file before any claim.
//
// Usage: node run_chunks.js N K PROGRESS_FILE [BUDGET_S] [BASE_TLE_S] [MAX_DEPTH]
//   BUDGET_S  soft wall-clock budget for this invocation (default 2400)
//   BASE_TLE  per-chunk TLE in seconds (default 60)
//   MAX_DEPTH max number of fixed stones beyond the root (default 5 => s1..s5)
// Progress file: JSONL, one record per chunk attempt:
//   {ts, root, s1..s5, tle, status: DONE|TIMEOUT, nodes, witnesses, seconds}
//   plus {ts, status: 'WITNESS', witness: [...]} if a maximal safe set is found.
const fs = require('fs');
const { makeSearcher } = require('./search.js');

const [, , argN, argK, PROG, argBudget, argBaseTle, argMaxDepth, argRoots] = process.argv;
const N = parseInt(argN), K = parseInt(argK);
const BUDGET_S = parseFloat(argBudget || '2400');
const BASE_TLE = parseFloat(argBaseTle || '60');
const MAX_DEPTH = parseInt(argMaxDepth || '5');
const ROOTSPEC = argRoots || 'all'; // e.g. '0-2', '3,5', 'all'
if (!(N > 0 && K > 0 && PROG)) { console.error('usage: node run_chunks.js N K PROGRESS [BUDGET_S] [BASE_TLE_S] [MAX_DEPTH] [ROOTS]'); process.exit(2); }

const searcher = makeSearcher(N, K, 'span');
const NP = N * N;
const ROOTS = (() => {
  const all = searcher.roots();
  if (ROOTSPEC === 'all') return all;
  const want = new Set();
  for (const part of ROOTSPEC.split(',')) {
    const m = part.match(/^(\d+)-(\d+)$/);
    if (m) { for (let v = parseInt(m[1]); v <= parseInt(m[2]); v++) want.add(v); }
    else want.add(parseInt(part));
  }
  return all.filter(r => want.has(r));
})();
const KEYS = ['s1', 's2', 's3', 's4', 's5'];

const keyOf = (c) => [c.root, c.s1 ?? null, c.s2 ?? null, c.s3 ?? null, c.s4 ?? null, c.s5 ?? null].join(',');
const fixedCount = (c) => KEYS.reduce((a, k) => a + (c[k] != null ? 1 : 0), 0);
const lastFixed = (c) => { const d = fixedCount(c); return d === 0 ? c.root : c[KEYS[d - 1]]; };
const childrenOf = (c) => {
  const d = fixedCount(c), last = lastFixed(c), out = [];
  for (let v = last + 1; v < NP; v++) { const cc = { ...c }; cc[KEYS[d]] = v; out.push(cc); }
  return out;
};

// ---- load progress ----
const doneKeys = new Set();          // keys with a DONE record
const timeoutKeys = new Set();        // keys with a TIMEOUT record (subdivided or pending)
const tleTried = new Map();          // key -> max TLE attempted
const recByKey = new Map();          // key -> last record (for pending restart)
let witness = null;
if (fs.existsSync(PROG)) {
  for (const line of fs.readFileSync(PROG, 'utf8').split('\n')) {
    if (!line.trim()) continue;
    let L; try { L = JSON.parse(line); } catch { continue; }
    if (L.status === 'DONE') doneKeys.add(keyOf(L));
    if (L.status === 'TIMEOUT') timeoutKeys.add(keyOf(L));
    if (L.status === 'WITNESS' && !witness) witness = L.witness;
    if (typeof L.tle === 'number' && typeof L.root === 'number') {
      const k = keyOf(L);
      tleTried.set(k, Math.max(tleTried.get(k) || 0, L.tle));
      recByKey.set(k, L);
    }
  }
}
// pending max-depth retries (this session + carried over from earlier sessions)
let pendingMax = new Set();
for (const [k, L] of recByKey) {
  if (L.status === 'TIMEOUT' && fixedCount(L) === MAX_DEPTH && !doneKeys.has(k)) pendingMax.add(k);
}
// covered(): see semantics above. Memoized.
const covMemo = new Map();
function covered(c) {
  const k = keyOf(c);
  if (doneKeys.has(k)) return true;
  if (covMemo.has(k)) return covMemo.get(k);
  let r = false;
  for (const d of doneKeys) { if (k !== d && k.startsWith(d + ',')) { r = true; break; } }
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

// ---- main loop ----
let queue = ROOTS.map(r => ({ root: r, s1: null, s2: null, s3: null, s4: null, s5: null }));
const t0 = Date.now();
let nDone = 0, nTimeout = 0, nSkip = 0, nSub = 0, totalNodes = 0;
const append = (rec) => fs.appendFileSync(PROG, JSON.stringify(rec) + '\n');

if (witness) {
  console.log('WITNESS-ALREADY-RECORDED ' + JSON.stringify(witness));
  process.exit(0);
}
while (queue.length || pendingMax.size) {
  if (!queue.length) {
    queue = [...pendingMax].map(k => recByKey.get(k)).filter(c => c && !covered(c));
    pendingMax.clear();
    if (!queue.length) break;
  }
  if ((Date.now() - t0) / 1000 > BUDGET_S) { console.log('BUDGET_EXIT'); break; }
  const c = queue.shift();
  const k = keyOf(c);
  if (covered(c)) { nSkip++; continue; }
  if (timeoutKeys.has(k) && fixedCount(c) < MAX_DEPTH) {
    // already subdivided in an earlier attempt: replace by children, never re-run
    nSub++;
    queue = childrenOf(c).concat(queue);
    continue;
  }
  const tle = Math.max(BASE_TLE, 2 * (tleTried.get(k) || 0));
  const res = searcher.runChunk(c, tle);
  totalNodes += res.nodes;
  append({ ts: new Date().toISOString(), ...c, tle, status: res.status, nodes: res.nodes, witnesses: res.witnesses.length, seconds: +(res.seconds.toFixed(1)) });
  tleTried.set(k, tle);
  recByKey.set(k, c);
  if (res.witnesses.length > 0) {
    witness = res.witnesses[0];
    append({ ts: new Date().toISOString(), status: 'WITNESS', witness });
    console.log('WITNESS ' + JSON.stringify(witness));
    break;
  }
  if (res.status === 'DONE') { nDone++; doneKeys.add(k); covMemo.clear(); continue; }
  nTimeout++; timeoutKeys.add(k); covMemo.clear();
  if (fixedCount(c) < MAX_DEPTH) {
    nSub++;
    queue = childrenOf(c).concat(queue); // depth-first: finish this subtree area first
  } else {
    pendingMax.add(k); // retry later with doubled TLE (this session if budget allows)
  }
}
// ---- summary ----
const rootsDone = ROOTS.filter(r => covered({ root: r, s1: null, s2: null, s3: null, s4: null, s5: null })).length;
console.log(`CHUNK-RUN n=${N} k=${K} done=${nDone} timeout=${nTimeout} subdivided=${nSub} skipped=${nSkip} nodes=${totalNodes} rootsDone=${rootsDone}/${ROOTS.length} witness=${witness ? 'YES' : 'no'} elapsed=${((Date.now()-t0)/1000).toFixed(1)}s`);
if (rootsDone === ROOTS.length && !witness) console.log(`ALL-ROOTS-DONE n=${N} k=${K} -> exhaustive UNSAT pending operator re-verification (all roots covered, zero witnesses)`);
