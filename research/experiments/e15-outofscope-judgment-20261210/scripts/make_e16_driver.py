#!/usr/bin/env python3
"""make_e16_driver.py — generate e16_main_resume.js from the pinned e15_main_stream_fast.js.

e16 design (inter-cycle checkpoint/resume for the e16-class branches:
neg(1338397,1020548) / neg(2992580,1533781) / neg(17305348,12046613) /
pos(8875105,825266) / pos(639097,575521)):

The streaming judge is already per-cycle: each cycle walk assigns a set of
groups and those classes are judged immediately and released. The e16 driver
adds a compact checkpoint written after every completed cycle:

  { v, bkey, complete, cyclesDone, assigned: [group keys judged so far],
    counts: {prinLive..diffAlgCls}, unresJudged, neitherConstr: [{i,g,z,alpha,gamma,fph}] }

Resume rebuilds the deterministic enum+reduce phase (same code), marks the
assigned groups (pi=0, judged=true, removed from pending), restores the
aggregate counters and the neither-construction list, and continues the group
loop exactly where the previous process stopped. A killed process loses at
most the partially walked cycle (checkpoints are only written on cycle
completion; write is tmp+rename atomic).

With E16 opts absent the driver is functionally identical to the pinned fast
driver (the only code-path differences are the unres accumulator split
unres = unresWalk + unresJ, which preserves the returned sum, and the
no-op checkpoint block). opts.e16 = { dir, resume, killAfter, timeBudgetSec }:

  dir           checkpoint directory (enables checkpointing)
  resume        load the checkpoint if it exists
  killAfter     test hook: throw Error('E16_KILLED') once cyclesDone >= N
                (cyclesDone is cumulative across resumes)
  timeBudgetSec soft budget: throw Error('E16_BUDGET') after the first cycle
                that ends past the budget (checked only between cycles)

Usage for a real e16-class branch (sections catch E16_KILLED/E16_BUDGET,
print an INCOMPLETE line, and skip the S3 asserts; the next session resumes):

  e15JudgeBranch(bm, key, { construct: true, firstClsDirect: true,
    e16: { dir: CKPT_DIR, resume: process.env.E16_RESUME === '1',
           timeBudgetSec: Number(process.env.E16_TIME_BUDGET_SEC || 0) } })
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FAST_PIN = "c1216a87e3aed8ac473ad129847739d3e63188046dc00e88f0e12fcdcec9f3c6"


def die(msg):
    sys.exit(msg)


with open(os.path.join(HERE, "e15_main_stream_fast.js"), "rb") as f:
    src = f.read()
got = hashlib.sha256(src).hexdigest()
if got != FAST_PIN:
    die(f"e15_main_stream_fast.js sha256 mismatch: {got} != {FAST_PIN}")
text = src.decode("utf-8")

REPLACEMENTS = []


def rep(old, new, what):
    REPLACEMENTS.append((old, new, what))


# (E0) header note
rep(
    "// E15_STREAM_DIAG=1 で周期ごとの診断行を stderr に出力（stdout は不変）。",
    """// E15_STREAM_DIAG=1 で周期ごとの診断行を stderr に出力（stdout は不変）。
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
// monolithic と kill+resume の結果の全フィールド一致を要求）。""",
    "header note",
)

# (R1) fs require + helpers after the pending nest class
rep(
    """  delete(p, q) { const inner = this.m.get(p); if (inner !== undefined) { inner.delete(q); if (inner.size === 0) this.m.delete(p); } }
}
""",
    """  delete(p, q) { const inner = this.m.get(p); if (inner !== undefined) { inner.delete(q); if (inner.size === 0) this.m.delete(p); } }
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
""",
    "fs + ckpt helpers",
)

# (R3) counts declaration + e16 state init
rep(
    """  // 集計（全て類順に依存しない量）
  let prinLive = 0, unreal = 0, catMain = 0, catFlip = 0, catBoth = 0, catNeither = 0;
  let unres = 0, constr = 0, constrSkip = 0, maxLam = 0, maxWin = 0;
  let deadPrin = 0, nolockPrin = 0, j2tPrin = 0, diffAlg = 0, diffAlgCls = 0;
  const neitherConstr = [];
""",
    """  // 集計（全て類順に依存しない量）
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
""",
    "counts + e16 state",
)

