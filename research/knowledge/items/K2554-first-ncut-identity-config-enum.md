---
id: K2554
title: "first(q0)=ncut*(q0) の同一性定理と構成列挙による全称決定 — q0=1..80 完全表（56本新確定）・有界Mスキャン予測の反例 q0=21（82≠89）・q0=63（190≠213）"
kind: theorem
status: proved
topics:
- first-appearance
- rational-center
- residue-class-parametrisation
- circle-lattice-points
- class-invariant
- number-theory
- enumeration
aliases:
- identity theorem first(q0) = ncut_star(q0) with unbounded M, proved in both directions from integer-translation denominator preservation and the K2543 residue-class correspondence; the bounded M-scan carries only the residual question whether the true minimum lies under its bound
- config enumeration method decides first(q0) <= s+1 universally: existence of a 5-point integer concyclic configuration with span <= s and reduced circumcenter denominator exactly q0; no M bound, cost ~s^4
- one-run exactness lemma: on CONFIG_FOUND the single run certifies first = minSpan5OverCircles + 1 (minSpan5OverCircles is the min span over ALL circles with >=5 box points)
- complete first(q0) table for every q0 in 1..80, all certified from both sides; 56 new values (40 for q0<=64 closing that block, 16 for q0=65..80 which no M-scan had covered)
- first(63)=190 with witness M=51,642,565 > 5e7 falsifies the M<=5e7 scan prediction 213 (gap 23, largest known); first(21)=82 falsifies the M<=1e6 prediction 89 (M=1,022,125); ncut is not monotone in M
- first(75)=226 is the largest value in q0<=80; witness M=82,108,501
relations:
- type: proves
  target: K2549
  note: 同項の次課題1（ncut* 予想の理論化）を完了。22/22 支持観察だった「first(q0)=ncut*(q0)」は、整数平行移動が簡約分母を保存することと K2543 の RC 対応から両方向初等的に証明され、予想から同一性定理へ昇格
- type: extends
  target: K2549
  note: 同項の次課題2（first(15)∈{87,88} 前後）を実行して first(15)=88 を確定したほか、q0≤64 の残り 39 分母と mscan 未カバーの q0=65..80 の 16 分母を確定し、q0=1..80 の完全表を完成
- type: uses
  target: K2543
  note: 同一性定理の証明と構成列挙の分母正好判定（gcd(gcd(gx mod q0, gy mod q0), q0)=1）は K2543 の剰余類対応に依存
- type: related
  target: K2547
  note: nfull* パラメータ化との対比。first=ncut* 確定後も nfull*−ncut* ギャップの構造（K2549 次課題3）は未解決
- type: related
  target: K2544
  note: minM 類が first を支配しないこと（loophole）の極端例として q0=63: argmin M=45,351,085 の類は ncut5=213 だが M=51,642,565 の類が ncut5=190。M の増加が ncut を減少させた初の明示例
artifacts:
- path: research/experiments/first-config-enum-0130z-20261217/scripts/config_enum.js
  role: verifier
  note: 主検証器。first(q0)≤s+1 の万能判定（構成列挙）。D4 セクタ・外心可除性フィルタ・g dedup・行ごと2次方程式の盤列挙・5点部分集合最小スパン。uvOnCircleFails 自己チェック常時 0
- path: research/experiments/first-config-enum-0130z-20261217/scripts/config_enum_big.js
  role: verifier
  note: メモリ有界版。u セクタを --blocks チャンクに分割。q0=63 s=211（survivors 2.05e7）を完走し first(63)=190 を確定。原版と q0=63 s=185 で完全一致の交叉検証
- path: research/experiments/first-config-enum-0130z-20261217/scripts/mscan_ext.js
  role: verifier
  note: 拡張 M スキャン（M≤2.5e7・バケット方式・篩不要）。新 first 29 値を ncut5・argminM ともに完全再現
- path: research/experiments/first-config-enum-0130z-20261217/scripts/class_check.py
  role: verifier
  note: 独立類解析（表現→剰余類→ncut5）。拡張帯 16 分母 + q0=63 の witness M から各 first を 17/17 再現
- path: research/experiments/first-config-enum-0130z-20261217/scripts/build_table.js
  role: verifier
  note: 完全表 80 エントリを認証実行ファイルと照合。allChecksPass=true・fails=[]（80/80）
- path: research/experiments/first-config-enum-0130z-20261217/scripts/mutation_test.sh
  role: verification
  note: 変異 6 種（可除性緩和/反転・分母チェック除去/反転・外心分母半減・スパン max→min）が 6/6 KILL
