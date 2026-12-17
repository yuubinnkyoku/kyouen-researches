---
id: K2543
title: "有理中心格子円の剰余類理論（RC・OB'・EX）と中心分母の完全分類: 分母別最小 M・初出表 n≤22・盤フィット則・2010z evidence erratum 1 件"
kind: proposition
status: proved
topics:
- circle-lattice-points
- census
- number-theory
- geometry
- rational-center
- residue-class-parametrisation
- first-appearance
aliases:
- residue-class parametrisation of rational-center lattice circles
- one residue class of representations of M
- orbit bound r2(M) >= 4m for denominator q0 >= 3
- EX witness g=(1+q0)+q0i with M=N(g)^4 for every q0
- center denominator first-appearance table up to n=22
- board-fit rule first(q0) in {n_full, n_full-1}
- census achieves minq minimum M for all 11 appearing denominators
- n=9 nonhalf denominator fact corrected to {4:16, 6:20}
relations:
- type: extends
  target: K2533
  note: 盤円センサス n=3..19 の完全再現（unique・m≥5・非半整数中心・隅クラスすべて出版値と一致）の上に、中心分母という新軸の完全分類を追加した
- type: extends
  target: K2540
  note: センサス閉形式（隅クラス別）の円データに分母ヒストグラムを付与。非半整数中心円でも隅≤2は不変（OB'-CENSUS 136,707 円で違反 0）
- type: corroborates
  target: K2541
  note: 2010z xcheck kit の CEN-4 計数（36/124/240/416/756・n=9..13 集計 {3:72,4:688,6:808,14:4}）を完全再現し、evidence 1 件の erratum（n=9 分母文言）を確定・in-place 修正した
- type: relates
  target: K2542
  note: 盤フィット則は弦多角形・方向窓系（K2539-K2542）とは独立な円側の構造。n≥23 の初出予測（first(18),first(34)∈{24,25} 等）は将来のセンサス拡張で検証可能
- type: relates
  target: K2544
  note: 2145z 構造補題（INERT・TWO・REDUCE・EX'・LIFT'）による minq の完全拡張。q0=1..64 全 62 値の大域最小確定・28 新値・LIFT 反例 m=15 は K2544 に移管
artifacts:
- path: research/experiments/circle-center-denominator-2035z-20261216/scripts/rc_theory.py
  role: verifier
  note: 定理 RC・OB'・EX の機械検証。EX witness q0=1..64（z≡1 (mod q0)・|z|²=N(g)⁴・5 点・N(g) の素因数すべて ≡1 mod 4）・OB'-CENSUS（n=3..19 の m≥5 円 136,707 個すべてで r₂(M)≥4m・M≡cu²+cv² (mod cd)・違反 0）・RC-SCAN（非半整数 31,960 円+q0≤2 抽出 500 円で剰余類列挙=幾何スキャン・盤内点⊆類点・m_class≥m_board・違反 0）・CROSS（センサス分母別最小 M = minq 最小 M）
- path: research/experiments/circle-center-denominator-2035z-20261216/scripts/census_denom.py
  role: verifier
  note: 盤円センサス n=3..19（3 点組完全列挙・訪問回数 C(m,3) から m を復元・中心仮定なし・単一 int パックキー）。CHK-PERN（unique 34..5369662）・CHK-M5（n=13..19・n=3..12 計 7966）・CHK-NONHALF（n=9..13）・CHK-CORNER（n=13..16）・CHK-DIRECT（n≤8 直接再計算）全 PASS
- path: research/experiments/circle-center-denominator-2035z-20261216/scripts/minq_search.py
  role: verifier
  note: 分母別最小 M 探索（q0=1..64・M≤2×10⁶ 完全・RC パラメトリーで原始類≥5 表現を探索）。q0∈{1,2,3,4} は下界一致で大域最小証明済み（5/10/325/325）。q0=33,35..41,43..45,47..64 は 2×10⁶ 内に存在せず（EX が存在保証）
