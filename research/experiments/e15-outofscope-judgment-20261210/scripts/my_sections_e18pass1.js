// ---------------- S2: e18 pass-1 measure（周期構造の測定のみ・判定なし・mid-cycle checkpoint）----------------
// e18 two-pass design (e18-design-note.md): pass 1 measures each cycle's exact
// lambda / events / group assignment with O(1) memory (NO stride snapshots, NO
// per-prime running matrices: the pure CF step needs only hp/hq BigInt state),
// checkpointing MID-CYCLE every E18_MID_K steps so a cycle of ANY lambda survives
// environment resets (unlike e16/e17 cycle-boundary checkpoints). Pass 2 (the
// published e17 judgment bundle with E15_WALK_CAP set to the measured maxLam)
// then judges the branch; the measured census is the feasibility fact that
// decides whether pass 2 is memory-feasible (stride storage O(lam/1024), ~13G
// at NU=4 under the 1.09GB cgroup).
// This pass performs NO class judgment: catMain/Flip/Both/Neither, constructions
// and the W line are pass-2 outputs. The stdout census lines and the final M
// line are the pass-1 artifact.
// Env: E18_TARGET (required branch key), E18_RESUME=1, E18_MID_K (default 500M),
// E18_MEASURE_CAP (default 400G give-up), E18_BUDGET (soft sec), E18_KILL_AFTER
// (cycles, gate), E18_KILL_MID=1 (kill at first mid-cycle ckpt, gate),
// E18_ALLOW_INSCOPE=1 (gate testing on S1 branches only), E18_CKPT_DIR override.
// REFRESH NOTE: none needed - pass 1 asserts no bound baseline (no judgment).
console.log('=== S2: e18 pass-1 measure (target from E18_TARGET; pure CF walk, no judgment, mid-cycle checkpoints every E18_MID_K steps; resume with E18_RESUME=1; pass 2 = published e17 bundle with E15_WALK_CAP=maxLam) ===');
const E18_TARGET = (typeof process !== 'undefined' && process.env && process.env.E18_TARGET) || '';
check(E18_TARGET !== '', 'e18: E18_TARGET env required (branch key, e.g. neg(2992580,1533781))');
const E18_MID_K = Number((typeof process !== 'undefined' && process.env && process.env.E18_MID_K) || 500000000);
check(E18_MID_K >= 1, `e18: E18_MID_K must be >= 1`);
const E18_MEASURE_CAP = Number((typeof process !== 'undefined' && process.env && process.env.E18_MEASURE_CAP) || 400000000000);
const E18_BUDGET = Number((typeof process !== 'undefined' && process.env && process.env.E18_BUDGET) || 0);
const E18_KILL_AFTER = Number((typeof process !== 'undefined' && process.env && process.env.E18_KILL_AFTER) || 0);
const E18_KILL_MID = (typeof process !== 'undefined' && process.env && process.env.E18_KILL_MID === '1');
const E18_ALLOW_INSCOPE = (typeof process !== 'undefined' && process.env && process.env.E18_ALLOW_INSCOPE === '1');
const E18_CKPT_DIR = (typeof process !== 'undefined' && process.env && process.env.E18_CKPT_DIR) || ('e18-ckpt-' + E18_TARGET.replace(/[^A-Za-z0-9]/g, '_'));
const E18_FS = (typeof require === 'function') ? require('fs') : null;
check(E18_FS !== null, 'e18: fs unavailable');
if (!E18_FS.existsSync(E18_CKPT_DIR)) E18_FS.mkdirSync(E18_CKPT_DIR, { recursive: true });
const E18_CK_PATH = E18_CKPT_DIR + '/' + E18_TARGET.replace(/[^A-Za-z0-9]/g, '_') + '.e18m.json';
const E18_DIAG = typeof process !== 'undefined' && process.env && process.env.E15_STREAM_DIAG === '1';
const E18_T0 = Date.now();

