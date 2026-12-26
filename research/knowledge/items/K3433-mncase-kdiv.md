---
id: K3433
title: "CASEB-EMPTY（全称・初等: MN 系 m+n=(t+h)(b+h), mn=2h²tb の正の解はすべて Case A に限る・Case B は空的）+ K-DIV（全称・K-PARAM 予想の解決: 原始 (−h,h,0) 三点点組は k := (y2+y3)/h ∈ Z≥2, y3 = kh−y2, n = 2kh², m·k = tb, kscan 方程式を満たす・k = X/h = T/h は x-gap 法則で強制される正規化スパン）+ ROSTER-EXACT（K3432 の h∈{4..120} witness 名簿が過不足ない完全名簿に昇格・h∈{2,3}=0 は DMIN-DICHOTOMY の独立第二証明）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- difference-of-squares
- parity
- search-procedure
aliases:
- CASEB-EMPTY (proved, universal, elementary; valid over the reals): for h >= 1, t > h, b > 0 and positive (m, n) with m <= n solving m + n = (t+h)(b+h), mn = 2h^2*tb, necessarily m < 2h^2*t/(t+h) < 2h^2. Proof: the b-formula b*(2h^2*t - m(t+h)) = m*(h(t+h) - m) forces sign agreement; h(t+h) > 2h^2*t/(t+h) always ((t-h)^2 > 0), so the middle band 2h^2*t/(t+h) <= m <= h(t+h) has a sign mismatch (equality forces t = h), and Case B (m >= h(t+h)) yields n = 2h^2*tb/m < 2h*tb/(t+h) together with n >= (m+n)/2 = (t+h)(b+h)/2, whence (t+h)^2 < 4ht, i.e. (t-h)^2 < 0 — contradiction. Uses no integrality, primitivity, or class-size assumption.
- K-DIV (proved, universal; resolves the K-PARAM conjecture of K3432): every primitive (-h,h,0)-shaped triple (ANY class size >= 3, standard configuration of K3422/K3423/K3432 L1-L2) satisfies: (1) the master quadratic's roots are y3+ = (n - h(t+b))/(2h) and y3- = (m - h(t+b))/(2h), and y3- < 0 always (m < 2h^2 by CASEB-EMPTY, h(t+b) >= h(2h+3) > 2h^2), so exactly one non-negative root exists; (2) k := (y2+y3)/h is an integer, k >= 2 — because the x-spread X = (A1-A3)/(2h) = y2+y3 = T is a pairwise x-gap of a primitive class, so h | X by EQ-GAP2-GEN (K3418); k is the normalized span k = X/h = T/h; (3) y3 = k*h - y2; (4) n = 2h(y2+y3) = 2*k*h^2 and m*k = tb (so m | tb and k = tb/m — the K-PARAM conjecture, now universal); (5) the kscan equation ((k-1)t + kh)((k-1)b + kh) = k*h^2*(2k^2-2k+1) is a theorem. Corollary (B2+B3 congruence): B2 + B3 = 2h(y2+y3) is a multiple of 2h^2 for every primitive (-h,h,0) triple.
- ROSTER-EXACT (proved corollary; finite data upgraded to complete): with CASEB-EMPTY + CASEA-WINDOW (K3432), the published mscan (BCAP = 0, skippedBig = 0, 95,821 candidates fully verified) is a complete per-band enumeration; hence for every band h in {4..120} the kernel-side k = 3 classes with D = h are EXACTLY the published witness lists (per-band counts 1..45, total 1831; h in {4..24} sums to 87, matching the K3424-corrected roster band by band), and h in {2,3} has exactly 0 — an independent second proof of K3422 DMIN-DICHOTOMY via a different reduction route. D = h forces the shape (-h,h,0) uniquely (Dpred = 2h + z vs -z case analysis gives z = -h).
- K3432-NUMBER-FIX (finite-data correction): K3432's K-PARAM alias understated the observed ranges; the published JSON outputs are authoritative: k in [12, 254,811,235,736,709] and M in [166225, 50,349,362,748,952,274,791,773,017,908,154,716,225] (max witness h = 118, (t,b) = (3285951, 2159413966173)). The K3432 alias line is corrected in the same edit.
relations:
- type: depends_on
  target: K3432
  note: MN-REDUCE（master quadratic・根公式・(m,n) 系）・CASEA-WINDOW・1831 witness データと b-formula が前提。K3432 の予想 K-PARAM を全称解決し、Case B「未探索」を「空的」（全称）に確定
- type: depends_on
  target: K3418
  note: EQ-GAP2-GEN（原始類の x-gap ≡ 0 mod h）が K-DIV の機構そのもの（h | X = y2+y3 の強制）
