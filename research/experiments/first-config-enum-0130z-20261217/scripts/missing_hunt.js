#!/usr/bin/env node
// missing_hunt.js — universal lower-bound ladder for denominators q0 <= 64
// with no admissible M <= 10^6 (mscan gap): probe s=100; on a CONFIG hit,
// binary-search the exact first(q0) between the last NO_CONFIG level and 100.
// Usage: node missing_hunt.js --json missing-hunt.json [--s 100]
'use strict';
const { execFileSync } = require('child_process');
const fs = require('fs');

const SETTLED = new Set([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16,
  17, 18, 19, 20, 21, 22, 23, 24, 26, 28, 30, 32, 34, 38, 46, 62]);
const MISSING = [];
for (let q = 3; q <= 64; q++) if (!SETTLED.has(q)) MISSING.push(q);

const S = parseInt(process.argv[process.argv.indexOf('--s') + 1] || '100', 10);
const tmp = '/tmp/huntcfg';
fs.mkdirSync(tmp, { recursive: true });

function run(q0, s) {
  const f = `${tmp}/q${q0}-s${s}.json`;
  execFileSync(process.execPath, ['config_enum.js', '--q0', String(q0), '--s', String(s), '--json', f],
    { stdio: ['ignore', 'ignore', 'ignore'] });
  return JSON.parse(fs.readFileSync(f, 'utf8'));
}

const rows = [];
for (const q0 of MISSING) {
  const j = run(q0, S);
  const row = { q0, probeS: S, verdict: j.verdict, minSpan5OverCircles: j.minSpan5OverCircles };
  if (j.verdict === 'CONFIG_FOUND') {
    // bracket: lo = largest known NO_CONFIG s (40 from the all-denominator run), hi = s with config
    let lo = 40, hi = S; // config at hi, none at lo (all-denominator s=40)
    while (hi - lo > 1) {
      const mid = (lo + hi) >> 1;
      const jm = run(q0, mid);
      if (jm.verdict === 'CONFIG_FOUND') hi = mid; else lo = mid;
    }
    const jc = run(q0, hi);
    row.first = hi + 1;
    row.configMSet = [...new Set(jc.configs.map(c => c.M))].sort((a, b) => a - b);
    row.noConfigAt = lo;
  } else {
    row.firstLowerBound = S + 2; // universal: no config with span <= S
  }
  rows.push(row);
  console.error(JSON.stringify(row));
}

const out = { probeS: S, baseNoConfig: 40, rows };
fs.writeFileSync(process.argv[process.argv.indexOf('--json') + 1], JSON.stringify(out, null, 1) + '\n');
const found = rows.filter(r => r.first);
console.log(JSON.stringify({ probed: rows.length, found: found.map(r => [r.q0, r.first]), minBounds: rows.filter(r => !r.first).map(r => [r.q0, r.firstLowerBound]) }));
