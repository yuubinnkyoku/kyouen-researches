# dimcirc round34 (2026-12-08): K_circ(2,7,20) ≥ 38 — 38点 witness 2本・セル {38,39}

高速レーン round34。対象は b=7 列の未着手セル m=20
（前回 round33 は m=19 {37,38}・K1886）。成果は 4 項目:
38点 witness 2本（三重検査 PASS）・両 witness の B(2,7,20) 極大性
（k=1 完全 addable scan）・既知 witness 埋め込みの greedy 37点拡張・
T=39 SA 12M iteration 陰性（ヒューリスティック）。K item は K1892。

## 経緯

1. **カタログ較正**。cat_2_7_20.json を box_catalog.js で再生成
   （280点・365,122 quads）。box_catalog.js は (2,7,10)=140点/56,225
   quads・(2,7,19)=266点/316,278 quads の既刊値（K1875 時点）と完全
   一致で較正済み。7 スクリプトすべて git blob sha1 が GitHub listing
   値と一致することを確認（open_url の content は約 4KB 間隔で改行が
   挿入され破損するため、取得は github_app.get_file_contents →
   tools.file_system.write_file の直接渡しで行った）。
2. **addable scan（既知 witness 埋め込み）**。id = x+2(y+7z) は m に
   依存しないので、既知 witness を B(2,7,20) に id 保存で埋め込める。
   m=19 の 37点（K1886）と m=17 の 36点 s121212（K1876）は極大・
   m=17 の 36点 s31337 は点 266=(0,0,19) のみ addable。
3. **greedy 37点拡張**。新規ツール iter_extend.js（決定論的 k=1
   拡張ループ・最終状態の全カタログ安全性検査つき）で s31337+266 の
   37点集合を取得（contained_quads=0・safe）。1 歩で極大打ち切り。
4. **SA 38点発見**。anneal_2bm_any2.js（published 必要条件パターン
   生成・blob sha1 42fb1073 で main と byte-exact）cold start・
   seed 12345 で iter 748,967・seed 777 で iter 719,246 で 38点
   witness 2本を発見（wall 約 38 秒/2M iter）。
5. **三重検査**。witness_check.py と wcheck27.py の両経路で PASS×2:
   catalog-free Fraction C(38,4)=73,815 組 0 違反・catalog 交差
   contained=0（365,122 quads）・構造 プロファイル (10,4,0,0)・
   Sum2 34 distinct・max 37 = 2m−3。
6. **T=39 SA 陰性**。5 run 計 12M iteration（12345 2M best=2・777
   2M・31337 2M・121212 2M・12345 4M）全不発。T=39 の必要条件
   プロファイルは (11,3,0,0) と (12,1,1,0) の 2 つのみで
   （(13,0,0,1) は Sum2 予算で除外）、K1877 の k=0 計数と一致。
   m=18/19 と同じ cap−1 予想（K=38）の傍証。ヒューリスティック。
7. **38点 witness の極大性**。scan_addable.js k=1 完全検査で両
   witness とも addable=0（B(2,7,20) で極大）。
8. **派生 witness**。transpose_2bm.js で (2,20,7) ≥ 38（K1858・
   実際は等号）。新規ツール crossb_embed.js で (2,8,20)/(2,9,20)/
   (2,10,20) ≥ 38（K1857）。すべて catalog-free 検査 safe。

## 検証の開示事項

- wcheck27.py はレポートに stale な "round27" ラベルを出力するが、
  既刊の wcheck_2719_37.json と同型の既知の問題で、検査内容自体には
  影響しない（wcheck_2720_38.json の参照カタログは cat_2_7_20.json）。
- check.py/build.py は未実行（sandbox に repo checkout がない・
  本レーンの慣例どおり K item と log で開示）。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- worklist README への集約は AGENTS.md の「巨大共有 Markdown へ
  集約しない」方針により見送り。

## 出版

- K item: research/knowledge/items/K1892-2bm-2720-38cap-witness.md
- 実験出力 11ファイル: research/experiments/dimcirc-b7-round10-20261207/output/worklist/
- スクリプト 2ファイル（iter_extend.js・crossb_embed.js）:
  research/experiments/dimcirc-b7-round10-20261207/scripts/
- 単一コミットで main に直接反映（branch/PR なし・AGENTS.md 方針）。
  push 直前に list_commits で最新 main を再取得し、K 番号の並走競合を
  確認した（K1892 は未使用を確認のうで使用）。
