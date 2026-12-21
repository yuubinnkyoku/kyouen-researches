# dimcirc round34b (2026-12-08): K_circ(2,7,21) ≥ 39 — 39点 witness・セル {39,40}

高速レーン round34 の第 2 成果（K1892 出版直後に継続実施）。対象は
b=7 列の未着手セル m=21。成果は 3 項目: 39点 witness 1本（三重検査
PASS）・witness の B(2,7,21) 極大性（k=1 完全 addable scan）・
T=40 SA 12M iteration 陰性（ヒューリスティック）。K item は K1893。

## 経緯

1. **カタログ生成**。cat_2_7_21.json を box_catalog.js で生成
   （294点・418,813 quads・circles>=4 192,871・lines>=4 668）。
   box_catalog.js は (2,7,10)/(2,7,19) 既刊値で較正済み（K1892 の
   出版ファイル群と同じ較正状態）。
2. **T=40 SA 4 run 陰性**。seed 12345/777/31337/121212 各 2M
   iteration、best = 3/5/2/5、すべて不発。
3. **T=39 SA 発見**。seed 777・iter 1,012,030（wall 約 60 秒）で
   39点 witness を発見。
4. **三重検査**。witness_check.py + wcheck27.py の両経路で PASS:
   catalog-free Fraction C(39,4)=82,251 組 0 違反・catalog 交差
   contained=0（418,813 quads）・構造 プロファイル (11,3,0,0)・
   Sum2 36 distinct・max 39 = 2m−3。
5. **極大性**。scan_addable.js k=1 完全検査で addable=0
   （pool=1 maximal=1）。
6. **派生 witness**。transpose_2bm.js で (2,21,7) ≥ 39（K1858・
   実際は等号）。crossb_embed.js で (2,8,21)/(2,9,21)/(2,10,21)
   ≥ 39（K1857）。すべて catalog-free 検査 safe。
7. **T=40 追加 2 run 陰性**。seed 777 4M（best=3）・seed 424242
   2M（best=4）。計 6 run 12M iteration すべて不発。
8. **必要条件プロファイルの独立導出**。T=40 の feasible プロファイル
   は (13,0,1)（Sum2 39/39 飽和・14 行中 13 行 3 点詰め）と
   (12,2,0)（Sum2 38）の 2 つのみ。K1877 の k=0 計数と一致。
   T=39 は (11,3,0,0)/(12,1,1,0)/(13,0,0,0) の 3 つで、発見
   witness は (11,3,0,0) を実現。

## 検証の開示事項

- wcheck27.py はレポートに stale な "round27" ラベルを出力するが
  （wcheck_2721_39.json 参照）、既刊の wcheck_2719_37.json・
  wcheck_2720_38.json と同型の既知の問題で、検査内容自体には影響
  しない（参照カタログは cat_2_7_21.json）。
- check.py/build.py は未実行（sandbox に repo checkout がない・
  本レーンの慣例どおり K item と log で開示）。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- worklist README への集約は AGENTS.md の「巨大共有 Markdown へ
  集約しない」方針により見送り。

## 出版

- K item: research/knowledge/items/K1893-2bm-2721-39cap-witness.md
- 実験出力 8ファイル: research/experiments/dimcirc-b7-round10-20261207/output/worklist/
- 単一コミットで main に直接反映（branch/PR なし・AGENTS.md 方針）。
  push 直前に list_commits で最新 main を再取得し、K1893 の並走競合を
  確認（18:41Z 時点で K1892 が最新・K1893 未使用を確認のうえ使用）。
