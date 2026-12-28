---
id: K3641
title: 純ストック族 (all-ones) の閉形式 — 定理 AO (H(k+d, (1^k), z) の全称記述)
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [all-ones closed form, Theorem AO, pure stock family, anti-diagonal 2-locus, overstocked regime G]
relations:
- type: related
  target: K3640
  note: 主域の値 2 は反対角 d+z = k+1 (z 偶 ≥ 2) のみで T2-ALL/PBS と整合。z=0,1 の値は常に {0,1} であり {2} 不在則 (K3642) の純ストックケースを証明する
- type: related
  target: K3634
  note: 在庫なし極限 (k=0, 値 0) に対し、本項は主域 (d ≥ 1) と過剰在庫域 (d ≤ 0, 値は n=k+d のみで決まる) を含む族の全域閉形式を与える
- type: related
  target: K3642
  note: NO-ALL2 予想の純ストック特殊ケース (X = (1^k)) を無条件で証明する (一般 X への拡張ではない)
- type: used-by
  target: K3658
  note: 定理 GU (K3658) の M = 1 帰結 T_{(1^k)}(w) = 1⊕σ (w<2) / 2 (w=2) / σ (w>2)、スパイク w* = 2・d* = s−1 は本項の閉形式からの直接導出 (C 対角線と反対角の交点 w=2 が AO 系 2 の値 2 の所在と一致)
artifacts:
- path: research/experiments/allones-closedform-1430z-20261228/PROOF-AO.md
  role: proof
  note: 定理 AO の証明 (再帰導出・補題 O/A・有限ケース検証・被覆・組み立て)
- path: research/experiments/allones-closedform-1430z-20261228/aocheck.py
  role: verifier
  note: 検証スイート (CHECK A/A2/B/C/D)。proof kernel は閉形式どうしの mex 恒等式の特徴量全被覆検証
- path: research/experiments/allones-closedform-1430z-20261228/output/output_aocheck.txt
  role: output
  note: 全チェック PASS の実行記録 (48,300 セル恒等式 0 不一致・31,460 セル DP 一致・被覆 0 missing・tamper 検出)
date: 2026-12-28
---

## 命題 (定理 AO)

残差ゲーム H(R, X, z) (engine pin 447f639d) の純ストック族 X = (1^k) について、
k ≥ 1, k+d ≥ 1, z ≥ 0 の**すべての**セル (k, d, z) := H(k+d, (1^k), z) が閉形式で与えられる。

**主域 d ≥ 1**:

- z = 0: (k mod 2) XOR [ d ≡ k+1 (mod 4) ∧ d ≤ k−3 ]
- z 奇数: (k mod 2) XOR [ d ≡ k+3−z (mod 4) ∧ d ≤ k−1−z ]
- z 偶数 ≥ 2: d = k−z+1 なら 2、他は (k mod 2) XOR [ d ≡ k+1+z (mod 4) ∧ d ≤ k−3−z ]

**過剰在庫域 d ≤ 0** (n = k+d。値は k ≥ n について n のみで決まる — 補題 O):

- n 偶数: z ≡ n−1 (mod 4) ∧ z ≤ n−1 なら 1、他は 0
- n 奇数: z 奇数 ∨ z ≥ n なら 2、他は (z 偶数 ∧ z ≤ n−1): z ≡ n−1 (mod 4) で 1、z ≡ n+1 (mod 4) で 0

## 根拠

- 証明: research/experiments/allones-closedform-1430z-20261228/PROOF-AO.md。
  純ストック族の子は純ストックまたは空なので族は自己完結な2項 mex 再帰を満たす (補題 R)。
  閉形式がこの再帰を満たすことを、特徴量還元 (補題 A: 恒等式は
  (zclass, k mod 4, u mod 4, u の閾値位置, k=1?, d=1?) のみの関数、u = d−k+z、
  閾値 T = {−5,−3,−1,1,2,3}) により有限ケース解析に帰着し、
  48,300 セル (828 特徴量・被覆確認 0 missing) で全検証した (proof kernel)。
  R に関する下降帰納法で一意な H と閉形式が全域一致する。
- 独立確認: 同 DP (engine と同一 raw recursion) と 31,460 セル直接一致、
  ランダム 4,000 セル (k ≤ 90, d ∈ [1−k,160], z ≤ 40) 一致、tamper 検出確認。

## 系

1. **{2} 不在・NO-ALL2 の純ストックケース**: O((1^k), d) = {g_d((1^{k−1}))} (単一要素) で
   z=1 の値は常に {0,1}。よって O ≠ {2} かつ f_d((1^k)) ∈ {0,1} が無条件で成立。
2. **値 2 の位置**: 主域では z 偶数 ≥ 2 かつ反対角 d = k−z+1 のみ (R = 2k−z+1 は奇数)。
   T2-ALL (K3640) と整合し、2 の所在を族内で正確に特定する。
3. **族内有界性**: 値 ≤ 2 (BND の族内確認)。

## 限界

- 主張は X = (1^k) に限る。一般 X への拡張はしない (NO-ALL2 の一般ケースは K3642 のまま)。
- check.py / build.py は PC 到達不可のため未実行 (前例踏襲)。
- 11×11 には関与しない。verdicts は不消費。WIN/LOSS 判定は chain-owner 専権。
