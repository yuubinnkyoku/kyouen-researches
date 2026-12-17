// ---------------- mode: canon-det65t2 (tier-2 determinism spot: 3 reps x 2 runs byte-identical + stored-record match) ----------------
function modeDetSpot65T2(args) {
  const pi = args.indexOf('--plan'); if (pi < 0) throw new Error('--plan required');
  const ri = args.indexOf('--run'); if (ri < 0) throw new Error('--run required');
  const plan = [];
  for (const line of fs.readFileSync(args[pi + 1], 'utf8').split('\n')) { const t = line.trim(); if (!t) continue; plan.push(JSON.parse(t)); }
  const recs = new Map();
  for (const line of fs.readFileSync(args[ri + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    const r = JSON.parse(t);
    if (r.complete && r.prefix === '') recs.set(r.rep, r);
  }
  const targets = [101233, 274355, 992]; // tier-2 small / mid / tier-2 max
  const out = { mode: 'canon-det65t2', cases: [], allPass: true };
  for (const rep of targets) {
    const row = plan.find(p => p.rep === rep);
    const rec = recs.get(rep);
    const runs = [];
    for (let i = 0; i < 2; i++) {
      const rc = runCaseCanon(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true, maxNodes: 2.5e9 });
      runs.push(JSON.stringify({ rep: row.rep, k: row.k, h: row.h, e: row.e, leaves: rc.leaves, closed: rc.closed, closedMultSum: rc.closedMultSum, cyclic: rc.cyclic, complete: rc.complete }));
    }
    const identical = runs[0] === runs[1];
    const stored = JSON.stringify({ rep: row.rep, k: row.k, h: row.h, e: row.e, leaves: rec.leaves, closed: rec.closed, closedMultSum: rec.closedMultSum, cyclic: rec.cyclic, complete: true });
    const matchesRecord = identical && stored === runs[0];
    if (!(identical && matchesRecord)) out.allPass = false;
    out.cases.push({ rep, e: row.e, runIdentical: identical, matchesStoredRecord: matchesRecord, record: runs[0] });
  }
  console.log(JSON.stringify(out, null, 1));
}
