---
id: K3644
title: "定理 DS — 残差ゲームの d 方向安定化 (一様最適境界 s+z−2) とオプション集合の単一値化"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [Theorem DS, d-direction stabilization, stabilization bound s+z-2, singleton option set, transient value 2, z-independent limit]
relations:
- type: related
  target: K3641
  note: 定理 AO の末尾定数 (k mod 2) とスパイク窓 d ≤ k−3 は DS の特殊ケース。DS は一般 X で末尾値の理由 (自己強化パリティ帰納) を与える
- type: related
  target: K3643
  note: 定理 ST の末尾定数 (m mod 2) と P(z) コーナー (d ≤ z−1) も DS の特殊ケース。両閉形式の対照 (mod-4 周期 vs mod-2 コーナー) は有限スパイク窓の内部構造の差
- type: related
  target: K3642
  note: 系 DS-NO2/DS-WIN: d ≥ max(1, s+z−2) では 2 ∉ O が全 z で無条件成立し、全 A/B子 2 構成は混合 X で d ≤ s+z−4、純ストックで d ≤ s+z−3 に閉じ込められる。z=0 NO-ALL2 の開放部 (混合 X・s ≥ 21) は z0marginal センサスで解決済み: s=23 に最初の O={2} 構成が現れ NO-ALL2 は反例 (K3642 訂正3)。7 構成はすべて窓 d ≤ s−4 内で DS-WIN と整合
- type: related
  target: K3640
  note: EV 法則 (偶 R で S が 0 と 1 を両方含まない) と対をなす大域法則: 安定域ではオプション集合が単一値 {1 XOR (s mod 2)} に崩壊する
- type: extended-by
  target: K3646
  note: 備考の未解決だった「z ≥ 3 での最適一様境界」は K3646 (定理 DST・3レンジ則) で解決: max(1, s−2, z)。DS 境界 max(1, s+z−2) は z ≤ 2 で最適のまま
artifacts:
- path: research/experiments/dstab-thm-1640z-20261228/PROOF-DS.md
  role: proof
  note: 整礎帰納法による全称証明 (A/B子は s−1 で反転パリティ、C子は 1 XOR で同パリティ反転、境界 d=1 の有限直接表を含む)
- path: research/experiments/dstab-thm-1640z-20261228/dscheck.py
  role: verifier
  note: 検証カーネル V1..V7 (定理値 30,466 セル・オプション単一値化・タイトネス証人・Dtrue センサス・独立反復 DP・tamper・境界表)
- path: research/experiments/dstab-thm-1640z-20261228/output/output_dscheck.txt
  role: output
  note: ALL CHECKS PASS の実行記録
- path: research/experiments/z1census-noall2-1710z-20261228/output/output_z1census.txt
  role: output
  note: 系 DS-WIN の窓検査 (C5: z=1..4 で 184 構成 0 違反) を含む。K3642 強形 z=1 反例の記録でもある
- path: research/experiments/z0marginal-noall2-1435z-20261228/output/output_z0marginal.txt
  role: output
  note: z=0 行でも DS-WIN 窓の遵守を確認 (7 構成すべて d ≤ 4 ≤ s−4)。z=0 O={2} 構成の最初の記録 (K3642 訂正3)
date: 2026-12-28
---

## 定理 DS (d 方向安定化・一様タイト境界)

任意の正整数有限多重集合 X (s = s(X))、任意の z ≥ 0、任意の整数
d ≥ max(1, s+z−2) に対して:

**H(s+d, X, z) = s(X) mod 2.**

しかも (X, z) ≠ ((), 0) ではオプション集合は単一値
**O(s+d, X, z) = {1 XOR (s mod 2)}** に一致する (例外セルは
((), 0) の O = ∅ と ((1), 2, d=1) の O = {0,3} の 2 種のみ、
いずれも値は s mod 2 を満たす)。

### 証明の骨格 (PROOF-DS.md 参照・完全証明)

(s, z) の辞書式順序による整礎帰納:

- **A子** (Y, z): s(Y) = s−1、残差は d 不変 → 帰納法より値 (s−1) mod 2 = 1 XOR (s mod 2)。
- **B子** (X∖{1}, z+1): s−1、残差 d 不変 → 同様に 1 XOR (s mod 2)。
- **C子** (X, z−1): 残差 d−1、値 s mod 2 → オプション値 1 XOR (s mod 2)。
- したがって O = {1 XOR (s mod 2)} (単一値) で mex が s mod 2 になる。
  境界 d = 1 (s+z ≤ 3) は有限直接表で処理 (唯一の非単一値セル ((1),2,1))。

**自己強化パリティ**が本質: すべての手が「s を 1 減らしてパリティ反転」
(A/B) または「同じ s で 1 XOR を明示的に付与」(C) のどちらかであり、
両者ともオプション値を 1 XOR (s mod 2) に揃える。安定化の機構そのものが
パリティである。

