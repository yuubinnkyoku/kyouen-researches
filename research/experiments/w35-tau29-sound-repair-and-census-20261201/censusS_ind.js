// INDEPENDENT second implementation (cross-verification of censusS.js).
// Same soundness contract as censusS.js (see PROOF.md). Structural differences
// from censusS.js: branching line = FIRST uncovered line (index order, not
// fewest-available); dual bound iterates lines FORWARD, scaled by 32 with its
// own lambda grid; packing iterates forward; counters are maintained
// incrementally but AUDITED against a from-scratch recomputation every 512
// nodes and at every recorded solution (mismatch aborts).
// usage: node censusS_ind.js <board> <forced,points> <seconds> <K> [mode]
const fs = require('fs');
const SCALE = 32;
const toks = fs.readFileSync(process.argv[2], 'utf8').trim().split(/\s+/).map(Number);
const NP = toks[0], NL = toks[1], SPL = (toks.length - 2) / NL;
if (!Number.isInteger(SPL)) throw new Error('bad board');
const K = parseInt(process.argv[5] || '0');
const MODE = (process.argv[6] || 'sol');
const F = process.argv[3].split(',').map(Number).sort((a, b) => a - b);
const limitMs = parseFloat(process.argv[4]) * 1000;
const linePt = new Int32Array(NL * SPL);
for (let i = 0; i < NL * SPL; i++) linePt[i] = toks[2 + i];
const ptNbr = new Int32Array(NP * SPL), ptDeg = new Int32Array(NP);
{
  const tmp = new Int32Array(NP * SPL);
  for (let i = 0; i < NL; i++) for (let j = 0; j < SPL; j++) {
    const p = linePt[i * SPL + j]; ptNbr[p * SPL + tmp[p]++] = i; ptDeg[p]++;
  }
  for (let p = 0; p < NP; p++) if (ptDeg[p] !== SPL) throw new Error('bad degree');
}
const cnt = new Int32Array(NL);
const inC = new Uint8Array(NP);
const uncList = new Int32Array(NL), uncPos = new Int32Array(NL);
let nUnc = NL, m = 0, nodes = 0, sols = 0, budgetHit = false, found = false;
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
function audit() {                          // from-scratch recomputation
  const c2 = new Int32Array(NL);
  for (const p of chosen) for (let t = 0; t < SPL; t++) c2[ptNbr[p * SPL + t]]++;
  for (let i = 0; i < NL; i++) if (c2[i] !== cnt[i]) throw new Error('AUDIT FAIL line ' + i);
  let u = 0;
  for (let i = 0; i < NL; i++) if (c2[i] === 0) u++;
  if (u !== nUnc) throw new Error('AUDIT FAIL nUnc');
}
const uC = new Int32Array(NP), uVer = new Int32Array(NP);
let uver = 0;
function uncThrough(p) {
  if (uVer[p] === uver) return uC[p];
  let u = 0;
  for (let t = 0; t < SPL; t++) if (cnt[ptNbr[p * SPL + t]] === 0) u++;
  uVer[p] = uver; uC[p] = u;
  return u;
}
const LAMG = [0, 1, 2, 3, 5, 7, 9, 12, 15, 19, 24, 30];
const rem = new Int32Array(NP), remVer = new Int32Array(NP);
let ver = 0;
function dualBound(r) {
  const cap0 = SCALE * r;
  uver++;                             // invalidate per-node u cache
  let maxU = 0;                       // feasibility sweep for mu = lam/SCALE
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
    if (lam * maxU > SCALE) break;
    ver++;
    let sum = lam * nUnc, infeasible = false;
    for (let i = 0; i < nUnc; i++) {   // FORWARD order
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
  for (let i = 0; i < nUnc; i++) {     // FORWARD
    const b = uncList[i] * SPL;
    let ok = 1;
    for (let j = 0; j < SPL; j++) if (used[linePt[b + j]]) { ok = 0; break; }
    if (!ok) continue;
    for (let j = 0; j < SPL; j++) used[linePt[b + j]] = 1;
    P++;
  }
  for (let i = 0; i < nUnc; i++) { const b = uncList[i] * SPL; for (let j = 0; j < SPL; j++) used[linePt[b + j]] = 0; }
  return P;
}
let t0 = Date.now();
function dfs() {
  nodes++;
  if ((nodes & 1023) === 0) {
    if (Date.now() - t0 > limitMs) { budgetHit = true; return; }
  }
  if ((nodes & 511) === 0 || nUnc === 0) audit();
  if (nUnc === 0) {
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
  const li = uncList[0], b = li * SPL;  // FIRST uncovered line
  for (let j = 0; j < SPL; j++) {
    const p = linePt[b + j];
    if (inC[p]) {                      // P4: no available point on this line
      continue;
    }
    chosen.push(p); add(p); dfs(); rem_(p); chosen.pop();
    if (budgetHit || found) return;
  }
}
for (const f of F) { chosen.push(f); add(f); }
dfs();
const el = ((Date.now() - t0) / 1000).toFixed(2);
console.log('SOLUTION count=' + sols + ' nodes=' + nodes + ' time=' + el + ' forced=' + F.join(',') + ' K<=' + K);
console.log(budgetHit ? 'STATUS BUDGET' : (found ? 'STATUS FOUND' : 'STATUS EXHAUSTED'));
process.exit(budgetHit ? 3 : (found ? 2 : 0));
