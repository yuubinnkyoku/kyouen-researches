---
id: K3449
title: "J-PARITY-NEC（全称・K3447 K-2ADIC + K3448 K-DIV-H の初等系: h 奇 ⟹ j 奇 かつ jh ≡ 3 (mod 4)・j 偶 ⟹ h 偶。j=1 で FAMA-NEC を回復）+ J-COVERAGE（j ∈ {1..8}・h ∈ {2..200} の族被覆走査: witness 391 個・うち名簿完全一致 196 個・h ∈ {121..200} の新 witness 195 個・J-FAM-REDUCE の名簿スライス完全再現による独立検証）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- divisor-function
- parity
- search-procedure
- j-family-parametrization
aliases:
- J-PARITY-NEC (proved, universal corollary): combining K-DIV-H (k = jh+1, K3448) with K-2ADIC (K3447: h odd ⟹ k ≡ 0 mod 4, h even ⟹ k ≡ 1 mod 4) gives: h odd forces k = jh+1 ≡ 0 (mod 4), i.e. j odd AND j·h ≡ 3 (mod 4) — equivalently exactly {j ≡ 1, h ≡ 3} or {j ≡ 3, h ≡ 1} (mod 4); j even forces h even (j even with h odd gives k even but jh+1 ≡ 1 or 2 mod 4, violating K-2ADIC). j=1 recovers FAMA-NEC (h ≡ 3 mod 4) as the special case. Machine-checked: 0 violations on all 1831 published witnesses (distribution: h-odd j≡1: 452, h-odd j≡3: 432, h-even j≡0: 517, h-even j≡2: 430) and 0 violations on the 391 J-COVERAGE witnesses.
- J-COVERAGE (finite computation, j ∈ {1..8}, h ∈ {2..200}): complete divisor-split enumeration of the J-FAM-REDUCE equation (jt+jh+1)(jb+jh+1) = (jh+1)((jh+1)²+(jh)²) per (h,j), full published ladder including verifyTB class size 3. Results per j (covered bands / witnesses / in-roster h ≤ 120 / new at h ∈ {121..200}): j=1: 27/84/51/33; j=2: 20/48/19/29; j=3: 32/68/34/34; j=4: 60/87/41/46; j=5: 16/23/12/11; j=6: 13/22/11/11; j=7: 18/23/13/10; j=8: 27/36/15/21. Total 213 (h,j) bands, 391 witnesses. The j=1 row is an exact regression of FAMA-COVERAGE (84 witnesses, 33 new, identical).
- J-CROSS (independent validation): every h ≤ 120 witness found by the family scan matches the published complete roster on (h,t,b,k) with 0 mismatches and 0 missing; the per-j in-roster counts 51/19/34/41/12/11/13/15 coincide exactly with the roster's j-distribution (klinear-1831.json). Since the family divisor equation re-derives the witnesses by a completely different route than the mscan (which scans m), this is a strong independent verification of K-DIV-H + J-FAM-REDUCE + the published roster. The 195 new witnesses at h ∈ {121..200} extend the witnessed range of KERNEL-DMIN-EQ to h = 200 (largest: j=4, h=200, k=801, (t,b) = (223,151389)); existence only, NO completeness claim for h ∈ {121..200} (j > 8 and h > 200 unscanned).
relations:
- type: depends_on
  target: K3448
  note: K-DIV-H（k = jh+1）と J-FAM-REDUCE（除数方程式）が本項の全前提。本項は K3448 の未解決 2（Family A 以外の j ≥ 2 の族の帯構造・FAMA-COVERAGE の j ≥ 2 版）に j ≤ 8 の初回答を与え、未解決 1 の (h,j) 平面の初期地図を供給
- type: depends_on
  target: K3447
  note: K-2ADIC が J-PARITY-NEC の半分（h 奇 ⟹ k ≡ 0 mod 4）を供給。FAMA-COVERAGE（j=1）が回帰基準
- type: related
  target: K3432
  note: 名簿 1831 witness（h ∈ {4..120}）が相互検証の基準。j ≤ 8 スライス 196 個の完全一致は ROSTER-EXACT の独立確認
artifacts:
- path: research/experiments/kfam-1113z-20261226/README.md
  note: 定理 10（J-PARITY-NEC + J-COVERAGE）の証明・被覆表・再現手順
- path: research/experiments/kfam-1113z-20261226/scripts/jfam.js
  note: j-族被覆走査（除数分裂 + 全フィルタ + verifyTB）と parity モード（1831 witness への J-PARITY-NEC 検査）
- path: research/experiments/kfam-1113z-20261226/scripts/jcross.js
  note: 族走査 witness と published 名簿の (h,t,b,k) 完全一致検査
- path: research/experiments/kfam-1113z-20261226/outputs/jparity-1831.json
  note: 1831 witness・違反 0・j mod 4 × h 奇偶分布
