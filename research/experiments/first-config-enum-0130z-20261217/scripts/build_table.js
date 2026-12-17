#!/usr/bin/env node
// build_table.js — consolidate the complete first(q0) table for q0=1..80
// from the local run files, verifying each entry against its certification runs.
'use strict';
const fs = require('fs');
const J = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));

// ---- hardcoded claims, verified below against run files ----
// known: published values (K2543/K2546/K2547/K2549), witness M from validate-known.json
// new:  this session (config enumeration), witness M from hunt/bracket/ext files
const CLAIMS = {
  1:{first:5,src:'published'}, 2:{first:4,src:'published'},
  3:{first:12,src:'published'}, 4:{first:9,src:'published'},
  5:{first:22,src:'published'}, 6:{first:9,src:'published'},
  7:{first:19,src:'published'}, 8:{first:17,src:'published'},
  9:{first:34,src:'published'}, 10:{first:15,src:'published'},
  11:{first:28,src:'published'}, 12:{first:41,src:'published'},
  13:{first:34,src:'published'}, 14:{first:13,src:'published'},
  15:{first:88,src:'bracket',files:['new15-s86.json','new15-s87.json'],M:[571909]},
  16:{first:33,src:'published'}, 17:{first:39,src:'published'},
  18:{first:25,src:'published'}, 19:{first:38,src:'published'},
  20:{first:61,src:'bracket',files:['br-q20-s59.json','br-q20-s60.json'],M:[433381]},
  21:{first:82,src:'bracket',files:['new21-s80.json','new21-s81.json'],M:[1022125]},
  22:{first:22,src:'published'}, 23:{first:47,src:'bracket',files:['br-q23-s45.json','br-q23-s46.json'],M:[386425]},
  24:{first:54,src:'bracket',files:['br-q24-s52.json','br-q24-s53.json'],M:[416585]},
  25:{first:89,src:'hunt',M:[1769377]}, 26:{first:26,src:'published'},
  27:{first:78,src:'hunt',M:[1147925]}, 28:{first:60,src:'bracket',files:['br-q28-s58.json','br-q28-s59.json'],M:[801125]},
  29:{first:64,src:'hunt',M:[1022125]}, 30:{first:61,src:'bracket',files:['br-q30-s59.json','br-q30-s60.json'],M:[811801]},
  31:{first:67,src:'hunt',M:[1050625]}, 32:{first:49,src:'bracket',files:['br-q32-s47.json','br-q32-s48.json'],M:[801125]},
  33:{first:85,src:'hunt',M:[2166905]}, 34:{first:25,src:'published'},
  35:{first:109,src:'bracket',files:['b35.json'],M:[5138981]},
  36:{first:73,src:'hunt',M:[2111525,2586025]}, 37:{first:80,src:'hunt',M:[2401165]},
  38:{first:28,src:'published'}, 39:{first:125,src:'bracket',files:['b39.json'],M:[8246005]},
  40:{first:81,src:'hunt',M:[3129361]}, 41:{first:86,src:'hunt',M:[4119025]},
  42:{first:63,src:'hunt',M:[1858610]}, 43:{first:87,src:'hunt',M:[4096105]},
  44:{first:81,src:'hunt',M:[3360565]}, 45:{first:170,src:'bracket',files:['b45.json'],M:[15597517]},
  46:{first:36,src:'published'}, 47:{first:95,src:'hunt',M:[7193425]},
  48:{first:93,src:'hunt',M:[4938245]}, 49:{first:103,src:'bracket',files:['b49.json'],M:[6255001]},
  50:{first:67,src:'hunt',M:[3246898]}, 51:{first:146,src:'bracket',files:['b51.json'],M:[16419065]},
  52:{first:101,src:'hunt',M:[6834085,7865645]}, 53:{first:107,src:'bracket',files:['b53.json'],M:[11153545]},
  54:{first:53,src:'hunt',M:[2295850]}, 55:{first:148,src:'bracket',files:['b55.json'],M:[18684889]},
  56:{first:93,src:'hunt',M:[8117245]}, 57:{first:132,src:'bracket',files:['b57.json'],M:[14585405]},
  58:{first:48,src:'hunt',M:[2044250]}, 59:{first:119,src:'bracket',files:['b59.json'],M:[13818025,16835185]},
  60:{first:125,src:'bracket',files:['q60-s123.json','q60-s124.json'],M:[13926757]},
  61:{first:123,src:'one-run',files:['q61-s122.json'],M:[17732065,17916385]},
  62:{first:41,src:'published'},
  63:{first:190,src:'one-run',files:['q63-s211-big.json'],M:[51642565]},
  64:{first:72,src:'hunt',M:[5499125]},
  65:{first:160,src:'one-run',files:['ext-q65-close.json'],M:[38551193]},
  66:{first:60,src:'one-run',files:['ext-q66-s100.json'],M:[4333810]},
  67:{first:129,src:'one-run',files:['ext-q67-close.json'],M:[21376225]},
  68:{first:88,src:'one-run',files:['ext-q68-s100.json'],M:[10050125]},
  69:{first:156,src:'one-run',files:['ext-q69-close.json'],M:[30363125]},
  70:{first:90,src:'one-run',files:['ext-q70-s100.json'],M:[10277962]},
  71:{first:143,src:'one-run',files:['ext-q71-s150.json'],M:[28404025]},
  72:{first:117,src:'one-run',files:['ext-q72-s150.json'],M:[21678485]},
  73:{first:147,src:'one-run',files:['ext-q73-close.json'],M:[29995225]},
  74:{first:59,src:'one-run',files:['ext-q74-s100.json'],M:[4802330]},
  75:{first:226,src:'one-run',files:['ext-q75-close.json'],M:[82108501]},
  76:{first:114,src:'one-run',files:['ext-q76-close.json'],M:[20661485]},
  77:{first:155,src:'one-run',files:['ext-q77-close.json'],M:[51323185]},
  78:{first:94,src:'one-run',files:['ext-q78-s100.json'],M:[18632450]},
  79:{first:126,src:'one-run',files:['ext-q79-close.json'],M:[28496845]},
  80:{first:147,src:'one-run',files:['ext-q80-s150.json'],M:[37922053]},
};

