---
id: K3432
title: "MN-REDUCE（(−h,h,0) 探索の (m,n) 系帰着・全称）+ CASEA-WINDOW（帯ごと終止する有限窓スキャン・全称）+ KERNEL-DMIN-EQ の h∈{25..120} 構成的 witness（evidenced 範囲を {4..120} へ拡張）+ K3422 完全分類の巨大 M 領域補完（15 追加 k=3 witness）+ K-PARAM（m | tb 予想）"
kind: proposition
status: computed
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- difference-of-squares
- gaussian-integers
- search-procedure
aliases:
- MN-REDUCE (proved, universal): kernel 形 (−h,h,0)（X=T, Dx=h, Dy=0, z=−h）の原始三点点組は標準配置で (t,b)（t=y2−y1>h, b=y2+y1>t, t≡b mod 2）で書かれ、A1=tb+h², A2=tb−h², M=(t²+h²)(b²+h²)（K3423 FAM-IDENTITY と同型）。第3点の円方程式は master quadratic 2h·y3²+(2h·y2−tb−h²)y3+h·tb−y2(tb+h²)=0 に帰着し、その判別式は disc=[(t+h)(b+h)]²−8h²·tb と因数分解される。s:=√disc, U:=(t+h)(b+h), m:=(U−s)/2, n:=(U+s)/2 とおくと m+n=U, mn=2h²·tb が成り立ち、逆にこの連立の非負整数解から disc=(n−m)² が自動的に平方になる。すなわち整数 y3 ⟺ (m,n) 系 m+n=(t+h)(b+h), mn=2h²·tb の整数解の存在。y3=(tb+h²−h(t+b)±s)/(4h)（4h 整除が積分条件）。h 偶 ⟹ t,b 奇 / h 奇 ⟹ t,b 偶（A1 の奇素性から）。恒等式は全 witness・全候補で BigInt 機械検証。
- CASEA-WINDOW (proved, universal): m を固定すると b=m(h(t+h)−m)/((2h²−m)t−mh) に一意決定。Case A（分母>0 ⟺ m<2h²t/(t+h)<2h²）で b>t>h は t の二次不等式 (2h²−m)t²−2mht−mh²+m²<0 と同値で、その根は t±=[mh±√(m((m−h²)²+h⁴))]/(2h²−m)（判別式恒正）。よって各 m∈{1..2h²−1} の admissible な t は明示的有限窓に入り、各帯 h の Case-A 探索は M 上限なしで終止する有限手続き。h=120 まで実測数十 ms〜数 s/帯。Case B（m>h(t+h)）は K3433 CASEB-EMPTY により全称的に空（正の解は b>0・t>h ですべて Case A・実数上で成立）。よって mscan は候補の完全列挙（K3433 ROSTER-EXACT）。
- KERNEL-DMIN-EQ-W25-120 (computed, witnessed): h∈{25..120} の全 96 帯に kernel 側 k=3・D=h クラスの witness を構成（合計 1831 witness、各帯 ≥1、各 witness は円方程式 3 本・master identity・クラス合同・原始性・形状 (z,Dx,Dy)=(−h,h,0)・Dpred=Dabs=D・ガウス素因数分解による表現完全列挙で k=3 ちょうどを機械検証した明示的証明書）。K3422 の完全列挙証明（h∈{4..24}）と合わせ、KERNEL-DMIN-EQ（K3419 予想）の evidenced 範囲は {4..120} に。全 h≥4 の全称は OPEN のまま。
- K3422-BIGM-15 (computed): K3422 の完全分類 k3 リスト（72 witness・h∈{4..24}）にない追加 k=3 witness 15 個（h=12×2, 13×2, 17×1, 18×2, 19×3, 22×1, 23×2, 24×2）。すべて M>4.4e15（K3422 がクラスサイズ検証を完了していた最大 M）で、同 kit sweep 出力の nUnknown（クラスサイズ未確定候補）バケットに対応すると推定（公開出力からは確定不能）。代表 h=13・M=12,379,191,167,773,205 は因数分解非依存の総当たり o-走査で独立確認（good pair 3 対・クラス kx=23 ちょうど 3 点）。K3422 の存在定理・minMK3 表（21/21 帯で本 scan と一致）は影響なし。k=3 計数は h=12:1→3, 13:2→4, 17:8→9, 18:3→5, 19:5→8, 22:6→7, 23:11→13, 24:6→8 に修正。
- K-PARAM (PROVED in K3433 as K-DIV; 本行は 2026-12-26 1100Z に更新): 全 1831 witness（h=4..120・出版 JSON の権威範囲は M ∈ [1.66e5, 5.03e37]・k ∈ [12, 254,811,235,736,709]・旧記述の「約 3.5e29・6.5e13」は過少だった）で m | tb が成立し k:=tb/m が整数。K3433 により全称定理化: k = (y2+y3)/h = X/h = T/h（EQ-GAP2-GEN で強制）・y3 = kh−y2・n = 2kh²・m·k = tb・((k−1)t+kh)((k−1)b+kh)=k·h²·(2k²−2k+1) は原始 (−h,h,0) 三点点組すべて（クラスサイズ不問）に成立。Family A（k=h+1）の完全特徴付けは K3447 に移譲（FAMA-STRUCT: ⟺ (t+h+1)(b+h+1)=(h+1)(2h²+2h+1)・FAMA-NEC: witness は h ≡ 3 (mod 4) が必要・FAMA-COVERAGE: h ≤ 200 で被覆帯 27・witness 84・うち 33 個は h ∈ {127..191} の roster 外新 witness）。
- H23-CASEA-EMPTY (computed): h∈{2,3} で Case-A スキャン（M 上限なし）は候補 4・14 個すべて棄却し k=3 witness なし。K3422 DMIN-DICHOTOMY と整合する独立支持データ（非存在の全称再証明ではない・Case B は範囲外）。
relations:
- type: depends_on
  target: K3418
  note: EQ-GAP2-GEN・ALL-SPLIT-K8K10・GAP-FAM が標準配置・A-gap 2h²・形状空間の前提。(t,b) 族は K3418 GAP-FAM と同一
