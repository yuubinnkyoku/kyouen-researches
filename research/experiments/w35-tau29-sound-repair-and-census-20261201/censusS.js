// SOUND line-branching enumeration of blocking sets of size <= K containing a
// forced set F, on a W(3,q)-style point-line incidence file.
//
// Soundness contract (PROOF.md):
//  - Branching: repeatedly pick a deterministic uncovered line (the one with the
//    fewest available points, ties by line index) and branch over its available
//    points. Every added point covers >= 1 currently uncovered line.
//  - REACHABILITY: every IRREDUNDANT blocking set B with F <= B and |B| <= K is
//    reached (possibly more than once, in different point orders, when a chosen
//    line contains several points of B; raw output may contain duplicates and
//    consumers dedupe; the SET of found sets is exactly the irredundant ones).
//    At each step the chosen uncovered line L meets B in a point of B\F --
//    F left L uncovered -- so the branch through B exists.
//    Non-irredundant sets are NOT generated; sound for the tau claim: a minimum
//    blocking set is always irredundant, so "no irredundant blocking set of
//    size <= K (over the group orbit decomposition of forced pairs)" proves
//    tau > K. At K = tau every blocking K-set is minimum, hence irredundant,
//    hence a census at K = tau is complete.
//  - Prunes (admissible for "an irredundant blocking superset of size in
//    [m, K] exists"): P1 nUnc > SPL*r; P2 greedy packing bound; P3 combined
//    LP/Lagrangian dual bound (integer arithmetic, 1/20 units) with the
//    constraint sum_p u(p) x_p >= nUnc (u(p) = #uncovered lines through p),
//    sound because every future point adds >= its current wDelta to the waste
//    W = sum_covered(c_L - 1) and a final blocking state forces total future
//    waste 6r - nUnc exactly; P4 an uncovered line with no available point.
//  - Completion: nUnc == 0 records a solution (any size <= K is recorded).
// usage: node censusS.js <board> <forced,points> <seconds> <K> [mode]
//   mode sol (default) / first. exit 0 fully explored, 2 found(first), 3 budget.
const fs = require('fs');
const MEMO = process.env.MEMO === '1';   // visited-set dedup: a state (set of
let memoSet = null;                      // chosen points) is expanded once; later
if (MEMO) memoSet = new Set();            // arrivals skip. Sound: the first
const SCALE = 20;                        // visit explores the full subtree.
const toks = fs.readFileSync(process.argv[2], 'utf8').trim().split(/\s+/).map(Number);
const NP = toks[0], NL = toks[1], SPL = (toks.length - 2) / NL;
if (!Number.isInteger(SPL)) throw new Error('bad board');
const K = parseInt(process.argv[5] || '0');
const MODE = (process.argv[6] || 'sol');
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
const uncList = new Int32Array(NL), uncPos = new Int32Array(NL);
let nUnc = NL, m = 0, nodes = 0, sols = 0, budgetHit = false, found = false, memoHits = 0;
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
  let maxU = 0;                      // feasibility sweep for mu = lam/SCALE
  ver++;
  for (let i = 0; i < nUnc; i++) {
    const b = uncList[i] * SPL;
    for (let j = 0; j < SPL; j++) {
      const p = linePt[b + j];
      if (inC[p] || remVer[p] === ver) continue;
      remVer[p] = ver;
      const u = uncThrough(p);
      if (u > maxU) maxU = u;
    }
  }
  for (const lam of LAMG) {
    if (lam * maxU > SCALE) break;   // this and all larger lambda infeasible
    ver++;
    let sum = lam * nUnc, infeasible = false;
    for (let i = nUnc - 1; i >= 0; i--) {   // REVERSE order
      const b = uncList[i] * SPL;
      let y = -1;
      for (let j = 0; j < SPL; j++) {
        const p = linePt[b + j];
        if (inC[p]) continue;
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
          if (inC[p]) continue;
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
  for (let i = nUnc - 1; i >= 0; i--) {     // REVERSE
    const b = uncList[i] * SPL;
    let ok = 1;
    for (let j = 0; j < SPL; j++) if (used[linePt[b + j]]) { ok = 0; break; }
    if (!ok) continue;
    for (let j = 0; j < SPL; j++) used[linePt[b + j]] = 1;
    P++;
  }
  for (let i = nUnc - 1; i >= 0; i--) { const b = uncList[i] * SPL; for (let j = 0; j < SPL; j++) used[linePt[b + j]] = 0; }
  return P;
}
let t0 = Date.now();
function dfs() {
  nodes++;
  if ((nodes & 8191) === 0 && Date.now() - t0 > limitMs) { budgetHit = true; return; }
  if (MEMO) {
    const key = chosen.slice().sort((a, b) => a - b).join(',');
    if (memoSet.has(key)) { memoHits++; return; }
    memoSet.add(key);
  }
  if (nUnc === 0) {                    // blocking achieved; size m <= K
    sols++;
    console.log(chosen.slice().sort((a, b) => a - b).join(' '));
    if (MODE === 'first') found = true;
    return;
  }
  const r = K - m;
  if (r <= 0) return;
  if (nUnc > SPL * r) return;
  if (packingBound() > r) return;
  if (dualBound(r)) return;
  // pick uncovered line with fewest available points (ties by line index)
  let bestLi = -1, bestAv = SPL + 1, bestB = 0;
  for (let i = 0; i < nUnc; i++) {
    const li = uncList[i], b = li * SPL;
    let av = 0, dead = true;
    for (let j = 0; j < SPL; j++) if (!inC[linePt[b + j]]) { av++; dead = false; }
    if (dead) return;                  // P4
    if (av < bestAv || (av === bestAv && li < bestLi)) { bestAv = av; bestLi = li; bestB = b; if (av === 1) break; }
  }
  for (let j = 0; j < SPL; j++) {
    const p = linePt[bestB + j];
    if (inC[p]) continue;
    chosen.push(p); add(p); dfs(); rem_(p); chosen.pop();
    if (budgetHit || found) return;
  }
}
for (const f of F) { chosen.push(f); add(f); }
dfs();
const el = ((Date.now() - t0) / 1000).toFixed(2);
console.log('SOLUTION count=' + sols + ' nodes=' + nodes + ' time=' + el + ' forced=' + F.join(',') + ' K<=' + K + (MEMO ? ' memo=' + memoSet.size + ' memoHits=' + memoHits : ''));
console.log(budgetHit ? 'STATUS BUDGET' : (found ? 'STATUS FOUND' : 'STATUS EXHAUSTED'));
process.exit(budgetHit ? 3 : (found ? 2 : 0));
