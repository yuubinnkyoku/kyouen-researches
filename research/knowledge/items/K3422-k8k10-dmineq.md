---\nid: K3422
title: "DMIN-FINITE（(−h,h,0) 原始三点点組の帯ごと完全分類・平方差帰着の一般化）+ KERNEL-DMIN-EQ（h∈{4..24} で証明: 各帯に kernel 側 k=3・D=h クラスが存在し minKerD=h がちょうど成立）+ DMIN-DICHOTOMY（h∈{2,3} では (−h,h,0) の k=3 クラスは全称的に存在しない・h=2 は新規）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- difference-of-squares
- parity
aliases:
- DMIN-FINITE (proved, universal per band): for each fixed h >= 2 the primitive (-h,h,0) triples are FINITE and completely classified. Main case (corr+, q = 2nd y-point) reduces to the difference-of-squares equation (2m^2 g + h^2(6m - 8h^2))^2 - (2mhw)^2 = K_m with K_m = h^4(6m-8h^2)^2 - 4m^2 h^2(4m - 7h^2) > 0 (identically, since m <= h^2-1 < 7h^2/4), over m in {1..h^2-1} with h | gm, s = h + gm/h even, delta = g(h^2-m)/h, A_q = m tau - 2h^2 g - h^2, A_p = m tau - h^2, A_1 = A_q - 2h^2, y_q = s/2, y_1 = w/2, y_p = y_q + delta; all factor pairs of K_m (both signs) give the complete candidate list, filtered only by u >= h and primitivity. Subcase (corr-, delta <= h-1) is a finite grid (no solutions for h in {2..24}). Circle equations and shape (X=T, Dx=h, Dy=0, z=-h) are parametrization identities (machine-verified). Generalizes K3421's h=3 reduction R1-R7.
- KERNEL-DMIN-EQ (proved for h in {4..24}, K3419's conjecture): every band h in {4..24} (q0 = 2h in {8..48}) has a kernel-side k=3 class with D = h (witnesses from the complete enumeration, no M cap). Combined with KERNEL-DMIN (K3419, D >= h): minKerD = h EXACTLY at all 21 bands. h in {13..24} (q0 in {26..48}) was unexplored even by census. Min k3 witnesses: h=13: 2,079,559,348,325; h=14: 321,146,345; h=15: 28,600,741; h=16: 560,710,585; h=17: 459,715,385; h=18: 488,975,494,657; h=19: 2,657,658,977; h=20: 3,141,344,609; h=21: 1,628,138,005; h=22: 1,236,216,217; h=23: 310,819,925 (11 k3 witnesses); h=24: 91,533,277,225. New beyond-1e9 witnesses also at h in {8,9,10} (e.g. h=10: 4,257,064,349,289,089).
- DMIN-DICHOTOMY (proved, universal): at h in {2,3} NO k=3 (-h,h,0) class exists at any M. h=3 reproduces K3421 exactly (5 mirror-pair candidates, all k >= 4). h=2 (q0=4, NEW): 4 mirror-pair candidates M = 2465 (k=4), 678,625 (k=8), 877,825 (k=12), 8,181,025 (k=6), all k >= 4, so (-2,2,0) is impossible as a k=3 class at any M. Hence KERNEL-DMIN's bound D >= h is sharp at h in {4..24} and NOT sharp at h in {2,3} (at q0=4, K3405's D >= 6 is stronger anyway). h >= 25 remains OPEN.
relations:
- type: depends_on
  target: K3418
  note: EQ-GAP2-GEN（Dx ≡ 0 mod h）と低帯域 witness・census 手法が前提。h∈{4..12} の最小 witness は K3418/K3419 census と同一を回帰確認
- type: depends_on
  target: K3419
  note: KERNEL-DMIN（D ≥ h）が上界側と合わせて minKerD=h の「ちょうど」を与える。本 item は K3419 の予想 KERNEL-DMIN-EQ を h∈{4..24} で解決
- type: depends_on
  target: K3421
  note: h=3 の帰着 R1–R7 を一般 h に拡張した帰着が本体。h=3 の 5 候補を一般パラメータ化で完全再現
- type: related
  target: K3405
  note: h=2（q0=4）の非 sharp 性は K3405 KERNEL-Q4-D6（D ≥ 6）と整合（(−2,2,0) は如何なる M でも k=3 不可の全称証明を新規に追加）
- type: related
  target: K3423
  note: 分類パラメータ化に GAP-FAM 族恒等式（FAM-IDENTITY: A_q = h²−uv・M = (u²+h²)(v²+h²)）が埋め込まれていることが判明し、族の必要性（FAM-NEC）が確定。本 item の次課題 (2) は K3423 で解決
- type: related
  target: K3424
  note: classSize スキャン上限により k3 名簿が過小計数だったことが判明し、FAST-CLASS で訂正（72→87）+ h ∈ {25..30} に拡大。本 item の定理はすべて存続
artifacts:
- path: research/experiments/k8k10-dmineq-1035z-20261226/README.md
  role: experiment-report
  note: 定理 3 本の陳述・帰着の骨格・witness 表（h=2..24 全帯）・検証 3 種・エピステミック区分・h≥25 は OPEN と明記
- path: research/experiments/k8k10-dmineq-1035z-20261226/scripts/dmineq.js
  role: verification
  note: 完全分類検証器（sweep/class/regress/bf の 4 モード・BigInt・決定的）
- path: research/experiments/k8k10-dmineq-1035z-20261226/outputs/sweep-13-24.json
  role: data
  note: 新帯域 h∈{13..24} の完全分類（各帯の k3 M 全リスト）
- path: research/experiments/k8k10-dmineq-1035z-20261226/outputs/bf-1e9-all.json
  role: data
  note: 独立 bruteforce 21 帯統合 + 分類予言との完全一致判定 allMatch=true
