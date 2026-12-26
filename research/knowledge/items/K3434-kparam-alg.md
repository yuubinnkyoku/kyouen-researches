---
id: K3434
title: "THM-KPARAM-ALG（全称・独立証明: root-1 積分性 2h|tb+h²−m + 原始性 gcd(kx,2h)=1 ⟹ m|tb・p-付値ルートで K3433 K-DIV と独立・クラス実現を仮定しない (m,n) 系の解への適用可）+ M1/M2/X1/X2 場合分け（bad 素数の完全分類・X1/X2 は積分性/偶奇矛盾で不発生）+ R2ONLY-STRUCTURE（root-2 積分 ⟺ h|m・σ=m/h 偶数・σ-走査で root-2-only 618 件すべて非原始）+ ROOT2-EXCLUSION の A 値版（root-2 根の A 値 tb+h²−m < A2 ⟺ m>2h²・CASEB-EMPTY 非依存）+ 大規模被覆検証（(m,n) 系全解 257,720 件 h=2..200・フィルタなし probe 80,706 件 h=2..120）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- p-adic-valuation
- parity
- search-procedure
aliases:
- THM-KPARAM-ALG (proved, universal): 2h | tb+h²−m（root-1 積分性）かつ gcd(kx, 2h) = 1（原始性・kx = (tb+h²) mod 2h）ならば m | tb。証明: root-1 積分性より kx = m mod 2h なので gcd(m, 2h) = 1。m ∤ tb なら bad 素数 p（v_p(m) > v_p(tb)）が存在し、p | m より p ∤ 2h・v_p(h) = 0（p = 2 は 2 ∤ m で不成立）。mn = 2h²tb の付値比較で v_p(m) + v_p(n) = v_p(tb) となり v_p(m) ≤ v_p(tb) で矛盾。K3433 K-DIV（x-gap 経由・原始三点点組が対象）と独立の p-付値ルートで、仮定は (m,n) 系の解 + root-1 積分性 + kx の原始性のみ（第 3 点のクラス実現を仮定しない）。probe h=2..120 の非 witness 積分解を含む 80,706 件で原始 bad 0 件が適用範囲の広さの実証。
- M1/M2/X1/X2 (proved, universal case split): THM-KPARAM-ALG と同値結論の場合分け証明。bad 奇素数 p は M1: mn=2h²tb の付値比較で η=v_p(h)≥1、root-1 積分性の mod p 読みで p|tb、τ≥η、p^η | kx（kx=(tb+h²)−2h·q の両項が p^η で割り切れる）で非原始。p=2 は X1（t,b 奇: h 偶は tb+h²−m 奇で積分性矛盾・h 奇は v_2(m)+v_2(n)=1 より m≡2 (mod 4)・n 奇で m+n 奇 vs (t+h)(b+h) 偶の矛盾）、X2（t,b 偶・h 奇: tb+h²−m 奇で積分性矛盾）、M2（t,b,h 全偶: A1≡0 (mod 4)・2h≡0 (mod 4) より kx≡0 (mod 4) で非原始）。X1/X2 は理論上不発生（機械検証でも 0 件）。
- R2ONLY-STRUCTURE (proved, universal): root-2 積分性 2h | m−h(t+b) ⟺ h | m かつ σ := m/h が σ ≡ t+b (mod 2)。t ≡ b (mod 2) より σ は常に偶数・m = hσ。h(σ²+2tb) = σ(t+h)(b+h)・b = hσ(t+h−σ)/(t(2h−σ)−σh)（σ < 2h が Case A）。σ-走査（scan3.js・独立探索器）h=2..50 で root-2 積分解 3,266・root-2-only 618 件すべて非原始（r2onlyPrim=0）。
- ROOT2-EXCLUSION-A (proved, universal; A-value form): master quadratic の 2 根の A 値は A3(root-1 根) = m−h(t+b)・A3'(root-2 根) = tb+h²−m（A 値 = A1 − 2h(y2+根)）。witness 受理条件（第 3 点の A 値 < A2 = tb−h²）を root-2 根に課すと tb+h²−m < tb−h² ⟺ m > 2h² となり Case A（m < 2h²）と矛盾。K3433 K-DIV の y3− < 0（CASEB-EMPTY 経由）と同じ根の不受理を A 値順序で示す別形式（CASEB-EMPTY に依存しない Case-A 内自足の議論）。
- K-PARAM (resolved independently): K3433 K-DIV が先に全称解決（10:53:22Z・x-gap ルート）。本項目は p-付値ルートによる独立第二証明を与え、仮定の異なる代数版（THM-KPARAM-ALG・クラス実現不要）として適用範囲を (m,n) 系の解全般に広げる。K-PARAM ⟺ 2h² | n（L1: k := tb/m = n/(2h²)）。
- K-HEIGHT (proved, universal; K3433 と同一恒等式の再導出): root-1 積分性の下で n = 2h(y2+y3)（y2=(t+b)/2・y3=(tb+h²−m)/(2h)）。k := tb/m = n/(2h²) = (y2+y3)/h。1831/1831 witness で BigInt 検証 PASS（K3433 wit-1831 と独立実装）。
- KSCAN-COMPLETENES (proved, universal; K3433 (5) と同値): k ∈ ℤ のとき m = tb/k・n = 2h²k より ((k−1)t+kh)((k−1)b+kh) = kh²(2k²−2k+1)（導出: (k−1)tb+kh(t+b) = kh²(2k−1)、両辺 (k−1) 倍 + k²h²）。全原始 witness はこの方程式の正整数解として過不足なく表れ、kscan（除数走査）は漏れのない探索器。
relations:
- type: related
  target: K3433
  note: K-DIV（x-gap ルート）に対する独立第二証明（p-付値ルート）。仮定の相補: K-DIV は原始三点点組（クラス実現）に適用し k=X/h=T/h の正体まで確定、THM-KPARAM-ALG はクラス実現を仮定せず (m,n) 系の解全般に適用可。ROOT2-EXCLUSION-A は K-DIV の y3−<0 の A 値版（CASEB-EMPTY 非依存）。K-HEIGHT・KSCAN-COMPLETENES は同時独立再導出（本セッションは K3433 出版前後に並走）
