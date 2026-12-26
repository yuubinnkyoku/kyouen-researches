---
id: K2569
title: "対称性強制予想: slack ≤ 4 ならば類は格子鏡映対称（中心が x=0・y=0・x=y・x+y=1 のいずれかの格子線上）— 反証確定（2026-12-25: 非対称 slack 0 類 M=3265445・q0=11・w0=(2,5) ほか 11 オービット 88 類・K3270）。旧センサス 225,024 類では反例 0・非対称最小 slack 6（M=40885・q0=9）だった。type a/b（対角軸）は slack 0/−2 に到達し type c/d（軸平行）は slack 4 どまり"
kind: proposition
status: refuted
topics:
- rational-center
- circle-lattice-points
- class-invariant
- first-appearance
- number-theory
aliases:
- refuted (2026-12-25, K3270): the odd-side conjecture is FALSE. Counterexample M=3265445=5*17*41*937, q0=11, w0=(2,5): 5 lattice points, ncut5=198, ndiagMin=392, slack 0, center (2/11,5/11) fixed by NO lattice-preserving reflection (hence asymmetric). 88 asymmetric classes with slack<=4 in the extension census (1e6<M<=4e6 x q0=3..49), minimum slack 0, forming 11 complete w0-orbits. The even-side conjecture is ALSO refuted (same session, even-M extension census): 32 asymmetric even-M classes with slack<=4 in 4 complete orbits, minimum slack 0 at M=3272650 (q0=9) and M=3036370 (q0=11)
- original conjecture (odd side): if a primitive class C (odd M, q0>=3 odd) has slack(C) <= 4, i.e. ndiagMin(C) >= 2*ncut5(C)-8, then C has a lattice-preserving reflection symmetry; equivalently every asymmetric class satisfies ndiagMin <= 2n-10 (slack >= 6). Census at the time: 125,888 odd classes, all 76 with slack<=4 are symmetric (0 asymmetric counterexamples), asymmetric minimum slack 6 at M=40885, q0=9, w0=(5,6) (5 points, n=36, d=62)
- refuted (even side, 2026-12-25 even-M extension census M<=4e6 q0=3..49): 32 asymmetric even-M classes with slack <= 4 in 4 complete orbits: (3036370,11) slack 0 size 5, (3272650,9) slack 0 size 8, (1596130,11) slack 4 size 5, (2785450,11) slack 4 size 8. The published band (99,136 even classes) is reproduced exactly and contains 0 counterexamples, so the old claim was true only on M<=1e6 q0<=33
- symmetry types: a: w0x+w0y=q0 (center on x+y=1, rho(x,y)=(1-y,1-x)), b: w0x=w0y (center on x=y, rho(x,y)=(y,x)), c: w0x=0 (center on x=0, rho(x,y)=(-x,y)), d: w0y=0 (center on y=0, rho(x,y)=(x,-y)). Types a/b reach slack 0/2 (odd) and -2 (even); types c/d stop at slack 4 in all corpora so far (extension census: 168,324 c/d classes, min slack 4 at M=2679421, q0=5). All extremal classes of K2567 are symmetric; the reflection maps were verified to preserve the actual point sets (verify_extremal.py symVerified all true)
- mechanism (algebra + machine check): the action of each reflection on (u,v)=(x-y,x+y): type a pairs SHARE u (u preserved, v -> 2-v), type b pairs SHARE v (v preserved, u -> -u), types c/d SWAP u and v ((u,v)->(-v,-u) resp. (v,u)). a/b force diagonal spread UP (all slack 0/2/-2 classes in the OLD census are a/b); c/d give per-pair sign-code compression of both ranges (all 28 classes with dgap<=0 in the wide corpus are type c or d, at exactly 7 M values) but never reach slack < 4. REFUTATION MECHANISM (K3270): the asymmetric slack-0 configuration is a NEAR-square bbox (195x197) with v=x+y saturated at W+H=392 (diagonal corner pair) while u=x-y is compressed (108) — the near-tight configuration does NOT force the center onto a lattice line
- optimal-class cross-tab (unaffected by the refutation): among the 392 witness classes, 264 (67%) are ASYMMETRIC with minimum slack 14, 128 are symmetric (c/d: 108, a/b: 20) with minimum slack 4 (M=325). The 11 counterexample orbits have ZERO overlap with the 49 witnesses, so "optimal => slack >= 4" survives
relations:
- type: related
  target: K3270
  note: 本項の反証（2026-12-25）。非対称 slack 0 類 M=3265445・q0=11・w0=(2,5) ほか 11 オービット 88 類。拡張センサス 622,388 奇数類・2 実装一致
