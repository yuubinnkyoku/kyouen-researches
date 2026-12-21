#!/usr/bin/env node
// regen_provenance_2130z.js — regenerate all window witnesses from the published
// tables' argmax + chain witnesses (documented generation logic of sw64_audit.py
// for sw64 and sw_chain_audit.js for sw67/68/69, re-implemented independently)
// and byte-compare against the fetched repo files (provenance axis).
'use strict';
const fs = require('fs');
const J = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
const K64 = '/home/user/work/kit1830/output';
const K15 = '/home/user/work/kit2015/output';

function regen64(face, tab, pts) {
  const [m, d, x0, y0] = tab[face.w + ',' + face.b];
  const q = [];
  for (const [x, y] of pts) {
    let u = x, v = y;
    if (d & 1) { const t = u; u = v; v = t; }
    if (d & 2) u = 63 - u;
    if (d & 4) v = 63 - v;
    if (x0 <= u && u < x0 + face.w && y0 <= v && v < y0 + face.b) q.push([u - x0, v - y0]);
  }
  if (q.length !== m) throw new Error('count mismatch ' + face.w + 'x' + face.b);
  return JSON.stringify({ w: face.w, b: face.b, T: m, baseline: face.baseline, window: [d, x0, y0], witness: q.map(([u, v]) => u * face.b + v).sort((a, b) => a - b) }, null, 1);
}
function regen2015(face, tab, pts) {
  const W0 = Math.max(...pts.map(p => p[0])) + 1, B0 = Math.max(...pts.map(p => p[1])) + 1;
  const trs = [
    (x, y) => [x, y], (x, y) => [B0 - 1 - y, x], (x, y) => [W0 - 1 - x, B0 - 1 - y], (x, y) => [y, W0 - 1 - x],
    (x, y) => [W0 - 1 - x, y], (x, y) => [x, B0 - 1 - y], (x, y) => [y, x], (x, y) => [B0 - 1 - y, W0 - 1 - x],
  ];
  const [m, d, x0, y0] = tab[face.w + ',' + face.b];
  const q = [];
  for (const [x, y] of pts) {
    const [u, v] = trs[d](x, y);
    if (x0 <= u && u < x0 + face.w && y0 <= v && v < y0 + face.b) q.push([u - x0, v - y0]);
  }
  if (q.length !== m) throw new Error('count mismatch ' + face.w + 'x' + face.b);
  return JSON.stringify({ w: face.w, b: face.b, T: m, baseline: face.baseline, window: [d, x0, y0], witness: q.map(([u, v]) => u * face.b + v).sort((a, b) => a - b) }, null, 1);
}

const report = {};
// sw64: all 334 faces; compare against the 196 fetched
{
  const tab = J(K64 + '/sw64_table.json');
  const d64 = J(K64 + '/extdiag_64x64_71.json');
  const pts = d64.witness.map(i => [Math.floor(i / 64), i % 64]);
  const faces = J(K64 + '/sw64_newfaces.json').faces;
  let n = 0, cmp = 0, match = 0, mismatch = 0, notFetched = 0;
  const bad = [];
  for (const f of faces) {
    const reg = regen64(f, tab, pts);
    const name = 'fw_' + f.w + 'x' + f.b + '_' + f.newLower + '.json';
    n++;
    if (fs.existsSync('/home/user/work/swfaces64/' + name)) {
      const repo = fs.readFileSync('/home/user/work/swfaces64/' + name, 'utf8');
      cmp++;
      if (repo === reg) match++; else { mismatch++; if (bad.length < 5) bad.push({ name, regLen: reg.length, repoLen: repo.length }); }
    } else notFetched++;
  }
  report.sw64 = { faces: n, compared: cmp, match, mismatch, notFetched };
}
// sw67/68/69
for (const a of [67, 68, 69]) {
  const tab = J(K15 + '/sw' + a + '_table.json');
  const dw = J(K15 + '/extdiag_' + a + 'x' + a + '_' + (a + 7) + '.json');
  const pts = dw.witness.map(i => [Math.floor(i / a), i % a]);
  const faces = J(K15 + '/sw' + a + '_newfaces.json').faces;
  let n = 0, cmp = 0, match = 0, mismatch = 0, missing = 0;
  const bad = [];
  for (const f of faces) {
    const reg = regen2015(f, tab, pts);
    const name = 'fw_' + f.w + 'x' + f.b + '_' + f.newLower + '.json';
    n++;
    if (fs.existsSync('/home/user/work/swfaces' + a + '/' + name)) {
      const repo = fs.readFileSync('/home/user/work/swfaces' + a + '/' + name, 'utf8');
      cmp++;
      if (repo === reg) match++; else { mismatch++; if (bad.length < 5) bad.push({ name }); }
    } else { missing++; if (bad.length < 8) bad.push({ name, missing: true }); }
  }
  report['sw' + a] = { faces: n, compared: cmp, match, mismatch, missing };
}
console.log(JSON.stringify(report, null, 1));
fs.writeFileSync('/home/user/work/provenance_2130z.json', JSON.stringify(report, null, 1));
