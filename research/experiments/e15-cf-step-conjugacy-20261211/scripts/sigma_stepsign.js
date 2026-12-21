#!/usr/bin/env node
// sigma_stepsign.js — σ-image step-sum signature analysis for w6j (Amendment 1, 2026-12-11)
//
// Proposition (step-sum signature). Let (A,B) be a σ-conjugate cycle pair
// (B = σ(A), common length λ) with walk entry states e_A, e_B (step 0 of each
// cycle's walk). Since στ = τ⁻¹σ (from τστσ = id), for x = τ^t(e_A):
//   σ(x) = τ^(−t)(σ(e_A)), and σ(e_A) = τ^s(e_B) for a unique s ∈ [0,λ),
//   hence  step_B(σ(x)) ≡ s − t (mod λ), i.e.  t + step(σ(x)) ≡ s (mod λ).
// The same holds for a σ-self-conjugate orbit (B = A). The constant s is the
// step-sum signature of the pair relative to the two entry states.
// Witnesses (assigned states x with σ(x) also assigned) therefore show a
// CONSTANT step-sum mod λ, and the constant identifies the pairing WITHOUT
// needing the per-cycle partition of the pool.
//
// Inputs (all in this kit): data/w6j-assigned-steps.json (1050 [state, step]
// pairs = the completed e18 measure ckpt, cycles 1..18, hash order),
// data/w6j-S{1..10}.txt (per-cycle assigned sets from ckpt backup diffs).
// λ table below is pinned from the w6j measure lane census
// (pub-w6j/data/w6j-cycle-census.jsonl, 18 cycles, 14 distinct, audit authority).
'use strict';
const fs = require('fs');
const DATA = 'data/';

function sigma(D, P, Q) { const N = D - P * P; if (N % Q !== 0n) return null; const Q2 = N / Q; return Q2 > 0n ? [P, Q2] : null; }
const key = (st) => `${st[0]}/${st[1]}`;
function parseState(s) { const i = s.indexOf('/'); return [BigInt(s.slice(0, i)), BigInt(s.slice(i + 1))]; }
function branchD(sign, p, q) {
  const P = p * q, C = sign === 'pos' ? p - q : p + q, eps = sign === 'pos' ? 1n : -1n;
  return (9n * P + eps * 2n * C * C) * P;
}
const D = branchD('neg', 2992580n, 1533781n); // w6j branch key neg(2992580,1533781)

// w6j census λ (pinned; source: pub-w6j/data/w6j-cycle-census.jsonl)
const lamOf = { 1: 2128517724, 2: 2128548664, 3: 2128560400, 4: 2128464724,
  5: 2128455288, 6: 2128387404, 7: 2128473158, 8: 2128515916, 9: 2128515916,
  10: 2128495658, 11: 2128469614, 12: 2128446662, 13: 2128495658,
  14: 2128446662, 15: 2128469614, 16: 2128425336, 17: 2128436532, 18: 2128440132 };

const stepMap = new Map(Object.entries(JSON.parse(fs.readFileSync(DATA + 'w6j-assigned-steps.json', 'utf8'))));
const cyc = {};
for (let k = 1; k <= 10; k++) cyc[k] = new Set(fs.readFileSync(`${DATA}w6j-S${k}.txt`, 'utf8').split('\n').filter(Boolean));
const cycOf = new Map();
for (let k = 1; k <= 10; k++) for (const st of cyc[k]) cycOf.set(st, k);

let nonDiv = 0;
const witnesses = [];
for (const [st, t] of stepMap) {
  const [P, Q] = parseState(st);
  const im = sigma(D, P, Q);
  if (!im) { nonDiv++; continue; }
  const ik = key(im);
  if (stepMap.has(ik)) witnesses.push({ x: st, t, img: ik, tImg: stepMap.get(ik), cycX: cycOf.get(st) ?? null, cycImg: cycOf.get(ik) ?? null });
}
console.log(`total assigned: ${stepMap.size}, sigma non-positive/non-div: ${nonDiv}, witnesses (sigma(x) in assigned): ${witnesses.length}`);

// VALIDATION on the known consecutive duplicate pair #8/#9
const lam89 = BigInt(lamOf[8]);
for (const [a, b] of [[8, 9], [9, 8]]) {
  const w = witnesses.filter(w => w.cycX === a && w.cycImg === b);
  const sums = w.map(w => (BigInt(w.t) + BigInt(w.tImg)) % lam89);
  console.log(`VALIDATION #${a}->#${b}: ${w.length} witnesses, sums mod lam: ${sums.map(String).join(', ')}, constant: ${sums.length && sums.every(v => v === sums[0]) ? 'YES s=' + sums[0] : 'NO'}`);
}

