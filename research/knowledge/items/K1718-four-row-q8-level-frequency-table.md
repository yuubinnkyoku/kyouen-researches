---
id: K1718
title: "4×m・q=8 盤のレベル別頻度表 N(m,Σ) が m=1..10 の全レベルで幾何直接センサスにより確定（m=8 {25:400, 26:2700, 27:3740, 28:388}・m=9 {26:1720, 27:38476, 28:745056}・m=10 {27:6400, 28:144984310}・仮定なし: E特徴づけ定理も局部円構造も不使用、from-scratch カタログ+定義通りの安全/極大判定）— K1658 完全極大ヒストグラムの m=8,9 ラベル転置を特定・修正、K1657 deficientHist・family 内訳・rowfilter 分割と全一致、Node/Python 2言語4系統+全 witness 幾何検証+2走 byte-identical。追試で below-μ 全セル（m=8 |E|=8・m=9 |E|=11,12・m=10 |E|=14..16）も幾何直接 0 を確認し m=8..10 の初等範囲全体が仮定なし完結"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-q8-level-census-20261205/
topics: [rectangles, maximal-safe, variants, counting]
aliases: [level frequency table q8 four-row, N(m,Sigma) q8, レベル別頻度表 4行 q8, q8 level census]
relations:
- type: extends
  target: K1657
  note: "μ..壁レベルの頻度表を確定。K1657 実験出力の deficientHist（|E| キー・Σ=4m−|E|）・witnessCountAtMax・family 内訳（m=8 Σ=25: 240+160・m=9 Σ=26: 1700+20）・dfs rowfilter 分割（m=10: 608/2592/2592/608）が本センサス（仮定なし・from-scratch カタログ・定義通りの安全/極大判定）と完全一致。追試で μ未満セル（m=9 |E|=11,12・m=10 |E|=14..16）の 0 も幾何直接列挙で独立確認し K1657 dfs への依拠を解消。K1657 限界行を更新"
- type: extends
  target: K1658
  note: "28石壁セル F(8)=388・F(9)=745056・F(10)=144984310 を生列挙で独立再現（m=10 壁は 207M 候補の直接全走査）。K1658 本文第7節の m=8,9 ヒストグラム行の Σ ラベル転置（K1657 deficientHist の |E| キーを Σ へ誤転置・両端逆転）を特定し、同項目で修正"
- type: related
  target: K1703
  note: "q=7 レベル別頻度表の q=8 対応項。q=8 は m≥11 で全極大が 28 石壁（K0077）のため壁未満レベルは m≤10 に限られ、階段構造は m=10 で終端"
- type: related
  target: K1711
  note: "q=6 サブウォールレベル表の q=8 対応項。q=8 の m=8..10 が q=6 のサブウォール帯に相当"
- type: resolved_by
  target: K1719
  note: "残課題だった行位置非対称性の幾何的原因解析とフィルタ生存数の行非対称の構造解析が K1719 で解決(欠損行候補フィルタの経路帰着と閉形式計数。below-μ 記録の filterSurvivors 4/18/2/64/8/0 を全て閉形式が再現)"
artifacts:
- path: research/experiments/four-row-q8-level-census-20261205/README.md
  role: proof
  note: "完全レベル表・K1658 誤記修正の根拠・手法（仮定なし）・検証スタック・再現コマンド・範囲と限界・追試（below-μ 再列挙）"
- path: research/experiments/four-row-q8-level-census-20261205/output/census_m1_m8.json
  role: data
  note: "Node センサス m=1..8（全レベル・プロファイル別内訳・カタログ構造・外部対照 expectedChecks all match）"
- path: research/experiments/four-row-q8-level-census-20261205/output/census_m9.json
  role: data
  note: "Node センサス m=9（壁 witness ストリーム md5 7a59751736aed504aefde2afc0f48a5c・全 745056 件）"
- path: research/experiments/four-row-q8-level-census-20261205/output/census_m10.json
  role: data
  note: "Node センサス m=10（壁 144,984,310 生列挙・|E|=13 kill-prune 6400・行別 608/2592/2592/608）"
