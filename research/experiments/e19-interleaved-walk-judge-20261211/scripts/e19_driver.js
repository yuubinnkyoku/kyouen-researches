// ============================================================================
// e19_driver.js — interleaved walk-judge driver（e19-design-note.md 実装）
// ============================================================================
// 設計: 1 分岐の判定を「walk A（純 CF 歩行・O(1) メモリ・mid-cycle ckpt）」と
// 「周期閉じた瞬間の判定」に分ける。e17 の e15WalkCycleMatch（stride スナップ
// ショット O(λ/1024) メモリ・周期境界のみ ckpt）と比較して:
//   (1) メモリ天井なし: walk A は hp/hq/events/matched のみ。events=0 周期の判定は
//       e15JudgeAlgebra の短絡経路（PROBE 検証済み・byte-identical S1）で無料。
//   (2) セッション窓より長い周期も閉じられる: mid-cycle ckpt が walk A と eventful
//       周期の re-walk の両方をカバーする（e17 pass-2 は周期境界 ckpt のみなので
//       λ > セッション窓の周期は永久に閉じられない構造的リスクがあった）。
//   (3) コスト ~ (1 + eventful率) × Σλ（eventful 周期のみ 1 回の再歩行）。
//       e19-design-note の 2 本の re-walk は 1 本に統合した: CPev（イベント位置の
//       cpRun）・CP_π（各 matched pi の cpRun）・T（閉じた瞬間の cpRun）は全て
//       同一再歩行から得られる（全て歩行の決定論的関数）。
// 判定等価性: judgeOne（直接パス・代数パス・census 分類・構成・集計）は
// e15JudgeBranch から逐語コピー。events=0 周期は e15JudgeAlgebra の短絡戻り値
// （PROBE で byte-identical 検証済み）、events>0 周期は re-walk が作る
// {T, CPev, CPpi} で stride 再構成と同一の値を e15CPat に供給する。
// 出力: stdout に周期ごとの行は出さない（出版 e17 W 行形式のみ）。
// E15_STREAM_DIAG=1 で [stream] 診断行を stderr へ（形式は e17 に準拠）。
// Env: E19_MID_K（既定 500M・walk A / re-walk の mid-cycle ckpt 間隔）、
// E19_MEASURE_CAP（既定 400G・walk A の打ち切り triage）。
// opts.e19 = { dir, resume, killAfter, timeBudgetSec, killMid }（e16 と同じ規約）。
// throw: E19_PARTIAL（予算・mid-cycle ckpt 後）/ E19_KILLED（killAfter 周期後）/
// E19_KILLED_MID（最初の mid-cycle ckpt 後・ゲート用）— 全て ckpt 書き込み後。
// ============================================================================
const E19_MID_K = Number((typeof process !== 'undefined' && process.env && process.env.E19_MID_K) || 500000000);
const E19_MEASURE_CAP = Number((typeof process !== 'undefined' && process.env && process.env.E19_MEASURE_CAP) || 400000000000);
let E19FS = null; try { E19FS = require('fs'); } catch (e) {}

// e19 checkpoint 書き込み（tmp+rename atomic・BigInt は文字列化）
function e19CkptWrite(path, bkey, complete, cyclesDone, groups, counts, unresJudged, neitherConstr, midCycle, cycles) {
  const assigned = [];
  for (const [key, g] of groups) if (g.pi >= 0 && g.judged) assigned.push([key, g.pi]);
  const st = { v: 1, kind: 'e19-judge', bkey, complete, cyclesDone, assigned, counts, unresJudged, cycles: cycles || null,
    neitherConstr: neitherConstr.map(nc => ({ i: nc.i, g: String(nc.g), z: String(nc.z), alpha: String(nc.alpha), gamma: String(nc.gamma), fph: nc.fph })),
    midCycle };
  const tmp = path + '.tmp';
  E19FS.writeFileSync(tmp, JSON.stringify(st));
  E19FS.renameSync(tmp, path);
}