const fails = [];
const rows = [];
for (const q of Object.keys(CLAIMS).map(Number).sort((a,b)=>a-b)) {
  const c = CLAIMS[q];
  const row = { q0: q, first: c.first, src: c.src, witnessM: c.M || null };
  if (c.src === 'bracket' && c.files) {
    const lo = J(c.files[0]), hi = c.files[1] ? J(c.files[1]) : null;
    if (c.files.length === 1) { // bracket.js summary {first, configMSet, noConfigAt, configAt}
      if (lo.first !== c.first) fails.push(`q${q}: b-file first=${lo.first} != ${c.first}`);
      if (lo.noConfigAt !== c.first - 2) fails.push(`q${q}: noConfigAt=${lo.noConfigAt} != ${c.first-2}`);
      if (lo.configAt !== c.first - 1) fails.push(`q${q}: configAt=${lo.configAt} != ${c.first-1}`);
      if (JSON.stringify(lo.configMSet) !== JSON.stringify(c.M)) fails.push(`q${q}: configMSet mismatch`);
      row.runs = { noConfigAt: lo.noConfigAt, configAt: lo.configAt };
    } else {
      if (lo.verdict !== 'NO_CONFIG') fails.push(`q${q}: s=${c.first-2} verdict=${lo.verdict}`);
      if (lo.minSpan5OverCircles !== c.first - 1) fails.push(`q${q}: s=${c.first-2} minSpan5=${lo.minSpan5OverCircles} != ${c.first-1}`);
      if (hi.verdict !== 'CONFIG_FOUND') fails.push(`q${q}: s=${c.first-1} verdict=${hi.verdict}`);
      if (hi.minSpan5OverCircles !== c.first - 1) fails.push(`q${q}: s=${c.first-1} minSpan5=${hi.minSpan5OverCircles} != ${c.first-1}`);
      const wm = hi.configs.map(x => x.M).filter((v,i,a)=>a.indexOf(v)===i).sort((a,b)=>a-b);
      if (c.M && JSON.stringify(wm) !== JSON.stringify(c.M)) fails.push(`q${q}: witness M ${JSON.stringify(wm)} != ${JSON.stringify(c.M)}`);
      row.runs = { noConfigAt: c.first - 2, configAt: c.first - 1 };
    }
  } else if (c.src === 'one-run') {
    const r = J(c.files[0]);
    if (r.verdict !== 'CONFIG_FOUND') fails.push(`q${q}: one-run verdict=${r.verdict}`);
    if (r.minSpan5OverCircles !== c.first - 1) fails.push(`q${q}: one-run minSpan5=${r.minSpan5OverCircles} != ${c.first-1}`);
    if (!c.M.includes(r.minSpan5Circle.M)) fails.push(`q${q}: one-run M=${r.minSpan5Circle.M} not in ${JSON.stringify(c.M)}`);
    row.runs = { singleRunS: r.s, lemma: 'first = minSpan5OverCircles + 1 (CONFIG_FOUND)' };
  } else if (c.src === 'hunt') {
    const hunt = J('missing-hunt.json');
    const r = hunt.rows.find(x => x.q0 === q);
    if (!r) fails.push(`q${q}: not in missing-hunt.json`);
    else {
      if (r.first !== c.first) fails.push(`q${q}: hunt first=${r.first} != ${c.first}`);
      if (r.noConfigAt !== c.first - 2) fails.push(`q${q}: hunt noConfigAt=${r.noConfigAt} != ${c.first-2}`);
      if (r.minSpan5OverCircles !== c.first - 1) fails.push(`q${q}: hunt minSpan5=${r.minSpan5OverCircles} != ${c.first-1}`);
      if (JSON.stringify(r.configMSet) !== JSON.stringify(c.M)) fails.push(`q${q}: hunt configMSet mismatch`);
      row.runs = { noConfigAt: r.noConfigAt, configAtProbeS: r.probeS };
    }
  } else if (c.src === 'published') {
    const vk = J('validate-known.json');
    const rs = vk.rows.filter(x => x.q0 === q);
    const lo = rs.find(x => x.s === c.first - 2), hi = rs.find(x => x.s === c.first - 1);
    if (!lo || !hi) fails.push(`q${q}: validate-known rows missing for s=${c.first-2}/${c.first-1}`);
    else {
      if (lo.verdict !== 'NO_CONFIG' || !lo.ok) fails.push(`q${q}: validate s=${c.first-2} ${lo.verdict} ok=${lo.ok}`);
      if (hi.verdict !== 'CONFIG_FOUND' || !hi.ok) fails.push(`q${q}: validate s=${c.first-1} ${hi.verdict} ok=${hi.ok}`);
      if (hi.minSpan5OverCircles !== c.first - 1) fails.push(`q${q}: validate minSpan5=${hi.minSpan5OverCircles} != ${c.first-1}`);
      row.runs = { noConfigAt: c.first - 2, configAt: c.first - 1 };
    }
  }
  rows.push(row);
}
const out = {
  title: 'first(q0) complete table, q0=1..80 (reduced center denominator q0, 5-point concyclic config, single residue class, m>=5)',
  generated: '2026-12-17 0130z session (config enumeration method; see README)',
  n: rows.length,
  allChecksPass: fails.length === 0,
  fails: fails,
  rows: rows,
};
fs.writeFileSync('first-table-q0-1-80.json', JSON.stringify(out, null, 1) + '\n');
console.log(JSON.stringify({ n: rows.length, allChecksPass: fails.length === 0, fails: fails.slice(0, 20) }));
