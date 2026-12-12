// capsearch_ab.js (v1) — exact capacity search for B(a,b,m), generalized from
// capsearch2.js of the 33m-capacity-curve-20261211 kit (same prunes P1..P4/S3,
// bug fixes 1..3 of that kit applied: P3 undo saves the old ban value and
// restores in reverse order; totalValues = max(0, 2m-3)).
// Differences vs the (3,3) kit, both documented:
//   (G1) column count C = a*b; column symmetry group = automorphisms of the
//        a x b grid (order 4 when a != b, order 8 = D4 when a == b).
//   (G2) pair-sum bitmask is TWO 30-bit words (sums 0..29 / 30..59), because
//        1 << s wraps mod 32 in JS: a single-word mask is unsound for
//        m >= 17 (2m-3 >= 32). Witness searches here need m up to 20.
// Prunes (all sound / necessary conditions):
//   (P1) pair-sum disjointness across columns (K2150 Theorem A, paper-proved)
//   (P2) quad violation at assignment (multi-height max-column entries)
//   (P3) forward ban propagation (single-height last entries)
//   (P4) pair-sum counting budget (K2150 Theorem A)
//   (S1) column-symmetry profile dedup (sound for SAT and UNSAT)
//   (S3) available-height count feasibility prune
//   (PB) profile-level budget prune: sum C(k_i,2) <= 2m-3 (K2150 Theorem A)
// Usage:
//   node capsearch_ab.js single <a> <b> <m> <N> [maxsec] [witnessOut] [nosym|rat]
//   node capsearch_ab.js capacity <a> <b> <m> [maxsec]
'use strict';
const fs = require('fs');
const { genQuadsFlat } = require('./quadgen_ab.js');

const LOBITS = 30; // sums 0..29 -> lo word, 30..59 -> hi word

// ---- column symmetry group of the a x b grid ----
function symPerms(a, b) {
  const C = a * b;
  const co = (i) => [Math.floor(i / b), i % b];
  const idx = (x, y) => x * b + y;
  const gens = [];
  if (a === b) {
    gens.push((x, y) => [x, y]);
    gens.push((x, y) => [y, a - 1 - x]);
    gens.push((x, y) => [a - 1 - x, a - 1 - y]);
    gens.push((x, y) => [a - 1 - y, x]);
    gens.push((x, y) => [x, a - 1 - y]);
    gens.push((x, y) => [y, x]);
    gens.push((x, y) => [a - 1 - x, y]);
    gens.push((x, y) => [a - 1 - y, a - 1 - x]);
  } else {
    gens.push((x, y) => [x, y]);
    gens.push((x, y) => [a - 1 - x, y]);
    gens.push((x, y) => [x, b - 1 - y]);
    gens.push((x, y) => [a - 1 - x, b - 1 - y]);
  }
  const seen = new Set();
  const perms = [];
  for (const g of gens) {
    const p = new Array(C);
    for (let i = 0; i < C; i++) { const [x, y] = co(i); const [x2, y2] = g(x, y); p[i] = idx(x2, y2); }
    const key = p.join(',');
    if (!seen.has(key)) { seen.add(key); perms.push(p); }
  }
  return perms;
}
function canonProfile(k, perms) {
  for (const p of perms) {
    const kk = new Array(k.length);
    for (let i = 0; i < k.length; i++) kk[p[i]] = k[i];
    let smaller = false, done = false;
    for (let i = 0; i < k.length; i++) {
      if (kk[i] < k[i]) { smaller = true; break; }
      if (kk[i] > k[i]) { done = true; break; }
    }
    if (smaller) return false;
  }
  return true;
}

const popcount = (x) => { let c = 0; while (x) { c++; x &= x - 1; } return c; };

