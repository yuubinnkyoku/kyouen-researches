// ============================================================================
// e15_main_stream_fast.js — 検証 + streaming 判定ドライバ（wave-4 設計 + 2 修正）
// ============================================================================
// e15_main_stream.js（出版 wave-4 pin 626d24c6）からの差分は 3 点のみ:
//   (F1) pending 索引を文字列キー（hp.toString()+'/'+hq.toString() の per-step
//        BigInt toString x2）から nested BigInt Map（Map<BigInt, Map<BigInt, g>>）
//        に置換。per-step の BigInt toString が歩行の支配コスト（同時セッション
//        の独立実装で ~3.2x と測定済み）。BigInt Map キーは値等価（SameValueZero）
//        なので照合意味は文字列キーと完全に一致する。
//   (F2) 周期歩行の打ち切り上限を 400M 固定から E15_WALK_CAP（env・既定 400M・
//        出版版と同じ値）に変更。cap を超えた周期は null を返す点は出版版と同一。
//   (F3) e15WalkCycleMatch が null を返したとき（cap 超過）に出版版は
//        cw.cyc へのアクセスで TypeError 即死していたのを、[BAD] 記録の上
//        その branch の未判定類を unres に計上して run を継続するように変更
//        （timeout を実験事実として完走させるため）。ゲート（wave-3 sections・
//        全周期 λ<=171.6M < 400M）ではこの経路は実行されず出力は不変。
// e15_main.js（出版 wave-3 版 sha256 1362969f...）との差分は e15JudgeBranch のみ:
// walk-then-judge 設計は全周期のスナップショット（events/CPev/T/strideCP/snapP/
// snapQ、メモリ O(Σλ/1024)）を判定まで一括保持するため、多周期大λ分岐
// pos(823021,1537)（周期 68.4M..136.9M 歩×13+ 周期、Σλ>1.16B 歳歩）で
// V8 heap OOM（~528MB、cgroup 1.09GB 下の既定上限 ~512MB）する。
// streaming 設計は各周期の歩行完了直後にその周期に割り当てられた全グループの
// 類を判定して周期オブジェクトを即時解放する。ピークメモリは単一周期の
// スナップショット O(λ_max/1024) に限定される（λ=171.6M で ~65-80MB）。
//
// 出力の等価性: 判定順は類順から周期完了順に変わるが、W 行の全集計量は
// 和・max・(fph,i) 全順序ソート（neither-point 行）で類順に依存せず、
// 各類の判定は (周期データ, pi, 類レコード) のみから決まる（周期データは
// 出版版と同一の歩行順・同一の e15WalkCycleMatch で生成される）。
// よって stdout は出版 run5 と byte-identical になる（回帰ゲートで検証）。
// E15_STREAM_DIAG=1 で周期ごとの診断行を stderr に出力（stdout は不変）。
// ============================================================================
// e16_main_resume.js — e15_main_stream_fast.js + inter-cycle checkpoint/resume
// ============================================================================
// 生成: make_e16_driver.py（ピン c1216a87 の fast driver に以下の変更のみ）:
//   (R1) E16FS（fs require・失敗時 null で checkpoint 無効）
//   (R2) e16CkptWrite/e16CkptLoad ヘルパー（tmp+rename atomic・BigInt は文字列化）
//   (R3) e15JudgeBranch に opts.e16 = { dir, resume, killAfter, timeBudgetSec }
//        を追加。dir 未指定時の動作は fast driver と機能同一（unres の計上を
//        unresWalk（phase A 未解決）+ unresJ（判定未解決・未割当）に分割するが
//        戻り値の和は不変）。
//   (R4) 各周期完了直後に checkpoint を書く（1 周期 = 最大の損失単位）。
//        killAfter/timeBudgetSec は周期境界でのみ発火（E16_KILLED / E16_BUDGET）。
//   (R5) 完了時に complete=true の checkpoint を残す（監査用）。
// resume の決定論性: enum+reduce 位相は既存コードの再実行（決定論的）で
// グループ順（Map 挿入順）も不変。checkpoint は割当済み group key の集合と
// 集計カウンタ・neitherConstr のみを保持し、周期データ本体は再歩行で復元する。
// 出力の等価性: 完走時の W 行は fast driver と同一（検証: T セクションで
// monolithic と kill+resume の結果の全フィールド一致を要求）。
// ---- 1 分岐判定（全クラス、streaming: 周期単位の判定＋即時解放）----
// (F2) 周期歩行 cap: env E15_WALK_CAP（既定 400M = 出版版の固定値）
const E15_WALK_CAP = (typeof process !== 'undefined' && process.env && Number(process.env.E15_WALK_CAP)) || 400000000;
// (F1) pending 索引: nested BigInt Map（per-step toString 除去・照合意味は不変）
class E15PendingNest {
  constructor() { this.m = new Map(); }
  set(g) { let inner = this.m.get(g.entryP); if (inner === undefined) { inner = new Map(); this.m.set(g.entryP, inner); } inner.set(g.entryQ, g); }
  get(p, q) { const inner = this.m.get(p); return inner === undefined ? undefined : inner.get(q); }
  delete(p, q) { const inner = this.m.get(p); if (inner !== undefined) { inner.delete(q); if (inner.size === 0) this.m.delete(p); } }
}
// (R1) e16: fs（バンドル内で require 可能・失敗時 null で checkpoint 無効）
let E16FS = null; try { E16FS = require('fs'); } catch (e) {}
// (R2) e16 checkpoint 書き込み（tmp+rename atomic・BigInt は文字列化）
function e16CkptWrite(path, bkey, groups, counts, unresJudged, neitherConstr, cyclesDone, complete) {
  const assigned = [];
  for (const [key, g] of groups) if (g.pi >= 0 && g.judged) assigned.push(key);
  const st = { v: 1, bkey, complete, cyclesDone, assigned, counts, unresJudged,
    neitherConstr: neitherConstr.map(nc => ({ i: nc.i, g: String(nc.g), z: String(nc.z), alpha: String(nc.alpha), gamma: String(nc.gamma), fph: nc.fph })) };
  const tmp = path + '.tmp';
  E16FS.writeFileSync(tmp, JSON.stringify(st));
  E16FS.renameSync(tmp, path);
}
function e15JudgeBranch(bm, bkey, opts) {
  const classes = e13EnumClasses(bm);
  let nDEAD = 0, nLive = 0, nHardFpp = 0, nD2 = 0, nD3 = 0, nBoundD3 = 0;
  for (const cl of classes) {
    const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
    if (cl.type === 'DEAD') nDEAD++;
    if (live) nLive++;
    if (cl.hardFpp) { nHardFpp++; if (cl.j2t) nD2++; else if (!cl.lockOK) nD3++; else nBoundD3++; }
  }
  // prims union（クラス出現順）
  const primUnion = []; const primUset = new Set();
  const clsPrims = new Array(classes.length);
  for (let i = 0; i < classes.length; i++) {
    const pr = e13Prims(classes[i].N);
    clsPrims[i] = pr;
    for (const l of pr) if (!primUset.has(l)) { primUset.add(l); primUnion.push(l); }
  }
  const NU = primUnion.length;
  const scratchA = new Float64Array(NU), scratchB = new Float64Array(NU);
  // per-class phase A+B1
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
  // 集計（全て類順に依存しない量）
  let prinLive = 0, unreal = 0, catMain = 0, catFlip = 0, catBoth = 0, catNeither = 0;
  let unres = 0, constr = 0, constrSkip = 0, maxLam = 0, maxWin = 0;
  let deadPrin = 0, nolockPrin = 0, j2tPrin = 0, diffAlg = 0, diffAlgCls = 0;
  const neitherConstr = [];
  // (R3) e16: unres を unresWalk（この行: phase A 未解決）と unresJ（判定未解決+未割当）に分割。
  // 戻り値の unres は和（fast driver と同一値）。resume 時は unresJ のみ checkpoint から復元し
  // unresWalk は enum+reduce の再実行で自然に再計算される（決定論的・二重計上なし）。
  let unresJ = 0;
  let e16Dir = '', e16Resume = false, e16KillAfter = 0, e16BudgetSec = 0;
  if (opts && opts.e16) {
    e16Dir = opts.e16.dir || ''; e16Resume = !!opts.e16.resume;
    e16KillAfter = opts.e16.killAfter || 0; e16BudgetSec = opts.e16.timeBudgetSec || 0;
  }
  const e16T0 = Date.now();
  let e16CkPath = '', e16CyclesDone = 0;
  if (e16Dir) {
    if (!E16FS) check(false, `e16 ${bkey}: fs unavailable; checkpointing disabled`);
    else {
      if (!E16FS.existsSync(e16Dir)) E16FS.mkdirSync(e16Dir, { recursive: true });
      e16CkPath = e16Dir + '/' + bkey.replace(/[^A-Za-z0-9]/g, '_') + '.e16ckpt.json';
    }
  }
  // phase A+B1 未解決類（グループに入らない; 出版版と同様 unres に計上）
  for (let i = 0; i < classes.length; i++) if (walks[i].w.unresolved) unres++;
  // ---- 1 類の判定（出版版の類ループ本体と同一ロジック、cyc/pi は引数）----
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
  // ---- streaming 周期ウォーク: 1 周期ごとに判定して即時解放 ----
  // （グループ挿入順 = 決定論的; 未割当グループの状態を歩行中に照合 — 出版版と同一）
  const pending = new E15PendingNest();
  for (const [key, g] of groups) pending.set(g);
  const diag = typeof process !== 'undefined' && process.env && process.env.E15_STREAM_DIAG === '1';
  // (R4a) e16: resume — checkpoint から割当済み group を復元し集計を継続
  if (e16Dir && e16Resume && E16FS && E16FS.existsSync(e16CkPath)) {
    const st = JSON.parse(E16FS.readFileSync(e16CkPath, 'utf8'));
    check(st.v === 1 && st.bkey === bkey, `e16 ${bkey}: checkpoint version/branch mismatch`);
    check(st.complete !== true, `e16 ${bkey}: checkpoint already complete`);
    for (const key of st.assigned) {
      const g = groups.get(key);
      check(g !== undefined, `e16 ${bkey}: checkpoint group ${key} not in enum`);
      check(g.pi < 0, `e16 ${bkey}: duplicate assigned group ${key}`);
      g.pi = 0; g.judged = true; pending.delete(g.entryP, g.entryQ);
    }
    prinLive = st.counts.prinLive; unreal = st.counts.unreal;
    catMain = st.counts.catMain; catFlip = st.counts.catFlip; catBoth = st.counts.catBoth; catNeither = st.counts.catNeither;
    constr = st.counts.constr; constrSkip = st.counts.constrSkip; maxLam = st.counts.maxLam; maxWin = st.counts.maxWin;
    deadPrin = st.counts.deadPrin; nolockPrin = st.counts.nolockPrin; j2tPrin = st.counts.j2tPrin;
    diffAlg = st.counts.diffAlg; diffAlgCls = st.counts.diffAlgCls;
    unresJ = st.unresJudged;
    for (const nc of st.neitherConstr) neitherConstr.push({ i: nc.i, g: BigInt(nc.g), z: BigInt(nc.z), alpha: BigInt(nc.alpha), gamma: BigInt(nc.gamma), fph: nc.fph });
    e16CyclesDone = st.cyclesDone;
    if (diag) console.error(`[e16 ${bkey}] resumed: assigned=${st.assigned.length} cyclesDone=${e16CyclesDone} unresJudged=${unresJ} neitherConstr=${neitherConstr.length}`);
  }
  for (const [key0, g0] of groups) {
    if (g0.pi >= 0) continue;
    const cw = e15WalkCycleMatch(bm.D, g0.entryP, g0.entryQ, primUnion, pending);
    if (cw === null) { // (F3) cap 超過は BAD 記録して branch 打ち切り（出版版は TypeError 即死）
      // 注: 打ち切り（break）でなければ、同じ長周期上の未照合グループが
      // 個別に再歩行され cap 歩を毎回消費し最悪 (グループ数)×cap 歩になる。
      // 1 周期でも cap を超えた branch は Σλ が非実用的と判定し、残り全
      // グループ（この walk で照合済みのものを含む）を最終ループで unres 計上。
      check(false, `e15 ${bkey}: cycle walk exceeded E15_WALK_CAP=${E15_WALK_CAP} steps (timeout fact; branch truncated, remaining classes counted unresolved)`);
      break;
    }
    g0.pi = 0; g0.cyc = cw.cyc;
    for (const mg of cw.matched) mg.cyc = cw.cyc;
    pending.delete(g0.entryP, g0.entryQ);
    // この周期に割り当てられた全グループの類を即時判定（類番号昇順）
    const cycGroups = [g0].concat(cw.matched);
    const idxs = [];
    for (const g of cycGroups) for (const i of g.clsIdx) idxs.push(i);
    idxs.sort((a, b) => a - b);
    if (diag) console.error(`[stream ${bkey}] cycle lam=${cw.cyc.lam} events=${cw.cyc.events.length} groups=${cycGroups.length} classes=${idxs.length}`);
    for (const i of idxs) {
      const g = groups.get(walks[i].key);
      judgeOne(i, cw.cyc, g.pi);
    }
    for (const g of cycGroups) g.judged = true;
    // 即時解放（スナップショット・イベント・転移行列を参照切れさせて GCへ）
    g0.cyc = null;
    for (const mg of cw.matched) mg.cyc = null;
    cw.cyc = null; cw.matched = null;
    // (R4b) e16: 周期完了直後の checkpoint（1 周期 = 最大の損失単位）
    if (e16CkPath) {
      e16CyclesDone++;
      e16CkptWrite(e16CkPath, bkey, groups, { prinLive, unreal, catMain, catFlip, catBoth, catNeither, constr, constrSkip, maxLam, maxWin, deadPrin, nolockPrin, j2tPrin, diffAlg, diffAlgCls }, unresJ, neitherConstr, e16CyclesDone, false);
      if (e16KillAfter && e16CyclesDone >= e16KillAfter) throw new Error('E16_KILLED');
      if (e16BudgetSec && (Date.now() - e16T0) / 1000 > e16BudgetSec) throw new Error('E16_BUDGET');
    }
  }
  let unassignedG = 0;
  for (const [gk, gg] of groups) if (gg.pi < 0 || !gg.judged) { unassignedG++; for (const i of gg.clsIdx) unresJ++; } // (F3) 未割当グループの類は unres に計上（出版版はここを BAD 検出のみに使用）
  check(unassignedG === 0, `e15 ${bkey}: unassigned groups ${unassignedG}`);
  // (R5) e16: 完了 checkpoint（監査用に complete=true で残す）
  if (e16CkPath) e16CkptWrite(e16CkPath, bkey, groups, { prinLive, unreal, catMain, catFlip, catBoth, catNeither, constr, constrSkip, maxLam, maxWin, deadPrin, nolockPrin, j2tPrin, diffAlg, diffAlgCls }, unresJ, neitherConstr, e16CyclesDone, true);

  return { classes: classes.length, nDEAD, nLive, nHardFpp, nD2, nD3, nBoundD3, prinLive, unreal, catMain, catFlip, catBoth, catNeither, unres: unres + unresJ, constr, constrSkip, maxLam, maxWin, deadPrin, nolockPrin, j2tPrin, diffAlg, diffAlgCls, neitherConstr };
}

