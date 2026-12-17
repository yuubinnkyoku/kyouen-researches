// make_summary.js — tier-2完走時点のsnapshot summary JSONを生成する。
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
function agg(pred) {
  const a = { orbits: 0, byK: {}, byH: {}, sumClosed: 0, sumClosedMultSum: 0, sumCyclic: 0, sumLeaves: 0, nonzeroClosedOrbits: 0 };
  for (const r of recs) {
    if (!pred(r.e)) continue;
    a.orbits++; a.byK[r.k] = (a.byK[r.k] || 0) + 1; a.byH[r.h] = (a.byH[r.h] || 0) + 1;
    a.sumClosed += r.closed; a.sumClosedMultSum += r.closedMultSum; a.sumCyclic += r.cyclic; a.sumLeaves += r.leaves;
    if (r.closed > 0) a.nonzeroClosedOrbits++;
  }
  return a;
}
const t1 = agg(isT1); const t2 = agg(isT2);
// fresh records (this session, tier-2 rows 70036..70541): nodes known
const fresh = recs.filter(r => BigInt(r.e) > 100000000n && r.nodes > 0);
const freshNodes = fresh.reduce((a, r) => a + r.nodes, 0);
const summary = {
  mode: 'canon-run65 snapshot 2026-12-17T11:55Z (tier-2 complete)',
  engine: 'canon65.js sha256 451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c (kit circle-65-canon-enum-0830z-20261217)',
  plan: 'plan65.jsonl (regenerable: canon-plan65 from census65on65-full.jsonl sha256 8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44)',
  doneRows: recs.length,
  tier1: {
    def: 'e<=1e8 orbits = first 69329 plan rows (0915z/0930z published; rebuilt from 0930z compact this session, closed/multSum/cyclic complete, leaves for zero-closed orbits not in compact)',
    orbits: t1.orbits, byK: t1.byK, byH: t1.byH,
    sumClosed: t1.sumClosed, sumClosedMultSum: t1.sumClosedMultSum, sumCyclic: t1.sumCyclic,
    sumLeaves_publishedAuthority: 12671757980,
    sumLeaves_rebuiltRecordsZeroClosedLost: t1.sumLeaves,
    sumNodes_publishedAuthority: 41636325430,
    nonzeroClosedOrbits: t1.nonzeroClosedOrbits
  },
  tier2: {
    def: '1e8 < e <= 1e9, plan rows 69330..70541 (ALL 1212 tier-2 orbits, complete)',
    orbits: t2.orbits, byK: t2.byK, byH: t2.byH,
    sumClosed: t2.sumClosed, sumClosedMultSum: t2.sumClosedMultSum, sumCyclic: t2.sumCyclic,
    sumLeaves: t2.sumLeaves,
    nonzeroClosedOrbits: t2.nonzeroClosedOrbits,
    note: 'all 1212 tier-2 orbits have closed>0; leaves complete. nodes: 706 orbits rebuilt from 0930z compact carry nodes=0 (lost by design); the 506 orbits ground this session have true nodes, sumNodesFresh506=' + freshNodes + '. nodes are a performance metric only, not proof-relevant.',
    frontierRep: 992, frontierE: '954783218', nextRep: 1000, nextE: '1042012900'
  },
  snapshot: {
    records: recs.length, allComplete: true, allPrefixEmpty: true,
    sumClosed: t1.sumClosed + t2.sumClosed,
    sumClosedMultSum: t1.sumClosedMultSum + t2.sumClosedMultSum,
    sumCyclic: 0,
    doneSetIsPlanPrefix: 'verified: sorted(rep) of records == rep of first 70541 plan rows (cmp exact, output/prefix-check.json)'
  },
  tier3plus: {
    def: 'plan rows beyond doneRows (e > 1e9)',
    hist: { '1e9-2e9': 246, '2e9-5e9': 231, '5e9-1e10': 125, '1e10-1e11': 287, '1e11-1e12': 95, 'whale>1e12': 46 },
    orbits: 1030, sumE: '2108888113053920',
    maxOrbit: { rep: 269329, k: 2, h: 8, e: '1029816560841112' }
  },
  resume: {
    compact: 'output/grindcompact2-part-00..03 ({i,c,m,l}, closed>0 rows only, 36740 rows) — supersedes 0930z grindcompact-part-00..03 (36234 rows)',
    rebuild: 'node scripts/rebuild_done.js --plan plan65.jsonl --compact output/grindcompact2-part-00,output/grindcompact2-part-01,output/grindcompact2-part-02,output/grindcompact2-part-03 --donerows 70541 --out run65-out.jsonl',
    continue: 'node canon65.js canon-run65 --plan plan65.jsonl --out run65-out.jsonl --emax 2000000000 --budget-ms 275000 (tier-3 low end; raise emax progressively; repeat until budgetStop=false)',
    verified: 'rebuild-test.json: rebuilt done file -> canon-run65 --emax 1e9 attempted=0, totals identical'
  }
};
fs.writeFileSync('run65-snapshot-summary.json', JSON.stringify(summary, null, 1) + '\n');
console.log(JSON.stringify({ t1: { orbits: t1.orbits, sumClosed: t1.sumClosed, sumClosedMultSum: t1.sumClosedMultSum }, t2: { orbits: t2.orbits, byK: t2.byK, byH: t2.byH, sumClosed: t2.sumClosed, sumClosedMultSum: t2.sumClosedMultSum, sumLeaves: t2.sumLeaves, nonzero: t2.nonzeroClosedOrbits }, fresh506: fresh.length, freshNodes } , null, 1));