function subsetOptions(m, k) {
  if (k === 0) return [{ mask: 0, lo: 0, hi: 0 }];
  const opts = [];
  const heights = [];
  const rec = (start, left) => {
    if (left === 0) {
      let mask = 0, lo = 0, hi = 0;
      for (const h of heights) mask |= 1 << h;
      for (let i = 0; i < heights.length; i++)
        for (let j = i + 1; j < heights.length; j++) {
          const s = heights[i] + heights[j];
          if (s < LOBITS) lo |= 1 << s; else hi |= 1 << (s - LOBITS);
        }
      opts.push({ mask, lo, hi });
      return;
    }
    for (let h = start; h <= m - left; h++) {
      heights.push(h);
      rec(h + 1, left - 1);
      heights.pop();
    }
  };
  rec(0, k);
  return opts;
}

function buildStructures(C, m, k, flat) {
  const byMax = Array.from({ length: C }, () => []);
  const bySL = Array.from({ length: C }, () => []);
  const Q = flat.length / 4;
  for (let qi = 0; qi < Q; qi++) {
    const ent = new Map();
    for (let t = 0; t < 4; t++) {
      const pid = flat[qi * 4 + t];
      const c = Math.floor(pid / m), h = pid % m;
      ent.set(c, (ent.get(c) || 0) | (1 << h));
    }
    const cols = [...ent.keys()].sort((x, y) => x - y);
    let feasible = true;
    for (const c of cols) {
      if (k[c] === 0) { feasible = false; break; }
      if (popcount(ent.get(c)) > k[c]) { feasible = false; break; }
    }
    if (!feasible) continue;
    const last = cols[cols.length - 1];
    const nmLast = ent.get(last);
    const pcLast = popcount(nmLast);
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

function searchOne(C, m, k, flat, optCache, deadline, acc) {
  const { byMax, bySL } = buildStructures(C, m, k, flat);
  const chosen = new Array(C).fill(0);
  let usedLo = 0, usedHi = 0;
  const ban = new Array(C).fill(0);
  let nodes = 0;
  let witness = null;
  const totalValues = Math.max(0, 2 * m - 3);
  const remPairs = new Array(C + 1).fill(0);
  for (let i = C - 1; i >= 0; i--) remPairs[i] = remPairs[i + 1] + (k[i] * (k[i] - 1)) / 2;
  const fullMask = (1 << m) - 1;

  function dfs(i) {
    if (witness) return true;
    if (i === C) { witness = chosen.slice(); return true; }
    nodes++;
    if ((nodes & 0xffff) === 0 && deadline && Date.now() > deadline) { acc.timeout = true; return true; }
    if (totalValues - popcount(usedLo) - popcount(usedHi) < remPairs[i]) return false;
    const avail = ~ban[i] & fullMask;
    if (popcount(avail) < k[i]) return false;
    const cand = optCache[k[i]];
    const vm = byMax[i], prop = bySL[i];
    for (let oi = 0; oi < cand.length; oi++) {
      const o = cand[oi];
      if (o.mask & ~avail) continue;
      if ((o.lo & usedLo) || (o.hi & usedHi)) continue;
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
      const sLo = usedLo, sHi = usedHi; usedLo |= o.lo; usedHi |= o.hi;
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
      for (let u = undo.length - 1; u >= 0; u--) ban[undo[u][0]] = undo[u][1]; // reverse restore
      chosen[i] = 0;
      usedLo = sLo; usedHi = sHi;
    }
    return false;
  }
  dfs(0);
  acc.nodes += nodes;
  return { found: !!witness, witness: witness ? { k: k.slice(), cols: witness } : null };
}

function minPairs(C, N) {
  if (N > 3 * C) return Infinity;
  const q = Math.floor(N / C), r = N % C;
  return r * ((q + 1) * q / 2) + (C - r) * (q * (q - 1) / 2);
}
function budgetBound(C, m) {
  const B = Math.max(0, 2 * m - 3);
  let best = 0;
  for (let N = 0; N <= 3 * C; N++) if (minPairs(C, N) <= B) best = N;
  return best;
}

function runProfiles(C, m, N, flat, optCache, deadline, useSym, perms) {
  const results = { found: false, witness: null, nodes: 0, profiles: 0, profilesSkipped: 0, profilesBudget: 0, timeout: false };
  const k = new Array(C).fill(0);
  const budget = Math.max(0, 2 * m - 3);
  function recProfile(i, rem, pairsSoFar) {
    if (results.found || results.timeout) return;
    if (i === C) {
      if (rem !== 0) return;
      if (pairsSoFar > budget) { results.profilesBudget++; return; }
      if (useSym && !canonProfile(k, perms)) { results.profilesSkipped++; return; }
      results.profiles++;
      const r = searchOne(C, m, k.slice(), flat, optCache, deadline, results);
      if (r.found) { results.found = true; results.witness = r.witness; }
      return;
    }
    const maxKi = Math.min(3, rem);
    for (let v = maxKi; v >= 0; v--) {
      if (rem - v > 3 * (C - 1 - i)) continue;
      const np = pairsSoFar + (v * (v - 1)) / 2;
      if (np > budget) continue;
      k[i] = v;
      recProfile(i + 1, rem - v, np);
    }
    k[i] = 0;
  }
  recProfile(0, N, 0);
  return results;
}

function main() {
  const mode = process.argv[2];
  const a = parseInt(process.argv[3], 10), b = parseInt(process.argv[4], 10),
        m = parseInt(process.argv[5], 10);
  const C = a * b;
  const extra = process.argv.slice(6);
  const useRat = extra.includes('rat');
  const useSym = !extra.includes('nosym');
  const pos = extra.filter(t => t !== 'rat' && t !== 'nosym');
  const perms = symPerms(a, b);
  const t0 = Date.now();
  const { flat, count } = genQuadsFlat(a, b, m, useRat ? 'rat' : 'ptolemy');
  const genMs = Date.now() - t0;
  const optCache = {};
  for (let kk = 0; kk <= 3; kk++) optCache[kk] = subsetOptions(m, kk);
  if (mode === 'single') {
    const N = parseInt(pos[0], 10);
    const maxsec = parseFloat(pos[1]) || 0;
    const deadline = maxsec > 0 ? Date.now() + maxsec * 1000 : 0;
    const res = runProfiles(C, m, N, flat, optCache, deadline, useSym, perms);
    const out = { a, b, m, N, pred: useRat ? 'rat' : 'ptolemy', sym: useSym, quads: count, quadGenMs: genMs,
      found: res.found, witness: res.witness, nodes: res.nodes, profiles: res.profiles,
      skippedSym: res.profilesSkipped, skippedBudget: res.profilesBudget, timeout: res.timeout, ms: Date.now() - t0 };
    console.log(JSON.stringify(out));
    const wOut = pos[2];
    if (res.found && wOut) fs.writeFileSync(wOut, JSON.stringify(out));
  } else if (mode === 'capacity') {
    const maxsec = parseFloat(pos[0]) || 0;
    let N = Math.min(3 * C, budgetBound(C, m));
    const table = [];
    for (;;) {
      const deadline = maxsec > 0 ? Date.now() + maxsec * 1000 : 0;
      const ts = Date.now();
      const res = runProfiles(C, m, N, flat, optCache, deadline, useSym, perms);
      table.push({ N, found: res.found, nodes: res.nodes, profiles: res.profiles, timeout: res.timeout, ms: Date.now() - ts });
      console.error(JSON.stringify(table[table.length - 1]));
      if (res.found || res.timeout || N === 0) break;
      N--;
    }
    console.log(JSON.stringify({ a, b, m, quads: count, budgetBound: budgetBound(C, m), capacity: table[table.length - 1].found ? N : null, table }));
  }
}
if (require.main === module) main();
module.exports = { symPerms, canonProfile, subsetOptions, buildStructures, searchOne, runProfiles, minPairs, budgetBound };
