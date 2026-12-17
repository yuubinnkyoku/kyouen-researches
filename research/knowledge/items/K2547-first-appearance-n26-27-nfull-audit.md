---
id: K2547
title: "初出表の n=27 拡張: first(26)=26（予測窓 {27,28} 外・n_full erratum で解消）・first(38)=28・K2544 n_full 列の全 62 値監査で 13 値を訂正・盤フィット則 15/15"
kind: proposition
status: proved
topics:
- circle-lattice-points
- census
- first-appearance
- rational-center
- residue-class-parametrisation
- number-theory
- erratum
aliases:
- first appearance of center denominator 26 is n=26 and of 38 is n=28
- n_full column of the K2544 minq table is witness-class-specific
- class-invariant nfull_star is the min over primitive classes of the full-class bbox
- 13 of 62 published n_full values corrected (q0=9,11,19,23,26,28,29,32,43,46,51,59,61)
- board-fit rule first(q0) in {nfull_star, nfull_star-1} now 15/15
- class-size dichotomy of M=123250 size-5 classes bbox 26 vs size-6 classes bbox 28
- no new m>=5 denominators at n=23..27 other than 18, 26, 34
relations:
- type: extends
  target: K2546
  note: n=23..25（非半整数）を n=26,27 まで拡張し、同項の次課題 1（first(26), first(38) の検証）を完了。first(26)=26 は予測窓 {27,28} の外だが、これは予測の根拠 n_full(26)=28 が witness 依存だったためで、類不変量 nfull*(26)=26 の訂正で盤フィット則は存続
- type: extends
  target: K2543
  note: 盤フィット則 first(q0)∈{n_full,n_full−1} のパラメータ n_full を類不変量 nfull*（最小 M の全原始類のフル bbox 最小値）に訂正し、出現済み全 15 分母で検証
- type: verifies
  target: K2544
  note: 完全表 62 値（q0=3..64）の minM・原始類集合・witness bbox を独立実装（ガウス整数因数分解による全表現列挙）で再計算し全一致。n_full 列のみ witness 単一の bbox だったため 13 値を nfull* に訂正（K2544 本文に 2250z 追記で開示）
- type: corroborates
  target: K2546
  note: n=23..25 の非半整数 m≥5 計数（34,404/44,876/57,808）・cd=18 の 76 円（55250 が 60・64090 が 16）・cd=34 の 4 円が独立実装間（census.js 全中心 vs probe_nonhalf_ext2.py 非半整数）で完全一致
artifacts:
- path: research/experiments/census-first-appearance-n23-27-2250z-20261216/scripts/probe_nonhalf_ext2.py
  role: verifier
  note: 非半整数センサス拡張 n=19..28（パックレイアウト拡張 cu,cv 19bit・cd 13bit・base 26bit）。2 パス方式（51bit 中心不変量の 8192 バケット array('q') → dupset → 77bit キー格納・バケット毎ソート・ランレングスで C(m,3) から m 復元）。n=19..22 は出版 probe と byte-identical・n=23..27 は 2 回 byte-identical
- path: research/experiments/census-first-appearance-n23-27-2250z-20261216/scripts/nfull_audit.py
  role: verifier
  note: K2544 完全表 62 値の監査。M の全表現をガウス整数因数分解（2^s・1mod4 素因数のみ・INERT/TWO と整合）で列挙し、原始類別に類サイズ・フル bbox を計算して nfull* を確定。出版 classes 集合と完全一致・witness bbox=出版 n_full を 62/62 で確認（allPass）
- path: research/experiments/census-first-appearance-n23-27-2250z-20261216/scripts/class_analysis.py
  role: verifier
  note: 新分母円（cd∈{18,26,34}）800 円出現すべての完全類解析。類ごとに z 点を保存し各円の (cu,cv) で写像して盤内数==census m を検証（平行移動チェック修正含む・800/800 OK）
- path: research/experiments/census-first-appearance-n23-27-2250z-20261216/output/nfull-audit.json
  role: data
  note: 62 値の監査表（minM・pub_nfull・nfull_star・argmin 類・類別サイズ/bbox・mismatch フラグ）
- path: research/experiments/census-first-appearance-n23-27-2250z-20261216/output/census-summary-n23-27.json
  role: data
  note: n=23..27 の集計（m5・unique・分母ヒストグラム）と初出確定・則検証の構造化データ
- path: research/experiments/census-first-appearance-n23-27-2250z-20261216/output/class-analysis.json
  role: data
  note: 26/123250・18/55250・18/64090・34/211250 の類構造（類サイズ・フル bbox・z 点）
