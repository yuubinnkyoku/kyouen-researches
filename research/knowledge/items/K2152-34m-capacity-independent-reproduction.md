---
id: K2152
title: "capacity(3,4,m) 曲線の独立第3実装による再現（全20値が並走 K2151 キットと完全一致・UNSAT 上位レベルも独立完走で交差確認・3実装×2証人集合の三重確定）+ 新規観察: 全20容量証人が極大（飽和）配置（8ベース全空き位置走査・曲線上の全点 m=1..20 で極大容量証人が存在）+ 予算使用の完全分析（全20証人で未使用ペア和 ≤ 1・m=2,3,4 も budget-perfect・m=20 の u=17 は K2151 定理2と値まで一致）+ m=16..20 証人のファミリー接頭辞（列0..3={0,1,2},{0,4,5},{1,5,6},{9,10,11}）+ m=17 budget-perfect [1,31] 証人 + prefix-seeded 探索（手法）"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 3d-box, maximal-safety, capacity, pair-sum-budget, explicit-witness, complete-enumeration, cross-verification, saturation, maximal-configuration, prefix-search, 34m]
aliases: [34m capacity curve independent reproduction, capacity witness maximality, saturated capacity witness, family prefix columns, budget-perfect 31, prefix-seeded search]
relations:
- type: related
  target: K2151
  note: 同日の並走レーンが research/experiments/ab-budget-tightness-20261212/（別実装・91証人・rr）で同じ capacity(3,4,m)=6,10,13,15,18,20,22,24,25..36 (m=1..20) を先に出版済み。本キット（第3実装: 列マスク×高さ割当 vs 彼らのプロファイル全列挙×高さ割当）は独立の完走で全20値が完全一致、UNSAT 上位レベル（N=7,11,14,16,19,21,23）も両キットで独立完走。K2151 の m_sat(3,4)=20 も本キットの w20_36 で独立確認。曲線の確定優先権は K2151 にあり、本項目の新規寄与は極大性観察・ファミリー接頭辞・budget-perfect 証人・prefix-seeded 手法
- type: depends_on
  target: K2150
  note: 定理A（ペア和予算補題・全称・紙証明）の (3,4) 適用で全上限（m=7..19 は m+16・m≥20 は 36・m=1..6 は予算上界 12,13,15,17,19,21）を導く。系A1 の飽和閾値予測 ceil((3ab+3)/2) の (3,4) 値 20 は K2151 で確定済み（本キットは独立確認）
- type: related
  target: K1939
  note: K1939 の系 s(3,4,m)=36 ∀m≥11971（非構成・汎用列予算定理）は明示証人 w20_36 の id 埋め込みで ∀m≥20 に強化できる（K2151 の証人でも同様）。本キットの w20_36 はこの強化の独立証人
- type: related
  target: K1936
  note: 禁止組生成・幾何述語の較正（quadgen_ab の組数が Q(3,3,3..7)=468/1117/1981/3207/4775、Q(2,3,7)=1466、Q(2,2,11..13)=2721/3792/5153 で K1936/K1930/K1922 出版値と一致）。証人検証も同一スタックの独立2述語構成
- type: related
  target: K1744
  note: 4箱型予算閾値=達成閾値パターン ((2,2)→8 K1928・(2,3)→11 K1744・(3,3)→15 K2150・(3,4)→20 K2151) の (3,4) 点を本キットの独立証人で確認
- type: related
  target: K1928
  note: 同上（(2,2) の飽和閾値 8 と m*(3,4)=20 が同じ閉形式 ceil((3ab+3)/2) に乗る）
artifacts:
- path: research/experiments/34m-capacity-curve-20261211/scripts/quadgen_ab.js
  role: code
  note: 禁止組生成器（Ptolemy 等号 / 有理数外心+共面性の2述語）。K1936/K1930/K1922 出版表と較正一致
- path: research/experiments/34m-capacity-curve-20261211/scripts/capsearch_ab.js
  role: code
  note: v1 参照実装（独立実装）。m=5 N=19 UNSAT で v2 とノード数完全一致
- path: research/experiments/34m-capacity-curve-20261211/scripts/capsearch_ab2.js
  role: code
  note: 容量探索器 v2（列マスク全列挙×高さ割当完全探索・D4列対称性・P1..P4/S3刈り・ckpt/resume・tightfirst）。K2151 キットの capsearch_ab.js とは別実装
- path: research/experiments/34m-capacity-curve-20261211/scripts/verify_witness_ab.js
  role: code
  note: 証人検証器（全 C(N,4) 組×2述語+ペア和単射・予算統計）
- path: research/experiments/34m-capacity-curve-20261211/scripts/bb_points_ab.js
  role: code
  note: 点単位分岐限定法（独立第3手法）。m=1..3 の UNSAT を再確認
