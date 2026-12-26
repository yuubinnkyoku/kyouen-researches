# 2026-12-26 高速レーン: y=25 パラメトリック閉形式fit (K3488)

## 背景

前コミット 719bd19 で y=24 fit (K3487) を出版済み。y=24 は偶数y系ボディの Y=24 転写で
全電池 bad 0 だった。今回その直後の時間帯で、族の交代則 (奇数y → 奇数y系ボディ) に従い
y=25 を published cand23 (Y=23) の Y=25 転写で直接検証した。

## 実行 (lightweight・TSサンドボックス)

1. box1 (z=0..14, x=25..40, R≤x+z+50): engine vs cand25 21,720点・identity (mex(opts25))
   21,720点・tail 6,000点、すべて bad 0。opts25 の B子 = cand24 (y=24 fit) で、
   x=25 の A子も cand24(z,25,R-1) に合流。
2. box2 (z=15..30, x=25..46, R≤x+z+40): 34,848点 bad 0。
3. box3 (z=50..61, x=25..35, R≤x+z+30): 1ブロックで実行しようとしてタイムアウト。
   原因を調査したところ、merge検査の single_token(x+25,z,R) が a≤60 に達するのに
   エンジンメモ AS=47 では足りず、範囲外読みでメモ化が無効化され指数爆発していた。
   AS=61 に修正し z=50..55 (7,491点・merge 1,665) と z=56..61 (7,887点・merge 6,057) に
   分割して再実行、bad 0。このメモ sizing バグは cand25.js には修正済みで反映。
4. far LCG (seed 20261234, 10,000点・4モード・R>150 skip 240): 9,760点 bad 0・tail 4,613点 bad 0。

合計: engine vs cand25 81,706点・恒等式 21,720点・merge 7,722点・tail 10,613点、すべて bad 0。

## 出版

- K3488 (observed, proposition)。K3487 を雛形に、探索的発見・事前宣言なし・
  基底点探査なし (族交代則による直接転写) を正直記録。
- relations: depends_on K0832 (merge single_token) / extends K1258 (seed・奇数y系ボディ) /
  extends K3487 (B子・x=25 A子合流・fit-on-fit依存レベル2)。
- 実験dir: research/experiments/vertical-fiber-two-token-y25-parametric-fit-20261226/
  (cand25.js・report.md・output/audit.json)。

## 気づき

- pin mod-4 交代が y=25 でも継続 (d≡1 z奇 / d≡3 z偶)。周期4の列が y=21..25 で途切れず、
  一般y予想 (偶奇ボディ交代 + Y パラメトリック転写) の補強証拠がさらに増えた。
- fit鎖が2段階に伸びた (y=25 の B子が y=24 fit に依存)。y=26 以降も鎖は1段ずつ伸びる。
- merge検査のメモ sizing 教訓: single_token(x+y,z,R) は a=x+y まで必要。AS は x_max+y+1 を
  見積もること (本バグは範囲外読みが undefined を返しメモ化を黙って無効化する形で現れた)。

## 次回候補

1. y=26 fit (偶数y系ボディ Y=26、A/B子は cand25 に合流)。
2. ネイティブ環境復旧時: y=23 全称のネイティブ14チェック電池 (単一オーナー宣言済み) が最優先。
   その後 y=24/y=25 fit のネイティブ再実行・機械翻訳 byte 同一検証。