- path: research/experiments/first-config-enum-0130z-20261217/outputs/first-table-q0-1-80.json
  role: data
  note: q0=1..80 完全表（first・witnessM・認証経路・runs）。80/80 全チェック PASS
- path: research/experiments/first-config-enum-0130z-20261217/outputs/ext-summary.json
  role: data
  note: q0=65..80 拡張の全実行記録（1回確定補題で両側確定・全チェック PASS）
- path: research/experiments/first-config-enum-0130z-20261217/outputs/q63-s211-big.json
  role: data
  note: first(63)=190 の決定実行（s=211・blocks=24・pairs 4.04e9・62 秒・CONFIG minSpan5=189・M=51,642,565）
- path: research/experiments/first-config-enum-0130z-20261217/outputs/validate-known.json
  role: data
  note: 既知出版値 24 分母×2 実行の 48/48 検証（s=first−2 NO_CONFIG・s=first−1 CONFIG）
- path: research/experiments/first-config-enum-0130z-20261217/outputs/denom-set-s40.json
  role: data
  note: 全分母一括 s=40。出版出現分母集合と完全一致（24 値）で n≤41 の分母集合を全称認証
- path: research/experiments/first-config-enum-0130z-20261217/outputs/mscan-ext-2p5e7.json
  role: data
  note: M≤2.5e7 スキャン（34 分母）。29 分母の first を ncut5・argminM ともに再現。q0=63 は M≤5e7 でも 213 どまり（loophole の伏線）
- path: research/experiments/first-config-enum-0130z-20261217/outputs/class-check-witnesses.txt
  role: verification
  note: 独立類解析 17/17 MATCH（拡張 16 分母 + q0=63）
- path: research/experiments/first-config-enum-0130z-20261217/outputs/mutation-test-result.txt
  role: verification
  note: 6/6 KILL の実行記録
- path: research/experiments/first-config-enum-0130z-20261217/outputs/determinism-sha256.txt
  role: verification
  note: 代表 3 ケース×3 回の byte-identical 確認
- path: research/experiments/first-config-enum-0130z-20261217/README.md
  role: documentation
  note: 手法（同一性定理・構成列挙・1回確定補題）・完全表・検証 7 項・エピステミック状態・再現手順
scope: 標準 n×n 整数格子盤の盤円のうち非半整数中心（cd≥3）・単一剰余類・m≥5。q0=1..80 の全 first 値は構成列挙（M 上界なしの万能決定）による両側全称確定。q0=1,2 は出版値の再検証のみ。同一性定理は K2543 RC 対応に依存した初等証明。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: identity_proof_via_translation_invariance_and_rc_correspondence_config_enumeration_universal_decision_48_48_known_validation_denominator_set_certification_s40_mscan_ext_crosscheck_29_29_independent_class_analysis_17_17_mutation_6_6_kill_determinism_3x_byte_identical_table_consistency_80_80
---

# first(q0)=ncut*(q0) の同一性定理と構成列挙による全称決定

## 主結果

### 1. 同一性定理（K2549 予想の解決）

> **定理**: first(q0) = ncut*(q0)（M に上界を付けない最小）。

証明は両方向とも初等的:

- **first ≤ ncut***: ncut* を達成する類（M, ρ）の 5 点部分集合は
  ncut*×ncut* 盤に収まる。K2543 の RC 対応によりこの類の円は
  中心分母 q0・単一剰余類・m≥5 の盤円として実現され、盤上への
  整数平行移動は簡約分母を保存する（gcd(gx mod q0, gy mod q0) は
  平行移動で不変）。よって first ≤ ncut*。
- **first ≥ ncut***: first で初出する円の類は ncut5 ≤ first を持つ
  （その盤内 ≥5 点がそのまま類の点）。よって ncut* ≤ first。

これにより有界 M スキャンの役割は「上界内に真の最小があるか」の
裏付けのみに縮小し、first の確定自体は次の構成列挙が M 上界なしで
行う。

### 2. 構成列挙と 1回確定補題

> **決定問題**: first(q0) ≤ s+1 ⟺ スパン ≤ s の整数5点共円構成で
> 外心の簡約分母がちょうど q0 のものが存在する。

構成の1点を原点に移すと残る2点 u,v の外心は γ=(n_x,n_y)/(2·det)、
g=q0·γ∈Z² が必要十分（可除性フィルタ 2·det | q0·n_x, q0·n_y）。
u は D4 基本領域、survivor を g で dedup し、分母正好の g について
盤 [-s,s]² を行ごとの2次方程式で全列挙、5点部分集合の最小スパンを
判定する。コスト ~s⁴ で、円半径の上界 R ≤ √2·s³（外接半径公式・
|det|≥1）から実現類は M ≤ 2·q0²·s⁶ に限られることも分かる
（q0=15, s=86 で ~9×10¹³ ≫ 10⁶ が、旧 M≤10⁶ スキャンで
first(15) が確定できなかった理由の説明）。

