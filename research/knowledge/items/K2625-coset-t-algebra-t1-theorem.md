---
id: K2625
title: "コセット T-代数と T1 のコセット版（q0=2・全称・初等）: ρ(B)=A・T²(B)=2A・W(T(B))=D(B)・D(T(B))=2W(B)・T⁴(B)=4B、T(B) の全弦差 ≡ 0 mod 8（軸点なし・偶数サイズ）より D(B) ≢ 0 mod 8 ⟹ D(B) ≤ 2W(B)−2。系: 2m² の type-a コセット T(B) は D ≢ 0 mod 8 で非 failure（K2624 が open として残したコセットレベル問題の部分解決）・gap 双対性 gap(T(B)) = 2W(B) − D(B)"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- symmetry
- number-theory
- eps1
aliases:
- coset T-algebra (universal, elementary): for m odd, B the type-c coset (x = 0 mod 4, y odd) and A the type-d coset of x^2+y^2=m^2, with T(x,y) = (x-y, x+y) and rho the 90-degree rotation: rho(B) = A, T^2(B) = 2A, W(T(B)) = D(B) (definitional bijection on 5-subsets), D(T(B)) = 2W(B), T^4(B) = 4B. Machine-checked on all 953 classes m <= 3000, 0 violations
- chord dichotomy of T(B) (universal, elementary): every point of T(B) = {(x-y, x+y)} has u+v = 2x = 0 mod 8, so every equal-v pair has u-difference 0 mod 8 and every equal-u pair has v-difference 0 mod 8 (ALL chords of T(B) have coordinate difference 0 mod 8, both orientations); T(B) has no axis points (u=0 or v=0 would need x = -+y, parity clash) and |T(B)| = |B| is even (mirror pairs, y odd hence nonzero)
- coset T1 theorem (universal, elementary, hand proof): for m odd with |B| >= 5, always D(B) <= 2W(B), and if D(B) is not 0 mod 8 then D(B) <= 2W(B) - 2. Proof: W <= D applied to the set T(B) gives D(B) <= 2W(B); equality means T(B) fails; the K2615 witness-window theorem (any finite X in R^2, no circle assumption) then forces a witness chord of T(B) with difference W(T(B)) = D(B), but all T(B) chords are 0 mod 8; D(B) is even (u, v odd). Machine check: 0 violations over all 71141 classes m <= 200000 (any W mod 4); D = 2W occurs for 0 classes
- corollary T1' (partial resolution of the coset-level open problem flagged in K2624 section 5): the type-a coset T(B) of the 2m^2 circle never fails when D(B) is not 0 mod 8; the coset non-failure question is reduced to the D = 0 mod 8 subfamily (9.5% of the W = 2 mod 4 gap classes: (W%8,D%8) histogram (2,2):5624 (6,6):5397 (2,6):353 (6,2):341 (6,4):99 (2,4):95 are covered, (6,0):544 (2,0):499 remain)
- gap duality identity: gap(T(B)) = D(T(B)) - W(T(B)) = 2W(B) - D(B); the empirical two-sided bound W+8 <= D <= 2W-18 (min 2W-D = 18 over the 12952 gap classes m <= 200000, 0 violations of either side) reads "the gap-8 conjecture holds for B and gap(T(B)) >= 18"
relations:
- type: depends_on
  target: K2615
  note: witness-window 定理（全称・円不要）を X = T(B) に適用するのが T1 の証明エンジン。W ≤ D（補題 1）も T(B) への適用
- type: depends_on
  target: K2623
  note: 補題 0（B の点は x ≡ 0 mod 4）が u+v = 2x ≡ 0 mod 8 の源。W ≡ 2 mod 4 gap ≥ 8 予想は同項に open として記録済み
- type: extends
  target: K2624
  note: 点集合レベル T1'（D(X_M) < 2W(X_M) off 2a²）のコセットレベルへの拡張。同項 §5 は「2m² の type-a coset T(B), T(A) は open」と明示していたが、D ≢ 0 mod 8 のコセットでは非 failure が全称で従う
- type: related
  target: K2622
  note: ρ(B) = A と回転不変性のみを使い、転置対定理（type c/d の W・D 完全一致）には依存しない
