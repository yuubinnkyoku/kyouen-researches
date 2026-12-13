// chain2.mjs — automated witness chain toward n=47.
// State: pool.json { pool: [{t, maxSat, origin}], nextN }.
// For each target n = nextN: scan k=3 neighborhoods of the top pool entries
// (max 6), then k=4 (max 3). First witness found advances the chain (all
// witnesses found in the current seed's scan are merged). Checkpoint after
// every seed scan. Stops at 47 or when both depths fail.
// Engine identical to swapfast.mjs (epoch-stamped incremental evaluation).
import { readFileSync, writeFileSync, renameSync, existsSync } from 'fs';
import { safe } from './core.mjs';

const OFF = 260, W = 520;
const stamp = new Int32Array(W);
let gEpoch = 0;
let A, kk, k4;
let Kp = [], Karr = [], KL = 0, needA = [], needK = [], nA = 0, nK = 0, Ebase = 0;

function stampTriples(arr, ep) {
  const L = arr.length;
  for (let a = 0; a < L - 2; a++) {
    const sa = arr[a];
    for (let b = a + 1; b < L - 1; b++) {
      const sab = sa + arr[b];
      for (let c = b + 1; c < L; c++) stamp[sab + arr[c] + OFF] = ep;
    }
  }
}
function tripleSumSet(t) {
  const s = new Set();
  for (let a = 0; a < 8; a++) for (let b = a + 1; b < 9; b++) for (let c = b + 1; c < 10; c++) s.add(t[a] + t[b] + t[c]);
  return s;
}
function coversN(t, n, S) {
  for (let p = -n; p <= n; p++) { if (t.includes(p)) continue; if (!S.has(-p)) return false; }
  return true;
}
function maxSatOf(t) {
  if (!safe(t)) return null;
  let n = Math.max(...t.map(Math.abs));
  const S = tripleSumSet(t);
  if (!coversN(t, n, S)) return null;
  while (coversN(t, n + 1, S)) n++;
  return n;
}

function evalCand() {
  const E = ++gEpoch;
  for (let ai = 0; ai < kk; ai++) {
    const a = A[ai];
    for (let pi = 0; pi < Kp.length; pi++) stamp[a + Kp[pi] + OFF] = E;
  }
  for (let ai = 0; ai < kk - 1; ai++) {
    for (let bi = ai + 1; bi < kk; bi++) {
      const s2 = A[ai] + A[bi];
      for (let ki = 0; ki < KL; ki++) stamp[s2 + Karr[ki] + OFF] = E;
    }
  }
  for (let ai = 0; ai < kk - 2; ai++) {
    for (let bi = ai + 1; bi < kk - 1; bi++) {
      const s2 = A[ai] + A[bi];
      for (let ci2 = bi + 1; ci2 < kk; ci2++) stamp[s2 + A[ci2] + OFF] = E;
    }
  }
  for (let i = 0; i < nA; i++) {
    const v = needA[i]; const p = -v;
    if (p === A[0] || p === A[1] || p === A[2] || (kk > 3 && p === A[3]) || (kk > 4 && p === A[4])) continue;
    if (stamp[v + OFF] !== E) return false;
  }
  for (let i = 0; i < nK; i++) {
    const v = needK[i]; const p = -v;
    if (p === A[0] || p === A[1] || p === A[2] || (kk > 3 && p === A[3]) || (kk > 4 && p === A[4])) continue;
    if (stamp[v + OFF] < Ebase) return false;
  }
  return true;
}

function combos(m, k) {
  const out = [];
  const c = Array.from({ length: k }, (_, i) => i);
  while (true) {
    out.push([...c]);
    let i = k - 1;
    while (i >= 0 && c[i] === m - k + i) i--;
    if (i < 0) break;
    c[i]++;
    for (let j = i + 1; j < k; j++) c[j] = c[j - 1] + 1;
  }
  return out;
}

