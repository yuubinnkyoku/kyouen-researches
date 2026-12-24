# 高速レーン 1308z 追補 (2026-12-24): C2b-ALL — 全ペアタイプで C2b が証明される

K3188 (S2-MASTER/ANCHOR-PHASE/PAR-CHAR) の直後の追補。K3187 §10-2
（混合ペアの C2b）と K3181 RHO-TRANSFER の C2b 要件を閉鎖する。
表記は K3187/K3188 と同じ（det = kdet(Y₁,Y₂)、chN = χ(−1)、
flip/crossed = [σ = swap]）。

## §1 観測（出発点）

census の混合ペア（C=0 と C≠0 の組）9 ペアで、K3188 §6 で予測した
単一符号法則

  χ(A_{C0})·χ(s_{Cn}) = chN（crossed）/ 1（parallel）

が 9/9 で成立（check_mixed_sign.py）。さらに生データを見ると
crossed 混合ペアでは常に χ(A_{C0}) = −1、parallel では χ(A_{C0}) = +1
という鋭い相関が見える——しかしこの相関自体は本質ではなく、
次の§2 の証明では χ(A) が完全にキャンセルする。

## §2 定理 C2b-ALL（proved, C2-EXIST フレーム + sqrt 規約の前提で）

**定理.** 任意の ρ-ペア {a, ρa}（不動行を含む）に対し

  χ(det^a · det^{ρa}) = +1（crossed）/ chN（parallel）。

S-CHI（K3187, proved）により、これは **C2b: χ(κ₁κ₂) = −1 が全行で
成立する**ことと同値。

**証明（ペアタイプの場合分け）。** 使うのは:
D-FORM（K3187: det = −4sC² (C≠0) / 4A³ (C=0)）、
S-SIGN（K3188: s はペア定数）、
PAR-CHAR（K3188: parallel ⟺ ペア内ちょうど1つの C0+ 行
= C=0 かつ s=+A の行）、
C=0 行での s² = A²（S2-MASTER の系、C=0 では BC = 0）。

(1) **Cn–Cn ペア**: χ(det^a·det^b) = χ(−4s_aC_a²)·χ(−4s_bC_b²)
  = chN²·χ(s_a s_b) = χ(s²) = +1（S-SIGN）。PAR-CHAR により
  Cn–Cn ペアは必ず crossed → 要求 +1 ✓。

(2) **混合ペア**（a を C=0 側とする）:
  χ(det^a·det^b) = χ(4A_a³)·χ(−4s_bC_b²) = χ(A_a)·chN·χ(s_b)。
  S-SIGN で s_b = s_a、C=0 側で s_a = ±A_a:
  - s_a = +A_a（C0+、PAR-CHAR で parallel）:
    χ(A_a)·chN·χ(A_a) = chN·χ(A_a)² = **chN** ✓（parallel の要求）
  - s_a = −A_a（C0−、crossed）:
    χ(A_a)·chN·chN·χ(A_a) = **+1** ✓（crossed の要求）
  **χ(A_a) は両分枝でキャンセルする**——A の文字値は不問。

(3) **C0–C0 ペア**: χ(det^a·det^b) = χ(4A_a³)·χ(4A_b³) = χ(A_a)χ(A_b)。
  s := s_a = s_b = ε_aA_a = ε_bA_b（ε = ±1）とおくと
  χ(A_a)χ(A_b) = χ(ε_a s)χ(ε_b s) = χ(ε_aε_b)·χ(s²) = χ(ε_aε_b)。
  PAR-CHAR: parallel ⟺ ちょうど一方が C0+ ⟺ ε_a = −ε_b
  → χ(ε_aε_b) = χ(−1) = **chN** ✓。同タイプ（両 C0+ or 両 C0−）は
  crossed → ε_a = ε_b → **+1** ✓。

(4) **不動行**（a = ρa）: χ(det^a·det^{ρa}) = χ(det²) = +1 で
  不動行は crossed（K3187 FIXED-CHAR）✓。
  （整合確認: KAP-PROD で κ₁κ₂ = η^{-1}、補題 χ(η) = −1
  （η = g2^{q+1} ⟹ χ(η) = g2^{(q²−1)/2} = χ_K(g2) = −1、
  g2 = ω^{q²+1} は GF(q⁴) の非平方なので χ_K(g2) = ω^{(q⁴−1)/2} = −1）
  から χ(κ₁κ₂) = −1 ✓。数値も q=5..23 で χ(η) = −1 を確認。）∎

## §3 帰結

- **K3187 §10-2（混合ペアの C2b）閉鎖**。§10 の残りは κ₁ 単独の値公式
  （§10-4）のみ。
- **K3181 RHO-TRANSFER の C2b 要件（χ(κ₁κ₂) = −1）が全行で proved**
  （S-CHI との合成）。RHO-TRANSFER の未証明要素は
  κ₁ 単独の値公式とチャート rank-1 恒等式（1100z §8-4）のみに。
- §1 の観測「χ(A_{C0}) = +1 ⟺ parallel」の説明: PAR-CHAR により
  parallel ⟺ s = +A（分枝そのもの）。census で χ(A) と分枝が相関して
  見えるのは sqrt 規約の選択の副産物で、定理はこの相関に依存しない。

## §4 検証

- check_c2b_all.py: census 全 27 ペア + 不動行で
  χ(det^a·det^{ρa}) = 予測（crossed/parallel）、S-SIGN、C=0 行の
  s = ±A、sig のペア定数性を検証。**0 失敗**。
- check_mixed_sign.py: 混合 9 ペアの符号法則と生データ（§1 の観測）。
- 検証は証明の一部ではない（§2 は紙の証明）。

## §5 エピステミック区分

| 命題 | status |
|---|---|
| C2b-ALL（全ペアタイプの χ(det·det^ρ) 値） | **proved**（D-FORM + S-SIGN + PAR-CHAR + s²=A² から; PAR-CHAR と同じ C2-EXIST フレーム（F1/F2）+ sqrt 規約の前提） |
| χ(η) = −1 補題 | **proved**（χ(η) = χ_K(g2) = −1; 数値 q=5..23） |
| census 27 ペア + 混合 9 ペアの照合 | computed（検証は証明の一部ではない） |
