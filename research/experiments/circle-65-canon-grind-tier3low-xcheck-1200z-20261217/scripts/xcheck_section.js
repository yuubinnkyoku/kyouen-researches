// ---------------- mode: canon-spot65t3x (1230z xcheck: independent-selection tier-3 low spot battery) ----------------
// Selection basis is INDEPENDENT of the 1215z canon-spot65t3 (e-decade strata):
// band extremes + all h>1 strata + k4 extremes + deterministic LCG picks.
function modeSpotCheck65T3X(args) {
  const pi = args.indexOf('--plan'); if (pi < 0) throw new Error('--plan required');
  const ri = args.indexOf('--run'); if (ri < 0) throw new Error('--run required');
  const di = args.indexOf('--direct-emax'); const directEmax = di >= 0 ? BigInt(args[di + 1]) : 1300000000n;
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
  // tier-3 low band rows: 1e9 < e <= 2e9
  const band = [];
  for (let i = 0; i < plan.length; i++) {
    const e = BigInt(plan[i].e);
    if (e > 1000000000n && e <= 2000000000n) band.push(i);
    if (e > 2000000000n) break;
  }
  if (!band.length) throw new Error('empty band');
  const picks = [];
  const seen = new Set();
  const add = (tag, idx) => { if (idx >= 0 && !seen.has(plan[idx].rep) && recs.has(plan[idx].rep)) { seen.add(plan[idx].rep); picks.push({ tag, row: plan[idx], rec: recs.get(plan[idx].rep) }); } };
  add('bandFirst', band[0]);
  add('bandLast', band[band.length - 1]);
  const hRows = band.filter(i => plan[i].h > 1);
  if (hRows.length) {
    add('hFirst', hRows[0]);
    add('hMedian', hRows[Math.floor(hRows.length / 2)]);
    add('hLast', hRows[hRows.length - 1]);
  }
  const k4Rows = band.filter(i => plan[i].k === 4);
  if (k4Rows.length) {
    add('k4First', k4Rows[0]);
    add('k4Median', k4Rows[Math.floor(k4Rows.length / 2)]);
    add('k4Last', k4Rows[k4Rows.length - 1]);
  }
  // deterministic LCG over band indices (seed fixed; independent of any prior kit)
  let s = 202612171300 % 2147483647;
  const nxt = () => { s = (s * 48271) % 2147483647; return s; };
  for (let j = 0; j < 4; j++) add('lcg' + j, band[nxt() % band.length]);
  const out = { mode: 'canon-spot65t3x', selection: 'bandFirst/bandLast/hFirst/hMedian/hLast/k4First/k4Median/k4Last/lcg0-3 (independent of 1215z e-strata)', cases: [], allPass: true };
  for (const p of picks) {
    const { row, rec } = p;
    const t0 = Date.now();
    const rc = runCaseCanon(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true, maxNodes: 1e10 });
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
    out.cases.push({ tag: p.tag, rep: row.rep, k: row.k, h: row.h, e: row.e,
      recorded: { leaves: rec.leaves, nodes: rec.nodes, closed: rec.closed, multSum: rec.closedMultSum, cyclic: rec.cyclic },
      replayed: { leaves: rc.leaves, nodes: rc.nodes, closed: rc.closed, multSum: rc.closedMultSum, cyclic: rc.cyclic },
      replayMatch: replay, direct, canonMs, pass });
  }
  out.nCases = out.cases.length;
  console.log(JSON.stringify(out, null, 1));
}

// ---------------- mode: canon-det65t3x (1230z xcheck: determinism spots, reps disjoint from 1215z) ----------------
function modeDet65T3X(args) {
  const pi = args.indexOf('--plan'); if (pi < 0) throw new Error('--plan required');
  const plan = [];
  for (const line of fs.readFileSync(args[pi + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue; plan.push(JSON.parse(t));
  }
  // reps: band first, the h8 orbit in band, band last (disjoint from 1215z det picks 1000/98300/272591)
  let first = -1, last = -1, h8 = -1;
  for (let i = 0; i < plan.length; i++) {
    const e = BigInt(plan[i].e);
    if (e > 1000000000n && e <= 2000000000n) { if (first < 0) first = i; last = i; if (plan[i].h === 8 && h8 < 0) h8 = i; }
    if (e > 2000000000n) break;
  }
  const rows = [plan[first], plan[h8 >= 0 ? h8 : last], plan[last]];
  const out = { mode: 'canon-det65t3x', runs: [], allIdentical: true };
  for (const row of rows) {
    const recs = [];
    for (let run = 0; run < 2; run++) {
      const r = runCaseCanon(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true, maxNodes: 1e10 });
      recs.push(JSON.stringify({ rep: row.rep, k: row.k, extras: row.extras, h: row.h, e: row.e, prefix: '',
        leaves: r.leaves, closed: r.closed, closedMultSum: r.closedMultSum, cyclic: r.cyclic,
        nodes: r.nodes, complete: r.complete }));
    }
    const identical = recs[0] === recs[1];
    if (!identical) out.allIdentical = false;
    out.runs.push({ rep: row.rep, h: row.h, e: row.e, identical, rec: JSON.parse(recs[0]) });
  }
  console.log(JSON.stringify(out, null, 1));
}
