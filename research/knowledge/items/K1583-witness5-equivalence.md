---
id: K1583
title: "定理 C(iv)・witness-5 ⟺ tw5 の両方向全称化: 5 ∤ k なら 5 は決して witness にならない (pin 付きなら F 全要素の 5 成分は Sylow 内 = 平方、pin なしなら部分群 H = {h ≡ 1 (mod M/5^a₅)} と h₀ (5 成分 −r₀^{−1}) で r₀h₀ ∈ F かつ r₀h₀ ≡ −1 (mod 5^a₅) を構成 — 5 ≡ 1 (mod 4) ゆえ −1 は平方)。K1581 の残した空白「witness-5 ∧ 5 ∤ k」を解決し、飢餓死の witness 集合 = {2: tw2} ∪ {3: tw3} ∪ {5: tw5} が集合として厳密に等しいことを確定。k=4..190 両側 47,693 実現パターン (5∤k∧5|M は 20,910、死 38,846 は forcing 含む) で構成的検証・全称照合とも違反 0"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w103, witness5-equivalence, theorem-c-fourth-case]
relations:
  - type: extends
    target: K1581
    note: "定理 C(iii) の空白「witness-5 ∧ 5 ∤ k」を定理 C(iv) として解決。C(i)+(iii)+(iv) で witness-5 ⟺ tw5 が両方向全称に確定し、定理 C が完成。"
  - type: extends
    target: K1578
    note: "命題 W (tw5 ⟹ witness-5) の逆が全称で成立。飢餓死の witness 集合が tw 規準と厳密に一致することの裏付けの最後のピース。"
  - type: depends_on
    target: K1576
    note: "QR-fiber 規準・on-coset/円筒/pin (j_p, ε_p) の枠組みをそのまま使用。"
artifacts:
  - path: research/experiments/w103-witness5-theorem-c-iv-20261203/proof.md
    role: proof
    note: "§1 補題 (5∤k ⟹ σ=−1 の 5 円筒なし)・§2 定理 C(iv) (pin 付き/pin なしの全称証明、forcing 非依存)・§3 系 (witness-5 ⟺ tw5)・§4 系 (飢餓死 witness 集合の厳密な特徴付け)・§5 機械検証設計・§6 限界。"
  - path: research/experiments/w103-witness5-theorem-c-iv-20261203/w103.js
    role: verifier
    note: "wit5 モード: C(iv) の構成的検証 (pin 付きは F 全要素 ≡ 1 mod 5、pin なしは h₀ を CRT 構成し r₀h₀ ∈ F ∧ ≡ −1 mod 5^a₅ を確認)・全死 (forcing 含む) で witness-5 ⟺ tw5・飢餓死で witness 集合 == tw 集合。コアは w102.js から不改変複製。"
  - path: research/experiments/w103-witness5-theorem-c-iv-20261203/outputs/w103_wit5_k4_100.txt
    role: data
    note: "k=4..100 両側: 実現 17,183・死 13,826 (forcing 7,454・飢餓 6,372)・C(iv) 適用 7,424 (pin 3,940 / pin なし 3,484) 全 OK・witness-5⟺tw5 13,826 OK・witness 集合一致 6,372 OK。w102 公表値と完全一致。"
  - path: research/experiments/w103-witness5-theorem-c-iv-20261203/outputs/w103_wit5_k101_130.txt
    role: data
    note: "k=101..130 両側: 実現 8,658・C(iv) 適用 4,022 全 OK・witness-5⟺tw5 7,040 OK・witness 集合一致 3,254 OK。"
  - path: research/experiments/w103-witness5-theorem-c-iv-20261203/outputs/w103_wit5_k131_160.txt
    role: data
    note: "k=131..160 両側: 実現 9,876・C(iv) 適用 3,576 全 OK・witness-5⟺tw5 8,064 OK・witness 集合一致 3,596 OK。w102 out-of-sample 公表値と完全一致。"
  - path: research/experiments/w103-witness5-theorem-c-iv-20261203/outputs/w103_wit5_k161_175.txt
    role: data
    note: "k=161..175 両側 (新規 out-of-sample): 実現 5,400・C(iv) 適用 2,744 全 OK・witness-5⟺tw5 4,368 OK・witness 集合一致 1,918 OK。"
  - path: research/experiments/w103-witness5-theorem-c-iv-20261203/outputs/w103_wit5_k176_190.txt
    role: data
    note: "k=176..190 両側 (新規 out-of-sample): 実現 6,576・C(iv) 適用 3,144 全 OK・witness-5⟺tw5 5,548 OK・witness 集合一致 2,144 OK。"
