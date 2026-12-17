// ---------------- mode: canon-spot65t3 (tier-3 low spot replay + direct-vs-canonical) ----------------
function modeSpotCheck65T3(args) {
  const pi = args.indexOf('--plan'); if (pi < 0) throw new Error('--plan required');
  const ri = args.indexOf('--run'); if (ri < 0) throw new Error('--run required');
  const di = args.indexOf('--direct-emax'); const directEmax = di >= 0 ? BigInt(args[di + 1]) : 1250000000n;
  const plan = [];
  for (const line of fs.readFileSync(args[pi + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue; plan.push(JSON.parse(t));
  }
  const recs = new Map();
  for (const line of fs.readFileSync(args[ri + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    const r = JSON.parse(t);
    if (r.complete && r.prefix === '') recs.set(r.rep, r);
  }
  // tier-3 low strata: (1e9, 2e9]
  const strata = [
    ['1e9-1.25e9', 1000000000n, 1250000000n],
    ['1.25e9-1.5e9', 1250000000n, 1500000000n],
    ['1.5e9-1.75e9', 1500000000n, 1750000000n],
    ['1.75e9-2e9', 1750000000n, 2000000000n],
  ];
  let lastIdx = -1;
  for (let i = 0; i < plan.length; i++) { if (BigInt(plan[i].e) <= 2000000000n) lastIdx = i; else break; }
  const firstIdx = (() => { for (let i = 0; i < plan.length; i++) { if (BigInt(plan[i].e) > 1000000000n) return i; } return -1; })();
  const perTier = 3;
  const out = { mode: 'canon-spot65t3', cases: [], allPass: true };
  const picks = [];
  for (const [tag, lo, hi] of strata) {
    const cands = [];
    for (let i = firstIdx; i <= lastIdx; i++) {
      const e = BigInt(plan[i].e);
      if (e > lo && e <= hi && recs.has(plan[i].rep)) cands.push(i);
    }
    if (!cands.length) continue;
    const step = Math.max(1, Math.floor(cands.length / perTier));
    const sel = [];
    for (let j = 0; j < perTier && j * step < cands.length; j++) sel.push(cands[Math.floor(j * step)]);
    if (!sel.includes(cands[cands.length - 1])) sel[sel.length - 1] = cands[cands.length - 1];
    for (const idx of sel) picks.push({ tag, row: plan[idx], rec: recs.get(plan[idx].rep) });
  }
  if (lastIdx >= 0 && recs.has(plan[lastIdx].rep)) {
    const row = plan[lastIdx];
    if (!picks.some(p => p.row.rep === row.rep)) picks.push({ tag: 'tier3lowMax', row, rec: recs.get(row.rep) });
  }
  for (const p of picks) {
    const { row, rec } = p;
    // all tier-3 records were ground fresh this session: leaves known
    const t0 = Date.now();
    const rc = runCaseCanon(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true, maxNodes: 2.5e9 });
    const canonMs = Date.now() - t0;
    const replay = rc.complete && rc.closed === rec.closed &&
      rc.closedMultSum === rec.closedMultSum && rc.cyclic === rec.cyclic &&
      rc.leaves === rec.leaves && rc.nodes === rec.nodes;
    let direct = null;
    if (BigInt(row.e) <= directEmax) {
      const t1 = Date.now();
      const rd = runCasePruned(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true });
      const directMs = Date.now() - t1;
      direct = { closed: rd.closed, cyclic: rd.cyclic, closedAgree: rd.closed === rc.closedMultSum, cyclicAgree: rd.cyclic === rc.cyclic, ms: directMs };
    }
    const pass = replay && (direct === null || (direct.closedAgree && direct.cyclicAgree));
    if (!pass) out.allPass = false;
    out.cases.push({ tag: p.tag, rep: row.rep, k: row.k, h: row.h, e: row.e, recorded: { leaves: rec.leaves, nodes: rec.nodes, closed: rec.closed, multSum: rec.closedMultSum, cyclic: rec.cyclic }, replayed: { leaves: rc.leaves, nodes: rc.nodes, closed: rc.closed, multSum: rc.closedMultSum, cyclic: rc.cyclic }, replayMatch: replay, direct, canonMs, pass });
  }
  out.nCases = out.cases.length;
  console.log(JSON.stringify(out, null, 1));
}
