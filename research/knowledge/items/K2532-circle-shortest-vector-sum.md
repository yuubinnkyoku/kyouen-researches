---
id: K2532
title: "短ベクトル和による Jarník 円上界の改良: maxCircle(n) < n（n ≥ 182）と M(n)=n の全称範囲 [17,136]∪[182,∞)・奇数 open [137,181]（23 個）への縮小・s_n ≥ LB'(n) の有効域 [182,∞) への拡張・N_k 表の確定（k=12..40）"
kind: theorem
status: proved
topics:
- curve-size-census
- counting-bound
- geometry
- universal-theorem
- circle-lattice-points
- minimum-maximal-size
aliases:
- shortest vector sum cap S(k) shells
- distinct lattice vectors length sum lower bound
- maxCircle(n) < n universal n >= 182
- M(n) = n all n >= 182 both parities
- odd open range 137..181 finite 23
- average monotonicity S(k)/k increasing
- N_k table 12..40 true values unclipped
relations:
- type: extends
  target: K2529
  note: 万有弦予算 Σ|v| ≤ b·(n−1)（b = 122901/23956）を継承し、弦ベクトルの本数側（m ≤ n−1）を「相異なる非零格子ベクトルの長さ総和 ≥ S(m)」の短ベクトル和下界で支配。閾値 664 → 182（3.65 分の 1）。K2529 の三分法（caseA/fits/wrap）は不要になり補題Bのみ使用
- type: extends
  target: K2486
  note: 補題V（弦ベクトルの相異性）= K2486 補題 1 を継承。M(n)=n の全称範囲を [17,136]∪[664,∞) から [17,136]∪[182,∞) へ拡張
- type: extends
  target: K2482
  note: 奇数 open を [137,663]（264 個）から [137,181]（23 個）へ 11.5 分の 1 に縮小。s_n universal 表のレジームを「n ≤ 136・n ≥ 182 は exact・奇数 137..181 は safe M ≤ n+1」に更新
- type: extends
  target: K2478
  note: s_n ≥ LB'(n) の M(n)=n による供給域を [664,∞) から [182,∞) へ拡張。N_12=182・N_13=218・N_14=284・N_15=362・N_16=453・N_17=558・…・N_40=9137（K2482/K2529 の domain-clipped でない真値）
artifacts:
- path: research/experiments/circle-svsum-cap-1540z-20261216/scripts/circle_svsum_cap.js
  role: verifier
  note: 2301 チェック（π≤355/113 Machin 型証明書・√2/√3 有理境界・殻列挙 2820 本 299 殻の独立 r2 検査・S(k) の個別整列との交叉 k=1..260・平均単調 k=1..2600・閾値 n₀=182 と最小性・[182,2000] 全数・尾部 n>2000・LB' 表・N_k・K(n) 表・変異 5 点 kill）。BigInt 有理数・決定論的・約 3 秒
- path: research/experiments/circle-svsum-cap-1540z-20261216/output/log.json
  role: data
  note: 全検査結果（allPass=true・3 回 byte-identical・sha256 90d28305…）・N_k 表（k=12..40）・K(n) 表・スポット検査（n=2001..10⁶）
- path: research/experiments/circle-svsum-cap-1540z-20261216/README.md
  role: documentation
  note: 証明全文（補題V・B・S・A・尾部処理・閾値決定）と導出値の一覧
- path: research/experiments/circle-chordbudget-xcheck-1540z-20261216/scripts/xcheck_circle_chordbudget.sh
  role: verifier
  note: K2529 キットの第三者 xcheck（X0 再hash 3/3・X1 3 回再実行 byte-identical・X2 外部変異 3 種 kill・X3 主張整合）。PASS=7 BAD=0
scope: 標準 n×n 整数格子盤（任意 n ≥ 3）。定理は初等幾何のみの全称命題で、有限実験・センサスに依存しない。解析的入力は π ≤ 355/113（Machin 型機械証明）・√2 ≤ 577/408・√3 ≥ 265/153 のみ（arcsin 凸性・三分法は不要）
evidence: universal_elementary_proof_with_exact_rational_machine_verification_of_the_shortest_vector_sum_threshold
---

# 短ベクトル和による Jarník 円上界の改良

## 定義

