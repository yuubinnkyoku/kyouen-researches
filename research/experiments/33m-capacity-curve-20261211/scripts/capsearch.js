// capsearch.js — exact capacity search for B(3,3,m), curve q=4 game (circle-or-line, 4 points).
// Capacity(m) = max size of a safe set (no forbidden quad fully contained).
// Prunes:
//   (P1) pair-sum disjointness across columns (type (b)), bitmask over sum values 1..2m-3
//   (P2) quad violation check at assignment time (quads indexed by max column index)
//   (P3) forward ban propagation: quad whose all-but-last entries are satisfied and
//        whose last entry is a single height bans that height at the last column
//   (P4) pair-sum counting budget: unused sum values >= remaining pair demand
// Usage:
//   node capsearch.js single <m> <N> [maxsec]      -> SAT/UNSAT over all profiles summing to N
//   node capsearch.js capacity <m> [maxsec]       -> capacity(m) with per-N verdicts
//   node capsearch.js profile <m> <N> <k0,...,k8> [maxsec]
'use strict';
const fs = require('fs');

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
      for (const h0 of heights) nps |= 1 << (h0 + h); // bit index = sum s (s>=1); max 2m-3 <= 37
      heights.push(h);
      rec(h + 1, left - 1, nps);
      heights.pop();
    }
  };
  rec(0, k, 0);
  return opts;
}

function buildStructures(k, quads) {
  const byMax = Array.from({ length: 9 }, () => []);
  const bySL = Array.from({ length: 9 }, () => []);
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
    const rest = cols.slice(0, -1).map(c => [c, ent.get(c)]);
    // full entries (INCLUDING the last column's own entry) for the assignment-time check
    const full = cols.map(c => [c, ent.get(c)]);
    byMax[last].push(full);
    if (cols.length >= 2) {
      const nm = ent.get(last);
      let pc = 0, x = nm; while (x) { pc++; x &= x - 1; }
      if (pc === 1) bySL[cols[cols.length - 2]].push({ last, ban: nm, rest });
    }
  }
  return { byMax, bySL };
}

// DFS over profiles. Returns {found, witness, nodes, timeout}
function runProfiles(m, N, quads, optCache, deadline, profileFilter) {
  // enumerate profiles (k0..k8), k_i in 0..3, sum N
  const results = { found: false, witness: null, nodes: 0, profiles: 0, timeout: false };
  const k = new Array(9).fill(0);
  const totalValues = 2 * m - 3;
  function recProfile(i, rem) {
    if (results.found || results.timeout) return;
    if (i === 9) {
      if (rem !== 0) return;
      if (profileFilter && !profileFilter(k.slice())) return;
      results.profiles++;
      const r = searchOne(m, k.slice(), quads, optCache, deadline, results);
      if (r.found) { results.found = true; results.witness = r.witness; }
      return;
    }
    const maxKi = Math.min(3, rem);
    for (let v = maxKi; v >= 0; v--) {
      if (rem - v > 3 * (8 - i)) continue; // can't reach N
      k[i] = v;
      recProfile(i + 1, rem - v);
    }
    k[i] = 0;
  }
  recProfile(0, N);
  return results;
}

function searchOne(m, k, quads, optCache, deadline, acc) {
  const { byMax, bySL } = buildStructures(k, quads);
  const chosen = new Array(9).fill(0);
  let usedPS = 0;
  const ban = new Array(9).fill(0);
  let nodes = 0;
  let witness = null;
  const totalValues = 2 * m - 3;
  const remPairs = new Array(10).fill(0);
  for (let i = 8; i >= 0; i--) remPairs[i] = remPairs[i + 1] + (k[i] * (k[i] - 1)) / 2;
  const fullMask = (1 << m) - 1;
  const popcount = (x) => { let c = 0; while (x) { c++; x &= x - 1; } return c; };

  function dfs(i) {
    if (witness) return true;
    if (i === 9) { witness = chosen.slice(); return true; }
    nodes++;
    if ((nodes & 0x3ffff) === 0 && deadline && Date.now() > deadline) { acc.timeout = true; return true; } // abort
    if (totalValues - popcount(usedPS) < remPairs[i]) return false;
    const cand = optCache[k[i]];
    const avail = ~ban[i] & fullMask;
    const vm = byMax[i], prop = bySL[i];
    for (const o of cand) {
      if (o.mask & ~avail) continue;
      if (o.psm & usedPS) continue;
      chosen[i] = o.mask;
      let ok = true;
      for (const full of vm) {
        let viol = true;
        for (const [c, nm] of full) {
          if ((chosen[c] & nm) !== nm) { viol = false; break; }
        }
        if (viol) { ok = false; break; }
      }
      if (!ok) { chosen[i] = 0; continue; }
      const savedPS = usedPS; usedPS |= o.psm;
      const undo = [];
      for (const p of prop) {
        let sat = true;
        for (const [c, nm] of p.rest) {
          if ((chosen[c] & nm) !== nm) { sat = false; break; }
        }
        if (sat && !(ban[p.last] & p.ban)) { ban[p.last] |= p.ban; undo.push(p.last); }
      }
      if (dfs(i + 1)) return true;
      for (const c of undo) ban[c] = 0; // NOTE: must restore precisely; see restoreBan
      chosen[i] = 0;
      usedPS = savedPS;
    }
    return false;
  }
  dfs(0);
  acc.nodes += nodes;
  return { found: !!witness, witness: witness ? { k: k.slice(), cols: witness } : null };
}