// v2 measure checkpoint (atomic tmp+rename; BigInt as strings; midCycle null at cycle boundaries)
function e18CkptWrite(bkey, complete, capExceeded, cyclesDone, cycles, groups, midCycle) {
  const assigned = [];
  for (const [key, g] of groups) if (g.pi >= 0 && g.judged) assigned.push([key, g.pi]);
  const st = { v: 2, kind: 'e18-measure', bkey, complete, capExceeded, cyclesDone,
    cycles, assigned, midCycle: midCycle ? {
      entryKey: midCycle.entryKey, hp: String(midCycle.st.hp), hq: String(midCycle.st.hq), pos: midCycle.st.pos,
      events: midCycle.st.events, matched: midCycle.st.matched
    } : null };
  const tmp = E18_CK_PATH + '.tmp';
  E18_FS.writeFileSync(tmp, JSON.stringify(st));
  E18_FS.renameSync(tmp, E18_CK_PATH);
}

// pure CF cycle walk with pending-group matching; NO matrices, NO stride storage.
// st (mutated in place): { hp, hq, pos, events:[{j,sigma}], matched:[{key,pi}] }.
// onMid(st) is called every E18_MID_K steps (after the pending match) and may
// throw after checkpointing (E18_PARTIAL budget stop / E18_KILLED_MID gate).
// Returns true when the cycle closes (st.pos = lambda), false on measure-cap.
function e18WalkMeasure(D, entryP, entryQ, pending, st, onMid) {
  const s = isqrtB(D);
  for (;;) {
    const a = st.hq > 0n ? e15FloorDiv(st.hp + s, st.hq) : -e15FloorDiv(st.hp + s, -st.hq) - 1n;
    const Pn = a * st.hq - st.hp; const Qn = (D - Pn * Pn) / st.hq; st.hp = Pn; st.hq = Qn; st.pos++;
    if (st.hp === entryP && st.hq === entryQ) break;
    if (st.hq === 1n || st.hq === -1n) st.events.push({ j: st.pos, sigma: Number(st.hq) });
    const g2 = pending.get(st.hp, st.hq);
    if (g2 !== undefined && g2.pi < 0) {
      g2.pi = st.pos; g2.judged = true;
      st.matched.push({ key: st.hp.toString() + '/' + st.hq.toString(), pi: st.pos });
      pending.delete(st.hp, st.hq);
    }
    if (st.pos % E18_MID_K === 0) onMid(st);
    if (st.pos > E18_MEASURE_CAP) return false;
  }
  return true;
}

