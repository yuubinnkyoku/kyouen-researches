---
id: K1581
title: "f=2 パターン死の構造 III: 定理 LDC (局所回避規準・証明つき: 非 forcing 実現パターンの死 ⟺ キラー円筒 ∨ 5 衝突。キラー円筒 = off 円筒が modulus の全素数で厳密ブロック、厳密ブロック条件は補題 B で素ごとに完全特徴付け) — これにより予想 D (死 ⟺ forcing ∨ A₃/ε^s₃ off ∨ 2-part off ∨ A₅∧B₅ off・両方向全称)・予想 L (素局所性)・予想 L″ (飢餓 witness ⊆ {2,3,5}) を解決。補題 K1 (B 型キラーは実現パターンに存在しない)・K2 (A 型キラー ⟹ tw3 ∨ tw2)・K3 (5 衝突 ⟹ tw5)。定理 C: witness-2 ⟹ 2-part off・witness-5 ⟹ A₅ off ∧ (5|k ⟹ B₅ off) を全称化。f=2 崩壊数は平方列挙なしのパターン条件判定に帰着。k=4..160 両側 35,717 実現パターン (非 forcing 20,009) で LDC と QR ground truth 完全一致"
kind: theorem
status: proved
topics: [pgl2-psl2-combinatorics, verification, combinatorial-patterns, number-theory]
aliases: [w102, local-dodge-criterion, theorem-d-death-characterization, prime-locality-theorem]
relations:
  - type: depends_on
    target: K1576
    note: "QR-fiber 規準 (定理 Q) の枠組みで死 (繊維が QR(M) と交わらないパターン) を定義し、補題 U で u = s^{-1}r 座標の円筒回避問題に変換する。"
  - type: extends
    target: K1578
    note: "定理 A の構成要素 s と補題 T の Q_K 被覆を局所化 (補題 U・B・C) し、予想 D・L″ を全称証明・解決。命題 W の逆帰属経験則を定理 C に昇格。"
  - type: extends
    target: K1577
    note: "予想 L (素局所性) を定理 L として解決。"
artifacts:
  - path: research/experiments/w102-local-dodge-criterion-20261203/proof.md
    role: proof
    note: "§1 補題 U (u 座標同値)・§2 補題 B (厳密ブロックの特徴付け)・§3 補題 C (標準局所選択)・§4 定理 LDC・§5 定理 D (補題 K1・K2・K3)・§6 定理 L・L″・§7 定理 C・§9 限界 (witness-5 ∧ 5∤k・d 次元版・11×11 接続)。"
  - path: research/experiments/w102-local-dodge-criterion-20261203/w102.js
    role: verifier
    note: "ldc モード: LDC 判定 (pinState・strictlyBlocked・キラー/5 衝突) と QR 列挙 ground truth の照合・D 違反・キラー構造 (2-slack/3 無 pin/v₂ 矛盾)・B 型キラー 0・逆帰属の全数検証。コア機構は w101.js から不改変複製。"
  - path: research/experiments/w102-local-dodge-criterion-20261203/outputs/w102_ldc_4_100.txt
    role: data
    note: "k=4..100 両側: 実現 17,183 (非 forcing 9,729)・LDC 一致 9,729/9,729・死 13,826 (forcing 7,454・飢餓 6,372)・飢餓 witness 2:4092・3:3324・5:974 — w101 公表値と完全一致。"
  - path: research/experiments/w102-local-dodge-criterion-20261203/outputs/w102_ldc_101_130.txt
    role: data
    note: "k=101..130 両側: 実現 8,658 (非 forcing 4,872)・LDC 一致 4,872/4,872・死 7,040 — w101 out-of-sample 公表値と完全一致。"
  - path: research/experiments/w102-local-dodge-criterion-20261203/outputs/w102_ldc_131_160.txt
    role: data
    note: "k=131..160 両側 (新規 out-of-sample): 実現 9,876 (非 forcing 5,408)・LDC 一致 5,408/5,408・死 8,064 (forcing 4,468・飢餓 3,596)・D 違反 0・飢餓 witness 5:676・3:1728・2:2336。"
scope: "f=1 パターン (NPGL/GSPLIT 両側) の f=2 死 (繊維が QR(M) と交わらない) の構造。定理は全称、機械検証は k=4..160。"
evidence: "(1) **定理 LDC (証明)**: 非 forcing 実現パターンは死ぬ ⟺ キラー円筒 (modulus の全素数で厳密ブロック) か 5 衝突 (5 無 pin で v₅(m)=1 の両符号円筒が 5 以外の全素数で厳密ブロック)。補題 U で F∩QR ≠ ∅ ⟺ 全円筒回避 u ∈ Q_K、補題 B で厳密ブロック = (奇素数 pin 付き: σ=ε_p ∧ v_p(m) ≤ j_p)/(無 pin: p=3 ∧ σ=+1 ∧ v₃(m)=1)/(p=2: σ=+1 ∧ v₂(m) ≤ J ∨ σ=−1 ∧ v₂(m)=1)、補題 C の標準局所選択を CRT で結合。(2) **定理 D (証明)**: 死 ⟺ forcing ∨ tw3 ∨ tw2 ∨ tw5。⟸ は命題 R+W (K1578)。⟹ は補題 K1 (B 型キラーは r ≡ −1 (mod m) を強制し B_m on と矛盾)・K2 (A 型キラーの不一致は 2 成分のみ: j₂ < v₂(m) ≤ 3 で 2-part off、または 3 無 pin で tw3)・K3 (5 衝突 ⟹ A₅∧B₅ off)。(3) **定理 L・L″**: 死は必ず witness 素数を持ち、飢餓 witness は {2,3,5}。(4) **定理 C**: witness-2 ⟹ 2-part off・witness-5 ⟹ A₅ off ∧ (5|k ⟹ B₅ off)。(5) 機械検証 k=4..160 両側 35,717 実現パターン (非 forcing 20,009): LDC 完全一致・D 違反 0・B 型キラー 0・v₂ 矛盾 0・逆帰属違反 0。"
---

