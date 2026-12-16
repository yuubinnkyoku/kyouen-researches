---
id: K2482
title: "行上界 P(w) の正方盤 M(n) への転送: M(n)=n の全称確定（17≤n≤136・偶数 n≥16・行剥ぎ取り拡張で奇数 85..136 を含む）・M(n)≤n+1（奇数 n≥135）・s_n 全称下界 s_n≥9 (n≥53)・s_n≥10 (n≥82)・s_n≥11 (n≥118)・s_n≥12 (n≥164)・s_n≥13 (n≥218)・s_n≥14 (n≥284)"
kind: theorem
status: proved
topics:
- maximal-safe
- minimum-maximal-size
- counting-bound
- curve-size-census
- geometry
- fixed-width-transfer
- universal-theorem
aliases:
- row bound transfer square board M(n)
- P(w) transfer lemma maxCircle
- M(n) universal line domination n34-n132
- s_n lower bound n53 n82 n118 n164 n218 n284
- row-strip monotonicity P(w) <= P(w-1)+2
- P(85) transfer w0 85 M(135) M(136) universal range 17-136 odd open 137
- M(n) universal line domination n84-n132 odd
relations:
- type: depends_on
  target: K0763
  note: P(6)=8（proved-exact・CSV source 列）
- type: depends_on
  target: K0765
  note: P(8)=12
- type: depends_on
  target: K0767
  note: P(9..16)=12..16（130 円 witness）
- type: depends_on
  target: K0776
  note: 全 w≥15 で P(w) ≤ 2⌈w/2⌉。偶数 n≥16 の M(n)=n と奇数 n≥85 の M(n)≤n+1 の証明に使用
- type: depends_on
  target: K0778
  note: P(17)=P(18)=16
- type: depends_on
  target: K0789
  note: P(19..21)=16
- type: depends_on
  target: K0813
  note: P(2..5)=4..8（10 円 witness）
- type: depends_on
  target: K0817
  note: P(83)=34。行剥ぎ取り補題 P(w)≤P(w−1)+2 の帰納の出発点（P(n)≤2n−132・84≤n≤132 の M(n)=n の証明に使用）
- type: depends_on
  target: K2497
  note: P(84)=34。行剥ぎ帰納の出発点を w₀=84 に前進（P(n) ≤ 2n−134 → M(133)=133・M(n)=n 全称範囲 [17,134]・奇数 open [135,4911]）
- type: depends_on
  target: K2520
  note: P(85)=34。行剥ぎ帰納の出発点を w₀=85 に前進（P(n) ≤ 2n−136 → M(135)=135・M(136)=136・M(n)=n 全称範囲 [17,136]・奇数 open [137,4911]）
- type: extends
  target: K2478
  note: M(n)=n を n≤33 の有限センサスから全称（17≤n≤83・偶数 n≥16）へ拡張。s_n 下界 ≥7 (n≥17)・≥8 (n≥32) の n≥34 側を全称化し ≥9 (n≥53)・≥10 (n≥82) を追加
- type: supports
  target: K1920
  note: 偶数 n の全称下界を (3n)^{1/3} から (6n)^{1/3} へ 2^{1/3} 倍改善（Mmax(n)=n の下行で計数必要条件を評価）
- type: related
  target: K0784
  note: P(22..35) の witness 650 円 (2x−25)²+(2y−25)²=650・S*={0,1,3,4,7,10,15,18,21,22,24,25} は K2478 センサスの maxCircle(26..33)=24 の witness と同一（独立到達の交叉確認）
- type: related
  target: K0788
  note: P(36..48) の witness 650/2210 円
artifacts:
- path: research/experiments/square-mn-row-transfer-0200z-20261216/scripts/pw_transfer_check.js
  role: verifier
  note: 11チェック（CSV 完全一致・P 表整合・witness 円直接検証・センサス交叉・全称決定・s_n 排除閾値・行剥ぎ取り単調性と 84..132 全称確定）
