// ============================================================================
// e15_main_stream.js — 検証 + streaming 判定ドライバ（wave-4 設計）
// ============================================================================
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
// ---- 1 分岐判定（全クラス、streaming: 周期単位の判定＋即時解放）----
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
    if (jr.unresolved) { unres++; return; }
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
  const pending = new Map();
  for (const [key, g] of groups) pending.set(key, g);
  const diag = typeof process !== 'undefined' && process.env && process.env.E15_STREAM_DIAG === '1';
  for (const [key0, g0] of groups) {
    if (g0.pi >= 0) continue;
    const cw = e15WalkCycleMatch(bm.D, g0.entryP, g0.entryQ, primUnion, pending);
    check(cw !== null, `e15 ${bkey}: cycle walk failed`);
    g0.pi = 0; g0.cyc = cw.cyc;
    for (const mg of cw.matched) mg.cyc = cw.cyc;
    pending.delete(key0);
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
  }
  let unassignedG = 0;
  for (const [gk, gg] of groups) if (gg.pi < 0 || !gg.judged) unassignedG++;
  check(unassignedG === 0, `e15 ${'?'}: unassigned groups ${unassignedG}`);
  return { classes: classes.length, nDEAD, nLive, nHardFpp, nD2, nD3, nBoundD3, prinLive, unreal, catMain, catFlip, catBoth, catNeither, unres, constr, constrSkip, maxLam, maxWin, deadPrin, nolockPrin, j2tPrin, diffAlg, diffAlgCls, neitherConstr };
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
  const strideCP = new Array(np); for (let t = 0; t < np; t++) strideCP[t] = [[1, 0, 0, 1]];
  const snapP = [entryP], snapQ = [entryQ]; // index 0 = 入口状態（初期 push 必須）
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
    if (pos % E15_STRIDE === 0) { for (let t = 0; t < np; t++) strideCP[t].push(cpRun[t].slice()); snapP.push(hp); snapQ.push(hq); }
    const k2 = hp.toString() + '/' + hq.toString();
    const g2 = pending.get(k2);
    if (g2 && g2.pi < 0) { g2.pi = pos; matched.push(g2); pending.delete(k2); }
    if (pos > 400000000) return null;
  }
  const lamV = pos;
  const T = new Array(np); for (let t = 0; t < np; t++) T[t] = cpRun[t].slice();
  return { cyc: { lam: lamV, events, T, CPev, strideCP, primList, snapP, snapQ, snapD: D, snapS: s }, matched };
}
