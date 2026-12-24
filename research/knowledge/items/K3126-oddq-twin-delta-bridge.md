---
id: K3126
title: "双璧ブリッジ補題 TWIN-Δ(奇数 q ノルム模型、全奇素数 q で proved): 幾何学的双璧 M-対(接線クラスなし、K3052 定理 B の分類)⟺ 代数的双璧(Δ_j ≡ 0、col(j) = swap(col(j))、K3053/K3067 の CC2 の定義)が K3077 Theorem S・SZ + K3052 定理 B の系として証明された。より精密には (a) 双璧 ⟹ 全 secant クラスのスプリットは (1,1)、(b) 非対称 ⟹ 全 secant スプリットは (2,0)、(c) Δ≡0 ⟹ 接線クラスなし(逆方向)。系として接線クラス数(0/2)⟺ M-対型(双璧/非対称)の一致(K3077 が模型事実 q≤31 検証として残した未証明事項)が直接証明される。K3053 CC2 の幾何学的方向・K3067 Thm A(b)・K3079 の CC2 適用(Theorem E の τ は幾何学的、CC2 は代数的、という latent ギャップ)がすべて閉じる"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- Lemma TWIN-Delta (bridge): for every odd prime q and every non-spread M-pair of the norm model, geometric twin (no tangent class) iff algebraic twin (Delta_j = nmat[lab_i][j] - nmat[lab_{i+q+1}][j] identically 0, i.e. col(j) = swap(col(j))); twin implies every secant class splits (1,1), asymmetric implies every secant class splits (2,0)
- proof is a corollary write-down of published proved theorems only: K3077 Theorem S (split character sigma(L) = chi_q(A^2+BC) uniform over the classes, same point orbit iff norm ratio square) + Theorem SZ (0 tangent classes iff sigma = -1 elliptic, 2 iff +1 hyperbolic; fixed points of the deck involution = tangent-class fibers) + K3052 Theorem B (twin = tangent-free M-pair member); the twin case has no fixed fiber, so every secant fiber pair lies in the two different point orbits of its class, forcing nmat symmetry at every class (secant 1=1, external 0=0, no tangents)
- converse direction: Delta = 0 forbids tangent classes (a tangent class contributes {nmat[lab_i][j], nmat[lab_{i+q+1][j]]} = {1,0} unequal), so the two twin definitions are PROVED equivalent for all odd primes q; this also proves the tangent-class-count <-> M-pair-type coincidence that K3077 had recorded as a model fact (verified q<=31 only)
- dependency audit (closed gaps): K3053 CC2/Lem 11.1 was proved from the algebraic definition only, with the geometric direction recorded "verified only" (K3052 Cor 7.6 converse, section 9 open item); K3067 Thm A(b) (twin rows vanish) uses Theorem-B twins; K3079's chain applies CC2 to the t-values of GEOMETRIC twins (via K3071: twin iff t not in {t_P}) while CC2 is stated for ALGEBRAIC twins - the bridge proves the identification, closing the latent gap in the K3079 proof chain
- machine verification (independent implementation, q in {3,5,7,11,13,17,19,23}, ALL PASS): B1 geometric twin = Delta=0 = col-swap; B2 per-line uniform secant split (1,1) resp. (2,0); B3 deck involution recomputed from the normalized basis (fiber swap, norm ratio in GF(q)*, same-orbit iff square, chi(ratio) = chi(A^2+BC) uniform off fixed points, fixed points = roots of Cr^2-2Ar-B=0 including the C=0 infinity case, their classes = the tangent pair, chi(A^2+BC)=+1 iff asymmetric); B4 Lemma SWAP B*Nu - A*n - C*Nv = 0
evidence: 証明は research/experiments/oddq-twin-bridge-0100z-20261224/notes/twin-bridge.md §2(既存 proved 定理の引用のみ、有限計算に依存しない)。依存監査は同 §3。機械検証 verify_twin_bridge_conjc.py B1-B4(q≤23、structure()・deck_analysis.py と独立の実装)。
relations:
- type: extends
  target: K3077
  note: "Theorem S・SZ の系として、K3077 が限界節に残した「接線クラス数 ⟺ M-対型 は模型事実(q≤31 検証)」を直接証明に格上げ"
