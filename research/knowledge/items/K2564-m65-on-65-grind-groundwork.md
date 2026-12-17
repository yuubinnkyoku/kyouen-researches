---
id: K2564
title: "m=65-on-65 grind groundwork: maxCircle(65)≤64 候補の設計定数（P(64)=238,546,349,125,276・Lmax=16,282,082,247,273→ドメイン l²≤265・504要素・窓 9.28/9.87/10.45e12・t構造 840/1,169/1,655・割当 565,278）とワークロード・センサス（総列挙 4,218,855,878,118,032・whale 233 割当が 92.91%・最大 1.03e15・実測レート換算 約315日/1コア）。0435z 予想 Lmax=14.45e12 は 66盤値との混同と訂正。エンジン・独立Python の二重導出が全定数で一致"
kind: computation
status: computed
topics:
- curve-size-census
- counting-bound
- geometry
- circle-lattice-points
- minimum-maximal-size
aliases:
- m=65-on-65 closure grind groundwork: design constants and full workload census
- P(64) = 238,546,349,125,276; Lmax = BUD_2(65) - P(64) = 16,282,082,247,273 -> domain len^2 <= 265 (504 elements, boundary clean flo12(265) <= Lmax < flo12(269), inverse-closed)
- windows BUD_k(65) - P(65) = 9,279,561,724,977 / 9,865,346,038,702 / 10,451,130,352,428 at k=4/3/2; t-structures 840/1,169/1,655; assignments 96,554/172,775/295,949 = 565,278
- census total enumeration 4,218,855,878,118,032 (k4 2.99e14 / k3 9.56e14 / k2 2.96e15); strata zero 8,056 / [1,1e6) 493,106 / [1e6,1e9) 56,674 / [1e9,1e12) 7,209 / >=1e12 233
- whales >=1e12 carry 92.91% of the work; max idx 269,329 (k=2, extras=[]) e = 1,029,816,560,841,112 (24.4% alone)
- direct grind estimate ~315 days single-core at the measured 155M enumerations/s (0425z) — 29x the m=66-on-66 grind
relations:
- type: extends
  target: K2562
  note: maxCircle(65)≤64 に残るのは m=65 のみ（m=66 は K2562 の直接閉包で排除・m≥67 は予算マージン 1,210,773,437,262 で排除）。本項は m=65-on-65 grind の groundwork（K2556 が m=66-on-66 に対して行ったものと同型）。grind エンジンは n65_closure.js（K2562 kit）のスクラッチ拡張 grind65_precompute.js（buildPrimitives(15)→(20) は接頭和不変・P(65..70) 公刊アンカー assert が保証）
- type: related
  target: K2556
  note: m=66-on-66 grind（総列挙 146T・割当 89,797・約11日/1コア）と対をなす 65盤 m=65 側のワークロード測定。総列挙は約 29 倍・割当数は 6.3 倍・ドメインは 416→504 要素。whale 層の集中度はさらに強く（92.91% vs m=66-on-66 の giants 15 割当）、グラインド着手前の構造的改善が必須という戦略的結論の根拠
artifacts:
- path: research/experiments/circle-65-m65-grind-groundwork-0635z-20261217/scripts/grind65_precompute.js
  role: verifier
  note: 公刊 n65_closure.js（blob 4d225706）のスクラッチ拡張。derive6565（設計定数）と census65on65（--from/--to ページング・--out 追記・resume 可能）を追加。buildPrimitives(20) 拡張は純追加で接頭和は不変
- path: research/experiments/circle-65-m65-grind-groundwork-0635z-20261217/scripts/xr6565_xcheck.py
  role: independent-verifier
  note: 独立 Python（自前原始表 |a|,|b|≤20・接頭和・境界公式・t-structure 列挙・割当列挙・クラス計数 XR2・エンジンとコード非共有）。P(64)・Lmax・ドメイン 504・t構造 840/1,169/1,655・割当 565,278 すべて一致・XR2 サンプル 32/32 厳密一致（whale 3 種を含む）
