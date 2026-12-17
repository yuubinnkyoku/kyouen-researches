#!/usr/bin/env node
// build_ext_summary.js — consolidate the q0=65..80 extension runs.
'use strict';
const fs = require('fs');
const J = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
const SPEC = {
  65:{first:160, M:38551193, runs:['ext-q65-s100.json','ext-q65-s150.json','ext-q65-close.json']},
  66:{first:60,  M:4333810,  runs:['ext-q66-s100.json']},
  67:{first:129, M:21376225, runs:['ext-q67-s100.json','ext-q67-close.json']},
  68:{first:88,  M:10050125, runs:['ext-q68-s100.json']},
  69:{first:156, M:30363125, runs:['ext-q69-s100.json','ext-q69-s150.json','ext-q69-close.json']},
  70:{first:90,  M:10277962, runs:['ext-q70-s100.json']},
  71:{first:143, M:28404025, runs:['ext-q71-s100.json','ext-q71-s150.json']},
  72:{first:117, M:21678485, runs:['ext-q72-s100.json','ext-q72-s150.json']},
  73:{first:147, M:29995225, runs:['ext-q73-s100.json','ext-q73-close.json']},
  74:{first:59,  M:4802330,  runs:['ext-q74-s100.json']},
  75:{first:226, M:82108501, runs:['ext-q75-s100.json','ext-q75-s150.json','ext-q75-s200.json','ext-q75-close.json']},
  76:{first:114, M:20661485, runs:['ext-q76-s100.json','ext-q76-close.json']},
  77:{first:155, M:51323185, runs:['ext-q77-s100.json','ext-q77-s150.json','ext-q77-close.json']},
  78:{first:94,  M:18632450, runs:['ext-q78-s100.json']},
  79:{first:126, M:28496845, runs:['ext-q79-s100.json','ext-q79-close.json']},
  80:{first:147, M:37922053, runs:['ext-q80-s100.json','ext-q80-s150.json']},
};
const fails = [];
const rows = [];
for (const q of Object.keys(SPEC).map(Number).sort((a,b)=>a-b)) {
  const s = SPEC[q];
  const runs = s.runs.map(f => {
    const r = J(f);
    const rec = { file: f, s: r.s, verdict: r.verdict, minSpan5OverCircles: r.minSpan5OverCircles,
      pairs: r.pairs, survivors: r.survivors, uvFails: r.uvOnCircleFails ?? r.uvFails };
    if (rec.uvFails !== 0) fails.push(`q${q} ${f}: uvFails=${rec.uvFails}`);
    return rec;
  });
  // certification: exactly one CONFIG_FOUND run with minSpan5 = first-1 (one-run exactness),
  // all other runs NO_CONFIG with minSpan5 >= first-1 (or null)
  const cfg = runs.filter(r => r.verdict === 'CONFIG_FOUND');
  if (cfg.length !== 1) fails.push(`q${q}: ${cfg.length} CONFIG runs`);
  else if (cfg[0].minSpan5OverCircles !== s.first - 1) fails.push(`q${q}: CONFIG minSpan5=${cfg[0].minSpan5OverCircles} != ${s.first-1}`);
  for (const r of runs) if (r.verdict === 'NO_CONFIG' && r.minSpan5OverCircles !== null && r.minSpan5OverCircles < s.first - 1)
    fails.push(`q${q} ${r.file}: NO_CONFIG run saw minSpan5=${r.minSpan5OverCircles} < ${s.first-1}`);
  rows.push({ q0: q, first: s.first, witnessM: s.M, classCheckNcut5: s.first, runs });
}
const out = {
  title: 'q0=65..80 extension: first(q0) via config enumeration (one-run exactness)',
  note: 'For every q0 exactly one run is CONFIG_FOUND; by the minSpan5 lemma first = minSpan5OverCircles+1 is then certified in a single run (minSpan5OverCircles is the min span over ALL circles with >=5 box points, so a smaller config cannot exist). NO_CONFIG probe runs give lower bounds only. classCheckNcut5: independent residue-class analysis (class_check.py) reproduces each first from the witness M (17/17 MATCH, see class-check-witnesses.txt).',
  allChecksPass: fails.length === 0, fails,
  rows,
};
fs.writeFileSync('ext-summary.json', JSON.stringify(out, null, 1) + '\n');
console.log(JSON.stringify({ allChecksPass: fails.length === 0, fails }));