- path: research/experiments/34m-capacity-curve-20261211/scripts/prefix_search_ab.js
  role: code
  note: prefix-seeded 探索（列0..p−1固定・同一刈り）。m=17 の発見に使用。SAT発見専用。maskToOpt の h<60→h<31 バグ修正履歴付き
- path: research/experiments/34m-capacity-curve-20261211/scripts/augment_search.js
  role: code
  note: 増設探索。飽和性の確認に使用（全ベースで単独増設不可）
- path: research/experiments/34m-capacity-curve-20261211/scripts/rr_search.js
  role: code
  note: 除去再増設探索（j≤3 まで全滅の記録付き）
- path: research/experiments/34m-capacity-curve-20261211/scripts/lssearch_ab.js
  role: code
  note: シミュレーティド・アニーリング（本キットでは成功せず・失敗記録として保存）
- path: research/experiments/34m-capacity-curve-20261211/scripts/truncation_analysis.js
  role: code
  note: 高さ切り詰め格子の生成
- path: research/experiments/34m-capacity-curve-20261211/scripts/unused_sums.js
  role: code
  note: 予算使用分析（全20証人の未使用ペア和・slack-1 パリティ検査・all-k3 証人の u 奇証明の機械確認）
- path: research/experiments/34m-capacity-curve-20261211/output/capacity_curve.json
  role: data
  note: 機械可読な全結果（各値の上限/下限の出所・閉形式・緊性・エピステミック状態）
- path: research/experiments/34m-capacity-curve-20261211/output/search_log.json
  role: data
  note: 全探索実行（timeout なし完走の UNSAT・SAT 発見のノード数）・増設/R&R実験・prefix探索・バグ履歴
- path: research/experiments/34m-capacity-curve-20261211/output/witness_verification.log
  role: data
  note: 20証人の両述語検証（違反0）
- path: research/experiments/34m-capacity-curve-20261211/output/witnesses/
  role: data
  note: 20証人 w1_6..w20_36（列マスク+プロファイル）。K2151 の91証人とは独立の第2証人集合
- path: research/experiments/34m-capacity-curve-20261211/output/truncation_lattice.json
  role: data
  note: 切り詰め格子（下界の副産物）
- path: research/experiments/34m-capacity-curve-20261211/output/unused_sums.json
  role: data
  note: 予算使用分析（20証人の使用和・未使用和・u の奇偶・all-k3 パリティ検査）
- path: research/experiments/34m-capacity-curve-20261211/README.md
  role: doc
  note: 主結果表・上限構造・探索手法（skip-ckpt多様化・prefix-seeded）・較正・再現手順・証明と有限計算の区別
scope: >-
  曲線4点ゲーム（q=4・共円または共線の4点禁止）の3D箱 B(3,4,m)={0,1,2}×{0..3}×{0..m−1}
  （12縦列・列容量3・箱容量36）における容量 capacity(3,4,m)（安全集合の最大サイズ）。
  (1) K2151（並走レーン・先行出版）と同じ曲線の独立再現: 第3実装（列マスク×高さ割当）
  で全 m=1..20 の値 6,10,13,15,18,20,22,24,25..36 が完全一致。UNSAT 上位レベルも
  独立完走（3実装・2証人集合の三重確定）。上限は K2150 定理A（紙証明）の適用。
  (2) 新規観察: 本キットの全20容量証人とその高さ切り詰めが極大（飽和）配置——
  背の高い盤のどの空き位置も証人の3点組と禁止4点組を形成（8ベース×全空き位置で
  機械走査・observed）。曲線上の全点で極大容量証人が存在することの構成的デモ。
  (3) 新規観察: m=16..20 証人のファミリー接頭辞（列0..3={0,1,2},{0,4,5},{1,5,6},{9,10,11}）。
  (4) 新規証人: m=17 budget-perfect（ペア和 [1,31] 全使用）。prefix-seeded 探索の開発。
  11×11 空盤・verdicts には影響しない。
---

## 主結果1: 曲線の独立再現（K2151 との完全一致）

**capacity(3,4,m) = 6,10,13,15,18,20,22,24,25,26,27,28,29,30,31,32,33,34,35,36 (m=1..20)。**
m ≥ 8 で min(36, m+16)。真の安定化長 m\*(3,4) = 20 = ceil((3·12+3)/2)。

この値は同日の並走レーンの K2151（ab-budget-tightness キット・91証人・rr）が
先に出版した曲線と**全20値で完全一致**する。本キットの位置づけ:

- **第3実装**: K2151 キットは「プロファイル全列挙×高さ割当」、本キットは
  「列マスク全列挙×高さ割当」（列の割当表現と枝刈り順序が独立）。
