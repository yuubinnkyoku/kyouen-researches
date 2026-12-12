// drive_curve.js — capacity curve driver for B(a,b,m), resumable via JSONL.
// node drive_curve.js <a> <b> <m1> <m2> [perLevelSec=30]
// Per m: generate/cache feas quads, then search N = N_budget(m,C) downward.
// SAT at N with all higher levels UNSAT-complete => capacity = N proven;
// timeouts are recorded as gaps (capacity lower bound N). SAT witnesses are
// verified with BOTH predicates (verify_ab) and written to w_<a>_<b>_<m>_<N>.json.
// GAP/absent levels are retried on re-run; SAT/UNSAT levels are skipped.
'use strict';
const fs = require('fs');
const path = require('path');
const { genQuads, forbidden4 } = require('./ablib.js');
const { buildStructures, nBudget, searchCapacity } = require('./capsearch_ab.js');
const { verify } = require('./verify_ab.js');

const a = +process.argv[2], b = +process.argv[3], m1 = +process.argv[4], m2 = +process.argv[5];
const perSec = +(process.argv[6] || 30);
const outDir = path.join(__dirname, '..', 'output');
fs.mkdirSync(outDir, { recursive: true });
const jsonl = path.join(outDir, `curve_${a}_${b}.jsonl`);
const done = new Map();
if (fs.existsSync(jsonl)) {
  for (const line of fs.readFileSync(jsonl, 'utf8').split('\n')) {
    if (!line) continue;
    const r = JSON.parse(line);
    if (r.type === 'level') done.set(r.m * 10000 + r.N, r);
  }
}
const append = r => fs.appendFileSync(jsonl, JSON.stringify(r) + '\n');
const C = a * b;
for (let m = m1; m <= m2; m++) {
  const qfile = path.join(outDir, `quads_${a}_${b}_${m}.json`);
  let quads;
  if (fs.existsSync(qfile)) quads = JSON.parse(fs.readFileSync(qfile, 'utf8')).quads;
  else {
    const t0 = Date.now();
    const g = genQuads(a, b, m, forbidden4, 'feas');
    quads = g.quads;
    fs.writeFileSync(qfile, JSON.stringify({ a, b, m, count: g.count, quads }));
    console.error(`quads ${a}x${b} m=${m}: ${g.count} feas (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  }
  const st = buildStructures(a, b, m, quads);
  const Nb = nBudget(m, C);
  let cap = null;
  const gaps = [];
  for (let N = Nb; N >= 0; N--) {
    const key = m * 10000 + N;
    const prev = done.get(key);
    let res;
    if (prev && (prev.status === 'SAT' || prev.status === 'UNSAT')) {
      res = prev;
    } else {
      const t0 = Date.now();
      res = searchCapacity(a, b, m, N, st, Date.now() + perSec * 1000);
      res.a = a; res.b = b; res.m = m; res.N = N; res.type = 'level';
      res.elapsed = Date.now() - t0;
      if (res.status === 'SAT') {
        const witness = { k: res.profile, cols: res.witness };
        const v = verify(a, b, m, witness);
        res.verified = v.ok; res.verifyChecked = v.checked;
        fs.writeFileSync(path.join(outDir, `w_${a}_${b}_${m}_${N}.json`),
          JSON.stringify({ a, b, m, N, k: witness.k, cols: witness.cols, verified: v.ok, checked: v.checked }, null, 1));
        console.error(`m=${m} N=${N} SAT nodes=${res.nodes} ${((res.elapsed) / 1000).toFixed(1)}s verified=${v.ok} cols=[${witness.cols.join(',')}]`);
      } else {
        console.error(`m=${m} N=${N} ${res.status} nodes=${res.nodes} ${((res.elapsed) / 1000).toFixed(1)}s`);
      }
      append(res);
      done.set(key, res);
    }
    if (res.status === 'SAT') { cap = N; break; }
    if (res.status === 'TIMEOUT') gaps.push(N);
  }
  const proven = cap !== null && gaps.length === 0;
  const srec = {
    type: 'm_summary', a, b, m, N_budget: Nb,
    capacity: proven ? cap : null, lowerBound: cap, capacityProven: proven,
    gaps, budgetTight: cap === Nb, saturated: cap === 3 * C,
  };
  append(srec);
  console.error('SUMMARY ' + JSON.stringify(srec));
}