- path: research/experiments/circle-65-m65-grind-groundwork-0635z-20261217/output/census65on65-summary.json
  role: data
  note: センサス集計（総列挙・byK・層・whale 統計・全ファイル sha256 8df102ba…）
- path: research/experiments/circle-65-m65-grind-groundwork-0635z-20261217/output/census65on65-whales.jsonl
  role: data
  note: ≥1e12 の 233 whale 表（e 降順）。idx 269,329（k=2・extras=[]）が最大 1,029,816,560,841,112
- path: research/experiments/circle-65-m65-grind-groundwork-0635z-20261217/REGENERABLE.md
  role: documentation
  note: 全 565,278 行表（16MB・kit 外）の sha256・行数・5 ページ再生成コマンド。1 ページ再実行 byte-identical 確認済み
- path: research/experiments/circle-65-xcheck-0640z-20261217/scripts/xcheck65.js
  role: independent-verifier
  note: 第三実装（grind65_precompute.js・xr6565_xcheck.py とコード非共有・自前原始表 |a|,|b|≤16 は l²≤265 をちょうど覆い P(64..67) アンカー保証）。census65 全 565,278 行 byte-identical 再現（sha256 8df102ba… 一致）・derive65 全定数一致・アンカー（K2562 全行・K2556 集計+part0）一致・感度電池 4/4・決定性 byte-identical
- path: research/experiments/circle-65-xcheck-0640z-20261217/scripts/xcheck65_vantage.py
  role: independent-verifier
  note: 第4実装 Python。V1=K2562 センサス全 1,009 行・V2=whale 233 行・V3=裁定ケース（構造 1:2|1:2|1:25 の真値 43,872 を直接列挙・クラス計数DP・公刊 xr2Count コピーの三方向で確認）すべて一致
- path: research/experiments/circle-65-xcheck-0640z-20261217/output/xcheck65-census65.json
  role: data
  note: フルセンサス第三者照合（全チェック ok・再生成 sha256 一致）
scope: 標準65×65整数格子盤・m=65キャンペーンの groundwork。設計定数とワークロード計数は有限計算であり閉包主張なし。maxCircle(65) ≤ 64 は open のまま
evidence: dual_implementation_exact_agreement_on_all_design_constants_plus_full_565278_assignment_workload_census_with_stratified_whale_analysis_and_byte_identical_determinism
---

# m=65-on-65 grind groundwork（設計定数とワークロード・センサス）

## 命題の位置づけ

K2562 で maxCircle(65) ≤ 65 が確定した。次の目標 maxCircle(65) ≤ 64 には
65盤上の m=65 の不可能性が必要で、これは m=65-on-65 grind（K2556 の
m=66-on-66 と同型の割当単位閉包検査）で潰す。本項はその設計定数導出と
ワークロード測定（grind 未着手・閉包主張なし）。

## 主結果

1. **設計定数（二重導出で一致）**: P(64) = 238,546,349,125,276。
   Lmax = BUD_2(65) − P(64) = 16,282,082,247,273 → ドメイン l² ≤ 265・504 要素
   （境界 clean・逆元閉）。窓幅 BUD_k(65) − P(65) = 9,279,561,724,977 /
   9,865,346,038,702 / 10,451,130,352,428（k=4/3/2）。t構造 840/1,169/1,655。
   割当 96,554/172,775/295,949 = **565,278**。
2. **0435z 予想の訂正**: 「Lmax=14.45e12→len²≤205相当」は 66盤の
   Lmax66B = BUD_2(66) − P(65) との混同。正しくは 16.28e12 → l²≤265。
3. **ワークロード・センサス（全 565,278 割当）**: 総列挙
   **4,218,855,878,118,032**。層: zero 8,056・[1,1e6) 493,106・[1e6,1e9) 56,674・
   [1e9,1e12) 7,209・≥1e12 **233**（総量の 92.91%）。最大 whale idx 269,329
   （k=2・extras=[]）= 1,029,816,560,841,112（24.4%）。
