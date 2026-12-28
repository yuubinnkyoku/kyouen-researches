---
id: K3635
title: 域外有界性 H <= 2 の検証と L-CU・L-NSA への帰着（verified claim）
kind: proposition
status: computed
topics: [grundy, residual-games]
aliases: [BND-OD, out-of-domain boundedness]
relations:
- type: depends_on
  target: K3634
  note: 域外安定値 s mod 2 (STAB) と安定層の単一値構造を帰着の基盤として使用する
- type: extends
  target: K3633
  note: K3633の域内有界性 H <= 2 (Theorem B) を域外まで拡張する
- type: related
  target: K3632
  note: 域外の値ヒストグラム観測 {0,1,2} の全称化候補
artifacts:
- path: research/experiments/ood-collapse-stab-1100z-20261228/PROOF.md
  role: proof
  note: BND-ODのL-CU・L-NSAへの完全帰着とLemma CB条件付き証明を含む
- path: research/experiments/ood-collapse-stab-1100z-20261228/audit_lemmas.py
  role: verifier
  note: 8,285偏差状態で L-CU/L-NSA/pattern 0違反の補題監査器
- path: research/experiments/ood-collapse-stab-1100z-20261228/audit_stab.py
  role: verifier
  note: T2有界性照合: s<=16 z<=12 d<=24 全平面で値のヒストグラム{0,1,2}のみ
- path: research/experiments/ood-collapse-stab-1100z-20261228/output/audit_lemmas_s16.txt
  role: data
  note: 補題監査出力
- path: research/experiments/ood-collapse-stab-1100z-20261228/output/devcalc_patterns.txt
  role: data
  note: 偏差状態の値分布・d=1の根の域内top line接続観察
---

# K3635 — 域外有界性 H <= 2: 検証と完全帰着（verified claim, 未証明）

**Lane:** 1100z fast lane, 2026-12-28. **Kit:**
`research/experiments/ood-collapse-stab-1100z-20261228/` (K3634
と同一kit). **Log:** `research/log/2026-12-28-ood-collapse.md`.
**Prior:** K3633 (域内有界性 H <= 2, Theorem B), K3634
(STAB/TSI-W/G). 本項は K3634 NEXT 1 の前半の現状を分離記録する。

## Result

**Claim (BND-OD, verified).** すべての X, z >= 0, R > s(X) に対して
H(R, X, z) <= 2。有限検証: s <= 16, z <= 12, d = R - s <= 24 の
全平面で値のヒストグラムは {0, 1, 2} のみ (0違反、
output/audit_stab_s16.txt の T2)。域内 (R <= s) の有界性は
K3633 Theorem B で既に定理。合わせて全平面 H <= 2 が
verified claim。

**帰着 (完了).** BND-OD は2つの補題に完全帰着した:

- **L-CU (child uniformity).** 偏差状態 (d >= 1) の値 v_d(X, z) に
  対して、A子・B子の値が (w, d-1) で一致する
  (v_{d-1}(A(X), z) = v_{d-1}(B(X), z+1))。8,285偏差状態で0違反。
- **L-NSA (no-same-as).** 偏差状態の値は自身のC鎖値に等しくない
  (v_d(X, z) ≠ v_{d-1}(X, z-1) のC鎖伝播値)。
  同じく0違反。

L-CU が成立すれば mex の引数集合が高々2値になり、L-NSA が
mex が2を超えないことを保証する (証明は PROOF.md Section 3)。
**残る未証明は L-CU の c=2 ケースと L-NSA の証明のみ。**
L-NSA は Lemma CB (K3634, スロット一致論法) と同型の
議論で部分的に閉じている。

**観察 (主張ではない).** d=1 の偏差根 v_1(X, z) は域内 top line
(f_s, h_{s-1}) の値と接続する (output/devcalc_patterns.txt):
偏差層の値は域内境界の値の延長として現れる。これは域内
top line の法則化 (K3633 NEXT 3) と L-CU の両方の動機になる。

## Claim status

verified claim (s<=16, z<=12, d<=24 全平面0違反) + 完全帰着。
定理ではない: L-CU (c=2) と L-NSA が未証明。11x11 空盤
UNKNOWN・verdicts 不消費・WIN/LOSS 判定は chain-owner 専権。
check.py / build.py 未実行 (PC到達不可・scheduled task)。

## NEXT

1. L-CU の c=2 ケースの証明 (c=0,1 は閉じ済み)。
2. L-NSA の証明 (Lemma CB のスロット一致論法の拡張)。
3. 両補題の証明により本項は K3634 と併合され定理に昇格する。