- path: research/experiments/four-row-q8-level-census-20261205/output/python_crosscheck_m1_m8.json
  role: verifier
  note: "Python 独立（Fraction 外心カタログ・多倍長マスク）。m=8 witness ストリーム md5 57d30518d0fa2b0286386f953fef6bfb が Node と一致"
- path: research/experiments/four-row-q8-level-census-20261205/output/python_crosscheck_m9.json
  role: verifier
  note: "Python 壁生列挙（md5 一致）+ service-first による |E|=9,10 独立算出（38476・1700+20）"
- path: research/experiments/four-row-q8-level-census-20261205/output/python_crosscheck_m10.json
  role: verifier
  note: "Python service-first による |E|=13 独立算出（6400・行別分割一致）"
- path: research/experiments/four-row-q8-level-census-20261205/output/below_mu_zeros.json
  role: verifier
  note: "追試: below-μ 6 セル（m=8 |E|=8・m=9 |E|=11,12・m=10 |E|=14,15,16）の Node kill-prune 結果、全 0。正の対照 kDef=4 で 240/1700/6400 再現 PASS"
- path: research/experiments/four-row-q8-level-census-20261205/output/below_mu_py.json
  role: verifier
  note: "追試: Python service-first 独立対照（全セル 0・複数欠損行プロファイルは鳩の巣死滅を 3000 サンプル/プロファイルで経験検証）"
- path: research/experiments/four-row-q8-level-census-20261205/output/verify_geometry.json
  role: verifier
  note: "全 witness 幾何検証（7228+40196+6400+10000+745056 全件 0 違反・3点組直接検査 300 件・負の対照 PASS・ALL_OK）"
- path: research/experiments/four-row-q8-level-census-20261205/output/witnesses_m8_all.jsonl
  role: data
  note: "m=8 全レベル witness 7228 件（Σ=25..28）"
- path: research/experiments/four-row-q8-level-census-20261205/output/witnesses_m9_s26.jsonl
  role: data
  note: "m=9 Σ=26 witness 全 1720 件（md5 f1cdde08981b6d20c123b59ff17b63f0）"
- path: research/experiments/four-row-q8-level-census-20261205/output/witnesses_m9_s27_sample.jsonl
  role: data
  note: "m=9 Σ=27 witness 先頭 1000 件標本。全 38476 件は未出版（ストリーム md5 2000b1afd06b0ab257ac2707e0cf231d・census_q8.js m9 で byte-identical 再生成）"
- path: research/experiments/four-row-q8-level-census-20261205/output/witnesses_m10_s27.jsonl
  role: data
  note: "m=10 Σ=27 witness 全 6400 件（md5 3472cbcba2b368406af2fce38a3e9001）"
- path: research/experiments/four-row-q8-level-census-20261205/output/witnesses_m10_wall_sample.jsonl
  role: data
  note: "m=10 壁 witness 先頭 10000 件サンプル（全 144,984,310 件は未出版・md5 4d4c63f594233574e76631f723b7c42e はサンプル分）"
- path: research/experiments/four-row-q8-level-census-20261205/scripts/census_q8.js
  role: verifier
  note: "Node センサス（整数正規化 from-scratch カタログ・lo/hi 分割マスク・生列挙 + m=10 kill-prune DFS）"
- path: research/experiments/four-row-q8-level-census-20261205/scripts/census_q8.py
  role: verifier
  note: "Python 独立センサス（Fraction 外心カタログ・多倍長ビットマスク・生列挙 + service-first）"
- path: research/experiments/four-row-q8-level-census-20261205/scripts/verify_geometry.py
  role: verifier
  note: "幾何検証器（全 witness 安全+極大・3点組円直接検査・負の対照）"
- path: research/experiments/four-row-q8-level-census-20261205/scripts/below_mu.js
  role: verifier
  note: "追試: below-μ セルの一般化 kill-prune（censusM10E13 の (m,kDef) パラメータ化・正の対照込み）"
- path: research/experiments/four-row-q8-level-census-20261205/scripts/below_mu_py.py
  role: verifier
  note: "追試: Python 独立対照（service-first + 初等注入境界のサンプル検証）"