## 定理

以下、NPGL/GSPLIT 両側・M = L / 2L・QR(M) = (Z/M)* の平方元・C(P) = on-coset・F(P) = 繊維・s = 定理 A の構成要素。

1. **補題 U (u 座標同値)**: 非 forcing 実現パターンについて F ∩ QR ≠ ∅ ⟺ 全 off 円筒を回避する u ∈ Q_K が存在する (円筒 (m, σ) の回避: u ≢ s^{−1}σ (mod m))。Q_K = QR(M) ∩ {u ≡ 1 (mod p^{j_p}) ∀p}。
2. **補題 B (厳密ブロックの特徴付け)**: 円筒 c が素数 p で厳密ブロック (全ての u ∈ U_p が標的 τ_c ≡ s^{−1}σ (mod p^{v_p(m)}) と一致) するのは (a) p 奇数・pin 付き: σ = ε_p ∧ v_p(m) ≤ j_p、(b) p 奇数・無 pin: p = 3 ∧ σ = +1 ∧ v₃(m) = 1、(c) p = 2: (σ = +1 ∧ v₂(m) ≤ J) ∨ (σ = −1 ∧ v₂(m) = 1)。J = max(j₂, ρ(a₂))、ρ(a) = min(a, 3)。
3. **補題 C (標準局所選択)**: 各素数に 1 つの標準選択 (pin 付き: 1 + p^{j_p}、無 pin 3: 4、無 pin p ≥ 7: QR(p) 外の t ≠ 1, −1、p = 2: 1 + 2^J) で p で非ブロックの円筒をすべて回避できる。唯一の例外は無 pin の 5 (QR(5) = {1, 4} の 2 択で、各選択が v₅(m) = 1 の一方符号を外す)。
4. **定理 LDC (局所回避規準)**: 非 forcing 実現パターンの死 ⟺ キラー円筒 ∨ 5 衝突。QR 列挙なしで死が判定できる。
5. **定理 D (死の特徴付け・両方向全称)**: 実現パターンの死 ⟺ forcing ∨ A₃/ε^s₃ off ∨ 2-part off ∨ (5 ∈ sD ∧ 5 | k ∧ A₅∧B₅/ε^s₅∧ε^n₅ off)。**f=2 崩壊数は平方列挙なしのパターン条件判定に帰着** (K1578 で予言された帰着の実現)。
6. **定理 L (素局所性)**: 死んだパターンは必ず witness 素数 (繊維全類が p 部分で非平方) を持つ。K1577 予想 L の解決。
7. **定理 L″**: 飢餓死 (非 forcing 死) の witness 素数 ⊆ {2, 3, 5}。K1578 予想 L″ の解決。
8. **定理 C (逆帰属の全称化)**: witness-2 ⟹ 2-part off・witness-5 ⟹ A₅/ε^s₅ off ∧ (5 | k ⟹ B₅/ε^n₅ off)。5 ∤ k での witness-5 は未解決 (k ≤ 160 で発生 0)。

## 根拠

実験 research/experiments/w102-local-dodge-criterion-20261203/ (proof.md 全証明・w102.js 検証器・outputs k=4..160 両側)。
定理は全称証明つき (proof.md §1-§7)。機械検証は独立した有限確認で、k=4..130 は w101 公表値と完全一致 (回帰検証)、k=131..160 は新規 out-of-sample。

## 限界・次の課題

- witness-5 ∧ 5 ∤ k (定理 C (iii) の空白): **K1583 (定理 C(iv)) で解決** — 5 ∤ k なら 5 は witness にならないことが全称証明され、witness-5 ⟺ tw5 が両方向全称で確定。飢餓死の witness 集合 = {2: tw2} ∪ {3: tw3} ∪ {5: tw5} (集合として厳密に等しい) も K1583 で確定。
- LDC の d 次元版・r 人対戦版への移植 (証明は on/off 円筒構造のみを使用するため自然)。
- f ≥ 3 への帰着の一般化: **f=3 は K1584 (定理 D₃) で完全に特徴付け** (死 ⟺ 3-slack キラー ∨ 7|k ∧ 7 unpinned、強制死なし、witness ⊆ {3,7})。**f=4 は K1586 (定理 D₄) で完全に特徴付け** (死 ⟺ flag₄ ∨ tw3 ∨ tw5′ (A₅ off 単独) ∨ tw2 (2-slack 深さ 4)、衝突素数なし、witness 飢餓 ⊆ {2,3,5}、単調性 dead₂ ⟹ dead₄)。一般 f の素数分類 (ブロック・衝突・−1 可解性) は K1587。
- 11×11 (k=121) への接続: f=2 崩壊数の高速化を通じた間接寄与。盤面探索そのものには直接効かない (全時点 UNKNOWN・verdict 不消費)。
