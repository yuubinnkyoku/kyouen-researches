---
id: K3326
title: "偶数 q0 レジームの発見と K3-RED 不等式の類レベル否認（EXIST-EQ・EQ-NEG・EQ-0/EQ-2/EQ-4・L-PAR-NEG・E-FULL-ODD）: k=3 type d 類空間は EQ-0（偶数 q0 ⟹ M ≡ 1 (mod 4)）により (i) M ≡ 1 (mod 4) & q0 奇（奇数帯・D ≥ 6 は K3325 で全称成立）・(ii) M ≡ 1 (mod 4) & q0 偶（**新レジーム**・M ≤ 1e7 で 70,364 類・**K3-RED 不等式 D ≥ 6 は否認**: D=4 違反 6 類 + D=5 違反 4 類・z 奇数 41,768 類 (59%) で L-PAR 崩壊・B1–B4 の外の形 (−5,5,0)/(−5,4,0) が実在）・(iii) M 偶 & q0 奇（repo 偶数帯・D ≥ 6 は K3327 で証明済）の3レジームに完全分解。EQ-2: q0=2 では k = 2×非軸ペア数（常に偶数）⟹ k=3 不可能。EQ-4: q0=4 では M ≡ 5 (mod 8) ⟹ 両類空・M ≡ 1 (mod 8) ⟹ 両鏡映類とも k = 非軸ペア数 ⟹ k=3 ⟺ ペア数 3。従来 census（K3318/K3320/K3322）の q0 ループは奇数刻みで偶数 q0 を一度も数えていなかった"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- counterexample
aliases:
- EXIST-EQ (finite census, complete): even-q0 k=3 type d classes EXIST at a scale comparable to the odd band. Verbatim k3Classes enumeration (K3320 k3d_analysis.js) with the q0 loop extended from odd-only to all q0 in 2..48, M <= 1e7 (M = 1 mod 4 loop, which EQ-0 shows covers every even-q0 class): 141,318 classes total = 70,954 odd-q0 (exactly K3320's published k3d-odd.json count - verbatim-port cross-check) + 70,364 even-q0 across every even q0 in 4..48 (q0=2 impossible by EQ-2). The previous censuses (K3318/K3320/K3322) looped q0 = 3; q0 += 2 and never enumerated a single even-q0 class.
- EQ-0 (proved, universal): even q0 forces w0x odd, hence q0*x - w0x is odd, so M = (q0x-w0x)^2 + (q0y)^2 = 1 (mod 4). Consequences: (a) the M = 1 (mod 4) census loop covers ALL even-q0 classes with no gap; (b) M even forces q0 odd; (c) the k=3 type d class space splits into exactly three regimes: (i) M = 1 (mod 4) & q0 odd [repo odd band: D >= 6 PROVED, K3325 chain, minD 6 tight at M=325], (ii) M = 1 (mod 4) & q0 even [this item: inequality FALSE], (iii) M even & q0 odd [repo even band: D >= 6 PROVED by K3327]. M = 3 (mod 4) is not a sum of two squares, so no classes. The decomposition is complete.
- EQ-2 (proved, universal): at q0 = 2 (w0x = 1), each non-axis representation pair {o,e} of M (o odd, e even, e > 0) contributes exactly the two upper-arc points ((1+o)/2, e/2) and ((1-o)/2, e/2), both to the single class kx = 1 (gcd(kx,2) = 1); axis pairs (e = 0) contribute nothing. Hence k = 2*(#non-axis pairs) is always EVEN and k = 3 is IMPOSSIBLE at q0 = 2. Machine-checked on all q0=2 classes of every M <= 1e7 in the loop (0 failures).
- EQ-4 (proved, universal): at q0 = 4 (w0x in {1,3}), a pair {o,e} contributes iff e = 0 (mod 4). If M = 5 (mod 8) then e^2 = M - o^2 = 4 (mod 16), never a square, so BOTH mirror classes are empty. If M = 1 (mod 8) then o^2 = M (mod 16) is forced (the alternative e^2 = 8 (mod 16) is not a square mod 16), so every non-axis pair contributes exactly one point to each of the two mirror classes (exactly one of +-o has the residue -w0x mod 4 for each w0x in {1,3}); hence k = #non-axis pairs for BOTH classes and k = 3 iff exactly 3 non-axis pairs (M = p^2 q / p^5 type with representation-pair count 3 and M = 1 (mod 8)). Machine-checked on all M <= 1e7 (0 failures). The M=425 counterexample has exactly the 3 pairs {20,5}, {19,8}, {16,13}.
- EQ-NEG (counterexample, class level, complete for M <= 1e7, q0 <= 48): the K3-RED inequality D >= 6 is FALSE on the even-q0 band. Exactly 10 violator classes (5 M-values x 2 mirror classes), each independently verified by exact integer arithmetic plus brute-force re-enumeration of the full class (k3evenq0-verify.py, 10/10 PASS): M=425 = 5^2*17 (q0=4, D=4, (z,Dx,Dy)=(2,0,3) - the B2 endpoint shape; shows ENDPT's N5 q0-odd hypothesis is essential: XGAP fails since 4 does not divide g1=6 or g2=2, and ME holds with d=2 and center 3/4 legitimate), M=12325 = 5^2*17*29 (q0=6, D=4, (-4,3,0) - the B4 kernel shape; Q3-C only forces q0 | 2g = 6, which q0=6 satisfies - K3321's q0=3 forcing needs q0 odd), M=166225 = 5^2*61*109 (q0=8, D=4, (-4,4,0)), M=331409 = 13^2*37*53 (q0=10, D=5, (-5,5,0) - z ODD), M=9968425 = 5^2*373*1069 (q0=8, D=5, (-5,4,0) - z ODD). Violations occur only at q0 in {4,6,8,10}; every even q0 >= 12 has viol=0 (minD 7 at q0=12, 8 at q0=14, 9 at q0=16). Unlike TRIPLE-NEG (K3320), these are genuine exactly-3 classes: the universal form of the K3-RED inequality is refuted at class level.
- L-PAR-NEG (scope correction to K3320): K3320's L-PAR (z even) silently requires q0 odd. Mod 2 of the class equation (q0x-w0x)^2 + (q0y)^2 = M gives the point-parity constraint q0*(x+y) = M + w0x (mod 2) only when q0 is odd (then all endpoints share parity and z = u_p - v_q is even); for even q0 it degenerates to M = w0x (mod 2), the same as EQ-0, with no constraint on the points. On the even-q0 band 41,768 of 70,364 classes (59%) have ODD z (e.g. M=1025, q0=4, z=7, D=7). Hence K3320's reduction "D < 6 iff bad configs B1-B4" is proved for q0 odd only; on even q0 the D < 6 shape space extends beyond B1-B4 (the shapes (-5,5,0) and (-5,4,0) with D=5 exist). The deficit identity D = 2*max(Dy, Dx+z) - z remains universal (0 failures on all 141,318 classes including even-q0). No published theorem is invalidated: K3321/K3322/K3324/K3325 all work within q0 odd.
- E-FULL-ODD (finite census, full population, closes a coverage gap): the previous numeric checks E-XGAP (K3322: "all 2510 q0=3 k=3 classes M<=1e6") and E-ENDPT (K3324: "20,434 classes M<=1e7") enumerated only the M = p^2 q kernel subfamily with p = 5 (mod 12), q = 1 (mod 12) (their generator scripts' prime loops). The full q0=3 population at M <= 1e6 is 3,140 classes (independently confirmed by a from-scratch Python enumeration); the missing 630 are the p = 1 (mod 12) family and the p^5 family (e.g. 5^5 = 3125, 13^5 = 371293), which by AO also carry q0=3 k=3 classes. This item's census covers the FULL population with no factorization restriction: all 70,954 odd-band classes M <= 1e7 have D >= 6 (viol=0, minD=6 tight at M=325) and every pairwise x-distance is a multiple of q0 (xgapFail=0). The universal theorems (XGAP, the K3321/K3324 exclusions, K3325 ENDPT) are hand proofs and were never affected; only the numeric-check coverage descriptions in the K3322/K3324 messages overstated ("all ... classes") what was enumerated.
relations:
- type: depends_on
  target: K3320
  note: D・z・D_x・D_y・恒等式・L-PAR・B1–B4 表の定義を継承。L-PAR のスコープ（q0 奇）を訂正し、B1–B4 還元の適用範囲を限定
- type: related
  target: K3318
  note: K3-RED 不等式の定義元。その全称形は本項目の反例で否認され、K3-RED-FINAL（D ≥ 6 ⟺ q0 奇・K3325 + K3327）が正しい定式化
- type: related
  target: K3325
  note: K3-RED-ODD（奇数帯 D ≥ 6）のチェーンは影響なし。反例 M=425 (2,0,3) は ENDPT の N5（q0 奇）仮説が本質的であることを示す実例
- type: related
  target: K3322
  note: XGAP は q0 奇のみ。E-XGAP のカバレージギャップ（カーネル部分族のみ）を E-FULL-ODD が全数で閉じた
- type: related
  target: K3321
  note: B4 (−4,3,0) 違反 (q0=6) は Q3-C の q0|2g が q0=6 で自明に満たされることを示し、q0=3 強制の q0 奇依存を実例化
- type: related
  target: K2569
  note: Lemma CD の k=3 制限（= K3-RED 不等式）は q0 奇で成立（奇数帯 K3325・M 偶帯 K3327）・q0 偶で不成立、と二分法（K3-RED-FINAL）として決着
- type: related
  target: K3327
  note: レジーム (iii)（M 偶 & q0 奇）の D ≥ 6 を証明。本項目の反例（q0 偶）と合わせて K3-RED-FINAL（D ≥ 6 ⟺ q0 奇）で K3-RED プログラムを決着
artifacts:
- path: research/experiments/k3evenq0-0240z-20261226/README.md
  role: experiment-report
  note: 3 レジーム分解・EQ-0/2/4 証明・反例表・L-PAR 訂正・census 設計の全文書
- path: research/experiments/k3evenq0-0240z-20261226/scripts/k3evenq0.js
  role: computation
  note: census 本体。k3Classes 逐語移植 + q0 全レベル化 + XGAP 検査（奇数 q0）+ z 奇数統計（偶数 q0）+ EQ-2/EQ-4 機械確認
- path: research/experiments/k3evenq0-0240z-20261226/scripts/k3evenq0-verify.py
  role: computation
  note: 独立検証器（Python・厳密整数演算・brute-force 全解列挙で k=3 を確認・反例 10/10 PASS）
- path: research/experiments/k3evenq0-0240z-20261226/outputs/k3evenq0-census.json
  role: data
  note: census 集計（M ≤ 1e7・q0 ≤ 48・141,318 類・idfail 0・xgapFail 0・違反 10 類の全明細つき）
- path: research/experiments/k3evenq0-0240z-20261226/outputs/k3evenq0-verify.log
  role: data
  note: 検証器出力（10/10 PASS・EQ-2/EQ-4 標本 PASS・exit 0）
scope: EQ-0/EQ-2/EQ-4 は全称・初等証明（機械確認付き）。EQ-NEG は決定的全数 census（M ≤ 1e7・q0 ≤ 48・M ≡ 1 (mod 4) ループは EQ-0 により偶数 q0 を素通しなくカバー）による有限完全反例で、K3-RED 不等式の全称形（すべての k=3 type d 類で D ≥ 6）の否認として十分（正規の exactly-3 類での反例）。EXIST-EQ・E-FULL-ODD は有限観測（ただし列挙は全数・因数分解制限なし）。レジーム (iii)（M 偶 & q0 奇）は K3327 で D ≥ 6 が証明済み。恒等式は全称のまま
evidence: 手証明（EQ-0/EQ-2/EQ-4）+ 決定的全数 census（k3Classes 逐語移植・q0 ループ拡張・8 秒）+ 独立 Python 検証器（厳密整数演算・brute-force・反例全件 PASS）+ K3320 k3d-odd.json の 70,954 との厳密一致交差検証 + q0=3 全数の独立 Python 全列挙一致（3,140）・決定的
---

# K3326: 偶数 q0 レジームの発見と K3-RED 不等式の否認

## 発見

K3318/K3320/K3322 の census コード（k3Classes）の q0 ループは
`for (q0 = 3; q0 <= Q0MAX; q0 += 2)` と**奇数刻み**であり、偶数 q0 の
k=3 type d 類は一度も列挙されていなかった。K3322 の「even band = q0 even」
という注記は 2 つのレジーム（M 偶 & q0 奇 vs q0 偶）の混同だった。
同一の列挙ロジックで q0 ループのみ 2..48 に拡張したところ、
**偶数 q0 の k=3 類は奇数帯と同規模で存在し、うち 10 類が D < 6** だった。

## 3 レジーム分解（EQ-0・証明）

類方程式: 中心 c = w0x/q0（既約・0 < c < 1）・半径² M/q0² 上の
3 格子点 ⟺ (q0·x − w0x)² + (q0·y)² = M の y > 0 解。

**EQ-0**: q0 偶 ⟹ gcd(w0x,q0)=1 より w0x 奇 ⟹ q0·x − w0x 奇 ⟹
(q0x−w0x)² ≡ 1 (mod 4)・(q0y)² ≡ 0 (mod 4) ⟹ **M ≡ 1 (mod 4)**。

- M ≡ 3 (mod 4) は二平方和でない ⟹ 類なし。
- M 偶 ⟹ q0 奇（対偶）。
- よって M ≡ 1 (mod 4) 刻みの census は偶数 q0 を素通しなくカバーする。

> **分解**: k=3 type d 類空間 = (i) M ≡ 1 (mod 4) & q0 奇 ∪
> (ii) M ≡ 1 (mod 4) & q0 偶 ∪ (iii) M 偶 & q0 奇（互いに排反・完全）。
> (i) は K3325 で D ≥ 6 全称成立。(ii) は本項目で**不等式否認**。
> (iii) は K3327 で D ≥ 6 が証明済み（L-ODDGAP・EVEN-REDUCE・census minD 10 は K3320 k3d-even.json 71,304 類と一致）。

## 構造補題（EQ-2・EQ-4・証明）

**EQ-2（q0 = 2）**: w0x = 1。M ≡ 1 (mod 4) の表現ペア {o,e}
（o 奇・e 偶）のうち e > 0 のものは、上弧に 2 点
((1+o)/2, e/2), ((1−o)/2, e/2) を寄与し（2x−1 = ±o・2y = e）、
両者とも kx ≡ 1 (mod 2) で唯一の類に入る。e = 0 の軸ペアは y = 0 で
非寄与。よって **k = 2×非軸ペア数 ≡ 0 (mod 2)** で k=3 は不可能。

**EQ-4（q0 = 4）**: w0x ∈ {1,3}。類の点は (4x−w0x, 4y) = (A,B) が
M の表現で、A 奇・B ≡ 0 (mod 4)。よって表現ペア {o,e}
（o 奇・e 偶・o²+e² = M）の寄与条件は **e ≡ 0 (mod 4)**
（e ≡ 2 (mod 4) なら 4y = e が不可）。mod 16 で判定する
（奇平方 ≡ {1,9}・e ≡ 0 (mod 4) ⟺ e² ≡ 0 (mod 16)）:

- **M ≡ 5 (mod 8)**（M ≡ 5 or 13 (mod 16)）:
  e² = M − o² ≡ 4 (mod 16) が強制される（o² ≡ 1,9 と
  M ≡ 5,13 の組合せで e² ∈ {4,12,8} のうち平方は 4 のみ）。
  いずれも e² ≡ 4 (mod 16) ⟹ e ≡ 2 (mod 4) ⟹ **寄与ペアなし・両類空**。
- **M ≡ 1 (mod 8)**（M ≡ 1 or 9 (mod 16)）:
  o² ≡ M (mod 16) が強制（他方は e² ≡ 8 (mod 16) で非平方）。
  奇平方 ≡ {1,9} なのでこれは常に成立し e² ≡ 0 (mod 16) ⟹
  **全非軸ペアが e ≡ 0 (mod 4) を持ち寄与する**。
  各ペアの A = ±o のうちちょうど 1 つが各 w0x の要求
  A ≡ −w0x (mod 4)（−w0x ≡ 3 or 1）を満たす ⟹ 各鏡映類に
  ちょうど 1 点・**両類とも k = 非軸ペア数**。

よって q0=4 で k=3 ⟺ M ≡ 1 (mod 8) かつ非軸ペア数 = 3
（M = p²q/p⁵ 型・表現ペア数 3）。M=425 = 5²·17 は
ペア {20,5},{19,8},{16,13} のちょうど 3 つで、425 ≡ 1 (mod 8) ✓。

機械確認: M ≤ 10⁷ の全 M ≡ 1 (mod 4) で q0=2・q0=4 の補題は
0 失敗（k3evenq0.js の q02LemmaFail/q04LemmaFail）。

## 反例（EQ-NEG・M ≤ 10⁷ 完全）

| M | 分解 | q0 | D | z | (D_x, D_y) | 点（kx=1 側） |
|---|---|---|---|---|---|---|
| 425 | 5²·17 | 4 | 4 | 2 | (0,3) | (2,5), (−4,2), (4,4) |
| 12325 | 5²·17·29 | 6 | 4 | −4 | (3,0) | (17,9), (−10,15), (14,13) |
| 166225 | 5²·61·109 | 8 | 4 | −4 | (4,0) | (51,3), (−17,48), (47,20) |
| 331409 | 13²·37·53 | 10 | 5 | −5 | (5,0) | (56,16), (−24,52), (51,28) |
| 9968425 | 5²·373·1069 | 8 | 5 | −5 | (4,0) | (395,15), (−53,391), (391,58) |

各 M で鏡映類（kx = q0−kx 側）も違反（計 10 類）。

**既存定理との整合**（すべて q0 奇を仮定しており矛盾しない）:

- M=425 は B2 端点形 (2,0,3)。ENDPT の N5 は q0 奇 ≥ 3 を要求。
  実際この類では g₁ = 6・g₂ = 2 で 4 | g が成立せず XGAP 不成立、
  ME は d = 2 で成立し中心 frac(4 + 2·6/16) = 3/4 は正当。
  **ENDPT の q0 奇仮説が本質的であることの実例**。
- M=12325 は B4 カーネル形 (−4,3,0)。Q3-C は弦方程式から q0 | 2g
  （g = 3）のみを強制し、q0=6 は 6 | 6 で満たす。K3321 の q0=3
  強制は「q0 奇 ⟹ q0 | g ⟹ q0 | 3」が本質。
- M=331409・M=9968425 は **z = −5（奇数）**で B1–B4 の外。
  L-PAR が偶数 q0 で崩壊する直接的実例（下記）。

違反は q0 ∈ {4,6,8,10} のみ。q0 ≥ 12 の偶数レベルは違反 0
（q0=12: minD 7・q0=14: 8・q0=16: 9・q0=48: 58）。
奇数 q0 は全レベル違反 0（q0=3: minD 6・q0=5: 12・q0=7: 8・…）。

## L-PAR-NEG（K3320 のスコープ訂正）

K3320 の L-PAR 導出は (q0·x − w0x)² + (q0·y)² ≡ M (mod 2) から
q0·(x+y) ≡ M + w0x (mod 2) を得るが、ここから「全端点 uᵢ ≡ M + w0x
(mod 2)」（⟹ z 偶数）が出るのは **q0 奇で割ったときのみ**。
q0 偶のとき mod 2 は M ≡ w0x (mod 2)（EQ-0 と同値）のみで
点のパリティは自由。実際、偶数 q0 帯 70,364 類中 **41,768 類 (59%)**
が z 奇数（例: M=1025, q0=4, z=7, D=7・M=6425, q0=4, z=8 以外の
多数例は k3evenq0-census.json の nearSample）。

よって K3320 の「D < 6 ⟺ bad config B1–B4」は **q0 奇のみで証明**。
偶数 q0 では D < 6 の形空間は B1–B4 を超える（(−5,5,0), (−5,4,0)）。
恒等式 D = 2max(D_y, D_x+z) − z は全 141,318 類（偶数 q0 含む）で
0 違反で**全称のまま**。K3321/K3322/K3324/K3325 はすべて q0 奇の
文脈で適用されており、既存の定理は影響を受けない。

## E-FULL-ODD（カバレージギャップの開示と閉鎖）

- K3322 の E-XGAP（「all 2510 q0=3 k=3 classes M<=1e6」）と
  K3324 の E-ENDPT（「20,434 classes M<=1e7」）の生成スクリプトは
  **p ≡ 5 (mod 12)・q ≡ 1 (mod 12) の M = p²q カーネル部分族のみ**を
  列挙していた。q0=3 の全数は M ≤ 10⁶ で **3,140 類**（独立 Python
  全列挙で一致）で、未カバーの 630 類は p ≡ 1 (mod 12) 族と p⁵ 族
  （5⁵ = 3125・13⁵ = 371293 等）。AO は M ≡ 1 (mod 3)・3∤M で
  ペア寄与を保証するため、これらの族にも q0=3 k=3 類が実在する。
- 本項目の census は因数分解制限なしの全数で、**奇数帯 70,954 類
  すべてが D ≥ 6**（違反 0・minD 6 は M=325 緊達）かつ
  **全 2 点間 x 距離が q0 の倍数**（xgapFail 0）を確認。
  E-XGAP/E-ENDPT の数値裏付けを全数に拡張して閉じた。
- K3322/K3324 のコミットメッセージの "all ... classes" は
  実際の列挙範囲（カーネル部分族）を過大記述していた。
  定理（XGAP・K3321・K3324 の全称排除）は手証明で無影響。

## 機械検証

- **census**（k3evenq0.js・M ≤ 10⁷・q0 ≤ 48・決定的・8 秒）:
  141,318 類（奇数 q0 70,954 = K3320 k3d-odd.json と厳密一致・
  偶数 q0 70,364）・idfail 0・xgapFail 0（奇数 q0 全類の
  2 点間 x 距離 q0 倍数）・q02/q04 補題 0 失敗・違反 10 類の
  全明細（点座標つき）。
- **独立検証器**（k3evenq0-verify.py・Python・厳密整数演算）:
  反例 10 類すべてで (a) 類方程式を満たす y > 0 の整数解の
  brute-force 全列挙がちょうど記録された 3 点（k=3 確認）、
  (b) K3320 定義の D・z・D_x・D_y の再計算一致、
  (c) 恒等式成立、(d) D < 6、(e) M ≡ 1 (mod 4)・q0 偶。
  10/10 PASS・EQ-2/EQ-4 標本検査 PASS・exit 0。
- **q0=3 全数の独立列挙**（Python・1e6）: 3,140 類で census と一致。

## エピステミック状態

EQ-0/EQ-2/EQ-4 は全称・初等証明。EQ-NEG は決定的全数 census による
有限完全反例で、**K3-RED 不等式の全称形の否認**として十分
（TRIPLE-NEG と違い exactly-3 の正規類）。正しい定式化は
「q0 奇 & M ≡ 1 (mod 4)（奇数帯）では D ≥ 6」（K3325・証明済）で
あり、偶数 q0 帯では偽、M 偶帯（q0 奇）は K3327 で D ≥ 6 が証明済み（K3-RED-FINAL: D ≥ 6 ⟺ q0 奇）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
