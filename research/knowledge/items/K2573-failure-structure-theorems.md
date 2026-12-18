---
id: K2573
title: "failure（ncut5 = ndiagMin+1 類）の構造定理群 — r交互 r((1+i)X) = 2/r(X)（failure ⟺ r=1・(1+i)X failure ⟺ r(X)=2・2i像で failure 保存・56,044/56,044）・平方M定理（軸類は鏡映対称・奇数サイズ ⟹ 軸点 z=(0,±m) ⟹ M=m²）・サイズ5ボックス条件（|y0−y2| ≤ b ∧ |y1−y2| ≤ b−a ∧ y範囲 ≤ 2b ⟺ failure・1,660 類全数双方向同値・K2615 witness-window 定理で全サイズに一般化）・ルート表（m² ≤ 4e7・q0 ≤ 99・66 軌道・すべて M≡1 mod 4）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- first-appearance
aliases:
- r-alternation (universal, hand proof from machine-verified identities): with s = minSpan, d = ndiagMin, r = d/s: ncut5((1+i)X) = d(X)+1, ndiagMin((1+i)X) = 2*s(X), minSpan((1+i)X) = d(X), hence r((1+i)X) = 2/r(X) exactly (rational). Consequences: X fails <=> r(X)=1; (1+i)X fails <=> r(X)=2; along a (1+i)-chain r alternates r, 2/r, r, 2/r, ... so failures occur at every OTHER step: failure is PRESERVED by the 2i-map ((1+i)^2 = 2i, spans double, r invariant). Machine: dImg and rAlt identities 56,044/56,044 v2=1 pairs. This explains the census: the even-M failures (M=168100, 672400) are exactly the 2i-images of the odd-M roots (42025, 319225)
- axis symmetry (elementary): type c classes (w0=(0,b)) are x-reflection symmetric because z -> (-z_x, z_y) preserves the residue class z_x = 0 mod q0; type d likewise y-symmetric. Hence same-y point pairs in a type c class are exactly mirror pairs (z_x^2 = M - t^2 has at most the two roots +-z_x)
- square-M theorem (hand proof): an odd-size type c/d class contains a fixed point of the reflection, i.e. a point with z=(0,+-m), so M = m^2 is a perfect square. All known failures have odd size (5, 9, 13, 21, 27), hence M = m^2. Corollary: failure => M square CONDITIONAL on "failure => odd size", which is proven for size-5 and empirical elsewhere (no even-size failure in M <= 2e6 all types, nor among square-M axis classes m^2 <= 4e7); open in general
- size-5 box criterion (theorem; equivalence machine-verified on ALL 1,660 size-5 axis classes with m^2 <= 1e7, q0 <= 99: 40 failures, 40 criterion-true, 0 mismatches): a size-5 type c class X = {(0,y0), (+-a,y1), (+-b,y2)} (b = max|x|, chord = (+-b,y2)) fails <=> |y0-y2| <= b AND |y1-y2| <= b-a AND y-range <= 2b. In z-coordinates with t0 = +m this reduces to the single inequality A+B <= t1+t2 (the chord between the two non-axis z-points is flatter than the diagonal; m - t2 <= B is automatic since m < t2 + B). GENERALIZED by K2615: this is the size-5 type c special case of the witness-window criterion (the only candidate chord is the widest pair; the window condition is equivalent to the three inequalities)
- root census (finite): square-M axis hunt m^2 <= 1e7, q0 odd 3..99: 3,608 axis classes, 140 failures (r=1 is 3.9%), 21 root orbits after removing 2i-images: q0=3: m = 205, 565, 1145, 1435, 1517, 2125 (size 21), 2255, 2581, 2885, 2929; q0=5: 1313, 1469, 2977; q0=7: 949, 1037 (size 5), 1325, 1649, 2353, 2847, 3111 (size 5); q0=9: 1525 (size 5). All M = 1 mod 4 (m odd). Composite q0=9 has a root. Regularity: 2847 = 3*949 and 3111 = 3*1037 (q0=7 size-5 roots at m and 3m). Full parametrization open
- root census extension (finite, 2026-12-18 0720z): square-M axis hunt extended to m^2 <= 4e7, q0 odd 3..99: 8,700 axis classes, 404 failures, 66 root orbits (45 new): q0=3: 24, q0=5: 12, q0=7: 17, q0=9: 6, q0=11: 3 (m = 3965, 4505, 5365), q0=13: 1 (5945), q0=17: 1 (3425), q0=19: 2 (3625, 3965). First roots for q0 = 11, 13, 17, 19. First appearances of size 13 (q0=7, m=4745) and size 27 (q0=3, m=3965). m=3965 is a root for q0=3 (size 27), 11 (9), 19 (5) and m=5917 for q0=5 (9), 7 (5): first multi-q0 roots at the same m. All M = 1 mod 4. Even-size failures still 0
- Lemma 2 (failure structure, hand proof, machine-checked on all failures): failure => type c or d, d even, every ndiag-optimal 5-set has the mid-code chord structure (x-extremes p+- with y(p+) = y(p-), p+ - p- = (d,0), center on the lattice line x = x(p-) + d/2), partner (1+i)X is type a/b. Verified structOk on all 180 failures; no failure is minimal-tied (n >> first(q0) for every failure)
relations:
- type: depends_on
  target: K2572
  note: failure の定義（ncut5 = ndiagMin+1）と U1・I2-A 恒等式は同項に依存