- type: depends_on
  target: K3419
  note: KERNEL-DMIN（D≥h）と予想 KERNEL-DMIN-EQ が本項目の対象。evidenced 範囲を {4..24}（K3422）から {4..120} に拡張
- type: depends_on
  target: K3422
  note: h∈{4..24} の完全分類・minMK3 表が比較基準。本 scan は同 kit の全 k3 witness を再発見し 15 個を追加（巨大 M のクラスサイズ未確定候補の解決）
- type: extends
  target: K3422
  note: DMIN-FINITE の帯域を {2..24} から Case-A 限りで 120 まで実測拡張。探索手続きは (m,n) 系で独立（K_m 平方差とは別帰着）
- type: related
  target: K3423
  note: FAM-NEC により (t,b) 族が (−h,h,0) 原始三点点組のちょうど正しいクラスであることが本 scan の探索空間の正当化（Case A/B の分割を除く）
- type: related
  target: K3421
  note: h=3 の平方差帰着 R1–R7 の一般化競合。本項目の (m,n) 系は判別式因数分解が主違いで、巨大 M でクラスサイズ検証が可能
- type: related
  target: K3433
  note: K-PARAM 予想は K3433 K-DIV で全称解決され、Case B は CASEB-EMPTY で全称空と確定。これにより本項目の mscan（BCAP=0）は h∈{4..120} の完全列挙（ROSTER-EXACT）になった。K-PARAM エイリアスの範囲記述も K3433 で機械抽出値に訂正
