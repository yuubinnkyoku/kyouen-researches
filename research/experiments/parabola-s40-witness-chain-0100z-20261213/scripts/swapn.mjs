// swapn.mjs — exhaustive k-swap enumeration (Hamming distance <= k) for
// 10-point saturated witnesses on the parabola zero-sum board n.
// Candidate T' = (seed \ R) ∪ A, |R| = k removals, |A| = k additions from
// board(n) \ kept. A may include removed elements, so smaller swaps are
// covered (same convention as the published swap3_chain.mjs).
//
// Fast evaluation: per removal-combo R, kept K is fixed and must itself be
// safe (else skip). K triple sums are stamped once at epoch E_base; per
// candidate only A-involving triple sums are stamped at a fresh epoch.
// needed values not covered by K are scanned first (must have an
// A-involving triple), then K-covered ones (>= E_base). Full safe() runs
// only on coverage survivors. Checkpoint (seedIdx, comboIdx) atomic.
//
// Usage: node swapn.mjs <seeds.json> <n> <k> <tag> [onlyTags,comma]
import { readFileSync, writeFileSync, renameSync, existsSync } from 'fs';
import { safe } from './core.mjs';

const OFF = 260;
const W = 520; // triple sums of 10-sets lie in [-192,192]

const [, , seedsPath, N, K, tagArg, onlyArg] = process.argv;
const n = parseInt(N, 10);
const k = parseInt(K, 10);
const tag = tagArg || `n${n}k${k}`;
const only = onlyArg ? new Set(onlyArg.split(',')) : null;

const seedsAll = JSON.parse(readFileSync(seedsPath, 'utf8'));
const seeds = [
  ...seedsAll.published_witnesses.map(w => ({ tag: w.tag, t: w.t })),
  ...seedsAll.greedy_witnesses.map(w => ({ tag: w.tag, t: w.t })),
].filter(s => !only || only.has(s.tag));

const board = [];
for (let p = -n; p <= n; p++) board.push(p);
const B = 2 * n + 1;

const stamp = new Int32Array(W);
let gEpoch = 0;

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

let ckpt = { seedIdx: 0, comboIdx: 0, scanned: 0 };
const ckptPath = `../output/ckpt_${tag}.json`;
const outPath = `../output/found_${tag}.jsonl`;
if (existsSync(ckptPath)) {
  try { ckpt = JSON.parse(readFileSync(ckptPath, 'utf8')); console.log('resumed', JSON.stringify(ckpt)); } catch {}
}
let lastCkpt = Date.now();
function saveCkpt(force) {
  const now = Date.now();
  if (!force && now - lastCkpt < 5000) return;
  lastCkpt = now;
  const tmp = ckptPath + '.tmp';
  writeFileSync(tmp, JSON.stringify(ckpt));
  renameSync(tmp, ckptPath);
}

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

const seedCombos = combos(10, k);
const t0all = Date.now();
const seenKeys = new Set();
let nFound = 0;

for (let si = ckpt.seedIdx; si < seeds.length; si++) {
  if (si > ckpt.seedIdx) ckpt.comboIdx = 0;
  const T = seeds[si].t;
  const stag = seeds[si].tag;

  for (let ci = ckpt.comboIdx; ci < seedCombos.length; ci++) {
    const R = seedCombos[ci];
    const Karr = T.filter((_, i) => !R.includes(i));
    if (!safe(Karr)) { ckpt.comboIdx = ci + 1; saveCkpt(); continue; }

    const Ebase = ++gEpoch;
    stampTriples(Karr, Ebase);
    const kHas = new Set(Karr);
    const needA = [], needK = [];
    for (let i = 0; i < B; i++) {
      const p = board[i];
      if (kHas.has(p)) continue;
      const v = -p;
      if (stamp[v + OFF] === Ebase) needK.push(v); else needA.push(v);
    }
    const pool = board.filter(p => !kHas.has(p));
    const P = pool.length;

    const Kp = [];
    for (let a = 0; a < Karr.length - 1; a++)
      for (let b = a + 1; b < Karr.length; b++) Kp.push(Karr[a] + Karr[b]);
    const KL = Karr.length;
    const A = new Int32Array(k);
    const nA = needA.length, nK = needK.length;

    const evalCand = () => {
      const E = ++gEpoch;
      for (let ai = 0; ai < k; ai++) {
        const a = A[ai];
        for (let pi = 0; pi < Kp.length; pi++) stamp[a + Kp[pi] + OFF] = E;
      }
      for (let ai = 0; ai < k - 1; ai++) {
        for (let bi = ai + 1; bi < k; bi++) {
          const s2 = A[ai] + A[bi];
          for (let ki = 0; ki < KL; ki++) stamp[s2 + Karr[ki] + OFF] = E;
        }
      }
      for (let ai = 0; ai < k - 2; ai++) {
        for (let bi = ai + 1; bi < k - 1; bi++) {
          const s2 = A[ai] + A[bi];
          for (let ci2 = bi + 1; ci2 < k; ci2++) stamp[s2 + A[ci2] + OFF] = E;
        }
      }
      for (let i = 0; i < nA; i++) {
        const v = needA[i];
        const p = -v;
        if (p === A[0] || p === A[1] || p === A[2] || (k === 4 && p === A[3])) continue;
        if (stamp[v + OFF] !== E) return false;
      }
      for (let i = 0; i < nK; i++) {
        const v = needK[i];
        const p = -v;
        if (p === A[0] || p === A[1] || p === A[2] || (k === 4 && p === A[3])) continue;
        if (stamp[v + OFF] < Ebase) return false;
      }
      return true;
    };

    let scanned = 0;
    const c = Array.from({ length: k }, (_, i) => i);
    while (true) {
      for (let i = 0; i < k; i++) A[i] = pool[c[i]];
      scanned++;
      if (evalCand()) {
        const cand = [...Karr, ...A].sort((a, b) => a - b);
        if (safe(cand)) {
          const key = cand.join(',');
          if (!seenKeys.has(key)) {
            seenKeys.add(key);
            nFound++;
            const line = JSON.stringify({ seed: stag, t: cand });
            console.log(`WITNESS seed=${stag} combo=${ci} ${line}`);
            try { writeFileSync(outPath, line + '\n', { flag: 'a' }); } catch {}
          }
        } else {
          console.log(`cov-pass-unsafe seed=${stag} ${JSON.stringify(cand)}`);
        }
      }
      let i = k - 1;
      while (i >= 0 && c[i] === P - k + i) i--;
      if (i < 0) break;
      c[i]++;
      for (let j = i + 1; j < k; j++) c[j] = c[j - 1] + 1;
      ckpt.scanned++;
      if ((ckpt.scanned & 0xffff) === 0) saveCkpt();
    }
    ckpt.comboIdx = ci + 1;
    saveCkpt(true);
    console.log(`progress seed=${stag} combo=${ci}/${seedCombos.length - 1} comboScanned=${scanned} total=${ckpt.scanned} found=${nFound} wall=${((Date.now() - t0all) / 1000).toFixed(1)}s`);
  }
  ckpt.seedIdx = si + 1;
  ckpt.comboIdx = 0;
  saveCkpt(true);
  console.log(`seed ${stag} DONE`);
}
saveCkpt(true);
console.log(`ALL DONE scanned=${ckpt.scanned} found=${nFound} wall=${((Date.now() - t0all) / 1000).toFixed(1)}s`);
