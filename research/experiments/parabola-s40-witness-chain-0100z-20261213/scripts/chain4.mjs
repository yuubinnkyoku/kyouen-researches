// chain4.mjs — k=5 specialist for target 43 (launched after chain3's k<=4
// all-seed sweep failed). Per-combo checkpointing (each combo ~27M cands
// ~7s), resumable mid-seed after container resets.
// State: ../output/chain4_state.json { target, seeds: [tags], si, ci } and
// pool.json (witnesses). Logs per combo to ../output/chain4_log.jsonl.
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

// scan seed T at target n with k=5, resuming at startCombo; per-combo ckpt
function scanSeedK5(T, n, startCombo, onComboDone) {
  kk = 5; k4 = false; A = new Int32Array(5);
  const board = [];
  for (let p = -n; p <= n; p++) board.push(p);
  const B = 2 * n + 1;
  const found = [];
  const seenLocal = new Set();
  const seedCombos = combos(10, 5);
  for (let ci = startCombo; ci < seedCombos.length; ci++) {
    const R = seedCombos[ci];
    Karr = T.filter((_, i) => !R.includes(i));
    if (!safe(Karr)) { onComboDone(ci, 0, true); continue; }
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
    const c = Array.from({ length: 5 }, (_, i) => i);
    let cnt = 0;
    while (true) {
      for (let i = 0; i < 5; i++) A[i] = pool[c[i]];
      if (evalCand()) {
        const cand = [...Karr, ...A].sort((a, b) => a - b);
        if (safe(cand)) {
          const key = cand.join(',');
          if (!seenLocal.has(key)) { seenLocal.add(key); found.push(cand); }
        }
      }
      cnt++;
      let i = 4;
      while (i >= 0 && c[i] === P - 5 + i) i--;
      if (i < 0) break;
      c[i]++;
      for (let j = i + 1; j < 5; j++) c[j] = c[j - 1] + 1;
    }
    onComboDone(ci, cnt, false);
  }
  return found;
}

// ---- main ----
const statePath = '../output/chain4_state.json';
const poolPath = '../output/pool.json';
const logPath = '../output/chain4_log.jsonl';
const seedsFile = JSON.parse(readFileSync('./seeds.json', 'utf8'));
const baseSeeds = [...seedsFile.published_witnesses, ...seedsFile.greedy_witnesses]
  .map(w => ({ tag: w.tag, t: w.t, maxSat: w.maxSat_pub }));
const pool = JSON.parse(readFileSync(poolPath, 'utf8'));
// k=5 seed order: pool witnesses first (maxSat desc), then published seeds
const seedList = [];
for (const p of pool.pool) seedList.push({ tag: 'pool:' + p.origin, t: p.t, maxSat: p.maxSat });
for (const s of baseSeeds) if (!seedList.some(x => x.t.join(',') === s.t.join(','))) seedList.push(s);
seedList.sort((a, b) => (b.maxSat || 0) - (a.maxSat || 0));
const TARGET = 43;
const K = 5;
let st = { target: TARGET, k: K, si: 0, ci: 0 };
if (existsSync(statePath)) {
  const prev = JSON.parse(readFileSync(statePath, 'utf8'));
  if (prev.target === TARGET && prev.k === K) st = prev;
}
const keyOf = t => [...t].sort((a, b) => a - b).join(',');
const seen = new Set(seedList.map(s => keyOf(s.t)));
function logLine(obj) {
  try { writeFileSync(logPath, JSON.stringify(obj) + '\n', { flag: 'a' }); } catch {}
  console.log(JSON.stringify(obj));
}
function saveCkpt(si, ci) {
  st.si = si; st.ci = ci;
  const tmp = statePath + '.tmp';
  writeFileSync(tmp, JSON.stringify(st));
  renameSync(tmp, statePath);
}
logLine({ event: 'start', target: TARGET, k: K, nSeeds: seedList.length, resume: st });

for (let si = st.si; si < seedList.length; si++) {
  const sd = seedList[si];
  const startCombo = (si === st.si) ? st.ci : 0;
  const t0 = Date.now();
  const found = scanSeedK5(sd.t, TARGET, startCombo, (ci, cnt, skipped) => {
    saveCkpt(si, ci + 1);
    if (ci % 10 === 0 || ci === 251)
      logLine({ event: 'combo', seed: sd.tag, si, ci, cnt, ms: Date.now() - t0 });
  });
  for (const f of found) {
    const key = keyOf(f);
    if (seen.has(key)) continue;
    seen.add(key);
    const ms = maxSatOf(f);
    pool.pool.push({ t: f, maxSat: ms, origin: `c${TARGET}k5:${sd.tag}` });
    // persist witness to pool.json atomically (survives container resets)
    const pt = poolPath + '.tmp';
    writeFileSync(pt, JSON.stringify(pool));
    renameSync(pt, poolPath);
    logLine({ event: 'witness', target: TARGET, k: K, fromTag: sd.tag, maxSat: ms, t: f });
  }
  saveCkpt(si + 1, 0);
  logLine({ event: 'seed-done', seed: sd.tag, si, found: found.length, ms: Date.now() - t0 });
}
logLine({ event: 'k5-sweep-done', target: TARGET });