// intra-cycle witnesses (self-conjugate) within cycles 1..10
console.log('\nIntra-cycle witnesses (cycles 1..10, self-conjugate signature):');
for (let k = 1; k <= 10; k++) {
  const w = witnesses.filter(w => w.cycX === k && w.cycImg === k);
  if (w.length) {
    const L = BigInt(lamOf[k]);
    const sums = w.map(x => (BigInt(x.t) + BigInt(x.tImg)) % L);
    console.log(`  #${k}: ${w.length} witnesses, sums mod lam ${sums.every(v => v === sums[0]) ? 'CONSTANT ' + sums[0] : 'varies: ' + sums.map(String).join(',')}`);
  }
}

// other cross-cycle witnesses within 1..10 (besides 8/9)
console.log('\nOther cross-cycle witnesses (cycles 1..10, besides #8/#9):');
let any = false;
for (let a = 1; a <= 10; a++) for (let b = 1; b <= 10; b++) {
  if (a === b || (a === 8 && b === 9) || (a === 9 && b === 8)) continue;
  const w = witnesses.filter(x => x.cycX === a && x.cycImg === b);
  if (w.length) { console.log(`  #${a}->#${b}: ${w.length}`); any = true; }
}
if (!any) console.log('  (none)');

// POOL: cycles 11..18 (unpartitioned) — cluster step sums mod candidate λ
const pool = witnesses.filter(w => w.cycX === null && w.cycImg === null);
console.log(`\nPOOL witnesses (cycles #11..#18, no partition): ${pool.length}`);
const candLams = [...new Set([11, 12, 13, 14, 15, 16, 17, 18].map(k => lamOf[k]))];
for (const L of candLams) {
  const LB = BigInt(L);
  const groups = new Map();
  for (const w of pool) {
    const sm = ((BigInt(w.t) + BigInt(w.tImg)) % LB).toString();
    groups.set(sm, (groups.get(sm) ?? 0) + 1);
  }
  const entries = [...groups.entries()].sort((a, b) => b[1] - a[1]);
  console.log(`  lam=${L}: ${entries.map(([sm, n]) => `sum=${sm}:${n}`).join(' ')}`);
}
// Sequential attribution of pool witnesses. (11,15) and (12,14) are
// pool-internal (both members unpartitioned); their λ values are unique to the
// pair, so a >=3-witness constant cluster mod the pair λ attributes those
// witnesses to the pair. #17/#18 have globally unique λ: a cluster among the
// remaining witnesses witnesses self-conjugacy (σ(#17) has length λ17 and the
// only λ17 cycle is #17 itself). (10,13) is DECIDED BY DIRECT COUNT: #10 is
// partitioned, so cluster views mod λ(10) only re-display other pairs'
// absolute sums and must not be used for attribution.
console.log('\nSequential pool-witness attribution:');
const attributed = new Set();
const attrAt = (L, label, selfConj) => {
  const LB = BigInt(L);
  const groups = new Map();
  for (const w of pool) {
    if (attributed.has(w)) continue;
    const sm = ((BigInt(w.t) + BigInt(w.tImg)) % LB).toString();
    groups.set(sm, (groups.get(sm) ?? 0) + 1);
  }
  const best = [...groups.entries()].sort((a, b) => b[1] - a[1])[0];
  if (best && best[1] >= 3) {
    for (const w of pool) {
      if (attributed.has(w)) continue;
      if (((BigInt(w.t) + BigInt(w.tImg)) % LB).toString() === best[0]) attributed.add(w);
    }
    console.log(`  ${label}: ${best[1]} witnesses, signature s=${best[0]} mod ${L} => ${selfConj ? 'SELF-CONJUGATE witnessed' : 'conjugate pair witnessed'}`);
    return best[1];
  }
  console.log(`  ${label}: no >=3 cluster among unattributed => NOT witnessed (absence is not proof)`);
  return 0;
};
attrAt(lamOf[11], 'pair (11,15) [lam unique to pair]', false);
attrAt(lamOf[12], 'pair (12,14) [lam unique to pair]', false);
attrAt(lamOf[17], 'cycle #17 [globally unique lam]', true);
attrAt(lamOf[18], 'cycle #18 [globally unique lam]', true);

// #10 <-> pool (the (10,13) duplicate pair direct test)
console.log('\n#10 <-> pool cross witnesses (candidate pair (10,13), decisive):');
const w10pool = witnesses.filter(w => (w.cycX === 10 && w.cycImg === null) || (w.cycX === null && w.cycImg === 10));
console.log(`  count: ${w10pool.length} => ${w10pool.length === 0 ? 'UNDETERMINED (absence is not proof)' : 'witnessed'}`);

const remaining = pool.filter(w => !attributed.has(w)).length;
console.log(`\nPool accounting: ${pool.length} total, ${attributed.size} attributed, ${remaining} unattributed ${remaining === 0 ? '(fully explained)' : '(UNEXPLAINED witnesses present)'}`);
let bad = remaining === 0 && w10pool.length === 0 ? 0 : 1;
console.log(`SIGMA_STEPSIGN_BAD=${bad}`);
process.exit(bad ? 1 : 0);
