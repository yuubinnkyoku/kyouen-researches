#!/usr/bin/env node
// xcheck3_node.js — INDEPENDENT second implementation (Node.js) of the
// scan3 first-admissible walk, for cross-checking out-scan3.json.
// Deliberately written independently of scan3_band7.py: b-outer enumeration
// order, own integer isqrt/gcd, own rep-generation and class counting.
//
// Usage:
//   node xcheck3_node.js --from 1 --to 40000000
//   node xcheck3_node.js --from 40000001 --to 80000000
//   node xcheck3_node.js --from 80000001 --to 104291090 --final
// State (resumable): xcheck3-node-state.json (incremental per window).
// With --final, compares against out-scan3.json and writes
// out-xcheck3-node.json { allMatch, walkedM, perTarget }.
//
// REBUILD NOTE: rebuilt after environment reset (12:01Z). The pre-reset
// session log recorded walkedM 19444516, but the rebuilt run + independent
// sieve (sieve_count.js) give 19226085: the pre-reset figure was bookkeeping
// error, not a math discrepancy (all 14 target values match either way).
'use strict';
const fs = require('fs');

function isqrt(n) { // integer sqrt, own Newton implementation
  if (n < 0) throw new Error('neg');
  if (n < 2) return n;
  let x = Math.floor(Math.sqrt(n));
  while (x * x > n) x--;
  while ((x + 1) * (x + 1) <= n) x++;
  return x;
}
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }

// targets: q0 -> cap (same caps as scan3_band7.py)
const TARGETS = {
  65: 38551193, 69: 30363125, 71: 28404025, 73: 29995225, 77: 51323185,
  79: 28496845, 83: 62538325, 142: 53768450, 158: 56993690, 146: 59990450,
  138: 60726250, 130: 87991402, 154: 102646370, 166: 104291090
};

function parseArgs() {
  const a = { from: 1, to: 104291090, state: 'xcheck3-node-state.json', out: 'out-xcheck3-node.json', final: false };
  for (let i = 2; i < process.argv.length; i++) {
    if (process.argv[i] === '--from') a.from = +process.argv[++i];
    else if (process.argv[i] === '--to') a.to = +process.argv[++i];
    else if (process.argv[i] === '--state') a.state = process.argv[++i];
    else if (process.argv[i] === '--out') a.out = process.argv[++i];
    else if (process.argv[i] === '--final') a.final = true;
  }
  return a;
}

// feed the reps of M (built from its pair list) to per-q0 class counters.
// A representation (x,y) with x^2+y^2=M is generated exactly once per orbit:
//   a=0: (0,b),(0,-b)          b=0: (a,0),(-a,0)      a=b: (s,s),(s,-s),(-s,s),(-s,-s)
//   a<b: (sa,sb) all sign combos x8 (includes swapped (b,a) via signs)
function checkM(M, pairs, pending, firstAdm) {
  const q0s = Object.keys(pending).map(Number);
  if (q0s.length === 0) return;
  const counts = {}; // q0 -> Map rhoKey -> count
  for (const q of q0s) counts[q] = new Map();
  let totalReps = 0;
  for (const [a, b] of pairs) {
    totalReps += (a === 0 || b === 0 || a === b) ? 4 : 8;
    const xs = a === 0 ? [0] : [a, -a];
    const ys = b === 0 ? [0] : [b, -b];
    for (const x of xs) for (const y of ys) {
      for (const q of q0s) {
        const rx = ((x % q) + q) % q, ry = ((y % q) + q) % q;
        const key = rx * q + ry;
        const m = counts[q];
        m.set(key, (m.get(key) || 0) + 1);
      }
      if (a !== b) { // swapped (y,x)
        for (const q of q0s) {
          const rx = ((y % q) + q) % q, ry = ((x % q) + q) % q;
          const key = rx * q + ry;
          const m = counts[q];
          m.set(key, (m.get(key) || 0) + 1);
        }
      }
    }
  }
  if (totalReps < 5) return;
  for (const q of q0s) {
    for (const [key, c] of counts[q]) {
      if (c >= 5) {
        const rx = Math.floor(key / q), ry = key % q;
        if (gcd(gcd(rx, ry), q) === 1) {
          firstAdm[q] = M;
          delete pending[q];
          console.log(`  q0=${q}: first admissible M = ${M}`);
          break;
        }
      }
    }
  }
}

