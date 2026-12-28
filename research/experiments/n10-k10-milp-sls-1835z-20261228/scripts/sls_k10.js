// SLS (simulated annealing / min-conflicts) for large safe sets on 10x10, q=4.
// Objective: for fixed size k, minimize #supports (line or circle with >=4
// grid points) having >=4 chosen points. Conflicts==0 => safe set of size k.
// Deterministic given (k, iters, T0, seed, init).
'use strict';
const fs = require('fs');

const sup = JSON.parse(fs.readFileSync('/home/user/work/kyouen-fast/output/supports.json', 'utf8'));
const lines = sup.lines4;
const circles = sup.circles4.map(c => c[1]);
const supports = lines.concat(circles);
const NS = supports.length;

const adj = Array.from({length: 100}, () => []);
supports.forEach((s, si) => { for (const p of s) adj[p].push(si); });

let s0 = 0, s1 = 0, s2 = 0, s3 = 0;
function seed(x) { s0 = x >>> 0 || 1; s1 = (x * 1812433253 + 1) >>> 0; s2 = (x * 69069 + 12345) >>> 0; s3 = (x * 2654435761 + 987654321) >>> 0; for (let i = 0; i < 20; i++) rnd(); }
function rnd() { let t = s3; const x = s3 ^ (s3 << 11); s3 = s2; s2 = s1; s1 = s0; t ^= t >>> 8; s0 = ((s0 ^ (s0 >>> 19)) ^ t ^ (x)) >>> 0; return s0 / 4294967296; }
function rndInt(n) { return Math.floor(rnd() * n) % n; }

const WIT19 = [9, 15, 16, 18, 20, 22, 30, 36, 44, 58, 62, 65, 67, 70, 71, 87, 91, 93, 97];

const HAS = new Uint8Array(100 * NS);
for (let si = 0; si < NS; si++) for (const p of supports[si]) HAS[p * NS + si] = 1;

function makeSolver(k) {
  const chosen = new Uint8Array(100);
  const cnt = new Int16Array(NS);
  const members = new Int32Array(k); let msize = 0;
  let conflicts = 0;
  function add(p) { chosen[p] = 1; members[msize++] = p; for (let i = 0; i < adj[p].length; i++) { const si = adj[p][i]; if (++cnt[si] === 4) conflicts++; } }
  function removeAt(mi) { const p = members[mi]; members[mi] = members[--msize]; chosen[p] = 0; for (let i = 0; i < adj[p].length; i++) { const si = adj[p][i]; if (--cnt[si] === 3) conflicts--; } }
  function swapDelta(p, q) {
    // exact delta; supports containing both p and q are unchanged.
    const ap = adj[p], aq = adj[q];
    const base = p * NS, baseq = q * NS;
    let beforeConf = 0, afterConf = 0;
    for (let i = 0; i < ap.length; i++) {
      const si = ap[i];
      const c = cnt[si];
      if (c >= 4) beforeConf++;
      const hasq = HAS[baseq + si] === 1;
      const ca = hasq ? c : c - 1;
      if (ca >= 4) afterConf++;
    }
    for (let i = 0; i < aq.length; i++) {
      const si = aq[i];
      if (HAS[base + si] === 1) continue;
      const c = cnt[si];
      if (c >= 4) beforeConf++;
      if (c + 1 >= 4) afterConf++;
    }
    return afterConf - beforeConf;
  }
  return { chosen, cnt, members, get msize() { return msize; }, get conflicts() { return conflicts; }, add, removeAt, swapDelta };
}

function runAnneal(k, iters, T0, seedX, init) {
  seed(seedX);
  const st = makeSolver(k);
  if (init === 'witness') {
    for (const p of WIT19) st.add(p);
    while (st.msize < k) { const p = rndInt(100); if (!st.chosen[p]) st.add(p); }
  } else {
    let c = 0;
    while (c < k) { const p = rndInt(100); if (!st.chosen[p]) { st.add(p); c++; } }
  }
  let best = st.conflicts;
  let bestSet = null;
  let T = T0;
  const Tdecay = Math.pow(1e-4 / T0, 1 / iters);
  let acc = 0, imp = 0;
  for (let it = 0; it < iters; it++) {
    T *= Tdecay;
    if (st.conflicts === 0) { best = 0; bestSet = Array.from(st.members.slice(0, st.msize)); break; }
    const mi = rndInt(st.msize);
    const p = st.members[mi];
    const q = rndInt(100);
    if (st.chosen[q]) continue;
    const d = st.swapDelta(p, q);
    if (d <= 0 || rnd() < Math.exp(-d / T)) {
      st.removeAt(mi); st.add(q);
      acc++;
      if (st.conflicts < best) { best = st.conflicts; bestSet = Array.from(st.members.slice(0, st.msize)); imp++; }
    }
  }
  return { best, bestSet, acc, imp };
}

const args = process.argv.slice(2);
const k = parseInt(args[0] || '20');
const iters = parseInt(args[1] || '2000000');
const T0 = parseFloat(args[2] || '1.5');
const seedX = parseInt(args[3] || '1');
const init = args[4] || 'witness';
const t0 = Date.now();
const r = runAnneal(k, iters, T0, seedX, init);
const ms = Date.now() - t0;
console.log(JSON.stringify({ k, iters, T0, seedX, init, best: r.best, acc: r.acc, imp: r.imp, ms, bestSet: r.bestSet ? r.bestSet.slice().sort((a, b) => a - b) : null }));