- type: related
  target: K2569
  note: 対称性強制予想（非対称 ⟹ slack ≥ 6）と接続: failure は軸対称（type c/d）類に限るという Lemma 2 は同項の方向性（対称類が境界を担う）の別現れ。type c/d failure ⟹ partner は type a/b も同項と整合
- type: related
  target: K2568
  note: 倍化 slack 恒等式と r 交互は同じ (1+i) 構造の別側面（slack = 2n−4−d = 2s−d = s(2−r) と書ける）
- type: related
  target: K2570
  note: 同項 witness センサスの slack ≥ 4（最適類）と本項の「failure は非最適」は補完関係: 最適類は failure にならない（有限観測）
- type: related
  target: K2615
  note: witness-window 定理（K2615・全称・円不要）がサイズ5ボックス条件を任意有限点集合に一般化。ルート表の m² ≤ 4e7 拡張（66 軌道・サイズ13/27・q0=11/13/17/19 初出現）も同項のキットで実施
artifacts:
- path: research/experiments/strict-two-offbyone-0945z-20261217/README.md
  role: proof
  note: 定理群の証明と機械検証の構成・ルート表・r分布
- path: research/experiments/strict-two-offbyone-0945z-20261217/scripts/box_criterion.js
  role: verifier
  note: サイズ5ボックス条件の双方向全数検証（1,660 類・不一致 0）
- path: research/experiments/strict-two-offbyone-0945z-20261217/scripts/strict_two_sqhunt.js
  role: verifier
  note: 平方M軸類ハント（m² ≤ 1e7・q0 ≤ 99・140 failure・r分布）
- path: research/experiments/strict-two-offbyone-0945z-20261217/scripts/strict_two_hunt.js
  role: verifier
  note: 全タイプハント M ∈ (1e6, 2e6]（failure 20 類・すべて平方M軸類）
- path: research/experiments/strict-two-offbyone-0945z-20261217/outputs/failure-roots.json
  role: data
  note: 21 ルート軌道の表（q0・m・size・n・d）
- path: research/experiments/strict-two-offbyone-0945z-20261217/outputs/outputs-sqhunt-10000000-99.json
  role: data
  note: 平方M軸類ハント出力（140 failure・rHist）
- path: research/experiments/strict-two-offbyone-0945z-20261217/outputs/outputs-boxcriterion-10000000-99.json
  role: data
  note: ボックス条件検証出力（同値・不一致 0・奇数サイズ軸類はすべて平方M）
- path: research/experiments/strict-two-offbyone-0945z-20261217/MANIFEST-sha256
  role: manifest
  note: 全ファイル SHA-256
- path: research/experiments/failure-witness-window-0720z-20261218/proof.md
  role: proof
  note: witness-window 定理（K2615）の手証明。サイズ5ボックス条件はその特殊例として導出
- path: research/experiments/failure-witness-window-0720z-20261218/scripts/witness_window.js
  role: verifier
  note: witness 判定の全数照合（全コーパスで ncut5/ndiagMin と不一致 0）
- path: research/experiments/failure-witness-window-0720z-20261218/outputs/failure-roots-4e7.json
  role: data
  note: ルート表 4e7 拡張（404 failure・66 軌道・サイズ13/27・q0=11/13/17/19 初出現）
- path: research/experiments/failure-witness-window-0720z-20261218/outputs/outputs-sqhunt-40000000-99.json
  role: data
  note: 平方M軸類ハント m² ≤ 4e7 出力（8,700 類・404 failure・rHist）
scope: r交互・軸対称性・平方M定理・サイズ5ボックス条件は全称・初等証明（I2-A・Lemma 1・Lemma 2 に依存）。ボックス条件の同値は有限全数検証（m² ≤ 1e7・q0 ≤ 99）で全称ではない（全サイズ一般化は K2615 が全称証明）。ルート表・r分布・「failure ⟹ 奇数サイズ」は有限観測（open・m² ≤ 4e7 で偶数サイズ 0 件）。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: universal_elementary_proof_r_alternation_from_machine_verified_identities_dimg_ralt_56044_pairs_square_m_theorem_via_reflection_fixed_points_size5_box_criterion_exhaustive_both_directions_1660_classes_zero_mismatch_lemma2_structok_all_180_failures_root_census_21_orbits_all_m_odd_composite_q0_included_root_census_4e7_8700_classes_404_failures_66_orbits_sizes_5_9_13_21_27_first_roots_q0_11_13_17_19_independent_python_bruteforce_cross_check_mutation_4_4_kill_determinism_3x_byte_identical
---

# failure の構造定理群: r交互・平方M・サイズ5ボックス条件・ルート表

failure とは ncut5(X) = ndiagMin(X) + 1 を満たす類（|X| ≥ 5）。
strict bound の反例となるこれらの類の内部構造を解明する。

## r交互定理