K2478/K2482/K2486/K2529 と同一: **M(n) := n×n 標準整数格子盤内の単一の直線または円が
載せる格子点数の最大値**、maxCircle(n) := 円の側の最大、M(n) = max(n, maxCircle(n))。
**S(k) := 非零格子ベクトル（(x,y) ≠ (0,0), x,y ∈ Z）の長さ √(x²+y²) を昇順に
並べたときの最初の k 個の和**（同順位の並びは任意・和は一致）。
**ℓ_j := 昇順 j 番目の長さ**（S(k) = ℓ_1+…+ℓ_k）。

## 主定理（全称・証明つき）

**maxCircle(n) < n（全 n ≥ 182）。** したがって **M(n) = n（全 n ≥ 182・奇数も含む）**。

### 証明

円周上の格子点を円周順に並べ、隣接 2 点の差ベクトル（弦ベクトル）を
v_1, …, v_m とする（m = 円上の点数）。

**補題V（K2486 補題 1）**: v_1, …, v_m は互いに相異なる非零格子ベクトルである。

**補題B（K2529 万有弦予算）**: Σ|v_i| ≤ 2π√(2/3)·(n−1) ≤ b·(n−1)、
b = 2·(355/113)·(577/408)·(153/265) = 122901/23956 ≈ 5.130281。
（円周 = 2πr、r ≤ d/2、d = (n−1)√2 は盤内 2 点距離の厳密上界。√2 は r の
√2 と打ち消し、√3 は円周上の格子点間距離の構造的下界から。π ≤ 355/113・
√2 ≤ 577/408・√3 ≥ 265/153 は BigInt 有理数証明書つき。K2529 の三分法は
この上界の導出に不要で、補題B のみ継承する。）

**補題S（短ベクトル和）**: 相異なる m 個の非零格子ベクトルの長さの総和は
S(m) 以上である。
証明: m 本の長さを昇順に ℓ_(1) ≤ … ≤ ℓ_(m) とすると、各 i に対し
ℓ_(i) ≥ ℓ_i（全体の昇順 i 番目）。なぜなら ℓ_(i) < ℓ_i なら、この m 本の中に
ℓ_i 未満の長さが i 本あることになり、全体でも ℓ_i 未満は i−1 本以下でなければ
ならない（ℓ_i が昇順 i 番目の定義）ことに矛盾する。よって
Σℓ_(i) ≥ Σℓ_i = S(m)。∎

**主張**: S(n) > b·(n−1) ならば m ≤ n−1。
証明: m ≥ n と仮定すると、補題V・S より Σ|v_i| ≥ S(m) ≥ S(n)（S は真に増加:
ℓ_j > 0）> b·(n−1) ≥ Σ|v_i|（補題B）で矛盾。∎

**補題A（平均単調）**: S(k)/k は広義単調増加。
証明: ℓ_{k+1} ≥ ℓ_i（i ≤ k+1）なので ℓ_{k+1} ≥ S(k+1)/(k+1)。
S(k+1) = S(k) + ℓ_{k+1} ≤ (k+1)ℓ_{k+1} を代入して k·ℓ_{k+1} ≥ S(k)、
すなわち ℓ_{k+1} ≥ S(k)/k。よって S(k+1)/(k+1) = (S(k)+ℓ_{k+1})/(k+1) ≥
(S(k)+S(k)/k)/(k+1) = S(k)/k。∎

**尾部処理**: n > 2000 では補題Aより S(n)/n ≥ S(2000)/2000 > b（殻列挙で
厳密計算・S_lo(2000)/2000 ≈ 16.85 > 5.13）、よって S(n) > b·n > b·(n−1)。
n ≤ 2000 は全数直接検査（BigInt 有理数）。

**閾値の決定**: S_lo(n) > b·(n−1) を満たす最小の n が **n₀ = 182**
（S_lo(182) ≈ 930.50906023319 > 928.5807730839873 = b·181）。
最小性: S_hi(181) < b·180 なので、この手法では n = 181 を証明できない
（n₀ は手法の閾値として正確）。n₁ = 184（S_lo(n) > b·n の最小）。∎

## 系

1. **M(n) = n の全称範囲は [17,136] ∪ [182,∞)**（K2482/K2520 の [17,136] と
   本定理の合わせ技・奇数も含む）。奇数 open は **[137,181] の 23 個**
   （K2529 の [137,663]（264 個）から 11.5 分の 1 に縮小・K2486 の
   [137,4911]（2388 個）から 104 分の 1）。