# (R4a) resume load after pending setup
rep(
    """  const pending = new E15PendingNest();
  for (const [key, g] of groups) pending.set(g);
  const diag = typeof process !== 'undefined' && process.env && process.env.E15_STREAM_DIAG === '1';
""",
    """  const pending = new E15PendingNest();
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
""",
    "resume load",
)

# (R3b) judgeOne unresolved -> unresJ
rep(
    "    if (jr.unresolved) { unres++; return; }",
    "    if (jr.unresolved) { unresJ++; return; }",
    "judgeOne unresJ",
)

# (R4b) checkpoint after each cycle
rep(
    """    cw.cyc = null; cw.matched = null;
  }
""",
    """    cw.cyc = null; cw.matched = null;
    // (R4b) e16: 周期完了直後の checkpoint（1 周期 = 最大の損失単位）
    if (e16CkPath) {
      e16CyclesDone++;
      e16CkptWrite(e16CkPath, bkey, groups, { prinLive, unreal, catMain, catFlip, catBoth, catNeither, constr, constrSkip, maxLam, maxWin, deadPrin, nolockPrin, j2tPrin, diffAlg, diffAlgCls }, unresJ, neitherConstr, e16CyclesDone, false);
      if (e16KillAfter && e16CyclesDone >= e16KillAfter) throw new Error('E16_KILLED');
      if (e16BudgetSec && (Date.now() - e16T0) / 1000 > e16BudgetSec) throw new Error('E16_BUDGET');
    }
  }
""",
    "per-cycle checkpoint",
)

# (R3c) final loop unres -> unresJ
rep(
    "  for (const [gk, gg] of groups) if (gg.pi < 0 || !gg.judged) { unassignedG++; for (const i of gg.clsIdx) unres++; } // (F3) 未割当グループの類は unres に計上（出版版はここを BAD 検出のみに使用）",
    "  for (const [gk, gg] of groups) if (gg.pi < 0 || !gg.judged) { unassignedG++; for (const i of gg.clsIdx) unresJ++; } // (F3) 未割当グループの類は unres に計上（出版版はここを BAD 検出のみに使用）",
    "final loop unresJ",
)

# (R5) completion checkpoint
rep(
    "  check(unassignedG === 0, `e15 ${bkey}: unassigned groups ${unassignedG}`);",
    """  check(unassignedG === 0, `e15 ${bkey}: unassigned groups ${unassignedG}`);
  // (R5) e16: 完了 checkpoint（監査用に complete=true で残す）
  if (e16CkPath) e16CkptWrite(e16CkPath, bkey, groups, { prinLive, unreal, catMain, catFlip, catBoth, catNeither, constr, constrSkip, maxLam, maxWin, deadPrin, nolockPrin, j2tPrin, diffAlg, diffAlgCls }, unresJ, neitherConstr, e16CyclesDone, true);
""",
    "completion checkpoint",
)

# (R3d) return: unres = unresWalk + unresJ
rep(
    "catNeither, unres, constr, constrSkip, maxLam, maxWin, deadPrin, nolockPrin, j2tPrin, diffAlg, diffAlgCls, neitherConstr };",
    "catNeither, unres: unres + unresJ, constr, constrSkip, maxLam, maxWin, deadPrin, nolockPrin, j2tPrin, diffAlg, diffAlgCls, neitherConstr };",
    "return unres sum",
)

for old, new, what in REPLACEMENTS:
    n = text.count(old)
    if n != 1:
        die(f"replacement target for {what} occurs {n} times (expected 1)")
    text = text.replace(old, new)

out = text.encode("utf-8")
with open(os.path.join(HERE, "e16_main_resume.js"), "wb") as f:
    f.write(out)
print(f"written e16_main_resume.js: {len(out)} bytes, sha256 {hashlib.sha256(out).hexdigest()}")
