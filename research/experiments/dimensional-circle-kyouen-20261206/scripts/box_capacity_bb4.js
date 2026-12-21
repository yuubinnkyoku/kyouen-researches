// box_capacity_bb4.js — exact circle-4 capacity of a 3D box: complete B&B.
//   Re-implementation of the round-4 bb4 (lost in an environment reset):
//   bb3's bounds (cheap tail bound + SLICE bound with alive counting + optional
//   verified SEED lower bound) plus a SLAB-PARTITION bound:
//     for an axis-parallel partition of the box into slabs, S cap slab is a
//     circle-4-safe set of the slab sub-box, so |S cap slab| <= K_circ(slab).
//     bound = size + sum over slabs min(alive_slab, K_slab),
//     minimized over all 2- and 3-slab partitions of each axis.
//   Slab capacities come from kbox_table.json (sorted dims -> exact K_circ);
//   slabs with a zero-thickness... no: thickness >= 1 always. A slab with one
//   thin dimension (thickness 1 in an axis) is a planar grid -> k2d_table.json.
//   Missing entries degrade to no bound (sound).
//
// Usage: node box_capacity_bb4.js <catalog.json> <k2d_table.json> <kbox_table.json> [seed.json]

'use strict';
const fs = require('fs');

function main() {
  const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const k2d = fs.existsSync(process.argv[3]) ? JSON.parse(fs.readFileSync(process.argv[3], 'utf8')) : {};
  const kbox = fs.existsSync(process.argv[4]) ? JSON.parse(fs.readFileSync(process.argv[4], 'utf8')) : {};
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
  const seedFile = process.argv[5];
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

  // coordinates of each point
  const coord = Array.from({ length: N }, (_, p) => [p % a, Math.floor(p / a) % b, Math.floor(p / (a * b))]);

  // slab capacity lookup: dims [d1,d2,d3] sorted-desc -> K or Infinity
  const slabK = (d1, d2, d3) => {
    const s = [d1, d2, d3].sort((x, y) => x - y);
    if (s[0] === 0) return 0; // empty slab contributes nothing
    if (s[0] === 1) {
      const v = k2d[s[1] + 'x' + s[2]];
      return v === undefined ? Infinity : v; // planar slab
    }
    const v = kbox[s[0] + 'x' + s[1] + 'x' + s[2]];
    return v === undefined ? Infinity : v;
  };

  // bound families: (i) slices per orientation, (ii) slab partitions per orientation
  // A family = { axis, groups: [[k, K]...] } where group g = set of axis values.
  const families = [];
  const dims = [a, b, c];
  for (let o = 0; o < 3; o++) {
    const L = dims[o];
    // slice family: L slices of thickness 1
    {
      const groups = [];
      for (let v = 0; v < L; v++) {
        const d = [1, 1, 1]; d[o] = 1;
        const dd = dims.slice(); dd[o] = 1;
        groups.push({ vals: [v], K: slabK(dd[0], dd[1], dd[2]) });
      }
      families.push({ axis: o, groups });
    }
    // 2-slab and 3-slab partitions (contiguous)
    const splits2 = [];
    for (let i = 1; i <= L - 1; i++) splits2.push([[0, i], [i, L]]);
    const splits3 = [];
    for (let i = 1; i <= L - 2; i++) for (let j = i + 1; j <= L - 1; j++) splits3.push([[0, i], [i, j], [j, L]]);
    for (const sp of splits2.concat(splits3)) {
      const groups = sp.map(([lo, hi]) => {
        const dd = dims.slice(); dd[o] = hi - lo;
        const vals = []; for (let v = lo; v < hi; v++) vals.push(v);
        return { vals, K: slabK(dd[0], dd[1], dd[2]) };
      });
      families.push({ axis: o, groups });
    }
  }
  // drop families with any infinite K (sound: they never bind), precompute point->group index
  const fams = [];
  for (const f of families) {
    if (f.groups.some(g => !isFinite(g.K))) continue;
    const gOf = new Array(N);
    for (let p = 0; p < N; p++) {
      const av = coord[p][f.axis];
      gOf[p] = f.groups.findIndex(g => g.vals.includes(av));
    }
    fams.push({ gOf, Ks: f.groups.map(g => g.K), label: f.axis + ':' + f.groups.map(g => g.vals.length).join('+') });
  }

  function completes(p) {
    for (const o of byPoint[p]) if (chosen[o[0]] && chosen[o[1]] && chosen[o[2]]) return true;
    return false;
  }

  function bound(idx, size) {
    if (size + (N - idx) <= best) return false;
    // alive flags computed once
    const alive = new Array(N);
    for (let p = idx; p < N; p++) alive[p] = !completes(p);
    let bestB = N - idx;
    for (const f of fams) {
      const cnt = new Array(f.Ks.length).fill(0);
      for (let p = idx; p < N; p++) if (alive[p]) cnt[f.gOf[p]]++;
      let s = 0;
      for (let g = 0; g < f.Ks.length; g++) s += Math.min(cnt[g], f.Ks[g]);
      if (s < bestB) bestB = s;
      if (size + bestB <= best) return false;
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
    bound_families: fams.length,
    k2d_used: { 'x-slices': b + 'x' + c + ':' + k2d[b + 'x' + c], 'y-slices': a + 'x' + c + ':' + k2d[a + 'x' + c], 'z-slices': a + 'x' + b + ':' + k2d[a + 'x' + b] },
  }, null, 1));
}
main();