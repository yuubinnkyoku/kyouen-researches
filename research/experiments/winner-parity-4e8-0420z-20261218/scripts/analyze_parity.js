#!/usr/bin/env node
// analyze_parity.js — compare parity-4e8 scan outputs against the published
// 0250z census (M <= 1e6) and answer the four open questions:
//  (a) q0=30 v1 (v2=1) sector: any primitive >=5 class in (1e6, 4e8]?
//  (b) 2 mod 4: does the odd sector ever achieve first (new exceptions beyond 30)?
//  (c) 4|q0: does the v1 sector ever achieve first?
//  (d) per-q0 winner parity vs published observation; new sectors in (1e6,4e8].
// Usage: node analyze_parity.js out2mod4.json out4div.json published0250z.json [calib1e6.json]
'use strict';
const fs = require('fs');

function load(p) { return JSON.parse(fs.readFileSync(p, 'utf8')); }

function sectorRow(q, st, pub, isPub) {
  const v0 = st.v0, v1 = st.v1;
  const pv = isPub ? pub : null;
  return {
    q0: q,
    first: st.first,
    // v0 = odd sector
    v0_minM: v0.minM, v0_best: v0.bestNcut5, v0_bestM: v0.bestM, v0_classes: v0.nPrimGe5, v0_ach: v0.achieves,
    pub_v0_minM: pv ? pv.oddMinM : null, pub_v0_ach: pv ? pv.oddAchieves : null,
    // v1 = v2=1 sector
    v1_minM: v1.minM, v1_best: v1.bestNcut5, v1_bestM: v1.bestM, v1_classes: v1.nPrimGe5, v1_ach: v1.achieves,
    pub_v1_minM: pv ? pv.v2MinM : null, pub_v1_ach: pv ? pv.v2Achieves : null,
  };
}

function main() {
  const [out2p, out4p, pubp, calibp] = process.argv.slice(2);
  const out2 = load(out2p), out4 = load(out4p);
  const pub = load(pubp);
  const pubByQ = {};
  for (const r of pub.perQ) pubByQ[r.q0] = r;
  const calib = calibp ? load(calibp) : null;

  const all = {};
  for (const k of Object.keys(out2.st)) all[k] = out2.st[k];
  for (const k of Object.keys(out4.st)) all[k] = out4.st[k];

  const rows = [];
  const events = [];
  for (const q of Object.keys(all).map(Number).sort((a, b) => a - b)) {
    const st = all[q];
    const p = pubByQ[q] || null;
    const r = sectorRow(q, st, p, !!p);
    rows.push(r);
    const q0 = q;
    // (a) q0=30 v1 sector
    if (q0 === 30 && st.v1.nPrimGe5 > 0)
      events.push(`(a) q0=30 v1 sector HAS ${st.v1.nPrimGe5} classes in [1,4e8] (minM=${st.v1.minM}, best=${st.v1.bestNcut5}, achieves=${st.v1.achieves}) — 0250z absence was NOT structural up to 4e8`);
    if (q0 === 30 && st.v1.nPrimGe5 === 0)
      events.push(`(a) q0=30 v1 sector STILL EMPTY at 4e8 (0 classes) — supports structural absence`);
    // (b) 2 mod 4 odd achiever
    if (q0 % 4 === 2 && st.v0.achieves > 0 && q0 !== 30)
      events.push(`(b) NEW EXCEPTION: q0=${q0} (2 mod 4) odd sector achieves first=${st.first} with ${st.v0.achieves} classes (minM=${st.v0.minM})`);
    if (q0 % 4 === 2 && st.v0.achieves > 0 && q0 === 30)
      events.push(`(b) q0=30 odd achiever persists at 4e8: ${st.v0.achieves} classes achieve first=${st.first} (minM=${st.v0.minM})`);
    // (c) 4|q0 v1 achiever
    if (q0 % 4 === 0 && st.v1.achieves > 0)
      events.push(`(c) NEW EXCEPTION: q0=${q0} (4|q0) v1 sector achieves first=${st.first} with ${st.v1.achieves} classes (minM=${st.v1.minM})`);
    // (d) new sectors vs published (published had null / 0 classes)
    if (p) {
      if (p.oddClasses === 0 && st.v0.nPrimGe5 > 0)
        events.push(`(d) q0=${q0}: odd sector appears in (1e6,4e8]: ${st.v0.nPrimGe5} classes, minM=${st.v0.minM}, best=${st.v0.bestNcut5}${st.v0.achieves > 0 ? `, ACHIEVES first=${st.first}` : ''}`);
      if (p.v2Classes === 0 && st.v1.nPrimGe5 > 0)
        events.push(`(d) q0=${q0}: v1 sector appears in (1e6,4e8]: ${st.v1.nPrimGe5} classes, minM=${st.v1.minM}, best=${st.v1.bestNcut5}${st.v1.achieves > 0 ? `, ACHIEVES first=${st.first}` : ''}`);
      // consistency: where published had classes, sector-best ncut5 must not
      // have gotten WORSE (it can only improve or stay); and published
      // best-class M (ascending-min) must be >= our any-class minM.
      // NOTE semantics: published oddMinM/v2MinM = M of the sector-BEST class
      // (ascending-min); our v*.minM = smallest M with ANY class. So we check
      // bestNcut5 equality only when no improvement happened, and the ordering
      // pub.MinM >= scan.minM.
      if (p.oddClasses > 0) {
        if (st.v0.bestNcut5 > p.oddMinN)
          events.push(`!! IMPOSSIBLE q0=${q0} v0 bestNcut5 got worse: scan=${st.v0.bestNcut5} vs published=${p.oddMinN}`);
        if (st.v0.bestNcut5 < p.oddMinN)
          events.push(`(d) q0=${q0}: v0 sector best IMPROVED in (1e6,4e8]: ${p.oddMinN} -> ${st.v0.bestNcut5} (first=${st.first}${st.v0.achieves > 0 ? `, now ACHIEVES` : ''})`);
        if (st.v0.minM > p.oddMinM)
          events.push(`!! IMPOSSIBLE q0=${q0} v0 minM > published best-class M`);
      }
      if (p.v2Classes > 0) {
        if (st.v1.bestNcut5 > p.v2MinN)
          events.push(`!! IMPOSSIBLE q0=${q0} v1 bestNcut5 got worse: scan=${st.v1.bestNcut5} vs published=${p.v2MinN}`);
        if (st.v1.bestNcut5 < p.v2MinN)
          events.push(`(d) q0=${q0}: v1 sector best IMPROVED in (1e6,4e8]: ${p.v2MinN} -> ${st.v1.bestNcut5} (first=${st.first}${st.v1.achieves > 0 ? `, now ACHIEVES` : ''})`);
        if (st.v1.minM > p.v2MinM)
          events.push(`!! IMPOSSIBLE q0=${q0} v1 minM > published best-class M`);
      }
    }
  }
  const meta = {
    out2: { b: out2.b, visitedF: out2.visitedF, visitedProc: out2.visitedProc, secs: out2.secs },
    out4: { b: out4.b, visitedF: out4.visitedF, visitedProc: out4.visitedProc, secs: out4.secs },
  };
  console.log(JSON.stringify({ meta, rows, events }, null, 1));
}
main();
