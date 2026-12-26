---
id: K3411
title: "KERNEL-D11-SCAN（有限計算）+ FAM-KILL-D11-SHARP（witness で証明）+ 予想 KERNEL-Q4-D11・DX-4MOD8: q0=4 kernel 側 k=3 クラス 222,804 類（p⁵/p⁶ p≤400・pq²/p²q |m|,|n|,|r|,|s|≤24・両 w0x）の D スペクトラム完全スキャンで最小 D = 11（D ∈ {6..10} は 0 件）・D=11 は M=6929=41·13² のみで達成（witness: w0x=1, pts [(−18,10),(−16,13),(6,20)], Dx=2, Dy=0, z=−11, D=−z・各点 (4x−w0x)²+(4y)²=6929・p²q rep (p=13,q=41) も同一点集合）⟹ K3395 FAM-KILL-D11 の 11 は sharp。Dx ヒストグラムは全値偶数で mod 8 分布 {0: 137284, 2: 42252, 4: 0, 6: 43268}: **Dx ≡ 4 (mod 8) が 0 件**（4,12,…,348 の全 44 候補不在・隣接値は密集）⟹ 予想 KERNEL-Q4-D11（kernel 側 D ≥ 11・K3405 KERNEL-Q4-D6 の強化）と予想 DX-4MOD8（kernel 側 Dx ≢ 4 mod 8・DX4-IMPOSSIBLE の一般化）を提唱"
kind: computation
status: computed
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- parity
- conjecture
aliases:
- KERNEL-D11-SCAN (finite computation, q0 = 4, k = 3, all-split): full D-spectrum scan over 476,368 k=3 classes (p^5: 60, p^6: 148, p*q^2: 238,080, p^2*q: 238,080; p <= 400 for p^5/p^6, |m|,|n|,|r|,|s| <= 24 for p*q^2/p^2*q, both w0x in {1,3}): kernel side (Dx > 0) 222,804 classes, endpoint side 253,564. Kernel min D = 11; ZERO kernel classes with D in {6,7,8,9,10}. Endpoint min D = 4 (witness M = 425 = 17*5^2, w0x = 1, pts [(-3,4),(-1,5),(5,2)], D = 4, Dx = 0, Dy = 3: the known B2 endpoint shape (2,0,3)@M=425; each pt satisfies (4x-1)^2+(4y)^2 = 425). Per-Dx min D (Dx <= 60): 2->11, 6->30, 8->78, 10->13, 14->17, 16->22, 18->21, 22->25, 24->34, 26->81, 30->33, 32->52, 34->43, 38->41, 40->50, 42->68, 46->55, 48->54, 50->108, 54->219, 56->86, 58->120 (pattern minD = Dx+3 for Dx in {10,14,18,22}; scan-min of the Dx >= 6 regime is 13 at Dx = 10). Dx spectrum: all realized Dx even (consistent with EQ-GAP2, K3328), mod-8 histogram {0: 137284, 2: 42252, 4: 0, 6: 43268}: Dx = 4 (mod 8) occurs for ZERO of 222,804 kernel classes; all 44 candidate values 4, 12, ..., 348 absent while neighboring 2/6 mod 8 and 0 mod 8 values are dense.
- FAM-KILL-D11-SHARP (proved by witness): the bound 11 of FAM-KILL-D11 (K3395: q0 = 4, Dx = 2 ⟹ D = -z >= 11) is attained. Witness M = 6929 = 41*13^2 = 13^2*41 (pq^2 rep: p = 41 = 5^2+4^2, q = 13 = 3^2+2^2, family q = t^2+4 with t = 3), w0x = 1, pts [(-18,10),(-16,13),(6,20)]: X = 24, T = 33, bb = [-8,-3,26], aa = [-28,-29,-14], D = 66-55 = 11, Dx = 2, Dy = 0, z = -11 = -D (K3320 identity D = -z confirmed). Independent checks: each pt satisfies (4x-w0x)^2+(4y)^2 = 6929 (norm-form rep check, 24/24 across all 8 stored witnesses), D/Dx/Dy/z hand-recomputed; the p^2*q rep (p = 13, q = 41) generates the same point sets (same M). In the scan, D = 11 occurs ONLY at M = 6929 (256 parameter-classes = 128 pq^2 + 128 p^2*q; geometrically 2 classes for w0x in {1,3}, the w0x = 3 frame being pts [(-5,20),(17,13),(19,10)]).
- KERNEL-Q4-D11 (conjecture, OPEN): every q0 = 4 kernel-side (Dx > 0) k = 3 class has D >= 11, strengthening KERNEL-Q4-D6 (K3405: D >= 6). Evidence: 222,804 scanned kernel classes, min D = 11, none in {6..10}. The Dx = 2 side is proved (FAM-KILL-D11); the open part is Dx >= 6 (scan-min 13 at Dx = 10; Dx in {6,8} have scan-min 30/78).
- DX-4MOD8 (conjecture, OPEN): no q0 = 4 kernel-side k = 3 class has Dx = 4 (mod 8). The Dx = 4 case is proved (K3405 DX4-IMPOSSIBLE); the general values 12, 20, ... are observed absent (0 of 222,804 scanned classes, all 44 candidates 4..348 absent). Consequence if proved: the Dx spectrum of the kernel side reduces to 0/2/6 (mod 8), constraining the Dx >= 6 analysis of KERNEL-Q4-D11.
relations:
- type: depends_on
  target: K3395
  note: FAM-KILL-D11（Dx=2 ⟹ D = −z ≥ 11）が sharp になった。D の公式・analyze() は K3395 キット k3gap8.js と同一ロジック