- type: related
  target: K3447
  note: Family A (k=h+1) の完全特徴付け（FAMA-STRUCT）・必要条件 h ≡ 3 (mod 4)（FAMA-NEC）・h ≤ 200 の被覆帯と roster 外新 witness 33 個（FAMA-COVERAGE）が K3447 に移譲。K-PARAM エイリアス行と本未解決リストの Family A 記述を K3447 参照に更新
artifacts:
- path: research/experiments/dmin-mnscan-1015z-20261226/README.md
  role: experiment-report
  note: 帰着の証明全文・117 帯 witness 表・K3422 補完 15 件表・検証 3 層・エピステミック区分
- path: research/experiments/dmin-mnscan-1015z-20261226/scripts/ksolve.js
  role: verification
  note: (m,n) 系ソルバ+ガウス因数分解検証器（mscan/kscan/gscan/verify・Pollard rho・BigInt・決定的）
- path: research/experiments/dmin-mnscan-1015z-20261226/scripts/crosscheck.js
  role: verification
  note: 独立検証器（因数分解非依存・M≤1e13 は総当たり k=3 厳密性）
- path: research/experiments/dmin-mnscan-1015z-20261226/outputs/mscan-4-60.json
  role: data
  note: h=4..60 の全 witness（M,k,kInt,t,b,kx,nGP）
- path: research/experiments/dmin-mnscan-1015z-20261226/outputs/mscan-61-90.json
  role: data
  note: h=61..90 の全 witness
- path: research/experiments/dmin-mnscan-1015z-20261226/outputs/mscan-91-120.json
  role: data
  note: h=91..120 の全 witness
- path: research/experiments/dmin-mnscan-1015z-20261226/outputs/mscan-2-3.json
  role: data
  note: h=2,3 の Case-A 空の記録（DMIN-DICHOTOMY 整合）
- path: research/experiments/dmin-mnscan-1015z-20261226/outputs/crosscheck-summary.json
  role: data
  note: 独立検証 1831/1831 PASS・総当たり k=3 厳密性 189/189 PASS
- path: research/experiments/dmin-mnscan-1015z-20261226/outputs/k3422-comparison.json
  role: data
  note: K3422 k3 リストとの帯ごと比較（15 追加・minM 21/21 帯一致）
- path: research/experiments/dmin-mnscan-1015z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256
scope: MN-REDUCE・CASEA-WINDOW は手証明（恒等式は全候補で BigInt 機械検証）で全称。KERNEL-DMIN-EQ-W25-120 は各帯の明示的 witness による存在の有限主張（K3433 CASEB-EMPTY により Case B は全称空と確定し mscan は h∈{4..120} の完全列挙であることが事後証明された・verifyTB の順序フィルタ y3<y2⟹2y3>h は h∈{4..24} で K3422 完全分類の全 k3 を再発見するため同帯域で取りこぼしなし）。K3422-BIGM-15 は各件機械証明書つき有限計算（nUnknown 対応は推定）。K-PARAM は K3433（K-DIV）で全称証明済み。全 h≥4 の全称存在は OPEN。総当たり 189 件は独立確認であり全称主張の根拠ではない。決定性は hits 内容の 2 回一致（壁時計フィールドは出力から除去）
evidence: 全称還元（手証明+恒等式機械検証）+ Case-A 有限窓スキャン h=2..120（M 上限なし）+ 1831 witness（各件: 円方程式 3 本・master identity・形状 BigInt・ガウス表現完全列挙による k=3 ちょうど）+ 独立 crosscheck 1831/1831（別実装・因数分解ゼロ）+ 総当たり k=3 厳密性 189/189（M≤1e13・因数分解非依存）+ K3422 との相互検証（同 kit の 72 k3 全再発見・minM 21/21 帯一致・15 追加）+ h=13 追加 witness の総当たり独立確認 + 決定性（hits 2 回一致）
---

# K3432: (m,n) 系帰着と KERNEL-DMIN-EQ の h ∈ {25..120} 構成的解決

## 概要