// 周期ウォーク（pending グループの状態照合つき）— 出版 e15_main.js から逐語
// （メモリ設計（amendment）: strideCP[t][k]=CP_{k·1024} と整列した snapP/snapQ[k]
// （位置 k·1024 の CF 状態、index 0 = 入口状態の初期 push 必須）を記録し、
// e15CPat が末尾 ≤1023 歩を BigInt 再歩行で復元する。メモリ O(λ/1024)。）
function e15WalkCycleMatch(D, entryP, entryQ, primList, pending) {
  const s = isqrtB(D);
  let hp = entryP, hq = entryQ, pos = 0;
  const matched = [];
  const events = [];
  const np = primList.length;
  const cpRun = new Array(np); for (let t = 0; t < np; t++) cpRun[t] = [1, 0, 0, 1];
  const CPev = new Array(np); for (let t = 0; t < np; t++) CPev[t] = [];
  // (R6) flat typed-array stride storage (e17 memory hardening): strideCP[t] = Int32Array(cap*4)
  // with slot k at offset k*4; snapP/snapQ = Float64Array(cap). CF reduced states satisfy
  // |hp| <= s < 2^53 and 1 <= hq <= 2s+2 < 2^53 (exact Number()/Float64 round-trips); matrix
  // entries are residues mod l, exact in Int32. cap starts at 16 slots and doubles as needed.
  let snapCap = 16;
  const strideCP = new Array(np); for (let t = 0; t < np; t++) { strideCP[t] = new Int32Array(snapCap * 4); strideCP[t].set([1, 0, 0, 1]); }
  let snapP = new Float64Array(snapCap), snapQ = new Float64Array(snapCap); // index 0 = 入口状態（初期 push 必須）
  snapP[0] = Number(entryP); snapQ[0] = Number(entryQ);
  if (hq === 1n || hq === -1n) { events.push({ j: 0, sigma: Number(hq) }); for (let t = 0; t < np; t++) CPev[t].push([1, 0, 0, 1]); }
  // 位置 0 の状態照合（自分自身）
  for (;;) {
    const a = hq > 0n ? e15FloorDiv(hp + s, hq) : -e15FloorDiv(hp + s, -hq) - 1n;
    const aN = Number(a);
    for (let t = 0; t < np; t++) {
      const l = primList[t];
      const am = ((aN % l) + l) % l;
      cpRun[t] = e15MatMul([am, 1, 1, 0], cpRun[t], l);
    }
    const Pn = a * hq - hp; const Qn = (D - Pn * Pn) / hq; hp = Pn; hq = Qn; pos++;
    if (hp === entryP && hq === entryQ) break;
    if (hq === 1n || hq === -1n) {
      events.push({ j: pos, sigma: Number(hq) });
      for (let t = 0; t < np; t++) CPev[t].push(cpRun[t].slice());
    }
    if (pos % E15_STRIDE === 0) {
      const kSnap = pos / E15_STRIDE;
      if (kSnap >= snapCap) {
        snapCap = snapCap * 2;
        for (let t = 0; t < np; t++) { const ns = new Int32Array(snapCap * 4); ns.set(strideCP[t]); strideCP[t] = ns; }
        const npp = new Float64Array(snapCap); npp.set(snapP); snapP = npp;
        const nqq = new Float64Array(snapCap); nqq.set(snapQ); snapQ = nqq;
      }
      for (let t = 0; t < np; t++) { const s4 = kSnap * 4, cr = cpRun[t], sc = strideCP[t]; sc[s4] = cr[0]; sc[s4 + 1] = cr[1]; sc[s4 + 2] = cr[2]; sc[s4 + 3] = cr[3]; }
      snapP[kSnap] = Number(hp); snapQ[kSnap] = Number(hq);
    }
    const g2 = pending.get(hp, hq);
    if (g2 !== undefined && g2.pi < 0) { g2.pi = pos; matched.push(g2); pending.delete(hp, hq); }
    if (pos > E15_WALK_CAP) return null;
  }
  const lamV = pos;
  const T = new Array(np); for (let t = 0; t < np; t++) T[t] = cpRun[t].slice();
  return { cyc: { lam: lamV, events, T, CPev, strideCP, primList, snapP, snapQ, snapD: D, snapS: s }, matched };
}