// scan k-swap neighborhood of seed T on board(n); returns witnesses (dedup within scan)
function scanSeed(T, n, k) {
  kk = k; k4 = (k === 4); A = new Int32Array(k);
  const board = [];
  for (let p = -n; p <= n; p++) board.push(p);
  const B = 2 * n + 1;
  const found = [];
  const seenLocal = new Set();
  const seedCombos = combos(10, k);
  for (let ci = 0; ci < seedCombos.length; ci++) {
    const R = seedCombos[ci];
    Karr = T.filter((_, i) => !R.includes(i));
    if (!safe(Karr)) continue;
    Ebase = ++gEpoch;
    stampTriples(Karr, Ebase);
    const kHas = new Set(Karr);
    needA = []; needK = [];
    for (let i = 0; i < B; i++) {
      const p = board[i];
      if (kHas.has(p)) continue;
      const v = -p;
      if (stamp[v + OFF] === Ebase) needK.push(v); else needA.push(v);
    }
    nA = needA.length; nK = needK.length;
    const pool = board.filter(p => !kHas.has(p));
    const P = pool.length;
    Kp = [];
    for (let a = 0; a < Karr.length - 1; a++)
      for (let b = a + 1; b < Karr.length; b++) Kp.push(Karr[a] + Karr[b]);
    KL = Karr.length;
    const c = Array.from({ length: k }, (_, i) => i);
    while (true) {
      for (let i = 0; i < k; i++) A[i] = pool[c[i]];
      if (evalCand()) {
        const cand = [...Karr, ...A].sort((a, b) => a - b);
        if (safe(cand)) {
          const key = cand.join(',');
          if (!seenLocal.has(key)) { seenLocal.add(key); found.push(cand); }
        }
      }
      let i = k - 1;
      while (i >= 0 && c[i] === P - k + i) i--;
      if (i < 0) break;
      c[i]++;
      for (let j = i + 1; j < k; j++) c[j] = c[j - 1] + 1;
    }
  }
  return found;
}

// ---- main ----
const statePath = '../output/pool.json';
const logPath = '../output/chain2_log.jsonl';
let state;
if (existsSync(statePath)) {
  state = JSON.parse(readFileSync(statePath, 'utf8'));
} else {
  state = {
    pool: [
      { t: [-24,-15,-12,-4,-1,0,1,6,32,34], maxSat: 40, origin: 'n40k3:s1b' },
      { t: [-24,-12,-11,-6,-3,-1,0,1,32,40], maxSat: 41, origin: 'n41k4:W40' },
      { t: [-27,-20,-12,-6,-3,-1,0,1,37,41], maxSat: 42, origin: 'n42k4:W41' },
    ],
    nextN: 43,
  };
}
const keyOf = t => [...t].sort((a, b) => a - b).join(',');
const seen = new Set(state.pool.map(w => keyOf(w.t)));
function saveState() {
  const tmp = statePath + '.tmp';
  writeFileSync(tmp, JSON.stringify(state));
  renameSync(tmp, statePath);
}
function logLine(obj) {
  try { writeFileSync(logPath, JSON.stringify(obj) + '\n', { flag: 'a' }); } catch {}
  console.log(JSON.stringify(obj));
}

const t0 = Date.now();
for (let n = state.nextN; n <= 47; n++) {
  const ranked = [...state.pool].sort((a, b) => b.maxSat - a.maxSat);
  let allFound = [];
  const attempts = [
    { k: 3, maxSeeds: 6 },
    { k: 4, maxSeeds: 3 },
  ];
  let success = false;
  for (const att of attempts) {
    const seedsToScan = ranked.slice(0, att.maxSeeds);
    for (const sd of seedsToScan) {
      const found = scanSeed(sd.t, n, att.k);
      for (const f of found) {
        const key = keyOf(f);
        if (seen.has(key)) continue;
        seen.add(key);
        const ms = maxSatOf(f);
        const entry = { t: f, maxSat: ms, origin: `c${n}k${att.k}:${sd.maxSat}` };
        state.pool.push(entry);
        allFound.push(entry);
        logLine({ event: 'witness', target: n, k: att.k, fromMaxSat: sd.maxSat, maxSat: ms, t: f });
        success = true;
      }
      saveState();
    }
    if (success) break; // found with the cheaper depth; move to next n
  }
  if (!success) {
    logLine({ event: 'step-failed', target: n, wall: Date.now() - t0 });
    state.nextN = n;
    saveState();
    break;
  }
  logLine({ event: 'step-ok', target: n, found: allFound.length, best: Math.max(...allFound.map(x => x.maxSat)), wall: Date.now() - t0 });
  state.nextN = n + 1;
  saveState();
}
console.log('CHAIN2 DONE nextN=' + state.nextN + ' wall=' + ((Date.now() - t0) / 1000).toFixed(1) + 's');
