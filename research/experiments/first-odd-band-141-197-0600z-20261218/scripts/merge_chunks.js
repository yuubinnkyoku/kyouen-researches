#!/usr/bin/env node
// merge_chunks.js — merge config_enum_chunk.js partial outputs into the
// config_enum_big.js-equivalent verdict for the full sector [1..s].
//
// Records for the same g across chunks are deterministic-identical
// (boxPoints(g,q0,s) does not depend on the chunk), so global dedup by g is
// exact; the merge asserts identity on duplicate keys (a cross-check that
// would catch any nondeterminism or corruption).
//
// Usage: node merge_chunks.js --q0 99 --s 313 --json out.json chunk1.json chunk2.json ...
'use strict';

function parseArgs() {
  const a = { json: null };
  const argv = process.argv.slice(2);
  const files = [];
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--q0') a.q0 = parseInt(argv[++i], 10);
    else if (argv[i] === '--s') a.s = parseInt(argv[++i], 10);
    else if (argv[i] === '--json') a.json = argv[++i];
    else files.push(argv[i]);
  }
  if (!(a.q0 >= 1) || !(a.s >= 1) || files.length === 0)
    throw new Error('need --q0, --s, and chunk files');
  a.files = files;
  return a;
}

function main() {
  const a = parseArgs();
  const fs = require('fs');
  const circleMap = new Map();
  let pairs = 0, survivors = 0, uniqueGLocalSum = 0, denomExactScans = 0, uvFails = 0;
  let dupKeys = 0, dupConflicts = 0;
  const ranges = [];
  let vCount = null;

  for (const f of a.files) {
    const d = JSON.parse(fs.readFileSync(f, 'utf8'));
    if (d.q0 !== a.q0 || d.s !== a.s) throw new Error('q0/s mismatch in ' + f);
    if (vCount === null) vCount = d.vCount;
    else if (d.vCount !== vCount) throw new Error('vCount mismatch in ' + f);
    ranges.push([d.uxlo, d.uxhi]);
    pairs += d.pairs;
    survivors += d.survivors;
    uniqueGLocalSum += d.uniqueGLocalSum;
    denomExactScans += d.denomExactScans;
    uvFails += d.uvOnCircleFails;
    for (const c of d.circles) {
      const key = c.g[0] + ',' + c.g[1];
      const prev = circleMap.get(key);
      if (prev === undefined) {
        circleMap.set(key, c);
      } else {
        dupKeys++;
        const same = prev.M === c.M && prev.nPoints === c.nPoints &&
          prev.minSpan5 === c.minSpan5 &&
          JSON.stringify(prev.points) === JSON.stringify(c.points) &&
          JSON.stringify(prev.subset) === JSON.stringify(c.subset);
        if (!same) dupConflicts++;
        if (c.minSpan5 < prev.minSpan5) circleMap.set(key, c);
      }
    }
  }

  // coverage check: [1..s] must be partitioned exactly by the chunk ranges
  ranges.sort((x, y) => x[0] - y[0]);
  let expect = 1, coverOK = true;
  for (const [lo, hi] of ranges) {
    if (lo !== expect) { coverOK = false; break; }
    expect = hi + 1;
  }
  if (expect !== a.s + 1) coverOK = false;

  const circles5 = [...circleMap.values()];
  circles5.sort((p, r) => p.M - r.M || p.g[0] - r.g[0] || p.g[1] - r.g[1]);
  let minSpan5Global = null, minSpan5Circle = null;
  for (const c of circles5) {
    if (minSpan5Global === null || c.minSpan5 < minSpan5Global) {
      minSpan5Global = c.minSpan5;
      minSpan5Circle = { g: c.g, M: c.M, nPoints: c.nPoints, minSpan5: c.minSpan5 };
    }
  }
  const configs = circles5.filter(c => c.minSpan5 <= a.s);

  const out = {
    q0: a.q0, s: a.s, chunkFiles: a.files,
    coverageOK: coverOK, ranges: ranges,
    vCount: vCount,
    pairs: pairs, survivors: survivors,
    uniqueGLocalSum: uniqueGLocalSum,
    denomExactScans: denomExactScans,
    uvOnCircleFails: uvFails,
    dupKeys: dupKeys, dupConflicts: dupConflicts,
    circlesWith5Plus: circles5.length,
    configsFound: configs.length,
    minSpan5OverCircles: minSpan5Global,
    minSpan5Circle: minSpan5Circle,
    verdict: configs.length > 0 ? 'CONFIG_FOUND' : 'NO_CONFIG',
    configs: configs.map(c => ({
      g: c.g, M: c.M, nPoints: c.nPoints, minSpan5: c.minSpan5,
      points: c.points, subset: c.subset,
    })),
  };
  const json = JSON.stringify(out, null, 1);
  if (a.json) fs.writeFileSync(a.json, json + '\n');
  process.stdout.write(JSON.stringify({
    q0: a.q0, s: a.s, coverageOK: coverOK, pairs: pairs, survivors: survivors,
    dupKeys: dupKeys, dupConflicts: dupConflicts,
    circles5: circles5.length, configs: configs.length,
    minSpan5: minSpan5Global, verdict: out.verdict,
  }) + '\n');
}
main();