2. **s_n ≥ LB'(n) = min{k ≥ 4 : n²−k ≤ C(k,3)(n−3)}（全 n ≥ 182）**
   （K2478 の計数必要条件に M(n)=n を供給）。閾値表（k → 最小 n・
   domain-clip なしの真値）:
   12→182・13→218・14→284・15→362・16→453・17→558・18→678・19→814・
   20→967・21→1138・22→1328・23→1538・24→1769・25→2022・26→2298・
   27→2598・28→2923・29→3274・30→3652・31→4058・32→4493・33→4958・
   34→5454・35→5982・36→6543・37→7138・38→7768・39→8434・40→9137。
   K2482 の行転送の値（13→218・14→284）と一致。K2529 の表の
   N_12..N_16 = 664 は domain-clip によるもので、真値は上記のとおり
   （N_17 = 558 < 664 であることも含め機械検証）。
3. **K(n) := max{k : S_hi(k) ≤ b·(n−1)}**（予算内に収まる相異なる弦ベクトルの
   最大本数・maxCircle(n) ≤ K(n) の補強上界）: K(664) = 433（K2529 の
   663.93 ≈ 664 の厳密値・K(664) < 664 は K2529 の閾値と整合）・
   K(4913) = 1648・K(181) ≥ 181（181 では弦予算上界が効かない）。

## 上界の明示形

maxCircle(n) ≤ K(n) で、補題A（平均単調）により K(n) = O(n^{2/3}) が従う
（S(k) ≥ c·k^{3/2} の Jarník 型殻計数と併せ、定数は弦予算との釣り合わせで
決まる）。真の漸近は n^{o(1)} 程度と予想される（K2486 と同じ予想）。

## 位置づけ・限界

- 定理・系は**全称命題**。証明は補題V・B・S・A・尾部の初等論法のみ。
  解析的入力は π ≤ 355/113・√2 ≤ 577/408・√3 ≥ 265/153 の 3 定数
  （K2529 から arcsin 凸性・三分法が不要になり入力は減った）。
  数値判断（殻列挙・S(k) の上下界・平均単調・閾値・LB' 表・N_k・K(n)）は
  すべて BigInt 有理数で機械検証（2301 チェック・allPass・3 回
  byte-identical・変異 5 点 kill）。
- n₀ = 182 は「弦予算 × 短ベクトル和」手法の閾値。181 では
  S_hi(181) < b·180 で証明不能（最小性は機械検証）。定数側の改良余地は
  b の有理近似損失（~1.6×10⁻⁴）のみで閾値は動かない。
- 殻列挙は |v| ≤ 30（2820 本・299 殻）で S(2000) までを厳密にカバー
  （2000 本目は |v| = 30 殻内・CHK-SVEC/CHK-BRUTE で独立検査）。
- 奇数 n ∈ [137,181] の M(n) の決定、P(w) の w ≥ 86、s_n の上界には
  一切触れない。奇数 open を潰す残ルートは P(86) 確定（行剥ぎ帰納の
  出発点前進）か円側の個別上界改良。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。

## K2529 キットの第三者 xcheck（副成果）

出版済みキット circle-chordbudget-cap-1535z-20261216 に対する独立検証を
research/experiments/circle-chordbudget-xcheck-1540z-20261216/ に記録:
X0 fetch 正本の再 hash 3/3 PASS・git blob SHA 4 件のローカル再計算一致・
X1 出版スクリプト 3 回再実行が出版 log.json と byte-identical・
X2 外部変異 3 種（π 定数・予算分子・予算分母）すべて kill・
X3 出版主張（n₀=664・D*=507/64・checkCount=4565・奇数 open 264 個）と整合。
PASS=7 BAD=0・3 回実行 byte-identical。

## 検証キット

research/experiments/circle-svsum-cap-1540z-20261216/
（scripts 1 点・output 1 点・README・MANIFEST-sha256・計 4 ファイル）。
実行 `node scripts/circle_svsum_cap.js`（依存なし・決定論的・約 3 秒）。

## 追記（2026-12-16・1615z 実行・K2533 による閾値低下 182 → 116 と本項キットの第三者 xcheck）

