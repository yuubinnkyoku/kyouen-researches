---
id: K2549
title: "初出表の n=41 拡張: first(11)=28 は盤フィット則窓形 {nfull*, nfull*−1} の反例・残り 9 窓を確定・正しい不変量は ncut*（全 M 上の min ncut5）と特定"
kind: proposition
status: proved
topics:
- circle-lattice-points
- census
- first-appearance
- rational-center
- residue-class-parametrisation
- number-theory
- class-invariant
aliases:
- first appearance of center denominator 11 is n=28, two boards below the window {29,30}
- window form first(q0) in {nfull_star, nfull_star-1} refuted by q0=11, weak form first <= nfull_star survives
- first(9)=34, first(12)=41, first(13)=34, first(16)=33, first(17)=39, first(19)=38, first(46)=36, first(62)=41 determined by complete enumeration
- class invariant ncut_star is the min over all admissible M of ncut5 (smallest board holding >=5 class points), conjectured to equal first(q0), 22/22 on appeared q0>=3
- loophole mechanism: a non-minimal M class (9->32045, 46->791282) can fit a smaller board than any minM class
- bounded absence certificate: under M<=10^6, q0<=64, only the 21 enumerated denominators have ncut*<=41
relations:
- type: refutes
  target: K2543
  note: 盤フィット則の窓形 first(q0)∈{nfull*(q0),nfull*(q0)−1}（K2543 で提示・K2547 で nfull* パラメータ化・15/15 検証）の全称形は q0=11 で反例。first(11)=28 に対し nfull*(11)=30（監査値）。弱形 first(q0)≤nfull*(q0) は存続（28≤30）。出現 22 値中 21 値は窓内のまま
- type: extends
  target: K2547
  note: 同項の次課題（first(11)∈{29,30} 判定）を実施し、n=28..41 の対象分母完全列挙で未確定窓 9 本（q0=9,12,13,16,17,19,38,46,62）も確定。first(11) は窓の外で盤フィット則窓形の反例となり、類不変量を nfull*（フル bbox）から ncut*（5 点切り取り bbox の全 M 最小）へ拡張する動機を与える
- type: corroborates
  target: K2547
  note: nfull* 監査値（nfull-audit.json）と独立再実装が 22/22 一致。n=23..27 の全分母ヒストグラム（m≥5 総数 34,404/44,876/57,808/73,096/91,392）も完全一致。出版初出カウント（n=9/12/13/15/17/19/22）も完全一致
- type: related
  target: K2544
  note: minM（大域最小 M）だけでは first を予測できないことが確定: q0=9 は minM=27,625 の類では 35 まで入らないが M=32,045 の 6 点類が ncut5=34 で先に出る。q0=46 は minM=772,850 に対し M=791,282=2·629² の 5 点類が 36。ncut* の min は全 admissible M 上で取る必要がある
artifacts:
- path: research/experiments/first-appearance-n28-41-0045z-20261217/scripts/enum_target_cd.js
  role: verifier
  note: 対象分母絞り込み完全 3 点組列挙（passA→passAsort k-way merge→passB・53bit hash 2 パス・R²r²/q⁴ 整数キー・単一剰余類チェック・全円で triple-count==C(m,3) assert・assertFails=0）。n=28..41 の 14 盤で実行
- path: research/experiments/first-appearance-n28-41-0045z-20261217/scripts/placement_verify.py
  role: verifier
  note: RC 類幾何のみ（hash 経由せず円の点を直接計算）で初出カウント 48/52/104/20/52/4/40/20/24/4 を厳密再現（10/10 一致）
- path: research/experiments/first-appearance-n28-41-0045z-20261217/scripts/class_analysis_all.py
  role: verifier
  note: 全出現分母の admissible M を走査し剰余類ごとに nfull/ncut5 を計算。nfull* は K2547 監査値と 22/22 一致。全 372 初出円が「円上・単一剰余類・類∩盤==円の盤内点・m≥5」を満たす（372/372）
- path: research/experiments/first-appearance-n28-41-0045z-20261217/scripts/mscan.py
  role: verifier
  note: 有界不在認証。M≤10⁶・q0≤64 の全 admissible M 30,692 個で ncut* を計算し、ncut*≤41 となる q0 集合が列挙出現分母と完全一致（q0=62 は argmin M=2,101,250>10⁶ で範囲外・類解析で 41 確認）
- path: research/experiments/first-appearance-n28-41-0045z-20261217/output/main-n28-compact.json
  role: data
  note: n=28 完全列挙（triples=98,438,528・48 円 q0=11 + 52 円 q0=38）。フル出力の sha256 は REGENERABLE-sha256.md。3 回再実行 byte-identical
- path: research/experiments/first-appearance-n28-41-0045z-20261217/output/mscan.json
  role: data
  note: M≤10⁶ 有界スキャン結果（per_q0 の ncut5 と argminM・at_or_below_41 集合）
