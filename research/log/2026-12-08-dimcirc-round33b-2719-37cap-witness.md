# round33b: K_circ(2,7,19) ≥ 37 (K1886) — 37点 witness 発見・セル {37,38} 狭窄

- 日付: 2026-12-08
- レーン: dimcirc 高速レーン (round33b)
- 成果: K1886 (result・proved)・witness 5本 (本体 + transpose + cross-b ×3)・
  wcheck 2本・本 log・README round33 addendum 2 セクション
- エピステミック状態: 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
  check.py/build.py 未実行 (sandbox に repo checkout なし・慣例開示)。

## §1 経緯

round33 本体 (K1885) 出版後、残時間で b=7 列の次の高価値セルを探索。
b=7 列は m=15..17 予算等号・m=18 {36,37} (並走 SA 所有) に対し
**m=19 は完全未着手**だった。

手順:

1. **addable scan (陰性)**: K1876 の 36点 witness 2本 (s121212/s31337)
   を B(2,7,19) に id 保存埋め込み (id = x+2(y+7z) は c に依存しないので
   埋め込みは自明)・scan_addable.js 完全 k=1 検査 → **両方とも極大
   (addable=0)**。37点 witness は既知 witness の 1点拡張では不可。
2. **SA T=37 (発見)**: anneal_2bm_any2.js (published 必要条件パターン
   生成) を cold start・seed 12345 で実行 → **iter 99,140 で 37点
   witness を発見 (wall 約 5 秒)**。
3. **三重検査 PASS**: catalog-free Fraction 検査 (C(37,4) = 66,045 組
   全列挙・0 違反)・catalog 交差 (cat_2_7_19.json = 266点・316,278
   quads・contained=0)・構造検査 (row sizes 3×9+2×5 = プロファイル
   (9,5,0,0)・Sum2 32 distinct・max 35 ≤ 2m−3)。
4. **T=38 SA (陰性・ヒューリスティック)**: 6 run 計 15M iteration
   (12345 1M best=3・777 2M best=2・31337 2M best=1・121212 2M best=3・
   31337 4M best=2・424242 4M best=2) すべて不発。
5. **派生 witness 生成・検査**: transpose (K1858) で (2,19,7) ≥ 37・
   cross-b 埋め込み (K1857) で (2,8,19)/(2,9,19)/(2,10,19) ≥ 37。
   各 66,045 quads catalog-free 検査 safe。

## §2 結果

- **K_circ(2,7,19) ∈ {37, 38}** (下界: witness・上界: K1755
  cap = min(m+3b−2, 6b) = min(38, 42) = 38)。
- K = 37 予想の傍証: T=38 の必要条件プロファイルは counting から
  (11,2,1,0) 型 (35 pair-sum が [1,35] を完全被覆) か (10,4,0,0) 型
  (34 pair-sum) に限られ、T=37 の (9,5,0,0) (32 pair-sum) より
  タイト。SA は best=1 まで到達しつつ未発見。
- ただし (2,7,16)/(2,8,12) の「2M 不発 → 4M 発見」教訓により
  断定しない (ヒューリスティック)。

## §3 env reset インシデント (round30 addendum 4 と同種・記録)

- T=38 の並列 4 run × 2M (バックグラウンド同時実行) が 300s
  timeout で bash 打ち切り → **環境リセット・作業ディレクトリ
  (kwork/r33) 全消滅**。
- 損失: cat_2_7_19.json (再生成で数値完全一致を確認: 266点・
  316,278 quads)・addable scan 結果 (再実行で再現: 3 witness 極大)・
  T=38 最初の 3 run (再実施)。
- 保護されていたもの: 37点 witness (会話ログに全文あり・再検証で
  PASS)・K1885 + B0 addendum (出版済み・main)。
- **教訓: SA は 1 プロセスずつ timeout 余裕を持って実行する
  (1M ≈ 44s・2M ≈ 80s・4M ≈ 155s・並列実行は CPU 争奪で
  timeout リスクが跳ね上がる)**。並走 round30 の lane事故と
  同じ原因 (長時間コマンドの打ち切り)。

## §4 b=7 列の現況 (本結果後)

m=7 = 23・m=9 = 27・m=10 {28,29}・m=11..13 {cap−1, cap} (SA 陰性)・
m=14 {32,33}・m=15..17 予算等号 34/35/36・m=18 {36,37}・
**m=19 {37,38} (本 round)**。

次の候補: m=20 (cap = min(39, 42) = 39・未着手・SA で T=38/39 を
試す価値あり)・m=19 T=38 の継続 SA (長期レーン向き)。

## §5 運用

- push 前に最新 main 再取得・K1886 空き確認。
- K1883 は h34 レーン用に空けたまま。
- witness 系 artifact は output/worklist/ に配置 (K1876 慣例)。
