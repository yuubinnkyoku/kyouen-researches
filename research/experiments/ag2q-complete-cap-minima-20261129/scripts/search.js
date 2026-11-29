// Generic incremental SA/repair searcher for complete caps in AG(2,q),
// q in {16, 32}. Reads lines.bin / ptlines.bin / meta.json from --datadir.
// Usage: node search.js datadir K seed maxSeconds
// Deterministic: xorshift128 PRNG seeded from seed.
'use strict';
const fs = require('fs');
const datadir = process.argv[2];
const K = parseInt(process.argv[3], 10);
const seed = parseInt(process.argv[4], 10);
const maxSeconds = parseFloat(process.argv[5] || '600');

const linesBin = fs.readFileSync(datadir + '/lines.bin');
const meta = JSON.parse(fs.readFileSync(datadir + '/meta.json', 'utf8'));
const N = meta.n, NL = meta.nlines, Q = meta.q;
const linePts = new Uint16Array(NL * Q);
for (let i = 0; i < NL * Q; i++) linePts[i] = linesBin.readUInt16LE(i * 2);
const ptLines = new Uint16Array(N * (Q + 1));
{
  const raw = fs.readFileSync(datadir + '/ptlines.bin');
  for (let i = 0; i < N * (Q + 1); i++) ptLines[i] = raw.readUInt16LE(i * 2);
}
let s0 = (seed | 0) || 1, s1 = 0x9e3779b9, s2 = 0x85ebca6b, s3 = 0xc2b2ae35;
function rnd() {
  let t = s0 ^ (s0 << 11); s0 = s1; s1 = s2; s2 = s3;
  s3 = (s3 ^ (s3 >>> 19) ^ (t ^ (t >>> 8)));
  return (s3 >>> 0) / 4294967296;
}
const randint = (m) => (rnd() * m) | 0;

const lineCnt = new Uint8Array(NL);
const cnt = new Uint8Array(N);
const cnt2 = new Uint8Array(N);
const inS = new Uint8Array(N);
const ids = new Int32Array(K);
let uncovered = 0, badLines = 0;

function addPt(p) {
  inS[p] = 1;
  const base = p * (Q + 1);
  for (let t = 0; t < Q + 1; t++) {
    const li = ptLines[base + t];
    const c = ++lineCnt[li];
    if (c === 2) {
      badLines; // secant created
      const lp = li * Q;
      for (let u = 0; u < Q; u++) {
        const x = linePts[lp + u];
        if (cnt[x]++ === 0 && !inS[x]) uncovered--;
      }
    } else if (c === 3) badLines++;
  }
  if (cnt[p] === 0) uncovered--; // p itself joins S
}
function remPt(p) {
  inS[p] = 0;
  const base = p * (Q + 1);
  for (let t = 0; t < Q + 1; t++) {
    const li = ptLines[base + t];
    const c = --lineCnt[li];
    if (c === 1) {
      const lp = li * Q;
      for (let u = 0; u < Q; u++) {
        const x = linePts[lp + u];
        if (--cnt[x] === 0 && !inS[x]) uncovered++;
      }
    } else if (c === 2) badLines--;
  }
  if (cnt[p] === 0) uncovered++; // p may be uncovered again
}
// NOTE: addPt/remPt maintain 'uncovered' incrementally; energy() recomputes
// exactly from scratch to stay authoritative (and resyncs the counter).
function energy() {
  let unc = 0;
  for (let x = 0; x < N; x++) if (!inS[x] && cnt2[x] === 0) unc++;
  let bad = 0;
  for (let li = 0; li < NL; li++) if (lineCnt[li] >= 3) bad++;
  uncovered = unc; badLines = bad;
  return unc + 1000 * bad;
}
// maintain cnt2 (lines with >=2 S points through x) for O(1) coverage test
function addPt2(p) {
  const base = p * (Q + 1);
  for (let t = 0; t < Q + 1; t++) {
    const li = ptLines[base + t];
    const c = ++lineCnt[li];
    if (c === 2) {
      const lp = li * Q;
      for (let u = 0; u < Q; u++) cnt2[linePts[lp + u]]++;
    }
  }
}
function remPt2(p) {
  const base = p * (Q + 1);
  for (let t = 0; t < Q + 1; t++) {
    const li = ptLines[base + t];
    const c = --lineCnt[li];
    if (c === 1) {
      const lp = li * Q;
      for (let u = 0; u < Q; u++) cnt2[linePts[lp + u]]--;
    }
  }
}
const isAddable = (x) => !inS[x] && cnt2[x] === 0;

