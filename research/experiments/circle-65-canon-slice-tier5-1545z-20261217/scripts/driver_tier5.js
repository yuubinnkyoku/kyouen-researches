#!/usr/bin/env node
// driver_t4low.js <workerIdx> <totalWorkers> [thresh] [budgetMs]
// Grinds tier4low band (1e10 < e <= 4e10, 208 orbits, e-ascending) round-robin.
// Per-rep resume certificate: tier4low-records/<rep>.jsonl (canon-slice65 records).
// Completed-orbit aggregate: agg-w<workerIdx>.jsonl (grind-format records).
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const workerIdx = +process.argv[2];
const totalWorkers = +process.argv[3];
const thresh = process.argv[4] || '1000000000';
const budgetMs = process.argv[5] || '270000';
const ROOT = '/home/user/work/tier5-1545z-rebuild';
const RECDIR = path.join(ROOT, 'tier5-records');
fs.mkdirSync(RECDIR, { recursive: true });

const band = fs.readFileSync(path.join(ROOT, 'tier5-plan.jsonl'), 'utf8')
  .split('\n').filter(t => t.trim()).map(l => JSON.parse(l));
const mine = band.filter((_, i) => i % totalWorkers === workerIdx);

function repComplete(rep) {
  const f = path.join(RECDIR, rep + '.jsonl');
  if (!fs.existsSync(f)) return null;
  const doneSet = new Set(), splitMap = new Map();
  let leaves = 0, closed = 0, mult = 0, cyc = 0, nodes = 0, slices = 0;
  for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    let r; try { r = JSON.parse(t); } catch (e) { continue; }
    if (r.type === 'done' && r.complete) {
      doneSet.add(r.slice); slices++;
      leaves += r.leaves; closed += r.closed; mult += r.closedMultSum; cyc += r.cyclic; nodes += r.nodes;
    } else if (r.type === 'split') splitMap.set(r.slice, { c0: BigInt(r.c0), c1: BigInt(r.c1) });
  }
  // pending check: any split child neither done nor split?
  let pending = 0;
  for (const [s, cc] of splitMap) {
    for (const [suffix, c] of [['0', cc.c0], ['1', cc.c1]]) {
      if (c > 0n && !doneSet.has(s + suffix) && !splitMap.has(s + suffix)) pending++;
    }
  }
  if (pending > 0 || doneSet.size === 0) return null;
  return { leaves, closed, closedMultSum: mult, cyclic: cyc, nodes, slices };
}

const aggFile = path.join(ROOT, 'agg-t5-w' + workerIdx + '.jsonl');
const doneReps = new Set();
if (fs.existsSync(aggFile)) {
  for (const line of fs.readFileSync(aggFile, 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    try { doneReps.add(JSON.parse(t).rep); } catch (e) {}
  }
}

let nDone = 0;
for (const row of mine) {
  if (doneReps.has(row.rep)) { nDone++; continue; }
  const t0 = Date.now();
  let windows = 0;
  while (true) {
    windows++;
    const res = spawnSync('node', ['canon65.js', 'canon-slice65', '--plan', 'plan65.jsonl',
      '--rep', String(row.rep), '--out', 'tier5-records/' + row.rep + '.jsonl',
      '--thresh', thresh, '--budget-ms', budgetMs],
      { cwd: ROOT, encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
    const out = (res.stdout || '') + (res.stderr || '');
    let complete = false;
    try {
      const m = out.match(/\{[\s\S]*"mode": "canon-slice65"[\s\S]*\}/);
      if (m) { const j = JSON.parse(m[0]); complete = j.complete === true; }
    } catch (e) {}
    if (res.status !== 0 && !complete) {
      fs.appendFileSync(path.join(ROOT, 't5-driver-w' + workerIdx + '.log'),
        'ERROR rep=' + row.rep + ' window=' + windows + ' status=' + res.status + ' tail=' + out.slice(-500) + '\n');
    }
    if (complete) break;
  }
  const agg = repComplete(row.rep);
  if (!agg) { throw new Error('rep ' + row.rep + ' reported complete but pending check failed'); }
  const rec = { rep: row.rep, k: row.k, extras: row.extras, h: row.h, e: row.e, prefix: '',
    leaves: agg.leaves, closed: agg.closed, closedMultSum: agg.closedMultSum, cyclic: agg.cyclic,
    nodes: agg.nodes, slices: agg.slices, complete: true };
  fs.appendFileSync(aggFile, JSON.stringify(rec) + '\n');
  nDone++;
  fs.appendFileSync(path.join(ROOT, 't5-driver-w' + workerIdx + '.log'),
    'DONE rep=' + row.rep + ' k=' + row.k + ' h=' + row.h + ' e=' + row.e +
    ' leaves=' + agg.leaves + ' closed=' + agg.closed + ' multSum=' + agg.closedMultSum +
    ' cyclic=' + agg.cyclic + ' nodes=' + agg.nodes + ' slices=' + agg.slices +
    ' windows=' + windows + ' wallMs=' + (Date.now() - t0) + '\n');
}
fs.appendFileSync(path.join(ROOT, 't5-driver-w' + workerIdx + '.log'), 'WORKER ' + workerIdx + ' ALL DONE (' + nDone + '/' + mine.length + ')\n');
