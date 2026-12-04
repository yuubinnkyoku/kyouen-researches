---
id: K1619
title: "素数 f の死の構造の全称場合分け (定理 PF・補題 PFC): **補題 PFC (全称・初等証明)** — 奇素数 f は flag なし・ブロック ∅・衝突 {3} ∪ {2f+1 (素数のとき)}・slack {f} 深さ 2・2-slack なし。**定理 PF (k ≤ 57)**: 素数 f ≥ 11 では LDC_f の死亡原因が (2f+1)-衝突のみに構造的に還元され **dead_f = [2f+1 素数 ∧ 2f+1 ≤ 57]·C(2f+1) — 発火する素数 f は f=11 (84 = C(23)) と f=23 (36 = C(47)) のみ**。**素数 f ≥ 29 は 2f+1 ≥ 59 > 57 により dead_f = 0 — f の値によらず永久全生存**。f=37/41/43/47/53 (f-series 未踏域・すべて予想どおり dead=0・41 の 83 と 53 の 107 は CFG に衝突素数として登録して不発火を機械確認) を新規検証し**素数 f の機械検証は 12 f で完了** (11,13,17,19,23,29,31,37,41,43,47,53 — k ≤ 57 の対象素数の全て)。エピステミック状態: PFC は全称・初等・則1 (C(3)=0)・定理 CI・B型実現則は全称証明済み、**(ii)(iii) の全称部分は LDC_f の妥当性に条件付き (各 f 機械検証 0 違反・全称証明は K1581 未達 — 明示的開示)**"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w121, prime-f-universal-case-split, theorem-pf, lemma-pfc]
relations:
  - type: extends
    target: K1618
    note: "w120 §8 の素数 f 場合分け (7/7・f=11..31) を全称化: 補題 PFC (初等証明) + 則1 + 定理 CI + B型実現則 + サイズ計算 (f² > 114 ⟺ f ≥ 11・2f+1 > 57 ⟺ f ≥ 29) の合成として再構成し、f=37..53 の 5 f で out-of-range 検証 (予想は実行前に文書化された機械導出・5/5 一致)。"
  - type: depends_on
    target: K1617
    note: "定理 CI (C(p) の f 非依存性・全称証明) が定理 PF (ii) の計数部分を供給: dead_f = C(2f+1)。則1 は C(3) = 0 として CI に統一済み (slack-depth 版 K1617)。B型実現則 p²|k (K1594) は素数 f では f² | k ≥ 121 > 57 で B型不存在に使用。"
  - type: extends
    target: K1587
    note: "一般 f 素数分類の素数 f 特殊形を初等証明で確定 (PFC): ブロック (p−1)|f → p−1 ∈ {1,f} → 奇素数なし・衝突 (p−1)/gcd(f,p−1)=2 → gcd ∈ {1,f} → p ∈ {3, 2f+1}・slack p|f 非ブロック → p = f。K1587 の機械導出と完全一致。"
  - type: related
    target: K1581
    note: "定理 PF の (ii)(iii) の全称部分は LDC_f (dead ⟺ flag ∨ killer ∨ collision) の妥当性に条件付き — LDC は各 f で機械検証 (6,917 パターン・0 違反・構成的生存含む) だが全称証明は K1581 の未達課題。定理 PF はこのギャップを明示的に分離した (PFC は無条件で全称)。"
artifacts:
  - path: research/experiments/w121-prime-f-universal-case-split-20261203/proof.md
    role: proof
    note: "§1 主張とエピステミック状態の明示 (全称部分は LDC に条件付き)・§2 補題 PFC の初等証明 (ブロック ∅・衝突 {3, 2f+1}・slack {f} 深さ 2)・§3 定理 PF (ii)(iii) の導出 (8 ステップ・A型 slack は e=2 で f²|m > 114 不存在・e=1 は j<1 不能)・§4 機械検証表 (5 f・全違反 0・構成的生存 6,917 OK)・§5 意義・§6 限界 (k ≥ 58 では 2f+1 ≤ 2k_max の境界が動く・LDC 全称証明未達・f=3,5,7 は slack 円筒実現可能で対象外)。"
  - path: research/experiments/w121-prime-f-universal-case-split-20261203/w121.js
    role: verifier
  - path: research/log/2026-12-03-w121-prime-f-universal-case-split.md
    role: log