- path: research/experiments/square-mn-row-transfer-0200z-20261216/output/log.json
  role: data
  note: 全検査結果（11 checks allPass=true・3回 byte-identical）
- path: research/experiments/square-mn-row-transfer-0200z-20261216/output/csv_snapshot.txt
  role: data
  note: results/fixed-width/pw_circle_point_max.csv の同一内容スナップショット（82行・CHK-CSV-MATCH がハードコード表との完全一致を機械検証）
- path: research/experiments/square-mn-row-transfer-0200z-20261216/output/census-summary.json
  role: data
  note: K2478 ext26-33 キット log.json（blob a8c29f92…・commit 398a5569）から抽出した M(n)・maxCircle(n)（n=3..33）。交叉検証の入力
- path: research/experiments/width84-p34-level18-20261216/output/state_w84_L18.json
  role: data
  note: K2497 の w=84 L=18 全滅掃引完走状態（M(133)=133 の P(84)=34 供給源）
scope: 標準 n×n 整数格子盤（任意 n）。M(n) := max(n, maxCircle(n))。定理は P(w) 表（w=2..84・全幅 proved-exact）と K0776 のみに依存する全称命題で、有限センサスに依存しない
evidence: universal_proof_by_transfer_of_proved_exact_row_bounds_with_machine_cross_verification
---

# 行上界 P(w) の正方盤 M(n) への転送

## 定義

- **P(w)** := 幅 w 固定・長さ m 可変（全 m ≥ 1）の標準整数格子盤内の単一円の格子点数の最大。
  出典: results/fixed-width/pw_circle_point_max.csv（w=2..84・全幅 proved-exact・
  source 列 K0813/K0763-K0765/K0767/K0778/K0789/K0784/K0788/K0790-K0804系/K0817/K2497）。
- **M(n)** := n×n 正方盤内の単一の直線または円が載せる格子点数の最大（K2478 と同一の定義）。
  M(n) = max(n, maxCircle(n))（直線の最大は横行の n 点）。

## 転送補題（自明）

**maxCircle(n) ≤ P(n)。** 正方盤 n×n は幅 w=n・長さ m=n の固定幅盤であり、
P の定義（全 m ≥ 1 での最大）は m=n を含むので、n×n 盤内の任意の円は
P(n) を超える格子点数を持てない。∎

## 定理 1（M(n)=n・17 ≤ n ≤ 83・全称）

**P(n) ≤ n が 17 ≤ n ≤ 83 の全 n で成立する**（P 表の値比較:
P(17..21)=16 < 17..21、P(22)=18 < 22、…、P(48..82)=32 < 48..82、P(83)=34 < 83）。
ゆえに M(n) = max(n, maxCircle(n)) ≤ max(n, P(n)) ≤ n。行は常に n 点を載せるので
M(n) ≥ n。**よって M(n) = n（17 ≤ n ≤ 83 の全 n）。**（真の不等号 < は不要で
≤ で十分: maxCircle(n) ≤ P(n) ≤ n が M(n) ≤ n を直接与える。）∎

- n=17..33 は K2478 の有限完全センサスと一致（交叉検証・CHK-CENSUS-CONSISTENT）。
- **n=34..132 はセンサス不要の新規全称確定**（定理 1 で 34..83・定理 4 で 84..132。K2478 は「n > 33 は M(n) が確定しない
  限り同じ主張はできない」と残していた課題の解決）。

## 定理 2（偶数 n ≥ 16・全称・K0776 による）

偶数 n ≥ 16 では K0776（全 w ≥ 15 で P(w) ≤ 2⌈w/2⌉）より P(n) ≤ 2⌈n/2⌉ = n。
転送補題より maxCircle(n) ≤ n、ゆえに **M(n) = n（n ≥ 84 の偶数も含む全偶数 n ≥ 16）。** ∎

## 定理 4（行剥ぎ取り拡張・84 ≤ n ≤ 132・奇数を含む全称）