scope: "f=1 パターン (NPGL/GSPLIT 両側) の f=2 死における witness 素数 5 の帰属。定理は全称、機械検証は k=4..190。"
evidence: "(1) **補題**: 5 ∤ k なら σ=−1 の 5 円筒は存在しない (B 型座標は d | k を要求)。よって 5 | m の on 座標は全て σ=+1 で pin at 5 なら ε₅=+1。(2) **定理 C(iv) (証明)**: pin 付きなら C ⊆ {r ≡ 1 (mod 5^{j₅})} で F 全要素の 5 成分は奇数位数 Sylow 内 = 平方。pin なしなら H={h ≡ 1 (mod M/5^{a₅})} は pin 核 K_C の部分群で r₀H ⊆ C、h₀ (5 成分 −r₀^{−1}) を選ぶと 5∤m の円筒は h₀ ≡ 1 (mod m) で素通り、5|m の円筒は σ=+1 で {r ≡ 1 (mod 5)} を排除するが r₀h₀ ≡ −1 (mod 5) は入らない。よって r₀h₀ ∈ F かつ 5 成分は平方 (5 ≡ 1 (mod 4))。証明は F ≠ ∅ のみを使い forcing 非依存。(3) **系**: witness-5 ⟺ tw5 (⟸ は命題 W、⟹ は C(iii)+C(iv))、飢餓死の witness 集合 = tw 集合 (K1581 L″ + C(i)(iii)(iv) + 命題 R/W)。(4) 機械検証 k=4..190 両側 47,693 実現パターン: C(iv) 構成的検証 20,910/20,910・witness-5⟺tw5 38,846/38,846 (forcing 21,562 含む)・witness 集合一致 17,284/17,284、違反 0。k=4..160 の総数は w102 公表値と完全一致。"
---

## 定理

以下、NPGL/GSPLIT 両側・K1576/K1581 の規約 (M = L/2L、F = 繊維、pin・j_p・ε_p、tw5 = 5 ∈ sD ∧ 5 | k ∧ A₅∧B₅/ε^s₅∧ε^n₅ off)。

1. **補題 (σ=−1 の 5 円筒の不在)**: 5 ∤ k なら、5 | m なる σ=−1 の座標は存在しない。
2. **定理 C(iv)**: 5 ∤ k ∧ 5 | M ∧ P 実現なら、F(P) は 5 成分が平方の要素を持つ。特に 5 は witness にならない。pin at 5 なら F 全要素の 5 成分は平方 (Sylow 論法)、pin なしなら r₀h₀ ∈ F かつ r₀h₀ ≡ −1 (mod 5^{a₅}) を構成 (部分群 H と CRT)。証明は forcing 非依存。
3. **系 (witness-5 の完全な特徴付け)**: 任意の死 (forcing 含む) で witness-5 ⟺ tw5。K1581 定理 C の完成。
4. **系 (飢餓死 witness 集合の厳密な特徴付け)**: 非 forcing 死の witness 集合 = {2 if tw2} ∪ {3 if tw3} ∪ {5 if tw5} (集合として等しい)。飢餓死の witness はパターンの自明な座標条件から完全に決まる。

## 根拠

実験 research/experiments/w103-witness5-theorem-c-iv-20261203/ (proof.md 全称証明・w103.js 検証器・outputs k=4..190 両側 5 分割)。
定理は全称証明つき。機械検証は独立の有限確認: k=4..160 は w102 公表値と完全一致 (回帰)、k=161..190 は新規 out-of-sample。C(iv) の構成的検証は証明で使った h₀ を実際に作り、r₀h₀ が繊維に入り 5 成分が −1 (平方) であることを 20,910 個全てで確認。

## 限界・次の課題

- 機械検証は有限 (k ≤ 190)。定理自体は全称。
- f ≥ 3 での witness-5 に相当する問いは f=3 では消滅 (cubes(5) = 全単位、5 は衝突素数でない) — K1584 を参照。
- 11×11 (k=121) への接続: f=2 崩壊数の判定高速化を通じた間接寄与にとどまる (全時点 UNKNOWN・verdict 不消費)。