- path: research/experiments/four-row-q8-level-census-20261205/MANIFEST-sha256
  role: data
  note: "実験全ファイル SHA-256"
status: computed
---

# q=8 4×m レベル別頻度表の完成（幾何直接センサス）と K1658 ヒストグラム誤記の修正

## 主張

4×m 標準整数格子・q=8（禁止: 同一円・直線上の 8 点）における極大安全配置の
レベル別総数 N(m,Σ) は m=1..10 の全レベルで以下の通り確定した
（**仮定なし幾何直接センサス**: E特徴づけ定理も局部円構造定理も不使用、
from-scratch カタログと定義通りの安全/極大判定のみ）:

| m | μ | N(m,Σ) |
|---|---|--------|
| 1..3 | 4m | {4m: 1}（カタログ空・唯一の極大は満盤） |
| 4 | 15 | {15: 8} |
| 5 | 18 | {18: 36, 19: 2} |
| 6 | 21 | {21: 144, 22: 28} |
| 7 | 24 | {24: 256, 25: 192, 26: 8} |
| 8 | 25 | **{25: 400, 26: 2700, 27: 3740, 28: 388}** |
| 9 | 26 | **{26: 1720, 27: 38476, 28: 745056}** |
| 10 | 27 | **{27: 6400, 28: 144984310}** |

μ未満は定義より 0 であり、**追試（2026-12-05 同日）で m=8..10 の全
below-μ セル（m=8 |E|=8・m=9 |E|=11,12・m=10 |E|=14,15,16）を
幾何直接列挙でも 0 と機械確認**した。これで m=8..10 の初等範囲
（|E| ≤ 3(m−7)+(m−3) = 4m−24）の全セルが仮定なし幾何直接となる。
m≥11 は K0077 により {28: F(m)}（K1658）で
壁未満レベルは存在しない。よって **q=8 のレベル別頻度表は m 全域で完結**。

1. **K1658 誤記の修正**: K1658 本文第7節は m=8 を
   {25:3740, 26:2700, 27:400, 28:388}、m=9 を {26:38476, 27:1720, 28:745056}
   と掲載していたが、これは K1657 実験出力 deficientHist の |E| キー
   （|E| 昇順 = Σ 降順）を Σ ラベルへ誤転置したもの。正しい割当
   Σ=4m−|E| は上表（合計 7228/785252 と m=10 行は当初から正しい）。
   K1658 は本項で修正済み。
2. **family・位置内訳**（K1657 外部対照と一致）:
   m=8 Σ=25 = (4,1,1,1) 系 240（8/112/112/8）+ (3,2,1,1) 系 160（80+80）。
   m=9 Σ=26 = (4,2,2,2) 1700 + (3,3,2,2) 20。
   m=10 Σ=27 = 欠損行別 608/2592/2592/608（K1657 dfs rowfilter 分割と一致）。
3. **行位置非対称性（有限観測）**: 欠損行が row 0/3 か row 1/2 かで
   同一プロファイルの件数が 14 倍（m=8 Σ=25）・約 2.2 倍（m=9 Σ=27）異なる。
   円の行内セル配置（rows 0,3 は隣接 2 列・rows 1,2 は 3 離れた 2 列）に
   起因すると推測されるが未解析。
4. **初等注入境界（補題・全称）**: 欠損行の各空き x は |C∩E|=1 の
   サービ円を要し、その円がサーブできる空きは x のみ。さらに異なる
   2 つの欠損空きが同一のサービ円候補を持てない（x の候補円は x の行で
   C∩E={x}・他の欠損行で C∩E=0 を要求するため）。よって欠損空き総数は
   カタログ円数 m−3 以下であり、3(m−7) < |E| ≤ 4m−24 の各 |E| の
   行プロファイルは「欠損 1 行・空き |E|−3(m−7)」に一意に決まる。
   この補題が below-μ 追試の列挙範囲を正当化する（複数欠損行
   プロファイルは全セルでこの境界により排除、Python 側で
   3000 サンプル/プロファイルの経験検証も実施）。