- path: research/experiments/census-first-appearance-n23-27-2250z-20261216/output/ext2-n26-compact.json
  role: data
  note: n=26 非半整数完全センサス（m5=73,096・unique=35,618,936・新分母 26 が 24 円・すべて M=123250）。フル出力の sha256 は REGENERABLE-sha256.md
- path: research/experiments/census-first-appearance-n23-27-2250z-20261216/output/ext2-n27-compact.json
  role: data
  note: n=27 非半整数完全センサス（m5=91,392・unique=45,242,932・cd=38 不在・新分母なし）
- path: research/experiments/census-first-appearance-n23-27-2250z-20261216/README.md
  role: documentation
  note: 手法・結果・erratum 表・類構造・再現手順・エピステミック状態
- path: research/experiments/census-first-appearance-n23-27-2250z-20261216/REGENERABLE-sha256.md
  role: verification
  note: フル出力 ext2-n23..27.json（計 9.7MB・kit 外）の sha256・再現コマンド・2 回 byte-identical 記録
scope: 標準 n×n 整数格子盤の盤円のうち非半整数中心（cd≥3）。n=23..27 のセンサス・first(26)/first(38) の確定は有限完全列挙による確定事実。nfull* 監査は K2544 完全表（q0=3..64・minM≤45,351,085）の全領域。盤フィット則の全称形は予想のまま
evidence: complete_triple_enumeration_two_pass_census_n23_27_with_published_probe_byte_identity_cross_implementation_agreement_with_census_js_gaussian_integer_full_representation_audit_of_all_62_table_values_2x_byte_identical
---

# 初出表の n=27 拡張と K2544 n_full 列の erratum

## 主結果

1. **first(26) = 26**。n≤25 の完全センサスに cd=26 の m≥5 円は存在
   せず、n=26 で 24 円（すべて M=123250=minq(26)）が初出する。
   K2543/K2546 の予測窓 {27,28}（出版 n_full(26)=28 に基づく）の外。
   **これは則の反例ではなく予測パラメータの誤り**: 下記 erratum で
   nfull*(26)=26 に訂正すると first(26)=26=nfull*(26) で盤フィット則は
   存続する。
2. **first(38) = 28**。n=23..27 の完全センサスで cd=38 は不在。
   K2544 witness 類 u=(13,13)（M=320450・6 点・フル bbox 28×28）が
   28×28 盤に収まるので first(38)≤28 が構成的に確定し、
   first(38)=28（予測窓 {27,28} 内・的中）。
3. **K2544 n_full 列 erratum**: 出版 n_full は witness 1 類の bbox
   だった。類不変量 nfull*(q0)（minM の全原始類≥5 表現のフル bbox
   最小値）に取り直すと **62 値中 13 値が訂正**される:
   q0=9:37→35・11:31→30・19:43→38・23:55→53・26:28→26・
   28:61→60・29:70→64・32:56→49・43:95→89・46:38→37・
   51:152→146・59:127→125・61:139→135。
   13 値はすべて未出現の q0 で、出現済み分母の則検証（n≤22 の 32/32
   ・K2546 の 13/13）は影響を受けない。監査は出版 minM・classes 集合・
   witness bbox と全一致（出版データ自体の誤りではない）。
4. **盤フィット則 15/15**: first(q0)∈{nfull*(q0), nfull*(q0)−1} は
   出現済み全分母（q0=1,2 含む n≤22 の 11 + 18,34 + 26 + 38）で成立。
   新 4 例はすべて等号（first=nfull*）。切り取り側は q0∈{3,4,10} のみ。

## n=26, 27 センサス（非半整数・初取得）

| n | m≥5 円数 | unique (m≥3) | 新分母 |
|---|---|---|---|
| 26 | 73,096 | 35,618,936 | **26: 24 円**（すべて M=123250） |
| 27 | 91,392 | 45,242,932 | なし（cd=38 不在・26 は 136 円に増加） |

n=23..25 の非半整数計数は K2546（census.js・全中心・独立実装）と
完全一致（34,404/44,876/57,808・cd=18 76 円・cd=34 4 円）。
n=23..27 で新分母は 18, 34（n=25）と 26（n=26）のみ。分母集合は
{3,4,5,6,7,8,10,14,22} ∪ {18,34 | n≥25} ∪ {26 | n≥26}。

## nfull* の定義と監査方法

> nfull*(q0) := minM(q0) の原始類（gcd(u1,u2,q0)=1・≥5 表現）全部の
> うちのフル類 bbox（類点 P=(z+w0)/q0 全体の bbox 辺長の最大値）の最小値