- path: research/experiments/first-appearance-n28-41-0045z-20261217/output/class-analysis.json
  role: data
  note: 出現 22 分母の類解析（nfull*・ncut5*・argmin 類・監査照合フラグ）
- path: research/experiments/first-appearance-n28-41-0045z-20261217/output/anchor-n27-compact.json
  role: data
  note: アンカー盤（n=27・m≥5 総数 91,392・全分母ヒストグラム）。出版 K2547 センサスと完全一致。陰性対照 negative-n27.json は未出現分母 9 個すべて 0
- path: research/experiments/first-appearance-n28-41-0045z-20261217/output/mut-n28-F.json
  role: verification
  note: 変異テスト（A–F 6 種）。A/B/F は KILL（F は assertFails 4028/4028 の完全検出）・C は records レベル KILL・D は恒等 BENIGN（baseline と byte-identical）・E は対角対称性で m カウント不変
- path: research/experiments/first-appearance-n28-41-0045z-20261217/README.md
  role: documentation
  note: 主結果表・手法・アンカー一致表・ncut* 則・M スキャン・変異テスト表・決定性・エピステミック状態・再現手順
- path: research/experiments/first-appearance-n28-41-0045z-20261217/output/REGENERABLE-sha256.md
  role: verification
  note: フル出力（compact 版の元・計 13MB 超）の sha256・再生成照合用
scope: 標準 n×n 整数格子盤の盤円のうち非半整数中心（cd≥3）・単一剰余類・m≥5。first 値 9+1 本は n=28..41 の有限完全列挙と n≤27 の出版完全センサスによる厳密確定（対象メカニズム内）。不在の有界認証は M≤10⁶・q0≤64。ncut* 予想は全称でない。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: complete_triple_enumeration_n28_41_targeted_denominators_3_independent_methods_agree_anchor_match_to_published_census_n4_27_full_histograms_gaussian_class_audit_22_22_bounded_mscan_absence_certificate_mutation_tests_A_F_determinism_3x_byte_identical
---

# 初出表の n=41 拡張と盤フィット則窓形の反例

## 主結果

### 1. 未確定窓 9+1 本の確定（有限完全列挙）

対象分母 T = {9,11,12,13,16,17,18,19,22,26,34,38,46,62} を n=28..41 の
各盤で完全 3 点組列挙（全円で triple-count==C(m,3) を assert・
assertFails=0）し、初出 (first appearance) を確定した。

| q0 | first | 初出カウント | 初出円の M | nfull*(監査) | 旧窓判定 |
|----|-------|------------|-----------|--------------|----------|
| 11 | **28** | 48 | 27,625×48 | 30 | **窓 {29,30} の外** |
| 38 | 28 | 52 | 320,450×52 | 28 | 窓内 (=nfull*) |
| 16 | 33 | 104 | 69,745×88 + 99,905×16 | 34 | 窓内 (=nfull*−1) |
| 9 | 34 | 20 | 32,045×20 | 35 | 窓内 (=nfull*−1) |
| 13 | 34 | 52 | 61,625×52 | 34 | 窓内 (=nfull*) |
| 46 | 36 | 4 | 791,282×4 | 37 | 窓内 (=nfull*−1) |
| 19 | 38 | 40 | 160,225×40 | 38 | 窓内 (=nfull*) |
| 17 | 39 | 20 | 105,625×20 | 39 | 窓内 (=nfull*) |
| 12 | 41 | 24 | 71,825×24 | 41 | 窓内 (=nfull*) |
| 62 | 41 | 4 | 2,101,250×4 | 41 | 窓内 (=nfull*) |

first より小さい n での不在は、n≤27 が出版完全センサス
（K2543/K2546/K2547・非半整数 cd≥3）、n=28..41 が本列挙
（perTarget カウント 0）で裏づける。よって各 first は対象
メカニズム（中心分母 q0∈T・単一剰余類・m≥5）における厳密値。

### 2. 盤フィット則窓形の反例

first(11)=28 に対し nfull*(11)=30（K2547 監査値）。よって
**first(q0)∈{nfull*(q0), nfull*(q0)−1} の全称形は反例付きで否定**。
出現 22 値（q0≥3・n=41 まで）のうち窓形は 21/22（唯一の違反が
q0=11）。弱形 **first(q0)≤nfull*(q0)** は 22/22 で存続。
q0=11 では minM=27,625 の 12 類が二分する: 5 点類 8 個はフル bbox
30（nfull*=30 を与える）・6 点類 4 個はフル bbox 31 だが **その 5 点
部分集合が 28×28 盤に収まる**（ncut5=28）ため、6 点類の切り取りが
first(11)=28 を実現する。

### 3. ncut* 不変量と loophole メカニズム（予想）

> **ncut\*(q0)** := min over admissible M of ncut5(M,q0)
> （ncut5 = その M の剰余類の点のうち ≥5 点を n×n 盤に入れられる
> 最小の n = 5 点部分集合の最小スパン）

**予想**: first(q0) = ncut\*(q0)。