- path: research/experiments/circle-center-denominator-2035z-20261216/scripts/probe_nonhalf_ext.py
  role: verifier
  note: 非半整数中心センサス拡張 n=19..22（cd≤2 キーを計数前に除去しても訪問数は不変という補題で m 復元は完全・n=19 で census と円行レベル一致・各 m≥5 円を RC 剰余類列挙で独立検証・OB'・合同式チェック）。n=22 は list+sort で ~400MB
- path: research/experiments/circle-center-denominator-2035z-20261216/scripts/census_summary.py
  role: verifier
  note: 集約器（12 checks: 出版値交叉・2010z 集計一致・n=9 分母訂正 {4:16,6:20}・probe=census@19・初出表・census_minM=minq_minM 11/11・盤フィット則 32/32・rc-log 整合）
- path: research/experiments/circle-center-denominator-2035z-20261216/output/census-summary.json
  role: data
  note: per-n コンパクト行（n=3..22）・拡張初出表・分母別最小 M・集計
- path: research/experiments/circle-center-denominator-2035z-20261216/output/witness-circles.json
  role: data
  note: 証人円 235 個（n=9 非半整数 36 全部・初出最小 M 証人 11・n=13 分母14 全 4・n=22 分母5 全 52・分母22 全 124・RC-SCAN 除外 R²>144 の 8 円）
- path: research/experiments/circle-center-denominator-2035z-20261216/output/minq-table.json
  role: data
  note: q0=1..64 の最小 M・原始類・点座標・bbox・n_full・軌道・下界
- path: research/experiments/circle-center-denominator-2035z-20261216/README.md
  role: documentation
  note: 定理証明全文・初出表・盤フィット則・erratum 開示・再現手順・エピステミック状態
- path: research/experiments/circle-center-denominator-xcheck-2145z-20261216/README.md
  role: verification
  note: 2145z 第三者 xcheck（X0 完全性・X1 3回 byte-identical・X2 変異 6/6・XR-1..6 独立 minq・XR-C 独立センサス n=3..19 要素一致・XR-W 235 witness・XR-EX/EX'）
- path: research/experiments/minq-structure-extension-2145z-20261216/README.md
  role: data
  note: minq 構造補題と完全表（INERT・TWO・REDUCE・EX'・LIFT'・FIRSTHIT・q0=1..64 全 62 値・3回 byte-identical・独立再検証 28/28）
scope: 標準 n×n 整数格子盤の盤円（盤内 3 点を通る円）と、分母 q0 の有理中心をもつ格子円（盤に依存しない）。定理 RC・OB'・EX は全称（手証明つき）。センサス・minq・盤フィット則は有限範囲の完全列挙による事実で、全称主張とは明確に区別する
evidence: hand_proofs_with_exact_integer_machine_verification_plus_complete_enumeration_census_n3_22_and_minq_exhaustive_search
---

# 有理中心格子円の剰余類理論と中心分母の完全分類

## 定義

盤円 := n×n 盤内の相異なる 3 点を通る円（中心は盤外でもよい）。円の
不変量: 中心 (cu/cd, cv/cd)（gcd(cu,cv,cd)=1・cd>0）と base =
cd·|p|²−2(cu·px+cv·py)（円上で一定）。M := cd·base+cu²+cv² =
cd²R²。**中心分母** := cd（既約なので中心の真の分母 q0）。**非半整数
中心** ⟺ cd≥3（cd≤2 が半整数中心と恰好: cd|2cu かつ cd|2cv なら
gcd=1 と矛盾）。r₂(M) := M=a²+b² の表現数（順序・符号込み）。

## 定理 RC（剰余類パラメトリー・全称・手証明）

中心 w0/q0（既約）・半径 R の円の格子点は P=(z+w0)/q0（z∈Z[i]・
|z|²=M=q0²R²∈Z・z≡−w0 (mod q0)）と一対一対応。円の格子点数 =
「M のガウス整数表現のうち剰余類 u=−w0 (mod q0) に落ちるもの」の個数。

*証明*: P 格子点 → z=q0P−w0 は |z|²=q0²R²=M・z≡−w0。逆は
|P−w0/q0|²=M/q0²=R²。写像は互いに逆で全単射。∎

## 定理 OB'（軌道下界・全称・手証明）

