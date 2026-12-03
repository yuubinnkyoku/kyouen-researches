---
id: K1578
title: "f=2 パターン死の構造 II: 定理 A (forcing 二分法・証明つき: 実現パターンの on-coset が QR(M) を含まない ⟺ dead-forcing 座標を持つ・非 forcing なら CRT 構成 s ∈ C∩QR が存在) と命題 W (自明 witness 7 条件・証明つき: A₃/ε^s_3 off → witness 3、2-part off → witness 2、A₅∧B₅ off → witness 5・各条件単独で死なせる・witness-3 ⟺ A₃/ε^s_3 off は同値まで証明) と補題 T (starvation 死 ⟺ off 円筒が Q_K を被覆・各素数の標的は 2 値)。k=4..100 両側 13826 死は全て witnessed・選択衝突死 0 (予想 L を k≤36→k≤100 に拡大・K1580 で全称証明)・starvation witness ⊆ {2,3,5} (予想 L″・K1580 で解決)・死の特徴付け P死 ⟺ forcing ∨ A₃/ε^s_3 off ∨ 2-part off ∨ A₅∧B₅ off (⟸証明つき・⟹も K1580 で全称証明)"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w101, forcing-dichotomy, death-characterization, trivial-witnesses]
relations:
  - type: depends_on
    target: K1576
    note: "QR-fiber 規準 (定理 Q) の枠組みで死 (繊維が QR(M) と交わらない f=1 パターン) を定義し、定理 A・命題 W・補題 T でその構造を解析する。"
  - type: extends
    target: K1577
    note: "命題 R (dead-forcing 十分条件) を定理 A として完全判定に昇格し、予想 L (素局所性) の検証範囲を k=4..36 から k=4..100 に拡大、starvation 死の witness を命題 W の自明条件に完全帰属させた。"
  - type: supports
    target: K1577
    note: "k=4..100 両側 13826 死すべて witnessed・選択衝突死 0 件は予想 L を有限範囲で支持する (証明ではない)。"
  - type: related
    target: K1580
    note: "予想 D・L″ は K1580 (定理 LDC) により全称証明・解決。逆帰属の経験則 (witness-2 ⟹ 2-part off・witness-5 ⟹ A_5∧B_5 off) も定理 C に昇格。"
artifacts:
  - path: research/experiments/w101-death-structure-20261203/proof.md
    role: proof
    note: "§1 定理 A の証明 (⟸ 命題 R の C 制限・⟹ CRT 構成 s による構成的証明)・§2 命題 W 7 条件と witness-3 同値の証明・§3 補題 T (2値標的・Q_K 円筒被覆)・§4 経験則 (有限検証と証明の区別)・§5 予想 L″/D と証明戦略。"
  - path: research/experiments/w101-death-structure-20261203/outputs/w101_deathstruct_4_100.txt
    role: data
    note: "k=4..100 両側 194 k-side 行・実現パターン 17183: 定理 A 集合検証 17183/17183・構成的 s 9729/9729・死 13826 (forcing 7454・starvation 6372) 全 witnessed・選択衝突死 0・deep 0・逆帰属違反 0/0/0・alive 側特徴付け違反 0。starvation witness-prime 分布 2:4092・3:3324・5:974 (7 以上なし)。"
  - path: research/experiments/w101-death-structure-20261203/w101.js
    role: verifier
    note: "deathstruct モード: on-coset C(P) 構成・C∩QR 全列挙判定・定理 A の CRT 構成 s による構成的検証 (独立第2経路)・witness 帰属 (trivial/deep)・逆帰属・予想 L out-of-sample。コア機構は w100.js から不改変複製。"
  - path: research/experiments/w102-local-dodge-criterion-20261203/proof.md
    role: proof
    note: "定理 LDC・D・L・L″・C の全称証明 (K1580)。予想 D の ⟹ は補題 K1・K2・K3 で完了。"
  - path: research/experiments/w102-local-dodge-criterion-20261203/outputs/w102_ldc_4_100.txt
    role: data
    note: "k=4..100 両側の LDC 照合 (非 forcing 9,729 完全一致)。w102_ldc_101_130.txt (4,872 一致)・w102_ldc_131_160.txt (新規 out-of-sample 5,408 一致・D 違反 0) も同梱。"
---

## 命題

以下、NPGL/GSPLIT 両側・M = L / 2L・QR(M) = (Z/M)* の平方元・C(P) = on-coset・F(P) = 繊維。

