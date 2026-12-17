#!/usr/bin/env node
'use strict';
// cross67.js — m=67 workload census aggregation / structure crosscheck (0145z lane).
//
// Input: the published per-assignment census
//   research/experiments/circle-67-m68-closure-0030z-20261217/output/workload67.jsonl
//   (12570 rows {idx,k,extras:[[c,a,b],...],effBound_12,xr2_enumerated}; the file
//   is a JSON array pretty-printed with indent 1 despite the .jsonl name).
//
// What it does (search-free, no engine dependencies):
//   1. aggregate the 12570 assignment rows to the 361 t-structures
//      (key = k | sorted multiset of (c, l2) over extras),
//   2. derive the canonical structure label (u=1, d=2, q=5, L{N}=N; suffix
//      = total copies = c+1; '+'-joined, class order),
//   3. verify: 12570 rows, 361 structures, per-structure assignment
//      uniformity (all assignments of a structure share one count),
//      all-t=1 anchors 94010103392 / 375137385304 / 1375345077648,
//      grand total 3213690216312, the 16 zero rows (k3 L37x2, k2 L41x2),
//   4. write output/structure-table.json,
//   5. optional --proj67 <proj67.json>: crosscheck every structure against
//      the XCOUNT per-structure table (nAssigns and enumerated*nAssigns),
//      write output/census-crosscheck.json with the 361/361 verdict.
//
// Node 22, no dependencies. Deterministic.

const fs = require('fs');
const path = require('path');

function loadCensus(p) {
  const raw = fs.readFileSync(p, 'utf8');
  const t = raw.trim();
  if (t.startsWith('[')) return JSON.parse(t);
  const rows = [];
  for (const line of t.split('\n')) if (line.trim()) rows.push(JSON.parse(line));
  return rows;
}
function skey(k, extras) {
  return k + '|' + extras
    .map(e => [e[0], e[1] * e[1] + e[2] * e[2]])
    .sort((p, q) => p[0] - q[0] || p[1] - q[1])
    .map(x => x.join(':')).join('|');
}
function labelOf(key) {
  const items = key.split('|').slice(1).filter(x => x !== '');
  if (items.length === 0) return 't1';
  return items
    .map(it => { const [c, l2s] = it.split(':'); return { c: Number(c), l2: Number(l2s) }; })
    .sort((p, q) => p.l2 - q.l2 || p.c - q.c)
    .map(x => x.l2 === 1 ? 'u' + (x.c + 1) : x.l2 === 2 ? 'd' + (x.c + 1)
      : x.l2 === 5 ? 'q' + (x.c + 1) : 'L' + x.l2 + 'x' + (x.c + 1))
    .join('+');
}

const args = process.argv.slice(2);
const censusPath = args[0];
if (!censusPath) { console.error('usage: cross67.js <workload67.jsonl> [--proj67 <proj67.json>] [--out <dir>]'); process.exit(2); }
const projPath = (args.indexOf('--proj67') >= 0) ? args[args.indexOf('--proj67') + 1] : null;
const outDir = (args.indexOf('--out') >= 0) ? args[args.indexOf('--out') + 1] : path.join(__dirname, '..', 'output');

const rows = loadCensus(censusPath);
const agg = new Map();
let grand = 0n;
const byK = { 2: 0n, 3: 0n, 4: 0n };
const zeros = [];
for (const r of rows) {
  const key = skey(r.k, r.extras);
  let a = agg.get(key);
  if (!a) { a = { k: r.k, n: 0, sum: 0n, vals: new Set() }; agg.set(key, a); }
  a.n++; a.sum += BigInt(r.xr2_enumerated); a.vals.add(r.xr2_enumerated);
  grand += BigInt(r.xr2_enumerated);
  byK[r.k] += BigInt(r.xr2_enumerated);
  if (BigInt(r.xr2_enumerated) === 0n) zeros.push(r.idx);
}
const structures = [...agg.entries()].map(([key, a]) => ({
  k: a.k, label: labelOf(key), nAssigns: a.n,
  perAssign: (a.sum / BigInt(a.n)).toString(), sum: a.sum.toString(),
  uniform: a.vals.size === 1
})).sort((p, q) => p.k - q.k || (p.label < q.label ? -1 : 1));
const pubStructures = structures.map(s => ({ k: s.k, label: s.label, nAssigns: s.nAssigns, perAssign: s.perAssign, sum: s.sum }));

