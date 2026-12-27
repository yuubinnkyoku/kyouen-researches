---
id: K3545
title: "BEYOND-SUM QUADRANT THEOREM: 位置帰納で (a)MASTER/(b)W/(c)FAR-FIELD/(d)列頭/(e)弱カラム の5領域が一体証明され、和を超える上方領域 (π>=σ+1, ρ>=σ) が全族・全行で完全決定 (ρ>=σ+1 の行全体は 2(π%2)+σ偶奇定数に崩壊、π=σ+1,ρ=σ は 1/2、列 π>=σ+2,ρ=σ は ≠0/≠1)。K3540 の open課題「ρ=s での W の偶奇構造」に完全解答 (偶数 s では全族で値ちょうど2)。未決定領域が {π>=σ+1, ρ<=σ-1} に精密化"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases:
  - "BEYOND-SUM QUADRANT THEOREM (2026-12-27 1215z fast lane, PROVED by single position induction with machine-checked steps, engine K3513-pinned blob 865b2f71): kappa=1 residual game H(pi;X;rho), X nonempty family, sigma=sum(X). Partition all points (pi,rho) sigma-relative into 5 regions: (a) pi<=min(rho,sigma): H=2(pi%2) [MASTER K3540]; (b) pi=rho+1<=sigma: H=1 [W K3540, here extended to single-token families]; (c) pi>=sigma+1 AND rho>=sigma+1: H=1 (sigma odd) / 0 (sigma even) [FAR-FIELD, new]; (d) pi=sigma+1, rho=sigma: H=1 (sigma odd) / 2 (sigma even) [LAYER-1 column head, new]; (e) pi>=sigma+2, rho=sigma: H!=0 (sigma odd) / H!=1 (sigma even) [weak column, new]. PROOF: single induction on position pi (family and row universally quantified in the IH, same skeleton as K3540 MASTER); every child (A: x>=2->x-1 same row; B: 1 removed row+1; C: row-1 xor 1) sits at position pi-1, so the IH at pi-1 supplies every needed value. Region steps: (c) A/B children land in the children's region (c) (child sum sigma-1) carrying the single parity(sigma-1) value; the C-child at k=1 hits MASTER (position sigma, row>=sigma), at k>=2,c>=2 hits the same family's region (c) at position pi-1, at k>=2,c=1 hits the column (d)/(e) at position pi-1 where only the weak inequality is used; mex: sigma odd -> 0 in options (children) and 1 not in options -> 1; sigma even -> options subset {1, C!=0} -> 0. (d) children hit the children's (c), C-child is the W point (sigma;X;sigma-1)=1 -> C=0; mex {0}->1 (odd), {1,0}->2 (even). (e) children hit the children's (c) carrying parity(sigma-1); the C-child lands in the UNDETERMINED below-row region (row sigma-1) and is NOT used: sigma odd -> 0 in options -> mex!=0; sigma even -> 1 in options -> mex!=1. This is why the induction closes: the only footprint into open territory is (e)'s C-child, where the claim needs no value. Empty-fiber lemma H(R;();z)=0 (induction on R, options subset {1}) included. WELL-FOUNDED: position strictly decreases. COROLLARIES: (1) ROWS-ABOVE-SUM COLLAPSE: every row rho>=sigma+1 is COMPLETELY determined: pi<=sigma -> 2(pi%2), pi>=sigma+1 -> 1 (odd) / 0 (even); the family's internal structure survives only through sigma's parity (B8: 10,360 pts bad 0). (2) Row rho=sigma is exact through pi=sigma+1 and value-restricted beyond. (3) K3540's open 'W at rho=s parity structure' fully answered: H(s+1;X;s)=1 (s odd) / 2 (s even) for EVERY family — at even s the failure is universal with value exactly 2 (K3540's census undercounted: the value is 2 for all 159 families s<=12, not 144), and for odd s W holds at EVERY row rho>=s (superdiagonal pi=rho+1>=s+1 lies in region (c)). (4) K3540 P5 sharpness explained: the row-(s+1) break at the diagonal position is the MASTER->FAR-FIELD transition (1/0 vs 2(pi%2)). (5) The open structure of the beyond-sum problem is now SHARPLY DELIMITED to the below-row region {pi>=sigma+1, rho<=sigma-1} — exactly where the K3511-K3533 window/band program and ROW-T4's high-region obligation (row t-4=sigma-4) live. COLUMN DATA (not a claim): row rho=sigma, pi=sigma+k (k>=2) value distribution s=1..12 all families k=2..8 (1,897 pts): odd sigma {v1:743, v2:41}, even sigma {v0:1083, v2:30}; the value-2 'defects' occur only at even k for odd sigma and odd k>=3 for even sigma (defects only when sigma+k is odd; same pattern in an extended census s<=14, k<=12). Exact column law depends on the below-row region, open. MACHINE (verify.js, deterministic, fail-closed): B0 empty-fiber 81 / X0 H-vs-Hraw 3,456 / B1 MASTER anchor 5,319 / B2 W all families incl single tokens 2,646 / B3 FAR-FIELD 9,756 (s=1..12 all fams, k,c=1..6) / B4 column head 507 (s=1..14 all fams) / B5 weak column 1,897 / B6 STEP-REWRITE 4,278 steps holes 0 mismatches 0 (option sets rebuilt from IH claims ONLY: full mex reconstruction 3,036 steps incl all region-(d) points; weak-C 552 steps using only the column inequality; region-(e) 690 steps with the C-child never looked up and membership 0-in-S / 1-in-S cross-checked against the engine's own option sets) / B8 rows-above-sum 10,360 / B7 TAMPER 8 variants all detected (1,792 / 2,544 / 294 / 213 / 560 / 795 / 1,106 / 138). audit.json byte-identical across runs (sha256 01555458...). INDEPENDENT Python xcheck.py (raw recursion, separate code path, independent claim re-implementation): X1 empty 49 / X2 FF 1,536 / X3 column head 194 / X4 weak col 384 / X5 W 686 / X6 MASTER 5,319 / X7 step-rewrite 1,122 steps 0 holes 0 mismatches / X8 rows-above-sum 2,238, ALL PASS. 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3540
    note: MASTER/W と同一の位置帰納骨格で上方領域を追加。(c)(d)(e) は新規。K3540 の次課題「ρ=s での W の偶奇構造」に完全解答 (奇数s=1・偶数s=全族でちょうど2)。W の単一トークン拡張も本キットで機械確認
  - type: related
    target: K3539
    note: 対角法則の上方延長。row-(s+1) の「破綻」は MASTER→FAR-FIELD 遷移として説明済み
  - type: related
    target: K3544
    note: ROW-T4 の高域義務 (行 t-4=σ-4) は本定理ではカバーされない (below-row 領域)。ただし未決定領域が {π>=σ+1, ρ<=σ-1} に精密化されたため、ROW-T4 全称証明の残り枠が確定
  - type: related
    target: K3513
    note: ZSTAR 帯構造 (行 s-1 以下) は below-row 未決定領域に属する。上方行 (ρ>=σ+1) の崩壊は族構造に依存しない