q0≥3 では任意の原始類 u（gcd(u1,u2,q0)=1）の D₄ 軌道は ≥4。よって
分母 q0≥3・m 点の円は r₂(M)≥4m。特に m≥5 なら r₂(M)≥20 なので
M≥325（min{M: r₂(M)≥20}=325=5²·13・d=(2+1)(1+1)=6・初等）。

*証明*: 軌道 <4 は u=(0,0)（非原始）か (a,0) 型で a≡0 (mod q0)（→
q0|gcd・q0=1）か (a,a) 型で 2a≡0 (mod q0)（→ q0≤2）。q0≥3 では
いずれも不可。軌道の元はすべて同じ |u|² mod q0 を与える原始類で、
M の表現に対応するので r₂(M)≥軌道サイズ·m。∎

## 定理 EX（存在・全称・手証明）

任意の q0≥1 に対し中心 ((q0−1)/q0, 0)・M=N(g)⁴（g=(1+q0)+q0i・
N(g)=2q0²+2q0+1）の円はちょうど 5 つの格子点 z_j=g^j·ḡ^(4−j)
(j=0..4) をもつ。N(g) は奇数で素因数はすべて ≡1 (mod 4)
（p≡3 (mod 4) が a²+b² を割るなら p|a,p|b・a=1+q0,b=q0 → p|1）。
q0=1..64 で機械検証済み。

## センサス（n=3..19 出版値完全一致 + n=20..22 非半整数拡張）

3 点組完全列挙・訪問回数 C(m,3) による m 復元（メンバシップスキャン
不要）。unique n=3..19・m≥5（n=13..19 = 5063/7683/11393/15581/21467/
28908/38646・n=3..12 計 7966）・隅クラスはすべて出版値と一致。

**非半整数中心 m≥5 円の per-n 個数**: n=3..8: 0・n=9..19: 36/124/
240/416/756/1288/2332/3552/5200/7428/10596（2010z CEN-4 と n=9..13
で完全一致）・n=20..22（probe）: 14800/19736/26184。計 92,688。

**初出表**（m≥5・盤ごと・n=3..22 完全）: 2→n4(5個)・1→n5(5)・
4→n9(16)・6→n9(20)・3→n12(24)・14→n13(4)・10→n15(40)・8→n17(12)・
7→n19(20)・**5→n22(52)**・**22→n22(124)**。

## minq（分母別最小 M・q0=1..64・M≤2×10⁶ 完全探索）

RC パラメトリーで各 q0 の最小 M を完全探索（候補は r₂(M)≥20 の
スーパーセット・64,043 個）。q0∈{1,2,3,4}: 5/10/325/325 は下界と
一致し**大域最小が証明済み**。q0≥5 の値も大域最小（2145z erratum:
当初「M≤2×10⁶ での最小」と過小主張していたが、OB' により works
する M は r₂≥20 を満たし、候補列挙は r₂≥20 の M≤2×10⁶ の完全
集合で昇順 first-hit なので、見つかった値はすべて大域最小）:
5:2873・
6:650・7:4225・8:4225・9:27625・10:5746・11:27625・12:71825・
13:61625・14:8450・15:571909・16:69745・17:105625・18:55250・
19:160225・20:433381・21:929305・22:55250・23:386425・24:416585・
25:1623449・26:123250・27:1147925・28:801125・29:1022125・30:811801・
31:1050625・32:801125・34:211250・38:320450・42:1858610・46:772850。
q0=33,35..41,43..45,47..64 は 2×10⁶ 内に存在せず（EX 定理が存在保証）。

## 盤フィット則（n≤22・q0≤64・M≤2×10⁶ で完全検証）

n_full(q0) := minq 最小円の全格子点を含む最小盤辺
（max(x幅,y幅)+1）。

1. **出現則 32/32**: q0 が n≤22 センサスに出現 ⟺ n_full(q0)≤22。
   ⟸ は自明（最小円を配置）。⟹ の不在側は有限完全列挙の事実
   （n_full>22 の q0 は n=3..22 のどこにも m≥5 円なし。大きな M で
   タイトな円がより小さい盤に収まる可能性は原理的に残るが n≤22
   では起きていない）。