- **UNSAT 側も独立完走**: 上位レベル N=7,11,14,16,19,21,23 を timeout なしで
  完走（ノード数: m=5 N=19 が 12,004,088、m=6 N=21 が 31,317,395、
  m=7 N=23 が 13,980,222）。K2151 キットも同じレベルを完走済み。
- **第2証人集合**: 本キットの20証人は K2151 の91証人と異なる配置
  （例: m=17 は本キット k=[3×10,1,2]・K2151 は [3,3,2,3,2,3,3,3,3,3,2,3]）。
- 交差検証: m=1..3 の UNSAT は bb_points（点単位 B&B・第3手法）でも再現、
  m=5 N=19 は v1/v2-ptolemy/v2-rat の3者がノード数完全一致で UNSAT。

よって capacity(3,4,m) 曲線は**3実装・2証人集合**で三重に確定された。
確定の優先権と主たる出版は K2151 に属し、本項目は独立確認と
下記の新規観察を寄与する。

## 主結果2（新規・observed）: 全容量証人の極大性（飽和）

本キットの**全20容量証人 w1_6..w20_36 とその高さ切り詰め**について、
より背の高い盤（8ベース: w16/w17/w18/w19/w20 の切り詰め・増設起点となった
証人族）の**どの空き位置にも石を1個追加できない**——追加候補点と証人の
3点組が常に禁止4点組（共円または共線）を形成する。全空き位置の機械走査で確認
（augment_search.js・search_log.json）。

含意:
- 容量曲線上の**全点 m=1..20 に極大（飽和）容量証人が存在する**
  （最大安全集合が同時に極大安全集合になれる）。最大と極大のサイズが
  曲線全体で一致する構成的デモ。
- 帰結（否定的）: 既知証人への単純増設・除去再増設（j≤3）では
  m=10/17/18 の容量に到達できない。これらのレベルは探索空間の
  別の枝（slack-1 プロファイル・prefix-seeded）に証人が存在した。

一般 (a,b,m) への全称主張はしない（K2150 系の (3,3) 証人でも同様に
観測済みだが、証明は未解決・次課題）。

## 主結果3（新規・observed）: ファミリー接頭辞

w16_32（col1={0,4} 変種）・w17_33・w19_35・w20_36 が列 0..3 を共有する:

| 列 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| 高度集合 | {0,1,2} | {0,4,5} | {1,5,6} | {9,10,11} |
| ペア和 | {1,2,3} | {4,5,9} | {6,7,11} | {19,20,21} |

この4列でペア和 {1..7,9,11,19,20,21} を1回ずつ使用（単射）。m=17 の
budget-perfect 証人は列0..3 をこの接頭辞に固定する prefix-seeded 探索で発見。
接頭辞の幾何的起源（列ガジェットの安定性）は未解決。

## 主結果4（新規）: m=17 budget-perfect 証人

w17_33（k=[3×10,1,2]・cols=[7,49,98,3584,448,67586,50176,86016,98432,8232,1,260]）
は予算タイト（N=33=N_budget）かつ **budget-perfect**: 2m−3=31 個のペア和値
[1,31] をちょうどすべて1回ずつ使用する。K2151 の m=17 証人とは別配置。
予算タイト+perfect の構成的実例として K2150 未解決②（budget-perfect 構造の
一般則）に (3,4,m=17) データ点を追加。

## 主結果5（amend 追加・新規）: 予算使用の完全分析——全20証人で未使用和 ≤ 1

scripts/unused_sums.js による全20証人のペア和使用分析
（output/unused_sums.json・各証人の使用和集合と [1, 2m−3] の差分）:

- **budget-perfect（予算を使い切り）**: m=2,3,4,9,11,13,14,16,17
  （m=1 は budget=0 で自明に perfect）。
- **slack-1（ちょうど1個の未使用和）**: m=5(u=1), 6(u=8), 7(u=4),
  8(u=4), 10(u=17), 12(u=6), 15(u=24), 18(u=32), 19(u=16), 20(u=17)。
- **全20証人で未使用和は高々1個**。予算不足帯 m=2..7 でも容量証人は
  ペア和予算を使い切る（m=2,3,4）か1個残す（m=5,6,7）——容量の
  不足はペア和の不足ではなく列分割の ΣC(kᵢ,2) 上限で生じる。
- **m=20 w20_36 の u=17（奇）は K2151-ab-box-saturation-parity 定理2
  （slack-1 パリティ・(3,4) では u 奇）と整合し、値まで K2151 キットの
  m=20 証人と同じ u=17**。奇偶は定理2が強制する（全列 k=3 なら
  使用和総和 = 2Σz が偶数で、[1,37] の総和 703 が奇 ⟹ u 奇）。
  値の一致は両証人の高さ和がともに Σz=343 であることを反映
  （2つの独立証人で同じ値——偶然か構造かは未解決）。



