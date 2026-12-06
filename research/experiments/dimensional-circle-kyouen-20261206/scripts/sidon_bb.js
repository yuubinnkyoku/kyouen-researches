// sidon_bb.js — exact maximum Sidon sets (circle-4 safe sets) in the hypercube {0,1}^d.
//
// By the Sidon characterization (proved in the experiment README; machine-checked by
// hypercube_theorem_check.js):
//   S in {0,1}^d is circle-4 safe  <=>  all pairwise sums p_i + p_j (i<j) are distinct
//   <=> all pairwise differences are distinct up to sign (Sidon / B_2 set in (Z^d,+)).
//
// Search: complete branch-and-bound over subsets.
//   * WLOG 0 in S: XOR-translation x -> x XOR s maps any set to one containing 0 and
//     preserves difference distinctness up to per-coordinate sign (and pair-sum
//     distinctness: coordinate sums are preserved by flipping both summands).
//   * Branch on the first "alive" candidate q (>= idx): alive iff for every chosen c,
//     the difference class of (q - c) is fresh.  Points before q are either decided
//     or not alive (they can never be added in this branch since chosen only grows).
//   * Bound: |S| + |alive| <= best  => prune.  (alive is recomputed exactly at each node,
//     so this bound is sound: any completion only draws from the alive set.)
//   * Global difference-count bound: |S|(|S|-1) <= 3^d - 1.
//
// Modes:
//   node sidon_bb.js <d> <mode>
//     mode = "max"     : find the exact maximum (complete search) + one witness
//     mode = "find"    : find a Sidon set of size >= TARGET (stop at first), TARGET from env
// Outputs JSON to stdout.

'use strict';

function coordOf(x, d) { return Array.from({ length: d }, (_, i) => (x >> i) & 1); }

// canonical class of difference vector u: the lex-max of u and -u as strings
function diffKey(u) {
  let a = '', b = '';
  for (let i = 0; i < u.length; i++) { a += u[i] + ','; b += (-u[i]) + ','; }
  return a > b ? a : b;
}

function main() {
  const d = parseInt(process.argv[2], 10);
  const mode = process.argv[3] || 'max';
  const TARGET = parseInt(process.env.TARGET || '0', 10);
  const N = 1 << d;
  const pts = Array.from({ length: N }, (_, x) => coordOf(x, d));
  const diffClassCount = (Math.pow(3, d) - 1) / 2;
  const countingBound = Math.floor((1 + Math.sqrt(4 * Math.pow(3, d) - 3)) / 2);

  let best = 0, bestSet = null, nodes = 0;
  const t0 = Date.now();
  let found = null;

  function rec(chosen, used, idx) {
    nodes++;
    if (mode === 'find' && found) return;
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
  }, null, 1));
}
main();
