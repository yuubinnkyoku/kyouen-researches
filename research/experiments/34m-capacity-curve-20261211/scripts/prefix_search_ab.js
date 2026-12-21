// prefix_search_ab.js — prefix-seeded exact DFS for SAT witness discovery.
// Same search and prunes as capsearch_ab2.js (P1 pair-sum bitmask, P2 byMax,
// P3 bySL ban propagation, P4 budget), but columns 0..p-1 are FIXED to a given
// prefix (masks). Only for SAT discovery: a found witness is verified
// independently; exhaustion of the seeded tree proves nothing about profiles
// where the prefix differs.
// Usage: node prefix_search_ab.js <a> <b> <m> <N> <prefixMasks,comma> <maxsec> <outJson>
'use strict';
const fs = require('fs');
const { genQuadsFlat } = require('./quadgen_ab.js');
const { buildStructures2 } = require('./capsearch_ab2.js');
const { subsetOptions } = require('./capsearch_ab.js');

const LOBITS = 30;
const popcount = (x) => { let c = 0; while (x) { c++; x &= x - 1; } return c; };

function maskToOpt(mask) {
  const hs = [];
  for (let h = 0; h < 31; h++) if (mask & (1 << h)) hs.push(h);
  let lo = 0, hi = 0;
  for (let i = 0; i < hs.length; i++) for (let j = i + 1; j < hs.length; j++) {
    const s = hs[i] + hs[j];
    if (s < LOBITS) lo |= 1 << s; else hi |= 1 << (s - LOBITS);
  }
  return { mask, lo, hi };
}

function enumerateTails(C, m, p, remStones, pairBudget) {
  const list = [];
  const k = new Array(C).fill(0);
  function rec(i, rem, pairs) {
    if (i === C) {
      if (rem !== 0) return;
      list.push(k.slice());
      return;
    }
    const maxKi = Math.min(3, rem);
    for (let v = maxKi; v >= 0; v--) {
      if (rem - v > 3 * (C - 1 - i)) continue;
      const np = pairs + (v * (v - 1)) / 2;
      if (np > pairBudget) continue;
      k[i] = v;
      rec(i + 1, rem - v, np);
    }
    k[i] = 0;
  }
  rec(p, remStones, 0);
  return list;
}

function searchSeeded(C, m, k, flat, optCache, prefixOpts, deadline, acc) {
  const { byMax, bySL } = buildStructures2(C, m, k, flat);
  const p = prefixOpts.length;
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
    const vm = byMax[i], prop = bySL[i];
    const violNms = [];
    for (let t = 0; t < vm.length; t++) {
      const q = vm[t];
      let sat = true;
      const oth = q.others;
      for (let j = 0; j < oth.length; j++) {
        if ((chosen[oth[j][0]] & oth[j][1]) !== oth[j][1]) { sat = false; break; }
      }
      if (sat) violNms.push(q.nmLast);
    }
    const bans = [];
    for (let t = 0; t < prop.length; t++) {
      const pr = prop[t];
      let sat = true;
      const rest = pr.restBefore;
      for (let j = 0; j < rest.length; j++) {
        if ((chosen[rest[j][0]] & rest[j][1]) !== rest[j][1]) { sat = false; break; }
      }
      if (sat) bans.push(pr);
    }
    const cand = i < p ? [prefixOpts[i]] : optCache[k[i]];
    const nViol = violNms.length;
    for (let oi = 0; oi < cand.length; oi++) {
      const o = cand[oi];
      if (o.mask & ~avail) continue;
      if ((o.lo & usedLo) || (o.hi & usedHi)) continue;
      let ok = true;
      for (let t = 0; t < nViol; t++) {
        if ((o.mask & violNms[t]) === violNms[t]) { ok = false; break; }
      }
      if (!ok) continue;
      chosen[i] = o.mask;
      const sLo = usedLo, sHi = usedHi; usedLo |= o.lo; usedHi |= o.hi;
      const undo = [];
      for (let t = 0; t < bans.length; t++) {
        const pr = bans[t];
        if ((o.mask & pr.selfNm) !== pr.selfNm) continue;
        if (!(ban[pr.last] & pr.ban)) { undo.push([pr.last, ban[pr.last]]); ban[pr.last] |= pr.ban; }
      }
      if (dfs(i + 1)) return true;
      for (let u = undo.length - 1; u >= 0; u--) ban[undo[u][0]] = undo[u][1];
      chosen[i] = 0;
      usedLo = sLo; usedHi = sHi;
    }
    return false;
  }
  dfs(0);
  acc.nodes += nodes;
  return { found: !!witness, witness: witness ? { k: k.slice(), cols: witness } : null };
}

function main() {
  const a = parseInt(process.argv[3], 10), b = parseInt(process.argv[4], 10),
        m = parseInt(process.argv[5], 10), N = parseInt(process.argv[6], 10);
  const prefix = process.argv[7].split(',').map(Number);
  const maxsec = parseFloat(process.argv[8]) || 0;
  const outFile = process.argv[9];
  const C = a * b;
  const p = prefix.length;
  const t0 = Date.now();
  const { flat, count } = genQuadsFlat(a, b, m, 'ptolemy');
  const optCache = {};
  for (let kk = 0; kk <= 3; kk++) optCache[kk] = subsetOptions(m, kk);
  const prefixOpts = prefix.map(maskToOpt);
  let prefixStones = 0, prefixPairs = 0;
  for (const mask of prefix) {
    prefixStones += popcount(mask);
    prefixPairs += (popcount(mask) * (popcount(mask) - 1)) / 2;
  }
  const budget = Math.max(0, 2 * m - 3);
  const tails = enumerateTails(C, m, p, N - prefixStones, budget - prefixPairs);
  // order by descending tail pairs
  const pairsOf = (k) => k.slice(p).reduce((s, v) => s + v * (v - 1) / 2, 0);
  tails.sort((x, y) => pairsOf(y) - pairsOf(x));
  const deadline = maxsec > 0 ? Date.now() + maxsec * 1000 : 0;
  const acc = { nodes: 0, timeout: false };
  let found = null, processed = 0;
  for (const k of tails) {
    if (deadline && Date.now() > deadline) break;
    const full = prefix.map((mask, i) => popcount(mask)).concat(k.slice(p));
    const r = searchSeeded(C, m, full, flat, optCache, prefixOpts, deadline, acc);
    processed++;
    if (r.found) { found = r.witness; break; }
    if (acc.timeout) break;
  }
  const out = { a, b, m, N, prefix, quads: count, tails: tails.length, processed,
    found: !!found, witness: found, nodes: acc.nodes, timeout: acc.timeout, ms: Date.now() - t0 };
  console.log(JSON.stringify(out));
  if (found && outFile) fs.writeFileSync(outFile, JSON.stringify({ a, b, m, witness: found }) + '\n');
}
if (require.main === module) main();