4. **費用見積り**: 実測 155M 列挙/秒で約 **315 日・1コア**（m=66-on-66 の
   約 29 倍）。whale 層が支配的で、着手には構造的改善（枝刈り強化・
   対称性圧縮・whale forcePrefix スライス設計）が先決。

## 検証

- 独立 Python xr6565_xcheck.py（エンジンとコード非共有）が全定数・
  t構造数・割当数で一致、XR2 サンプル 32/32 厳密一致（whale を含む）。
- 決定性: census 1 ページ再実行 byte-identical・derive6565 2 回一致。
- 公刊アンカー P(65)/P(66)/P(67) は拡張原始表でも不変（assert）。

## 未解決・後続

- m=65-on-65 grind 本体は**未着手**（1 割当も処理していない）。
  maxCircle(65) ≤ 64 は open。
- 11×11 空盤は UNKNOWN（不変）。verdicts 不消費。

## アドエンダム（0635z 続報・K2565）

本項のワークロードに対する構造的改善を K2565（D4軌道圧縮）として出版した。
565,278 割当は 71,571 の D4 軌道に落ち（e 不変性は全軌道で機械検証済み）、
割当レールの軌道代表だけで 2.0000 倍、部分集合正準化まで含めた理想極限で
総仕事量 totalE/8 = 527,356,984,764,754 ≈ **39.3日/1コア**（本項の素の見積り
約315日の 1/8）。whale 233 割当は 46 軌道に圧縮。grind 着手は K2565 の
軌道代表表（orbit65-whales.jsonl）からが正道。

## アドエンダム（0640z 第三者交叉検証）

公刊 repo から再構築した独立第三実装 `xcheck65.js`（0640z kit・エンジン
grind65_precompute.js と独立 Python xr6565_xcheck.py のいずれともコード非共有）が
本項の全出版値を再現した。

1. **フルセンサス byte-identical**: 全 565,278 行（16,612,331 bytes）を再生成し
   sha256 `8df102ba…` が REGENERABLE.md 記載値と完全一致。集計全項目一致
   （総列挙・byK・層・whale 233 行 idx 整列で行単位一致・最大 idx 269,329）。
2. **アンカー**: K2562 センサス（m=66-on-65）全 1,009 行・K2556 センサス
   （m=66-on-66）89,797 行集計 + compact part-0 22,024 行が行単位一致。
   感度電池 4/4（予算 −1 BENIGN・−1e12 KILL・flo12+1 KILL・need+1 KILL）・
   決定性（ページ再実行 byte-identical）。
3. **構造的観察（新規）**:
   - **e の構造決定性**: 割当の XR2 計数 e は (k, t-structure) のみで決まる
     （extraFlo と自由ドメインのクラス計数は (c,l2) 多重集合のみの関数で、
     どのベクトルをピンしたかによらない）。第三実装は e を構造ごとに 1 回
     計算して割当へ展開し、毎 500 番目（1,131 件）をピン済みベクトルから
     domF を再構築して独立再計算し、展開を機械検証（不一致 0）。この方式で
     フルセンサスは約 95 秒（公刊エンジン 173 秒）。
   - **tie-break 規約**: 公刊エンジンの t-structure 順序付けは
     `localeCompare`（ICU 照合）で、code-point 比較と k=4 で 99 箇所順序が
     異なる。コストタイの構造ペアの割当ブロックが idx 空間で入れ替わるが
     **値の多重集合は完全同一**（計算誤りではない）。公刊 xr6565_xcheck.py
     （code-point 比較・32 サンプル）が検出しなかった理由を機械的に説明。
     裁定 idx 22075: 私実装順序では構造 1:2|1:2|1:25（e=43,872・三方向で
     確認）、公刊順序では入れ替わり先の構造（e=44,504・これも正しい値）。
