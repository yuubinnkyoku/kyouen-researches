# 2026-12-31 0633z fast lane 成果: search6@1e14 whale 実行 — mult=126 初出発見 (0730z results)

宣言: commit a7f4b43a (2026-12-31 0633z, publish-then-execute)。
実験: research/experiments/three-row-q4-whale-1e14-20261231/
項目: K8282 (仮番号、出版時に再確認)

## 主結果

**mult=126 の初出: s = 73,279,847,655,963** (≈7.33e13)。
s^2+8 = 17^6 * 89^2 * 409^2 * 4073 * 41222521、D=252、S=0、
パターン {6,2,2,1,1}。10^14 以下の mult=126 span はちょうど 3つ
(残り: 85,310,712,035,064 / 90,965,930,234,367、いずれも 17^6 型)。

**F=6 系残り 10 mults (35,49,70,98,105,140,147,175,189,196) は
10^14 以下に不在** (従来 1e10 から 100 倍更新)。
ladder_table.txt の該当 11 行を更新済み。

## 実行内容 (宣言スコープ (a)(b)(c))

### (b) パターン列挙による独立検証 — 完了・決定打

新手法 whale6_patterns.js: 17 進行の本体 (~8.29M 候補) を
mult ごとの (S=0 パターン P、17 指数 e∈{6..9}) ケースに分解し、
残りエントリ f≥2 を列挙素数 q≥41、1 エントリを free (R_min で B を
緊縮) に割当て、漸進的 CRT (クラス死んだら枝刈り) で歩き、
engine の factorS で完全素因数分解。
11 mults → 80 ケース / 560 クラス / 1,552,270 タプル /
22,471 factored / 10,233,573 pruned / ヒット 3 (全て mult=126) / 18s。

被覆の補完: p∈[41,1e4] (44,205 候補) は partA_smallprimes.js で
直接全分解 (mult ヒストグラムに 11 mults 0 件、17s)。
gap 素数 (1e4, 46415] (878 個) は gap6_check_1e14.js (c,p) 正方形
495,043 対 0 span (2s) + Hensel 経路交叉検査 PASS。
S=1 は出版済み pell60、最大指数≥10 は出版済み scan_* hits 0 行
(いずれも引用)。

検証: 1e12 でテスト mults {7,14,21,28,42,56,63,84} に対し
パターン法 == 素朴エンジン (v_17≥6 行) 8,551/8,551 EXACT MATCH
(0 欠落・0 矛盾)。3 ヒットは combo_verify PASS (combos=252,
hits=126, selfConj=0) かつ素朴エンジンの 5e10 窓掃引で全
フィールド一致の交叉確認。whale・partA とも byte-identical 再現。

### (a) 素朴トラック (16 chunk) — 未完・次回引き継ぎ

環境の 1 call 298s 予算内に chunk 11/16 が収まらず (リセット前は
65-290s/chunk で変動)、リセット後は未完。今回の追加成果:
ヒット 3 件を含む 5e10 窓 (chunk 1465/1706/1819 of 2000) を
掃引し 3 行とも再現 (交叉確認に使用)。残 chunk は機械的な
継続作業として次回ランへ。レシピは absence-ladder キット出版済み
(search6_chunk_validation.txt)。

### (c) gap6_check@1e14 — 完了

上記の通り 878 gap 素数、495,043 (c,p) 対、0 span、crosscheck PASS。
K8280 erratum の pbound=46,415 を使用 (1e13 版からの
trial-division bound 100→1000 パッチ、gap6_check_1e14.js として出版)。

## エピステミック状態 (宣言と同一・不変)

11×11 空盤 UNKNOWN。verdicts 不消費・全行 adoption-pending
scratch・WIN/LOSS 判定は chain-owner 専権。check.py/build.py 未実行
(PC 到達不可・scheduled task)。生成領域は不編集
(items/experiments/log のみ追記、ladder_table.txt は実験 output
なので 11 行を in-place 更新)。

## 次回候補

- 素朴 16 chunk の残り (2-10, 12, 15, 0, 1) + G1/G2 ゲート。
  1 call 1 chunk で 300s 環境では 2 桁 chunk の完了に複数回を要す。
- mult=126 の 2 番目の構造 (3 span 全て 17^6 型・{6,2,2,1,1} 系):
  s ≡ ±1510362 (mod 17^6) 進行の mult=126 密度の理論的説明。
- F=6 系の次の不在拡張 (1e15) は whale の B が 1e28 になり
  列挙素数が増えるため、パターン法のまま数分で見込める。