**補題（行剥ぎ取り単調性）: P(w) ≤ P(w−1) + 2（全 w ≥ 3）。**
証明: 円と水平線 y = c の交点は高々 2 点（2 次方程式 (x−a)² = R² − (c−b)² の解は
高々 2 つ）。P(w) を達成する (w, m) 盤と円 C を取ると、C の最上行 y = w−1 上の
格子点は高々 2 個。これらを除いた残りの点は同一円 C 上にあり y ≤ w−2、つまり
幅 w−1・長さ m の盤内にある。ゆえに P(w−1) ≥ |C ∩ grid| − 2 = P(w) − 2。∎

**系（帰納）: P(n) ≤ P(w₀) + 2(n − w₀)（3 ≤ w₀ ≤ n）。** w₀ = 83（K0817 の
P(83) = 34）に適用すると **P(n) ≤ 2n − 132（n ≥ 84）**。
2n − 132 ≤ n ⟺ n ≤ 132 なので、転送補題と合わせて
**M(n) = n は 84 ≤ n ≤ 132 の全 n（奇数を含む）で全称確定。** ∎

- n = 85 は奇数 n ≥ 85 の最初の確定例（M(85) = 85）。
- n = 133 では行剥ぎ上界 2·133−132 = 134 = n+1 で K0776 と同値。
  n ≥ 134 では 2n−132 > n+1 となり K0776 が上回る（奇数 n ≥ 133 は M ≤ n+1 のまま）。
- P 表の実際の差分 P(w) − P(w−1) は w=3..84 の全行で ≤ 2（CHK-ROW-STRIP が表整合
  と witness 円の最大行点数 = 2 を機械確認・w=84 行は K2497 追加分）。

## 定理 3（奇数 n ≥ 133・上界）

奇数 n ≥ 133 では K0776 より P(n) ≤ 2⌈n/2⌉ = n+1、ゆえに **M(n) ≤ n+1**。
M(n) ∈ {n, n+1} のいずれか（n=15 は M(15)=16=n+1 を達成、n=17 は M(17)=17=n。
奇数 n = 85..131 は定理 4 で M(n)=n が確定済み。n ≥ 133 の奇数での決定は open）。∎

## 小幅の全称 M 値

P 上界と witness 下界の一致で M 値が全称確定:
**M(4)=M(5)=M(6)=8・M(8)=M(9)=M(10)=12・M(12..16)=16**
（witness は 10 円・50 円・130 円。P(5)=8 は K0813 の witness 4×4 部分と
K0763 の上界 P(5) ≤ P(6) = 8 の併用）。M(15)=16=n+1 は奇数 n で円が行を
上回る唯一の確定例。n=3, 7, 11 は P 上界だけでは下行と挟めずセンサス値のみ
（M(3)=4, M(7)=8, M(11)=12・K2478）。

## 系: s_n 全称下界（K2478 計数必要条件への供給）

K2478 の計数必要条件 n²−k ≤ C(k,3)(M(n)−3) に Mmax(n) = n（定理 1・2）を供給して:

- **s_n ≥ 7 (n ≥ 17)・s_n ≥ 8 (n ≥ 32)**: K2478 から継承（n ≥ 34 側が全称化）。
- **s_n ≥ 9 (n ≥ 53)**（新規）: n=53 で 53²−8 = 2801 > 56·50 = 2800 が成立。
  n=52 では 2696 ≤ 56·49 = 2744 で不成立（閾値は鋭い）。
- **s_n ≥ 10 (n ≥ 82)**（新規）: n=82 で 82²−9 = 6715 > 84·79 = 6636 が成立。
  n=81 では 6552 ≤ 84·78 = 6552 で不成立（等号・閾値は鋭い）。
- **s_n ≥ 11 (n ≥ 118)**（新規・行剥ぎ取り拡張で可能になった）:
  n=118 で 118²−10 = 13914 > 120·115 = 13800 が成立。n=117 では
  13679 ≤ 120·114 = 13680 で不成立（1 差・閾値は鋭い）。n=118 は
  M(n)=n の全称確定範囲（17 ≤ n ≤ 132・奇数を含む）内なので奇数も下行閉包で全称。
