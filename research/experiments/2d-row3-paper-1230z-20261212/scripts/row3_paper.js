'use strict';
// row3_paper.js — Paper-proof machinery for the a=3 row of cap(3,b).
// Closes the Lemma-S gap cells (3,3)@6, (3,4)@7, (3,5)@8 by:
//   (i)  profile <= 3 per column (4 vertical collinear);
//   (ii) cross-column pair-sum distinctness (2+2 cocircular <=> equal pair
//        sums; 2+2 collinear impossible) => sum(count) <= 2b-3;
//   (iii) at T = cap+1 the profile is FORCED and sum(count) = 2b-3 exactly
//        => the pair sums partition [1, 2b-3];
//   (iv) enumerate the partitions (tiny), exhibit a killing 2+1+1 circle
//        for every concrete configuration (ablib = authority).
// Output: JSON case list + verification summary.
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function quadsBad(S) {
  const n = S.length, out = [];
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++) {
    const q = [S[i], S[j], S[k], S[l]];
    const qz = q.map(p => [p[0], p[1], 0]);
    if (forbidden4(qz[0], qz[1], qz[2], qz[3])) { out.push({ q, kind: 'forbidden4' }); continue; }
    if (forbidden4_rat(qz[0], qz[1], qz[2], qz[3])) { out.push({ q, kind: 'forbidden4_rat' }); }
  }
  return out;
}
function colProfileType(q) {
  const cnt = {};
  for (const p of q) cnt[p[0]] = (cnt[p[0]] || 0) + 1;
  return Object.values(cnt).sort((a, b) => b - a).join('+');
}
function* subsets(arr, k) {
  if (k === 0) { yield []; return; }
  for (let i = 0; i <= arr.length - k; i++)
    for (const t of subsets(arr.slice(i + 1), k - 1)) yield [arr[i], ...t];
}

function analyze(a, b, T) {
  const cells = [];
  for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) cells.push([x, y]);
  const idx = cells.map((_, i) => i);
  let total = 0, profOk = 0, forced = 0, allInvalid = 0, killedBy211 = 0, otherKill = 0;
  const partitionCases = new Map();
  let validFound = null;
  for (const sub of subsets(idx, T)) {
    total++;
    const S = sub.map(i => cells[i]);
    const cnt = Array(a).fill(0);
    for (const p of S) cnt[p[0]]++;
    if (cnt.some(c => c > 3)) continue; // 4 vertical collinear (trivial kill)
    profOk++;
    const sums = Array.from({ length: a }, () => []);
    for (let x = 0; x < a; x++) {
      const ys = S.filter(p => p[0] === x).map(p => p[1]);
      for (let i = 0; i < ys.length; i++) for (let j = i + 1; j < ys.length; j++) sums[x].push(ys[i] + ys[j]);
    }
    const sumCount = sums.reduce((s, v) => s + v.length, 0);
    const budget = 2 * b - 3;
    if (sumCount > budget) continue; // pigeonhole kill (2+2 circle forced)
    let disjoint = true;
    for (let x = 0; x < a; x++) for (let y = x + 1; y < a; y++)
      if (sums[x].some(s => sums[y].includes(s))) disjoint = false;
    if (!disjoint) continue; // 2+2 circle kill
    forced++;
    const isExact = sumCount === budget;
    const bad = quadsBad(S);
    if (bad.length === 0) { validFound = S; continue; }
    allInvalid++;
    const kills = bad.filter(e => colProfileType(e.q) === '2+1+1');
    if (kills.length > 0) killedBy211++; else otherKill++;
    const key = sums.map(s => s.slice().sort((p, q) => p - q).join(',')).join('|') + '#' + cnt.join(',');
    if (!partitionCases.has(key)) {
      partitionCases.set(key, {
        sums: sums.map(s => s.slice().sort((p, q) => p - q)),
        profile: cnt.join(','),
        exactPartition: isExact,
        witness: S.map(p => p.join(',')),
        kill: kills.length ? kills[0].q.map(p => p.join(',')) : bad[0].q.map(p => p.join(',')),
        killType: kills.length ? '2+1+1' : colProfileType(bad[0].q),
      });
    }
  }
  return { a, b, T, total, profOk, forced, allInvalid, killedBy211, otherKill, validFound, cases: [...partitionCases.values()] };
}

const results = [analyze(3, 3, 6), analyze(3, 4, 7), analyze(3, 5, 8)];
const fs = require('fs');
fs.writeFileSync(__dirname + '/../output/output_row3.json', JSON.stringify(results, null, 1));
for (const r of results) {
  console.log(`(${r.a},${r.b})@${r.T}: total=${r.total} profile-ok=${r.profOk} forced-partition-candidates=${r.forced} all-invalid=${r.allInvalid} killed-by-2+1+1=${r.killedBy211} other-kill=${r.otherKill} valid=${r.validFound ? JSON.stringify(r.validFound) : 'NONE'} distinct-cases=${r.cases.length}`);
}

// --- (3,6) partition-nonexistence check (parity corollary, concrete level) ---
// Enumerate all triples of 3-subsets of {0..5}; verify NO triple has pairwise
// disjoint pair-sum sets (which would be required for a valid 9-point
// column-full config). This is the concrete face of K2166's parity theorem:
// each column's pair-sum total is even; a partition of {1..9} would total 45.
(function () {
  const rows = [];
  for (let i = 0; i < 6; i++) for (let j = i + 1; j < 6; j++) for (let k = j + 1; k < 6; k++) rows.push([i, j, k]);
  const sumsets = rows.map(r => {
    const s = [r[0] + r[1], r[0] + r[2], r[1] + r[2]];
    return { r, s: s.slice().sort((a, b) => a - b) };
  });
  let triples = 0, disjointTriples = 0;
  for (let x = 0; x < sumsets.length; x++) for (let y = x + 1; y < sumsets.length; y++) for (let z = y + 1; z < sumsets.length; z++) {
    triples++;
    const A = sumsets[x].s, B = sumsets[y].s, C = sumsets[z].s;
    const dis = ![...A].some(v => B.includes(v) || C.includes(v)) && !B.some(v => C.includes(v));
    if (dis) disjointTriples++;
  }
  const parityNote = 'each column pair-sum total = 2*(y1+y2+y3) is even; partition of {1..9} would total 45 (odd)';
  console.log(`(3,6) partition check: ${triples} triples of 3-subsets, disjoint-cover triples: ${disjointTriples} (${parityNote})`);
  require('fs').writeFileSync(__dirname + '/../output/output_36_partition.json', JSON.stringify({ triples, disjointTriples, parityNote }, null, 1));
})();
