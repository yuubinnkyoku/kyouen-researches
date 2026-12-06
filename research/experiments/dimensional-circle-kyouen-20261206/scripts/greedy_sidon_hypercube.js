// greedy_sidon_hypercube.js — randomized-greedy search for large Sidon (circle-4 safe)
// sets in the hypercube {0,1}^6, to raise the a(6) lower bound before the
// complete B&B (sidon_bb.js) run.
//
// Safety criterion used (PROVED in the experiment README, machine-checked):
//   S safe  <=>  all pairwise sums p_i + p_j (i<j) distinct in Z^6
//            <=>  all pairwise difference classes (up to sign) distinct.
// This script only uses that criterion; the final witness is re-verified
// independently (pair-sum distinctness + coplanarity rank check in Python).
//
// Usage: node greedy_sidon_hypercube.js <d> <restarts> [seedBase]
// Output: JSON to stdout (best set found, encoded as integers, bit i = coord i).
'use strict';

function coordOf(x, d) { return Array.from({ length: d }, (_, i) => (x >> i) & 1); }

// deterministic PRNG (mulberry32) so runs are reproducible
function mulberry32(a) {
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// pair-sum key in Z^d (PROVED criterion)
function sumKey(p, q) {
  let s = '';
  for (let i = 0; i < p.length; i++) s += (p[i] + q[i]) + ',';
  return s;
}

function main() {
  const d = parseInt(process.argv[2], 10) || 6;
  const restarts = parseInt(process.argv[3], 10) || 200;
  const seedBase = parseInt(process.argv[4], 10) || 1;
  const N = 1 << d;
  const pts = Array.from({ length: N }, (_, x) => coordOf(x, d));

  let best = null;
  const t0 = Date.now();
  for (let r = 0; r < restarts; r++) {
    const rnd = mulberry32(seedBase + r * 7919);
    // random order of candidates; WLOG 0 in S (XOR-translation invariance)
    const order = Array.from({ length: N }, (_, i) => i);
    for (let i = N - 1; i > 0; i--) { const j = (rnd() * (i + 1)) | 0; const t = order[i]; order[i] = order[j]; order[j] = t; }
    if (order[0] !== 0) { const k = order.indexOf(0); order[k] = order[0]; order[0] = 0; }
    const chosen = [0];
    const used = new Set();
    for (let oi = 1; oi < N; oi++) {
      const q = order[oi];
      const pq = pts[q];
      let ok = true;
      const ks = [];
      for (const c of chosen) {
        const k = sumKey(pts[c], pq);
        if (used.has(k)) { ok = false; break; }
        ks.push(k);
      }
      if (ok) { for (const k of ks) used.add(k); chosen.push(q); }
    }
    if (!best || chosen.length > best.length) best = chosen.slice();
    // early exit if we hit the counting bound
    if (best.length >= Math.floor((1 + Math.sqrt(4 * Math.pow(3, d) - 3)) / 2)) break;
  }

  // verify the best set with the pair-sum criterion (self-check)
  const vs = new Set();
  let collisions = 0;
  for (let i = 0; i < best.length; i++)
    for (let j = i + 1; j < best.length; j++) {
      const k = sumKey(pts[best[i]], pts[best[j]]);
      if (vs.has(k)) collisions++;
      vs.add(k);
    }

  console.log(JSON.stringify({
    d, N, restarts, seed_base: seedBase,
    wall_ms: Date.now() - t0,
    best_size: best.length, best_set: best,
    pair_sums: vs.size, expected_pair_sums: best.length * (best.length - 1) / 2,
    collisions,
    criterion_self_check: collisions === 0,
  }, null, 1));
}
main();