## 根拠

- **カタログ**: 全 3 点組→整数正規化円 D(x²+y²)+Ux+Vy+W=0、盤上 ≥8 点のみ。
  m=4..10 で m−3 個・局部円 C_t 構造と一致（照合出力のみで前提にしない）。
  8 共線は水平行のみ（非水平直線は 4 行と各 ≤1 点）、違反円は必ず盤上
  ≥8 点の円であることは初等。
- **判定**: 安全 ⟺ 全行 ≤7 石・全カタログ円 ≥1 空き。
  極大 ⟺ 各空き x で行遮断（行 7 石）または単独サービス
  （x を含む円 C で |C∩E|=1）。定義の直接的言い換えのみで
  特徴づけ定理を不使用（同定理の内容と本判定の同値性は結果的に機械確認）。
- **多系統検証**: Node 生列挙（m=1..10 全レベル）= Python 生列挙
  （m=4..9・Fraction 外心カタログ・多倍長マスク）= Python service-first
  （m=9 |E|=9,10・m=10 |E|=13）= Node kill-prune（m=10 |E|=13）。
  witness ストリーム md5 が言語間で一致（m=8 全 7228 件・m=9 壁全 745056 件）。
- **below-μ 追試（2 実装）**: Node kill-prune 一般化版 below_mu.js
  （全 6 セル 0・128ms）と Python service-first below_mu_py.py
  （全 6 セル 0・31s）で独立確認。正の対照として一般化 kill-prune は
  kDef=4 で既知の単一欠損行プロファイル計数 240（m=8 Σ=25 (4,1,1,1) 系・
  行別 8/112/112/8）・1700（m=9 Σ=26 (4,2,2,2)）・6400
  （m=10 Σ=27・行別 608/2592/2592/608）を全て再現（PASS）。
- **幾何検証**: 出版 witness 全件（m=8 7228・m=9 40196・m=10 s27 6400・
  m=10 壁サンプル 10000・m=9 壁再列挙 745056）安全+極大 0 違反。
  カタログ不使用 3 点組直接検査 300 件 PASS。負の対照
  （行 8 石・満盤・極大+空き追加は非極大）全 PASS。
- **決定性**: 全 witness ファイル 2 走 byte-identical。
- **外部対照**: K1657 deficientHist・witnessCountAtMax・family 内訳・
  rowfilter 分割、K1658 F 値 3 点、K1654 m=4..7 ヒストグラム、
  全て一致（expectedChecks all match: true）。

## 範囲と限界

- m=8..10 の幾何直接範囲は μ..壁に加え below-μ 全セル（追試）まで拡大済み。
  初等範囲 |E| ≤ 4m−24 の外（|E| ≥ 4m−23）は初等注入境界により
  プロファイルが存在せず 0（境界自体は上記補題による全称証明）。
- m≥11 の F(m) は本項で再計算せず K1658/K1689 に依拠（m=10 壁のみ生列挙で再現）。
- 行位置非対称性の原因解析は K1719 で解決（候補フィルタの経路帰着と閉形式計数）。
- μ・Grundy・勝敗は対象外。11×11 空盤・19 roots・二石 root {60,27}・
  第三手 {100,108}・S2・全 closure class は全時点 UNKNOWN。
  本結果は verdict を消費しない。本成果で 11×11 に直接効く
  構造補題・枝刈りは現時点でない。

## 残課題

- ~~行位置非対称性（row 0/3 vs 1/2）の幾何的原因の解析と一般化。~~
  → K1719 で解決（経路帰着+閉形式。外周=隣接対+端無被覆・内周=距離3対+全列被覆）。
- q=6 (K1711)・q=7 (K1703)・q=8 (本項) のレベル表の cross-q 比較構造
  （壁手前ピークの有無・階段の傾き）の体系化。
- ~~below-μ 追試で観測されたフィルタ生存数の行非対称
  （m=9 |E|=11: 18・m=10 |E|=14: 64 など、葉 0 との対比）の構造解析。~~
  → K1719 で解決（閉形式 A(m−2,kDef) と 3 経路畳み込みが全セルを再現）。