artifacts:
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/proof.md
  role: proof
  note: A1–A5・C1・定理 T1・系の手証明とエピステミック状態
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/talgebra_coset.py
  role: verifier
  note: A1–A5 の全数検証（m ≤ 3000・953 クラス・0 違反）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/t1_census.py
  role: verifier
  note: T1・D=2W・両側境界のセンサス検証（m ≤ 200000・71141 クラス・違反 0）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/talgebra-coset.json
  role: data
  note: A1–A5 検証レコード
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/t1-census-200000-summary.json
  role: data
  note: T1 センサス集計・(W mod 8, D mod 8) ヒストグラム・両側境界
scope: 全称・初等証明（A1–A5・C1・定理 T1・系）。機械検証（953 クラス・71141 クラス・違反 0）は有限支持であり全称の一部ではない。D ≡ 0 mod 8 のコセットでの T(B) 非 failure は open のまま。gap-8 予想（W ≡ 2 mod 4 ⟹ D ≥ W+8）も本項では解決しない（両側境界の有限観測のみ）。11×11 空盤 UNKNOWN 不変・verdicts 不消費
evidence: universal_elementary_proof_A1_A5_chord_dichotomy_T1_via_K2615_witness_window_machine_953_classes_0_violations_t1_census_71141_classes_0_violations_D_eq_2W_zero_classes_two_sided_min_18_histograms_published_outputs
---

# コセット T-代数と T1 のコセット版

## 命題

$m$ 奇、$B$ = type c コセット（$x \equiv 0 \pmod 4$, $y$ 奇）、$A$ = type d コセット、
$T(x,y) = (x{-}y, x{+}y)$、$\rho$ = 90° 回転。

**コセット T-代数（A1–A5）**:
$\rho(B) = A$、$T^2(B) = 2A$、$W(T(B)) = D(B)$、$D(T(B)) = 2W(B)$、$T^4(B) = 4B$。
すべて初等（相似・回転不変性と $T$ の全単射のみ）。

**弦二分法（C1）**: $T(B)$ の点は $u + v = 2x \equiv 0 \pmod 8$ を満たすので、
等 $v$・等 $u$ のどちらの弦も座標差 $\equiv 0 \pmod 8$。$T(B)$ に軸点はなく
$|T(B)|$ は偶数。

**定理 T1**: 常に $D(B) \le 2W(B)$。$D(B) \not\equiv 0 \pmod 8$ なら
$D(B) \le 2W(B) - 2$。

**系 T1'**: $D(B) \not\equiv 0 \pmod 8$ なら $T(B)$（$2m^2$ 円の type-a コセット）は
failure しない。

**gap 双対性**: $\mathrm{gap}(T(B)) = 2W(B) - D(B)$。

## 証明の骨格

- $W \le D$（K2615 補題 1）を $T(B)$ に適用 → $D(B) \le 2W(B)$。
- 等号 ⟺ $T(B)$ の failure。K2615 witness-window（全称・円不要）→ witness 弦の
  差 $= D(B)$。C1 より弦差 $\equiv 0 \pmod 8$ → $D(B) \equiv 0 \pmod 8$。
- 対偶と $D(B)$ の偶奇で T1。A3/A4 で系へ。

## 有限機械支持（全称の一部ではない）

- A1–A5: $m \le 3000$・953 クラス・0 違反。
- T1: $m \le 200000$・71141 クラス（全 W mod 4）・違反 0。$D = 2W$ は 0 クラス。
- W ≡ 2 mod 4 の gap クラス 12952 個で $W + 8 \le D \le 2W - 18$
  （$\min(2W - D) = 18$、両側違反 0）。
- $(W \bmod 8, D \bmod 8)$: $D \equiv 2 \pmod 4$ が 90.5%（T1 の直接の適用対象）、
  $D \equiv 0 \pmod 8$ が 1043 クラス（残る open の部分族）。

## K2624 §5 の open 問題との関係

K2624 は点集合レベルで $D(X_M) < 2W(X_M)$（$M \ne 2a^2$）を証明し、
コセットレベル（$2m^2$ の type-a coset）を open と明示した。本項は
$D \not\equiv 0 \pmod 8$ のコセットに対してこの問題を肯定的に解決し、
残りを $D \equiv 0 \pmod 8$ の部分族に帰着させる。
