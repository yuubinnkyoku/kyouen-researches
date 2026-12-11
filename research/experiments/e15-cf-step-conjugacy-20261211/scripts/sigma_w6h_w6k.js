#!/usr/bin/env node
// sigma_w6h_w6k.js — self-conjugacy witnesses in the duplicate-free families
// (Amendment 1). Both w6h (complete e18 measure, 8 cycles) and w6k (e19 walk,
// 3 cycles) have ALL-DISTINCT census λ, so by the conjugacy corollary any
// σ-conjugate partner orbit would need an equal-λ cycle: a pool witness pair
// therefore sits on ONE cycle (self-conjugate). Here we go further and verify
// the witnesses by DIRECT τ-walks, which proves same-orbit membership without
// any λ argument:
//
//   w6h: witness x = entry state (t=0), σ(x) at t=3,375,253,718, and
//        τ(σ(x)) = x — i.e. σ(x) = τ⁻¹(x) — so σ(x) is on x's orbit and the
//        cycle is self-conjugate, in one line. Since σ(x) = τ^(λ−1)(entry),
//        its recorded first-hit step gives λ = 3,375,253,719 = census λ(#2)
//        ⟹ the witnessed cycle is #2.
//   w6k: witness pair (y, σ(y)) at steps 10/5; walking from the entry e2:
//        τ^10(e2) = y and τ^5(e2) = σ(y), so both are on e2's orbit ⟹
//        self-conjugate. Signature δ = 15 (σ(e2) = τ^15(e2), verified).
//        Cycle-number attribution to #2 uses the e19 backup diffs
//        (y in the cyclesDone=2 snapshot, not in the cycle-3 diff) —
//        lane artifact, disclosed in the README.
//
// Inputs (this kit): data/w6h-assigned-steps.json (73 [state,step], complete
// e18 measure ckpt), data/w6k-assigned-steps.json (630 [state,step], e19 ckpt
// cyclesDone=3). Census λ pinned below (lane publications, audit authority).
'use strict';
const fs = require('fs');
const DATA = 'data/';

function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function tau(D, s, P, Q) {
  const a = Q > 0n ? (P + s) / Q : -((P + s) / (-Q)) - 1n;
  const P2 = a * Q - P;
  const Q2 = (D - P2 * P2) / Q;
  return [P2, Q2];
}
function sigma(D, P, Q) { const N = D - P * P; if (N % Q !== 0n) return null; const Q2 = N / Q; return Q2 > 0n ? [P, Q2] : null; }
const key = (st) => `${st[0]}/${st[1]}`;
function parseState(s) { const i = s.indexOf('/'); return [BigInt(s.slice(0, i)), BigInt(s.slice(i + 1))]; }
function branchD(sign, p, q) {
  const P = p * q, C = sign === 'pos' ? p - q : p + q, eps = sign === 'pos' ? 1n : -1n;
  return (9n * P + eps * 2n * C * C) * P;
}