- path: research/experiments/k8k10-dmineq-1035z-20261226/outputs/regress-2-12.json
  role: data
  note: h=2..12 回帰（K3421 の 5 候補完全一致・K3418/K3419 witness 再発見）
- path: research/experiments/k8k10-dmineq-1035z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256
scope: DMIN-FINITE は手帰着（恒等式は機械検証）+ 平方差方程式の有限完全列挙で、帯ごとの全称主張として厳密（M 上限なし）。KERNEL-DMIN-EQ は h∈{4..24} の完全列挙 witness による全称的存在証明。DMIN-DICHOTOMY の h∈{2,3} 非存在も完全列挙による全称主張。h ≥ 25 は OPEN（拡張は原理的に可能だが未実施・一般 h 構成も未解決）。bf 1e9 は独立確認であり全称主張の根拠ではない。決定性は別 cwd 再実行で byte-identical。11×11 空盤は UNKNOWN 不変・verdicts 不消費（repo checkout なし・慣例開示）
evidence: 一般化帰着（K3421 R1–R7 の h 一般化・恒等式機械検証）+ 帯ごと完全列挙（h=2..24・候補総数 485 鏡像ペア）+ witness 87 k3（h∈{4..24} 全 21 帯で ≥1・公表時は 72 と過小計数→K3424 で訂正）+ 独立 bruteforce 21 帯 M≤1e9 予言完全一致（allMatch=true）+ census 計数 9 帯正確一致（鏡像 2 倍が K3418/K3419 計数と一致）+ K3421 h=3 完全再現 + 決定性 byte-identical
---

# K3422: (−h,h,0) 形の完全分類と KERNEL-DMIN-EQ の解決（h ∈ {4..24}）

## 概要

K3421 が q0 = 6（h = 3）で確立した平方差帰着を一般 h に拡張し、
kernel 形 (−h,h,0)（X=T, Dx=h, Dy=0, z=−h）の原始三点点組が
**各帯で有限個しか存在せず、1 本の平方差方程式の全因数対列挙で
完全分類される**ことを示した（DMIN-FINITE）。

これを h = 2..24 の全 23 帯で実行した結果:

1. **KERNEL-DMIN-EQ（K3419 の予想）は h ∈ {4..24} で解決**。
   全 21 帯で k = 3 witness が存在し、KERNEL-DMIN（D ≥ h）と合わせ
   minKerD = h がちょうど成立。h ∈ {13..24} は census 未探索の
   新領域（最小 witness は h=15 の 28,600,741 から h=18 の
   488,975,494,657 まで帯により大きく変動）。
2. **h ∈ {2,3} では (−h,h,0) の k=3 クラスは如何なる M でも存在しない**
   （DMIN-DICHOTOMY）。h=3 は K3421 の再現、h=2 は新規の全称非存在
   （候補 4 組は M = 2465 (k=4)・678,625 (k=8)・877,825 (k=12)・
   8,181,025 (k=6) といずれも k ≥ 4）。

したがって KERNEL-DMIN の下界 D ≥ h の sharpness は
h ∈ {4..24} で成立・h ∈ {2,3} で不成立と二分される。
h ≥ 25 は OPEN。

## 主場合の帰着（一般 h）

パラメータは m ∈ {1,…,h²−1}・g（h | gm）・s = h + gm/h（偶数）で

- δ = g(h²−m)/h、τ = g+1（s = hτ − δ）
- A_q = mτ − 2h²g − h²、A_p = mτ − h²、A_1 = A_q − 2h²
- y_q = s/2、y_1 = w/2、y_p = y_q + δ

2 点・p 点の円方程式から w が消去され、平方差方程式

```
(2m²g + h²(6m − 8h²))² − (2mhw)² = K_m
K_m = h⁴(6m − 8h²)² − 4m²h²(4m − 7h²)
```

ただ 1 本に帰着する。K_m > 0 は m ≤ h²−1 < 7h²/4 で恒等的なので
因数対列挙は常に有限。フィルタは u = y_q − y_1 ≥ h と原始性のみで、
円方程式・形状条件はパラメータ化の恒等式（機械検証済み）。
副場合（相関−・δ ≤ h−1）は有限グリッドで h ≤ 24 では解なし。

## 検証

1. **回帰（h=2..12）**: h=3 で K3421 の 5 候補と完全一致。h=4..12 で
   K3418/K3419 census witness を k=3 として再発見。
2. **独立 bruteforce（21 帯・M ≤ 1e9）**: 分類の予言と完全一致
   （allMatch=true）。h=23 は 7 件・h=13,18,19,20,21,22,24 は 0 件の
   予言どおり。bf の k3 計数×2 が K3418/K3419 census 計数と 9 帯
   すべてで正確一致（例: q0=8: 595,862×2 = 1,191,724）。
3. **決定性**: 別 cwd 再実行で byte-identical。環境リセットを
   挟んでも再現一致。

## 未解決（次課題）

- h ≥ 25 への拡張: h ∈ {25..30} は K3424 で解決（全帯で k3 witness 存在・
  KERNEL-DMIN-EQ は h ∈ {4..30} の 27 帯で証明済み・k3 名簿も 87 に訂正）。
  h ≥ 31 は OPEN。
- witness の (t,b) 族的構造: K3423 で解決（FAM-IDENTITY・FAM-NEC。
  分類の全候補が GAP-FAM 族インスタンスであることが恒等式で証明され、
  (t,b) = (v,−u) が明示的な分解。族は (−h,h,0) 形に対して
  ちょうど正しいクラス）。残るのは (u,v) 座標での k=3 条件の特徴付け。
- 一般 h に対する KERNEL-DMIN-EQ の構成的証明（予想は h ≥ 4 全称）。
