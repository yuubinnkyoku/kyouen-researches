// chain.mjs — iterative 3-swap chain from the n=40 witness toward n=47.
// For each target n, scans the k=3 swap neighborhood (Hamming <= 3) of the
// top pool witnesses (ranked by maxSat, deduped). On success merges all found
// witnesses into the pool and advances. Falls back to k=4 from the best
// seeds when the 3-swap neighborhood is exhausted. State is checkpointed
// after every seed scan (container-reset safe).
import { readFileSync, writeFileSync, renameSync, existsSync } from 'fs';
import { safe } from './core.mjs';

const OFF = 260, W = 520;
const stamp = new Int32Array(W);
let gEpoch = 0;
const k = 3, k4 = false;
const A = new Int32Array(3);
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
  const L = t.length;
  for (let a = 0; a < L - 2; a++)
    for (let b = a + 1; b < L - 1; b++)
      for (let c = b + 1; c < L; c++) s.add(t[a] + t[b] + t[c]);
  return s;
}
function coversN(t, n, S) {
  for (let p = -n; p <= n; p++) {
    if (t.includes(p)) continue;
    if (!S.has(-p)) return false;
  }
  return true;
}
function maxSatOf(t) {
  if (!safe(t)) return null;
  let n = Math.max(...t.map(Math.abs));
  let S = tripleSumSet(t);
  if (!coversN(t, n, S)) return null;
  while (coversN(t, n + 1, S)) n++;
  return n;
}

function evalCand() {
  const E = ++gEpoch;
  for (let ai = 0; ai < 3; ai++) {
    const a = A[ai];
    for (let pi = 0; pi < Kp.length; pi++) stamp[a + Kp[pi] + OFF] = E;
  }
  for (let ai = 0; ai < 2; ai++) {
    for (let bi = ai + 1; bi < 3; bi++) {
      const s2 = A[ai] + A[bi];
      for (let ki = 0; ki < KL; ki++) stamp[s2 + Karr[ki] + OFF] = E;
    }
  }
  {
    const s2 = A[0] + A[1];
    stamp[s2 + A[2] + OFF] = E;
  }
  for (let i = 0; i < nA; i++) {
    const v = needA[i];
    const p = -v;
    if (p === A[0] || p === A[1] || p === A[2]) continue;
    if (stamp[v + OFF] !== E) return false;
  }
  for (let i = 0; i < nK; i++) {
    const v = needK[i];
    const p = -v;
    if (p === A[0] || p === A[1] || p === A[2]) continue;
    if (stamp[v + OFF] < Ebase) return false;
  }
  return true;
}

function combos(m, kk) {
  const out = [];
  const c = Array.from({ length: kk }, (_, i) => i);
  while (true) {
    out.push([...c]);
    let i = kk - 1;
    while (i >= 0 && c[i] === m - kk + i) i--;
    if (i < 0) break;
    c[i]++;
    for (let j = i + 1; j < kk; j++) c[j] = c[j - 1] + 1;
  }
  return out;
}

// scan 3-swap neighborhood of seed T on board(n); returns witnesses
function scanSeed(T, n) {
  const board = [];
  for (let p = -n; p <= n; p++) board.push(p);
  const B = 2 * n + 1;
  const found = [];
  const seedCombos = combos(10, 3);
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
    const c = [0, 1, 2];
    while (true) {
      for (let i = 0; i < 3; i++) A[i] = pool[c[i]];
      if (evalCand()) {
        const cand = [...Karr, ...A].sort((a, b) => a - b);
        if (safe(cand)) found.push(cand);
      }
      let i = 2;
      while (i >= 0 && c[i] === P - 3 + i) i--;
      if (i < 0) break;
      c[i]++;
      for (let j = i + 1; j < 3; j++) c[j] = c[j - 1] + 1;
    }
  }
  return found;
}

// ---- state ----
const statePath = '../output/chain_state.json';
const logPath = '../output/chain_log.jsonl';
let state;
if (existsSync(statePath)) {
  state = JSON.parse(readFileSync(statePath, 'utf8'));
} else {
  const seedsAll = JSON.parse(readFileSync('./seeds.json', 'utf8'));
  const base = [
    ...seedsAll.published_witnesses.map(w => ({ t: w.t, maxSat: w.maxSat_pub, origin: 'pub:' + w.tag })),
    ...seedsAll.greedy_witnesses.map(w => ({ t: w.t, maxSat: maxSatOf(w.t), origin: 'greedy:' + w.tag })),
  ];
  // the n=40 witness from the k=3 sweep
  base.push({ t: [-24,-15,-12,-4,-1,0,1,6,32,34], maxSat: 40, origin: 'n40k3:s1b' });
  state = { pool: base, targetN: 41, results: {} };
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
outer:
for (let n = state.targetN; n <= 47; n++) {
  const board = [];
  for (let p = -n; p <= n; p++) board.push(p);
  // seeds: top 30 by maxSat
  const poolSorted = [...state.pool].sort((a, b) => b.maxSat - a.maxSat);
  const seedsToScan = poolSorted.slice(0, 30);
  let allFound = [];
  let scannedSeeds = 0;
  for (const sd of seedsToScan) {
    const found = scanSeed(sd.t, n);
    scannedSeeds++;
    for (const f of found) {
      const key = keyOf(f);
      if (seen.has(key)) continue;
      seen.add(key);
      const ms = maxSatOf(f);
      const entry = { t: f, maxSat: ms, origin: `chain${n}:` + (sd.origin || 'x') };
      allFound.push(entry);
      state.pool.push(entry);
      logLine({ event: 'witness', target: n, from: sd.origin, maxSat: ms, t: f });
    }
    saveState();
  }
  state.results[n] = { nSeeds: scannedSeeds, found: allFound.length };
  if (allFound.length === 0) {
    logLine({ event: 'step-failed-3swap', target: n, seedsScanned: scannedSeeds, wall: Date.now() - t0 });
    state.targetN = n; // stays; next run could try k=4
    saveState();
    break outer;
  }
  logLine({ event: 'step-ok', target: n, seedsScanned: scannedSeeds, found: allFound.length, best: Math.max(...allFound.map(x => x.maxSat)), wall: Date.now() - t0 });
  state.targetN = n + 1;
  saveState();
}
console.log('CHAIN DONE targetN=' + state.targetN + ' wall=' + ((Date.now() - t0) / 1000).toFixed(1) + 's');