- type: depends_on
  target: K3405
  note: KERNEL-Q4-D6（kernel 側 D ≥ 6）が本スキャンの動機。DX4-IMPOSSIBLE により Dx=4 は証明済み不可能（mod-8 観察の既知部分）。スキャンは D ∈ {6..10} 不在で D ≥ 6 と整合
- type: related
  target: K3328
  note: EQ-GAP2（Dx 偶数）が Dx スペクトラムの偶数性の既知部分。EQ-LEQ5 が D ≤ 5 ⟹ Dx ∈ {2,4} の帰着枠
artifacts:
- path: research/experiments/k3d6sharp-0825z-20261226/README.md
  role: experiment-report
  note: KERNEL-D11-SCAN + FAM-KILL-D11-SHARP + 2 予想の全文書（witness の手再計算・per-Dx 表・mod-8 表・エピステミック区分）
- path: research/experiments/k3d6sharp-0825z-20261226/scripts/d6sharp.js
  role: verification
  note: 決定的スキャナ（4 all-split M 型・両 w0x・kernel/端点の D・Dx・Dy 集計・ヒストグラム・witness 格納・stdlib のみ）
- path: research/experiments/k3d6sharp-0825z-20261226/outputs/d6sharp-400-24.json
  role: data
  note: スキャン結果（476,368 クラス・kernel 222,804・minD 11・Dx/D ヒストグラム・per-Dx minD・witness 8+8）
- path: research/experiments/k3d6sharp-0825z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
scope: KERNEL-D11-SCAN は有限計算（p ≤ 400・B = 24・範囲外に外挿しない）。FAM-KILL-D11-SHARP は witness による証明済み存在命題。KERNEL-Q4-D11・DX-4MOD8 は予想（全称主張しない）。機械検証は決定的（別 cwd 再実行で byte-identical・stdlib のみ）。formReps/classPointsFromReps/analyze は K3395 キット k3gap8.js と同一ロジック。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 決定的機械スキャン（476,368 k=3 クラス・kernel 222,804 で minD 11・D ∈ {6..10} 0 件・Dx ≡ 4 mod 8 は 0 件）+ witness の独立検証（norm-form 24/24・D/Dx/Dy/z 手再計算・D = −z 確認）+ 決定性（別 cwd 再実行 byte-identical）
---

# K3411: kernel 側 D スペクトラムと FAM-KILL-D11 の sharpness

> 改番注記: 本項目は旧番号 K3407 として 2026-12-26 0826Z に出版後、0645z レーンの
> K63-M6ORBIT との同時出版衝突（相手 kit 01628b79 08:25:43Z・当レーン
> 0f6f6288 08:26:14Z・31 秒差のレース）のため 0838Z に K3411 へ改番した
> （後着改番規約に基づく自側解消・K3407 は K63-M6ORBIT が継続使用）。

## 動機

K3405 KERNEL-Q4-D6（q0 = 4・kernel 側・D ≥ 6）の後、D = 6 が
実際に起こるか・D ∈ {6..10} は存在するか・Dx に mod-8 構造は
ないかを全 all-split M 型で機械的に調べた。

## FAM-KILL-D11-SHARP〔証明済み・witness〕

M = 6929 = 41·13²（族 q = t²+4 の t = 3）・w0x = 1:

```
pts = [(−18,10), (−16,13), (6,20)]
D = 11, Dx = 2, Dy = 0, z = −11 (D = −z)
```

各点 (4x−1)²+(4y)² = 6929（norm-form 検査 24/24）・D/Dx/Dy/z
手再計算済み。p²q rep（p=13, q=41）も同一点集合。scan 内で
D = 11 はこの M のみ（256 パラメータクラス・幾何学的には
w0x ∈ {1,3} の 2 クラス）。∎（存在命題）

## KERNEL-D11-SCAN〔有限計算〕

476,368 k=3 クラス（p⁵ 60・p⁶ 148・pq² 238,080・p²q 238,080）の
kernel 側 222,804 クラスで:

- 最小 D = 11（上記 witness）・**D ∈ {6..10} は 0 件**。
- per-Dx 最小 D: Dx=2→11, 6→30, 8→78, 10→13, 14→17, 16→22,
  18→21, 22→25, 24→34, 26→81, 30→33, 32→52, 34→43, 38→41,
  40→50, 42→68, 46→55, 48→54, 50→108, 54→219, 56→86, 58→120。
- 端点側最小 D = 4（B2 端点形 (2,0,3)@M=425・census violator と同一）。

## Dx mod 8〔有限計算〕

全実現 Dx 偶数（EQ-GAP2 と整合）。mod 8 分布
{0: 137,284, 2: 42,252, **4: 0**, 6: 43,268}。
4, 12, ..., 348 の全 44 候補が不在。

## 予想〔OPEN・全称主張しない〕

1. **KERNEL-Q4-D11**: q0 = 4 kernel 側 k = 3 は D ≥ 11
   （Dx = 2 側は FAM-KILL-D11 で証明済み・Dx ≥ 6 側が開問題）。
2. **DX-4MOD8**: q0 = 4 kernel 側 k = 3 は Dx ≢ 4 (mod 8)
   （Dx = 4 は K3405 で証明済み・一般値は観察のみ）。

## エピステミック状態

FAM-KILL-D11-SHARP は証明済み（witness）。KERNEL-D11-SCAN と
mod-8 観察は有限計算（p ≤ 400・B = 24）。2 予想は未証明。
機械検証は決定的（別 cwd 再実行 byte-identical・stdlib のみ）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py
未実施（repo checkout なし・慣例開示）。
