'use strict';
// probe67.js — feasibility precomputation for the n=67 direction window closure
// (and a first look at n=66), from the published constants machinery.
const C = require('./closure_core.js');
const { PLO12, bfloor, budgetNum, buildCtx, subcaseContextsSafe, isqrt24, PRIM } = C;

function fmt(x) { return x.toLocaleString('en-US'); }

function probe(nBoard) {
  console.log(`\n===== n=${nBoard} =====`);
  const bud = { 2: bfloor(nBoard, 2), 3: bfloor(nBoard, 3), 4: bfloor(nBoard, 4) };
  console.log(`BUD_2=${bud[2]} BUD_3=${bud[3]} BUD_4=${bud[4]}`);
  let mMax = 1;
  while (PLO12[mMax + 1] <= bud[2]) mMax++;
  console.log(`budget side excludes m >= ${mMax + 1} (P(${mMax + 1})=${fmt(PLO12[mMax + 1])} > BUD_2, margin ${fmt(PLO12[mMax + 1] - bud[2])})`);
  console.log(`P(${mMax - 2})=${fmt(PLO12[mMax - 2])} P(${mMax - 1})=${fmt(PLO12[mMax - 1])} P(${mMax})=${fmt(PLO12[mMax])} P(${mMax + 1})=${fmt(PLO12[mMax + 1])}`);
  for (let M = nBoard; M <= mMax; M++) {
    const ctx = buildCtx(nBoard, M);
    console.log(`\n--- m=${M} (window target) ---`);
    console.log(`Lmax = BUD_2 - P(${M - 1}) = ${fmt(ctx.lmax)}; domain NP=${ctx.NP} (max L2=${Math.max(...ctx.DOM.map(v => v[2]))}), csize=${ctx.csize}, TOT=${fmt(ctx.TOT)}`);
    for (const k of [4, 3, 2]) {
      const win = bfloor(nBoard, k) - PLO12[M];
      if (win < 0) { console.log(`k=${k}: window NEGATIVE (${win}) -> excluded by budget`); continue; }
      const { subs, vacuous } = subcaseContextsSafe(ctx, k);
      const cases = subs.reduce((a, s) => a + s.casesUnfiltered, 0);
      const valid = subs.reduce((a, s) => a + s.nAssigns, 0);
      console.log(`k=${k}: window=${fmt(win)} = ${win / 1e12}; ${subs.length} subcases (${subs.length - 1} nonempty), case-expansion ${cases}, valid assignments ${valid}, vacuous ${vacuous.length}`);
      if (vacuous.length) console.log(`   vacuous (dropped): ${vacuous.map(v => v.label).join(' ')}`);
      if (subs.length <= 100) console.log('   ' + subs.map(s => s.label).join(' '));
    }
  }
}

probe(67);
probe(66);