1. **定理 A (forcing 二分法・全称・証明つき)**: 実現パターン P について
   **C(P) ∩ QR(M) = ∅ ⟺ P は dead-forcing 座標を持つ** (命題 R の条件: ns-on pin r ≡ −1 (mod m) で
   4 | m または p ≡ 3 (mod 4) 素因子)。
   証明: (⟸) 平方元の p-簡約は平方のまま、−1 は該当素数冪で非平方。(⟹) 非 forcing なら
   各素数の on-pin 要求 (ε_p, j_p) から CRT で s ∈ (Z/M)* を構成し s ∈ C(P) ∩ QR(M) を示す
   (ε_p = −1 は p ≡ 1 (mod 4) に限るので −1 ∈ QR(p^a) が合法)。
   命題 R を「死の十分条件」から「on-coset 平方排除の完全判定規則」へ昇格する。
   機械検証: 集合判定 17183/17183 (k=4..100)・構成的 s 9729/9729 (非 forcing 全例)。
2. **系 A1**: starvation 死 (非 forcing の死) は必ず C ∩ QR ≠ ∅ (off-condition が平方元を全て除外)。
   機械確認 6372/6372。
3. **命題 W (自明 witness・全称・証明つき)**: A_3/ε^s_3 off → witness 3 (F ⊆ 非平方類 mod 3)、
   2-part off (NPGL: A_4/A_8・GSPLIT: ε^s_2/ε^s_4) → witness 2 (F ⊆ r ≡ 3 (mod 4) または mod 8 非平方類)、
   A_5 ∧ B_5 off → witness 5 (F ⊆ {2,3} mod 5)。各条件は単独で P を死なせる。
   **witness-3 ⟺ A_3/ε^s_3 off は同値まで証明** (A_3 on なら F ⊆ 3 の平方類)。
4. **補題 T (2値標的・全称・証明つき)**: 非 forcing・実現パターンについて
   C ∩ QR = s·Q_K (Q_K = QR ∩ {u ≡ 1 (mod D)}、D = on-pin 素数冪の lcm) であり、
   **starvation 死 ⟺ off 円筒 {u ≡ s^{−1}σ (mod m)} が Q_K を被覆する**。
   各素数の標的は {s^{−1}, −s^{−1}} の 2 値。p ≥ 7 かつ pin なしでは p レベルの除外は
   平方類 (p−1)/2 個のうち高々 2 個しか削らない (L″ 証明戦略の出発点)。

## 有限検証 (k = 4..100 両側・完全列挙・証明と区別)

- 死 13826 (forcing 7454・starvation 6372)・全て witnessed・**選択衝突死 0** (予想 L を k ≤ 36 → k ≤ 100 に拡大)。
- starvation witness 素数 ⊆ {2, 3, 5} (2: 4092・3: 3324・5: 974) — **予想 L″ (K1580 で解決)**。
- deep starvation 死 (命題 W witness なし) = 0・逆帰属違反 0/0/0
  (witness-2 ⟹ 2-part off・witness-5 ⟹ A_5∧B_5 off は K1580 定理 C で全称証明・3 の逆は証明済み)。
- **死の特徴付け (予想 D・K1580 で解決)**: P 死 ⟺ forcing ∨ A_3/ε^s_3 off ∨ 2-part off ∨ (A_5∧B_5 off)。
  ⟸ は全称証明済み (命題 R + 命題 W)。⟹ も K1580 (定理 LDC・補題 K1-K3) で全称証明・解決。
  f=2 崩壊数は平方列挙なしのパターン条件判定に帰着した。
- w100 との相互検証: k=4..36 の per-k 内訳 66/66 行一致・witness 集合分布は K1577 公表値と完全一致。
- **out-of-sample 拡大 (k=101..130 両側・8658 パターン)**: 死 7040 (forcing 3786・starvation 3254) 全て
  witnessed・選択衝突死 0・deep 0・逆帰属違反 0・alive 側特徴付け違反 0・starvation witness ⊆ {2,3,5}。
  定理 A も 8658/8658・構成的 s 4872/4872。上記の有限検証はすべて k ≤ 130 で成立
  (実験 outputs/w101_deathstruct_101_110.txt・w101_deathstruct_111_130.txt)。
- **out-of-sample 拡大 (k=131..160 両側・w102/K1580)**: 実現 9,876 (非 forcing 5,408)・死 8,064
  (forcing 4,468・飢餓 3,596)・LDC 一致 5,408/5,408・D 違反 0・飢餓 witness ⊆ {2,3,5}
  (実験 w102-local-dodge-criterion-20261203/outputs/w102_ldc_131_160.txt)。

## 限界・次の課題

- 予想 L・L″・D は K1580 (w102 定理 LDC) で全称証明・解決された。選択衝突死の不存在も
  定理 LDC の (⟹) (標準局所選択の CRT 結合) が示す。
- 残る空白: witness-5 ∧ 5 ∤ k (K1580 定理 C (iii)・k ≤ 160 で発生 0)・LDC の d 次元版・r 人対戦版。
