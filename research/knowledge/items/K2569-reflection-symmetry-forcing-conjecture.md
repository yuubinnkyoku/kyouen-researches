---
id: K2569
title: "対称性強制予想: slack ≤ 4 ならば類は格子鏡映対称（中心が x=0・y=0・x=y・x+y=1 のいずれかの格子線上）— センサス 225,024 類で反例 0。非対称類の最小 slack は 6（M=40885・q0=9）。type a/b（対角軸）は slack 0/−2 に到達し type c/d（軸平行）は slack 4 どまり"
kind: proposition
status: conjectured
topics:
- rational-center
- circle-lattice-points
- class-invariant
- first-appearance
- number-theory
aliases:
- conjecture: if a primitive class C (odd M, q0>=3 odd) has slack(C) <= 4, i.e. ndiagMin(C) >= 2*ncut5(C)-8, then C has a lattice-preserving reflection symmetry; equivalently every asymmetric class satisfies ndiagMin <= 2n-10 (slack >= 6). Census: 125,888 odd classes, all 76 with slack<=4 are symmetric (0 asymmetric counterexamples), asymmetric minimum slack 6 at M=40885, q0=9, w0=(5,6) (5 points, n=36, d=62)
- conjecture (even side): all 24 even-M classes with slack <= 4 (including the 12 slack -2 L4 violations) are symmetric (types a/b only). 0 counterexamples in 99,136 even classes
- symmetry types: a: w0x+w0y=q0 (center on x+y=1, rho(x,y)=(1-y,1-x)), b: w0x=w0y (center on x=y, rho(x,y)=(y,x)), c: w0x=0 (center on x=0, rho(x,y)=(-x,y)), d: w0y=0 (center on y=0, rho(x,y)=(x,-y)). Types a/b reach slack 0/2 (odd) and -2 (even); types c/d stop at slack 4 in the corpus. All extremal classes of K2567 are symmetric; the reflection maps were verified to preserve the actual point sets (verify_extremal.py symVerified all true)
- mechanism (algebra + machine check): the action of each reflection on (u,v)=(x-y,x+y): type a pairs SHARE u (u preserved, v -> 2-v), type b pairs SHARE v (v preserved, u -> -u), types c/d SWAP u and v ((u,v)->(-v,-u) resp. (v,u)). a/b force diagonal spread UP (all slack 0/2/-2 classes are a/b); c/d give per-pair sign-code compression of both ranges (all 28 classes with dgap<=0 in the wide corpus are type c or d, at exactly 7 M values: 205^2, 4*205^2, 565^2, 16*205^2, 949^2, 5^2*13*29*61, 5*17^3*37) but never reach slack < 4
- optimal-class cross-tab: among the 392 witness classes, 264 (67%) are ASYMMETRIC with minimum slack 14 (>= the conjectured 6 with margin), 128 are symmetric (c/d: 108, a/b: 20) with minimum slack 4 (M=325). Both branches of "optimal => slack >= 4" hold on all witness data
- mechanism: L4's proof already forces a reflection from the tight configuration (square bbox + diagonal corner pair); the conjecture is the natural extension that near-tight configurations force the CENTER onto a lattice line (w0x, w0y in {0, q0/2-ish positions: w0x=w0y, w0x+w0y=q0, w0x=0, or w0y=0})
relations:
- type: related
  target: K2567
  note: K2567 の全反例類（slack ≤ 4・偶数の slack −2 を含む）が対称類であることの一般化。非対称 ⟹ slack ≥ 6 が証明できれば、−3 問題（最適類 ⟹ slack ≥ 4）は対称最適類のみに残る
- type: related
  target: K2563
  note: L4 証明の鏡映構成（タイトケースから鏡映を強制し不動点で矛盾）の延長。本予想は矛盾ではなく対称性を結論とする
artifacts:
- path: research/experiments/l4-tightness-refutation-0730z-20261217/scripts/probe_symtab2.js
  role: verifier
  note: 対称性クロス集計センサス（slack ≤ 4 の全類の対称タイプ・非対称最小 slack・偶数低 slack）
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
  note: センサス出力（lowSlack 76 類の対称タイプ明細・非対称最小 slack 6 の実例）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/outputs/opt-sym.json
  role: data
  note: 最適類対称性クロス集計出力
- path: research/experiments/l4-tightness-refutation-0730z-20261217/outputs/dgap0.json
  role: data
  note: dgap ≤ 0 分類出力（28 類の明細）
scope: 予想（未証明）。支持データは有限センサス（125,888 奇数 + 99,136 偶数類・q0=3..33・M ≤ 1e6）と反例類の独立検証。全称主張ではない。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: finite_census_225024_classes_zero_asymmetric_counterexamples_at_slack_le_4_asymmetric_min_slack_6_at_M40885_q0_9_reflection_maps_verified_to_preserve_point_sets_determinism_3x_byte_identical
---

