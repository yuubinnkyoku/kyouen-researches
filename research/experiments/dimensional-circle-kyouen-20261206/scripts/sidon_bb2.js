// sidon_bb2.js — sidon_bb.js + two additive, soundness-preserving changes for the
// d=6 exact run:
//   (1) BEST_INIT env: initialize `best` to a VERIFIED lower-bound witness size
//       (seed set given by SEED env as comma-separated integers, must contain 0
//        and be pair-sum-distinct in Z^d — verified by this script at startup and
//        independently in Python before any result is published). The pruning rule
//       `chosen + alive <= best => prune` stays exactly as published; a valid
//       lower-bound initialization only prunes branches that cannot EXCEED the
//       seed, so the search remains complete for the true maximum, and if nothing
//       larger exists the reported best/best_set is the verified seed.
//   (2) progress log on stderr every PROG_MS ms (nodes, best, elapsed) so the
//       long d=6 run can be monitored.
// Everything else (branching, alive recomputation, counting bound, modes) is
// byte-identical in logic to the published sidon_bb.js.
'use strict';

function coordOf(x, d) { return Array.from({ length: d }, (_, i) => (x >> i) & 1); }

function diffKey(u) {
  let a = '', b = '';
  for (let i = 0; i < u.length; i++) { a += u[i] + ','; b += (-u[i]) + ','; }
  return a > b ? a : b;
}

function sumKey(p, q) {
  let s = '';
  for (let i = 0; i < p.length; i++) s += (p[i] + q[i]) + ',';
  return s;
}

function main() {
  const d = parseInt(process.argv[2], 10);
  const mode = process.argv[3] || 'max';
  const TARGET = parseInt(process.env.TARGET || '0', 10);
  const N = 1 << d;
  const pts = Array.from({ length: N }, (_, x) => coordOf(x, d));
  const diffClassCount = (Math.pow(3, d) - 1) / 2;
  const countingBound = Math.floor((1 + Math.sqrt(4 * Math.pow(3, d) - 3)) / 2);

  // ---- (1) BEST_INIT / SEED handling --------------------------------------
  let best = 0, bestSet = null;
  const seedEnv = process.env.SEED || '';
  const bestInit = parseInt(process.env.BEST_INIT || '0', 10);
  if (bestInit > 0) {
    if (!seedEnv) throw new Error('BEST_INIT requires SEED');
    const seed = seedEnv.split(',').map(s => parseInt(s, 10));
    if (seed[0] !== 0) throw new Error('SEED must contain 0 first (WLOG)');
    // verify the seed with the PROVED criterion: all pair sums distinct
    const seen = new Set();
    for (let i = 0; i < seed.length; i++)
      for (let j = i + 1; j < seed.length; j++) {
        const k = sumKey(pts[seed[i]], pts[seed[j]]);
        if (seen.has(k)) throw new Error('SEED has a repeated pair sum — invalid');
        seen.add(k);
      }
    if (seed.length !== bestInit) throw new Error('BEST_INIT != SEED length');
    best = bestInit; bestSet = seed.slice();
    console.error('seed verified: |S|=' + best + ' pair sums ' + seen.size + ' all distinct');
  }

  let nodes = 0;
  const t0 = Date.now();
  let found = null;
  const PROG_MS = parseInt(process.env.PROG_MS || '60000', 10);
  let lastLog = 0;

  function rec(chosen, used, idx) {
    nodes++;
    if (mode === 'find' && found) return;
    const now = Date.now();
    if (now - lastLog >= PROG_MS) {
      lastLog = now;
      console.error('prog nodes=' + nodes + ' best=' + best + ' chosen=' + chosen.length + ' t=' + ((now - t0) / 1000 | 0) + 's');
    }
    const alive = [];
    for (let q = idx; q < N; q++) {
      let ok = true;
      for (const c of chosen) {
        const u = pts[q].map((x, i) => x - pts[c][i]);
        if (used.has(diffKey(u))) { ok = false; break; }
      }
      if (ok) alive.push(q);
    }
    if (chosen.length + alive.length <= best) return;
    if (alive.length === 0) { if (chosen.length > best) { best = chosen.length; bestSet = chosen.slice(); } return; }
    const q = alive[0];
    const used2 = new Set(used);
    for (const c of chosen) used2.add(diffKey(pts[q].map((x, i) => x - pts[c][i])));
    chosen.push(q);
    if (chosen.length > best) {
      best = chosen.length; bestSet = chosen.slice();
      console.error('new best=' + best + ' at t=' + ((Date.now() - t0) / 1000 | 0) + 's nodes=' + nodes);
      if (mode === 'find' && best >= TARGET) found = bestSet.slice();
    }
    rec(chosen, used2, q + 1);
    chosen.pop();
    rec(chosen, used, q + 1);
  }

  rec([0], new Set(), 1); // WLOG 0 in S

  console.log(JSON.stringify({
    d, N, mode, target: TARGET, diff_class_count: diffClassCount,
    counting_bound: countingBound, nodes, wall_ms: Date.now() - t0,
    best, best_set: (mode === 'find' && found) ? found : bestSet,
    seed_init: bestInit,
  }, null, 1));
}
main();