- **s_n ≥ 12 (n ≥ 164)**（新規）: n=164（偶数・M=n）で 26885 > 165·161 = 26565 が成立。
  n=163 では偶数版・奇数版（M ≤ 164 で 26558 ≤ 26565）とも不成立（閾値は鋭い）。
- **s_n ≥ 13 (n ≥ 218)**（新規）: n=218 で 47512 > 220·215 = 47300 が成立。
  n=217 では 47077 ≤ 220·214 = 47080 で不成立（3 差）。
- **s_n ≥ 14 (n ≥ 284)**（新規）: n=284 で 80643 > 286·281 = 80366 が成立。
  n=283 では 80076 ≤ 286·280 = 80080 で不成立（4 差）。
- 全閾値（k=7..13 で n=32/53/82/118/164/218/284）は CHK-SN-EXCL が走査で機械確定
  （n−1 での不成立つまり鋭さも機械確認・下行閉包 n=17..400 も検証）。
- 奇数 n ≥ 133 では M(n) ≤ n+1（定理 3）のみ仮定しても k=8 排除は **n ≥ 55** から
  （n²−8 > 56(n−1) ⟺ n ≥ 55）。M(n)=n を仮定しない安全版。
  奇数 n = 85..131 は定理 4 で M(n)=n が確定済みなので k=8 排除の下行評価そのまま。
- 偶数 n の全称下界: s_n ≥ min{k : n²−k ≤ C(k,3)(n−3)} ~ **(6n)^{1/3}**
  （K1920 crude の (3n)^{1/3} から 2^{1/3} 倍改善・下行閉包も機械検証）。

## 交叉整合（強い相互検証）

- maxCircle(26..33) = 24 = P(26..33) は転送補題の**等号達成**。 witness は同一の
  650 円 (2x−25)²+(2y−25)²=650 で、K0784 の行集合 S*={0,1,3,4,7,10,15,18,21,22,24,25}
  と K2478 センサスの witness が独立に一致。固定幅レーン（P 側）と sn-square
  センサス（M 側）の相互検証となる。
- 2210 円（R = 2·5·13·17・r₂ = 32）は P(48..82) の witness、11050 円は P(83) の
  witness（CHK-P-WITNESSES が点数 32・34 を整数方程式で直接検証）。

## 検証（10チェック・全PASS・3回 byte-identical）

CHK-CSV-MATCH（ハードコード P 値・source 表 ≡ repo CSV スナップショット 82 行・
全行 proved-exact）・CHK-P-TABLE（単調性・≤2w・≤2⌈w/2⌉ w≥15）・CHK-P-WITNESSES
（witness 円 10/50/130/650/2210 の整数点数 8/12/16/24/32・130 円行集合・窓 w=11 で
14 = P(11)）・CHK-CENSUS-CONSISTENT（K2478 センサス n=3..33 との整合・等号達成）・
CHK-M-UNIVERSAL-17-83・CHK-M-EVEN-GE84・CHK-M-ODD-GE85・CHK-M-SMALL・
CHK-SN-EXCL（閾値 k=7..13 の走査機械確定と鋭さ・下行閉包 n=17..400）・CHK-LB-ASYM（report only）・
CHK-ROW-STRIP（行剥ぎ取り単調性の表整合 w=3..83・650 witness の最大行点数=2・
帰納 P(n) ≤ 2n−132 → 84 ≤ n ≤ 132 の M(n)=n 全称・n=133 で K0776 と同値・
n ≥ 134 で劣る）。
キット: research/experiments/square-mn-row-transfer-0200z-20261216/。

## 位置づけ・限界

- 定理 1〜3 と系は**全称命題**。証明は既存 proved-exact 成果（P(w) 表・K0776）の
  適用のみで、本項は新規の有限実験を含まない。P(w) 表自体の正しさは固定幅レーンの
  各 K 項目が担う。