let bad = 0;
function analyze(fam, D, stepsFile, lams, expect) {
  console.log(`\n=== ${fam} ===`);
  const pool = new Map(Object.entries(JSON.parse(fs.readFileSync(DATA + stepsFile, 'utf8'))));
  console.log(`pool: ${pool.size} states`);
  const s = isqrt(D);
  let nonDiv = 0;
  const wit = [];
  for (const [st, t] of pool) {
    const [P, Q] = parseState(st);
    const im = sigma(D, P, Q);
    if (!im) { nonDiv++; continue; }
    const ik = key(im);
    if (pool.has(ik)) wit.push({ x: st, t, img: ik, tImg: pool.get(ik) });
  }
  console.log(`witnesses: ${wit.length} (non-div/non-pos: ${nonDiv})`);
  // mutual pairs
  const pairs = [];
  const seen = new Set();
  for (const w of wit) {
    if (seen.has(w.x)) continue;
    const rev = wit.find(u => u.x === w.img && u.img === w.x);
    if (rev) { pairs.push(w); seen.add(w.x); seen.add(w.img); }
    else seen.add(w.x);
  }
  console.log(`mutual pairs: ${pairs.length}`);
  for (const w of pairs) {
    console.log(`  pair: x=${w.x} (t=${w.t}) <-> sigma(x)=${w.img} (t=${w.tImg}), step-sum=${Number(w.t) + Number(w.tImg)}`);
    const [xp, xq] = parseState(w.x);
    const im = sigma(D, xp, xq);
    // direct same-orbit verification: walk from the entry that reaches x
    const entries = [...pool.entries()].filter(([st, t]) => t === 0).map(([st]) => st);
    let owner = null;
    for (const e of entries) {
      let cur = parseState(e);
      for (let k = 1; k <= 15; k++) {
        cur = tau(D, s, cur[0], cur[1]);
        if (k === Number(w.t) && key(cur) === w.x) { owner = e; }
      }
    }
    if (w.t === 0) owner = w.x; // x itself is the entry
    if (!owner) { console.log(`  ERROR: no entry reaches x within 15 steps`); bad++; continue; }
    console.log(`  x is at t=${w.t} on the walk from entry ${owner}`);
    // verify sigma(x) is on the same orbit: tau^{tImg}(owner) == sigma(x)?
    let cur = parseState(owner);
    for (let k = 1; k <= 15; k++) {
      cur = tau(D, s, cur[0], cur[1]);
      if (k === Number(w.tImg) && key(cur) === w.img) {
        console.log(`  VERIFIED: tau^${w.tImg}(entry) = sigma(x) — both witnesses on ONE orbit => SELF-CONJUGATE`);
      }
    }
    if (Number(w.tImg) > 15) {
      // w6h case: sigma(x) = tau^{-1}(x): verify tau(sigma(x)) = x
      const back = tau(D, s, im[0], im[1]);
      if (key(back) === w.x) {
        console.log(`  VERIFIED: tau(sigma(x)) = x, i.e. sigma(x) = tau⁻¹(x) — same orbit => SELF-CONJUGATE`);
        const lam = BigInt(w.tImg) + 1n;
        console.log(`  sigma(x) sits at walk position lam-1; recorded step ${w.tImg} => lam = ${lam}`);
        const hit = Object.entries(lams).find(([k, v]) => BigInt(v) === lam);
        if (hit) {
          console.log(`  census match: lam = ${lam} = census lam(cycle #${hit[0]}) => witnessed cycle is #${hit[0]} (expected #${expect.cycle}) ${hit[0] === expect.cycle ? 'OK' : 'MISMATCH'}`);
          if (hit[0] !== expect.cycle) bad++;
        } else { console.log(`  census LAMBDA MISMATCH (no cycle with this lam)`); bad++; }
      } else { console.log(`  tau(sigma(x)) != x and tImg > 15: cannot verify same-orbit cheaply`); bad++; }
    } else {
      // signature at the entry: sigma(entry) = tau^delta(entry) with delta = step-sum
      const delta = Number(w.t) + Number(w.tImg);
      let cur2 = parseState(owner);
      for (let k = 1; k <= delta; k++) cur2 = tau(D, s, cur2[0], cur2[1]);
      const sigEntry = sigma(D, cur2[0], cur2[1]);
      if (sigEntry && key(sigEntry) === owner) {
        console.log(`  VERIFIED: sigma(tau^${delta}(entry)) = entry, i.e. sigma(entry) = tau^${delta}(entry) — signature delta = ${delta} at the entry`);
      } else { console.log(`  signature-at-entry check FAILED`); bad++; }
    }
  }
}
// census λ pinned from lane publications
const w6hLams = { 1: 6750659430, 2: 3375253719, 3: 6750587594, 4: 3375175611, 5: 6750570798, 6: 3375246775, 7: 6750400626, 8: 3375177199 };
const w6kLams = { 1: 18277526188, 2: 18277515380, 3: 18277772684 };
analyze('w6h (pos(8875105,825266), complete 8-cycle measure)', branchD('pos', 8875105n, 825266n), 'w6h-assigned-steps.json', w6hLams, { cycle: '2' });
analyze('w6k (neg(17305348,12046613), e19 walk 3 cycles)', branchD('neg', 17305348n, 12046613n), 'w6k-assigned-steps.json', w6kLams, { cycle: '2' });
console.log(`\nSIGMA_W6HW6K_BAD=${bad}`);
process.exit(bad ? 1 : 0);