2. **初出則 11/11**: first(q0) ∈ {n_full(q0), n_full(q0)−1}。
   −1（切り取り・最小円 m=6 点の 1 点盤外でも m≥5）は q0∈{3,4,10}。
   q0=5 は bbox 両軸の端点が同時に落とせず −1 にならない
   （52 円すべて M=2873・m=5）。
3. **最小 M 達成 11/11**: 出現分母のセンサス最小 M = minq 最小 M
   （1:5・2:10・3:325・4:325・5:2873・6:650・7:4225・8:4225・
   10:5746・14:8450・22:55250）。

**予測（反証可能・2305z erratum 修正済み: q0=46・62 を追加）**: 
first(18),first(34)∈{24,25}・first(26),first(38)∈{27,28}・
first(11)∈{30,31}・first(13),first(16)∈{33,34}・first(9)∈{36,37}・
first(46)∈{37,38}・first(17)∈{38,39}・first(12),first(62)∈{40,41}。
全 q0 での初出則は**予想**（11/11 支持・2305z に 13/13 に拡大: K2546）。
n=26 以降が現パックレイアウト上限（n=23..25 は 2305z kit で拡張済み）。

## OB'-CENSUS・RC-SCAN（機械検証）

n=3..19 の m≥5 円 136,707 個すべて: q0≥3 で r₂(M)≥4m・
M≡cu²+cv² (mod cd)・違反 0。非半整数 31,960 円（R²≤144）+ q0≤2
抽出 500 円: 剰余類列挙=幾何スキャン・盤内点⊆類点・m_class≥m_board・
違反 0（R²>144 除外 8 円は n=19・M=2465・D₄軌道・witness 収録）。

## erratum（2010z kit evidence・in-place 修正済み・開示）

`research/experiments/circle-70-closure-xcheck-2010z-20261216/evidence/
census-nonhalf-notes.md` の「n=9 の非半整数中心はすべて四半整数
（分母 4）」は**誤り**。正しくは **{4: 16, 6: 20}**（m 分布
{5:32,6:4}・計数はすべて正しい・誤りはこの一文のみ）。2010z
セッションログ 28-29 行目も同一文言を繰り返す（歴史記録のため
修正せず本項と kit README で開示）。証人: witness-circles.json
n9_nonhalf_all36（例: 中心 (17/6,23/6)・M=650・R²=325/18・盤内
5 点 (1,0),(0,7),(2,8),(6,1),(7,3)・盤外 (−1,2)・r₂(650)=24≥20）。
2010z xcheck の CEN-4 は計数検証でありこの文言を対象外
（「erratum なし」主張と矛盾しない）。同 kit の MANIFEST-sha256 を
更新済み。2010z kit README 88 行目「中心分母 4 と 6」は当初から正しい。

## エピステミック状態

- RC・OB'・EX: 全称・手証明つき（OB' の M≥325 は m≥5・q0≥3 で全称）。
- minq: M≤2×10⁶ 完全。**2145z erratum・拡張**: 出版 34 値はすべて
  大域最小（当初の「q0∈{1,2,3,4} のみ」は過小主張・本文修正済み）。
  K2544 の構造補題により q0=1..64 全 62 値が大域最小として確定。
- センサス n=3..19: 出版値完全一致・完全列挙。n=20..22: 非半整数
  に限定した完全列挙（n=19 で census と円行一致で交差検証）。
  半整数中心の n=20..22 個別データは未取得（unique・m5 総数含む）。
- 盤フィット則: n≤22・q0≤64・M≤2×10⁶ の有限全称。一般初出則は予想。
- 決定性: 全 5 スクリプト 3 回 byte-identical（stdout 同梱・
  MANIFEST-sha256 参照）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。

## 次の課題

1. **完了（2305z・K2546）**: n≥23 へのパックレイアウト拡張と初出
   予測の検証。first(18)=first(34)=25 で予測的中（n_full 側）。
2. **完了（2145z・K2544）**: minq を 10⁸ まで拡張し q0=33..64 の
   最小 M をすべて確定（28 新値・上界も EX' で (1+q0²)⁴ に改良）。
   13·17 族の理論化は K2544 の次課題へ移管。
3. 分母 3/6 円の幾何学的特徴づけ（2010z 残課題の継承）:
   n=9 の分母 6 円はすべて M=650（=minq(6)）で D₄ の鏡像配置。