- type: related
  target: K3422
  note: DMIN-FINITE（h∈{2..24} 完全分類・別経路）と ROSTER-EXACT の計数が帯ごと一致。h∈{2,3}=0 は DMIN-DICHOTOMY の独立第二証明
- type: related
  target: K3423
  note: FAM-NEC（標準配置の完全性）が K-DIV の前提。(u,v) 座標の k=3 特徴付けに k = X/h・y3 = kh−y2 が新入力
- type: related
  target: K3424
  note: K3424 訂正名簿 87（h∈{4..24}）と mscan 名簿の合計が完全一致（ROSTER-EXACT の回帰アンカー）
- type: related
  target: K3447
  note: K-DIV の k の完全 mod 4 合同特徴付け（h 奇 ⟺ k ≡ 0・h 偶 ⟺ k ≡ 1 mod 4）・kscan 方程式と MN 系の完全同値（KSCAN-EQUIV）・Family A の全解決（FAMA）を K3447 が供給。scope 行の k 下界記述は同項で更新
artifacts:
- path: research/experiments/mncase-1100z-20261226/README.md
  role: experiment-report
  note: 定理 2 本の証明全文・系・per-band 完全計数表・検証 5 種・エピステミック区分・次課題
- path: research/experiments/mncase-1100z-20261226/scripts/mncase.js
  role: verification
  note: wit（1831 witness 全件 19 項目 BigInt 検証）/box（CASEB-EMPTY 直接有限検査）検証器・決定的
- path: research/experiments/mncase-1100z-20261226/scripts/xcheck.js
  role: verification
  note: regress（mscan 再現比較）/gscanx（MN 帰着の独立完全性交差検査）比較器
- path: research/experiments/mncase-1100z-20261226/outputs/wit-1831.json
  role: data
  note: 1831/1831 PASS（kmin=12・kmax=254,811,235,736,709・0 fail）
- path: research/experiments/mncase-1100z-20261226/outputs/box-12-120-2000.json
  role: data
  note: CASEB-EMPTY 直接検査（1,318,283 候補・平方 disc 302 件全て Case A・違反 0）
- path: research/experiments/mncase-1100z-20261226/outputs/box-20-200-5000.json
  role: data
  note: 同・広域（9,273,825 候補・881 件全て Case A・違反 0）
- path: research/experiments/mncase-1100z-20261226/outputs/regress-mscan-4-12.json
  role: data
  note: 出版 ksolve.js mscan h=4..12 再現（9/9 バンド完全一致）
- path: research/experiments/mncase-1100z-20261226/outputs/gscan-xcheck-4-12.json
  role: data
  note: 構造仮定なし gscan とのボックス内完全一致（9/9 バンド・差 0）
- path: research/experiments/mncase-1100z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256
scope: CASEB-EMPTY と K-DIV は全称定理（手証明。前提は K3418 EQ-GAP2-GEN・K3422/K3423/K3432 の標準配置帰着・master identity・MN-REDUCE の各全称定理。恒等式・根公式は 1831 witness で機械確認。K-DIV はクラスサイズ 3 を仮定せず (−h,h,0) 原始三点点組すべてに適用可）。ROSTER-EXACT は全称系（完全列挙の根拠 = CASEB-EMPTY + CASEA-WINDOW + 出版時全 witness 完全検証。計数の有限データは JSON 出力が権威）。box・gscanx は有限計算（独立確認）で全称主張の根拠ではない。KERNEL-DMIN-EQ の全 h≥4 全称構成は OPEN（k は非有界・kscan 方程式 V_k = kh²(2k²−2k+1) の因数分解解析が次の道）。k の下界は全称確定: K3447 K-2ADIC + K3448 K-DIV-H（k = jh+1）により全 witness で k ≥ 12（k ≡ 2,3 mod 4 は大域不可能・k ≤ 11 は 27 対の完全列挙で全滅・最小 k=12 は Family A 帯 h=11 に構造特定）。決定性は再実行で byte-identical。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明 2 本（CASEB-EMPTY・K-DIV・初等）+ 1831/1831 witness 全件構造再検証（BigInt・19 項目・負根の全称確認を含む）+ CASEB-EMPTY 直接有限検査 2 ボックス（302+881 平方 disc 解全て Case A・違反 0）+ 出版 mscan 再現 9/9 + 構造仮定なし gscan 交差検査 9/9（差 0）+ K3424 名簿 87 との計数一致 + 決定性 byte-identical
---

# K3433: Case B の空洞化と K-PARAM の全称解決

