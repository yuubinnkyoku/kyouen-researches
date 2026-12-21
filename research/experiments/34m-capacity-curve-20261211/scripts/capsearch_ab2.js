// capsearch_ab2.js (v2) — optimized exact capacity search for B(a,b,m).
// Same search space and prunes as capsearch_ab.js (P1..P4/S1/S3/PB, K2150
// Theorem A budget), with these additions (all documented, SAT-search aids
// must NOT be used for UNSAT claims):
//   (O1) per-node precomputation: at the DFS node for column i, byMax entries
//        (others all satisfied) are computed once per node; bySL entries are
//        split into restBefore (columns < i, checked at node entry) and
//        selfNm (the trigger column's own entry, checked per option).
//        Exactly equivalent to v1's per-option full scan. The bySL split is a
//        FIX of v2's original design, which checked the whole rest at node
//        entry where chosen[i] is still 0, so no ban ever fired (the resulting
//        invalid witnesses were caught by the independent verifier).
//   (O2) profile-granularity checkpoint/resume (JSONL, one line per completed
//        profile) — machine-checkable completeness record for UNSAT levels.
//   (O3) 'shuffle' / 'tightfirst' / 'pprof=<sec>' profile-ordering aids for
//        SAT searches only. 'tightfirst' sorts profiles by DESCENDING
//        sum C(k_i,2): all budget-tight witnesses found so far live in
//        most-even (max pair-sum) profiles.
// Usage:
//   node capsearch_ab2.js single <a> <b> <m> <N> [maxsec] [witnessOut] [ckptFile] [flags]
//     flags: nosym | rat | shuffle | tightfirst | pprof=<sec>
'use strict';
const fs = require('fs');
const { genQuadsFlat } = require('./quadgen_ab.js');
const { symPerms, canonProfile, subsetOptions } = require('./capsearch_ab.js');

const popcount = (x) => { let c = 0; while (x) { c++; x &= x - 1; } return c; };

function buildStructures2(C, m, k, flat) {
  const byMax = Array.from({ length: C }, () => []); // {others: [[c,nm]..], nmLast}
  const bySL = Array.from({ length: C }, () => []); // {last, ban, restBefore, selfNm}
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
    if (pcLast >= 2) {
      const others = [];
      for (const c of cols) if (c !== last) others.push([c, ent.get(c)]);
      byMax[last].push({ others, nmLast });
    }
    if (cols.length >= 2 && pcLast === 1) {
      const trig = cols[cols.length - 2];
      const restBefore = [];
      for (const c of cols) if (c !== last && c !== trig) restBefore.push([c, ent.get(c)]);
      bySL[trig].push({ last, ban: nmLast, restBefore, selfNm: ent.get(trig) });
    }
  }
  return { byMax, bySL };
}

