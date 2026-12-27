# 2026-12-26 高速レーン: y=26 パラメトリック閉形式fit (K3489)

## 背景

前コミット 98f1d42 で y=25 fit (K3488) を出版済み。今回その直後の時間帯で、族の交代則
(偶数y → 偶数y系ボディ) に従い y=26 を偶数y系ボディ (cand22系統) の Y=26 転写で検証した。
y=24, 25, 26 の3連続 beyond-frontier fit になり、一般y予想の補強証拠が揃った。

## 実行 (lightweight・TSサンドボックス)

1. box1 (z=0..14, x=26..40, R≤x+z+50): engine vs cand26 20,475点・identity (mex(opts26))
   20,475点・tail 5,400点、すべて bad 0。opts26 の B子 = cand25 (y=25 fit) で、
   x=26 の A子も cand25(z,26,R-1) に合流 (sort(25,26)=(26,25))。fit鎖レベル3。
2. box2 (z=15..30, x=26..46, R≤x+z+40): 33,432点 bad 0。
3. box3 (z=51..62, x=26..35, R≤x+z+30): z=51..56 (6,900点・merge 1,130) と
   z=57..62 (7,260点・merge 5,415) に分割実行、bad 0。merge single_token は a≤61 → AS=62。
4. far LCG (seed 20261235): 最初タイムアウト連発。原因調査の結果、x=26+nxt(27) が
   x=52 に達するのにメモ AS=52 では a=52 が範囲外読み (undefined) となり、メモ化が
   黙って無効化されて指数爆発していた。AS=53 で解消し、i=0..4999 (4,872点) と
   i=5000..9999 (4,873点) の2分割で実行、bad 0 (skip 255・tail 4,090点 bad 0)。

合計: engine vs cand26 77,812点・恒等式 20,475点・merge 6,545点・tail 9,490点、すべて bad 0。

## 出版

- K3489 (observed, proposition)。K3488 を雛形に、探索的発見・事前宣言なし・
  基底点探査なし (族交代則による直接転写) を正直記録。
- relations: depends_on K0832 (merge single_token) / extends K1257 (seed・偶数y系ボディ) /
  extends K3488 (B子・x=26 A子合流・fit-on-fit依存レベル3)。
- 実験dir: research/experiments/vertical-fiber-two-token-y26-parametric-fit-20261226/
  (cand26.js・report.md・output/audit.json)。

## 気づき

- pin mod-4 交代が y=26 でも継続 (d≡2 z奇 / d≡0 z偶)。周期4列が y=21..26 で途切れず。
- fit鎖が3段階に (y=26 → cand25 → cand24 → published cand23)。
- メモ sizing 教訓が2件目: y=25 box3 (merge single_token の a=x+Y) と y=26 far LCG
  (x範囲の最大値) の2通りで発生。規則として「AS はクエリされうる最大 a (merge・far含む)
  より大きく」を audit.json と cand26.js ヘッダに記録した。範囲外読みは例外ではなく
  undefined を返してメモ化を黙って無効化するため、タイムアウトという形でしか現れない。

## 次回候補

1. y=27 fit (奇数y系ボディ Y=27、A/B子は cand26 に合流)。
2. ネイティブ環境復旧時: y=23 全称のネイティブ14チェック電池 (単一オーナー宣言済み) が最優先。
   その後 y=24/25/26 fit のネイティブ再実行・機械翻訳 byte 同一検証。
3. 一般y予想の定式化 (偶奇ボディ交代 + Y パラメトリック転写 + pin周期4 + fit鎖) を
   独立した K item として書き出す候補。