artifacts:
  - path: research/experiments/beyond-sum-quadrant-1215z-20261227/verify.js
    role: verifier
    note: 主検証器 (B0-B8・TAMPER 8種・fail-closed・決定的)。STEP-REWRITE 4,278ステップ hole 0 mismatch 0
  - path: research/experiments/beyond-sum-quadrant-1215z-20261227/xcheck.py
    role: verifier
    note: 独立Python生再帰 (claim関数の独立再実装込み・X1-X8全PASS)
  - path: research/experiments/beyond-sum-quadrant-1215z-20261227/report.md
    role: proof
    note: 正本記録 (5領域の手証明全文・系・列値データ・電池・限界)
  - path: research/experiments/beyond-sum-quadrant-1215z-20261227/output/audit.json
    role: data
    note: 主検証器実測値正本 (2回実行 byte-identical・sha256 01555458...)
  - path: research/experiments/beyond-sum-quadrant-1215z-20261227/output/xcheck.txt
    role: data
    note: 独立検証結果正本
  - path: research/experiments/beyond-sum-quadrant-1215z-20261227/MANIFEST-sha256
    role: data
    note: 全成果物のsha256正本
---

# BEYOND-SUM QUADRANT THEOREM (和超え上方領域の完全決定)

## 定理

kappa=1 残差ゲーム H(π;X;ρ)、X 空でない族、σ=sum(X)。点 (π,ρ) を σ 相対で
5 領域に分けると、(a)-(d) の値が全称的に完全決定され、(e) は弱形式が決定される:

