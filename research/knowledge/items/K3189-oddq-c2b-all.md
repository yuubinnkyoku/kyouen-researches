---
id: K3189
title: "C2b-ALL: 全ペアタイプで C2b が proved（χ(det^a·det^{ρa}) = +1 (crossed) / chN (parallel)。Cn–Cn・混合・C0–C0・不動行の 4 ケース場合分け、混合では χ(A) が両分枝でキャンセル）+ 補題 χ(η) = −1（η = N_{K/q}(g2)、χ(η) = g2^{(q²−1)/2} = χ_K(g2) = −1）——K3187 残課題 §10-2 閉鎖、K3181 RHO-TRANSFER の C2b 要件閉鎖"
kind: proposition
status: proved (C2b-ALL は C2-EXIST フレーム（F1/F2 census 仮定）+ sqrt 規約の前提で PAR-CHAR と同じ地位; χ(η) = −1 補題は無条件 proved) + computed (census 全 27 ペア + 不動行で 0 失敗、混合 9 ペア符号法則 9/9、χ(η) = −1 の数値確認 q=5..23)
topics: oddq, cprime, quadratic-character, anchor, involution, chart, invariant
aliases: [C2b-ALL, CHI-ETA, MIXED-SIGN]
relations:
  - type: proves
    target: K3187
    note: "残課題 §10-2（混合ペアの C2b 符号法則 χ(A_{C0})·χ(s_{Cn})）を閉鎖。観測されていた単一符号法則そのものを証明するのではなく、s = ±A の両分枝で χ(A_{C0}) がキャンセルすることにより、全ペアタイプ（Cn–Cn・混合・C0–C0・不動行）で C2b が従うことを示す。§10 の残りは κ₁ 単独の値公式（§10-4）のみ"
  - type: depends_on
    target: K3187
    note: "D-FORM（det = −4sC² (C≠0) / 4A³ (C=0)）、S-CHI（C2b ⟺ χ(det^a·det^{ρa}) の値）、KAP-PROD（ρ-不動行で κ₁κ₂ = η^{-1}）、FIXED-CHAR（不動行は crossed）を前提として使用"
  - type: depends_on
    target: K3188
    note: "S-SIGN（s はペア定数、proved）、PAR-CHAR（σ = id ⟺ ペア内ちょうど1つの C0+ 行、proved in framework）、S2-MASTER の系（C=0 行では BC = 0 ゆえ s² = A²、proved）を前提として使用"
  - type: related
    target: K3181
    note: "RHO-TRANSFER の C2b 要件 χ(κ₁κ₂) = −1 が S-CHI との合成で全行 proved になった。RHO-TRANSFER の未証明要素は κ₁ 単独の値公式（K3187 §10-4）とチャート rank-1 恒等式（1100z §8-4）のみに縮小"
artifacts:
  - path: research/experiments/oddq-c2b-1308z-20261224/notes/notes-1308z-addendum.md
    role: proof
    note: "証明ノート: §1 観測（混合 9 ペアの符号法則と χ(A) 相関）、§2 定理 C2b-ALL の 4 ケース場合分け証明（D-FORM + S-SIGN + PAR-CHAR + s² = A²）、χ(η) = −1 補題の証明、§3 帰結、§4 検証、§5 エピステミック区分表"
  - path: research/experiments/oddq-c2b-1308z-20261224/scripts/check_c2b_all.py
    role: verifier
    note: "census 全 27 ペア + 不動行で χ(det^a·det^{ρa}) = 予測値（crossed/parallel）、S-SIGN、C=0 行の s = ±A、sig のペア定数性を検証。0 失敗"
  - path: research/experiments/oddq-c2b-1308z-20261224/scripts/check_mixed_sign.py
    role: verifier
    note: "混合 9 ペアの符号法則 χ(A_{C0})·χ(s_{Cn}) と生データ（§1 の観測の出発点）"
  - path: research/experiments/oddq-c2b-1308z-20261224/outputs/check_c2b_all.log
    role: log
    note: "全ペア検証の実行ログ（27 ペア、0 失敗）"
  - path: research/experiments/oddq-c2b-1308z-20261224/outputs/check_mixed_sign.log
    role: log
    note: "混合ペア符号法則の実行ログ（9/9 OK）"
date: 2026-12-24
---

# C2b-ALL: 全ペアタイプでの C2b の証明と χ(η) = −1

## 定理 C2b-ALL（proved, C2-EXIST フレーム + sqrt 規約の前提で）

任意の ρ-ペア {a, ρa}（ρ-不動行を含む）に対し

  **χ(det^a · det^{ρa}) = +1（crossed）/ chN（parallel）**