// walk A: 純 CF 歩行（e18WalkMeasure と同一の歩行・マッチ規約）。行列なし・stride なし。
// st: { hp, hq, pos, events:[{j,sigma}], matched:[{key,pi}] }（in-place 更新）。
// 周期が閉じたら true（st.pos = lambda）、cap 超過で false。
function e19WalkA(D, entryP, entryQ, pending, st, onMid) {
  const s = isqrtB(D);
  for (;;) {
    const a = st.hq > 0n ? e15FloorDiv(st.hp + s, st.hq) : -e15FloorDiv(st.hp + s, -st.hq) - 1n;
    const Pn = a * st.hq - st.hp; const Qn = (D - Pn * Pn) / st.hq; st.hp = Pn; st.hq = Qn; st.pos++;
    if (st.hp === entryP && st.hq === entryQ) break;
    if (st.hq === 1n || st.hq === -1n) st.events.push({ j: st.pos, sigma: Number(st.hq) });
    const g2 = pending.get(st.hp, st.hq);
    if (g2 !== undefined && g2.pi < 0) {
      g2.pi = st.pos;
      st.matched.push({ key: st.hp.toString() + '/' + st.hq.toString(), pi: st.pos });
      pending.delete(st.hp, st.hq);
    }
    if (onMid && st.pos % E19_MID_K === 0) onMid(st);
    if (st.pos > E19_MEASURE_CAP) return false;
  }
  return true;
}

// judged 規約（e18 との差分）: e19WalkA は match 時に pi のみ設定する（judged を
// 立てない）。pending の再照合は e15WalkCycleMatch と同じ g2.pi < 0 条件で防げる。
// g.judged は「その周期の全類が judgeOne を通った」ことを表し、周期閉鎖時に立てる。
// これにより ckpt の assigned（g.pi >= 0 && g.judged = 判定済み）と
// midCycle.matched（pi 判明・未判定）が正しく区別される。

// re-walk: 閉じた eventful 周期を cpRun（per-prime 行列積）つきで 1 回だけ再歩行し、
// 既知のイベント位置で CPev、既知の matched pi で CP_π、閉じた瞬間に T を集める。
// 自己検証: イベントは既知リストの位置・符号と完全一致、全 pi で拾うことを要求。
// st: { hp, hq, pos, cpRun: np×[4], CPev: np×[][4], CPpi: Map<pi, np*4 flat>, ePtr, pPtr }
function e19Rewalk(D, entryP, entryQ, primList, events, pis, st, onMid) {
  const s = isqrtB(D);
  const np = primList.length;
  for (;;) {
    const a = st.hq > 0n ? e15FloorDiv(st.hp + s, st.hq) : -e15FloorDiv(st.hp + s, -st.hq) - 1n;
    const aN = Number(a);
    for (let t = 0; t < np; t++) {
      const l = primList[t];
      const am = ((aN % l) + l) % l;
      st.cpRun[t] = e15MatMul([am, 1, 1, 0], st.cpRun[t], l);
    }
    const Pn = a * st.hq - st.hp; const Qn = (D - Pn * Pn) / st.hq; st.hp = Pn; st.hq = Qn; st.pos++;
    if (st.hp === entryP && st.hq === entryQ) break;
    if (st.hq === 1n || st.hq === -1n) {
      check(st.ePtr < events.length && events[st.ePtr].j === st.pos && events[st.ePtr].sigma === Number(st.hq),
        `e19 rewalk: event mismatch at pos ${st.pos} (expected ${st.ePtr < events.length ? events[st.ePtr].j : 'EOF'})`);
      for (let t = 0; t < np; t++) st.CPev[t].push(st.cpRun[t].slice());
      st.ePtr++;
    }
    while (st.pPtr < pis.length && pis[st.pPtr] === st.pos) {
      if (!st.CPpi.has(pis[st.pPtr])) {
        const flat = new Array(np * 4);
        for (let t = 0; t < np; t++) { const cr = st.cpRun[t], o = t * 4; flat[o] = cr[0]; flat[o + 1] = cr[1]; flat[o + 2] = cr[2]; flat[o + 3] = cr[3]; }
        st.CPpi.set(pis[st.pPtr], flat);
      }
      st.pPtr++;
    }
    if (onMid && st.pos % E19_MID_K === 0) onMid(st);
  }
  check(st.ePtr === events.length, `e19 rewalk: closed with ${st.ePtr}/${events.length} events`);
  check(st.pPtr === pis.length, `e19 rewalk: closed with ${st.pPtr}/${pis.length} pis`);
  return true;
}

