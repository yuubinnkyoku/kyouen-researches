// phase2c.js — COMPLETE 2-move (4-edit) witness surgery driver.
// Covers every 48-stone config C2 = seed - {r1,r2} + {s1,s2} (s1 != s2, both
// empty in seed) that is reachable by two SEQUENTIALLY SAFE moves: phase 1'
// enumerates every safe first move (r1 out, s1 in) over ALL empty cells s1
// (no target-blocking requirement), computing the exact uncovered set U1
// (which includes every cell that is unblocked in C1); phase 2' searches
// second moves (r2 out, s2 in) where s2 must lie in the exact intersection of
// per-target help sets. verifyConfig is the final decider for every surviving
// candidate. Exact integer arithmetic.
'use strict';
const path = require('path');
const fs = require('fs');
const { loadStones, curvesThrough, uncoveredMove, prep } = require(path.join(__dirname, 'surgery.js'));
const S = require(path.join(__dirname, 'sat.js'));

const w = 7, m = 28, q = 7;

function phase1c(stones, t) {
  const P = prep(w, m, q, stones, t);
  const out = [];
  for (let sx = 0; sx < m; sx++)
    for (let sy = 0; sy < w; sy++) {
      if (P.stoneSet.has(sx + ',' + sy)) continue;
      const s = [sx, sy];
      const cs = curvesThrough(stones, s);
      const sevenc = [...cs.values()].filter((c) => c.stones.length === q - 1);
      for (let r = 0; r < stones.length; r++) {
        if (!sevenc.every((c) => c.stones.includes(r))) continue;
        const u = uncoveredMove(P, r, s);
        out.push({ r1: stones[r], s1: s, U1: u.uncovered, surv: u.survivors, new7: u.new7 });
      }
    }
  return out;
}

function phase2cone(stones, t, nm) {
  const C1 = stones.map((p) => (p[0] === nm.r1[0] && p[1] === nm.r1[1] ? [nm.s1[0], nm.s1[1]] : p));
  const c1Set = new Set(C1.map((p) => p.join(',')));
  const tKey = t.join(',');
  const tOcc1 = c1Set.has(tKey);
  const tStoneIdx = C1.findIndex((p) => p[0] === t[0] && p[1] === t[1]);
  // targets: uncovered cells of C1 (t included iff unblocked in C1)
  const targets = nm.U1.map((p) => [p[0], p[1]]);
  for (const c of targets) if (tOcc1 && c.join(',') === tKey) throw new Error('t in U1 despite occupied');
  // help sets: exact necessary condition — s2 must lie on a (q-2)-stone curve of
  // C1 through EVERY target (or be the target itself, occupying it)
  let inter = null;
  for (const c of targets) {
    const help = new Map();
    if (!c1Set.has(c.join(','))) help.set(c.join(','), []); // occupy c itself
    for (const cu of curvesThrough(C1, c).values()) {
      if (cu.stones.length !== q - 2) continue;
      for (let y = 0; y < w; y++)
        for (let x = 0; x < m; x++) {
          const on = cu.type === 'line' ? S.onLine(cu.co, x, y) : S.onCircle(cu.co, x, y);
          if (!on || c1Set.has(x + ',' + y)) continue;
          const k = x + ',' + y;
          if (!help.has(k)) help.set(k, []);
          help.get(k).push(cu);
        }
    }
    const keys = new Set(help.keys());
    inter = inter === null ? keys : new Set([...inter].filter((k) => keys.has(k)));
    if (inter.size === 0) return { s2cand: 0, results: [], nmove: 0 };
  }
  if (inter === null) inter = new Set(); // no targets: config already witness? (handled by caller)
  // exact move-evaluation core on C1 (built once per near-miss)
  const P1 = prep(w, m, q, C1, t);
  const results = [];
  let s2cand = 0, nmove = 0;
  for (const s2k of inter) {
    const [sx, sy] = s2k.split(',').map(Number);
    const s2 = [sx, sy];
    const cs2 = curvesThrough(C1, s2);
    const sevenc = [...cs2.values()].filter((c) => c.stones.length === q - 1);
    if (sevenc.length === 0) continue; // r2-pos would remain unblocked
    let rOk = new Set(sevenc[0].stones);
    for (const c of sevenc) rOk = new Set([...rOk].filter((i) => c.stones.includes(i)));
    s2cand++;
    for (const r2 of rOk) {
      // rare special case: removing a stone that occupies the (former) target
      // cell — uncoveredMove does not track occupied cells; use verifyConfig
      if (tOcc1 && r2 === tStoneIdx) {
        const ns = C1.slice();
        ns.splice(r2, 1, s2);
        const v = S.verifyConfig(w, m, q, ns);
        results.push({ s2, r2: C1[r2], ok: v.ok, v: v.ok ? v : { why: v.why, cell: v.cell || null }, special: true });
        if (v.ok) return { s2cand, hit: { s2, r2: C1[r2], v }, stones: ns, results, nmove };
        continue;
      }
      nmove++;
      const u = uncoveredMove(P1, r2, s2);
      if (u.uncovered.length !== 0) continue;
      const ns = C1.slice();
      ns.splice(r2, 1, s2);
      const v = S.verifyConfig(w, m, q, ns);
      if (!v.ok) {
        // uncoveredMove said maximal but the pinned verifier disagrees -> bug
        results.push({ s2, r2: C1[r2], ok: false, MISMATCH: true, v: { why: v.why, cell: v.cell || null } });
        continue;
      }
      results.push({ s2, r2: C1[r2], ok: true, v });
      return { s2cand, hit: { s2, r2: C1[r2], v }, stones: ns, results, nmove };
    }
  }
  return { s2cand, results, nmove };
}