# 対称性強制予想

## 予想

> **予想（奇数側）**: 原始類 C（奇数 M・q0 ≥ 3 奇数）が slack(C) ≤ 4
> （ndiagMin ≥ 2n−8）ならば、C の円は格子を保つ鏡映対称をもつ。
> 言い換え: **非対称類は ndiagMin ≤ 2n−10**（slack ≥ 6）。
>
> **予想（偶数側）**: slack ≤ 4 の偶数 M 類も同様（偶数の L4 違反
> slack −2 を含む）。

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

## センサス結果（有限・probe_symtab2.json）

- 奇数 125,888 類: 対称 93,400（74%）・非対称 32,488。
- **slack ≤ 4 の 76 類はすべて対称**（a: 28・b: 28・c: 10・d: 10）。
  非対称で slack ≤ 4 は 0 類。
- **非対称類の最小 slack は 6**: M=40885・q0=9・w0=(5,6)・
  5 点・n=36・d=62（独立 Python 検証済み）。
- type a/b は slack 0（M=883745）・slack 2（M=576665）に到達。
  type c/d の最小は slack 4（M=325・42025 など）。
- 偶数 99,136 類: slack ≤ 4 の 24 類（slack −2 の 12 類を含む）は
  すべて type a/b 対称。
- q0=3 への集中は、w0 ∈ [0,3)² で 4 条件を満たす w0 が
  (0,1),(0,2),(1,0),(2,0),(1,1),(1,2),(2,1),(2,2) の 8/9 と
  圧倒的に多いことで説明可能（一般の q0 では ~4q0/q0² = 4/q0）。

## 機構（u,v 座標への作用・代数+機械検証）

鏡映の (u,v) = (x−y, x+y) 座標への作用:

| type | ペアの作用 | 効果 |
|---|---|---|
| a | u 保存・v ↦ 2−v | 対角スプレッドが**強制的に上昇** |
| b | v 保存・u ↦ −u | 同上 |
| c | (u,v) ↦ (−v,−u) | u,v **交換**: 符号圧縮が可能 |
| d | (u,v) ↦ (v,u) | 同上 |

- slack 0/2（奇数）・slack −2（偶数）の類はすべて a/b:
  ペアが対角座標を 1 つ共有するため、5 点部分集合は
  ≥ 3 本の u 線（または v 線）から取らざるを得ず、
  対角スプレッドが押し上げられる。
- **dgap ≤ 0 の類はすべて c/d**（28 類・7 M 値・完全分類）:
  交換作用によりペアごとの符号選択が符号圧縮（バイナリコード）
  として働き、u・v 両レンジを圧縮して dgap < 0 に到達できる。
  ただし slack < 4 には届かない（c/d の最小 slack は 4）。
- 作用の機械検証: type a/b の保存性は M=883745 の 2 类
  （各 8 ペア）で、c の交換性は M=42025（4 ペア+不動点 1）で確認。

## 最適類の対称性クロス集計

392 witness 類の内訳: **非対称 264 類（67%）・最小 slack 14**
（q0=11・M=27625・w0=(6,1)）、対称 128 類（c: 54・d: 54・a: 10・b: 10）・
最小 slack 4（M=325）。「最適類 ⟹ slack ≥ 4」の両分岐が
witness 全データで余裕をもって成立し、非対称分岐の実測最小 14 は
予想の 6 を大きく上回る。

## 証明の見通し（未遂・次課題）

L4 の証明はタイトケース（正方形 bbox・対角コーナー対）から
鏡映 ρ を強制し、不動点 p* で矛盾を導いた。本予想はその自然な延長で、
ニアタイト構成（slack ≤ 4 の最適 5 点部分集合）から
**中心が格子線上にあること**を強制する。ただし矛盾ではなく
対称性が結論なので、K2567 の反例（M=883745・576665・42025・84050）
と整合する（これらはすべて対称）。

- 定式化: slack ≤ 4 ⟹ ndiag 最適 5 点部分集合の u/v 構造が
  ペアリングを強制し、ペア中心が格子線上にあることを示す。
- 報酬: 非対称 ⟹ slack ≥ 6 を経て「最適類 ⟹ slack ≥ 4」
  （K2567・first(2q0) ≤ first(q0)−3）の証明が対称最適類のみに残る。
  対称類では u/v ペアの組合せ論で slack ≥ 4 を別途示す。

## エピステミック状態

予想（未証明）。支持は有限センサス（225,024 類・反例 0）と
極値類の独立検証。全称主張ではない。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・
慣例開示）。