- type: depends_on
  target: K3432
  note: MN-REDUCE（(m,n) 系・root-1/root-2 根公式）・CASEA-WINDOW・1831 witness データ（kident-verify が kit の mscan 出力を直接読む）が前提
- type: depends_on
  target: K3418
  note: GAP-FAM の A1 = tb+h²・A2 = tb−h² 構成と原始性 kx = A1 mod 2h・gcd(kx, 2h)=1 の定義が THM-KPARAM-ALG の前提。A 値 = A1 − 2h(y2+根) の座標構造
- type: related
  target: K3422
  note: witness 受理条件（第 3 点の A 値 < A2）と DMIN-DICHOTOMY が ROOT2-EXCLUSION-A の前提
artifacts:
- path: research/experiments/kparam-thm-1050z-20261226/README.md
  role: experiment-report
  note: 証明全文（L1・L2・T1・T2・T3 短縮形+M1/M2/X1/X2 場合分け形・C2 導出・R2ONLY-STRUCTURE）・K3433 K-DIV との関係・機械検証 4 層・エピステミック区分・再現コマンド
- path: research/experiments/kparam-thm-1050z-20261226/scripts/kparam-verify.js
  role: verification
  note: (m,n) 系全解の場合分け被覆検証器（M1/M2/X1/X2・原始 bad・uncovered・root-2-only m<2h²・BigInt・決定的）
- path: research/experiments/kparam-thm-1050z-20261226/scripts/probe.js
  role: verification
  note: witness/roster フィルタなしの全積分解に対する m|tb・原始性調査（h=2..120・THM-KPARAM-ALG の適用範囲の実証）
- path: research/experiments/kparam-thm-1050z-20261226/scripts/scan3.js
  role: verification
  note: σ-走査による root-2-only 解の直接列挙（h=2..50・独立探索器・R2ONLY-STRUCTURE の検証）
- path: research/experiments/kparam-thm-1050z-20261226/scripts/kident-verify.js
  role: verification
  note: K3432 kit の mscan 出力（第 1 引数）を読む witness 恒等式検証器（1831 件・BigInt・K3433 wit-1831 と独立実装）
- path: research/experiments/kparam-thm-1050z-20261226/outputs/kparam-verify-2-200.json
  role: data
  note: h=2..200 の場合分け被覆（nSys=257,720・nInt=215,801・nBad=75,682・M1=38,466・M2=34,014・X1=0・X2=0・primBad=0・uncovered=[]・r2onlyMle2h2=8,799=r2onlyTotal）
- path: research/experiments/kparam-thm-1050z-20261226/outputs/probe-2-120.json
  role: data
  note: h=2..120 の全積分解調査（sysSol=95,839・intSol=80,706・mDiv=54,348・mNotDiv=26,358・mNotDivPrim=0）
- path: research/experiments/kparam-thm-1050z-20261226/outputs/scan3-2-50.json
  role: data
  note: σ-走査 h=2..50（nSol=3,266・nR2only=618・nR2onlyPrim=0）
- path: research/experiments/kparam-thm-1050z-20261226/outputs/kident-summary.json
  role: data
  note: 1831 witness の恒等式検証（nWitness=1831・nBad=0）
