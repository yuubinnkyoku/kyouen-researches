// pack_enum8.js — column-by-column safe-set enumeration for k = 3a-6 (column deficit
// sum 6), extending pack_enum7.js (all deficit 0..5 code paths kept byte-equivalent).
// New modes (partitions of 6 into column deficits <= 3; part 1 = pair column (2 pts),
// part 2 = single column (1 pt), part 3 = empty column (0 pts)):
//
//  6P SIX-PAIR (env SEXTS="c1,..,c6", c1<...<c6, sum <= 3(a-1)):
//     deficit pattern {1,1,1,1,1,1}: 6 pair columns + (a-6) triple columns.
//     Levels 0..5 = pairs in c1..c6, levels 6..a-1 = triples.
//     x-reflection: sum s -> 6(a-1)-s; representative sum <= 3(a-1).
//
//  4P1S FOUR-PAIR+ONE-SINGLE (env QUAD1S="q1,q2,q3,q4,s", q1<q2<q3<q4,
//     s not in {q1..q4}, sum <= floor(5(a-1)/2)):
//     deficit pattern {1,1,1,1,2}: 4 pair columns + 1 single + (a-5) triples.
//     Levels 0..3 = pairs, level 4 = single in s, levels 5..a-1 = triples.
//     x-reflection: sum -> 5(a-1)-sum; representative <= floor(5(a-1)/2).
//
//  2P2S TWO-PAIR+TWO-SINGLE (env PAIR2S2="p1,p2,s1,s2", p1<p2, s1<s2,
//     p not in {s1,s2}, sum <= 2(a-1)):
//     deficit pattern {1,1,2,2}: 2 pair columns + 2 singles + (a-4) triples.
//     Levels 0,1 = pairs, levels 2,3 = singles, levels 4..a-1 = triples.
//     x-reflection: (p1,p2,s1,s2) -> (a-1-p2,a-1-p1,a-1-s2,a-1-s1);
//     sum -> 4(a-1)-sum; representative <= 2(a-1).
//
//  3S THREE-SINGLE (env S3C="s1,s2,s3", s1<s2<s3, sum <= floor(3(a-1)/2)):
//     deficit pattern {2,2,2}: 3 single columns + (a-3) triple columns.
//     Levels 0..2 = singles, levels 3..a-1 = triples.
//     x-reflection: sum -> 3(a-1)-sum; representative <= floor(3(a-1)/2).
//
//  3P1E THREE-PAIR+ONE-EMPTY (env TRIP1E="p1,p2,p3,e", p1<p2<p3,
//     e not in {p1,p2,p3}, sum <= 2(a-1)):
//     deficit pattern {1,1,1,3}: 3 pair columns + 1 empty + (a-4) triples.
//     Levels 0..2 = pairs, level 3 = the single empty assignment,
//     levels 4..a-1 = triples.
//     x-reflection: sum -> 4(a-1)-sum; representative <= 2(a-1).
//
//  P1S1E ONE-PAIR+ONE-SINGLE+ONE-EMPTY (env PS1E="p,s,e", all distinct,
//     sum <= floor(3(a-1)/2)):
//     deficit pattern {1,2,3}: 1 pair + 1 single + 1 empty + (a-3) triples.
//     Level 0 = pair, level 1 = single, level 2 = empty, levels 3..a-1 = triples.
//     x-reflection: sum -> 3(a-1)-sum; representative <= floor(3(a-1)/2).
//
//  2E TWO-EMPTY (env E2C="e1,e2", e1<e2, sum <= a-1):
//     deficit pattern {3,3}: 2 empty columns + (a-2) triple columns.
//     Levels 0,1 = the single empty assignments, levels 2..a-1 = triples.
//     x-reflection: sum -> 2(a-1)-sum; representative <= a-1.
//
// Completeness (k=3a-6): column cap <=3 (4 collinear forbidden) forces deficits
// d_i = 3 - n_i >= 0 summing to 6, with d_i <= 3. Partitions of 6 into parts <=3:
// {1,1,1,1,1,1} -> 6P, {1,1,1,1,2} -> 4P1S, {1,1,2,2} -> 2P2S, {2,2,2} -> 3S,
// {1,1,1,3} -> 3P1E, {1,2,3} -> P1S1E, {3,3} -> 2E. These are ALL the structure
// types, so the seven mode families cover every k=3a-6 safe set.
// Necessary conditions (published lemmas K1758/K1759): C1 column pair-sums
// cross-column disjoint, C2 row pair-sums cross-row disjoint, row cap <=3,
// column cap <=3 (4 collinear forbidden). Catalog quads_<a>x<m>.json = ground truth
// (all forbidden 4-subsets, concyclic OR collinear), enforced incrementally at
// apply time; complete assignments are automatically catalog-clean.
//
// Iterative DFS with exact checkpoint/resume (v2.2 semantics: the pending candidate
// at save time is re-processed on resume) and budget exit.
//
// Usage: node pack_enum8.js <a> <m> <catalog.json> <ckpt.json> <budgetMs>
//        [SEXTS=c1,..,c6 | QUAD1S=q1,q2,q3,q4,s | PAIR2S2=p1,p2,s1,s2 | S3C=s1,s2,s3
//         | TRIP1E=p1,p2,p3,e | PS1E=p,s,e | E2C=e1,e2
//         | QUINTS=.. | TRIP1S=.. | PAIR2S=.. | PAIR1E=.. | S1E=..
//         | QUADS=.. | P2S=.. | S2C=.. | P1E=.. | TRIPS=.. | P1S=.. | EMPTC=..
//         | PAIRC=.. | PAIRS=.. | SINGLEC=.. in env]
// Output: single-line JSON {a,m,mode,...,found,witness?,nodes,dead,wall_ms};
// exit 3 = budget hit (checkpoint saved), exit 4 = resume failed, exit 0 = complete.
'use strict';
const fs = require('fs');
const a = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const quads = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
// SAFETY GUARD (2026-12-07 lesson): the catalog must be exactly for this a×m box.
{
  let maxId = 0; for (const q of quads) for (const p of q) if (p > maxId) maxId = p;
  if (maxId >= a * m) { fs.writeSync(2, `catalog/box mismatch: maxId ${maxId} >= N ${a * m}\n`); process.exit(5); }
}
const ckptFile = process.argv[5];
const budgetMs = parseInt(process.argv[6], 10) || 200000;
const N = a * m;
const t0 = Date.now();

