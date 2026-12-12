#!/usr/bin/env node
// x4_lemma.js — X4: Lemma D (K2195) arithmetic + observed symPrunedDeep comparison
// + cross-engine (colfull6 sym vs colfull7 sym7) consistency for (7,13)@21.
// SPD(b) = ((b-1)/2) * (C(b,3) - (b-1)/2) / 2   [odd b]
// Reads the rerun JSONs in output/ and the published runs in input/.
'use strict';
const fs = require('fs'), path = require('path');
const DIR = __dirname;
const read = f => JSON.parse(fs.readFileSync(path.join(DIR, '..', f), 'utf8'));
const C = (n, k) => { let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; };
const spd = b => ((b - 1) / 2) * (C(b, 3) - (b - 1) / 2) / 2;
const FAIL = [];
const chk = (c, m) => { if (!c) FAIL.push(m); return c; };
const rows = [];
for (const [b, runFile] of [[9, 'output/cal59_sym7_probe.json'], [11, 'output/cal511_rerun.json'], [13, 'output/cf7_7x13_21_sym7_rerun.json']]) {
  const pred = spd(b), obs = read(runFile).symPrunedDeep;
  const ok = chk(pred === obs, `X4 b=${b}: SPD pred=${pred} != observed symPrunedDeep=${obs}`);
  rows.push({ b, predictedSPD: pred, observed: obs, run: runFile, ok });
}
// node reduction claim: colfull6 sym 2,354,704n -> colfull7 sym7 2,321,795n = -1.40%
const cf6 = read('input/pub_K2163_v6s_7x13_21.json'), cf7 = read('output/cf7_7x13_21_sym7_rerun.json');
const red = (cf7.nodes / cf6.nodes - 1) * 100;
const okRed = chk(Math.abs(red - (-1.40)) < 0.01, `X4 reduction ${red.toFixed(4)}% vs claimed -1.40%`);
// symPruned invariance (first-column restriction unchanged in sym7)
const okSym = chk(cf6.symPruned === 140 && cf7.symPruned === 140, 'X4 symPruned=140 invariance');
// board-level counters identical across engines (enumeration-level agreement)
const boardFields = ['nCol', 'nCirc', 'quadsKept', 'quadsDropped4', 'quadsDropped22', 'quadsPat31', 'a', 'b', 'T', 'status', 'maskWords'];
const diffs = boardFields.filter(f => cf6[f] !== cf7[f]);
const okBoard = chk(diffs.length === 0, 'X4 board-level counters differ: ' + diffs.join(','));
// verdict agreement + quadsPat31 defensive counter
const okVerdict = chk(cf6.status === 'UNSAT' && cf7.status === 'UNSAT' && cf7.quadsPat31 === 0, 'X4 verdict/quadsPat31');
// search-order counters expected to differ (documented, not failures)
const searchFields = ['nodes', 'checks', 'sumPruned', 'symPrunedDeep', 'ms'].filter(f => cf6[f] !== cf7[f]);
const report = { verdict: FAIL.length ? 'X4-FAIL' : 'X4-LEMMA-OK', failures: FAIL,
  lemmaD: rows, nodeReductionPct: Number(red.toFixed(4)), claimed: -1.40, okRed, okSym, okBoard, okVerdict,
  boardLevelIdenticalFields: boardFields, searchOrderDifferingFields: searchFields };
fs.writeFileSync(path.join(DIR, '..', 'output', 'x4_lemma.json'), JSON.stringify(report, null, 1) + '\n');
console.log(JSON.stringify(report, null, 1));
