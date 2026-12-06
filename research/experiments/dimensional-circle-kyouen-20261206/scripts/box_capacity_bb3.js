// box_capacity_bb3.js — exact circle-4 capacity of a 3D box: complete B&B with
//   (i)  the cheap bound        size + (N - idx) <= best  => prune,
//   (ii) the SLICE bound: for any axis-parallel plane Pi, S cap Pi is a circle-4-safe
//        set on the planar grid Pi cap box (every planar forbidden quad of that grid
//        is also a 3D forbidden quad), so |S cap Pi| <= K_2D(dims of the slice grid).
//        bound = size + min over orientations of sum over slices min(alive, K_2D(slice)),
//        where alive = unprocessed points not currently completing a forbidden quad.
//   (iii) an optional SEED lower bound (argv[4] = seed JSON {witness:[ids]}), verified
//        against the full catalog before use (any quad fully inside the seed aborts).
//        With a seed of size s the search proves capacity in [s, ..]; complete either way.
//
// K_2D table (argv[3]) is a JSON {"axb":K,...} from planar_capacity.js; missing
// entries (e.g. 2x2) make the slice bound degenerate to no bound (sound).
//
// Usage: node box_capacity_bb3.js <catalog.json> <k2d_table.json> [seed.json]

'use strict';
const fs = require('fs');

function main() {
  const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const k2d = process.argv[3] && fs.existsSync(process.argv[3])
    ? JSON.parse(fs.readFileSync(process.argv[3], 'utf8')) : {};
  const [a, b, c] = cat.box;
  const N = cat.n_points;
  const quads = cat.quads;
  const byPoint = Array.from({ length: N }, () => []);
  for (const q of quads) for (let i = 0; i < 4; i++) byPoint[q[i]].push(q.filter((_, j) => j !== i));
  const chosen = new Array(N).fill(false);
  let best = 0, bestSet = null, nodes = 0;
  const t0 = Date.now();

  // optional verified seed
  let seedInfo = null;
  const seedFile = process.argv[4];
  if (seedFile) {
    const seed = JSON.parse(fs.readFileSync(seedFile, 'utf8'));
    const S = new Set(seed.witness);
    if (S.size !== seed.witness.length) throw new Error('seed has duplicates');
    for (const p of seed.witness) if (p < 0 || p >= N) throw new Error('seed point out of range');
    for (const q of quads) {
      let cnt = 0; for (const x of q) if (S.has(x)) cnt++;
      if (cnt >= 4) throw new Error('SEED UNSAFE: quad ' + JSON.stringify(q));
    }
    best = S.size; bestSet = seed.witness.slice();
    seedInfo = { size: S.size, file: seedFile };
  }

  // slice structures: orientation o gives slice index of each point and per-slice K
  const sliceOf = [new Array(N), new Array(N), new Array(N)];
  for (let p = 0; p < N; p++) {
    const x = p % a, y = Math.floor(p / a) % b, z = Math.floor(p / (a * b));
    sliceOf[0][p] = x;   // x-slices: grid b x c
    sliceOf[1][p] = y;   // y-slices: grid a x c
    sliceOf[2][p] = z;   // z-slices: grid a x b
  }
  const sliceK = [
    Array.from({ length: a }, () => k2d[b + 'x' + c]),
    Array.from({ length: b }, () => k2d[a + 'x' + c]),
    Array.from({ length: c }, () => k2d[a + 'x' + b]),
  ];
  const sliceCount = [a, b, c];

  function completes(p) {
    for (const o of byPoint[p]) if (chosen[o[0]] && chosen[o[1]] && chosen[o[2]]) return true;
    return false;
  }

  function bound(idx, size) {
    if (size + (N - idx) <= best) return false;
    let bestB = Infinity;
    for (let o = 0; o < 3; o++) {
      const alive = new Array(sliceCount[o]).fill(0);
      for (let p = idx; p < N; p++) if (!completes(p)) alive[sliceOf[o][p]]++;
      let s = 0;
      for (let sI = 0; sI < sliceCount[o]; sI++) s += Math.min(alive[sI], sliceK[o][sI]);
      if (s < bestB) bestB = s;
    }
    return size + bestB > best;
  }

  function rec(idx, size) {
    nodes++;
    if (!bound(idx, size)) return;
    if (idx >= N) return;
    if (!completes(idx)) {
      chosen[idx] = true;
      if (size + 1 > best) { best = size + 1; bestSet = chosen.map((v, i) => v ? i : -1).filter(i => i >= 0); }
      rec(idx + 1, size + 1);
      chosen[idx] = false;
    }
    rec(idx + 1, size);
  }
  rec(0, 0);
  console.log(JSON.stringify({
    box: cat.box, n_points: N, n_forbidden_quads: quads.length,
    capacity: best, witness: bestSet, nodes, wall_ms: Date.now() - t0, complete: true,
    seed: seedInfo,
    k2d_used: { 'x-slices': b + 'x' + c + ':' + k2d[b + 'x' + c], 'y-slices': a + 'x' + c + ':' + k2d[a + 'x' + c], 'z-slices': a + 'x' + b + ':' + k2d[a + 'x' + b] },
  }, null, 1));
}
main();