let MODE = 'T', PAIRC = -1, C1_ = -1, C2_ = -1, SC = -1, T3 = [-1, -1, -1], PS_ = [-1, -1], EC = -1;
let Q4 = [-1, -1, -1, -1], P2S_ = [-1, -1, -1], S2_ = [-1, -1], PE_ = [-1, -1];
let Q5 = [-1, -1, -1, -1, -1], T3S = [-1, -1, -1, -1], P2S2 = [-1, -1, -1], P1E2 = [-1, -1, -1], S1E_ = [-1, -1];
let SX6 = [-1, -1, -1, -1, -1, -1], Q4S = [-1, -1, -1, -1, -1], P22S = [-1, -1, -1, -1], S3_ = [-1, -1, -1], T3E = [-1, -1, -1, -1], PSE = [-1, -1, -1], E2_ = [-1, -1];
if (process.env.SEXTS !== undefined) {
  const parts = process.env.SEXTS.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 6) { fs.writeSync(2, 'SEXTS needs 6 columns\n'); process.exit(4); }
  SX6 = parts; MODE = '6P';
  if (!(SX6[0] >= 0 && SX6[0] < SX6[1] && SX6[1] < SX6[2] && SX6[2] < SX6[3] && SX6[3] < SX6[4] && SX6[4] < SX6[5] && SX6[5] < a)) { fs.writeSync(2, 'SEXTS out of range or not c1<...<c6\n'); process.exit(4); }
  const s = SX6[0] + SX6[1] + SX6[2] + SX6[3] + SX6[4] + SX6[5];
  if (s > 3 * (a - 1)) { fs.writeSync(2, 'SEXTS sum > 3(a-1) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.QUAD1S !== undefined) {
  const parts = process.env.QUAD1S.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 5) { fs.writeSync(2, 'QUAD1S needs q1,q2,q3,q4,s\n'); process.exit(4); }
  Q4S = parts; MODE = '4P1S';
  if (!(Q4S[0] >= 0 && Q4S[0] < Q4S[1] && Q4S[1] < Q4S[2] && Q4S[2] < Q4S[3] && Q4S[3] < a)) { fs.writeSync(2, 'QUAD1S pairs out of range or not q1<q2<q3<q4\n'); process.exit(4); }
  if (!(Q4S[4] >= 0 && Q4S[4] < a)) { fs.writeSync(2, 'QUAD1S single out of range\n'); process.exit(4); }
  if (Q4S[4] === Q4S[0] || Q4S[4] === Q4S[1] || Q4S[4] === Q4S[2] || Q4S[4] === Q4S[3]) { fs.writeSync(2, 'QUAD1S requires s not in {q1,q2,q3,q4}\n'); process.exit(4); }
  if (Q4S[0] + Q4S[1] + Q4S[2] + Q4S[3] + Q4S[4] > Math.floor(5 * (a - 1) / 2)) { fs.writeSync(2, 'QUAD1S sum > floor(5(a-1)/2) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.PAIR2S2 !== undefined) {
  const parts = process.env.PAIR2S2.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 4) { fs.writeSync(2, 'PAIR2S2 needs p1,p2,s1,s2\n'); process.exit(4); }
  P22S = parts; MODE = '2P2S';
  if (!(P22S[0] >= 0 && P22S[0] < P22S[1] && P22S[1] < a)) { fs.writeSync(2, 'PAIR2S2 pairs out of range or not p1<p2\n'); process.exit(4); }
  if (!(P22S[2] >= 0 && P22S[2] < P22S[3] && P22S[3] < a)) { fs.writeSync(2, 'PAIR2S2 singles out of range or not s1<s2\n'); process.exit(4); }
  if (P22S[0] === P22S[2] || P22S[0] === P22S[3] || P22S[1] === P22S[2] || P22S[1] === P22S[3]) { fs.writeSync(2, 'PAIR2S2 requires p1,p2 not in {s1,s2}\n'); process.exit(4); }
  if (P22S[0] + P22S[1] + P22S[2] + P22S[3] > 2 * (a - 1)) { fs.writeSync(2, 'PAIR2S2 sum > 2(a-1) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.S3C !== undefined) {
  const parts = process.env.S3C.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 3) { fs.writeSync(2, 'S3C needs s1,s2,s3\n'); process.exit(4); }
  S3_ = parts; MODE = '3S';
  if (!(S3_[0] >= 0 && S3_[0] < S3_[1] && S3_[1] < S3_[2] && S3_[2] < a)) { fs.writeSync(2, 'S3C out of range or not s1<s2<s3\n'); process.exit(4); }
  if (S3_[0] + S3_[1] + S3_[2] > Math.floor(3 * (a - 1) / 2)) { fs.writeSync(2, 'S3C sum > floor(3(a-1)/2) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.TRIP1E !== undefined) {
  const parts = process.env.TRIP1E.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 4) { fs.writeSync(2, 'TRIP1E needs p1,p2,p3,e\n'); process.exit(4); }
  T3E = parts; MODE = '3P1E';
  if (!(T3E[0] >= 0 && T3E[0] < T3E[1] && T3E[1] < T3E[2] && T3E[2] < a)) { fs.writeSync(2, 'TRIP1E pairs out of range or not p1<p2<p3\n'); process.exit(4); }
  if (!(T3E[3] >= 0 && T3E[3] < a)) { fs.writeSync(2, 'TRIP1E empty out of range\n'); process.exit(4); }
  if (T3E[3] === T3E[0] || T3E[3] === T3E[1] || T3E[3] === T3E[2]) { fs.writeSync(2, 'TRIP1E requires e not in {p1,p2,p3}\n'); process.exit(4); }
  if (T3E[0] + T3E[1] + T3E[2] + T3E[3] > 2 * (a - 1)) { fs.writeSync(2, 'TRIP1E sum > 2(a-1) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.PS1E !== undefined) {
  const parts = process.env.PS1E.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 3) { fs.writeSync(2, 'PS1E needs p,s,e\n'); process.exit(4); }
  PSE = parts; MODE = 'P1S1E';
  if (!(PSE[0] >= 0 && PSE[0] < a && PSE[1] >= 0 && PSE[1] < a && PSE[2] >= 0 && PSE[2] < a)) { fs.writeSync(2, 'PS1E out of range\n'); process.exit(4); }
  if (PSE[0] === PSE[1] || PSE[0] === PSE[2] || PSE[1] === PSE[2]) { fs.writeSync(2, 'PS1E requires p,s,e all distinct\n'); process.exit(4); }
  if (PSE[0] + PSE[1] + PSE[2] > Math.floor(3 * (a - 1) / 2)) { fs.writeSync(2, 'PS1E sum > floor(3(a-1)/2) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.E2C !== undefined) {
  const parts = process.env.E2C.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 2) { fs.writeSync(2, 'E2C needs e1,e2\n'); process.exit(4); }
  E2_ = parts; MODE = '2E';
  if (!(E2_[0] >= 0 && E2_[0] < E2_[1] && E2_[1] < a)) { fs.writeSync(2, 'E2C out of range or not e1<e2\n'); process.exit(4); }
  if (E2_[0] + E2_[1] > a - 1) { fs.writeSync(2, 'E2C sum > a-1 (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.QUINTS !== undefined) {
  const parts = process.env.QUINTS.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 5) { fs.writeSync(2, 'QUINTS needs 5 columns\n'); process.exit(4); }
  Q5 = parts; MODE = '5P';
  if (!(Q5[0] >= 0 && Q5[0] < Q5[1] && Q5[1] < Q5[2] && Q5[2] < Q5[3] && Q5[3] < Q5[4] && Q5[4] < a)) { fs.writeSync(2, 'QUINTS out of range or not c1<c2<c3<c4<c5\n'); process.exit(4); }
  const s = Q5[0] + Q5[1] + Q5[2] + Q5[3] + Q5[4];
  if (s > Math.floor(5 * (a - 1) / 2)) { fs.writeSync(2, 'QUINTS sum > floor(5(a-1)/2) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.TRIP1S !== undefined) {
  const parts = process.env.TRIP1S.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 4) { fs.writeSync(2, 'TRIP1S needs p1,p2,p3,s\n'); process.exit(4); }
  T3S = parts; MODE = '3P1S';
  if (!(T3S[0] >= 0 && T3S[0] < T3S[1] && T3S[1] < T3S[2] && T3S[2] < a)) { fs.writeSync(2, 'TRIP1S pairs out of range or not p1<p2<p3\n'); process.exit(4); }
  if (!(T3S[3] >= 0 && T3S[3] < a)) { fs.writeSync(2, 'TRIP1S single out of range\n'); process.exit(4); }
  if (T3S[3] === T3S[0] || T3S[3] === T3S[1] || T3S[3] === T3S[2]) { fs.writeSync(2, 'TRIP1S requires s not in {p1,p2,p3}\n'); process.exit(4); }
  if (T3S[0] + T3S[1] + T3S[2] + T3S[3] > 2 * (a - 1)) { fs.writeSync(2, 'TRIP1S sum > 2(a-1) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.PAIR2S !== undefined) {
  const parts = process.env.PAIR2S.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 3) { fs.writeSync(2, 'PAIR2S needs p,s1,s2\n'); process.exit(4); }
  P2S2 = parts; MODE = 'P2S';
  if (!(P2S2[1] >= 0 && P2S2[1] < P2S2[2] && P2S2[2] < a)) { fs.writeSync(2, 'PAIR2S singles out of range or not s1<s2\n'); process.exit(4); }
  if (!(P2S2[0] >= 0 && P2S2[0] < a)) { fs.writeSync(2, 'PAIR2S pair out of range\n'); process.exit(4); }
  if (P2S2[0] === P2S2[1] || P2S2[0] === P2S2[2]) { fs.writeSync(2, 'PAIR2S requires p not in {s1,s2}\n'); process.exit(4); }
  if (P2S2[0] + P2S2[1] + P2S2[2] > Math.floor(3 * (a - 1) / 2)) { fs.writeSync(2, 'PAIR2S sum > floor(3(a-1)/2) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.PAIR1E !== undefined) {
  const parts = process.env.PAIR1E.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 3) { fs.writeSync(2, 'PAIR1E needs p1,p2,e\n'); process.exit(4); }
  P1E2 = parts; MODE = '2P1E';
  if (!(P1E2[0] >= 0 && P1E2[0] < P1E2[1] && P1E2[1] < a)) { fs.writeSync(2, 'PAIR1E pairs out of range or not p1<p2\n'); process.exit(4); }
  if (!(P1E2[2] >= 0 && P1E2[2] < a)) { fs.writeSync(2, 'PAIR1E empty out of range\n'); process.exit(4); }
  if (P1E2[2] === P1E2[0] || P1E2[2] === P1E2[1]) { fs.writeSync(2, 'PAIR1E requires e not in {p1,p2}\n'); process.exit(4); }
  if (P1E2[0] + P1E2[1] + P1E2[2] > Math.floor(3 * (a - 1) / 2)) { fs.writeSync(2, 'PAIR1E sum > floor(3(a-1)/2) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.S1E !== undefined) {
  const parts = process.env.S1E.split(',').map(s => parseInt(s, 10));
  if (parts.length !== 2) { fs.writeSync(2, 'S1E needs s,e\n'); process.exit(4); }
  S1E_ = parts; MODE = 'SE';
  if (!(S1E_[0] >= 0 && S1E_[0] < a && S1E_[1] >= 0 && S1E_[1] < a)) { fs.writeSync(2, 'S1E out of range\n'); process.exit(4); }
  if (S1E_[0] === S1E_[1]) { fs.writeSync(2, 'S1E requires s != e\n'); process.exit(4); }
  if (S1E_[0] + S1E_[1] > a - 1) { fs.writeSync(2, 'S1E sum > a-1 (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.TRIPS !== undefined) {
  const parts = process.env.TRIPS.split(',').map(s => parseInt(s, 10));
  T3 = [parts[0], parts[1], parts[2]]; MODE = '3P';
  if (!(T3[0] >= 0 && T3[0] < T3[1] && T3[1] < T3[2] && T3[2] < a)) { fs.writeSync(2, 'TRIPS out of range or not c1<c2<c3\n'); process.exit(4); }
  if (T3[0] + T3[1] + T3[2] > Math.floor(3 * (a - 1) / 2)) { fs.writeSync(2, 'TRIPS sum > floor(3(a-1)/2) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.P1S !== undefined) {
  const parts = process.env.P1S.split(',').map(s => parseInt(s, 10));
  PS_ = [parts[0], parts[1]]; MODE = 'PS';
  if (!(PS_[0] >= 0 && PS_[0] < a && PS_[1] >= 0 && PS_[1] < a)) { fs.writeSync(2, 'P1S out of range\n'); process.exit(4); }
  if (PS_[0] === PS_[1]) { fs.writeSync(2, 'P1S requires cp != cs\n'); process.exit(4); }
  if (PS_[0] + PS_[1] > a - 1) { fs.writeSync(2, 'P1S sum > a-1 (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.EMPTC !== undefined) {
  EC = parseInt(process.env.EMPTC, 10); MODE = 'E';
  if (EC < 0 || EC > Math.floor((a - 1) / 2)) { fs.writeSync(2, 'EMPTC out of range (run c=0..floor((a-1)/2))\n'); process.exit(4); }
} else if (process.env.QUADS !== undefined) {
  const parts = process.env.QUADS.split(',').map(s => parseInt(s, 10));
  Q4 = [parts[0], parts[1], parts[2], parts[3]]; MODE = '4P';
  if (!(Q4[0] >= 0 && Q4[0] < Q4[1] && Q4[1] < Q4[2] && Q4[2] < Q4[3] && Q4[3] < a)) { fs.writeSync(2, 'QUADS out of range or not c1<c2<c3<c4\n'); process.exit(4); }
  if (Q4[0] + Q4[1] + Q4[2] + Q4[3] > 2 * (a - 1)) { fs.writeSync(2, 'QUADS sum > 2(a-1) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.P2S !== undefined) {
  const parts = process.env.P2S.split(',').map(s => parseInt(s, 10));
  P2S_ = [parts[0], parts[1], parts[2]]; MODE = '2P1S';
  if (!(P2S_[0] >= 0 && P2S_[0] < P2S_[1] && P2S_[1] < a && P2S_[2] >= 0 && P2S_[2] < a)) { fs.writeSync(2, 'P2S out of range\n'); process.exit(4); }
  if (P2S_[2] === P2S_[0] || P2S_[2] === P2S_[1]) { fs.writeSync(2, 'P2S requires s not in {p1,p2}\n'); process.exit(4); }
  if (P2S_[0] + P2S_[1] + P2S_[2] > Math.floor(3 * (a - 1) / 2)) { fs.writeSync(2, 'P2S sum > floor(3(a-1)/2) (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.S2C !== undefined) {
  const parts = process.env.S2C.split(',').map(s => parseInt(s, 10));
  S2_ = [parts[0], parts[1]]; MODE = 'S2';
  if (!(S2_[0] >= 0 && S2_[0] < S2_[1] && S2_[1] < a)) { fs.writeSync(2, 'S2C out of range or not s1<s2\n'); process.exit(4); }
  if (S2_[0] + S2_[1] > a - 1) { fs.writeSync(2, 'S2C sum > a-1 (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.P1E !== undefined) {
  const parts = process.env.P1E.split(',').map(s => parseInt(s, 10));
  PE_ = [parts[0], parts[1]]; MODE = 'PE';
  if (!(PE_[0] >= 0 && PE_[0] < a && PE_[1] >= 0 && PE_[1] < a)) { fs.writeSync(2, 'P1E out of range\n'); process.exit(4); }
  if (PE_[0] === PE_[1]) { fs.writeSync(2, 'P1E requires p != e\n'); process.exit(4); }
  if (PE_[0] + PE_[1] > a - 1) { fs.writeSync(2, 'P1E sum > a-1 (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.PAIRC !== undefined) {
  PAIRC = parseInt(process.env.PAIRC, 10); MODE = 'P';
  if (PAIRC < 0 || PAIRC >= a) { fs.writeSync(2, 'PAIRC out of range\n'); process.exit(4); }
} else if (process.env.PAIRS !== undefined) {
  const parts = process.env.PAIRS.split(',').map(s => parseInt(s, 10));
  C1_ = parts[0]; C2_ = parts[1]; MODE = '2P';
  if (!(C1_ >= 0 && C1_ < C2_ && C2_ < a)) { fs.writeSync(2, 'PAIRS out of range or not c1<c2\n'); process.exit(4); }
  if (C1_ + C2_ > a - 1) { fs.writeSync(2, 'PAIRS sum > a-1 (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.SINGLEC !== undefined) {
  SC = parseInt(process.env.SINGLEC, 10); MODE = 'S';
  if (SC < 0 || SC >= a) { fs.writeSync(2, 'SINGLEC out of range\n'); process.exit(4); }
}

// ---- pair -> complementary pairs (CSR) ----
const pairStart = new Int32Array(N * N + 1);
for (const q of quads) {
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const idx = Math.min(q[i], q[j]) * N + Math.max(q[i], q[j]);
    pairStart[idx + 1] += 2;
  }
}
for (let i = 0; i < N * N; i++) pairStart[i + 1] += pairStart[i];
const pairData = new Int32Array(pairStart[N * N]);
{
  const pos = pairStart.slice(0, N * N);
  for (const q of quads) {
    for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
      const u = q[i], v = q[j];
      const idx = Math.min(u, v) * N + Math.max(u, v);
      let w = -1, z = -1;
      for (let k = 0; k < 4; k++) { if (k !== i && k !== j) { if (w < 0) w = q[k]; else z = q[k]; } }
      pairData[pos[idx]++] = w; pairData[pos[idx]++] = z;
    }
  }
}

// ---- candidate lists ----
const triples = [];
for (let y1 = 0; y1 < m; y1++) for (let y2 = y1 + 1; y2 < m; y2++) for (let y3 = y2 + 1; y3 < m; y3++) {
  triples.push({ ys: [y1, y2, y3], sums: [y1 + y2, y1 + y3, y2 + y3] });
}
const reflOk = (t) => {
  const r = [m - 1 - t.ys[2], m - 1 - t.ys[1], m - 1 - t.ys[0]];
  return !(t.ys[0] > r[0] || (t.ys[0] === r[0] && (t.ys[1] > r[1] || (t.ys[1] === r[1] && t.ys[2] > r[2]))));
};
const pairs = [];
for (let y1 = 0; y1 < m; y1++) for (let y2 = y1 + 1; y2 < m; y2++) pairs.push({ ys: [y1, y2], sums: [y1 + y2] });
const singles = [];
for (let y = 0; y < m; y++) singles.push({ ys: [y], sums: [] });

const L0LO = parseInt(process.env.L0LO || '0', 10);
let l0full;
if (MODE === 'T') {
  l0full = triples.map((t, i) => i).filter(i => reflOk(triples[i]));
} else if (MODE === 'P') {
  // canonicalize only for the self-reflective column 2c = a-1
  const selfRefl = (2 * PAIRC === a - 1);
  l0full = pairs.map((p, i) => i).filter(i => !selfRefl || pairs[i].ys[0] + pairs[i].ys[1] <= m - 1);
} else if (MODE === '2P') {
  l0full = pairs.map((p, i) => i); // no in-run canonicalization (over-coverage harmless)
} else if (MODE === 'S') {
  l0full = singles.map((s, i) => i); // no in-run canonicalization
} else if (MODE === '3P') {
  l0full = pairs.map((p, i) => i); // no in-run canonicalization
} else if (MODE === 'PS') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in cp
} else if (MODE === 'E') { // exactly one candidate: the empty assignment
  l0full = [0];
} else if (MODE === '4P') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in c1
} else if (MODE === '2P1S') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in p1
} else if (MODE === 'S2') {
  l0full = singles.map((s, i) => i); // level 0 = single in s1
} else if (MODE === 'PE') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in p
} else if (MODE === '5P') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in c1
} else if (MODE === '3P1S') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in p1
} else if (MODE === 'P2S') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in p
} else if (MODE === '2P1E') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in p1
} else if (MODE === 'SE') {
  l0full = singles.map((s, i) => i); // level 0 = single in s
} else if (MODE === '6P') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in c1
} else if (MODE === '4P1S') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in q1
} else if (MODE === '2P2S') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in p1
} else if (MODE === '3S') {
  l0full = singles.map((s, i) => i); // level 0 = single in s1
} else if (MODE === '3P1E') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in p1
} else if (MODE === 'P1S1E') {
  l0full = pairs.map((p, i) => i); // level 0 = pair in p
} else { // 2E: level 0 = the single empty assignment
  l0full = [0];
}
const L0HI = parseInt(process.env.L0HI || String(l0full.length), 10);
const l0 = l0full.slice(L0LO, L0HI);

// level -> column mapping
const cols = []; // triple columns in increasing x order
for (let x = 0; x < a; x++) {
  if (MODE === 'P' && x === PAIRC) continue;
  if (MODE === '2P' && (x === C1_ || x === C2_)) continue;
  if (MODE === 'S' && x === SC) continue;
  if (MODE === '3P' && (x === T3[0] || x === T3[1] || x === T3[2])) continue;
  if (MODE === 'PS' && (x === PS_[0] || x === PS_[1])) continue;
  if (MODE === 'E' && x === EC) continue;
  if (MODE === '4P' && (x === Q4[0] || x === Q4[1] || x === Q4[2] || x === Q4[3])) continue;
  if (MODE === '2P1S' && (x === P2S_[0] || x === P2S_[1] || x === P2S_[2])) continue;
  if (MODE === 'S2' && (x === S2_[0] || x === S2_[1])) continue;
  if (MODE === 'PE' && (x === PE_[0] || x === PE_[1])) continue;
  if (MODE === '5P' && (x === Q5[0] || x === Q5[1] || x === Q5[2] || x === Q5[3] || x === Q5[4])) continue;
  if (MODE === '3P1S' && (x === T3S[0] || x === T3S[1] || x === T3S[2] || x === T3S[3])) continue;
  if (MODE === 'P2S' && (x === P2S2[0] || x === P2S2[1] || x === P2S2[2])) continue;
  if (MODE === '2P1E' && (x === P1E2[0] || x === P1E2[1] || x === P1E2[2])) continue;
  if (MODE === 'SE' && (x === S1E_[0] || x === S1E_[1])) continue;
  if (MODE === '6P' && (x === SX6[0] || x === SX6[1] || x === SX6[2] || x === SX6[3] || x === SX6[4] || x === SX6[5])) continue;
  if (MODE === '4P1S' && (x === Q4S[0] || x === Q4S[1] || x === Q4S[2] || x === Q4S[3] || x === Q4S[4])) continue;
  if (MODE === '2P2S' && (x === P22S[0] || x === P22S[1] || x === P22S[2] || x === P22S[3])) continue;
  if (MODE === '3S' && (x === S3_[0] || x === S3_[1] || x === S3_[2])) continue;
  if (MODE === '3P1E' && (x === T3E[0] || x === T3E[1] || x === T3E[2] || x === T3E[3])) continue;
  if (MODE === 'P1S1E' && (x === PSE[0] || x === PSE[1] || x === PSE[2])) continue;
  if (MODE === '2E' && (x === E2_[0] || x === E2_[1])) continue;
  cols.push(x);
}
const colOf = new Int32Array(a);
if (MODE === 'T') { for (let L = 0; L < a; L++) colOf[L] = L; }
else if (MODE === 'P') { colOf[0] = PAIRC; for (let L = 1; L < a; L++) colOf[L] = cols[L - 1]; }
else if (MODE === '2P') { colOf[0] = C1_; colOf[1] = C2_; for (let L = 2; L < a; L++) colOf[L] = cols[L - 2]; }
else if (MODE === 'S') { colOf[0] = SC; for (let L = 1; L < a; L++) colOf[L] = cols[L - 1]; }
else if (MODE === '3P') { colOf[0] = T3[0]; colOf[1] = T3[1]; colOf[2] = T3[2]; for (let L = 3; L < a; L++) colOf[L] = cols[L - 3]; }
else if (MODE === 'PS') { colOf[0] = PS_[0]; colOf[1] = PS_[1]; for (let L = 2; L < a; L++) colOf[L] = cols[L - 2]; }
else if (MODE === 'E') { colOf[0] = EC; for (let L = 1; L < a; L++) colOf[L] = cols[L - 1]; }
else if (MODE === '4P') { colOf[0] = Q4[0]; colOf[1] = Q4[1]; colOf[2] = Q4[2]; colOf[3] = Q4[3]; for (let L = 4; L < a; L++) colOf[L] = cols[L - 4]; }
else if (MODE === '2P1S') { colOf[0] = P2S_[0]; colOf[1] = P2S_[1]; colOf[2] = P2S_[2]; for (let L = 3; L < a; L++) colOf[L] = cols[L - 3]; }
else if (MODE === 'S2') { colOf[0] = S2_[0]; colOf[1] = S2_[1]; for (let L = 2; L < a; L++) colOf[L] = cols[L - 2]; }
else if (MODE === 'PE') { colOf[0] = PE_[0]; colOf[1] = PE_[1]; for (let L = 2; L < a; L++) colOf[L] = cols[L - 2]; }
else if (MODE === '5P') { colOf[0] = Q5[0]; colOf[1] = Q5[1]; colOf[2] = Q5[2]; colOf[3] = Q5[3]; colOf[4] = Q5[4]; for (let L = 5; L < a; L++) colOf[L] = cols[L - 5]; }
else if (MODE === '3P1S') { colOf[0] = T3S[0]; colOf[1] = T3S[1]; colOf[2] = T3S[2]; colOf[3] = T3S[3]; for (let L = 4; L < a; L++) colOf[L] = cols[L - 4]; }
else if (MODE === 'P2S') { colOf[0] = P2S2[0]; colOf[1] = P2S2[1]; colOf[2] = P2S2[2]; for (let L = 3; L < a; L++) colOf[L] = cols[L - 3]; }
else if (MODE === '2P1E') { colOf[0] = P1E2[0]; colOf[1] = P1E2[1]; colOf[2] = P1E2[2]; for (let L = 3; L < a; L++) colOf[L] = cols[L - 3]; }
else { colOf[0] = S1E_[0]; colOf[1] = S1E_[1]; for (let L = 2; L < a; L++) colOf[L] = cols[L - 2]; }
if (MODE === '6P') { for (let L = 0; L < 6; L++) colOf[L] = SX6[L]; for (let L = 6; L < a; L++) colOf[L] = cols[L - 6]; }
if (MODE === '4P1S') { for (let L = 0; L < 4; L++) colOf[L] = Q4S[L]; colOf[4] = Q4S[4]; for (let L = 5; L < a; L++) colOf[L] = cols[L - 5]; }
if (MODE === '2P2S') { colOf[0] = P22S[0]; colOf[1] = P22S[1]; colOf[2] = P22S[2]; colOf[3] = P22S[3]; for (let L = 4; L < a; L++) colOf[L] = cols[L - 4]; }
if (MODE === '3S') { for (let L = 0; L < 3; L++) colOf[L] = S3_[L]; for (let L = 3; L < a; L++) colOf[L] = cols[L - 3]; }
if (MODE === '3P1E') { for (let L = 0; L < 3; L++) colOf[L] = T3E[L]; colOf[3] = T3E[3]; for (let L = 4; L < a; L++) colOf[L] = cols[L - 4]; }
if (MODE === 'P1S1E') { colOf[0] = PSE[0]; colOf[1] = PSE[1]; colOf[2] = PSE[2]; for (let L = 3; L < a; L++) colOf[L] = cols[L - 3]; }
if (MODE === '2E') { colOf[0] = E2_[0]; colOf[1] = E2_[1]; for (let L = 2; L < a; L++) colOf[L] = cols[L - 2]; }

// candidate accessor: level 0 -> l0 slice; mode-specific mid levels; else triples
const empties = [{ ys: [], sums: [] }];
const candAt = (L, i) => {
  if (L === 0) {
    if (MODE === 'T') return triples[l0[i]];
    if (MODE === 'P' || MODE === '2P' || MODE === '3P' || MODE === 'PS' || MODE === '4P' || MODE === '2P1S' || MODE === 'PE' || MODE === '5P' || MODE === '3P1S' || MODE === 'P2S' || MODE === '2P1E' || MODE === '6P' || MODE === '4P1S' || MODE === '2P2S' || MODE === '3P1E' || MODE === 'P1S1E') return pairs[l0[i]];
    if (MODE === 'S' || MODE === 'S2' || MODE === 'SE' || MODE === '3S') return singles[l0[i]];
    return empties[l0[i]]; // E
  }
  if (MODE === '2P' && L === 1) return pairs[i];
  if (MODE === '3P' && (L === 1 || L === 2)) return pairs[i];
  if (MODE === 'PS' && L === 1) return singles[i];
  if (MODE === '4P' && (L === 1 || L === 2 || L === 3)) return pairs[i];
  if (MODE === '2P1S' && L === 1) return pairs[i];
  if (MODE === '2P1S' && L === 2) return singles[i];
  if (MODE === 'S2' && L === 1) return singles[i];
  if (MODE === 'PE' && L === 1) return empties[i];
  if (MODE === '5P' && (L === 1 || L === 2 || L === 3 || L === 4)) return pairs[i];
  if (MODE === '3P1S' && (L === 1 || L === 2)) return pairs[i];
  if (MODE === '3P1S' && L === 3) return singles[i];
  if (MODE === 'P2S' && (L === 1 || L === 2)) return singles[i];
  if (MODE === '2P1E' && L === 1) return pairs[i];
  if (MODE === '2P1E' && L === 2) return empties[i];
  if (MODE === 'SE' && L === 1) return empties[i];
  if (MODE === '6P' && (L === 1 || L === 2 || L === 3 || L === 4 || L === 5)) return pairs[i];
  if (MODE === '4P1S' && (L === 1 || L === 2 || L === 3)) return pairs[i];
  if (MODE === '4P1S' && L === 4) return singles[i];
  if (MODE === '2P2S' && L === 1) return pairs[i];
  if (MODE === '2P2S' && (L === 2 || L === 3)) return singles[i];
  if (MODE === '3S' && (L === 1 || L === 2)) return singles[i];
  if (MODE === '3P1E' && (L === 1 || L === 2)) return pairs[i];
  if (MODE === '3P1E' && L === 3) return empties[i];
  if (MODE === 'P1S1E' && L === 1) return singles[i];
  if (MODE === 'P1S1E' && L === 2) return empties[i];
  if (MODE === '2E' && L === 1) return empties[i];
  return triples[i];
};
const listLen = (L) => L === 0 ? l0.length : (
  (MODE === '2P' && L === 1) ? pairs.length :
  (MODE === '3P' && (L === 1 || L === 2)) ? pairs.length :
  (MODE === 'PS' && L === 1) ? singles.length :
  (MODE === '4P' && (L === 1 || L === 2 || L === 3)) ? pairs.length :
  (MODE === '2P1S' && L === 1) ? pairs.length :
  (MODE === '2P1S' && L === 2) ? singles.length :
  (MODE === 'S2' && L === 1) ? singles.length :
  (MODE === 'PE' && L === 1) ? empties.length :
  (MODE === '5P' && (L === 1 || L === 2 || L === 3 || L === 4)) ? pairs.length :
  (MODE === '3P1S' && (L === 1 || L === 2)) ? pairs.length :
  (MODE === '3P1S' && L === 3) ? singles.length :
  (MODE === 'P2S' && (L === 1 || L === 2)) ? singles.length :
  (MODE === '2P1E' && L === 1) ? pairs.length :
  (MODE === '2P1E' && L === 2) ? empties.length :
  (MODE === 'SE' && L === 1) ? empties.length :
  (MODE === '6P' && (L === 1 || L === 2 || L === 3 || L === 4 || L === 5)) ? pairs.length :
  (MODE === '4P1S' && (L === 1 || L === 2 || L === 3)) ? pairs.length :
  (MODE === '4P1S' && L === 4) ? singles.length :
  (MODE === '2P2S' && L === 1) ? pairs.length :
  (MODE === '2P2S' && (L === 2 || L === 3)) ? singles.length :
  (MODE === '3S' && (L === 1 || L === 2)) ? singles.length :
  (MODE === '3P1E' && (L === 1 || L === 2)) ? pairs.length :
  (MODE === '3P1E' && L === 3) ? empties.length :
  (MODE === 'P1S1E' && L === 1) ? singles.length :
  (MODE === 'P1S1E' && L === 2) ? empties.length :
  (MODE === '2E' && L === 1) ? empties.length :
  triples.length);

// ---- state ----
const colSumOwner = new Int32Array(2 * m).fill(-1); // C1: y-pair-sum -> column
const rowSumOwner = new Int32Array(2 * a + 1).fill(-1); // C2: x-pair-sum -> row
const rowCnt = new Int8Array(m);
const rowSet = Array.from({ length: m }, () => []); // x's per row
const inW = new Uint8Array(N);
const wList = new Int32Array(N); let wN = 0; // placed witness points
const c2s = Array.from({ length: a }, () => []); // per-level C2 undo journal
let nodes = 0, dead = 0, witness = null;
const npScratch = new Int32Array(3 * a);
let lastCkpt = 0;

// generic column assignment apply: x = column, cand = {ys, sums}
function applyCol(x, cand) {
  const ys = cand.ys, sums = cand.sums;
  for (const s of sums) { const own = colSumOwner[s]; if (own !== -1 && own !== x) return false; }
  for (const y of ys) if (rowCnt[y] >= 3) return false;
  let np = 0;
  for (const y of ys) {
    for (const x2 of rowSet[y]) {
      const s = x + x2;
      const own = rowSumOwner[s]; if (own !== -1 && own !== y) return false;
      npScratch[np++] = s; npScratch[np++] = y;
    }
  }
  for (let i = 0; i < np; i += 2) for (let j = i + 2; j < np; j += 2) {
    if (npScratch[i] === npScratch[j] && npScratch[i + 1] !== npScratch[j + 1]) return false;
  }
  let fail = false;
  for (let k = 0; k < ys.length && !fail; k++) {
    const pt = x + a * ys[k];
    for (let i = 0; i < wN && !fail; i++) {
      const u = wList[i];
      const idx = Math.min(pt, u) * N + Math.max(pt, u);
      for (let p = pairStart[idx]; p < pairStart[idx + 1]; p += 2) {
        if (inW[pairData[p]] && inW[pairData[p + 1]]) { fail = true; break; }
      }
    }
    for (let kk = 0; kk < k && !fail; kk++) {
      const u = x + a * ys[kk];
      const idx = Math.min(pt, u) * N + Math.max(pt, u);
      for (let p = pairStart[idx]; p < pairStart[idx + 1]; p += 2) {
        if (inW[pairData[p]] && inW[pairData[p + 1]]) { fail = true; break; }
      }
    }
    inW[pt] = 1; // temp-visible to later new points; cleared below
  }
  for (let k = 0; k < ys.length; k++) inW[x + a * ys[k]] = 0; // clear temps (failure-safe)
  if (fail) return false;
  const journal = c2s[x]; journal.length = 0;
  for (const s of sums) colSumOwner[s] = x;
  for (let i = 0; i < np; i += 2) {
    const s = npScratch[i], y = npScratch[i + 1];
    journal.push(s, rowSumOwner[s]);
    rowSumOwner[s] = y;
  }
  for (const y of ys) { rowSet[y].push(x); rowCnt[y]++; const pt = x + a * y; inW[pt] = 1; wList[wN++] = pt; }
  return true;
}

function undoCol(x, cand) {
  const ys = cand.ys;
  for (const y of ys) { rowSet[y].pop(); rowCnt[y]--; inW[x + a * y] = 0; }
  wN -= ys.length;
  const journal = c2s[x];
  for (let i = journal.length - 2; i >= 0; i -= 2) rowSumOwner[journal[i]] = journal[i + 1];
  journal.length = 0;
  for (const s of cand.sums) colSumOwner[s] = -1;
}

// ---- checkpoint ----
const cur = new Int32Array(a).fill(-1);
const idxArr = new Int32Array(a + 1);
function saveCkpt(x) {
  const st = [];
  for (let k = 0; k < a; k++) st.push(cur[k]);
  fs.writeFileSync(ckptFile, JSON.stringify({ a, m, mode: MODE, pairc: PAIRC, c1: C1_, c2: C2_, sc: SC, t3: T3, ps: PS_, ec: EC, q4: Q4, p2s: P2S_, s2: S2_, pe: PE_, q5: Q5, t3s: T3S, p2s2: P2S2, p1e2: P1E2, s1e: S1E_, sx6: SX6, q4s: Q4S, p22s: P22S, s3: S3_, t3e: T3E, pse: PSE, e2: E2_, l0lo: L0LO, l0hi: L0HI, stack: st, level: x, nextIdx: idxArr[x], nodes, dead, wall: Date.now() - t0 }));
}

// ---- resume ----
let x = 0;
idxArr[0] = 0;
if (fs.existsSync(ckptFile)) {
  const ck = JSON.parse(fs.readFileSync(ckptFile, 'utf8'));
  if (ck.a === a && ck.m === m && ck.mode === MODE && ck.pairc === PAIRC && ck.c1 === C1_ && ck.c2 === C2_ && ck.sc === SC && JSON.stringify(ck.t3) === JSON.stringify(T3) && JSON.stringify(ck.ps) === JSON.stringify(PS_) && ck.ec === EC && JSON.stringify(ck.q4) === JSON.stringify(Q4) && JSON.stringify(ck.p2s) === JSON.stringify(P2S_) && JSON.stringify(ck.s2) === JSON.stringify(S2_) && JSON.stringify(ck.pe) === JSON.stringify(PE_) && JSON.stringify(ck.q5) === JSON.stringify(Q5) && JSON.stringify(ck.t3s) === JSON.stringify(T3S) && JSON.stringify(ck.p2s2) === JSON.stringify(P2S2) && JSON.stringify(ck.p1e2) === JSON.stringify(P1E2) && JSON.stringify(ck.s1e) === JSON.stringify(S1E_) && JSON.stringify(ck.sx6) === JSON.stringify(SX6) && JSON.stringify(ck.q4s) === JSON.stringify(Q4S) && JSON.stringify(ck.p22s) === JSON.stringify(P22S) && JSON.stringify(ck.s3) === JSON.stringify(S3_) && JSON.stringify(ck.t3e) === JSON.stringify(T3E) && JSON.stringify(ck.pse) === JSON.stringify(PSE) && JSON.stringify(ck.e2) === JSON.stringify(E2_) && ck.l0lo === L0LO && ck.l0hi === L0HI) {
    for (let y = 0; y < ck.level; y++) {
      const cand = candAt(y, ck.stack[y]);
      if (!applyCol(colOf[y], cand)) { fs.writeSync(2, 'RESUME FAILED at level ' + y + '\n'); process.exit(4); }
      cur[y] = ck.stack[y]; idxArr[y] = ck.stack[y] + 1;
    }
    nodes = ck.nodes || 0; dead = ck.dead || 0;
    x = ck.level;
    if (ck.nextIdx > 0) { idxArr[x] = ck.nextIdx - 1; nodes = Math.max(0, nodes - 1); }
    else idxArr[x] = ck.nextIdx;
    fs.writeSync(2, `resumed at level ${x} idx ${ck.nextIdx} nodes=${nodes} dead=${dead}\n`);
  } else fs.writeSync(2, 'checkpoint mismatch, fresh start\n');
}

// ---- iterative DFS with full backtracking ----
let found = false;
while (x >= 0) {
  if (x === a) { // complete assignment = witness (catalog-clean by construction)
    witness = [];
    for (let pp = 0; pp < N; pp++) if (inW[pp]) witness.push(pp);
    found = true; break;
  }
  const n = listLen(x);
  if (idxArr[x] >= n) {
    if (x === 0) break;
    undoCol(colOf[x - 1], candAt(x - 1, cur[x - 1])); x--; continue;
  }
  const i = idxArr[x]++;
  nodes++;
  if ((nodes & 0xFFFF) === 0) {
    const dt = Date.now() - t0;
    if (dt - lastCkpt > 15000) { lastCkpt = dt; saveCkpt(x); fs.writeSync(2, `ckpt@${dt}ms x=${x} i=${idxArr[x]} nodes=${nodes} dead=${dead}\n`); }
    if (dt > budgetMs) { saveCkpt(x); fs.writeSync(2, `BUDGET exit at ${dt}ms nodes=${nodes}\n`); process.exit(3); }
  }
  if (applyCol(colOf[x], candAt(x, i))) { cur[x] = i; x++; idxArr[x] = 0; }
  else dead++;
}

const tag = MODE === 'P' ? { pairc: PAIRC } : MODE === '2P' ? { c1: C1_, c2: C2_ } : MODE === 'S' ? { singlec: SC } : MODE === '3P' ? { t3: T3 } : MODE === 'PS' ? { ps: PS_ } : MODE === 'E' ? { emptyc: EC } : MODE === '4P' ? { q4: Q4 } : MODE === '2P1S' ? { p2s: P2S_ } : MODE === 'S2' ? { s2: S2_ } : MODE === 'PE' ? { pe: PE_ } : MODE === '5P' ? { q5: Q5 } : MODE === '3P1S' ? { t3s: T3S } : MODE === 'P2S' ? { p2s2: P2S2 } : MODE === '2P1E' ? { p1e2: P1E2 } : MODE === 'SE' ? { s1e: S1E_ } : MODE === '6P' ? { sx6: SX6 } : MODE === '4P1S' ? { q4s: Q4S } : MODE === '2P2S' ? { p22s: P22S } : MODE === '3S' ? { s3: S3_ } : MODE === '3P1E' ? { t3e: T3E } : MODE === 'P1S1E' ? { pse: PSE } : MODE === '2E' ? { e2: E2_ } : {};
if (found) {
  const pts = witness.slice().sort((u, v) => u - v);
  console.log(JSON.stringify({ a, m, mode: MODE, ...tag, found: true, witness: pts, nodes, dead, wall_ms: Date.now() - t0 }));
} else {
  console.log(JSON.stringify({ a, m, mode: MODE, ...tag, found: false, nodes, dead, wall_ms: Date.now() - t0 }));
}
try { fs.unlinkSync(ckptFile); } catch (e) {}