function verifyComplete(arr) {
  const S = new Uint8Array(N);
  for (const p of arr) S[p] = 1;
  for (let li = 0; li < NL; li++) {
    let c = 0;
    for (let u = 0; u < Q; u++) if (S[linePts[li * Q + u]]) c++;
    if (c >= 3) return { ok: false, msg: 'cap violation line ' + li };
  }
  const cov = new Uint8Array(N);
  for (let li = 0; li < NL; li++) {
    let c = 0;
    for (let u = 0; u < Q; u++) if (S[linePts[li * Q + u]]) c++;
    if (c >= 2) for (let u = 0; u < Q; u++) cov[linePts[li * Q + u]] = 1;
  }
  for (const p of arr) cov[p] = 1;
  for (let x = 0; x < N; x++) if (!cov[x]) return { ok: false, msg: 'uncovered ' + x };
  return { ok: true, msg: 'complete cap verified' };
}

const t0 = Date.now();
let best = Infinity;
let found = null;
let restarts = 0;
while (Date.now() - t0 < maxSeconds * 1000 && !found) {
  restarts++;
  lineCnt.fill(0); cnt2.fill(0); inS.fill(0);
  {
    const chosen = new Set();
    while (chosen.size < K) chosen.add(randint(N));
    let i = 0;
    for (const p of chosen) ids[i++] = p;
  }
  for (let i = 0; i < K; i++) addPt2(ids[i]);
  let cur = energy();
  const maxSteps = 400000;
  for (let step = 1; step <= maxSteps && cur > 0; step++) {
    const T = 25 * Math.pow(0.02, step / maxSteps) + 0.05;
    if (rnd() < 0.35 && badLines === 0) {
      // directed repair: pick random uncovered point
      let p = -1;
      for (let tries = 0; tries < 64; tries++) {
        const c = randint(N);
        if (!inS[c] && cnt2[c] === 0) { p = c; break; }
      }
      if (p < 0) continue;
      const base = p * (Q + 1);
      const candLines = [];
      for (let t = 0; t < Q + 1; t++) {
        const li = ptLines[base + t];
        if (lineCnt[li] === 1) candLines.push(li);
      }
      if (!candLines.length) continue;
      const li = candLines[randint(candLines.length)];
      const lp = li * Q;
      const cands = [];
      for (let u = 0; u < Q; u++) {
        const x = linePts[lp + u];
        if (x !== p && isAddable(x)) cands.push(x);
      }
      if (!cands.length) continue;
      const xNew = cands[randint(cands.length)];
      const out = randint(K);
      const old = ids[out];
      remPt2(old); addPt2(xNew); ids[out] = xNew;
      const e = energy();
      if (e <= cur || rnd() < Math.exp(-(e - cur) / T)) {
        cur = e;
      } else {
        remPt2(xNew); addPt2(old); ids[out] = old;
      }
    } else {
      const i = randint(K);
      const cand = randint(N);
      if (inS[cand]) continue;
      const old = ids[i];
      remPt2(old); addPt2(cand); ids[i] = cand;
      const e = energy();
      if (e <= cur || rnd() < Math.exp(-(e - cur) / T)) {
        cur = e;
      } else {
        remPt2(cand); addPt2(old); ids[i] = old;
      }
    }
    if (cur === 0) {
      const v = verifyComplete(Array.from(ids));
      if (v.ok) {
        found = { q: Q, k: K, seed, restarts, step, verified: v.ok,
                  witness_ids: Array.from(ids).sort((a, b) => a - b),
                  seconds: (Date.now() - t0) / 1000 };
      } else {
        throw new Error('energy 0 but verification failed: ' + v.msg);
      }
      break;
    }
  }
  if (!found && cur < best) {
    best = cur;
    console.log(JSON.stringify({ q: Q, k: K, seed, restart: restarts,
                                best_energy: cur }));
  }
}
if (found) {
  console.log('FOUND ' + JSON.stringify(found));
  process.exit(0);
} else {
  console.log(JSON.stringify({ q: Q, k: K, seed, found: false,
                              best_energy: best, restarts,
                              seconds: (Date.now() - t0) / 1000 }));
  process.exit(1);
}