// ---- 1 分岐判定（e19 interleaved: walk A + 周期閉鎖時判定）----
function e19JudgeBranch(bm, bkey, opts) {
  const classes = e13EnumClasses(bm);
  let nDEAD = 0, nLive = 0, nHardFpp = 0, nD2 = 0, nD3 = 0, nBoundD3 = 0;
  for (const cl of classes) {
    const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
    if (cl.type === 'DEAD') nDEAD++;
    if (live) nLive++;
    if (cl.hardFpp) { nHardFpp++; if (cl.j2t) nD2++; else if (!cl.lockOK) nD3++; else nBoundD3++; }
  }
  // prims union（クラス出現順）— e15JudgeBranch と同一
  const primUnion = []; const primUset = new Set();
  const clsPrims = new Array(classes.length);
  for (let i = 0; i < classes.length; i++) {
    const pr = e13Prims(classes[i].N);
    clsPrims[i] = pr;
    for (const l of pr) if (!primUset.has(l)) { primUset.add(l); primUnion.push(l); }
  }
  const NU = primUnion.length;
  const scratchA = new Float64Array(NU), scratchB = new Float64Array(NU);
  // per-class phase A+B1 — e15JudgeBranch と同一
  const walks = new Array(classes.length);
  const groups = new Map();
  for (let i = 0; i < classes.length; i++) {
    const cl = classes[i];
    const w = e15WalkToReduced(bm.D, cl.N, cl.z, clsPrims[i], scratchA, scratchB);
    walks[i] = { w, key: null };
    if (w.unresolved) continue;
    walks[i].key = w.hp.toString() + '/' + w.hq.toString();
    if (!groups.has(walks[i].key)) groups.set(walks[i].key, { entryP: w.hp, entryQ: w.hq, clsIdx: [], pi: -1, cyc: null, judged: false });
    groups.get(walks[i].key).clsIdx.push(i);
    walks[i].vA = clsPrims[i].map(() => 0); walks[i].vB = clsPrims[i].map(() => 0);
    for (let t = 0; t < clsPrims[i].length; t++) { walks[i].vA[t] = scratchA[t]; walks[i].vB[t] = scratchB[t]; }
  }
  // 集計（全て類順に依存しない量）— e15JudgeBranch と同一
  let prinLive = 0, unreal = 0, catMain = 0, catFlip = 0, catBoth = 0, catNeither = 0;
  let unres = 0, constr = 0, constrSkip = 0, maxLam = 0, maxWin = 0;
  let deadPrin = 0, nolockPrin = 0, j2tPrin = 0, diffAlg = 0, diffAlgCls = 0;
  const neitherConstr = [];
  let unresJ = 0;
  // e19 opts
  let e19Dir = '', e19Resume = false, e19KillAfter = 0, e19BudgetSec = 0, e19KillMid = false;
  if (opts && opts.e19) {
    e19Dir = opts.e19.dir || ''; e19Resume = !!opts.e19.resume;
    e19KillAfter = opts.e19.killAfter || 0; e19BudgetSec = opts.e19.timeBudgetSec || 0;
    e19KillMid = !!opts.e19.killMid;
  }
  const e19T0 = Date.now();
  let e19CkPath = '', e19CyclesDone = 0;
  if (e19Dir) {
    if (!E19FS) check(false, `e19 ${bkey}: fs unavailable; checkpointing disabled`);
    else {
      if (!E19FS.existsSync(e19Dir)) E19FS.mkdirSync(e19Dir, { recursive: true });
      e19CkPath = e19Dir + '/' + bkey.replace(/[^A-Za-z0-9]/g, '_') + '.e19ckpt.json';
    }
  }
  // phase A+B1 未解決類 — e15JudgeBranch と同一
  for (let i = 0; i < classes.length; i++) if (walks[i].w.unresolved) unres++;
  // ---- 1 類の判定（e15JudgeBranch から逐語・cyc/pi は引数）----
  const judgeOne = (i, cyc, pi) => {
    const cl = classes[i];
    const rec = walks[i];
    const lam = cyc.lam;
    let jr;
    if (lam <= E15_DIRECT_LAM) {
      const qmA2 = rec.vA.slice(), qmB2 = rec.vB.slice();
      jr = e15JudgeDirect(bm.D, clsPrims[i], rec.w.hp, rec.w.hq, rec.w.r, qmA2, qmB2, rec.w.swIdx, rec.w.mu, rec.w.hits, rec.w.primHits, rec.w.firstHit, rec.w.firstPrimHit);
      // 差分検証: 代数パスも実行して一致を要求
      const clsIdx = clsPrims[i].map(l => primUnion.indexOf(l));
      const ja = e15JudgeAlgebra(cyc, pi, rec.w.r, clsIdx, rec.vA, rec.vB, rec.w.hits, rec.w.primHits, rec.w.firstHit, rec.w.firstPrimHit);
      diffAlgCls++;
      if (!ja.unresolved) {
        if (ja.hits !== jr.hits || ja.primHits !== jr.primHits || ja.firstHit !== jr.firstHit || ja.firstPrimHit !== jr.firstPrimHit) {
          diffAlg++;
          check(false, `e15 DIFF: ${bkey} class ${i} direct(${jr.hits},${jr.primHits},${jr.firstHit},${jr.firstPrimHit}) != alg(${ja.hits},${ja.primHits},${ja.firstHit},${ja.firstPrimHit})`);
        }
      }
    } else {
      const clsIdx = clsPrims[i].map(l => primUnion.indexOf(l));
      jr = e15JudgeAlgebra(cyc, pi, rec.w.r, clsIdx, rec.vA, rec.vB, rec.w.hits, rec.w.primHits, rec.w.firstHit, rec.w.firstPrimHit);
      // 中λ分岐は第一クラスを直接歩行で交叉検証
      if (opts && opts.firstClsDirect && i === 0 && lam <= 500000) {
        const qmA2 = rec.vA.slice(), qmB2 = rec.vB.slice();
        const jd = e15JudgeDirect(bm.D, clsPrims[i], rec.w.hp, rec.w.hq, rec.w.r, qmA2, qmB2, rec.w.swIdx, rec.w.mu, rec.w.hits, rec.w.primHits, rec.w.firstHit, rec.w.firstPrimHit);
        check(!jd.unresolved && jd.hits === jr.hits && jd.primHits === jr.primHits && jd.firstHit === jr.firstHit && jd.firstPrimHit === jr.firstPrimHit,
          `e15 FIRSTCLS DIFF: class 0 direct(${jd.unresolved ? 'unres' : jd.hits + ',' + jd.primHits + ',' + jd.firstHit + ',' + jd.firstPrimHit}) != alg(${jr.hits},${jr.primHits},${jr.firstHit},${jr.firstPrimHit})`);
      }
    }
    if (jr.unresolved) { unresJ++; return; }
    if (jr.lam > maxLam) maxLam = jr.lam;
    if (jr.window > maxWin) maxWin = jr.window;
    const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
    if (jr.principal) {
      if (cl.type === 'DEAD') deadPrin++;
      else if (!cl.lockOK) nolockPrin++;
      if (cl.j2t) j2tPrin++;
      if (live) {
        prinLive++;
        const cat = e13CensusCat(cl);
        if (cat === 'main') catMain++; else if (cat === 'flip') catFlip++; else if (cat === 'both') catBoth++; else catNeither++;
        // 構成
        if (opts && opts.construct) {
          if (jr.firstPrimHit >= 0 && jr.firstPrimHit <= E15_CONSTR_CAP) {
            const c = e15ConstructAt(bm.D, cl.N, cl.z, jr.firstPrimHit, jr.swIdx);
            check(c.alpha * c.alpha - bm.D * c.gamma * c.gamma === cl.N, `e15 constr equation fail`);
            check(gcdB(c.alpha, c.gamma) === 1n, `e15 constr gcd fail`);
            check((((c.alpha - cl.z * c.gamma) % cl.M) + cl.M) % cl.M === 0n, `e15 constr congruence fail`);
            check((cl.g * c.alpha) % bm.aL === 0n, `e15 constr aL !| g*alpha`);
            constr++;
            if (cat === 'neither') neitherConstr.push({ i, g: cl.g, z: cl.z, alpha: c.alpha, gamma: c.gamma, fph: jr.firstPrimHit });
          } else constrSkip++;
        }
      }
    } else {
      if (live) unreal++;
    }
  };
  // ---- interleaved walk A + 周期閉鎖時判定 ----
  const pending = new E15PendingNest();
  for (const [key, g] of groups) pending.set(g);
  const diag = typeof process !== 'undefined' && process.env && process.env.E15_STREAM_DIAG === '1';
  const e19Cycles = []; // {lam, events, groups, classes} per judged cycle - the e18 measure census artifact, preserved under e19
  const countsSnap = () => ({ prinLive, unreal, catMain, catFlip, catBoth, catNeither, constr, constrSkip, maxLam, maxWin, deadPrin, nolockPrin, j2tPrin, diffAlg, diffAlgCls });
  const budgetHit = () => e19BudgetSec && (Date.now() - e19T0) / 1000 > e19BudgetSec;
  // resume — assigned（判定済み）と midCycle（walkA / rewalk 途中状態）を復元
  let midResume = null;
  if (e19Dir && e19Resume && E19FS && E19FS.existsSync(e19CkPath)) {
    const st = JSON.parse(E19FS.readFileSync(e19CkPath, 'utf8'));
    check(st.v === 1 && st.kind === 'e19-judge' && st.bkey === bkey, `e19 ${bkey}: checkpoint version/branch mismatch`);
    check(st.complete !== true, `e19 ${bkey}: checkpoint already complete`);
    for (const [key, pi] of st.assigned) {
      const g = groups.get(key);
      check(g !== undefined, `e19 ${bkey}: checkpoint group ${key} not in enum`);
      check(g.pi < 0, `e19 ${bkey}: duplicate assigned group ${key}`);
      g.pi = pi; g.judged = true; pending.delete(g.entryP, g.entryQ);
    }
    prinLive = st.counts.prinLive; unreal = st.counts.unreal;
    catMain = st.counts.catMain; catFlip = st.counts.catFlip; catBoth = st.counts.catBoth; catNeither = st.counts.catNeither;
    constr = st.counts.constr; constrSkip = st.counts.constrSkip; maxLam = st.counts.maxLam; maxWin = st.counts.maxWin;
    deadPrin = st.counts.deadPrin; nolockPrin = st.counts.nolockPrin; j2tPrin = st.counts.j2tPrin;
    diffAlg = st.counts.diffAlg; diffAlgCls = st.counts.diffAlgCls;
    unresJ = st.unresJudged;
    for (const nc of st.neitherConstr) neitherConstr.push({ i: nc.i, g: BigInt(nc.g), z: BigInt(nc.z), alpha: BigInt(nc.alpha), gamma: BigInt(nc.gamma), fph: nc.fph });
    e19CyclesDone = st.cyclesDone;
    if (st.cycles) for (const c of st.cycles) e19Cycles.push(c);
    if (st.midCycle) midResume = st.midCycle;
    if (diag) console.error(`[e19 ${bkey}] resumed: assigned=${st.assigned.length} cyclesDone=${e19CyclesDone} midCycle=${midResume ? midResume.phase : 'no'}`);
  }
  const midKillFired = { done: false };
  for (const [key0, g0] of groups) {
    if (g0.pi >= 0 && g0.judged) continue;
    let st, lam, rwResume = null;
    if (midResume && (midResume.phase === 'rewalk' || midResume.phase === 'closedPending')) {
      // ---- rewalk resume: walk A はこの周期を閉じた後、re-walk 途中で死んだ。
      // closedPending（e18 measure 引き取り）: 周期は閉じているが未判定（events=0 なら
      // 短絡で無料、events>0 なら pos=0 から re-walk）。どちらも判定して次の周期へ進む。
      // walkNext（引き取り時に次の周期の walk A が途中だった場合）: 判定後にその
      // walkA 状態を midResume に戻すので、次のループ反復で歩行が pos から再開される
      // （e18 側の部分歩行は失われない）。
      // entry は walk A 閉鎖時に pi=0 を設定済み（ckpt の assigned には judged=false
      // なので含まれず、新 Map 上は pi=-1 → このループで最初に到達する）。
      check(midResume.entryKey === key0, `e19 ${bkey}: ${midResume.phase} resume entry mismatch (${midResume.entryKey} != ${key0})`);
      const adoptNext = (midResume.phase === 'closedPending' && midResume.walkNext)
        ? { phase: 'walkA', entryKey: midResume.walkNext.entryKey, hp: midResume.walkNext.hp, hq: midResume.walkNext.hq, pos: midResume.walkNext.pos, events: midResume.walkNext.events, matched: midResume.walkNext.matched }
        : null;
      lam = midResume.lam;
      st = { events: midResume.events.map(e => ({ j: e.j, sigma: e.sigma })),
        matched: midResume.matched.map(m => ({ key: m.key, pi: m.pi })) };
      g0.pi = 0; g0.judged = false; pending.delete(g0.entryP, g0.entryQ);
      for (const m of st.matched) {
        const g = groups.get(m.key);
        check(g !== undefined, `e19 ${bkey}: ${midResume.phase} resume matched group ${m.key} not in enum`);
        check(g.pi < 0, `e19 ${bkey}: ${midResume.phase} resume duplicate matched group ${m.key}`);
        g.pi = m.pi; g.judged = false; pending.delete(g.entryP, g.entryQ);
      }
      if (midResume.phase === 'rewalk') rwResume = midResume;
      midResume = adoptNext;
    } else {
      // ---- walk A（純 CF 歩行・O(1) メモリ）----
      if (midResume && midResume.phase === 'walkA') {
        check(midResume.entryKey === key0, `e19 ${bkey}: walkA resume entry mismatch (${midResume.entryKey} != ${key0})`);
        st = { hp: BigInt(midResume.hp), hq: BigInt(midResume.hq), pos: midResume.pos,
          events: midResume.events.map(e => ({ j: e.j, sigma: e.sigma })),
          matched: midResume.matched.map(m => ({ key: m.key, pi: m.pi })) };
        for (const m of st.matched) {
          const g = groups.get(m.key);
          check(g !== undefined, `e19 ${bkey}: walkA resume matched group ${m.key} not in enum`);
          check(g.pi < 0, `e19 ${bkey}: walkA resume duplicate matched group ${m.key}`);
          g.pi = m.pi; g.judged = false; pending.delete(g.entryP, g.entryQ);
        }
        midResume = null;
      } else {
        check(!midResume, `e19 ${bkey}: midCycle phase ${midResume && midResume.phase} does not match the next unassigned group ${key0}`);
        st = { hp: g0.entryP, hq: g0.entryQ, pos: 0, events: [], matched: [] };
        if (st.hq === 1n || st.hq === -1n) st.events.push({ j: 0, sigma: Number(st.hq) });
      }
      const onMidA = (wst) => {
        e19CkptWrite(e19CkPath, bkey, false, e19CyclesDone, groups, countsSnap(), unresJ, neitherConstr,
          { phase: 'walkA', entryKey: key0, hp: String(wst.hp), hq: String(wst.hq), pos: wst.pos, events: wst.events, matched: wst.matched }, e19Cycles);
        if (!midKillFired.done && e19KillMid) { midKillFired.done = true; throw new Error('E19_KILLED_MID'); }
        if (budgetHit()) throw new Error('E19_PARTIAL');
      };
      const closed = e19WalkA(bm.D, g0.entryP, g0.entryQ, pending, st, e19CkPath ? onMidA : null);
      if (!closed) {
        check(false, `e19 ${bkey}: cycle walk exceeded E19_MEASURE_CAP=${E19_MEASURE_CAP} steps (triage fact; branch truncated, remaining classes counted unresolved)`);
        break;
      }
      lam = st.pos;
      g0.pi = 0; g0.judged = false;
      pending.delete(g0.entryP, g0.entryQ);
    }
    // ---- cyc 構築（events=0: 短絡形 / events>0: re-walk 1 回）----
    let cyc;
    if (st.events.length === 0) {
      cyc = { lam, events: [], T: null, CPev: null, strideCP: null, primList: primUnion, snapP: null, snapQ: null, snapD: bm.D, snapS: isqrtB(bm.D), CPpi: null };
    } else {
      const pis = st.matched.filter(m => m.pi > 0).map(m => m.pi).sort((a, b) => a - b);
      let rw;
      if (rwResume) {
        const np = primUnion.length;
        const cpRun = []; for (let t = 0; t < np; t++) cpRun.push([rwResume.cpRun[t * 4], rwResume.cpRun[t * 4 + 1], rwResume.cpRun[t * 4 + 2], rwResume.cpRun[t * 4 + 3]]);
        const CPev = []; for (let t = 0; t < np; t++) CPev.push([]);
        for (let e = 0; e < rwResume.CPev.length; e++) for (let t = 0; t < np; t++) { const f = rwResume.CPev[e]; CPev[t].push([f[t * 4], f[t * 4 + 1], f[t * 4 + 2], f[t * 4 + 3]]); }
        const CPpi = new Map(); for (const [pi, f] of rwResume.CPpi) CPpi.set(pi, f);
        rw = { hp: BigInt(rwResume.hp), hq: BigInt(rwResume.hq), pos: rwResume.pos, cpRun, CPev, CPpi, ePtr: rwResume.CPev.length, pPtr: rwResume.CPpi.length };
      } else {
        const np = primUnion.length;
        rw = { hp: g0.entryP, hq: g0.entryQ, pos: 0, cpRun: [], CPev: [], CPpi: new Map(), ePtr: 0, pPtr: 0 };
        for (let t = 0; t < np; t++) { rw.cpRun.push([1, 0, 0, 1]); rw.CPev.push([]); }
        if (g0.entryQ === 1n || g0.entryQ === -1n) {
          check(st.events.length > 0 && st.events[0].j === 0 && st.events[0].sigma === Number(g0.entryQ), `e19 ${bkey}: rewalk entry event mismatch`);
          for (let t = 0; t < np; t++) rw.CPev[t].push([1, 0, 0, 1]);
          rw.ePtr = 1;
        }
      }
      const onMidR = (rws) => {
        const np = primUnion.length;
        const cpRunFlat = new Array(np * 4);
        for (let t = 0; t < np; t++) { const cr = rws.cpRun[t], o = t * 4; cpRunFlat[o] = cr[0]; cpRunFlat[o + 1] = cr[1]; cpRunFlat[o + 2] = cr[2]; cpRunFlat[o + 3] = cr[3]; }
        const CPevSer = [];
        for (let e = 0; e < rws.CPev[0].length; e++) {
          const f = new Array(np * 4);
          for (let t = 0; t < np; t++) { const cr = rws.CPev[t][e], o = t * 4; f[o] = cr[0]; f[o + 1] = cr[1]; f[o + 2] = cr[2]; f[o + 3] = cr[3]; }
          CPevSer.push(f);
        }
        e19CkptWrite(e19CkPath, bkey, false, e19CyclesDone, groups, countsSnap(), unresJ, neitherConstr,
          { phase: 'rewalk', entryKey: key0, lam, events: st.events, matched: st.matched, hp: String(rws.hp), hq: String(rws.hq), pos: rws.pos, cpRun: cpRunFlat, CPev: CPevSer, CPpi: [...rws.CPpi.entries()] }, e19Cycles);
        if (!midKillFired.done && e19KillMid) { midKillFired.done = true; throw new Error('E19_KILLED_MID'); }
        if (budgetHit()) throw new Error('E19_PARTIAL');
      };
      e19Rewalk(bm.D, g0.entryP, g0.entryQ, primUnion, st.events, pis, rw, e19CkPath ? onMidR : null);
      cyc = { lam, events: st.events, T: rw.cpRun.map(cr => cr.slice()), CPev: rw.CPev, strideCP: null, primList: primUnion, snapP: null, snapQ: null, snapD: bm.D, snapS: isqrtB(bm.D), CPpi: rw.CPpi };
    }
    // ---- この周期に割り当てられた全グループの類を即時判定（類番号昇順）----
    const cycGroups = [g0].concat(st.matched.map(m => groups.get(m.key)));
    const idxs = [];
    for (const g of cycGroups) for (const i of g.clsIdx) idxs.push(i);
    idxs.sort((a, b) => a - b);
    if (diag) console.error(`[stream ${bkey}] cycle lam=${lam} events=${st.events.length} groups=${cycGroups.length} classes=${idxs.length}${st.events.length ? ' (e19 rewalk)' : ' (e19 short-circuit)'}`);
    for (const i of idxs) {
      const g = groups.get(walks[i].key);
      judgeOne(i, cyc, g.pi);
    }
    for (const g of cycGroups) g.judged = true;
    e19Cycles.push({ lam, events: st.events.length, groups: cycGroups.length, classes: idxs.length });
    // 即時解放
    cyc.T = null; cyc.CPev = null; cyc.CPpi = null; cyc = null;
    // 周期完了直後の checkpoint（1 周期 = 最大の損失単位）
    if (e19CkPath) {
      e19CyclesDone++;
      e19CkptWrite(e19CkPath, bkey, false, e19CyclesDone, groups, countsSnap(), unresJ, neitherConstr, null, e19Cycles);
      if (e19KillAfter && e19CyclesDone >= e19KillAfter) throw new Error('E19_KILLED');
      if (budgetHit()) throw new Error('E19_PARTIAL');
    }
  }
  let unassignedG = 0;
  for (const [gk, gg] of groups) if (gg.pi < 0 || !gg.judged) { unassignedG++; for (const i of gg.clsIdx) unresJ++; }
  check(unassignedG === 0, `e19 ${bkey}: unassigned groups ${unassignedG}`);
  // 完了 checkpoint（監査用に complete=true で残す）
  if (e19CkPath) e19CkptWrite(e19CkPath, bkey, true, e19CyclesDone, groups, countsSnap(), unresJ, neitherConstr, null, e19Cycles);

  return { classes: classes.length, nDEAD, nLive, nHardFpp, nD2, nD3, nBoundD3, prinLive, unreal, catMain, catFlip, catBoth, catNeither, unres: unres + unresJ, constr, constrSkip, maxLam, maxWin, deadPrin, nolockPrin, j2tPrin, diffAlg, diffAlgCls, neitherConstr };
}