K3419 の予想 KERNEL-DMIN-EQ（全 h ≥ 4 で kernel 側 k=3・D=h クラスが
存在する）に対し、判別式の因数分解
disc = [(t+h)(b+h)]² − 8h²·tb を経由する新しい (m,n) 系帰着
（MN-REDUCE）と、各 m に対する t の明示的有限窓（CASEA-WINDOW）を
確立し、Case-A 有限窓スキャンで **h ∈ {25..120} の全 96 帯に構成的
witness** を与えた。K3422（h ∈ {4..24} 完全列挙証明）と合わせ、
KERNEL-DMIN-EQ の evidenced 範囲は **{4..120}** になった。

さらに K3422 の完全分類 k3 リストにない **15 個の追加 k=3 witness**
（すべて M > 4.4e15）を発見・厳密検証した。K3422 の minMK3 表は
全 21 帯で本 scan と一致し存在定理は影響を受けないが、k=3 計数は
8 帯で過少だった（巨大 M 候補のクラスサイズ検証が未解決だったもの
と整合・nUnknown バケット対応と推定）。

全 1831 witness で m | tb が成立（k は 12 〜 254,811,235,736,709・出版 JSON 権威値）。
k-パラメータ化 ((k−1)t+kh)((k−1)b+kh) = k·h²·(2k²−2k+1) を
K-PARAM 予想として提起した（→ K3433 K-DIV で全称証明・k = (y2+y3)/h = X/h）。

## 本キットの位置づけ

- K3422 は平方差方程式 K_m の因数対列挙（帯ごと完全分類）で h=24 まで
  （見積もり h≈30 まで）。本項目の (m,n) 系スキャンは K_m を因数分解
  しないため計算量の増大が緩やかで、h=120 まで数十 ms〜数 s/帯で到達。
  ただし出版時点では Case-A 部分空間の探索であり完全分類ではないと
  位置づけていた（Case B は未探索・既知 k=3 witness はすべて Case A）。
  → K3433 CASEB-EMPTY により Case B は全称空と確定し、本 scan は
  h∈{4..120} の完全分類であることが事後証明された（ROSTER-EXACT）。
- K3423 FAM-NEC により (t,b) 族が (−h,h,0) のちょうど正しいクラス
  であるため、(t,b) 空間の探索は正当化される（Case A/B の分割を除く）。
- クラスサイズ検証はガウス素因数分解による表現の完全列挙で
  M ~ 1e29 まで厳密に動作する（K3422 の検証は M ~ 4.4e15 まで）。

## 未解決（次課題）

1. **K-PARAM（m | tb）の全称証明または反例**: → **K3433 で解決**
   （K-DIV・k = (y2+y3)/h = X/h・kscan 方程式の定理化）。残るは
   Family A（k=h+1）以外の h ごとの k の構造特徴付け（Family A 自体の特徴付けと k の mod 4 合同制約 h 奇 ⟺ k ≡ 0・h 偶 ⟺ k ≡ 1 は K3447 で解決済み）。
2. **Case B の探索**: → **K3433 CASEB-EMPTY で解決**（全称的に空・
   実数上で成立）。これにより mscan は完全分類であることが確定
   （ROSTER-EXACT）。
3. **h > 120 の延長と一般構成**: mscan は O(h³ log h) 程度で
   h=200〜300 も可能な速度。全 h ≥ 4 の構成的証明（KERNEL-DMIN-EQ
   本体）は OPEN。
4. **K3422 nUnknown 候補の全解決**: 未解決候補（h=13 で 14 個など）
   のクラスサイズを本キットの検証器で確定し、k3 計数を完全に
   締める（K3422 パラメータ化との候補対応の確定を含む）。
5. **h ∈ {25..120} の完全分類**: → **K3433 ROSTER-EXACT で解決**
   （CASEB-EMPTY + CASEA-WINDOW により本項目の mscan が完全列挙と
   確定・per-band 計数は JSON が権威）。