- type: depends_on
  target: K3052
  note: "定理 B の線軌道分類(双璧 = 接線なし、非対称 = 接線クラス 2)がブリッジの幾何学側の定義"
- type: related
  target: K3053
  note: "CC2 の幾何学的方向(非接線 ⟹ 全 secant (1,1)、K3052 §9 open item・Cor 7.6 逆方向)を閉鎖"
- type: related
  target: K3067
  note: "Thm A(b) 双璧行消滅の双璧が定理 B 分類(幾何学)であることの正当化"
- type: related
  target: K3079
  note: "Thm A'/CL/Theorem E の証明チェーンで CC2(代数)を幾何学的双璧の t 値に適用する latent ギャップを閉鎖"
artifacts:
- path: research/experiments/oddq-twin-bridge-0100z-20261224/notes/twin-bridge.md
  role: proof-note
  note: "Lemma TWIN-Δ の証明(§2)、依存監査(§3)、機械検証設計(§4)、status(§5)"
- path: research/experiments/oddq-twin-bridge-0100z-20261224/scripts/verify_twin_bridge_conjc.py
  role: verifier
  note: "B1-B4 + C1-C4 の独立実装検証器(q ∈ {3,5,7,11,13,17,19,23} ALL PASS)"
- path: research/experiments/oddq-twin-bridge-0100z-20261224/outputs/verify_twin_bridge_conjc.json
  role: output
  note: "全チェック結果(ALL PASS)"
---

# 双璧ブリッジ補題 TWIN-Δ

## 命題 (status: proved、全奇素数 q)

K3052 の幾何学的双璧 M-対 (接線なし) と K3053/K3067 の代数的双璧
(Δ_j ≡ 0、col(j) = swap(col(j))) が同値であることが、K3077
Theorem S・SZ + K3052 定理 B の系として証明された。

1. **(a) 双璧 ⟹ Δ ≡ 0**: Thm SZ より接線クラス 0 ⟺ σ(L) = −1。
   Thm S より全 secant ファイバー {x_r, x_{ι(r)}}(不動点なし)の
   ノルム比は非平方 ⟹ 2 点は類の異なる点軌道に属する ⟹
   全 secant スプリット (1,1)、外部は 0 = 0、接線なし ⟹
   nmat[lab_i][j] = nmat[lab_{i+q+1}][j] ∀i ⟹ Δ_j ≡ 0。
2. **(b) 非対称 ⟹ 全 secant (2,0)**: σ = +1 で同様。
3. **(c) 逆方向**: Δ ≡ 0 は接線類を禁止する(接線類は
   {nmat は {1,0} と不等値)。よって 2 つの双璧定義は同値。
4. **系 (d)**: 接線クラス数 ⟺ M-対型 (K3077 限界節の模型事実)
   が直接証明された。

## 意義 (依存監査)

- K3053 CC2: 幾何学的方向が証明に格上げ(旧: verified only)。
- K3067 Thm A(b)、K3079 (Thm A'・CL・Theorem E の CC2 適用):
  幾何学的双璧と代数的双璧の同一性が証明され、証明チェーンの
  latent ギャップが閉じた。
- K3077 限界節「接線クラス数 ⟺ M-対型 … 直接証明は今後課題」
  は閉鎖。

## 根拠

- 証明: キット notes/twin-bridge.md §2(数行、published proved
  定理のみに依存)。
- 機械検証: verify_twin_bridge_conjc.py B1-B4(独立実装、
  q ∈ {3,5,7,11,13,17,19,23} ALL PASS)。deck_analysis.py
  (K3077、q≤31) とは別実装による交差検証。

## 限界・今後

- 本項は既存定理の系の書き下ろしであって、新規の全称証明技法を
  導入しない。機械検証は交差検証であり証明の代替ではない。