4. 半整数中心を含む n=20..22 のフルセンサス（メモリ ~1.5GB・
   list+sort で n=22 は可能な見込み）と unique n=20..22 の確定。

## 2145z 追記（xcheck・erratum・完全拡張）

第三者 xcheck kit `research/experiments/circle-center-denominator-xcheck-2145z-20261216/`
（X0: 23 ファイル sha256/git blob 一致・X1: 5 スクリプト 3 回
byte-identical・X2: 変異 6/6 検出（2 件はバイト比較のみで検出）・
XR-1: 独立実装で minq 表 64/64 完全一致・XR-2: 大域最小 34/34・
XR-C: 第三の方法でセンサス n=3..19 を再列挙し m≥5 円 136,707 個が
要素単位で完全一致・XR-W: witness 235 行・XR-FA・XR-EX/EX'）で本項の
全成果を検証した。**出版計数・表値に誤りは 1 件もなかった**。

**erratum（本項自身・過小主張・本文修正済み）**: minq 節と
エピステミック状態の「q0≥5 は大域最小性を主張しない」は過小主張
だった。minq_search.py 自身の論理（OB' ⟹ works する M は r₂≥20・
候補は r₂≥20 の M≤2×10⁶ の完全列挙・昇順 first-hit）により出版
34 値はすべて大域最小。あわせて frontmatter の kind: theorem を
VOCABULARY 準拠の proposition に修正した（schema 違反の訂正）。

**完全拡張（K2544 へ移管）**: 構造補題 INERT・TWO・REDUCE・EX'・
LIFT' により minq(q0) は制限族（2^s·1mod4 素因数のみ・s≤1）に
帰着し、FIRSTHIT 走査で **q0=1..64 全 62 値が大域最小として確定**
（28 新値・最大 q0=63: 45,351,085・kit `minq-structure-extension-2145z-20261216/`）。
LIFT 等号則 minq(2m)=2·minq(m)（m 奇数）は 16 対中 15 の成立で
全称予想は反例 m=15（minq(30)=811801 < 2·571909）で否定。

## 2305z 追記（初出表 n=25 拡張・予測リスト erratum）

**first(18) = first(34) = 25**（n=23, 24 に新分母なし・n=25 で初出）。
本項の予測 first(18),first(34)∈{24,25} は的中（n_full 側・切り取り
不成立）。盤フィット則は 13/13 に拡大（切り取り側は q0∈{3,4,10} の
まま）。census_minM = minq も新分母を含む出現全分母で 13/13
（18: 55250・34: 211250 = K2544 の大域最小）。詳細・検証層は K2546 と
kit `research/experiments/first-appearance-n23-25-2305z-20261216/`。

**erratum（本項・予測リストの表示取りこぼし・in-place 修正済み）**:
出版時の予測リストは n_full ≤ 41 の範囲を掲載しながら q0=46
（n_full=38 ⟹ first(46)∈{37,38}）と q0=62（n_full=41 ⟹ 
first(62)∈{40,41}）を落としていた（first(17)∈{38,39}・
first(12)∈{40,41} は掲載済み）。minq 表からの予測生成時の
取りこぼし。数値・定理・既掲載予測への影響なし。

## 0045z 追記（盤フィット則の窓形反例・ncut* 形への拡張）

本項の盤フィット則（K2547 で類不変量 nfull* に訂正した窓形
first(q0)∈{nfull*(q0), nfull*(q0)−1}）の全称形は **q0=11 で反例**:
first(11)=28（n=28 完全 3 点組列挙・48 円すべて M=27,625）に対し
nfull*(11)=30（K2547 監査値）で窓 {29,30} の外（nfull*−2）。
弱形 first(q0)≤nfull*(q0) は存続（出現 22 値で 22/22）。
正しい不変量は ncut*(q0)（全 admissible M 上の min ncut5・5 点部分
集合の最小スパン）で、first(q0)=ncut*(q0) が出現 22 値で 22/22 の
予想として提示。詳細・検証層は K2549 と kit
`research/experiments/first-appearance-n28-41-0045z-20261217/`。
