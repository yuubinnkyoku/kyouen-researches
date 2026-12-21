#!/usr/bin/env node
// validate_known.js — run config_enum over all published first values,
// both directions (s = first-2 => NO_CONFIG, s = first-1 => CONFIG_FOUND),
// and cross-check the config M sets against the published first-appearance
// circle M values (K2549 README table).
// Usage: node validate_known.js --json validate-known.json
'use strict';
const { execFileSync } = require('child_process');
const fs = require('fs');

// published first(q0) (K2543/K2546/K2547/K2549) incl. q0=1,2
const FIRST = {
  1: 5, 2: 4, 3: 12, 4: 9, 5: 22, 6: 9, 7: 19, 8: 17, 9: 34, 10: 15,
  11: 28, 12: 41, 13: 34, 14: 13, 16: 33, 17: 39, 18: 25, 19: 38,
  22: 22, 26: 26, 34: 25, 38: 28, 46: 36, 62: 41,
};
// published first-appearance circle M (K2549 README; null = not recorded here)
const FIRST_M = {
  11: [27625], 38: [320450], 16: [69745, 99905], 9: [32045], 13: [61625],
  46: [791282], 19: [160225], 17: [105625], 12: [71825], 62: [2101250],
};

const tmp = '/tmp/valcfg';
fs.mkdirSync(tmp, { recursive: true });
const rows = [];
let allOk = true;

for (const q0 of Object.keys(FIRST).map(Number).sort((a, b) => a - b)) {
  const first = FIRST[q0];
  for (const [tag, s, expect] of [['below', first - 2, 'NO_CONFIG'], ['at', first - 1, 'CONFIG_FOUND']]) {
    const f = `${tmp}/q${q0}-s${s}.json`;
    execFileSync(process.execPath, ['config_enum.js', '--q0', String(q0), '--s', String(s), '--json', f],
      { stdio: ['ignore', 'ignore', 'ignore'] });
    const j = JSON.parse(fs.readFileSync(f, 'utf8'));
    const Mset = [...new Set(j.configs.map(c => c.M))].sort((a, b) => a - b);
    let mOk = null;
    if (expect === 'CONFIG_FOUND' && FIRST_M[q0]) {
      mOk = Mset.length === FIRST_M[q0].length && Mset.every((m, i) => m === FIRST_M[q0][i]);
    }
    // all configs at s=first-1 must have minSpan5 exactly s
    let spanExact = null;
    if (expect === 'CONFIG_FOUND') spanExact = j.configs.every(c => c.minSpan5 === s);
    const ok = j.verdict === expect && (mOk === null || mOk) && (spanExact === null || spanExact);
    if (!ok) allOk = false;
    rows.push({
      q0, first, tag, s, expect, verdict: j.verdict, ok,
      configs: j.configsFound, minSpan5OverCircles: j.minSpan5OverCircles,
      configMSet: Mset, publishedM: FIRST_M[q0] || null, mOk, spanExact,
      pairs: j.pairs, survivors: j.survivors, uniqueG: j.uniqueG,
      circles5: j.circlesWith5Plus, uvFails: j.uvOnCircleFails,
    });
    console.error(`q0=${q0} first=${first} s=${s} ${j.verdict} ok=${ok} configs=${j.configsFound} M=${JSON.stringify(Mset)}`);
  }
}

const out = { allOk, nRuns: rows.length, rows };
fs.writeFileSync(process.argv[process.argv.indexOf('--json') + 1], JSON.stringify(out, null, 1) + '\n');
console.log(JSON.stringify({ allOk, nRuns: rows.length }));