| 領域 | 条件 | 値 |
|---|---|---|
| (a) | π <= min(ρ,σ) | 2(π%2) [MASTER, K3540] |
| (b) | π = ρ+1 <= σ | 1 [W, K3540・単一トークンへ拡張] |
| (c) | π >= σ+1 かつ ρ >= σ+1 | 1 (σ奇) / 0 (σ偶) |
| (d) | π = σ+1, ρ = σ | 1 (σ奇) / 2 (σ偶) |
| (e) | π >= σ+2, ρ = σ | ≠0 (σ奇) / ≠1 (σ偶) |

## 証明の骨格

位置 π に関する単一帰納 (族・行は IH 内で全称量化。K3540 MASTER と同一骨格)。
全ての子 (A/B/C) は位置 π-1 にいる。(c) の A/B子 は子和 σ-1 の (c) 点で
偶奇値を共有し、C子 は k=1 で MASTER、k>=2・c>=2 で同族の (c) 点、
k>=2・c=1 で列点 (d)/(e) (弱主張のみ使用) に落ちる。(d) の C子 は W 点。(e) の
C子 だけが未決定領域 (行 σ-1) に落ちるが、主張は A/B子 のメンバーシップ
(0∈S / 1∈S) のみで完結し C子 の値を一切使わない — これが帰納が閉じる要点。

## 系

1. **ROWS-ABOVE-SUM COLLAPSE**: 全ての行 ρ>=σ+1 が完全決定
   (π<=σ: 2(π%2)、π>=σ+1: σ偶奇定数)。族の内部構造は σ の偶奇にのみ現れる。
2. 行 ρ=σ は π<=σ+1 まで完全決定、π>=σ+2 は値域制限のみ。
3. K3540 の open課題に完全解答: H(s+1;X;s) = 1 (s奇) / 2 (s偶・全族)。
   奇数 s では W は ρ>=s の全行で成立。
4. K3540 P5 の row-(s+1) 対角位置での破綻は MASTER→FAR-FIELD 遷移。
5. **和超え問題の未決定領域が {π>=σ+1, ρ<=σ-1} に精密化**。ここが
   K3511-K3533 プログラム (窓・帯) と ROW-T4 高域義務の領域そのもの。

## 列値データ (主張ではない)

行 ρ=σ・π=σ+k (k>=2) の値分布 (s=1..12 全族・k=2..8・1,897点):
σ奇 {v1:743, v2:41}、σ偶 {v0:1083, v2:30}。値2の欠陥は σ+k が奇のときのみ
(σ奇では偶数 k、σ偶では奇数 k>=3)。正確な列法則は below-row 領域に依存し open。

## 検証

verify.js (決定的・fail-closed): B0 81 / X0 3,456 / B1 5,319 / B2 2,646 /
B3 9,756 / B4 507 / B5 1,897 / B6 step-rewrite 4,278ステップ hole 0 mismatch 0
(完全再構成 3,036 + 弱C 552 + (e) 参照なし 690) / B8 10,360 / TAMPER 8種全検知。
audit 2回実行 byte-identical (sha256 01555458...)。
xcheck.py (独立Python): X1-X8 全PASS (step-rewrite 1,122ステップ込み)。

## 限界・次課題

- below-row 領域 {π>=σ+1, ρ<=σ-1} が残る唯一の開放構造。次標的は d=1 スライス
  H(σ+k;X;σ-1) (列 (e) の正確な値法則に直結)。
- K3540 item 本文への追記で W の単一トークン拡張を明示するとよい。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行。