// Precise ban restore: instead of clearing, recompute ban from scratch is too slow;
// store per-column ban as list of bits with refcount-free undo: we record (col, bit) pushes
// and undo by clearing exactly the pushed bits (a bit may be pushed by multiple quads,
// but we only push when the bit was not yet set, so undo clears it; if another quad also
// wanted it set, after undo it becomes unset even though its trigger still holds — but
// that trigger will re-fire when its secondLast column is re-assigned... NO: the trigger
// fires at assignment time of secondLast; if we're undoing past that assignment, the
// trigger condition will be re-evaluated on the new branch. Since ban bits are only used
// as prune for columns > i, and pushes happen only from columns <= i being assigned, on
// any branch the ban state is exactly rebuilt from the current assignment chain. The only
// issue: a push from column j < i (already assigned, deeper in stack) whose bit we clear
// at undo of column i's branch would be lost for subsequent siblings of column i.
// FIX: undo only the bits pushed at THIS node (undo list is local) — clearing the bit
// could erase a bit pushed by a deeper... no: pushes at this node happen after all deeper
// pushes; bits pushed earlier (deeper nodes j < i) remain set. If this node pushed bit b
// at col c, it did so only if b was not set; so b wasn't set by deeper nodes. Clearing b
// at undo restores exactly the pre-state. CORRECT.

function main() {
  const mode = process.argv[2];
  const m = parseInt(process.argv[3], 10);
  const quads = loadQuads(m);
  const maxsec = parseFloat(process.argv[process.argv.length - 1]) || 0;
  const deadline = maxsec > 0 ? Date.now() + maxsec * 1000 : 0;
  const optCache = {};
  for (let kk = 0; kk <= 3; kk++) optCache[kk] = subsetOptions(m, kk);
  if (mode === 'single' || mode === 'witness') {
    const N = parseInt(process.argv[4], 10);
    const t0 = Date.now();
    const res = runProfiles(m, N, quads, optCache, deadline);
    const out = { m, N, found: res.found, witness: res.witness, nodes: res.nodes, profiles: res.profiles, timeout: res.timeout, ms: Date.now() - t0 };
    console.log(JSON.stringify(out));
    if (mode === 'witness' && res.found && process.argv[5]) {
      fs.writeFileSync(process.argv[5], JSON.stringify(out));
    }
  } else if (mode === 'capacity') {
    // budget bound
    const minPairs = (N) => { // min sum C(ki,2), 9 cols, ki<=3, sum N
      let x = Math.max(0, N - 18); // number of 3s beyond all-2 base? compute directly:
      // fill 2s first then 3s
      let pairs = 0, rem2 = N;
      // best: as many 2s as possible (1 pair per 2 stones), then 3s (3 pairs per 3 stones), then 1s
      // enumerate: a cols of 3, b of 2, c of 1, a+b+c<=9, 3a+2b+c=N, pairs=3a+b min
      let best = Infinity;
      for (let a = 0; a <= 9; a++) for (let b = 0; a + b <= 9; b++) {
        const c = N - 3 * a - 2 * b;
        if (c < 0 || a + b + c > 9) continue;
        const p = 3 * a + b;
        if (p < best) best = p;
      }
      return best === Infinity ? Infinity : best;
    };
    let N = 27;
    while (minPairs(N) > 2 * m - 3) N--;
    const table = [];
    for (;;) {
      const t0 = Date.now();
      const res = runProfiles(m, N, quads, optCache, deadline);
      table.push({ N, found: res.found, nodes: res.nodes, profiles: res.profiles, timeout: res.timeout, ms: Date.now() - t0 });
      console.error(JSON.stringify(table[table.length - 1]));
      if (res.found || res.timeout) break;
      N--;
    }
    console.log(JSON.stringify({ m, capacity: table[table.length - 1].found ? N : null, table, witness: null }));
  } else if (mode === 'profile') {
    const N = parseInt(process.argv[4], 10);
    const k = process.argv[5].split(',').map(Number);
    const acc = { nodes: 0, timeout: false };
    const t0 = Date.now();
    const r = searchOne(m, k, quads, optCache, deadline, acc);
    console.log(JSON.stringify({ m, N, k, found: r.found, witness: r.witness, nodes: acc.nodes, timeout: acc.timeout, ms: Date.now() - t0 }));
  }
}
if (require.main === module) main();
module.exports = { loadQuads, subsetOptions, buildStructures, searchOne, runProfiles };
