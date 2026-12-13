// chain3.mjs — all-seed witness chain (extends chain2: the 43 step-failed in
// chain2 scanned only the 3 in-pool witnesses W40/W41/W42 at k<=4).
// Seed set = ALL known witnesses (15 published + 2 greedy + pool entries).
// Attempts per target n: k=3 (all seeds) -> k=4 (all seeds) -> k=5 (top 3 by
// maxSat). Per-seed progress logging (unlike chain2). Checkpoint per seed.
// Stops at 47 or when all depths fail.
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
const logPath = '../output/chain3_log.jsonl';
const seedsFile = JSON.parse(readFileSync('./seeds.json', 'utf8'));
const baseSeeds = [...seedsFile.published_witnesses, ...seedsFile.greedy_witnesses]
  .map(w => ({ tag: w.tag, t: w.t, maxSat: w.maxSat_pub }));
let state = JSON.parse(readFileSync(statePath, 'utf8'));
const keyOf = t => [...t].sort((a, b) => a - b).join(',');
const seen = new Set(baseSeeds.map(w => keyOf(w.t)).concat(state.pool.map(w => keyOf(w.t))));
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
  // full seed list: all known witnesses + pool entries, best-first
  const seedList = [...baseSeeds.map(s => ({ tag: s.tag, t: s.t, maxSat: s.maxSat }))];
  for (const p of state.pool) {
    if (!seedList.some(s => keyOf(s.t) === keyOf(p.t))) seedList.push({ tag: 'pool:' + p.origin, t: p.t, maxSat: p.maxSat });
  }
  seedList.sort((a, b) => (b.maxSat || 0) - (a.maxSat || 0));
  const attempts = [
    { k: 3, seeds: seedList },
    { k: 4, seeds: seedList },
    { k: 5, seeds: seedList.slice(0, 3) },
  ];
  let success = false;
  let allFound = [];
  for (const att of attempts) {
    logLine({ event: 'phase-start', target: n, k: att.k, nSeeds: att.seeds.length });
    for (const sd of att.seeds) {
      const ts = Date.now();
      const found = scanSeed(sd.t, n, att.k);
      for (const f of found) {
        const key = keyOf(f);
        if (seen.has(key)) continue;
        seen.add(key);
        const ms = maxSatOf(f);
        const entry = { t: f, maxSat: ms, origin: `c${n}k${att.k}:${sd.tag}` };
        state.pool.push(entry);
        allFound.push(entry);
        logLine({ event: 'witness', target: n, k: att.k, fromTag: sd.tag, maxSat: ms, t: f });
        success = true;
      }
      saveState();
      logLine({ event: 'scan', target: n, k: att.k, seed: sd.tag, found: found.length, ms: Date.now() - ts });
    }
    if (success) break;
  }
  if (!success) {
    logLine({ event: 'step-failed', target: n, wall: Date.now() - t0 });
    state.nextN = n;
    saveState();
    break;
  }
  logLine({ event: 'step-ok', target: n, found: allFound.length, wall: Date.now() - t0 });
  state.nextN = n + 1;
  saveState();
}
console.log('CHAIN3 DONE nextN=' + state.nextN + ' wall=' + ((Date.now() - t0) / 1000).toFixed(1) + 's');