function e18MeasureBranch(bm, bkey) {
  const classes = e13EnumClasses(bm);
  let nDEAD = 0, nLive = 0, nHardFpp = 0, nD2 = 0, nD3 = 0, nBoundD3 = 0;
  for (const cl of classes) {
    const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
    if (cl.type === 'DEAD') nDEAD++;
    if (live) nLive++;
    if (cl.hardFpp) { nHardFpp++; if (cl.j2t) nD2++; else if (!cl.lockOK) nD3++; else nBoundD3++; }
  }
  // prims union（クラス出現順）— e15JudgeBranch と同一（決定論的・グループ挿入順も不変）
  const primUnion = []; const primUset = new Set();
  const clsPrims = new Array(classes.length);
  for (let i = 0; i < classes.length; i++) {
    const pr = e13Prims(classes[i].N);
    clsPrims[i] = pr;
    for (const l of pr) if (!primUset.has(l)) { primUset.add(l); primUnion.push(l); }
  }
  const scratchA = new Float64Array(primUnion.length), scratchB = new Float64Array(primUnion.length);
  // per-class phase A+B1（判定はしないがグループ列挙は e15JudgeBranch と同一）
  const walks = new Array(classes.length);
  const groups = new Map();
  let unresWalk = 0;
  for (let i = 0; i < classes.length; i++) {
    const cl = classes[i];
    const w = e15WalkToReduced(bm.D, cl.N, cl.z, clsPrims[i], scratchA, scratchB);
    walks[i] = { w, key: null };
    if (w.unresolved) { unresWalk++; continue; }
    walks[i].key = w.hp.toString() + '/' + w.hq.toString();
    if (!groups.has(walks[i].key)) groups.set(walks[i].key, { entryP: w.hp, entryQ: w.hq, clsIdx: [], pi: -1, cyc: null, judged: false });
    groups.get(walks[i].key).clsIdx.push(i);
  }
  const pending = new E15PendingNest();
  for (const [key, g] of groups) pending.set(g);
  let cyclesDone = 0;
  const cycles = []; // {lam, events, groups, classes}
  let capExceeded = false;
  // resume
  let midResume = null;
  if (process.env.E18_RESUME === '1' && E18_FS.existsSync(E18_CK_PATH)) {
    const st = JSON.parse(E18_FS.readFileSync(E18_CK_PATH, 'utf8'));
    check(st.v === 2 && st.kind === 'e18-measure' && st.bkey === bkey, `e18 ${bkey}: checkpoint version/branch mismatch`);
    check(st.complete !== true, `e18 ${bkey}: checkpoint already complete`);
    check(st.capExceeded !== true, `e18 ${bkey}: checkpoint capExceeded (gave up; not resumable)`);
    for (const [key, pi] of st.assigned) {
      const g = groups.get(key);
      check(g !== undefined, `e18 ${bkey}: checkpoint group ${key} not in enum`);
      check(g.pi < 0, `e18 ${bkey}: duplicate assigned group ${key}`);
      g.pi = pi; g.judged = true; pending.delete(g.entryP, g.entryQ);
    }
    cyclesDone = st.cyclesDone;
    for (const c of st.cycles) cycles.push(c);
    if (st.midCycle) midResume = st.midCycle;
    if (E18_DIAG) console.error(`[e18 ${bkey}] resumed: assigned=${st.assigned.length} cyclesDone=${cyclesDone} midCycle=${midResume ? 'yes pos=' + midResume.pos : 'no'}`);
  }
  const midKillFired = { done: false };
  const onMid = (st, entryKey) => {
    e18CkptWrite(bkey, false, false, cyclesDone, cycles, groups, { entryKey, st });
    if (!midKillFired.done && E18_KILL_MID) { midKillFired.done = true; throw new Error('E18_KILLED_MID'); }
    if (E18_BUDGET && (Date.now() - E18_T0) / 1000 > E18_BUDGET) throw new Error('E18_PARTIAL');
  };
  let partial = null;
  try {
    for (const [key0, g0] of groups) {
      if (g0.pi >= 0) continue;
      let st;
      if (midResume) {
        check(midResume.entryKey === key0, `e18 ${bkey}: mid-cycle resume entry mismatch (${midResume.entryKey} != ${key0})`);
        st = { hp: BigInt(midResume.hp), hq: BigInt(midResume.hq), pos: midResume.pos,
          events: midResume.events.map(e => ({ j: e.j, sigma: e.sigma })),
          matched: midResume.matched.map(m => ({ key: m.key, pi: m.pi })) };
        midResume = null;
      } else {
        st = { hp: g0.entryP, hq: g0.entryQ, pos: 0, events: [], matched: [] };
        if (st.hq === 1n || st.hq === -1n) st.events.push({ j: 0, sigma: Number(st.hq) });
      }
      const closed = e18WalkMeasure(bm.D, g0.entryP, g0.entryQ, pending, st, (wst) => onMid(wst, key0));
      if (!closed) {
        capExceeded = true;
        e18CkptWrite(bkey, false, true, cyclesDone, cycles, groups, null);
        check(false, `e18 ${bkey}: cycle walk exceeded E18_MEASURE_CAP=${E18_MEASURE_CAP} steps (measure triage fact; branch NOT resumable from this checkpoint)`);
        break;
      }
      const lam = st.pos;
      g0.pi = 0; g0.judged = true;
      pending.delete(g0.entryP, g0.entryQ);
      const cycKeys = [key0].concat(st.matched.map(m => m.key));
      let clsN = 0;
      for (const k of cycKeys) { const g = groups.get(k); clsN += g.clsIdx.length; }
      cyclesDone++;
      cycles.push({ lam, events: st.events.length, groups: cycKeys.length, classes: clsN });
      if (E18_DIAG) console.error(`[stream ${bkey}] cycle lam=${lam} events=${st.events.length} groups=${cycKeys.length} classes=${clsN}`);
      let cum = 0; for (const [, g] of groups) if (g.pi >= 0 && g.judged) cum++;
      console.log(`  M ${bkey} cycle#${cyclesDone} lam=${lam} events=${st.events.length} groups=${cycKeys.length} classes=${clsN} cumAssigned=${cum}/${groups.size}`);
      e18CkptWrite(bkey, false, false, cyclesDone, cycles, groups, null);
      if (E18_KILL_AFTER && cyclesDone >= E18_KILL_AFTER) throw new Error('E18_KILLED');
      if (E18_BUDGET && (Date.now() - E18_T0) / 1000 > E18_BUDGET) throw new Error('E18_PARTIAL');
    }
  } catch (e) {
    if (e.message === 'E18_PARTIAL' || e.message === 'E18_KILLED' || e.message === 'E18_KILLED_MID') {
      partial = e.message;
    } else throw e;
  }
  if (partial) {
    let cum = 0; for (const [, g] of groups) if (g.pi >= 0 && g.judged) cum++;
    console.log(`  M ${bkey} PARTIAL: ${partial} (checkpoint cyclesDone=${cyclesDone} assigned=${cum}/${groups.size}; resume with E18_RESUME=1)`);
    console.log(`E15_PARTIAL=1`);
    return { partial: true, cyclesDone, cycles, groups: groups.size, classes: classes.length, unresWalk };
  }
  if (capExceeded) {
    let cum = 0; for (const [, g] of groups) if (g.pi >= 0 && g.judged) cum++;
    console.log(`  M ${bkey} MEASURE-EXCEEDED cap=${E18_MEASURE_CAP} cyclesDone=${cyclesDone} assigned=${cum}/${groups.size} (cycle lambda lower-bounded by the cap; checkpoint carries capExceeded=true and is NOT resumable; triage fact)`);
    console.log(`E15_PARTIAL=1`);
    return { partial: true, exceeded: true, cyclesDone, cycles, groups: groups.size, classes: classes.length, unresWalk };
  }
  let unassignedG = 0;
  for (const [, gg] of groups) if (gg.pi < 0 || !gg.judged) unassignedG++;
  check(unassignedG === 0, `e18 ${bkey}: unassigned groups ${unassignedG}`);
  e18CkptWrite(bkey, true, false, cyclesDone, cycles, groups, null);
  let sumLam = 0, maxLam = 0;
  for (const c of cycles) { sumLam += c.lam; if (c.lam > maxLam) maxLam = c.lam; }
  console.log(`  M ${bkey} MEASURE-COMPLETE cycles=${cyclesDone} sumLam=${sumLam} maxLam=${maxLam} groups=${groups.size} classes=${classes.length} unresWalk=${unresWalk} DEAD=${nDEAD} live=${nLive} hardFpp=${nHardFpp} D2=${nD2} D3=${nD3} boundD3=${nBoundD3} midK=${E18_MID_K}`);
  return { partial: false, cyclesDone, cycles, sumLam, maxLam, groups: groups.size, classes: classes.length, unresWalk, nDEAD, nLive, nHardFpp, nD2, nD3, nBoundD3 };
}