- path: research/experiments/kparam-thm-1050z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256
scope: THM-KPARAM-ALG・M1/M2/X1/X2・R2ONLY-STRUCTURE・ROOT2-EXCLUSION-A・K-HEIGHT・KSCAN-COMPLETENES は手証明（全称・初等・p-付値と合同のみ）。THM-KPARAM-ALG の適用範囲は「root-1 積分性 + kx 原始性を持つ (m,n) 系の解」でクラス実現を仮定しない（K3433 K-DIV は原始三点点組が対象・両者で K-PARAM が二重に全称証明される）。機械検証（kparam-verify h=2..200・probe h=2..120・scan3 h=2..50・kident 1831 件）は独立確認であって証明の必要条件ではない。X1/X2 の理論予測（不発生）と実測 0 の一致、M1/M2 の場合分け完全被覆（uncovered=0）を確認。kscan の k 上限は運用制約。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明（THM-KPARAM-ALG 短縮形・M1/M2/X1/X2 場合分け形・R2ONLY-STRUCTURE・ROOT2-EXCLUSION-A・K-HEIGHT・KSCAN-COMPLETENES 導出）+ 機械検証 4 層（(m,n) 系全解 257,720 件の場合分け被覆 h=2..200: M1=38,466・M2=34,014・X1=0・X2=0・primBad=0・uncovered=0・root-2-only bad 8,799 件全て m<2h²、probe h=2..120: フィルタなし積分解 80,706 件中原始 bad 0、σ-走査 h=2..50: root-2-only 618 件全て非原始、K3432 witness 1831/1831 の K-HEIGHT・k-パラメータ化・root-1+A3<A2・Case A 検証 PASS・BigInt）+ K3433 K-DIV との独立ルート確認（x-gap vs p-付値）
---

# K3434: K-PARAM の独立第二証明（p-付値ルート）と root-2 の構造

## 概要

K3432 の K-PARAM 予想（全 1831 witness で m | tb）は並走 1100z セッションが
K3433 K-DIV（x-gap ルート・EQ-GAP2-GEN で h | X = y2+y3）として
全称解決した（2026-12-26 10:53:22Z）。本項目は**独立の第二証明**を与える:

- **THM-KPARAM-ALG (T3)**: root-1 積分性 + 原始性 ⟹ m | tb。
  p-付値 3 行の短縮形と M1/M2/X1/X2 場合分け形の 2 つの手証明。
  K-DIV が仮定する「原始三点点組（クラス実現）」を使わず、
  (m,n) 系の解 + root-1 積分性 + kx の原始性のみでよい。
  probe（フィルタなし 80,706 積分解）で原始 bad 0 件が適用範囲の
  広さの実証。
- **R2ONLY-STRUCTURE**: root-2 積分性の完全な代数記述
  （h | m・σ = m/h 偶数・σ-パラメータ化）と σ-走査による
  root-2-only 618 件（h=2..50）すべて非原始の確認。
- **ROOT2-EXCLUSION-A**: root-2 根の A 値 tb+h²−m の witness 不受理を
  A 値順序（⟺ m > 2h²）で示す。K3433 の y3− < 0（CASEB-EMPTY 経由）の
  A 値版で、CASEB-EMPTY に依存しない Case-A 内自足の議論。
- **大規模被覆検証**: (m,n) 系の全整数解 257,720 件（h=2..200）に
  場合分けを機械適用し M1=38,466・M2=34,014・X1=0・X2=0・
  原始 bad 0・uncovered 0 を確認（K3433 の検証層 1831 witness +
  box 302+881 に対し全解ベースの独立層）。

K-HEIGHT 恒等式 k = (y2+y3)/h と KSCAN-COMPLETENES（kscan の漏れなさ）は
K3433 と同時独立に再導出した（同値の恒等式・別実装で 1831/1831 検証）。

## K-DIV（K3433）との関係

| | K-DIV (K3433) | THM-KPARAM-ALG (本項目) |
|---|---|---|
| ルート | x-gap 構造（EQ-GAP2-GEN） | (m,n) 系の p-付値解析 |
| 仮定 | 原始 (−h,h,0) 三点点組（クラス実現） | root-1 積分性 + gcd(kx, 2h)=1（クラス実現不要） |
| 結論 | k ∈ ℤ≥2・k = X/h = T/h（正体まで） | m | tb（k の正体は与えない） |
| root-2 排除 | y3− < 0（CASEB-EMPTY 経由） | A3' < A2 ⟺ m > 2h²（A 値版・Case A 内自足） |

両者は K-PARAM を独立の機構で全称証明する。THM-KPARAM-ALG は
クラス実現を仮定しないため、witness でない (m,n) 系の解
（probe の 80,706 件など）にも適用できる。

## 未解決（次課題）

1. k の構造特徴付け（K3433 open question と共有・
   ((k−1)t+kh) | kh²(2k²−2k+1) の除数問題・Family A 以外の族）。
2. 非原始 witness のスケーリング構造（THM-KPARAM-ALG の原始性仮定を
   外した分類・M1/M2 の bad 素数のスケーリングでの挙動）。
3. σ-走査の h > 50 延長と root-2-only 非原始の理論説明
   （R2ONLY-STRUCTURE の原始 bad 不存在の証明は未完・
   618 件は有限確認）。
