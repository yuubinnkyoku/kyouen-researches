# n11-tsmi-pos1src-2002z-20261215

TSMI-POS1SRC: pos_1 の OOS 価値の源泉（K2419 次課題
(a)＝K2422 次課題 (a) 決着）。

出版 K2422 kit（xc_maskg.py・sha256 88f3384c…）を
verbatim 再利用（parts O〜Z の全出版 pin を同 run で再現）
し、part AA のみ追加。決定論的 LCG・stdlib のみ・float
不使用・~32s/run。

## 測定設計（part AA）

- **AA1 isolation curves**: 出版 (dm2,d2,wk) key・
  fold = pos_idx % K（K ∈ {3,5,7,10}・a-priori 開示）の
  OOS 枠組みで、出版 size-5 prefix SUB5 = {tsmxm, pos_2,
  pos_4, neg_1, neg_16} に単独追加する第 6 変種の OOS 総
  計: +pos_1・+pos_8・+pos_32（出版 size-6 prefix・X2 曲線
  curve[5] に pin）・+neg_32・+pos_1+pos_8・出版 size-7
  prefix（curve[6] に pin）。SUB5 は curve[4] に pin。
- **AA2 switch anatomy**: train-argmin pick が pos_1 へ
  switch する cell（p6 == pos_1）の解剖: cell 数・train
  margin（zero margin = c13 index 順による同点勝ち）・
  test delta・displaced pick ヒストグラム・test delta の
  zero/strict margin 別符号分割・top cells。flow は
  AA1 曲線差に pin。pos_8・pos_32・neg_32 も同様に計数
  （neg_32 は zero margin 数と displaced hist 付き）。
- **AA3 population contrast**: switch cell と stay cell
  のペア人口対照: 6 特徴（dm2, d2, g, wk, bk, nbd）の
  厳密有理数平均・merged-tt ヒストグラム。

## 主結果

1. **pos_1 の単独 OOS 価値は頑健でない**: SUB5+pos_1
   の OOS delta は K=3: −85・K=5: −440・K=7: +200・
   K=10: +76 と分割依存（K2419 Y2 の「新規 pick は
   pos_1 に集中」は train-argmin 現象であり OOS 価値
   と一致しない）。pos_1+pos_8 の組合せも同様（−446/
   −670/+130/−146）。
2. **浮上の過半は tie-breaking artifact**: pos_1 への
   switch は 81〜240 cell（全 cell の 5.4〜6.3%）で、
   うち zero train margin（index 6 < 7, 8 で pos_2/
   pos_4 に同点勝ち）が 45/81・75/131・96/171・
   130/240 = 54〜57%。zero-margin switch の OOS 寄与は
   ほぼ 0（−6/−112/−9/−138）。displaced pick は
   pos_2 が 63〜73% を占める。
3. **strict-margin switch の OOS 転移も分割依存**:
   −79（K=3）・−328（K=5）・+209（K=7）・+214（K=10）。
   K=7/10 では gain/loss 比 41/16・56/26 と良好だが
   K=3/5 では逆転する。
4. **頑健に OOS 正な第 6 変種は neg_32 のみ**: +19
   （K=3）・+135（K=5）・+42（K=7）・+96（K=10）と全
   K で正。switch は 5〜11 cell のみで全て strict
   margin（zero margin 0・index 5 は neg_16 の 4 より
   大きく同点では勝てない構造的対照）で、主に neg_16
   を置換する。価値は小さいが唯一の頑健候補。
5. **switch cell の人口は近距離・高 gcd・広バンド**:
   約 1,011〜1,119 ペア（3.5〜3.9%）で、dm2 ≈ 34.6〜
   40.1（stay 54.3〜54.5）・d2 ≈ 33.9〜38.2（stay
   41.0〜41.2）・g ≈ 1.75〜1.85（stay 1.33）・wk ≈
   2.49〜2.62（stay 2.36〜2.37）・closed 83〜87%。
   K2422 の mask 幾何（cross-sign = 近距離広バンド）と
   同一の (d2, wk) 平面構造。top switch cell は少数
   の反復 key（[22,50]wk2・[34,82]wk1・[46,82]wk1・
   [46,20]wk3）に集中。

## 検証

- XCPOS1_OK checks=5,283,328 failures=0・3 回
  byte-identical（run log sha256 6cbea6b2…・JSON
  sha256 ade7bdca…・stderr 空・~32s/run）。
- K2422 kit 全 pin 同 run 再現（part O〜Z）+ part AA
  固有 pin: SUB5 == X2 curve[4]・出版 size-6/size-7
  == curve[5]/curve[6]（全 K）・flow（switch cell の
  test delta 総和）== AA1 曲線差（pos_1/pos_8/pos_32/
  neg_32 の全 K）・margin split flow/count・displaced
  hist 総和 == switch 数・population n 総和 == 28,682
  （全 K）・delta 符号分割総和 == switch 数。
- 開発中バグ 1 件（checks で即検出・誤 PASS なし）:
  c13 index 11 を neg_32 と誤記（正しく pos_32・neg_32
  は index 5）→ AA name pin が即検出し修正。

## エピステミック状態

229 合成 census（固定 LCG・568,836 ペア・126,518 未解
決・NONE 28,682）の証明会計。CV は同一 census 内の位置
分割での転移測定で実 df-pn 局面への外挿は別課題。表は
sound な walk 順序の費用選択で soundness に影響しない。
**11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
check.py/build.py 未実行（repo checkout なし・慣例開示）・
mount 不可（scheduled task 実行）。
