// hunt20_sa.js — simulated-annealing hunter for a k-point (k < 3a) safe set in the
// a×m plane, with hard caps: <=3 points per column, <=3 per row (both forced by
// 4-collinear forbiddance). Score = number of forbidden quads (catalog: circles +
// lines) fully inside the witness; score 0 => safe witness => rigorous LOWER bound
// K_2D(a,m) >= k (after independent Fraction verification). Heuristic only: failure
// proves nothing.
// Usage: node hunt20_sa.js <a> <m> <k> <seed> <timeBudgetMs> [stagLimit]
// Result JSON on stdout at exit (flush-safe writes to stderr for progress).
'use strict';
const fs = require('fs');
const t0 = Date.now();
const w = (s) => fs.writeSync(2, s + '\n');
const a = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const K = parseInt(process.argv[4], 10);
let seed = parseInt(process.argv[5], 10) || 1;
const budgetMs = parseInt(process.argv[6], 10) || 600000;
const stagLimit = parseInt(process.argv[7], 10) || 200000;
const N = a * m;

// xorshift PRNG (deterministic per seed)
let rngState = (seed >>> 0) || 1;
function rnd() {
  rngState ^= rngState << 13; rngState >>>= 0;
  rngState ^= rngState >>> 17;
  rngState ^= rngState << 5; rngState >>>= 0;
  return rngState / 4294967296;
}
const ri = (n) => Math.floor(rnd() * n);

// catalog + per-point quad lists
const quads = JSON.parse(fs.readFileSync(process.argv[8] || `quads_${a}x${m}.json`, 'utf8'));
const quadsByPt = Array.from({ length: N }, () => []);
quads.forEach((q, qi) => { for (const p of q) quadsByPt[p].push(qi); });

// state
const inW = new Uint8Array(N);
const W = [];
let colCnt = new Int8Array(a), rowCnt = new Int8Array(m);
let score = 0;

function quadInW(q) { return inW[q[0]] && inW[q[1]] && inW[q[2]] && inW[q[3]] ? 1 : 0; }
function recompute() { let s = 0; for (const q of quads) s += quadInW(q); return s; }
function addPt(p) {
  inW[p] = 1; W.push(p); colCnt[p % a]++; rowCnt[Math.floor(p / a)]++;
  let d = 0; for (const qi of quadsByPt[p]) d += quadInW(quads[qi]);
  score += d; return d;
}
function removePt(p) {
  let d = 0; for (const qi of quadsByPt[p]) d += quadInW(quads[qi]);
  score -= d; inW[p] = 0; colCnt[p % a]--; rowCnt[Math.floor(p / a)]--;
  const i = W.indexOf(p); W[i] = W[W.length - 1]; W.pop();
  return d;
}
function randomStart() {
  W.length = 0; inW.fill(0); colCnt.fill(0); rowCnt.fill(0); score = 0;
  // random K cells respecting caps (rejection-based)
  let guard = 0;
  while (W.length < K && guard++ < 100000) {
    const p = ri(N), x = p % a, y = Math.floor(p / a);
    if (inW[p] || colCnt[x] >= 3 || rowCnt[y] >= 3) continue;
    addPt(p);
  }
  if (W.length < K) { w('start failed'); return false; }
  score = recompute();
  return true;
}

// main SA
let best = null, bestScore = Infinity;
let moves = 0, stag = 0;
randomStart();
let lastBestReport = Date.now();
while (Date.now() - t0 < budgetMs) {
  if (score === 0) {
    best = W.slice(); bestScore = 0;
    break;
  }
  // move: remove one point, add one point (caps respected)
  const outP = W[ri(W.length)];
  const dOut = removePt(outP);
  let ok = false, inP = -1;
  for (let t = 0; t < 60; t++) {
    const p = ri(N), x = p % a, y = Math.floor(p / a);
    if (inW[p] || colCnt[x] >= 3 || rowCnt[y] >= 3) continue;
    inP = p; ok = true; break;
  }
  if (!ok) { addPt(outP); continue; } // undo
  const dIn = addPt(inP);
  moves++;
  const delta = dIn - dOut;
  const temp = 0.6 + 0.4 * (1 - (Date.now() - t0) / budgetMs);
  if (delta <= 0) { stag = delta < 0 ? 0 : stag + 1; }
  else if (rnd() < Math.exp(-delta / temp)) { stag++; }
  else { removePt(inP); addPt(outP); } // revert
  if (score < bestScore) { bestScore = score; best = W.slice(); }
  if (stag > stagLimit) { randomStart(); stag = 0; }
  if (Date.now() - lastBestReport > 30000) {
    lastBestReport = Date.now();
    w(`t=${Math.round((Date.now() - t0) / 1000)}s score=${score} best=${bestScore} moves=${moves} seed=${seed}`);
  }
}
const result = { a, m, k: K, seed, found: bestScore === 0 && score === 0, best_score: bestScore, witness: (bestScore === 0 && best) ? best.slice().sort((u, v) => u - v) : null, moves, wall_ms: Date.now() - t0 };
console.log(JSON.stringify(result));