scope: "素数 f (k ≤ 57) の死の構造の理論的完結: 補題 PFC (全称・初等) と定理 PF (発火は f=11/f=23 のみ・素数 f ≥ 29 は永久全生存)。ただし (ii)(iii) の全称部分は LDC_f の妥当性に条件付き (12 素数で機械検証済み・全称証明は K1581 未達)。k ≥ 58 (境界 2f+1 ≤ 2k_max の移動)・合成 f の一般理論 (f-collapse プロファイル同値類) は未実施。"
evidence: "(1) **補題 PFC (初等証明・全称)**: 奇素数 f でブロック ∅ ((p−1)|f → p−1 ∈ {1,f} → p=2 は奇素数でない・p=f+1 は偶数≥4)・衝突 {3} ∪ {2f+1 (素数のとき)} (gcd(f,p−1) ∈ {1,f})・slack {f} 深さ v_f(f)+1 = 2・flag/2-slack なし (奇数 f)。(2) **定理 PF 導出**: A型 slack は e=2 → f²|m ≥ 121 > 114 で corpus 不存在 (e=1 は j ≥ 1 ∧ j < 1 不能)・B型は f²|k ≥ 121 > 57 で不可能・3-衝突は C(3)=0 (則1)・(2f+1)-衝突は 2f+1 ≤ 57 のときのみ発火し計数は C(2f+1) (定理 CI) → dead_f = [2f+1 素数 ∧ ≤ 57]·C(2f+1)・f ≥ 29 では 2f+1 ≥ 59 > 57 で dead_f = 0。(3) **機械検証 (新規 5 f・w121.js = w120.js + CFG 5 件)**: f=37 (75 合成): dead₃₇ = 0・f=41 (83 素数 > 57): dead₄₁ = 0 (83:0)・f=43 (87 合成): dead₄₃ = 0・f=47 (95 合成): dead₄₇ = 0・f=53 (107 素数 > 57): dead₅₃ = 0 (107:0) — 5/5 予想一致 (予想は実行前に文書化)。全 5 f で LDC・refined 6,917 OK / 0・naive 0 FP・B_f 111,418 OK / 0 (11 回目)・構成的生存 6,917 OK / 0 fail・killer 0・衝突 0。(4) **既知 7 f の再確認**: f=11: dead₁₁ = 84 = C(23) (本 run d11 較正で再確認・23:84)・f=23: dead₂₃ = 36 = C(47) (w117)・f=13/17/19/29/31: 0 (w114/w115/w120)。(5) **回帰**: dead₄ (k=4..50) = 4,714 (11 個目の独立回帰)・d11 較正 84・23:84 (公表値一致)。素数 f の機械検証計 12 f (k ≤ 57 の対象素数の全て)。"
---

## 定理

**補題 PFC (全称・初等)**: f ≥ 3 が素数ならば
flag なし・ブロック素数 ∅・衝突素数 {3} ∪ {2f+1 (2f+1 が素数のとき)}・
slack 素数 {f} (深さ v_f(f)+1 = 2)・2-slack なし。

**定理 PF (k = 4..57)**:

- **(ii)** 素数 f ≥ 11: dead_f = [2f+1 が素数かつ 2f+1 ≤ 57]·C(2f+1)。
  発火する素数 f は **f=11 (dead₁₁ = 84 = C(23)) と
  f=23 (dead₂₃ = 36 = C(47)) のみ**。
- **(iii)** 素数 f ≥ 29: **dead_f = 0 (f の値によらず永久全生存)**。

- 素数 f の機械検証は 12 f で完了 (11, 13, 17, 19, 23, 29, 31,
  37, 41, 43, 47, 53)。f=3, 5, 7 は slack 円筒 f² ≤ 114 が
  実現可能なため対象外 (killer が存在)、f=2 は偶数。
- (ii)(iii) の全称部分は LDC_f の妥当性に条件付き
  (各 f 機械検証 0 違反・全称証明は K1581 未達)。
  PFC・則1・定理 CI・B型実現則は無条件で全称。

**回帰**: B_f 111,418 ペア (5 モード・11 回目)・
dead₄ (k=4..50) = 4,714 (11 つ目)・d11 較正 84・23:84。
