# 2026-12-31 0750z fast lane 成果: search6@1e15 whale — mult=35・mult=70 初出発見

宣言: commit 97dc2340 (2026-12-31 0750z, publish-then-execute)。
実験: research/experiments/three-row-q4-whale-1e15-20261231/
項目: K8283 (仮番号、出版時に再確認)

## 主結果

**mult=35 の初出: s = 674,227,909,592,904** (≈6.74e14)。
s^2+8 = 2^3 * 17^6 * 41^4 * 833094965771017、D=70、S=0、
パターン {6,4,1}。10^15 以下にちょうど 2 つ
(2 つ目: 962,740,117,167,312、同一構造)。

**mult=70 の初出: s = 303,986,011,051,617** (≈3.04e14)。
s^2+8 = 17^6 * 41^4 * 1873 * 723336640121、D=140、S=0、
パターン {6,4,1,1}。10^15 以下にちょうど 4 つ。4 つ目
(783,549,840,636,831) は 17^4 * 41^6 型で v_17=4: 17 本体列挙に
現れず partA 脚でのみ発見 (多脚被覆が効いている実例)。

**mult=126: 10^15 以下ちょうど 17 span** (初出は変わらず
73,279,847,655,963、K8282)。17 個すべて v_17=6・{6,2,2,1,1}。

**残り 8 mult {49, 98, 105, 140, 147, 175, 189, 196} は
10^15 以下に不在** (1e14 から 10 倍更新)。

## 実行内容 (宣言スコープ (a)(b)(c)(d))

### (a) whale 本体 (p=17, v_17 ∈ {6..9}) — 完了

whale6_patterns.js (不改変、K8282 の 1e12 EXACT MATCH 検証済み) を
Smax=1e15 で実行: 80 ケース、3,414,252 タプル、224,688 候補を
完全素因数分解、17,304,269 pruned、ヒット 22、339s。
完了後の再実行で factored dump byte-identical
(whale_1e15_rerun_check.txt)。

### (b) partA (p ∈ [41,1e4]) — 完了

442,029 候補を直接全素因数分解 (1,421s)。F=6 ヒットは mult=70 の
1 行のみ (17^4 * 41^6 型)。2 回の独立実行で mult ヒストグラム
完全一致 (determinism witness)。

### (c) gap6 (p ∈ (1e4, 1e5]) — 完了・二重経路

pbound = (1e30+8)^(1/6) = 100,000 (K8280 erratum 方式)。
直接 (c,p) 正方形判定 49,567,179 対 0 span (13.5s)。
新規 gap6_check_1e15.js: 高速 square test (float prefilter +
exact BigInt confirm、|s - sqrt(c)*p^3| <= 2 候補窓)。1e14 で
出版 gap6_check_1e14.txt と field-for-field 一致
(878 素数・495,043 対・0 span・同一カウント) で検証。
Hensel 経路交叉検査 (gap6_crosscheck.js): 2,089 素数、
進行基底 0、PASS。

### (d) ヒットの三方向検証 — 完了

- combo_verify (mult17 kit): 23 span すべて PASS
  (mult=35: 70/35/0; mult=70: 140/70/0; mult=126: 252/126/0)。
- 素朴窓掃引 (window_scan.js = 出版 chunk 実行器と同一ロジック、
  1e14 出版窓を field-identical 再現で検証済み): 新規 20 span の
  5e10 窓すべて全フィールド一致・0 miss。
- scan_10@1e17 の出版 hits (9,480 行) を 11 mults で直接 re-grep:
  0 行 (>=10 脚を firsthand に再確認; 1e15 ⊂ 1e17)。

## ladder_table 更新 (11 行、in-place)

- 35: absent<=1e14 → FOUND 674227909592904 (combo-verified)
- 70: absent<=1e14 → FOUND 303986011051617 (combo-verified)
- 126: FOUND(prev)、source note に 1e15 ext (17 spans) を反映
- 49, 98, 105, 140, 147, 175, 189, 196: absent<=1e14 → absent<=1e15

## 構造観察 (mult=126 第二構造)

{6,2,2,1,1} ケースのみが A = 17^6 * q^2 <= 1e15 を許し (224,617
walked)、他の m=126 パターンは A_min > 1e15 で全クラス死ぬ。
mult=35/70 の新規 span も 17^6 + 小素数^4 に集中 (partA の 41^6
型 1 件を除く)。認証済み有限分類 (1e15 以下)、密度定理ではない。

## 運用メモ (他レーンへの教訓)

- バックグラウンド長時間実行は setsid 必須 (素の nohup & は
  ラッパの process-group kill で死ぬ)。`cd X && setsid ... &` の
  & は AND-list 全体を background 化するため、foreground 部分の
  cwd は変わらない (相対パスの事故 1 件、絶対パスで解決)。
- partA 2 件・whale 3 件の重複起動が起きたが、いずれも決定論的で
  最終成果物は最終実行の single-pass 出力 (重複実行が determinism
  witness を無料で提供した)。

## エピステミック状態 (宣言と同一・不変)

11×11 空盤 UNKNOWN。verdicts 不消費・全行 adoption-pending
scratch・WIN/LOSS 判定は chain-owner 専権。check.py/build.py 未実行
(PC 到達不可・scheduled task)。生成領域は不編集
(items/experiments/log のみ追記、ladder_table.txt は実験 output
なので 11 行を in-place 更新)。

## 次回候補

- 素朴 16 chunk (1e14) の残り (2-10, 12, 15, 0, 1) + G1/G2 ゲート
  (K8282 から未変更、機械的継続)。
- mult=126 の密度の解析的説明 (1e14: 3 → 1e15: 17; パターン
  {6,2,2,1,1} の候補体積と cofactor 構造確率による heuristic の
  定式化、または Selberg-Delande 型の予想)。
- F=6 系の 1e16 拡張: whale の sieve が ~6.8e8 (メモリ 680MB) に
  達するため要対策 (sieve の segment 化)。gap6 は pbound=215443 で
  直接経路 ~1.2e10 対、float prefilter で数分見込み。
- partA 型の小素数脚を q=5 (3×m q=5 版) に転用する際の
  pbound/K_min の再導出。
