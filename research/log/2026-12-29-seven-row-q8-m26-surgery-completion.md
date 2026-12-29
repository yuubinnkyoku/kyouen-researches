# 2026-12-29 seven-row-q8 m26 surgery — 完了ログ (fast lane, 0530z instance)

Takeover 宣言 `research/log/2026-12-29-seven-row-q8-m26-surgery-takeover.md`
(commit aa4ee55c) の完遂。kit part 1 (commit 663ac710) に続き、part 2 を
同 kit に追加した (単一コミット、K item K3755 を同梱)。

## 今回の成果 (part 2)

1. **2手 (4編集) 連続安全 surgery: 6シード完全否定。**
   - W25 class A (id@0, target (25,3)): 936 safe first moves /
     12,878 s2候補 / 81,879 exact second-move 評価 / 4,086 special-case
     verifyConfig / 0 hits。
   - W25 class B (id@1, target (0,3)): 936 / 12,878 / 81,872 / 4,092 / 0。
   - W24 4 orbit 代表 (id@0, id@1, id@2, H@2): 各 972 / 12,072 / 84,408 /
     0 / 0。統計の完全一致は偶然 (key 集合の共通部分は 972個中
     211/87/4/211/171/524 を確認済み)。
   - 総計: 5,760 safe first moves, 74,044 s2候補, 501,383 exact evaluations,
     8,178 special verifyConfig, 0 hits。
2. **A/B 検証 (再実行・記録化)**: fast decider uncoveredMove vs
   from-scratch 参照 (C1 全曲線再列挙の独立コード経路) vs pinned
   verifyConfig — class B 936/936, w24 id@0 972/972, 両方 PASS
   (`output/ab_classB_dx1.json`, `output/ab_w24_id0.json`,
   driver `scripts/ab.js`)。
3. **集計**: `output/p2c_summary.json` (進行JSONL6ファイルの集計、
   progress フィールドの意味定義、keySetDistinctness、non-claims)。
4. **K3755** (`research/knowledge/items/K3755-seven-row-q8-m26-surgery-isolation.md`):
   1手・2手完全否定、配置同値分類、A/B 検証、帰結 (witness 孤立性の
   最初の定量的バウンド、M_{7,8} ∈ [26,651] 不変) を昇格。

## スコープと非主張

- 編集距離バウンドのみ (<= 2手、中間配置 safe)。幅の不在は主張しない。
- jump pair (両手単独 unsafe / jointly safe) は対象外。
- 3手以上は未実施。
- 11x11 UNKNOWN; verdicts 不消費; WIN/LOSS 判定は chain owner 専権。

## 開示

- part 1 公開の `scripts/phase2c.js` は verifyConfig 直接呼び出し版だった。
  part 2 では A/B 検証済みの fast decider 版に置換 (列挙・フィルタは同一、
  hit と special case は引き続き pinned verifyConfig が最終決定、
  MISMATCH guard 付きで 0 件)。旧版は git 履歴に残る。
- K番号の割り当て: 当初 K3754 を選んだが、push 直前の最新 main 再取得で
  並走 fast lane (0455z) が K3754 を使用済みであることを検出し (衝突検知
  により push を中止)、K3755 に変更した。
- 宣言時 HEAD c8d55d59 → part 1 (663ac710) → part 2 (このコミット)。

## 次の候補 (次回の高速レーンへ)

- (7,7) m=28 frontier への同機械の適用 (m=27 witness 41石
  rows [6,6,6,5,6,6,6] を 7x28 に配置 → census → repair; 要先行宣言)。
- 3手探索 (探索空間は 2手の ~936² 系まで膨らむため、まず help-set/
  uncovered 集合の構造による枝刈り見積もりが必要)。
- (4,5) m=24 等の他 frontier への surgery 展開。
