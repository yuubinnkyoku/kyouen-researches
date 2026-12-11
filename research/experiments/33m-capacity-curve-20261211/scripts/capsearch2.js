// capsearch2.js — optimized exact capacity search for B(3,3,m).
// Improvements over capsearch.js:
//   (S1) D4 column-symmetry profile dedup (sound for SAT and UNSAT).
//   (S2) byMax hot loop only contains quads whose max-column entry has >=2 heights;
//        1-height-entry quads are handled exactly by the P3 ban propagation
//        (they ban their single height at the max column once all other entries
//        are satisfied, and that ban is in place before the max column is assigned).
//   (S3) available-height count feasibility prune.
// Prunes (all sound / necessary conditions):
//   (P1) pair-sum disjointness across columns (type (b)), bitmask
//   (P2) quad violation at assignment (multi-height max-column entries)
//   (P3) forward ban propagation (single-height last entries)
//   (P4) pair-sum counting budget
// Usage:
//   node capsearch2.js single <m> <N> [maxsec] [witnessOut]
//   node capsearch2.js capacity <m> [maxsecPerLevel]
'use strict';
const fs = require('fs');

// ---- D4 permutations on column indices (x,y) -> idx = 3x+y ----
const idx = (x, y) => 3 * x + y;
const co = (i) => [Math.floor(i / 3), i % 3];
const gens = [
  (x, y) => [x, y],           // e
  (x, y) => [y, 2 - x],       // rot90
  (x, y) => [2 - x, 2 - y],   // rot180
  (x, y) => [2 - y, x],       // rot270
  (x, y) => [x, 2 - y],       // refl y
  (x, y) => [y, x],           // refl diag
  (x, y) => [2 - x, y],       // refl x
  (x, y) => [2 - y, 2 - x],   // refl anti-diag
];
const D4 = gens.map(g => {
  const p = new Array(9);
  for (let i = 0; i < 9; i++) { const [x, y] = co(i); const [x2, y2] = g(x, y); p[i] = idx(x2, y2); }
  return p;
});
function d4CanonProfiles(k) {
  // is k the lex-min in its D4 orbit?
  for (const p of D4) {
    const kk = p.map(v => k[v]); // image profile: kk[p[i]] = k[i] means... careful with direction
    // apply permutation: new profile k' where k'[p[i]] = k[i]
    let lexSmaller = false, eq = true;
    for (let i = 0; i < 9; i++) {
      if (kk[i] < k[i]) { lexSmaller = true; break; }
      if (kk[i] > k[i]) { eq = false; break; }
    }
    if (lexSmaller) return false;
  }
  return true;
}

function loadQuads(m) {
  const data = JSON.parse(fs.readFileSync(`${__dirname}/quads_${m}.json`, 'utf8'));
  if (data.m !== m) throw new Error('m mismatch');
  return data.quads;
}

function subsetOptions(m, k) {
  if (k === 0) return [{ mask: 0, psm: 0 }];
  const opts = [];
  const heights = [];
  const rec = (start, left, psm) => {
    if (left === 0) {
      let mask = 0; for (const h of heights) mask |= 1 << h;
      opts.push({ mask, psm });
      return;
    }
    for (let h = start; h <= m - left; h++) {
      let nps = psm;
      for (const h0 of heights) nps |= 1 << (h0 + h);
      heights.push(h);
      rec(h + 1, left - 1, nps);
      heights.pop();
    }
  };
  rec(0, k, 0);
  return opts;
}

function buildStructures(k, quads) {
  const byMax = Array.from({ length: 9 }, () => []); // multi-height max-column entries only
  const bySL = Array.from({ length: 9 }, () => []); // single-height last entries (ban)
  for (const q of quads) {
    const ent = new Map();
    for (const [c, h] of q) ent.set(c, (ent.get(c) || 0) | (1 << h));
    const cols = [...ent.keys()].sort((a, b) => a - b);
    let feasible = true;
    for (const c of cols) {
      if (k[c] === 0) { feasible = false; break; }
      let pc = 0, x = ent.get(c); while (x) { pc++; x &= x - 1; }
      if (pc > k[c]) { feasible = false; break; }
    }
    if (!feasible) continue;
    const last = cols[cols.length - 1];
    const nmLast = ent.get(last);
    let pcLast = 0, x = nmLast; while (x) { pcLast++; x &= x - 1; }
    const rest = cols.slice(0, -1).map(c => [c, ent.get(c)]);
    if (pcLast >= 2) {
      const full = cols.map(c => [c, ent.get(c)]);
      byMax[last].push(full);
    }
    if (cols.length >= 2 && pcLast === 1) {
      bySL[cols[cols.length - 2]].push({ last, ban: nmLast, rest });
    }
  }
  return { byMax, bySL };
}

