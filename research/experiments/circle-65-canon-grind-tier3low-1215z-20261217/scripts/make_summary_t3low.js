// make_summary_t3low.js — tier-3 low (1e9<e<=2e9) 完走時点のsnapshot summary JSONを生成する。
'use strict';
const fs = require('fs');
const plan = fs.readFileSync('plan65.jsonl', 'utf8').split('\n').filter(t => t.trim()).map(l => JSON.parse(l));
const recs = [];
for (const l of fs.readFileSync('run65-out.jsonl', 'utf8').split('\n')) {
  const t = l.trim(); if (!t) continue;
  const r = JSON.parse(t); if (r.complete && r.prefix === '') recs.push(r);
}
const isT1 = (e) => BigInt(e) <= 100000000n;
const isT2 = (e) => BigInt(e) > 100000000n && BigInt(e) <= 1000000000n;
const isT3L = (e) => BigInt(e) > 1000000000n && BigInt(e) <= 2000000000n;
function agg(pred) {
  const a = { orbits: 0, byK: {}, byH: {}, sumClosed: 0, sumClosedMultSum: 0, sumCyclic: 0, sumLeaves: 0, sumNodes: 0, nonzeroClosedOrbits: 0 };
  for (const r of recs) {
    if (!pred(r.e)) continue;
    a.orbits++; a.byK[r.k] = (a.byK[r.k] || 0) + 1; a.byH[r.h] = (a.byH[r.h] || 0) + 1;
    a.sumClosed += r.closed; a.sumClosedMultSum += r.closedMultSum; a.sumCyclic += r.cyclic;
    a.sumLeaves += r.leaves; a.sumNodes += r.nodes;
    if (r.closed > 0) a.nonzeroClosedOrbits++;
  }
  return a;
}
const t1 = agg(isT1); const t2 = agg(isT2); const t3l = agg(isT3L);
// tier-4+ histogram from plan
const hist = { '2e9-5e9': 0, '5e9-1e10': 0, '1e10-1e11': 0, '1e11-1e12': 0, 'whale>1e12': 0 };
let sumE = 0n, maxOrbit = null;
for (const row of plan) {
  const e = BigInt(row.e);
  if (e <= 2000000000n) continue;
  sumE += e;
  if (e <= 5000000000n) hist['2e9-5e9']++;
  else if (e <= 10000000000n) hist['5e9-1e10']++;
  else if (e <= 100000000000n) hist['1e10-1e11']++;
  else if (e <= 1000000000000n) hist['1e11-1e12']++;
  else hist['whale>1e12']++;
  if (!maxOrbit || e > BigInt(maxOrbit.e)) maxOrbit = { rep: row.rep, k: row.k, h: row.h, e: row.e };
}
const summary = {
  mode: 'canon-run65 snapshot 2026-12-17T13:10Z (tier-3 low complete)',
  engine: 'canon65.js sha256 451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c (kit circle-65-canon-enum-0830z-20261217)',
  plan: 'plan65.jsonl (regenerable: canon-plan65 from census65on65-full.jsonl sha256 8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44)',
  doneRows: recs.length,
  tier1: {
    def: 'e<=1e8 orbits = first 69329 plan rows (0915z/0930z published; rebuilt from compact, closed/multSum/cyclic complete, leaves for zero-closed orbits and nodes not in compact)',
    orbits: t1.orbits, byK: t1.byK, byH: t1.byH,
    sumClosed: t1.sumClosed, sumClosedMultSum: t1.sumClosedMultSum, sumCyclic: t1.sumCyclic,
    sumLeaves_publishedAuthority: 12671757980,
    sumLeaves_rebuiltRecordsZeroClosedLost: t1.sumLeaves,
    sumNodes_publishedAuthority: 41636325430,
    nonzeroClosedOrbits: t1.nonzeroClosedOrbits
  },
  tier2: {
    def: '1e8 < e <= 1e9, plan rows 69330..70541 (ALL 1212 tier-2 orbits, complete, K2578)',
    orbits: t2.orbits, byK: t2.byK, byH: t2.byH,
    sumClosed: t2.sumClosed, sumClosedMultSum: t2.sumClosedMultSum, sumCyclic: t2.sumCyclic,
    sumLeaves: t2.sumLeaves,
    nonzeroClosedOrbits: t2.nonzeroClosedOrbits,
    note: 'all 1212 tier-2 orbits have closed>0. 706 orbits rebuilt from 0930z compact carry nodes=0 (lost by design); 506 orbits ground by 1130z have true nodes. nodes are a performance metric only.'
  },
  tier3low: {
    def: '1e9 < e <= 2e9, plan rows 70542..70787 (ALL 246 tier-3 low orbits, complete, this session 1215z)',
    orbits: t3l.orbits, byK: t3l.byK, byH: t3l.byH,
    sumClosed: t3l.sumClosed, sumClosedMultSum: t3l.sumClosedMultSum, sumCyclic: t3l.sumCyclic,
    sumLeaves: t3l.sumLeaves, sumNodes: t3l.sumNodes,
    nonzeroClosedOrbits: t3l.nonzeroClosedOrbits,
    note: 'all 246 tier-3 low orbits have closed>0 (like tier-2; zero-closed orbits exist only in tier-1). all records ground fresh this session: leaves AND nodes complete.',
    frontierRep: 272591, frontierE: '1985315192',
    nextRep: 'see plan row 70788', nextE: '(first e>2e9)'
  },
  snapshot: {
    records: recs.length, allComplete: true, allPrefixEmpty: true,
    sumClosed: t1.sumClosed + t2.sumClosed + t3l.sumClosed,
    sumClosedMultSum: t1.sumClosedMultSum + t2.sumClosedMultSum + t3l.sumClosedMultSum,
    sumCyclic: 0,
    doneSetIsPlanPrefix: 'verified: sorted(rep) of records == rep of first 70787 plan rows (cmp exact, output/prefix-check-t3.json)'
  },
  tier4plus: {
    def: 'plan rows beyond doneRows (e > 2e9)',
    hist, orbits: Object.values(hist).reduce((a, b) => a + b, 0),
    sumE: sumE.toString(),
    maxOrbit
  },
  resume: {
    compact: 'output/grindcompact3-part-00..03 ({i,c,m,l}, closed>0 rows only, 36986 rows) — supersedes 1130z grindcompact2-part-00..03 (36740 rows)',
    rebuild: 'node scripts/rebuild_done.js --plan plan65.jsonl --compact output/grindcompact3-part-00,output/grindcompact3-part-01,output/grindcompact3-part-02,output/grindcompact3-part-03 --donerows 70787 --out run65-out.jsonl',
    continue: 'node canon65.js canon-run65 --plan plan65.jsonl --out run65-out.jsonl --emax 5000000000 --budget-ms 275000 (tier-3 mid band 2e9-5e9, 231 orbits; repeat until budgetStop=false)',
    verified: 'rebuild-test-t3.json: rebuilt done file -> canon-run65 --emax 2e9 attempted=0, totals identical'
  }
};
fs.writeFileSync('kit/run65-snapshot-summary-t3low.json', JSON.stringify(summary, null, 1) + '\n');
console.log(JSON.stringify({ t3l: { orbits: t3l.orbits, byK: t3l.byK, byH: t3l.byH, sumClosed: t3l.sumClosed, sumClosedMultSum: t3l.sumClosedMultSum, sumCyclic: t3l.sumCyclic, sumLeaves: t3l.sumLeaves, sumNodes: t3l.sumNodes, nonzero: t3l.nonzeroClosedOrbits }, hist, sumE: sumE.toString(), maxOrbit, snapshot: summary.snapshot }, null, 1));
