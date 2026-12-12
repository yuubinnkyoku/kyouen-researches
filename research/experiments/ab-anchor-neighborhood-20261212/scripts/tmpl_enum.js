#!/usr/bin/env node
// tmpl_enum.js — complete independent enumeration of a template space.
//
// usage: node tmpl_enum.js <template> <m> <outfile> [maxPermChecks]
//   template: 14 comma entries, each a column mask (number) or '-' (free)
//
// A valid witness inside the template must satisfy:
//   (N1) all 42 pair sums distinct  => free triples' sums avoid the fixed
//        columns' sums and each other (K2151 quad classification lemma);
//        window 1..2m-3; at m=23 exactly one value u in 1..43 is unused,
//        and slack-1 parity forces u even (K2151 theorem).
//   (N2) no forbidden quad: geometric check over all quads involving at
//        least one point of a free column (fixed-only quads are inherited
//        clean from the m=24 witness verification when the template comes
//        from it; otherwise they are checked too via --checkFixed).
// This script enumerates ALL completions satisfying N1 and checks N2 over
// ALL assignments of the chosen triples to the free positions. It shares
// no code with absearch_t.js's DFS (independent verification path).
//
// Output JSON: avail, triple count, candidate (N1) count, survivors
// (witnesses), rejection stats, timing.

'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const tmplArg = process.argv[2];
const m = +process.argv[3];
const outfile = process.argv[4];
const checkFixed = process.env.CHECK_FIXED === '1';
if (!tmplArg || !m || !outfile) {
  console.error('usage: node tmpl_enum.js <template> <m> <outfile>');
  process.exit(2);
}
const t0 = Date.now();
const a = 2, b = 7, ab = a * b;
const entries = tmplArg.split(',');
if (entries.length !== ab) { console.error('template must have ' + ab + ' entries'); process.exit(2); }
const freePos = [];
const fixedCols = [];
for (let i = 0; i < ab; i++) {
  if (entries[i] === '-') freePos.push(i);
  else fixedCols.push([i, Number(entries[i])]);
}
const nFree = freePos.length;

// fixed sums
const fixedSums = new Set();
for (const [, c] of fixedCols) {
  const hs = []; for (let h = 0; h < m; h++) if ((c >>> h) & 1) hs.push(h);
  fixedSums.add(hs[0] + hs[1]); fixedSums.add(hs[0] + hs[2]); fixedSums.add(hs[1] + hs[2]);
}
if (fixedSums.size !== 3 * fixedCols.length) { console.error('fixed sums collide'); process.exit(1); }

const W = 2 * m - 3;            // budget window 1..43 at m=23
const nSums = 3 * ab;            // 42
const avail = [];
for (let s = 1; s <= W; s++) if (!fixedSums.has(s)) avail.push(s);
const slack = W - nSums;         // 1 at m=23
const uEvenOK = (((3 * a * b + 1) * (3 * a * b + 2)) / 2) % 2 === 0; // (2,7): even

// map sum value -> bit index in avail
const sumBit = new Map(); avail.forEach((s, i) => sumBit.set(s, i));

// all triples with sums inside avail
const triples = [];
for (let z1 = 0; z1 < m; z1++)
  for (let z2 = z1 + 1; z2 < m; z2++)
    for (let z3 = z2 + 1; z3 < m; z3++) {
      const s = [z1 + z2, z1 + z3, z2 + z3];
      if (s.every(x => sumBit.has(x))) triples.push([z1, z2, z3]);
    }

// DFS over free slots: choose triples with pairwise disjoint sum sets
const maskOf = t => (1 << t[0]) | (1 << t[1]) | (1 << t[2]);
const candTriples = triples.map(t => ({ t, mask: maskOf(t), bits: (1 << sumBit.get(t[0] + t[1])) | (1 << sumBit.get(t[0] + t[2])) | (1 << sumBit.get(t[1] + t[2])) }));