K2533（原始方向接頭和）が本項の証明構造（補題V × 補題B × 接頭和下界 ×
補題A）を継承し、補題V の本体である「有向方向の相異性」を計数に反映した:
弦ベクトルを v_i = t_i·w_i（w_i はその方向の原始格子ベクトル）と分解すると
Σ|v_i| ≥ Σ|w_i| ≥ P(m)（P は互いに異なる有向方向の原始ベクトル長の接頭和）。
本項の S(m)（全非零ベクトル・原始性不要）に対して P(m) ≥ S(m)
（P の列挙集合は S の部分集合 → 同本数の接頭和は大きい）であり、
P による下界は厳密に強い。**maxCircle(n) < n の閾値は 182 から 116 に改善**
（b·(n−1) 規約・P_lo(116) > b·115・最小性 P_up(115) ≤ b·114・
b·n 規約では 118 対 本項 184）。K2482 と合わせて **M(n) = n は全 n ≥ 17 で
確定・奇数 open [137,181]（23 個）は完全消滅**。s_n 表は **N_12 = 163**
（本項の 182 から改善）・他行（N_13..N_32）は本項と不変、exact レジームは
全 n ≥ 17 に拡張（奇数 163..181 の 10 個は s_n ≥ 12 が exact に・旧 safe 11）。
また本項キットの第三者 xcheck を K2533 キットが実施: S・b·(n−1) で
閾値 182・S_lo(182) = 930.5090602332745（本項公刊 ≈ 930.50906023319 と
1.4×10⁻¹⁰ 一致）・b·181 = 928.5807730839873（桁まで一致）・最小性
S_up(181) ≤ b·180 を独立実装で完全再現（CHK-THRESH-S-NM1）。
## K2532 キットの第三者 xcheck（1605z 長期レーン・第二 vantage）

長期レーン 1605z セッション（2026-12-16・公開データのみ・mount 不使用）による
circle-svsum-cap-1540z-20261216 キットの第三者検証を
research/experiments/circle-svsum-xcheck-1605z-20261216/ に記録。
上記 1615z 追記（K2533 kit 内での閾値値再現）とは独立の第二 vantage:

- **X0** 3/3: 出版 3 ファイルの fetch 再 hash が MANIFEST-sha256 と全件一致
  （README e2836ed1…・log.json 90d28305…・script 0de730dc…）。
- **X1** 3 回 byte-identical: 出版 verifier を 3 回再実行し、いずれも出版
  output/log.json と cmp で一致（checkCount=2301・allPass・rc=0×3）。
- **X2** 外部変異 5 種すべて kill（π 355→354 は CHK-PI・予算分子 +10000 は
  CHK-CONST-budget・殻 s=25 ドロップは CHK-SVEC-total (2808≠2820)・isqrt +1n は
  CHK-SELF-1・交叉値 N_13 218→217 は CHK-SN-cross-13）。
- **XR** 独立実装 29/29 PASS: kit script とコードを共有しない実装で
  殻 299・総ベクトル 2820（独立 r2 数え上げ）・b 既約性と K2529 BUD 等値・
  π<355/113（独立 Leibniz 境界）・**閾値 n₀=182・n₁=184 を P=10^12 と P=10^18 の
  二精度で確認**・[182,2000] 全数・最小性 S_hi(181)<b·180・尾部・
  N_k（k=12..40）全 29 値・LB'(664)=17・LB'(4913)=32・K(664)=433・K(181)=181・
  K(4913)=1648・平均単調補強 kmin=4/cert=2597・奇数 open 23 個・
  スポット n=2001..10⁶ を再導出し全一致。3 回実行 byte-identical。
- **ERRATUM（prose only）**: kit README の「関連」末尾が本結果の knowledge 項目を
  「K2530」と記載しているが、正しくは K2532（K2530 は並走丸130レーンの sixer 項目）。
  データへの影響なし・kit 本体の修正は出版者判断。

XCHECK1605Z_OK PASS=11 BAD=0 + XR 29/0。主張の内容は不変（第二 vantage の確立）。

## 追記（2026-12-16・1625z 実行・K2534 による予算側改良と第三者再現の追積み）

K2534（Barbier/Cauchy 周長・直径予算 B = π√2 ≤ 204835/46104）が本項の S(m) を
そのまま使用して **S × Barbier の閾値 135** を得た（S_lo(135) = 595.963152636 >
595.347258372 = B·134・最小性 S_hi(134) < B·133）— 本項の 182 から 47 改善。
ただし K2533 の P(m) ≥ S(m) 優越により P × Barbier の閾値 89 に支配される
（K2534 が主定理として出版）。本項キットの第三者再現は K2534 でも第三 vantage
として維持: 閾値 182・184・S_lo(182) = 930.50906023319 桁一致・K(664) = 433・
K(4913) = 1648・N_k 表 k=13..40 の 28 値一致・殻 2820 vector / 299 shell 一致
（CHK-K2532-CROSS・CHK-NK-CROSS・CHK-SHELLS）。