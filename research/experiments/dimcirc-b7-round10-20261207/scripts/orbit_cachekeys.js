// orbit_cachekeys.js -- sliceConfigs cache-key replay over v5 orbit representatives.
//
// For a decision run of decide_2bm_v5.js on B(2,b,m) with target T, the driver
// enumerates arrangements, keeps the sigma-canonical half, and (SYM_REDUCE=1)
// processes only one representative per V4-isometry orbit.  Each processed
// representative calls sliceConfigs twice:
//
//   c0list = sliceConfigs(p0, cap0),  cap0 = Uy - minColPairs(n1)
//   c1list = sliceConfigs(p1, cap1),  cap1 = Uy - minColPairs(n0)
//
// sliceConfigs caches by key `pattern|cap` (in-memory only).  This tool
// replays the representative list (via symmetry_orbits.js, exact same
// generator + orbit rule) and reports, in processing order, which cache keys
// are new (cache miss -> full DFS generation) vs reused.  Use it to
// estimate decision-run cost by distinct-key count instead of representative
// count, and to quantify driver-restart overhead (all keys still needed by
// remaining representatives must be regenerated).
//
// Usage: node orbit_cachekeys.js <b> <m> <T> <outfile.json> [--summary]
//   --summary: omit per-representative rows, emit sorted distinct key lists
//              instead (full rows are regenerable deterministically by
//              rerunning without --summary).
// Spawns: node symmetry_orbits.js <b> <m> <T> --first 1000000   (same dir)
'use strict';
const { execFileSync } = require('child_process');
const path = require('path');

const b = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const T = parseInt(process.argv[4], 10);
const outFile = process.argv[5];
const summaryOnly = process.argv.includes('--summary');
if (!(b && m && T && outFile)) {
  console.error('usage: node orbit_cachekeys.js <b> <m> <T> <outfile.json>');
  process.exit(2);
}
const Uy = 2 * m - 3;
// exact replica of decide_2bm_v5.js minColPairs
function minColPairs(k) {
  if (k <= m) return 0;
  if (k <= 2 * m) return k - m;
  return (k - m) + (k - 2 * m);
}

const raw = execFileSync('node', [
  path.join(__dirname, 'symmetry_orbits.js'), String(b), String(m), String(T), '--first', '1000000'
], { maxBuffer: 256 * 1024 * 1024 }).toString();
const orb = JSON.parse(raw);
const reps = (orb.first || []).filter(e => e.role === 'REPRESENTATIVE');
if (reps.length !== orb.representatives) {
  console.error('representative count mismatch: listed ' + reps.length + ' expected ' + orb.representatives);
  process.exit(1);
}

const seen0 = new Set(), seen1 = new Set();
const rows = [];
reps.forEach((r, idx) => {
  const arr = r.type.split('').map(Number);
  const p0 = arr.slice(0, b).join(''), p1 = arr.slice(b).join('');
  const n0 = arr.slice(0, b).reduce((s, v) => s + v, 0);
  const n1 = arr.slice(b).reduce((s, v) => s + v, 0);
  const cap0 = Uy - minColPairs(n1), cap1 = Uy - minColPairs(n0);
  const k0 = p0 + '|' + cap0, k1 = p1 + '|' + cap1;
  const miss0 = !seen0.has(k0), miss1 = !seen1.has(k1);
  seen0.add(k0); seen1.add(k1);
  rows.push({ rep: idx + 1, yield: r.yield, type: r.type, c0_key: k0, c0_new: miss0, c1_key: k1, c1_new: miss1 });
});

const out = {
  box: [2, b, m], target: T,
  tool: 'orbit_cachekeys.js v1 (spawns symmetry_orbits.js, replicates decide_2bm_v5.js sliceConfigs keys)',
  note: 'c0_new/c1_new = sliceConfigs cache miss at this representative in processing order (in-memory cache, empty at driver start)',
  total_yields: orb.total_yields, kept: orb.kept, representatives: orb.representatives,
  distinct_c0_keys: seen0.size, distinct_c1_keys: seen1.size,
  ...(summaryOnly
    ? { summary_only: true,
        rows_omitted_note: 'per-representative rows omitted; regenerate by rerunning without --summary (deterministic)',
        c0_keys: Array.from(seen0).sort(), c1_keys: Array.from(seen1).sort() }
    : { rows })
};
require('fs').writeFileSync(outFile, JSON.stringify(out, null, 1) + '\n');
console.log('box(2,' + b + ',' + m + ') T=' + T + ': reps=' + reps.length +
  ' distinct_c0_keys=' + seen0.size + ' distinct_c1_keys=' + seen1.size +
  (summaryOnly ? ' [summary]' : '') + ' -> ' + outFile);
