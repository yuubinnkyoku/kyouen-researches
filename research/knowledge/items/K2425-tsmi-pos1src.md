---
id: K2425
title: "TSMI-POS1SRC — pos_1 の OOS 価値の源泉（K2419 次課題 (a)＝K2422 次課題 (a) 決着）: 浮上の過半は c13 index 順の tie-breaking artifact・単独 OOS 価値は fold 分割依存・頑健に OOS 正な第 6 変種は neg_32 のみ"
kind: computation
status: computed
relations:
  - {type: extends, target: K2419, note: "次課題(a)決着: pos_1がtrain-argminに浮上するkeyの特徴・OOS価値の源泉"}
  - {type: extends, target: K2422, note: "次課題(a)決着: K2419(a)と同課題"}
  - {type: extends, target: K2418, note: "AA1のSUB5/size-6/size-7はK2418 X2曲線（K=3/5/7/10掃引）にpin・K2419 Y2のflow観測の機序分離"}
  - {type: extends, target: K2424, note: "census・変種定義・全checkを共有（出版kitの逐次再利用鎖）・key細分化次課題(b)と補完"}
artifacts:
  - research/experiments/n11-tsmi-pos1src-2002z-20261215/
date: 2026-12-15
---

# K2425 TSMI-POS1SRC

K2419 次課題 (a)「pos_1 の OOS 価値の源泉——pos_1 が
train-argmin に浮上する key の特徴（census 内）」を決着
する。出版 K2422 kit（xc_maskg.py・sha256 88f3384c…）を
verbatim 再利用し part AA のみ追加（part O〜Z の全 pin
を同 run で再現）。

## 測定

- **AA1 isolation curves**: 出版 (dm2,d2,wk) key・
  fold = pos_idx % K（K ∈ {3,5,7,10}・a-priori 開示）で、
  出版 size-5 prefix SUB5 = {tsmxm, pos_2, pos_4, neg_1,
  neg_16} に単独追加する第 6 変種の OOS 総計（+pos_1・
  +pos_8・+pos_32 = 出版 size-6・+neg_32・+pos_1+pos_8・
  出版 size-7）。SUB5/size-6/size-7 は K2418 X2 曲線に
  pin。
- **AA2 switch anatomy**: train-argmin pick が pos_1 へ
  switch する cell の解剖（train margin・test delta・
  displaced pick・zero/strict margin 別符号分割・top
  cells）。flow は AA1 曲線差に pin。pos_8・pos_32・
  neg_32 も同様に計数。
- **AA3 population contrast**: switch/stay cell のペア
  人口対照（6 特徴の厳密有理数平均・merged-tt）。

## 主結果

1. **pos_1 の単独 OOS 価値は頑健でない**: SUB5+pos_1
   の OOS delta は K=3: −85・K=5: −440・K=7: +200・
   K=10: +76 と分割依存。K2419 Y2 の「新規 pick は
   pos_1 に集中（K=7 で 41/78）」は train-argmin 現象
   であり、OOS 価値の指標ではない。pos_1+pos_8 の組
   合せも頑健でない（−446/−670/+130/−146）。
2. **浮上の過半（54〜57%）は tie-breaking artifact**:
   pos_1 への switch は 81〜240 cell（全 cell の
   5.4〜6.3%）で、zero train margin（c13 index 6 が
   pos_2=7・pos_4=8 より小さく同点で勝つ）が 45/81・
   75/131・96/171・130/240。zero-margin switch の OOS
   寄与はほぼ 0（−6/−112/−9/−138）。displaced pick は
   pos_2 が 63〜73%。
3. **strict-margin switch の転移も分割依存**: −79
   （K=3）・−328（K=5）・+209（K=7）・+214（K=10）。
   K=7/10 では gain/loss 41/16・56/26 だが K=3/5 で
   逆転。
4. **頑健に OOS 正な第 6 変種は neg_32 のみ**: +19/
   +135/+42/+96（全 K 正）。switch は 5〜11 cell のみ
   で全て strict margin（zero margin 0——index 5 は
   neg_16=4 より大きく同点では勝てない構造的対照）・
   主に neg_16 を置換。K2419 の「実装は pos_1→pos_8
   の順」勧告は OOS 側からは支持されず、第 6 候補と
   しては neg_32 が唯一の頑健候補（価値は小さい）。
5. **switch cell の人口は近距離・高 gcd・広バンド**:
   約 1,011〜1,119 ペア（3.5〜3.9%）で dm2 ≈ 34.6〜
   40.1（stay 54.3〜54.5）・d2 ≈ 33.9〜38.2（stay
   41.0〜41.2）・g ≈ 1.75〜1.85（stay 1.33）・wk ≈
   2.49〜2.62（stay 2.36〜2.37）・closed 83〜87%。
   K2422 の mask 幾何（cross-sign = 近距離広バンド）
   と同一の (d2, wk) 平面構造。top switch cell は少数
   の反復 key（[22,50]wk2・[34,82]wk1・[46,82]wk1・
   [46,20]wk3）に集中。

## 検証

- XCPOS1_OK checks=5,283,328 failures=0・3 回
  byte-identical（run log sha256 6cbea6b2…・JSON
  sha256 ade7bdca…・stderr 空・~32s/run・stdlib のみ・
  float 不使用・決定論的 LCG）。
- K2422 kit 全 pin 同 run 再現 + part AA 固有 pin:
  SUB5 == X2 curve[4]・size-6/size-7 == curve[5]/
  curve[6]（全 K）・flow == AA1 曲線差（4 変種 × 全
  K）・margin split flow/count・displaced hist 総和・
  population n 総和 == 28,682・delta 符号分割。
- 開発中バグ 1 件（checks で即検出・誤 PASS なし）:
  c13 index 11 を neg_32 と誤記（正しく pos_32・
  neg_32 は index 5）→ AA name pin が即検出し修正。

## エピステミック状態

229 合成 census（固定 LCG・568,836 ペア・126,518 未解
決・NONE 28,682）の証明会計。CV は同一 census 内の位置
分割での転移測定で実 df-pn 局面への外挿は別課題。表は
sound な walk 順序の費用選択で soundness に影響しない。
**11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
check.py/build.py 未実行（repo checkout なし・慣例開示）・
mount 不可（scheduled task 実行）。

- 番号は暫定 K2423 で構築したが、push 直前スキャンで
  K2423（D4D-ODD-SYM・20:02Z）・K2424（TSMI-MSKGEO・
  20:06Z）が並走レーンに取得されていたため K2425 へ
  再採番した（K2412/K2416/K2422 と同じ手順・kit
  docstring の暫定番号は検証チェーン保持のため不変）。

## 次課題

- (a) 実 df-pn 局面での 5 変種 prefix 表再フィット
  （K2416(c)/K2417(b)/K2418(b)/K2422(b)/K2424(a) と統
  合・mount 必須）。
- (b) key 細分化の系統的掃引（K2424(b) と同課題:
  (dm2,d2,wk) に第 4 特徴を加えた key の OOS 測定）。
- (c) neg_32 の価値の源泉の深掘り（5〜11 cell の反復
  構造・switch cell と AA3 人口の関係・census 内）。