## 概要

K3432 が残した 2 つの OPEN を初等論法で解決した。

1. **CASEB-EMPTY**: MN 系の正の解はすべて Case A（m < 2h²t/(t+h)）に
   ある。Case B・中間帯は空的。証明は b-formula の符号論法と
   4 行の不等式鎖 (t+h)² < 4ht → (t−h)² < 0 で、実数上で完結する。
2. **K-DIV（K-PARAM の解決）**: 原始 (−h,h,0) 三点点組の k := (y2+y3)/h
   は整数。これは X = T = y2+y3 が原始類の x-gap であり EQ-GAP2-GEN
   により h で割れる、という 1 行が機構。帰結として y3 = kh−y2・
   n = 2kh²・m·k = tb（m | tb・K-PARAM 予想の全称解決）・kscan 方程式
   ((k−1)t+kh)((k−1)b+kh) = kh²(2k²−2k+1) がすべて定理になる。
   k の正体は k = X/h = T/h（スパンの h 単位）。
3. **ROSTER-EXACT**: 上記 2 定理により K3432 の mscan（BCAP=0）が
   候補完全列挙であることが確定し、h ∈ {4..120} の各帯の
   kernel 側 D=h・k=3 クラスの出版名簿が**過不足なく完全**である。
   h ∈ {4..24} の合計 87 は K3424 訂正名簿と一致、h ∈ {2,3} = 0 は
   DMIN-DICHOTOMY の独立第二証明。

## CASEB-EMPTY の証明

MN 系から b を消去すると b·(2h²t − m(t+h)) = m·(h(t+h) − m)。
h(t+h) > 2h²t/(t+h)（⟺ (t−h)² > 0）より、中間帯は符号不整合で空洞
（等号は t = h を強制し矛盾）、Case B は n = 2h²tb/m < 2h·tb/(t+h) と
n ≥ (m+n)/2 = (t+h)(b+h)/2 から (t+h)²(b+h) < 4h·tb、すなわち
(t+h)² < 4ht → (t−h)² < 0 で矛盾。証明は実数上で有効。

## K-DIV の証明の骨格

- 根公式: T0 := tb+h²−h(t+b) = U − 2h(t+b)（U = (t+h)(b+h)）より
  T0+s = 2n−2h(t+b), T0−s = 2m−2h(t+b)。よって
  y3± = (n−h(t+b))/(2h), (m−h(t+b))/(2h)。
- 負根: CASEB-EMPTY で m < 2h² < h(t+b)（t ≥ h+1, b ≥ t+1）より
  y3− < 0。非負根は y3 = (n−h(t+b))/(2h) ただ一つ。
- n = h(t+b) + 2h·y3 = 2h(y2+y3)（t+b = 2y2）。
- X = (A1−A3)/(2h) = y2+y3 = T（形状）。X は原始類の x-gap だから
  EQ-GAP2-GEN（K3418）で h | X。k := (y2+y3)/h ∈ Z, k ≥ 2。
- n = 2kh²・mn = 2h²tb ⟹ m·k = tb。kscan 方程式は代数変形（キット
  README に全行）。

## 検証

1831 witness 全件を (h,t,b) から BigInt で再計算し 19 項目を検証
（0 fail・負根の全称確認含む）。CASEB-EMPTY は 2 つの有限ボックスで
直接検査（平方 disc 解 302+881 件全て Case A・違反 0）。出版 ksolve.js
の mscan 再現（9/9）と構造仮定なし gscan 交差検査（9/9・差 0）。
決定性 byte-identical。

## K3432 数値訂正

K3432 の K-PARAM エイリアスの範囲記述（M ≈ 3.5e29・k ≈ 6.5e13）は
過少だった。出版 JSON の実際の範囲は M ∈ [166225, 5.03e37]・
k ∈ [12, 254,811,235,736,709]（最大 witness h=118）。同エイリアス行を
機械抽出値に訂正した（「prose の数値は必ずデータから機械抽出」の
既存lessonの再適用）。

## 未解決（次課題）

- KERNEL-DMIN-EQ の全 h ≥ 4 全称構成: kscan 方程式 V_k = kh²(2k²−2k+1)
  の因数対解析。Family A（k = h+1）の被覆帯 {11,15,23,55,59,…} の
  特徴付け（N_h = h(h+1)(2h²+2h+1) の窓内因数の存在条件）。
- k ≥ 12 観測下界の証明（k ≥ 2 のみ証明済み）。
- (u,v) 座標での k=3 条件の特徴付け（K3423 からの継続課題。
  k = X/h・y3 = kh−y2 が新しい入力）。
