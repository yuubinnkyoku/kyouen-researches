// ---------------- mode: canon-spot65 (spot replay + direct-vs-canonical on real 65on65 reps) ----------------
function modeSpotCheck65(args) {
  const pi = args.indexOf('--plan'); if (pi < 0) throw new Error('--plan required');
  const ri = args.indexOf('--run'); if (ri < 0) throw new Error('--run required');
  const di = args.indexOf('--direct-emax'); const directEmax = di >= 0 ? BigInt(args[di + 1]) : 20000000n;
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
  // stratified sample by e decade within tier (e <= 1e8)
  const tiers = [
    ['z', 0n, 1n], ['1', 1n, 10000n], ['1e4', 10000n, 100000n], ['1e5', 100000n, 1000000n],
    ['1e6', 1000000n, 10000000n], ['1e7', 10000000n, 100000000n], ['1e8top', 100000000n, 100000001n],
  ];
  const picks = [];
  // top-e rep within tier: last plan row with e <= 1e8
  let lastIdx = -1;
  for (let i = 0; i < plan.length; i++) { if (BigInt(plan[i].e) <= 100000000n) lastIdx = i; else break; }
  const perTier = 3;
  const out = { mode: 'canon-spot65', cases: [], allPass: true };
  for (const [tag, lo, hi] of tiers) {
    const cands = [];
    for (let i = 0; i <= lastIdx; i++) {
      const e = BigInt(plan[i].e);
      if (e >= lo && e < hi && recs.has(plan[i].rep)) cands.push(i);
    }
    if (!cands.length) continue;
    const step = Math.max(1, Math.floor(cands.length / perTier));
    const sel = [];
    for (let j = 0; j < perTier && j * step < cands.length; j++) sel.push(cands[Math.floor(j * step)]);
    if (!sel.includes(cands[cands.length - 1])) sel[sel.length - 1] = cands[cands.length - 1];
    for (const idx of sel) picks.push({ tag, row: plan[idx], rec: recs.get(plan[idx].rep) });
  }
  // always include the global top-e rep of the tier
  if (lastIdx >= 0 && recs.has(plan[lastIdx].rep)) {
    const row = plan[lastIdx];
    if (!picks.some(p => p.row.rep === row.rep)) picks.push({ tag: 'tierMax', row, rec: recs.get(row.rep) });
  }
  for (const p of picks) {
    const { row, rec } = p;
    const t0 = Date.now();
    const rc = runCaseCanon(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true, maxNodes: 2.5e9 });
    const canonMs = Date.now() - t0;
    const replay = rc.complete && rc.leaves === rec.leaves && rc.closed === rec.closed &&
      rc.closedMultSum === rec.closedMultSum && rc.cyclic === rec.cyclic;
    let direct = null;
    if (BigInt(row.e) <= directEmax) {
      const t1 = Date.now();
      const rd = runCasePruned(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true });
      const directMs = Date.now() - t1;
      direct = { closed: rd.closed, cyclic: rd.cyclic, closedAgree: rd.closed === rc.closedMultSum, cyclicAgree: rd.cyclic === rc.cyclic, ms: directMs };
    }
    const pass = replay && (direct === null || (direct.closedAgree && direct.cyclicAgree));
    if (!pass) out.allPass = false;
    out.cases.push({ tag: p.tag, rep: row.rep, k: row.k, h: row.h, e: row.e, recorded: { leaves: rec.leaves, closed: rec.closed, multSum: rec.closedMultSum, cyclic: rec.cyclic }, replayed: { leaves: rc.leaves, closed: rc.closed, multSum: rc.closedMultSum, cyclic: rc.cyclic }, replayMatch: replay, direct, canonMs, pass });
  }
  out.nCases = out.cases.length;
  console.log(JSON.stringify(out, null, 1));
}