> **補題（1回確定）**: 実行が CONFIG_FOUND なら
> first(q0) = minSpan5OverCircles + 1 がその1回で確定される。
> minSpan5OverCircles は盤内に ≥5 点を持つ**全**円の最小スパン
> だから、より小さいスパンの構成は存在し得ない。NO_CONFIG なら
> first ≥ s+2（minSpan5OverCircles が非 null なら first ≤ その+1）。

### 3. q0=1..80 完全表（56 本新確定）

すべて両側から全称確定（認証経路は既知 48 実行再検証 / bracket /
hunt / one-run）。新確定 56 本のうち:

- q0≤64 の 40 本: mscan 候補 8 本（15:88, 20:61, 21:82, 23:47,
  24:54, 28:60, 30:61, 32:49）+ 未出現分母ハント 32 本
  （25:89 … 64:72、詳細は kit README の完全表）。
  これで **q0≤64 の全 64 分母が確定**。
- q0=65..80 の 16 本（mscan 未カバー帯）: 66:60, 68:88, 70:90,
  74:59, 78:94 は s=100 プローブで即確定。65:160, 67:129, 69:156,
  71:143, 72:117, 73:147, 76:114, 77:155, 79:126, 80:147 は
  プローブ→閉鎖実行の1回確定。75:226 は s=200 NO_CONFIG の後
  s=225 で確定（q0≤80 で最大）。

### 4. 有界 M スキャン予測の反例（loophole の実害）

- **q0=21**: mscan(M≤10⁶) は ncut*=89 を予測。実際は
  first(21)=82（M=1,022,125 = 5³·13·17·37 > 10⁶）。
- **q0=63**: mscan(M≤5×10⁷) は ncut*=213（M=45,351,085）を予測。
  構成列挙 s=211 でスパン 189 の構成を発見し **first(63)=190**
  （M=51,642,565 > 5×10⁷）。差 23 は既知最大。M が大きいのに
  ncut が小さい初の明示例で、ncut の M 単調性の否定。
  証人: 中心 g=(−63,7186)/63、盤内 6 点
  (0,0),(−2,0),(101,63),(−103,63),(85,189),(−87,189)。

## 検証

1. **既知値 48/48**: 出版 first 値 24 分母（q0=1,2 含む）で
   s=first−2 → NO_CONFIG、s=first−1 → CONFIG_FOUND が完全一致。
2. **分母集合全称認証**: s=40 一括で出版出現分母集合と完全一致
   （24 値）。n≤41 の分母集合について q0>64 と M>10⁶ の
   loophole ギャップを閉鎖。
3. **拡張 M スキャン 29/29**: M≤2.5×10⁷ が新 first 29 値を
   ncut5・argminM ともに完全再現（構成列挙と独立の類解析アルゴリズム）。
4. **独立類解析 17/17**: class_check.py が拡張帯 16 分母 + q0=63 の
   witness M から各 first を完全再現。
5. **変異テスト 6/6 KILL**: 可除性フィルタ緩和（uvFails 2/9）・
   分母チェック除去（分母1円の誤検出）・可除性反転（uvFails 919）・
   外心分母半減（uvFails 144,222）・分母チェック反転・スパン
   max→min。uvOnCircleFails 自己チェックが M1/M3/M4 を即座に捕捉。
6. **決定性**: 代表 3 ケース（原版 2 + big 版 1）×3 回が
   byte-identical。
7. **表整合 80/80**: build_table.js が完全表全エントリを認証実行
   ファイルと照合（allChecksPass=true・fails=[]）。

## エピステミック状態

q0=1..80 の全 first 値は M 上界なしの両側全称確定（有限完全列挙）。
同一性定理は初等証明済み（K2543 RC 対応に依存）。q0=1,2 は出版値を
48 実行検証で再現したのみ（本枠組みの外側）。nfull*−ncut* ギャップの
構造（K2549 次課題3）と growth フィット（次課題4）は本項では未着手。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
未実施（repo checkout なし環境の慣例開示）。

## 次課題

1. q0=81.. の拡張（構成列挙は q0 によらず ~s⁴ で動く。first が
   大きい分母は s=200+ の big 版実行が必要）。
2. nfull*−ncut* ギャップ ≥2 の条件（K2549 から継続）。
3. growth 連続データのフィット（first 表が 80 分母に増えたことで
   フィットの材料が拡大）。
4. 構成列挙の枝刈り・survivor 計数の理論化（11×11 長期レーンの
   探索への構造接続）。