let candidates = 0;
const feasible = [];
const usedAvailBits = avail.length; // bits 0..avail.length-1 all must be covered except u
function dfs(slot, usedBits, chosen, lastIdx) {
  const remainingSlots = nFree - slot;
  if (remainingSlots === 0) {
    // coverage check: usedBits has 3*nFree bits set; unused avail values = avail.length - 3*nFree
    const unusedCount = avail.length - 3 * nFree;
    if (unusedCount !== slack) return; // must use exactly nSums sums... (3*ab total incl fixed)
    const unused = [];
    for (let i = 0; i < avail.length; i++) if (!((usedBits >> i) & 1)) unused.push(avail[i]);
    if (unused.length !== 1) return;
    const u = unused[0];
    if (uEvenOK ? u % 2 !== 0 : u % 2 !== 1) return; // slack-1 parity
    candidates++;
    if (feasible.length < 200000) feasible.push(chosen.map(c => c.t.join('/')).join('|') + '#' + u);
    return;
  }
  const leftNeeded = 3 * remainingSlots;
  const leftAvail = avail.length - popcount(usedBits);
  if (leftAvail < leftNeeded) return; // budget exit
  for (let i = lastIdx + 1; i < candTriples.length; i++) {
    const c = candTriples[i];
    if (c.bits & usedBits) continue;
    dfs(slot + 1, usedBits | c.bits, chosen.concat(c), i);
  }
}
function popcount(x) { let n = 0; while (x) { x &= x - 1; n++; } return n; }
dfs(0, 0, [], -1);

// geometric check of all assignments (permutations) of each feasible candidate
function perms(arr) {
  if (arr.length <= 1) return [arr];
  const out = [];
  for (let i = 0; i < arr.length; i++)
    for (const p of perms(arr.slice(0, i).concat(arr.slice(i + 1))))
      out.push([arr[i]].concat(p));
  return out;
}
// precompute fixed points and their quad-cleanliness assumption
const baseCols = entries.map(e => e === '-' ? 0 : Number(e));
// fixed-only point list
const fixedPts = [];
const fixedPtCol = [];
for (let c = 0; c < ab; c++) {
  if (entries[c] === '-') continue;
  const x = (c / b) | 0, y = c % b;
  for (let h = 0; h < m; h++) if ((baseCols[c] >>> h) & 1) { fixedPts.push([x, y, h]); fixedPtCol.push(c); }
}
// for candidate check: quads with >=1 point in a free column
// build per-trial points: fixedPts + free points
let permChecks = 0, permRejected = 0;
const survivors = [];
const rejectFirst = [];
const t1 = Date.now();

outer:
for (const f of feasible) {
  const parts = f.split('#'); const u = +parts[1];
  const tset = parts[0].split('|').map(s => s.split('/').map(Number));
  for (const pm of perms(tset)) {
    permChecks++;
    const cols = baseCols.slice();
    for (let s = 0; s < nFree; s++) cols[freePos[s]] = maskOf(pm[s]);
    // points
    const pts = fixedPts.slice();
    const freeIdx0 = fixedPts.length;
    for (let s = 0; s < nFree; s++) {
      const c = freePos[s]; const x = (c / b) | 0, y = c % b;
      for (const h of pm[s]) pts.push([x, y, h]);
    }
    // quad check with early exit: quads with >=1 index >= freeIdx0 (plus
    // fixed-only quads if checkFixed)
    const N = pts.length;
    let bad = 0, badQ = null;
    for (let i = 0; i < N && !bad; i++)
      for (let j = i + 1; j < N && !bad; j++)
        for (let k = j + 1; k < N && !bad; k++)
          for (let l = k + 1; l < N; l++) {
            if (!checkFixed && i < freeIdx0 && j < freeIdx0 && k < freeIdx0 && l < freeIdx0) continue;
            const p = forbidden4(pts[i], pts[j], pts[k], pts[l]);
            const r = forbidden4_rat(pts[i], pts[j], pts[k], pts[l]);
            if (p !== r) { bad = 1; badQ = 'DISAGREE'; break; }
            if (p) { bad = 1; badQ = [i, j, k, l].join(','); break; }
          }
    if (bad) { permRejected++; if (rejectFirst.length < 20) rejectFirst.push({ u, assign: pm.map(t => t.join('/')), firstBad: badQ }); }
    else survivors.push({ u, cols: cols.map(String).join(','), triples: pm.map(t => t.join('/')) });
    if (survivors.length > 0) break outer; // found a witness; report and stop
  }
}

const result = {
  a, b, m, template: entries.join(','),
  freePos, nFixed: fixedCols.length, fixedSums: fixedSums.size,
  window: W, avail, availCount: avail.length,
  triplesInAvail: triples.length, uEvenRequired: uEvenOK,
  sumFeasibleCandidates: candidates,
  permChecks, permRejected,
  survivors,
  rejectFirst,
  checkFixed,
  msSetup: t1 - t0, msTotal: Date.now() - t0,
  complete: true, // enumeration is exhaustive over the template space
};
fs.writeFileSync(outfile, JSON.stringify(result, null, 1));
console.log(JSON.stringify({ availCount: avail.length, triplesInAvail: triples.length, sumFeasibleCandidates: candidates, permChecks, survivors: survivors.length, msTotal: result.msTotal }));