- type: related
  target: K2567
  note: K2567 の全反例類（slack ≤ 4・偶数の slack −2 を含む）が対称類であることの一般化を狙ったが反証。非対称 ⟹ slack ≥ 6 は偽で、−3 問題（最適類 ⟹ slack ≥ 4）は対称性経由ではなく直接証明に残る
- type: related
  target: K2563
  note: L4 証明の鏡映構成（タイトケースから鏡映を強制し不動点で矛盾）の延長として提唱されたが、ニアタイト構成は中心の格子線上配置を強制しないことが反例で確定。L4 自体は拡張センサス 622,388 類でも違反 0
- type: related
  target: K3327
  note: Lemma CD の k=3 制限（= K3-RED 不等式）が K3-RED-FINAL として決着（q0 奇で全称成立・q0 偶で K3326 が否認）。k ≥ 4 の族は未解決のまま
artifacts:
- path: research/experiments/slack-symmetry-ext-1705z-20261225/README.md
  role: proof
  note: 反証パッケージ（反例・全 11 オービット明細・拡張センサス・独立検証）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/scripts/verify_counter.js
  role: verifier
  note: 独立検証器（鏡映 4 族の直接全列挙による非対称性確認を含む）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/census-details.jsonl
  role: data
  note: slack ≤ 8 全 632 類の明細（非対称低 slack 類を含む）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/scripts/probe_symtab2.js
  role: verifier
  note: 旧対称性クロス集計センサス（slack ≤ 4 の全類の対称タイプ・非対称最小 slack・偶数低 slack）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/scripts/probe_opt_sym.js
  role: verifier
  note: 最適類（witness 392 類）の対称性クロス集計（非対称 264・最小 slack 14・対称 128・最小 4）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/scripts/probe_dgap0.js
  role: verifier
  note: dgap ≤ 0 の完全分類（28 類・7 M 値・すべて type c/d・素因数分解つき）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/scripts/verify_extremal.py
  role: verifier
  note: 鏡映写像が実際の点集合を保存するかの独立検証（symVerified 全 true）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/outputs/probe-symtab2.json
  role: data
  note: 旧センサス出力（lowSlack 76 類の対称タイプ明細・非対称最小 slack 6 の実例）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/outputs/opt-sym.json
  role: data
  note: 最適類対称性クロス集計出力
- path: research/experiments/l4-tightness-refutation-0730z-20261217/outputs/dgap0.json
  role: data
  note: dgap ≤ 0 分類出力（28 類の明細）
scope: 奇数側・偶数側とも反証確定（各反例は有限計算で完結・2 実装一致・鏡映非存在は初等論証）。c/d ⟹ slack ≥ 4（Lemma CD）と「最適類 ⟹ slack ≥ 4」は有限観測で全称未証明（ただし Lemma CD の k=3 制限（= K3-RED 不等式）は K3-RED-FINAL（K3327）として決着: q0 奇で全称成立・q0 偶で K3326 が否認）。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: refuted_by_counterexample_M3265445_q0_11_w0_2_5_slack0_asymmetric_two_implementations_agree_reflection_families_enumerated_88_asym_slack_le_4_in_11_orbits_odd_extension_census_622388_odd_classes_even_side_also_refuted_32_asym_in_4_orbits_min_M3272650_q0_9_even_census_505864_classes_published_band_reproduced_old_census_true_only_on_M_le_1e6_q0_le_33_determinism_3x_byte_identical
---

# 対称性強制予想（反証確定）

## 予想（2026-12-17 提唱・2026-12-25 反証）