async function main() {
  const seedFile = process.argv[2];
  const t = [Number(process.argv[3]), Number(process.argv[4])];
  const progFile = process.argv[5];
  const budgetMs = Number(process.argv[6] || 240000);
  const stones = loadStones(seedFile);
  const t0 = Date.now();
  const nms = phase1c(stones, t);
  const zero = nms.filter((x) => x.U1.length === 0);
  if (zero.length)
    console.log(JSON.stringify({ HIT1: zero.map((z) => ({ r1: z.r1, s1: z.s1 })) }));
  const todo = nms.filter((x) => x.U1.length > 0).sort((a, b) => a.U1.length - b.U1.length);
  const done = new Set();
  if (fs.existsSync(progFile))
    for (const line of fs.readFileSync(progFile, 'utf8').split('\n'))
      if (line.trim()) { try { done.add(JSON.parse(line).key); } catch {} }
  let processed = 0, nverify = 0;
  for (const nm of todo) {
    const key = nm.r1.join(',') + '>' + nm.s1.join(',');
    if (done.has(key)) continue;
    if (Date.now() - t0 > budgetMs) {
      console.log(JSON.stringify({ status: 'budget', processed, of: todo.length, nverify }));
      return;
    }
    const res = phase2cone(stones, t, nm);
    nverify += res.results.length;
    fs.appendFileSync(progFile, JSON.stringify({ key, U1: nm.U1.length, s2cand: res.s2cand, nres: res.results.length, nmove: res.nmove || 0, hit: !!res.hit }) + '\n');
    processed++;
    if (res.hit) {
      console.log(JSON.stringify({ HIT: { seed: seedFile, t, move1: [nm.r1, nm.s1], move2: [res.hit.r2, res.hit.s2], verify: res.hit.v, stones: res.stones } }, null, 1));
      fs.writeFileSync('out/repair2c_hit_' + t.join('_') + '.json', JSON.stringify({ seed: seedFile, t, move1: [nm.r1, nm.s1], move2: [res.hit.r2, res.hit.s2], verify: res.hit.v, stones: res.stones }, null, 1));
      return;
    }
  }
  console.log(JSON.stringify({ status: 'complete', processed, of: todo.length, nverify, hit: null }));
}
main();