監査（nfull_audit.py）: minM の全表現をガウス整数因数分解
（z = 単位×(1+i)^s×∏π_i^{k_i}π̄_i^{e_i−k_i}・INERT/TWO により
3mod4 素因数なし・s∈{0,1}）で列挙し、類別にグループ化して bbox を
計算。出版 xr-minq-ext-1e8.json の classes 集合と 62/62 完全一致・
witness bbox=出版 n_full も 62/62 で確認（allPass）。

13 ケースの argmin はすべて 5 点類（witness は 6 点類）。逆に
q0=18 では 6 点類（4 類・bbox 25）が 5 点類（8 類・bbox 27）より
小さい: 類サイズと bbox の順序は M 依存で一般則は未確定。

## 類構造（class_analysis.py・800 円チェック 800/800 OK）

- **26/123250**（minq(26)）: 12 原始類 = size 5 × 8 類（bbox 24×26/
  26×24・argmin (1,3),(1,23),(3,1),(3,25),(23,1),(23,25),(25,3),(25,23)）
  + size 6 × 4 類（bbox 27×28/28×27・witness (7,13) 型）。
  size-5 類は n=26 で全点盤内、size-6 類は n=27 で 1 点欠き m=5 で
  出現（1 盤遅い）。
- **18/55250**（minq(18)）: size 6 × 4 類（bbox 25×25・nfull*=25 の
  根拠）+ size 5 × 8 類（bbox 24×27/27×24・n=27 で新出現）。
- **18/64090**（非最小 M・同時出現）: size 5 × 8 類（bbox 24×25）。
- **34/211250**（minq(34)）: size 5 × 4 類（bbox 25×25）。

## 予測リストの更新（nfull* 版・未出現 q0 の次点）

first(9)∈{34,35}・first(11)∈{29,30}・first(19)∈{37,38}・
first(23)∈{52,53}・first(28)∈{59,60}・first(29)∈{63,64}・
first(32)∈{48,49}・first(43)∈{88,89}・**first(46)∈{36,37}**
（出版 38 から前倒し）・first(51)∈{145,146}・first(59)∈{124,125}・
first(61)∈{134,135}。次の判定点は first(11)∈{29,30}（n=29,30）と
first(46)∈{36,37}（n=36,37）。

## エピステミック状態

- センサス n=23..27（非半整数）: 完全列挙・2 回 byte-identical・
  n=19..22 は出版 probe と byte-identical・n=23..25 は独立実装
  （census.js）と計数一致。
- first(26)=26・first(38)=28・n=23..27 の新分母不在: 有限完全列挙に
  よる証明済みの有限命題（不在は列挙・存在は構成）。
- nfull* 監査: 62 値すべて機械計算・出版データとの一致検証つき。
  13 値の erratum は「出版 n_full が witness 依存」の訂正であり、
  出版 minM・類集合・witness 点の誤りではない（K2544 本文追記）。
- 盤フィット則: 有限検証 15/15。一般則は予想（first(q0) は任意 M の
  円で定義されるが、経験則として最小 M 類で達成される）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。

## 次の課題

1. first(11)∈{29,30} の検証（n=28,29,30 センサス。n=28 はメモリ
   ~1GB 限界近く・dupset の sorted array('q')+bisect 化で通る見込み）。
2. 類サイズと bbox の順序の理論化（5 点類が最小をとる条件・
   M=123250 と M=55250 の対比）。
3. nfull* と minq の関係式（nfull* ≈ minM/q0² の開平程度か・
   62 値での経験則）。

## 0045z 追記（初出表 n=41 拡張・盤フィット則窓形の反例）

次の課題 1（first(11)∈{29,30} の検証）は完了したが、**結果は窓の外**:
**first(11) = 28**（n=28 で 48 円・すべて M=27,625・m=5）。n≤27 の
不在は出版完全センサス・n=28 は完全 3 点組列挙による。nfull*(11)=30
（本項の監査値）に対し first(11)=28=nfull*−2 であり、
**盤フィット則の窓形 first∈{nfull*, nfull*−1} は全称形として反例付き
で否定**（弱形 first ≤ nfull* は存続）。メカニズム: minM=27,625 の
12 類のうち 6 点類 4 個はフル bbox 31 だが 5 点部分集合が 28×28 盤に
収まる（ncut5=28）。

あわせて未確定窓 9 本（first(9)=34・first(13)=34・first(16)=33・
first(17)=39・first(19)=38・first(12)=41・first(46)=36・
first(62)=41・first(38)=28 の列挙側確定）を含む n=28..41 の完全
列挙と、正しい類不変量 ncut*（全 admissible M 上の min ncut5・
出現 22 値で 22/22 一致の予想）は **K2549** に移管。
kit `research/experiments/first-appearance-n28-41-0045z-20261217/`。
