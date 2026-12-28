---
id: K3670
title: "J=7 スライスのストック安定化と安定領域 all-AB-2 完全分類 (条件付き定理 J7S + 固定点計算・626 コア有限検証)"
kind: proposition
status: computed
topics: [grundy, residual-games]
aliases: [J7 stability, stock-inflation stability, z-star, stable form, fixed-point calculus, all-AB-2 stable classification, family cores, sterile criterion, J=7 slice]
relations:
- type: depends_on
  target: K3660
  note: 補題 INV (J = z−d+n の着手不変性) により J=7 ラインの全 A/B/C 子は J=7 に留まり、1 次元再帰 (補題 REC) が成立
- type: extends
  target: K3642
  note: o2census の J スライス整理の次課題「J=7 スライスの法則化」に着手。z=0 証人 7 構成の sporadic 性の構造的説明 (系1) と z=1 既知 8 族の説明 (系2) を与える
- type: related
  target: K3667
  note: J3C は J=3 スライス (C 対角線) の all-AB-2 を GU の上に無条件で完全分類。本項目は J=7 スライスの対応物だが、基礎の安定性が未証明のため条件付き定理 + 有限検証にとどまる
- type: related
  target: K3658
  note: GU は J=3 で 3 ゾーン形を全称証明。J=7 では固定点が 2 候選になり得る (74/626 コア) ため同じ手法では全称化できず、選択原理が open
- type: related
  target: K3641
  note: 純ストックの安定スパイク z*(()) = 4 は AO 閉形式と整合 (V6 で k=13,14 を検証)
artifacts:
- path: research/experiments/j7-stability-1650z-20261228/PROOF-J7STAB.md
  role: proof
  note: §1 補題 REC (全称・自明) + §4 定理 J7S (安定性仮定の下で 3 行の条件付き証明) + §2/§3/§5 有限検証の設計と結果 + §7 open 問題 (選択原理・安定性予想)
- path: research/experiments/j7-stability-1650z-20261228/verify_j7stab.py
  role: verifier
  note: fail-closed。V1 安定性 (626 コア・k=13,14・2-locus 一致 + フルフォーム) + V2 固定点整合 (engine z* ∈ 候補、候補 ⊆ {None, cmin±1}、一意 552 / 2 候補 74) + V3 不妊基準双方向 + V4 分類⟺センサス (52=52 対称差 0) + V5 k₀ ≤ 5 (s ≤ 16) + V6 純ストック基底 + TAMPER 8/8 検出。ALL PASS TOTAL BAD=0
- path: research/experiments/j7-stability-1650z-20261228/engine.py
  role: code
  note: pin 447f639d (j3-allab2 キットと同一 blob)
- path: research/experiments/j7-stability-1650z-20261228/output/output_verify_j7stab.txt
  role: output
  note: ALL CHECKS PASSED の実行記録
- path: research/experiments/j7-stability-1650z-20261228/output/data_families_twofold.txt
  role: output
  note: 52 族リスト・74 2 候選リスト・不妊 233 コア (機械生成データ)
- path: research/experiments/j7-stability-1650z-20261228/ext24.py
  role: verifier
  note: s ≤ 24 拡張検査 (1,574 コア)。V1-V4 + 対角族法則・z* プラトーの出力。TOTAL BAD=0
- path: research/experiments/j7-stability-1650z-20261228/output/output_ext_s24.txt
  role: output
  note: s ≤ 24 拡張の実行記録 (families=98 census=98 symdiff=0)
- path: research/experiments/j7-stability-1650z-20261228/MANIFEST-sha256
  role: manifest
  note: 7 エントリ
date: 2026-12-28
---

## 主結果

残差ゲーム H(R,X,z) の J=7 スライス (d = n+z−7、J = z−d+n = 7) で、
コア C (パート ≥ 2) とストック数 k の族 X = (C, 1^k) の J=7 ライン
U_C(k)[z] = H(s+n+z−7, X, z) を調べた。

**(1) 安定性現象 (有限計算、s(C) ≤ 20 の 626 コア)**: 各 C で
k ≥ k₀(C) においてラインは**安定形**
U(z) = 1⊕σ (z < z*(C)) / 2 (z = z*(C)) / σ (z > z*(C))
(σ = (s(C)+k) mod 2) または**不妊形** (定数 σ) に収束し、z*(C) は k に
非依存。k = 13, 14 で 626/626 コアが一致。s ≤ 16 では k₀(C) ≤ 5
(分布 0:60, 1:25, 2:49, 3:62, 4:29, 5:5)。純ストックは z* = 4。

**(2) 固定点計算 (有限検証)**: 子の安定形から親ラインを決める 1 次元
再帰 (補題 REC、全称・自明) の中で、B 子 (同じ C の k−1 ストック) の
スパイクが親のスパイク p と一致するという自己言及の固定点を取る。
整合候補集合は常に {None, cmin−1, cmin+1} の部分集合
(cmin = A 子コアの z* 最小値、不妊子は除外) で、engine の z*(C) は
常に整合 (626/626)。552 コアで一意、**74 コアで 2 候補**
{z*−2, z*} / {z*, z*+2} (選択はブートストラップ動力が決める。open)。
**不妊判定基準** (双方向 0 反例): C 不妊 ⟺ 全 A 子コアが不妊または
z* = 0。