function main() {
  const args = parseArgs();
  const t0 = Date.now();
  let st = { firstAdmissible: {}, walkedM: 0 };
  try { st = JSON.parse(fs.readFileSync(args.state, 'utf8')); } catch (e) {}
  const firstAdm = st.firstAdmissible || {};
  let walkedM = st.walkedM || 0;
  const pending = {};
  for (const [q, cap] of Object.entries(TARGETS)) {
    if (!(q in firstAdm) && args.from <= cap) pending[q] = cap;
  }
  const WINDOW = 400000;
  let W = args.from;
  while (Object.keys(pending).length > 0 && W <= args.to) {
    const Wlo = W, Whi = Math.min(W + WINDOW - 1, args.to);
    // b-outer enumeration (independent of the python a-outer order)
    const bmax = isqrt(Whi);
    const local = new Map(); // M -> list of [a,b]
    for (let b = 0; b <= bmax; b++) {
      const b2 = b * b;
      if (b2 > Whi) break;
      // a <= b, a^2 in [Wlo-b2, Whi-b2]
      let amin = 0;
      const rlo = Wlo - b2;
      if (rlo > 0) amin = isqrt(rlo - 1) + 1;
      const amax2 = Math.min(b, isqrt(Whi - b2));
      for (let a = amin; a <= amax2; a++) {
        const M = a * a + b2;
        if (M < Wlo || M > Whi) continue;
        let l = local.get(M);
        if (!l) { l = []; local.set(M, l); }
        l.push([a, b]);
      }
    }
    const Ms = [...local.keys()].sort((x, y) => x - y);
    for (const M of Ms) {
      walkedM++;
      checkM(M, local.get(M), pending, firstAdm);
      if (Object.keys(pending).length === 0) break;
    }
    W += WINDOW;
    fs.writeFileSync(args.state, JSON.stringify({
      firstAdmissible: firstAdm, walkedM: walkedM,
      range: [args.from, W - 1], unsolved: Object.keys(pending).map(Number).sort((a, b) => a - b)
    }, null, 1));
  }
  console.log(`range [${args.from},${args.to}] done, walkedM=${walkedM} (${((Date.now() - t0) / 1000).toFixed(1)}s), unsolved=${JSON.stringify(Object.keys(pending).map(Number).sort((a, b) => a - b))}`);
  fs.writeFileSync(args.state, JSON.stringify({
    firstAdmissible: firstAdm, walkedM: walkedM,
    range: [args.from, Math.min(W - 1, args.to)], unsolved: Object.keys(pending).map(Number).sort((a, b) => a - b)
  }, null, 1));

  if (args.final) {
    // final guard: only write the comparison output on the final part
    const ref = JSON.parse(fs.readFileSync('out-scan3.json', 'utf8'));
    const perTarget = {};
    let allMatch = true;
    for (const q of Object.keys(TARGETS)) {
      const mine = firstAdm[q];
      const theirs = ref.firstAdmissible[q];
      const match = mine === theirs;
      if (!match) allMatch = false;
      perTarget[q] = { mine, scan3: theirs, match };
    }
    // walkedM cross-check against the independent sieve (out-sieve.json),
    // not a hardcoded constant (the pre-reset recorded 19444516 was wrong).
    let sieveTotal = null;
    try { sieveTotal = JSON.parse(fs.readFileSync('out-sieve.json', 'utf8')).total; } catch (e) {}
    const out = {
      allMatch: allMatch, walkedM: walkedM,
      sieveTotal: sieveTotal,
      walkedMMatchesSieve: sieveTotal === null ? null : walkedM === sieveTotal,
      perTarget: perTarget,
      unsolved: Object.keys(pending).map(Number).sort((a, b) => a - b)
    };
    fs.writeFileSync(args.out, JSON.stringify(out, null, 1) + '\n');
    console.log(`FINAL: allMatch=${allMatch} walkedM=${walkedM} (sieve ${sieveTotal}: ${out.walkedMMatchesSieve})`);
  }
}
main();