// checks against the published constants (0030z K2551 README / engine derive)
let pass = 0, fail = 0;
function chk(name, cond, data) {
  if (cond) { pass++; console.error(' PASS ' + name); }
  else { fail++; console.error(' FAIL ' + name + ' ' + JSON.stringify(data)); }
}
chk('rows 12570', rows.length === 12570, rows.length);
chk('structures 361', structures.length === 361, structures.length);
chk('assigns by k 1948/3643/6979',
  structures.filter(s => s.k === 4).reduce((x, s) => x + s.nAssigns, 0) === 1948 &&
  structures.filter(s => s.k === 3).reduce((x, s) => x + s.nAssigns, 0) === 3643 &&
  structures.filter(s => s.k === 2).reduce((x, s) => x + s.nAssigns, 0) === 6979, {});
chk('uniform within structure', structures.every(s => s.uniform),
  structures.filter(s => !s.uniform).map(s => s.label));
const t1 = { 4: '94010103392', 3: '375137385304', 2: '1375345077648' };
for (const k of [4, 3, 2]) {
  const s = structures.find(x => x.k === k && x.label === 't1');
  chk('anchor k' + k + ' t1', s && s.perAssign === t1[k] && s.nAssigns === 1, s && s.perAssign);
}
chk('grand 3213690216312', grand === 3213690216312n, grand.toString());
chk('byK k4 144055602960', byK[4] === 144055602960n, byK[4].toString());
chk('byK k3 614963937824', byK[3] === 614963937824n, byK[3].toString());
chk('byK k2 2454670675528', byK[2] === 2454670675528n, byK[2].toString());
chk('16 zero rows', zeros.length === 16, zeros.length);
chk('zero rows are k3 L37x2 (8) + k2 L41x2 (8)',
  zeros.length === 16 && zeros[0] === 5311 && zeros[7] === 5318 && zeros[8] === 10102 && zeros[15] === 10109, zeros);
const z1 = structures.find(s => s.k === 3 && s.label === 'L37x2');
const z2 = structures.find(s => s.k === 2 && s.label === 'L41x2');
chk('k3 L37x2 all zero', z1 && z1.sum === '0' && z1.nAssigns === 8, z1 && z1.sum);
chk('k2 L41x2 all zero', z2 && z2.sum === '0' && z2.nAssigns === 8, z2 && z2.sum);

fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(path.join(outDir, 'structure-table.json'),
  JSON.stringify({
    meta: {
      mode: 'cross67-structure-table', generated: new Date().toISOString(),
      source: 'workload67 census (0030z K2551), aggregated to t-structures',
      semantics: 'per-assignment xr2 enumeration counts; uniform within a structure (class symmetry)'
    },
    grandTotal: grand.toString(),
    byK: { 4: byK[4].toString(), 3: byK[3].toString(), 2: byK[2].toString() },
    nStructures: structures.length, nAssigns: rows.length,
    zeroAssignments: zeros,
    structures: pubStructures
  }) + '\n');
console.error('wrote ' + path.join(outDir, 'structure-table.json'));

// optional crosscheck vs the XCOUNT per-structure table
if (projPath) {
  const proj = JSON.parse(fs.readFileSync(projPath, 'utf8'));
  // XCOUNT table keys by label; map label -> census structure directly
  const byLabel = new Map(structures.map(s => [s.k + '|' + s.label, s]));
  let match = 0; const mism = [];
  for (const kk of ['2', '3', '4']) {
    for (const sc of proj.k[kk].subcases) {
      const c = byLabel.get(Number(kk) + '|' + sc.label);
      const myTot = BigInt(sc.enumerated) * BigInt(sc.nAssigns);
      if (c && c.nAssigns === sc.nAssigns && BigInt(c.sum) === myTot) match++;
      else mism.push({ k: kk, label: sc.label, myN: sc.nAssigns, cenN: c ? c.nAssigns : null, myTot: myTot.toString(), cenSum: c ? c.sum : null });
    }
  }
  const nChecked = proj.k['2'].subcases.length + proj.k['3'].subcases.length + proj.k['4'].subcases.length;
  chk('crosscheck 361/361 vs proj67', match === nChecked && mism.length === 0, { match, mism: mism.length });
  fs.writeFileSync(path.join(outDir, 'census-crosscheck.json'),
    JSON.stringify({
      meta: {
        mode: 'census-crosscheck', generated: new Date().toISOString(),
        census: '0030z K2551 workload67 (XR2 F-side class-vector counter)',
        xcount: '0145z XCOUNT (E-side suffix-table class counter, pin-aware)'
      },
      structuresChecked: nChecked, match, mismatch: mism.length, allMatch: mism.length === 0,
      xcountGrandTotal: '3213690216312', censusGrandTotal: grand.toString(),
      equal: grand === 3213690216312n,
      mismatches: mism
    }, null, 1) + '\n');
  console.error('wrote ' + path.join(outDir, 'census-crosscheck.json'));
}
console.log(JSON.stringify({ pass, fail, grandTotal: grand.toString(), nStructures: structures.length, nAssigns: rows.length }));
process.exitCode = fail ? 1 : 0;
