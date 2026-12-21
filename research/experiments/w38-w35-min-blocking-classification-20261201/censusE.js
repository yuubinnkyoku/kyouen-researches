// censusE.js — SOUND line-branching enumeration of blocking sets of size <= K
// containing a forced set F, with an EXCLUSION-PARTITION branching scheme so
// that every irredundant blocking superset of F is generated EXACTLY ONCE
// (no dedup, no MEMO).
//
// Base: censusS.js (K1489, research/experiments/w35-tau29-sound-repair-and-
// census-20261201). Same pruning mathematics:
//   P1 nUnc > SPL*r;  P2 greedy packing bound;  P3 combined Lagrangian dual
//   bound (integer arithmetic, SCALE=1/20 units) over available points;
//   P4 uncovered line with no available point.
// Difference from censusS.js: when branching on the chosen uncovered line L
// with available candidates c_0 < c_1 < ... (available = unchosen and
// unbanned), branch i CHOOSES c_i and BANS c_0..c_{i-1} within that subtree.
// This partitions the space of completions (every blocking superset of the
// current chosen set either contains c_0, or contains none of c_0..c_{i-1}
// and contains c_i for exactly one i), so each set is reached exactly once.
// Banned points are treated as unavailable in P1-P4 exactly as chosen points
// are (conservative, sound: min over fewer candidates only lowers y_L).
//
// usage: node censusE.js <board> <forced,points> <seconds> <K>
// exit 0 fully explored, 3 budget.
const fs = require('fs');
const toks = fs.readFileSync(process.argv[2], 'utf8').trim().split(/\s+/).map(Number);
const NP = toks[0], NL = toks[1], SPL = (toks.length - 2) / NL;
if (!Number.isInteger(SPL)) throw new Error('bad board');
const K = parseInt(process.argv[5] || '0');
const F = process.argv[3].split(',').map(Number).sort((a, b) => a - b);
for (let i = 1; i < F.length; i++) if (F[i] === F[i - 1]) throw new Error('dup forced');
const limitMs = parseFloat(process.argv[4]) * 1000;
const linePt = new Int32Array(NL * SPL);
for (let i = 0; i < NL * SPL; i++) linePt[i] = toks[2 + i];
const ptNbr = new Int32Array(NP * SPL), ptDeg = new Int32Array(NP);
{
  const tmp = new Int32Array(NP * SPL);
  for (let i = 0; i < NL; i++) for (let j = 0; j < SPL; j++) {
    const p = linePt[i * SPL + j]; ptNbr[p * SPL + tmp[p]++] = i; ptDeg[p]++;
  }
  for (let p = 0; p < NP; p++) if (ptDeg[p] !== SPL) throw new Error('bad degree ' + p);
}
const cnt = new Int32Array(NL);
const inC = new Uint8Array(NP);
const ban = new Uint8Array(NP);
const uncList = new Int32Array(NL), uncPos = new Int32Array(NL);
let nUnc = NL, m = 0, nodes = 0, sols = 0, budgetHit = false;
for (let i = 0; i < NL; i++) { uncList[i] = i; uncPos[i] = i; }
function uncRemove(li) { const i = uncPos[li], last = uncList[--nUnc]; uncList[i] = last; uncPos[last] = i; uncPos[li] = -1; }
function uncAdd(li) { uncList[nUnc] = li; uncPos[li] = nUnc; nUnc++; }
const chosen = [];
function add(p) {
  inC[p] = 1; m++;
  for (let t = 0; t < SPL; t++) { const li = ptNbr[p * SPL + t]; if (cnt[li] === 0) uncRemove(li); cnt[li]++; }
}
function rem_(p) {
  inC[p] = 0; m--;
  for (let t = 0; t < SPL; t++) { const li = ptNbr[p * SPL + t]; cnt[li]--; if (cnt[li] === 0) uncAdd(li); }
}
// dual bound machinery (stamped caches)
const rem = new Int32Array(NP), remVer = new Int32Array(NP), uC = new Int32Array(NP), uVer = new Int32Array(NP);
let ver = 0, uver = 0;
const LAMG = [0, 1, 2, 3, 4, 6, 8, 10, 13, 16, 20];
function uncThrough(p) {
  if (uVer[p] === uver) return uC[p];
  let u = 0;
  for (let t = 0; t < SPL; t++) if (cnt[ptNbr[p * SPL + t]] === 0) u++;
  uVer[p] = uver; uC[p] = u;
  return u;
}
function dualBound(r) {
  const cap0 = SCALE * r;
  uver++;
  let maxU = 0;
  ver++;
  for (let i = 0; i < nUnc; i++) {
    const b = uncList[i] * SPL;
    for (let j = 0; j < SPL; j++) {
      const p = linePt[b + j];
      if (inC[p] || ban[p] || remVer[p] === ver) continue;
      remVer[p] = ver;
      const u = uncThrough(p);
      if (u > maxU) maxU = u;
    }
  }
  for (const lam of LAMG) {
    if (lam * maxU > SCALE) break;
    ver++;
    let sum = lam * nUnc, infeasible = false;
    for (let i = nUnc - 1; i >= 0; i--) {
      const b = uncList[i] * SPL;
      let y = -1;
      for (let j = 0; j < SPL; j++) {
        const p = linePt[b + j];
        if (inC[p] || ban[p]) continue;
        let cp;
        if (remVer[p] === ver) cp = rem[p];
        else { cp = SCALE - lam * uncThrough(p); remVer[p] = ver; rem[p] = cp; }
        if (y < 0 || cp < y) y = cp;
      }
      if (y < 0) { infeasible = true; break; }
      if (y > 0) {
        sum += y;
        if (sum > cap0) break;
        for (let j = 0; j < SPL; j++) {
          const p = linePt[b + j];
          if (inC[p] || ban[p]) continue;
          rem[p] -= y;
        }
      }
    }
    if (infeasible || sum > cap0) return true;
  }
  return false;
}
const used = new Uint8Array(NP);
function packingBound() {
  let P = 0;
  const touched = [];
  for (let i = nUnc - 1; i >= 0; i--) {
    const b = uncList[i] * SPL;
    let ok = 1, empty = 1;
    for (let j = 0; j < SPL; j++) {
      const p = linePt[b + j];
      if (inC[p] || ban[p]) continue;
      empty = 0;
      if (used[p]) { ok = 0; break; }
    }
    if (empty) return NL; // line with no available point: dead (P4)
    if (!ok) continue;
    for (let j = 0; j < SPL; j++) {
      const p = linePt[b + j];
      if (!inC[p] && !ban[p]) { used[p] = 1; touched.push(p); }
    }
    P++;
  }
  for (const p of touched) used[p] = 0;
  return P;
}
const SCALE = 20;
let t0 = Date.now();
const cands = [];
function dfs() {
  nodes++;
  if ((nodes & 8191) === 0 && Date.now() - t0 > limitMs) { budgetHit = true; return; }
  if (nUnc === 0) {
    sols++;
    console.log(chosen.slice().sort((a, b) => a - b).join(' '));
    return;
  }
  const r = K - m;
  if (r <= 0) return;
  if (nUnc > SPL * r) return;
  if (packingBound() > r) return;
  if (dualBound(r)) return;
  let bestLi = -1, bestAv = SPL + 1, bestB = 0;
  for (let i = 0; i < nUnc; i++) {
    const li = uncList[i], b = li * SPL;
    let av = 0, dead = true;
    for (let j = 0; j < SPL; j++) if (!inC[linePt[b + j]] && !ban[linePt[b + j]]) { av++; dead = false; }
    if (dead) return;
    if (av < bestAv || (av === bestAv && li < bestLi)) { bestAv = av; bestLi = li; bestB = b; if (av === 1) break; }
  }
  const cs = [];                       // LOCAL copy: the shared module buffer must
  for (let j = 0; j < SPL; j++) {       // not be clobbered by deeper dfs() calls
    const p = linePt[bestB + j];
    if (!inC[p] && !ban[p]) cs.push(p);
  }
  for (let i = 0; i < cs.length; i++) {
    for (let j = 0; j < i; j++) ban[cs[j]] = 1;
    chosen.push(cs[i]); add(cs[i]); dfs(); rem_(cs[i]); chosen.pop();
    for (let j = 0; j < i; j++) ban[cs[j]] = 0;
    if (budgetHit) return;
  }
}
for (const f of F) { chosen.push(f); add(f); }
dfs();
const el = ((Date.now() - t0) / 1000).toFixed(2);
console.log('SOLUTION count=' + sols + ' nodes=' + nodes + ' time=' + el + ' forced=' + F.join(',') + ' K<=' + K);
console.log(budgetHit ? 'STATUS BUDGET' : 'STATUS EXHAUSTED');
process.exit(budgetHit ? 3 : 0);