const E18_BM = branchModels.get(E18_TARGET);
check(E18_BM !== undefined, `e18: branch ${E18_TARGET} not in the 110-branch table`);
check(E18_ALLOW_INSCOPE || 4n * E18_BM.D >= E15_NUMMAX, `e18 ${E18_TARGET}: in-scope branch (pass 1 targets out-of-scope; set E18_ALLOW_INSCOPE=1 for gate testing only)`);
const E18_RES = e18MeasureBranch(E18_BM, E18_TARGET);

// ---------------- S3: e18 pass-1 測定サマリ（上界算術なし: 判定は pass 2）----------------
if (!E18_RES.partial) {
  console.log('=== S3: e18 pass-1 measure summary ===');
  console.log(`e18 pass-1: ${E18_TARGET} measured: ${E18_RES.cyclesDone} cycles, sumLam ${E18_RES.sumLam}, maxLam ${E18_RES.maxLam} (pass-2 feasibility: stride storage O(maxLam/1024) slots, judgment needs E15_WALK_CAP >= maxLam; NO class judgment performed in pass 1, catNeither/W line are pass-2 outputs)`);
  console.log(`E15_TOTAL_BAD=${BAD}`);
} else {
  console.log(`E15_TOTAL_BAD=${BAD} (partial: S3 skipped, see E15_PARTIAL=1)`);
}
