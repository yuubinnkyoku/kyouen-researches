#!/usr/bin/env node
// xcheck.js — cross-checks for the mncase kit.
//
//   regress: compare a fresh `ksolve.js mscan HMIN HMAX` run against the
//            published mscan JSON (hit sets must be identical, deterministic).
//   gscanx:  compare fresh `ksolve.js gscan h TMAX` runs (assumption-free
//            (t,b) enumeration + full class verification) against the
//            published mscan rosters restricted to the same box — an
//            independent completeness cross-check of the MN reduction.
//
// Usage:
//   node xcheck.js regress <published-mscan.json> <fresh-mscan.json>
//   node xcheck.js gscanx  <published-mscan.json> <TMAX> <gscan-h.json> [...]
'use strict';
const fs = require('fs');
const mode = process.argv[2];

function hitKey(x) { return x.M + ':' + x.kx + ':' + x.t + ':' + x.b; }

if (mode === 'regress') {
  const pub = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
  const reg = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
  const out = { mode: 'regress', bands: [], allPass: true };
  for (const per of pub.perH) {
    if (per.h > reg.perH[reg.perH.length - 1].h) break;
    const rp = reg.perH.find(p => p.h === per.h);
    const a = per.hits.map(hitKey).sort();
    const b = rp.hits.map(hitKey).sort();
    const match = JSON.stringify(a) === JSON.stringify(b);
    out.bands.push({ h: per.h, published: a.length, fresh: b.length, match });
    if (!match) out.allPass = false;
  }
  console.log(JSON.stringify(out));
} else if (mode === 'gscanx') {
  const pub = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
  const TMAX = +process.argv[4];
  const out = { mode: 'gscanx', TMAX, bands: [], allPass: true };
  for (let i = 5; i < process.argv.length; i++) {
    const g = JSON.parse(fs.readFileSync(process.argv[i], 'utf8'));
    const h = g.h;
    const per = pub.perH.find(p => p.h === h);
    const inBox = per.hits.filter(x => x.t <= TMAX && x.b <= TMAX).map(hitKey).sort();
    const gh = g.hits.map(hitKey).sort();
    const match = JSON.stringify(inBox) === JSON.stringify(gh);
    out.bands.push({ h, mscanInBox: inBox.length, gscan: gh.length, match });
    if (!match) out.allPass = false;
  }
  console.log(JSON.stringify(out));
} else { console.error('unknown mode'); process.exit(1); }
