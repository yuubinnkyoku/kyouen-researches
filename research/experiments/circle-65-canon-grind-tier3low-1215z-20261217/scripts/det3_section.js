// ---------------- mode: canon-det65t3 (tier-3 low determinism: 3 reps x N runs, byte-identical records) ----------------
function modeDet65T3(args) {
  const pi = args.indexOf('--plan'); if (pi < 0) throw new Error('--plan required');
  const ni = args.indexOf('--runs'); const runs = ni >= 0 ? parseInt(args[ni + 1]) : 2;
  const plan = [];
  for (const line of fs.readFileSync(args[pi + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue; plan.push(JSON.parse(t));
  }
  const reps = [1000, 98300, 272591];
  const byRep = new Map(plan.map(r => [r.rep, r]));
  const out = { mode: 'canon-det65t3', runs, cases: [], allPass: true };
  for (const rep of reps) {
    const row = byRep.get(rep);
    if (!row) throw new Error('rep not in plan: ' + rep);
    const recs = [];
    for (let i = 0; i < runs; i++) {
      const rc = runCaseCanon(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true, maxNodes: 2.5e9 });
      recs.push(JSON.stringify({ rep, k: row.k, h: row.h, e: row.e, closed: rc.closed, closedMultSum: rc.closedMultSum, cyclic: rc.cyclic, leaves: rc.leaves, nodes: rc.nodes, complete: rc.complete }));
    }
    const identical = recs.every(r => r === recs[0]);
    if (!identical) out.allPass = false;
    out.cases.push({ rep, e: row.e, identical, record: recs[0] });
  }
  console.log(JSON.stringify(out, null, 1));
}