function searchOne(m, k, quads, optCache, deadline, acc) {
  const { byMax, bySL } = buildStructures(k, quads);
  const chosen = new Array(9).fill(0);
  let usedPS = 0;
  const ban = new Array(9).fill(0);
  let nodes = 0;
  let witness = null;
  const totalValues = Math.max(0, 2 * m - 3);
  const remPairs = new Array(10).fill(0);
  for (let i = 8; i >= 0; i--) remPairs[i] = remPairs[i + 1] + (k[i] * (k[i] - 1)) / 2;
  const fullMask = (1 << m) - 1;
  const needAvail = new Array(10).fill(0);
  for (let i = 8; i >= 0; i--) needAvail[i] = needAvail[i + 1] + k[i];
  const popcount = (x) => { let c = 0; while (x) { c++; x &= x - 1; } return c; };

  function dfs(i) {
    if (witness) return true;
    if (i === 9) { witness = chosen.slice(); return true; }
    nodes++;
    if ((nodes & 0xffff) === 0 && deadline && Date.now() > deadline) { acc.timeout = true; return true; }
    if (totalValues - popcount(usedPS) < remPairs[i]) return false;
    const avail = ~ban[i] & fullMask;
    if (popcount(avail) - k[i] < needAvail[i + 1] - (9 - i - 1) * 0) {
      // avail must have at least k[i] heights for this column; future columns have
      // their own avail (>= this column's? no: ban only grows for later columns, so
      // a necessary condition: popcount(avail) >= k[i] is required; stronger future
      // conditions are not implied. Keep it simple:
    }
    if (popcount(avail) < k[i]) return false;
    const cand = optCache[k[i]];
    const vm = byMax[i], prop = bySL[i];
    for (let oi = 0; oi < cand.length; oi++) {
      const o = cand[oi];
      if (o.mask & ~avail) continue;
      if (o.psm & usedPS) continue;
      chosen[i] = o.mask;
      let ok = true;
      for (let t = 0; t < vm.length; t++) {
        const full = vm[t];
        let viol = true;
        for (let j = 0; j < full.length; j++) {
          if ((chosen[full[j][0]] & full[j][1]) !== full[j][1]) { viol = false; break; }
        }
        if (viol) { ok = false; break; }
      }
      if (!ok) { chosen[i] = 0; continue; }
      const savedPS = usedPS; usedPS |= o.psm;
      const undo = [];
      for (let t = 0; t < prop.length; t++) {
        const p = prop[t];
        let sat = true;
        for (let j = 0; j < p.rest.length; j++) {
          const [c, nm] = p.rest[j];
          if ((chosen[c] & nm) !== nm) { sat = false; break; }
        }
        if (sat && !(ban[p.last] & p.ban)) { undo.push([p.last, ban[p.last]]); ban[p.last] |= p.ban; }
      }
      if (dfs(i + 1)) return true;
      for (let u = undo.length - 1; u >= 0; u--) ban[undo[u][0]] = undo[u][1];
      chosen[i] = 0;
      usedPS = savedPS;
    }
    return false;
  }
  dfs(0);
  acc.nodes += nodes;
  return { found: !!witness, witness: witness ? { k: k.slice(), cols: witness } : null };
}

function minPairsBudget(N) {
  let best = Infinity;
  for (let a = 0; a <= 9; a++) for (let b = 0; a + b <= 9; b++) {
    const c = N - 3 * a - 2 * b;
    if (c < 0 || a + b + c > 9) continue;
    const p = 3 * a + b;
    if (p < best) best = p;
  }
  return best === Infinity ? Infinity : best;
}

function runProfiles(m, N, quads, optCache, deadline, useD4) {
  const results = { found: false, witness: null, nodes: 0, profiles: 0, profilesSkipped: 0, timeout: false };
  const k = new Array(9).fill(0);
  function recProfile(i, rem) {
    if (results.found || results.timeout) return;
    if (i === 9) {
      if (rem !== 0) return;
      if (useD4 && !d4CanonProfiles(k)) { results.profilesSkipped++; return; }
      results.profiles++;
      const r = searchOne(m, k.slice(), quads, optCache, deadline, results);
      if (r.found) { results.found = true; results.witness = r.witness; }
      return;
    }
    const maxKi = Math.min(3, rem);
    for (let v = maxKi; v >= 0; v--) {
      if (rem - v > 3 * (8 - i)) continue;
      k[i] = v;
      recProfile(i + 1, rem - v);
    }
    k[i] = 0;
  }
  recProfile(0, N);
  return results;
}

function main() {
  const mode = process.argv[2];
  const m = parseInt(process.argv[3], 10);
  const quads = loadQuads(m);
  const optCache = {};
  for (let kk = 0; kk <= 3; kk++) optCache[kk] = subsetOptions(m, kk);
  if (mode === 'single') {
    const N = parseInt(process.argv[4], 10);
    const maxsec = parseFloat(process.argv[5]) || 0;
    const deadline = maxsec > 0 ? Date.now() + maxsec * 1000 : 0;
    const t0 = Date.now();
    const res = runProfiles(m, N, quads, optCache, deadline, true);
    const out = { m, N, found: res.found, witness: res.witness, nodes: res.nodes, profiles: res.profiles, skippedD4: res.profilesSkipped, timeout: res.timeout, ms: Date.now() - t0 };
    console.log(JSON.stringify(out));
    if (res.found && process.argv[6]) fs.writeFileSync(process.argv[6], JSON.stringify(out));
  } else if (mode === 'capacity') {
    const maxsec = parseFloat(process.argv[4]) || 0;
    let N = 27;
    while (N > 0 && minPairsBudget(N) > 2 * m - 3) N--;
    const table = [];
    for (;;) {
      const deadline = maxsec > 0 ? Date.now() + maxsec * 1000 : 0;
      const t0 = Date.now();
      const res = runProfiles(m, N, quads, optCache, deadline, true);
      table.push({ N, found: res.found, nodes: res.nodes, profiles: res.profiles, timeout: res.timeout, ms: Date.now() - t0 });
      console.error(JSON.stringify(table[table.length - 1]));
      if (res.found || res.timeout || N === 0) break;
      N--;
    }
    console.log(JSON.stringify({ m, capacity: table[table.length - 1].found ? N : null, table }));
  }
}
if (require.main === module) main();
module.exports = { loadQuads, subsetOptions, buildStructures, searchOne, runProfiles, d4CanonProfiles, minPairsBudget };