s := minSpan・d := ndiagMin・r := d/s とおくと、(1+i) 像（同 q0・M → 2M）で

- ncut5((1+i)X) = d + 1（I2-A）
- ndiagMin((1+i)X) = 2s（u = −2y+const・v = 2x+const）
- minSpan((1+i)X) = d
- ∴ **r((1+i)X) = 2/r(X)**（有理数として厳密）

系: **X が failure ⟺ r(X) = 1**・**(1+i)X が failure ⟺ r(X) = 2**。
(1+i) 鎖上で r は r, 2/r, r, 2/r と交互するので failure は1つおきに現れ、
**2i 像（スパン倍化・r 不変）は failure を保存する**。
これが偶数M failure = 奇数Mルートの 2i 像という観測の説明である。
実例（q0=3・w0=(0,1) 軌道）:
42025 (r=1, fail) → 84050 (r=2) → 168100 (r=1, fail) → 336200 (r=2) → 672400 (r=1, fail)。

機械検証: dImg（ndiagMin(C) = 2(ncut5(C₁)−1)）と rAlt（d(C)d(C₁) = 2s(C)s(C₁)）
を v2=1 ペア 56,044 組全てで確認（違反 0）。

## 平方M定理

- type c 類（w0=(0,b)）は x鏡映 z → (−z_x, z_y) で保存（z_x ≡ 0 mod q0 の保存）。
  type d は y鏡映。同 y の点対は鏡映対のみ（z_x² = M − t² の根は ±z_x）。
- 奇数サイズの軸類は鏡映の不動点（z = (0, ±m)）を含み **M = m²**。
- 全既知 failure（0945z 180 類 → 0720z 拡張で 404 類）はサイズ
  5, 9, 13, 21, 27（すべて奇数）で M = m²。
  「failure ⟹ 奇数サイズ」はサイズ5では証明済み・一般は open
  （偶数サイズ failure は M ≤ 2e6 全タイプ・m² ≤ 4e7 軸類で 0 件）。

## サイズ5ボックス条件

サイズ5の type c 類 X = {(0,y0), (±a,y1), (±b,y2)}（b = max|x|・弦 = (±b,y2)）:

**X が failure ⟺ |y0−y2| ≤ b ∧ |y1−y2| ≤ b−a ∧ y範囲 ≤ 2b**

- failure ⟹ Lemma 2 の弦構造より ndiag 最適集合（= 類全体）の u,v ボックス条件が
  この3不等式に帰着。逆向きは直接計算。
- z座標（t0 = +m）では **A+B ≤ t1+t2** の1不等式に等しい
  （(A,t1), (B,t2) は m² のピタゴラス対・弦が対角より平坦・m−t2 ≤ B は自動）。
- 全数検証: m² ≤ 1e7・q0 ≤ 99 のサイズ5軸類 1,660 類で
  failure ⟺ 条件の完全同値（40/40・不一致 0）。Python 独立検証も 48 類全 PASS。
- **全サイズ一般化（K2615・2026-12-18 0720z）**: この条件は witness-window
  定理（任意有限点集合・全称・円不要）のサイズ5 type c 特殊例。
  候補弦が最幅ペア (±b, y2) に限られ、窓条件（弦中点まわり半径 b の L1 球に
  5点以上）が3不等式と同値。サイズ 9/13/21/27 の failure も同じ判定で
  全数照合済み（不一致 0）。

## ルート表（m² ≤ 4e7・q0 ≤ 99・軸類）

m² ≤ 1e7: 140 failure（軸類 3,608 中・r=1 は 3.9%）。2i 像を除く 21 ルート軌道:

- q0=3: m = 205, 565, 1145, 1435, 1517, 2125（サイズ21）, 2255, 2581, 2885, 2929
- q0=5: m = 1313, 1469, 2977
- q0=7: m = 949, 1037（サイズ5）, 1325, 1649, 2353, 2847, 3111（サイズ5）
- q0=9: m = 1525（サイズ5）

すべて M ≡ 1 mod 4（m 奇数）。合成 q0 = 9 にもルート。
2847 = 3·949・3111 = 3·1037（サイズ5ルートが m と 3m で対）。

**4e7 拡張（2026-12-18 0720z）**: 8,700 類・404 failure・**66 ルート軌道**
（新規45）。q0=3: 24・5: 12・7: 17・9: 6・**11: 3・13: 1・17: 1・19: 2**
（q0=11/13/17/19 のルート初出現）。サイズ **13**（q0=7・m=4745）・
**27**（q0=3・m=3965）初出現。m=3965 が q0=3/11/19・m=5917 が q0=5/7 で
ルート（同一 m 複数 q0 ルートは初観測）。完全パラメータ化は open。

## エピステミック状態

r交互・軸対称性・平方M定理・サイズ5ボックス条件は全称・初等証明
（Lemma 1・I2-A・Lemma 2 に依存）。ボックス条件の有限全数同値・ルート表・
r分布は有限機械結果で全称主張ではない（全サイズ一般化は K2615 が全称証明）。
「failure ⟹ 奇数サイズ」とルートの完全パラメータ化は open。
11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）。