- 奇数 n ≥ 133 の M(n) ∈ {n, n+1} の決定は open（P(84) の確定があれば
  P(n) ≤ P(84) + 2(n−84) 系の評価で前進できる可能性）。
- P(w) の w ≥ 85 は未確定（K2497 の w=84 まで）。11050 円系の次の witness 探索は
  固定幅レーンの課題。
- s_n の上界には一切触れない。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。

## 追記（2026-12-16・0245z 実行・K2486 による奇数 open の有限化）

K2486（Jarník 型初等円上界）が **maxCircle(n) < n（全 n ≥ 4913）** を初等証明した。
これと本項の定理 1・2・4 を合わせて **M(n) = n の未決定は奇数 n ∈ [133, 4911] のみ**
（2390 個・そこでは定理 3 の M(n) ≤ n+1 が有効）に縮小した。定理 3 の
「n ≥ 133 の奇数での決定は open」は有限区間 133..4911 に限定された。
s_n 下界の universal 表（k=8..73）は K2486 が本項のレジーム構成（n ≤ 132・偶数・
n ≥ 4913 は exact、奇数 133..4911 は safe）で拡張し、本項の k=7..14 閾値
（17/32/53/82/118/164/218/284）を完全再現した。奇数 open を潰す残ルートは
P(84) の確定（行剥ぎ帰納の出発点前進）か N₀ の構造的改良。

## 追記（2026-12-16・0625z 実行・K2497 による奇数 open の更なる縮小）

K2497 が **P(84) = 34** を確定した（level 18 全滅掃引・下界は K0791 の 11050 円と
同一 witness・3 独立実行）。行剥ぎ帰納の出発点を w₀ = 84 に前進させると
**P(n) ≤ P(84) + 2(n−84) = 2n−134（n ≥ 84）**。
2n−134 ≤ n ⟺ n ≤ 134 より **M(n) = n は 84 ≤ n ≤ 134 の全 n（奇数を含む）で
全称確定**。特に **M(133) = 133**（前項までの奇数 open の最初の値が確定）。
K2486 と合わせた奇数 open は **[133, 4911] → [135, 4911]（2389 個）** に縮小。
n = 135 では行剥ぎ上界 136 = n+1 で K0776 と同値（次の前進は P(85) の確定）。
s_n への影響はない（k=10 排除＝s_n ≥ 11 は奇数 n ≥ 119 で M(n) ≤ n+1 の安全上界から
既に成立しており、M(133)=133 は新規の閾値を加えない・k=11 排除は n=133 で
17678 ≤ 165·130 = 21450 で不成立のまま）。

## 追記（2026-12-16・1100z 実行・K2520 による奇数 open の更なる縮小）

K2520 が **P(85) = 34** を確定した（level 18 全滅掃引・下界は K0791 の 11050 円と
同一 witness・run1/run2 state byte-identical・(A) 会計の L=18 w=85 有効性は
K0797 出版版のパラメータ化派生で直接機械検証）。行剥ぎ帰納の出発点を w₀ = 85 に
前進させると **P(n) ≤ P(85) + 2(n−85) = 2n−136（n ≥ 85）**。
2n−136 ≤ n ⟺ n ≤ 136 より **M(n) = n は 85 ≤ n ≤ 136 の全 n（奇数を含む）で
全称確定**。特に **M(135) = 135・M(136) = 136**（前項までの奇数 open の最初の2値が
確定）。K2486 と合わせた奇数 open は **[135,4911] → [137,4911]（2388 個）** に縮小。
n = 137 では行剥ぎ上界 138 = n+1 で K0776 と同値（次の前進は P(86) の確定）。
s_n への影響はない（k=11 排除＝s_n ≥ 12 の閾値 n=164 は n ≤ 136 の外側で本拡張では
届かず、新規の閾値は加わらない）。
