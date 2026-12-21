// ============================================================================ 
// e15w5 probe main — λ census pre-flight for wave-5 (no judgment)
// ============================================================================
// Purpose: measure the full per-cycle lambda census of the two wave-5 target
// branches (pos(2026009,53353), pos(471745,99793)) BEFORE committing to the
// 30-branch wave-5 run, so that (a) branches whose cycles all fit the
// published 400M walk cap are known to be judgable by the published
// implementation, and (b) branches exceeding it are routed to e16 with the
// measured lambda values instead of a bare timeout.
//
// Design (output-invariant speed changes only, walk arithmetic verbatim):
//   - class enumeration / primUnion / e15WalkToReduced: published verbatim
//     (same class order => same deterministic group insertion order).
//   - group key: hp/hq string, built once per class (NOT per step).
//   - per-step pending matching: nested Map<BigInt, Map<BigInt, group>>
//     instead of hp.toString()+'/'+hq.toString() — removes the two per-step
//     BigInt toStrings (the dominant walk cost, per the third-implementation
//     cross-validation session). Semantics identical (bijective key).
//   - no per-prime CP tracking, no snapshots, no events CPev: the census only
//     needs lam / events-count / group assignment, all of which are
//     step-arithmetic-only quantities.
//   - cycle walk step arithmetic: the published e15WalkCycleMatch step
//     verbatim (e15FloorDiv / Pn = a*hq - hp / Qn = (D - Pn*Pn)/hq).
//   - walk cap: E15_PROBE_CAP (default 2e9), NOT the published 400M: the
//     probe measures; it does not judge.
//
// Validation: on pos(823021,1537) and pos(45901,40933) the census must
// reproduce data/wave4-cycle-census.jsonl exactly (16 / 4 cycles, lam,
// events, groups, classes per cycle, same cycle order).
// ============================================================================
const PROBE_KEYS = (process.argv[3] || '').split(';').filter(x => x);
const PROBE_CAP = Number(process.env.E15_PROBE_CAP || '2000000000');
const PROBE_REPORT = Number(process.env.E15_PROBE_REPORT || '50000000');
console.log(`=== P: wave-5 lambda-census probe (cap ${PROBE_CAP}, keys ${PROBE_KEYS.length}) ===`);
for (const key of PROBE_KEYS) {
  const bm = branchModels.get(key);
  check(!!bm, `probe ${key}: branch not in table`);
  check(4n * bm.D >= E15_NUMMAX, `probe ${key}: in-scope?!`);
  const t0 = Date.now();
  const classes = e13EnumClasses(bm);
  const primUnion = []; const primUset = new Set();
  const clsPrims = new Array(classes.length);
  for (let i = 0; i < classes.length; i++) {
    const pr = e13Prims(classes[i].N);
    clsPrims[i] = pr;
    for (const l of pr) if (!primUset.has(l)) { primUset.add(l); primUnion.push(l); }
  }
  const NU = primUnion.length;
  const scratchA = new Float64Array(NU), scratchB = new Float64Array(NU);
  const walks = new Array(classes.length);
  const groups = new Map();
  let unres = 0;
  for (let i = 0; i < classes.length; i++) {
    const cl = classes[i];
    const w = e15WalkToReduced(bm.D, cl.N, cl.z, clsPrims[i], scratchA, scratchB);
    walks[i] = w;
    if (w.unresolved) { unres++; continue; }
    const k = w.hp.toString() + '/' + w.hq.toString();
    if (!groups.has(k)) groups.set(k, { entryP: w.hp, entryQ: w.hq, clsIdx: [], pi: -1 });
    groups.get(k).clsIdx.push(i);
  }
  console.log(`P ${key}: classes=${classes.length} unresWalk=${unres} groups=${groups.size} prims=${NU} (enum ${Date.now() - t0} ms)`);
  // nested-Map pending (semantics identical to the published string-key Map)
  const pending = new Map();
  for (const [k, g] of groups) {
    if (!pending.has(g.entryP)) pending.set(g.entryP, new Map());
    pending.get(g.entryP).set(g.entryQ, g);
  }
  const s = isqrtB(bm.D);
  const cycles = [];
  let sumLam = 0, maxLam = 0, capHit = false;
  const t1 = Date.now();
  for (const [k0, g0] of groups) {
    if (g0.pi >= 0) continue;
    let hp = g0.entryP, hq = g0.entryQ, pos = 0;
    let events = (hq === 1n || hq === -1n) ? 1 : 0;
    const matched = [];
    let exceeded = false;
    let nextReport = PROBE_REPORT;
    for (;;) {
      const a = hq > 0n ? e15FloorDiv(hp + s, hq) : -e15FloorDiv(hp + s, -hq) - 1n;
      const Pn = a * hq - hp; const Qn = (bm.D - Pn * Pn) / hq; hp = Pn; hq = Qn; pos++;
      if (hp === g0.entryP && hq === g0.entryQ) break;
      if (hq === 1n || hq === -1n) events++;
      const inner = pending.get(hp);
      if (inner !== undefined) {
        const g2 = inner.get(hq);
        if (g2 !== undefined && g2.pi < 0) { g2.pi = pos; matched.push(g2); }
      }
      if (pos > PROBE_CAP) { exceeded = true; break; }
      if (pos >= nextReport) { console.error(`[probe ${key}] cycle#${cycles.length + 1} pos=${pos} (${((Date.now() - t1) / 1000).toFixed(0)}s)`); nextReport += PROBE_REPORT; }
    }
    g0.pi = 0;
    if (exceeded) {
      capHit = true;
      cycles.push({ cycle: cycles.length + 1, lam: -1, lamGT: PROBE_CAP, events: -1, groups: 1 + matched.length, classes: g0.clsIdx.length + matched.reduce((a, g) => a + g.clsIdx.length, 0) });
      console.log(`P ${key} cycle#${cycles.length}: LAMBDA EXCEEDS ${PROBE_CAP} (walk aborted; e16 required)`);
      break;
    }
    const clsCnt = g0.clsIdx.length + matched.reduce((a, g) => a + g.clsIdx.length, 0);
    cycles.push({ cycle: cycles.length + 1, lam: pos, events, groups: 1 + matched.length, classes: clsCnt });
    sumLam += pos; if (pos > maxLam) maxLam = pos;
    console.log(`P ${key} cycle#${cycles.length}: lam=${pos} events=${events} groups=${1 + matched.length} classes=${clsCnt} (cum ${sumLam} steps, ${((Date.now() - t1) / 1000).toFixed(0)}s)`);
  }
  const unassigned = [];
  for (const [k, g] of groups) if (g.pi < 0) unassigned.push(k);
  console.log(`P ${key} DONE: cycles=${cycles.length} sumLam=${sumLam} maxLam=${maxLam} capHit=${capHit} unassignedGroups=${unassigned.length} classes=${classes.length} unresWalk=${unres} elapsed=${((Date.now() - t1) / 1000).toFixed(1)}s`);
  console.log(`P ${key} CENSUS ${JSON.stringify(cycles)}`);
}
console.log(`E15_PROBE_BAD=${BAD}`);