- path: research/experiments/kfam-1113z-20261226/outputs/jfam-j1-2-200.json
  note: j=1 被覆（FAMA-COVERAGE と同一結果の回帰）他 j=2..8 同名ファイル
- path: research/experiments/kfam-1113z-20261226/outputs/jcross-1831.json
  note: 名簿完全一致・不一致 0・新 195 個の集計
scope: J-PARITY-NEC は全称（初等・前提は K3447 K-2ADIC + K3448 K-DIV-H + 原始性フィルタ。witness 定義に常に含まれるため全 witness に適用可）。J-COVERAGE・J-CROSS は有限計算（j ≤ 8・h ≤ 200）で全称主張ではない。195 新 witness は存在のみを保証し h ∈ {121..200} の witness 完全性は主張しない（j > 8 の族・h > 200・(h,j) 平面の一般被覆理論は OPEN）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（J-PARITY-NEC は K-2ADIC との合同論証 2 行）+ 1831 witness 全件で NEC 違反 0 + 族走査 391 witness で NEC 違反 0 + 名簿 (h,t,b,k) 完全一致（不一致 0・欠落 0）+ j 別計数が名簿 j 分布と完全一致（J-FAM-REDUCE 経由の独立再現）+ j=1 が FAMA-COVERAGE と同一出力の回帰 + 決定性（乱数不使用）
---

## J-PARITY-NEC の証明（全称・初等）

K-DIV-H（K3448）により k = jh+1。K-2ADIC（K3447）:

- h 奇 ⟹ k ≡ 0 (mod 4)（k は偶）。k = jh+1 ≡ 0 (mod 4) ⟹ jh ≡ 3 (mod 4)。
  jh が mod 4 で 3 ⟹ j・h とも奇。よって **h 奇 ⟹ j 奇 かつ
  {j ≡ 1, h ≡ 3} or {j ≡ 3, h ≡ 1} (mod 4)**。
- h 偶 ⟹ k ≡ 1 (mod 4)（k は奇）⟹ jh+1 奇 ⟹ jh 偶: j 偶なら h 偶は
  自動（h 偶）、j 奇なら h 偶で jh ≡ 2 (mod 4) ⟹ k ≡ 3 (mod 4) ✗ —
  つまり h 偶のときは j 偶のみ（j 奇なら K-2ADIC 違反）。

j=1 とすれば h ≡ 3 (mod 4) = FAMA-NEC。

## 検証

- NEC: 1831 witness 全件違反 0（分布 h-odd j≡1: 452・h-odd j≡3: 432・
  h-even j≡0: 517・h-even j≡2: 430）+ 族走査 391 witness 違反 0。
- J-COVERAGE: 213 (h,j) 帯・391 witness（j=1 は FAMA-COVERAGE の
  完全回帰・84 個同一）。
- J-CROSS: h ≤ 120 の 196 witness が名簿と (h,t,b,k) 完全一致・
  不一致 0・j 別計数 51/19/34/41/12/11/13/15 が klinear の j 分布と
  完全一致 — mscan とは独立の経路（族除数方程式）からの名簿スライス
  の完全再現で、K-DIV-H + J-FAM-REDUCE + ROSTER-EXACT の三重確認。
- 新 witness 195 個（h ∈ {121..200}）で witness 範囲は h=200 まで拡大
  （最大: j=4・h=200・k=801・(t,b)=(223,151389)）。

## 未解決（次課題）

1. (h,j) 平面の一般被覆理論（どの (h,j) が witness を持つかの特徴付け）。
   j ≤ 8・h ≤ 200 の表は初期地図。j=4 が 60 帯と最密。（K3452 で進展: J-PARITY-DUAL が j の偶奇を h の偶奇で完全決定（1 行証明）し、h ∈ {4..200}・全 j の完全センサスで (h mod 4, j mod 4) の支持が 6 セルに限定されることを確認。j ≤ 64 は全 j が実現済み・最密は j=12 の 35 帯。）（K3462 で進展: PHASE-2ADIC が (h mod 4, j mod 4) の禁止 10 セルに除数レベルの障害段階（O1 パリティ空内部・O2 A1-odd 偶強制・O3 パリティ付値矛盾）を完全特定し、J-PARITY-DUAL と J-PARITY-NEC の必要性を機構説明。）
2. j > 8・h > 200 の走査の系統的延長と被覆密度の漸近則。
3. （K3451 で解決）h ∈ {121..200} の witness 完全性は全 j を尽くす mscan 延長で確定（2822 witness・j ≤ 8 スライス 195 が本 item の J-COVERAGE 新 witness と双方向完全一致）。
4. （K3451 で解決）新 witness 195 個は mscan（出版済み ksolve.js v2・独立経路）での完全走査により (h,t,b,k) 双方向完全一致で再検証済み。11×11 への接続の有無の記録は残課題。