function searchOne2(C, m, k, flat, optCache, deadline, acc) {
  const { byMax, bySL } = buildStructures2(C, m, k, flat);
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
    const bans = []; // candidates with restBefore satisfied (selfNm checked per option)
    for (let t = 0; t < prop.length; t++) {
      const p = prop[t];
      let sat = true;
      const rest = p.restBefore;
      for (let j = 0; j < rest.length; j++) {
        if ((chosen[rest[j][0]] & rest[j][1]) !== rest[j][1]) { sat = false; break; }
      }
      if (sat) bans.push(p);
    }
    const cand = optCache[k[i]];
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
        const p = bans[t];
        if ((o.mask & p.selfNm) !== p.selfNm) continue;
        if (!(ban[p.last] & p.ban)) { undo.push([p.last, ban[p.last]]); ban[p.last] |= p.ban; }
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

function enumerateProfiles(C, m, N, useSym, perms) {
  const budget = Math.max(0, 2 * m - 3);
  const list = [];
  const k = new Array(C).fill(0);
  function rec(i, rem, pairs) {
    if (i === C) {
      if (rem !== 0) return;
      if (pairs > budget) return;
      if (useSym && !canonProfile(k, perms)) return;
      list.push(k.slice());
      return;
    }
    const maxKi = Math.min(3, rem);
    for (let v = maxKi; v >= 0; v--) {
      if (rem - v > 3 * (C - 1 - i)) continue;
      const np = pairs + (v * (v - 1)) / 2;
      if (np > budget) continue;
      k[i] = v;
      rec(i + 1, rem - v, np);
    }
    k[i] = 0;
  }
  rec(0, N, 0);
  return list;
}

function main() {
  const a = parseInt(process.argv[3], 10), b = parseInt(process.argv[4], 10),
        m = parseInt(process.argv[5], 10);
  const C = a * b;
  const extra = process.argv.slice(6);
  const useRat = extra.includes('rat');
  const useSym = !extra.includes('nosym');
  const doShuffle = extra.includes('shuffle') || extra.includes('tightfirst');
  const pos = extra.filter(t => t !== 'rat' && t !== 'nosym' && t !== 'shuffle' && t !== 'tightfirst' && !t.startsWith('pprof='));
  const N = parseInt(pos[0], 10);
  const maxsec = parseFloat(pos[1]) || 0;
  const witnessOut = pos[2];
  const ckptFile = pos[3];
  const perms = symPerms(a, b);
  const t0 = Date.now();
  const { flat, count } = genQuadsFlat(a, b, m, useRat ? 'rat' : 'ptolemy');
  const genMs = Date.now() - t0;
  const optCache = {};
  for (let kk = 0; kk <= 3; kk++) optCache[kk] = subsetOptions(m, kk);
  const profiles = enumerateProfiles(C, m, N, useSym, perms);
  if (doShuffle) {
    let s = 987654321;
    for (let i = profiles.length - 1; i > 0; i--) {
      s = (Math.imul(s, 1664525) + 1013904223) | 0;
      const j = (s >>> 0) % (i + 1);
      [profiles[i], profiles[j]] = [profiles[j], profiles[i]];
    }
  }
  if (extra.includes('tightfirst')) {
    const pairsOf = (k) => k.reduce((s, v) => s + v * (v - 1) / 2, 0);
    profiles.sort((x, y) => pairsOf(y) - pairsOf(x));
  }
  const done = new Map();
  let satFound = null;
  if (ckptFile && fs.existsSync(ckptFile)) {
    for (const line of fs.readFileSync(ckptFile, 'utf8').split('\n')) {
      if (!line.trim()) continue;
      const r = JSON.parse(line);
      done.set(r.pi, r);
      if (r.found) satFound = r;
    }
  }
  const deadline = maxsec > 0 ? Date.now() + maxsec * 1000 : 0;
  const acc = { nodes: 0, timeout: false };
  let out;
  const stream = ckptFile ? fs.createWriteStream(ckptFile, { flags: 'a' }) : null;
  if (satFound) {
    out = { a, b, m, N, pred: useRat ? 'rat' : 'ptolemy', sym: useSym, quads: count, quadGenMs: genMs,
      profiles: profiles.length, processed: done.size, found: true, witness: satFound.witness,
      nodes: acc.nodes, timeout: false, resumed: true, ms: Date.now() - t0 };
  } else {
    let pi = 0, processed = 0, timedOut = false;
    const pprofFlag = extra.find(t => t.startsWith('pprof='));
    const pprofSec = pprofFlag ? parseFloat(pprofFlag.slice(6)) : 0;
    for (; pi < profiles.length; pi++) {
      if (done.has(pi)) { processed++; continue; }
      if (deadline && Date.now() > deadline) { timedOut = true; break; }
      const k = profiles[pi];
      const subAcc = { nodes: 0, timeout: false };
      const subDeadline = pprofSec > 0
        ? Math.min(deadline || Infinity, Date.now() + pprofSec * 1000)
        : deadline;
      const r = searchOne2(C, m, k, flat, optCache, subDeadline, subAcc);
      acc.nodes += subAcc.nodes;
      processed++;
      if (subAcc.timeout && pprofSec > 0) continue; // per-profile cap: no ckpt line, retry later
      const line = { pi, k, found: r.found, witness: r.witness, nodes: subAcc.nodes, timeout: subAcc.timeout };
      if (stream) stream.write(JSON.stringify(line) + '\n');
      if (r.found) { satFound = r; break; }
      if (subAcc.timeout) { timedOut = true; break; }
    }
    if (stream) stream.end();
    out = { a, b, m, N, pred: useRat ? 'rat' : 'ptolemy', sym: useSym, quads: count, quadGenMs: genMs,
      profiles: profiles.length, processed, found: !!satFound, witness: satFound ? satFound.witness : null,
      nodes: acc.nodes, timeout: timedOut, ms: Date.now() - t0 };
  }
  console.log(JSON.stringify(out));
  if (satFound && witnessOut) fs.writeFileSync(witnessOut, JSON.stringify(out));
}
if (require.main === module) main();
module.exports = { buildStructures2, searchOne2, enumerateProfiles };