> **予想（奇数側）**: 原始類 C（奇数 M・q0 ≥ 3 奇数）が slack(C) ≤ 4
> （ndiagMin ≥ 2n−8）ならば、C の円は格子を保つ鏡映対称をもつ。
> 言い換え: **非対称類は ndiagMin ≤ 2n−10**（slack ≥ 6）。
>
> **予想（偶数側）**: slack ≤ 4 の偶数 M 類も同様（偶数の L4 違反
> slack −2 を含む）。← 同一セッションの偶数 M 拡張走査で反証。

> **反証（2026-12-25・K3270）**: 奇数側予想は偽。反例
> **M = 3265445 = 5·17·41·937・q0 = 11・w0 = (2,5)**: 5 点
> (−160,−36), (−132,98), (−124,108), (−76,146), (35,161)・
> ncut5 = 198・ndiagMin = 392・slack 0。中心 (2/11, 5/11) を固定する
> 格子鏡映は存在せず（2cx・2cy・cx−cy・cx+cy がすべて非整数）、
> 共円点集合の鏡映対称は外接円中心を固定するので点集合は非対称。
> 拡張センサス（M ≤ 4e6・q0 ≤ 49）には非対称 slack ≤ 4 が 88 類
> （11 完備オービット・最小 slack 0）。旧センサス（M ≤ 1e6・
> q0 ≤ 33）の「反例 0・非対称最小 slack 6」は M 帯の狭さの反映だった。

## 対称性の分類

類 C の中心は w0/q0（w0 ∈ [0,q0)²）。格子を保つ鏡映対称が存在する
のは、中心が次の 4 条件のいずれかを満たすとき（q0 ≥ 3 では互いに
排他的な場合がほとんど）:

| type | 条件 | 中心の位置 | 鏡映 |
|---|---|---|---|
| a | w0x+w0y = q0 | x+y = 1 上 | ρ(x,y) = (1−y, 1−x) |
| b | w0x = w0y | x = y 上 | ρ(x,y) = (y, x) |
| c | w0x = 0 | x = 0 上 | ρ(x,y) = (−x, y) |
| d | w0y = 0 | y = 0 上 | ρ(x,y) = (x, −y) |

いずれも ρ は Z² を保ち円を保つため ρ(C) = C が自動的に従う
（verify_extremal.py で点集合レベルの保存を全極値類で検証済み）。
Z² を保つ鏡映はこの 4 族（x↦k−x・y↦k−y・(x,y)↦(y+c,x−c)・
(x,y)↦(c−y,c−x)・k, c ∈ Z）で完備であり、点集合の対称は外接円
中心を固定する必要があるため、上の 4 条件は対称性の完全な分類でも
ある（K3270 の独立検証はこの完全性に基づく直接全列挙）。

## センサス結果（旧・有限・probe_symtab2.json）

- 奇数 125,888 類: 対称 93,400（74%）・非対称 32,488。
- **slack ≤ 4 の 76 類はすべて対称**（a: 28・b: 28・c: 10・d: 10）。
  非対称で slack ≤ 4 は 0 類（← M ≤ 1e6・q0 ≤ 33 の範囲でのみ正しい）。
- **非対称類の最小 slack は 6**: M=40885・q0=9・w0=(5,6)・
  5 点・n=36・d=62（独立 Python 検証済み）。
- type a/b は slack 0（M=883745）・slack 2（M=576665）に到達。
  type c/d の最小は slack 4（M=325・42025 など）。
- 偶数 99,136 類: slack ≤ 4 の 24 類（slack −2 の 12 類を含む）は
  すべて type a/b 対称。
- q0=3 への集中は、w0 ∈ [0,3)² で 4 条件を満たす w0 が
  (0,1),(0,2),(1,0),(2,0),(1,1),(1,2),(2,1),(2,2) の 8/9 と
  圧倒的に多いことで説明可能（一般の q0 では ~4q0/q0² = 4/q0）。

## 拡張センサス（2026-12-25・slack-symmetry-ext-1705z）