**(3) 定理 J7S (条件付き・証明あり)**: 安定性 (k ≥ k₀(C) で自分と
全子が安定形) を仮定すると、(C,1^k)@z が all-AB-2 ⟺
**C の全 A 子コアの z* が等しい値 c で、z*(C) = c+1、かつ z = c**。
証明は安定形のスパイクが唯一の値 2 であることのみを使う 3 行
(PROOF §4)。

**(4) 52 族リストと交叉検証**: s ≤ 20 で 52 族コアを計算し、直接
all-AB-2 センサス (k=13 かつ 14、z ≤ 8) と完全一致 (52=52、対称差 0)。
公刊 z=1 族 8 個をすべて含み、z=2..5 の新族 ((4,3)@z=2、(4,4)@z=3、
(5,4)@z=4、(5,5)@z=5、(9,9)@z=5、(10,10)@z=5、(6,6,6,2)@z=5 など)
を予測・確認。

**(5) s ≤ 24 拡張 (同日 17:05Z 追加検査、ext24.py)**: 1,574 コアで
V1 安定性 bad=0、V2 固定点 bad=0 (一意 1,452 / 2 候補 122)、
V3 不妊基準双方向 0 反例、V4 分類⟺センサス (z ≤ 10) 98=98 対称差 0。
s=21..24 の新族 46 個を含む計 98 族。z ≤ 8 窓での唯一の対称差
((6,6,6,6)@z=9) はセンサス窓の範囲外であり、k=15..20 で hit 確認
(分類の予測どおり)。

**(6) 対角族法則と z* プラトー (観察、s ≤ 24)**:
- **対角族**: (a,a,1^k)@z=5 (a=5..12 すべてで族)、
  (a,a,a,1^k)@z=a−2 (a=5..8)、(a^4,1^k)@z=4a−15 (a=4..6)。
  (4,4,4,4)@z=1 は公刊 z=1 族、(5,5,5,5)@z=5・(6,6,6,6)@z=9 は新族。
- **z* プラトー**: z*((a,a)) = 6 (a=5..12)、z*((a+1,a)) = 5
  (a=4..11)、z*((a,a,a)) = a−1 (a=5..8)、z*((a^4)) = 4a−14 (a=4..6)。
  いずれも有限観察であり一般 a への全称主張ではない (次の課題)。

**系 1**: z=0 の安定族は存在しない (52 族の最小 z = 1)。
K3642 の z=0 O={2} 証人 7 構成 (s=23..32) は構造的に sporadic。
**系 2**: z=1 センサス族 (5,), (4,2), (3,3), (6,2,2,2), (4,4,4,2),
(7,3,3,3), (4,4,4,4), (6,4,4,2,2,2) がすべて族リストに現れ、
(7,3,3,3,1^j) (j ≥ 4) の族性を説明。

## 2 候選 74 コアの engine 選択 (選択原理 open のデータ)

完全リストは output/data_families_twofold.txt (機械生成・129 行)。
先頭 12: (2,) 3 [3,5] / (3,) 2 [2,4] / (4,) 1 [1,3] / (2,2) 2 [2,4] /
(5,) 2 [0,2] / (3,2) 1 [1,3] / (6,) 1 [1,3] / (4,2) 2 [0,2] /
(3,3) 2 [0,2] / (2,2,2) 1 [1,3] / (7,) 0 [0,2] / (5,2) 3 [1,3]。
engine の選択は cmin−1 と cmin+1 の両方を取る ((4,) は 1 = cmin−1、
(5,) は 2 = cmin+1) ため、単純な符号則では決まらない。

## エピステミック状態

- 補題 REC は全称・証明済み (自明)。定理 J7S は安定性仮定の下の
  条件付き証明。安定性現象・固定点計算・不妊基準・52 族一致は
  s(C) ≤ 20 / k ≤ 14 / z ≤ 30 の**有限計算**が根拠 (status: computed)。
- 安定性の全称化 (任意 C で k₀(C) ≤ 5) は未証明の予想。J=3 (GU) と
  違い、J=7 では 2 候選固定点のためブートストラップ選択原理の解明が
  必要 (PROOF §7)。
- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
  (PC 到達不可・scheduled task)。

## 次の課題

- 選択原理: 74 コア (s ≤ 20) / 122 コア (s ≤ 24) の固定点選択を履歴
  (有限 k の B 子ライン) から決める法則の定式化と証明。
  単純な二重スパイク仮説 (pre-stable ラインの 2-locus が両固定点)
  は反例あり ((4,) は k₀−1 で prefix 値のみがずれ、(7,) は不妊形を
  経由) — pre-stable ラインの分類が必要。
- 対角族法則・z* プラトーの一般 a への全称化 ((a,a) の z=5 族の
  無限性など)。
- 安定性予想の全称化、または s > 24 での反例探索。