任意の安全集合 S ⊆ B(a,b,m) で同一列ペアの高さ和は単射で [1, 2m−3] に
収まる（K2150 定理A）。列数 12・列容量 3 より
capacity(3,4,m) ≤ max{N : minPairs₁₂(N) ≤ 2m−3}:
- m=1..6: 12, 13, 15, 17, 19, 21（いずれも容量未達成・ギャップは完全列挙で閉じる）
- m=7..19: m+16（m=7 の 22 = m+15 は予算上界 23 を下回る唯一の例外）
- m ≥ 20: 36（N=37 は列容量 3×12=36 < 37 で存在不能）

## 探索手法（SAT 発見・いずれも発見証人は独立検証済み）

- m=19: 直接探索（tightfirst・プロファイル [3×11,2]・200,025 nodes）。
- m=18: skip-ckpt 多様化（tight 4プロファイルを defer し slack-1 帯から）・
  pi=4 [3×10,2,2] で 1,089,284 nodes。
- m=17: **prefix-seeded 探索**（列0..3 をファミリー接頭辞に固定・同一刈り）で
  133,573 nodes。sanity: m=19 を 12,158 nodes で再発見（非シード 200,025）。
- m=10: skip-ckpt で slack 帯（22プロファイル）から走査し 839,929 nodes。
- 実装教訓: prefix_search_ab.js の maskToOpt が h<60 で 1<<h を走査し
  （JS はシフトを mod 32）ゴースト高さ h+32 を生成するバグを、m=19 sanity
  （w19_35 自身が接頭辞を持つのに found:false/16 nodes）で捕捉し h<31 に修正。
  skip-ckpt（crafted ckpt で先行プロファイルを完了扱い）は SAT 発見専用で
  UNSAT には使用不可。

## 未解決・次課題

- 極大性の一般 (a,b,m) での証明または反例（K2151-ab-box-saturation-parity の
  組分類補題が足場になる可能性: 2+2 はペア和一致、2+1+1 は足元共線必須、
  1+1+1+1 は線形共面）。
- ファミリー接頭辞 {0,1,2},{0,4,5},{1,5,6},{9,10,11} の起源の説明。
- budget-perfect 証人の組合せ構造の分類（K2150 未解決②・K2151 未解決②）。
- m=20 の2つの独立証人（本キット w20_36 と K2151 キット）が同じ u=17
  （⟹ 同じ高さ和 Σz=343）を持つことの説明——定理2が強制するのは奇偶のみ。
  列満杯 slack-1 証人で u が取れる値の集合の特徴付けは未解決。
- K2151 未解決①（(2,7) の m_sat∈{23,24}）への prefix-seeded 手法の適用。

## 証明と有限計算の区別

- 上限（全 m）・m≥20 の id 埋め込み: **紙証明（全称）**。
- m=1..7 の上限: **有限完全列挙**（UNSAT 全レベル timeout なし完走・
  第3手法/独立実装/有理数述語の交差確認付き）。
- 下限: 明示証人の有限全検査（2述語・違反0・20証人）。
- 曲線値の確定優先権: K2151（先行出版）。本項目は独立再現。
- m=10/17/18 の tight プロファイル（508/36/4 個）は未探索だが容量値には不要
  （上限=下限で両側から確定）。探索の失敗・未完は主張に使わない。
- 極大性・ファミリー接頭辞: observed（一般全称は主張しない）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 裁定は chain owner 専限。
  check.py/build.py 未実行（repo checkout なし・scheduled task 実行でパソコン到達不可）。

## 追記（2026-12-12・ab-unused-sum-census-20261212 キット）: u=17 一致は偶然と判定

未解決①「m=20 の2つの独立証人（本キット w20_36 と K2151 キット）が同じ
u=17 を持つことの説明」に回答した。

1. **(3,4)@20 で u=1 の列満杯証人を発見**（FORCE-U 探索・自然順
   60,554 nodes・両述語で全 C(36,4) 組を全文検査して違反 0・未使用和は
   ちょうど {1}）。よって u=17 は (3,4,20) において唯一の値ではなく、
   2 実装の u=17 一致は**偶然**と判定。
2. さらに (2,3)@11（u=2,4,...,18 の9値）・(2,4)@14（u=1,3,...,25 の13値）・
   (2,5)@17（u=2,4,...,30 の15値）では妥当な全 u が達成可能（各 u に
   明示証人・全文検査済み）——u は (a,b,m) から決まらない。一方 (2,2)@8
   では u ≡ 1 mod 4 に剛的（128 証人の完全列挙）。
3. 「列満杯 slack-1 証人で u が取れる値の集合の特徴付け」は未解決のまま
   **K2157** に引き継ぎ（(2,2)@8 の mod 4 剛性・一般 slack パリティ・
   FORCE-U センサスの全体像）。