- 拡張帯（1e6 < M ≤ 4e6 × q0 = 3..49・M ≤ 1e6 × q0 = 35..49）:
  496,500 類。**非対称 slack ≤ 4 が 88 類**（slack 0: 8・2: 32・4: 48・
  11 完備オービット）。最小 slack 0 は M=3265445・q0=11。
- **c/d は拡張帯でも最小 slack 4**（168,324 c/d 類・M=2679421・q0=5）:
  Lemma CD は拡張でも反例なし（有限）。
- **L4 違反 0**（全 622,388 奇数類）。slack 0（L4 等号）は対称
  （M=883745）と非対称（M=3265445）の両方で実現。
- witness との交差 0: 反例 11 オービットはいずれも最適類ではない。
- **偶数側も同一セッションで反証**: 偶数 M 拡張センサス
  （M ≤ 4e6・q0 = 3..49・505,864 類・出版帯 99,136 類は完全再現）で
  非対称 slack ≤ 4 が **32 類**（4 完備オービット）: slack 0 は
  M=3036370（q0=11・size 5）と M=3272650（q0=9・size 8）・
  slack 4 は M=1596130・2785450（q0=11）。偶数 L4 違反は
  12 → 40 類だがすべて a/b 対称のまま・a/b が slack 0/2 に初到達・
  c/d の最小は 8（M=2605114・q0=5）。

## 機構（u,v 座標への作用・代数+機械検証）

鏡映の (u,v) = (x−y, x+y) 座標への作用:

| type | ペアの作用 | 効果 |
|---|---|---|
| a | u 保存・v ↦ 2−v | 対角スプレッドが**強制的に上昇** |
| b | v 保存・u ↦ −u | 同上 |
| c | (u,v) ↦ (−v,−u) | u,v **交換**: 符号圧縮が可能 |
| d | (u,v) ↦ (v,u) | 同上 |

- 旧センサスでは slack 0/2（奇数）・slack −2（偶数）の類はすべて
  a/b だったが、これは偶然ではないにせよ全称ではない: ペアリングを
  持たない非対称類でも v 飽和 + u 圧縮の構成で slack 0 に到達できる
  （M=3265445: bbox 195×197・v-range = W+H = 392・u-range = 108）。
- **dgap ≤ 0 の類はすべて c/d**（28 類・7 M 値・完全分類）:
  交換作用によりペアごとの符号選択が符号圧縮（バイナリコード）
  として働く。ただし slack < 4 には届かない（c/d の最小 slack は 4）。
- 作用の機械検証: type a/b の保存性は M=883745 の 2 类
  （各 8 ペア）で、c の交換性は M=42025（4 ペア+不動点 1）で確認。

## 最適類の対称性クロス集計

392 witness 類の内訳: **非対称 264 類（67%）・最小 slack 14**
（q0=11・M=27625・w0=(6,1)）、対称 128 類（c: 54・d: 54・a: 10・b: 10）・
最小 slack 4（M=325）。「最適類 ⟹ slack ≥ 4」の両分岐が
witness 全データで余裕をもって成立し、反例 11 オービットとの
交差も 0 なので、本反証後もこの経路は無傷。

## 証明の見通し（閉鎖）

L4 の証明はタイトケース（正方形 bbox・対角コーナー対）から
鏡映 ρ を強制し、不動点 p* で矛盾を導いた。本予想はその自然な延長
（ニアタイト構成から中心の格子線上配置を強制する）として提唱された
が、**反例により否定された**: ニアタイト（slack 0）構成は
v 飽和 + u 圧縮で鏡映なしに実現する。非対称 ⟹ slack ≥ 6 を経由する
「最適類 ⟹ slack ≥ 4」の証明戦略は閉じ、直接証明のみが残る。

## エピステミック状態

奇数側・偶数側とも反証確定（各反例は有限計算で完結・2 実装一致・
鏡映 4 族の直接全列挙と初等論証で非対称性を二重確認。
偶数側は 4 オービット 32 類・最小 M=3272650・q0=9）。
c/d ⟹ slack ≥ 4・
「最適類 ⟹ slack ≥ 4」は有限観測。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・
慣例開示）。