したがって S-CHI（K3187, proved）により **C2b: χ(κ₁κ₂) = −1 が全行で
成立する**。

証明（ペアタイプの場合分け）。使うのは D-FORM（K3187:
det = −4sC² (C≠0) / 4A³ (C=0)）、S-SIGN（K3188: s はペア定数）、
PAR-CHAR（K3188: parallel ⟺ ペア内ちょうど1つの C0+ 行 = C=0 かつ
s = +A）、C=0 行での s² = A²（S2-MASTER の系、BC = 0）:

1. **Cn–Cn**: χ(det·det) = chN²·χ(s²) = +1（S-SIGN）。PAR-CHAR により
   Cn–Cn は必ず crossed → 要求 +1。
2. **混合**（a を C=0 側）: χ(det^a·det^b) = χ(A_a)·chN·χ(s_b)。
   s_b = s_a = ±A_a なので、s = +A（C0+、parallel）なら
   chN·χ(A_a)² = chN、s = −A（crossed）なら chN²·χ(A_a)² = +1。
   **χ(A_a) は両分枝でキャンセルする**——A の文字値は不問。
3. **C0–C0**: χ(det^a·det^b) = χ(A_a)χ(A_b) = χ(ε_aε_b)
   （s = ε_aA_a = ε_bA_b、χ(s²) = +1）。PAR-CHAR: parallel ⟺ ε_a = −ε_b
   → chN、同タイプ（crossed）→ +1。
4. **不動行**: χ(det²) = +1、不動行は crossed（FIXED-CHAR）。

## 補題 CHI-ETA（proved, 無条件）

**χ(η) = −1**（η はフレーム定数、GF(q) の非平方）。
証明: フレーム構成で η = N_{K/q}(g2) = g2^{q+1}（g2 は K* の生成元）、
ゆえに χ(η) = η^{(q−1)/2} = g2^{(q²−1)/2} = χ_K(g2) = −1
（K* の生成元は K 非平方。g2 = ω^{q²+1} とおくと
χ_K(g2) = ω^{(q²+1)(q²−1)/2} = ω^{(q⁴−1)/2} = −1）。
数値確認: q = 5..23 の 7 素数すべてで χ(η) = −1。

KAP-PROD（ρ-不動行で κ₁κ₂ = η^{-1}）と合わせ、不動行の
χ(κ₁κ₂) = χ(η^{-1}) = −1 が C2b と整合する。

## 帰結

- **K3187 §10-2 閉鎖**。§10 の残課題は κ₁ 単独の値公式（§10-4）のみ。
- **K3181 RHO-TRANSFER の C2b 要件（χ(κ₁κ₂) = −1）が全行で proved**
  （S-CHI との合成）。RHO-TRANSFER の未証明要素は κ₁ 単独の値公式と
  チャート rank-1 恒等式（1100z §8-4）のみ。
- census で観測された「crossed 混合ペアでは常に χ(A_{C0}) = −1、
  parallel では +1」という相関は sqrt 規約の分枝選択（parallel ⟺
  s = +A、PAR-CHAR）の副産物であり、定理はこの相関に依存しない
  （χ(A) はキャンセルする）。

## 検証（証明の一部ではない）

- check_c2b_all.py: census 全 27 ペア + 不動行、χ(det^a·det^{ρa}) の
  予測照合・S-SIGN・C=0 行の s = ±A・sig ペア定数性、**0 失敗**。
- check_mixed_sign.py: 混合 9 ペアの符号法則 9/9（§1 の観測）。
- χ(η) = −1: q = 5..23 で数値確認。
- 依存: anchor_invariants.json（1330z キット、sha256 一致確認済み）。

## エピステミック区分

| 命題 | status |
|---|---|
| C2b-ALL（全ペアタイプの χ(det·det^ρ) 値 → C2b 全行） | **proved**（D-FORM + S-SIGN + PAR-CHAR + s²=A² から。PAR-CHAR と同じ C2-EXIST フレーム（F1/F2 census 仮定）+ sqrt 規約の前提） |
| χ(η) = −1 補題 | **proved**（無条件。χ(η) = χ_K(g2) = −1; 数値 q=5..23） |
| census 27 ペア + 混合 9 ペアの照合 | computed（検証は証明の一部ではない） |

## 残課題

1. κ₁ 単独の値公式（K3187 §10-4。RHO-TRANSFER 最後の代数要素）。
2. チャート rank-1 恒等式（1100z §8-4）。
3. q=29..47 census 拡大での C2b-ALL 追加照合（K3188 §残課題4 と共通）。