### 系

- **DS-Z (z 独立極限)**: 各固定 (X, z) で d ↦ H(s+d, X, z) は真に定数化し、
  その値は s mod 2 で z に依存しない。K3641 (all-ones) と K3643 (単一トークン)
  の末尾定数はこの特殊ケース。
- **DS-NO2 (値 2 の遷移性)**: d ≥ max(1, s+z−2) では 2 ∉ O が全 z で無条件。
  {2} 構造 (K3642) の全内容は有限窓 1 ≤ d < s+z−2 に閉じ込められる。
- **DS-TIGHT (z ≤ 2 で最適)**: 境界 max(1, s+z−2) は z ∈ {0,1,2} で改良不能。
  all-ones 族 X = (1^k), k ≥ z+2 は d = k+z−3 にスパイクを持ち
  Dtrue = k+z−2 = s+z−2 を正確に達成する (K3641 による、V3 で 22 証人セル直接検証)。
  z ≥ 3 での最適一様境界は K3646 (定理 DST・3レンジ則) で解決:
  **max(1, s−2, z)** (z=3 では all-ones が Dtrue = k−3 = s−3 で
  一様境界 s−2 に対し余白 1、中間レンジは単一トークンが Dtrue = z を
  達成)。

### 系 DS-WIN (全 A/B子 2 構成の窓の鋭敏化・証明付き)

行 z ≥ 0・偶 R で (s+d, X, z) のすべての A/B子の値が 2 になる構成は:

- **X に 2 以上のトークンを含む (A子が存在)**: d ≤ s(X)+z−4。
- **X = (1^k) 純ストック (B子のみ)**: d ≤ s(X)+z−3。

**証明**: 各 A/B子 Y は残差 d・s(Y) = s−1・行 z' ∈ {z, z+1} に位置する。
定理 DS により d ≥ max(1, s(Y)+z'−2) なら子の値は s(Y) mod 2 ∈ {0,1} で 2 に
矛盾する。よって値 2 には d < max(1, s−1+z'−2) が必要。A子 (z' = z):
d ≤ s+z−4 (s+z ≤ 4 ならそもそも構成が存在しないので vacuous)。B子 (z' = z+1):
d ≤ s+z−3。A子が存在すれば A子の境界が効く。∎

**タイト性**: z=1 純ストック族 (1^k) @ d = k−2 = s+z−3 が B子境界を正確に達成
(AO により証明済み無限族・z1census)、z=2 単一トークン (3) @ d=1 = s+z−4 が
A子境界を正確に達成 (ST-2)。

**z=0 NO-ALL2 への帰結**: z=0 では純ストックは AO で完全証明済みなので、
残る未解決は混合 X・d ≤ s−4 のみ。o2census (s ≤ 20, d ≤ 16) は d ≤ s−4 ≤ 16 を
全域被覆しているため、z=0 NO-ALL2 は s ≤ 20 で完全検証済み、s ≥ 21 が開放
だった。(この開放部分は z0marginal センサス (1435z) で解決された: s=23 に
最初の反例が現れ、NO-ALL2 は z=0 でも偽。7 構成はすべてこの窓の内部
d ≤ 4 ≤ s−4 にあり DS-WIN の境界は遵守されている。K3642 訂正3。)

### 検証 (dscheck.py, ALL CHECKS PASS)

V1 定理値 30,466 セル (s ≤ 10 全 431 多重集合・z ≤ 5・d ≤ 44) 0 不一致 /
V2 オプション単一値化 (例外 45 セル = 文書化済み 2 種のみ) /
V3 タイトネス証人 22/22 / V4 Dtrue ≤ max(1, s+z−2) 556 ペア 0 違反
(z=0..3 で最大 Dtrue = 8/9/10/8) / V5 独立反復 DP 2,000 サンプル一致 /
V6 tamper 検出 (C 手の 1 XOR 削除と境界 s+z−3 へのシフト) /
V7 証明の有限境界表 0 不一致。

### 備考

- 全 X・全 z・全 d ≥ 境界 の完全全称命題で、証明は人的記述 (PROOF-DS.md)、
  機械検証は転写エラーの安全網。
- 残る開放問題: 一般 X の有限スパイク窓 1 ≤ d < s+z−2 の内部構造の記述
  (all-ones は mod-4 周期スパイク、単一トークンは P(z) コーナー、
  一般 X は未記述)、z=1 全 A/B子 2 構成の完全特徴付け。
  (z=0 NO-ALL2 の混合 X・s ≥ 21 部分は z0marginal センサスで解決済み:
  反例あり、K3642 訂正3。z ≥ 3 での最適一様境界は K3646 で解決済み。)
- check.py / build.py は PC 到達不可のため未実行 (本日の高速レーン
  出版物と同一の注意)。