出現 22 値（q0=3..62・n=41 まで）で **22/22 一致**。支持する
loophole メカニズム:

- q0=9: minM=27,625 の類は nfull*=35 だが、**M=32,045** の 6 点類が
  ncut5=nfull=34 で先に出る（first(9)=34・初出 20 円はすべて M=32,045）。
- q0=46: minM=772,850 に対し **M=791,282=2·629²** の 5 点類が
  ncut5=36（first(46)=36・初出 4 円）。
- q0=16: minM=69,745 の類自体が ncut5=33 を持つ（first(16)=33）。
  M=99,905 の 6 点類も ncut5=33 で同時出現（88+16 円）。

つまり minM 類のフル bbox（nfull*）は初出を支配せず、「どの M の
類でもよいから 5 点を最小盤に入れる」値 ncut* が初出を予測する。

### 4. 有界不在認証

M≤10⁶・q0≤64 の全 admissible M（30,692 個）を走査すると、
ncut\*≤41 となる q0 は {3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,22,
26,34,38,46} の 21 値で、列挙で確定した出現分母と完全一致
（q0=62 は argmin M=2,101,250>10⁶ でスキャン範囲外・類解析で
ncut\*=41 を確認）。他の q0≤64 が n≤41 で出現するには
M>10⁶ の loophole 類が必要。

## 検証

1. **アンカー一致**: n=4/9/12/13/15/17/19/22 の出版初出カウント
   （5/16,20/24/4/40/12/20/52,124）、n=23..27 の全分母ヒストグラム
   （m≥5 総数 34,404/44,876/57,808/73,096/91,392）が完全一致。
   n=27 の陰性対照（未出現分母 9 個）は候補 0。
2. **3 手法独立一致**: 主列挙（hash 経由）・配置計数（RC 類幾何のみ）・
   類解析（ncut5 から初出盤を導出）が初出カウント
   48/52/104/20/52/4/40/20/24/4 で完全一致。全 372 初出円が
   「円上・単一剰余類・類∩盤==円の盤内点・m≥5」を満たす（372/372）。
3. **nfull\* 監査照合**: K2547 の nfull-audit.json と独立再実装が
   22/22 一致。
4. **変異テスト A–F**: 閾値変更（KILL）・gcd 除去（KILL）・
   divmask 変更（records レベル KILL）・M 計算変更（恒等 BENIGN・
   baseline と byte-identical）・走査対称交換（対角対称性で m 不変）・
   走査 off-by-one（assertFails 4028/4028 の完全 KILL）。
5. **決定性**: n=28・n=34 を 3 回ずつ再実行し byte-identical
   （n=28 sha256 d135f67c…・n=34 075ec3f9…）。

## エピステミック状態

first 値の確定（§1・§2 の反例）は有限完全列挙による厳密判定。
ncut\* 予想（§3）は 22 値の支持的観察で全称証明ではない。
不在の有界認証（§4）は M≤10⁶ に限定（M>10⁶ の loophole 類は
未探索）。q0=1,2（半整数・整数中心）は本枠組みの外
（出版値 first(2)=4・first(1)=5）。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py は未実施（repo checkout なしの
慣例開示）。

## 次課題

1. ncut\* 予想の理論化: first ≥ ncut\*（構成的上界）は自明だが
   first ≤ ncut\*（「ncut\* を達成する類の 5 点部分集合を含む円が
   必ず m≥5 単一剰余類円として現れる」側）の証明。類の 5 点部分
   集合が円の盤内点と一致する条件。
2. n=42.. の次の予測点: mscan によると M≤10⁶ で ncut\*∈(41,∞) の
   最小候補（q0=15 が ncut5=88・M=571,909）。first(15)∈{87,88} 前後
   か、より小さい ncut\* を持つ M>10⁶ 類の可能性。ncut\* の
   M>10⁶ 拡張スキャン。
3. nfull\*−ncut\* ギャップの構造: ギャップ ≥2 となる条件
   （q0=11 は 30−28=2・他は ≤1）。ギャップが窓形反例を生む。
4. growth 連続データ（n=28..41・14 分母）の多項式/指数フィットと
   11×11 長期レーンへの構造接続。

## 2026-12-17 0130z 追記（K2554 による進展）

次課題1（ncut* 予想の理論化）は K2554 で完了: first(q0)=ncut*(q0) は
同一性定理として両方向から証明され、予想から昇格した（整数平行移動の
分母保存 + K2543 RC 対応）。次課題2 の first(15)=88 を含む q0≤64 の
残り 40 分母と、mscan が未カバーだった q0=65..80 の 16 分母が構成列挙
（config enumeration・M 上界なしの万能判定）で確定され、q0=1..80 の
完全表が完成。q0=21（82≠89・M>10⁶）と q0=63（190≠213・M=51,642,565>
5×10⁷）は有界 M スキャン予測の反例で、§4 の有界不在認証の M≤10⁶
限界が実害として顕在化した。詳細は K2554 と
research/experiments/first-config-enum-0130z-20261217/ を参照。
