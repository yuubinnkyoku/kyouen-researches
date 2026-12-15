---
id: K2426
title: "K2424次課題(b)決着 TSMI-KEYSRC: 候補4特徴目（bk,g,cnt,dp2,delta1,nbd）は全て出版(dm2,d2,wk) keyの関数（per-record機械検証28,682×7・forward violation 0）で全4-comp keyが出版keyと同一partition（groups 563・menu13 490,182・CV13 499,847・m5p_cv 499,111・empty 59全行同一）=key細分化は飽和・delta1≡wk（revviol 0）・g/dp2粗化543（1,018）・nbd 530（1,108）・bk/cnt 523（1,199）・closed残差はallfit 45,917→45,878（回収39）・closedfit 41,900→41,571（回収329）でK2424の4,346回収は規約横断比較と訂正・X3前提「(g,nbd,dp2)はgroup内変動」は偽と訂正（負の結果は構造的必然）・pos_1のOOS価値の源泉はK2425と独立再測定で一致（P1a unique 158全closed・d2≈63.96・wk≈1.35遠距離狭バンド・P1c zero train margin 93/193=48.2%）"
kind: computation
status: computed
topics: [n11, walk-order, coordinator, menu, key-refinement, saturation, lattice, cross-validation, oos, closed-residual, convention, pos1, tie-breaking, measurement, certificates]
aliases: [TSMI-KEYSRC, KEYSRC, KEY-SATURATION, FOURTH-FEATURE, REFINEMENT-LATTICE, POS1-REMEASURE, CONVENTION-NOTE]
relations:
  - {type: extends, target: K2424, note: "次課題(b)決着: key細分化掃引の飽和・X3前提の訂正（(g,nbd,dp2)はkeyの関数）・closed残差4,346回収の規約横断比較note・census・変種定義・全checkを共有（出版kitの逐次再利用鎖）"}
  - {type: extends, target: K2425, note: "P1（pos_1のOOS価値の源泉）の独立再測定（異なる測定設計: per-pair人口・group人口・per-fold train-argmin keyのOOS再構成）・zero train margin人口（m5prefix 93/193=48.2%）がK2425のtie-breaking artifact知見（54〜57%）と独立整合・重複開示"}
  - {type: extends, target: K2419, note: "P1a/P1bのpos_1人口解剖（per-pair unique・in-sample group argmin人口の追加統計・K2419(a)＝K2425決着課題の独立側面）"}
artifacts:
  - {path: research/experiments/n11-tsmi-keysrc-2015z-20261215/scripts/xc_keysrc.py, role: measurement, note: "出版K2424 kit（xc_mskgeo.py・sha256 8036b5b6…）verbatim + part KS（KS0 baseline再構成・KS1 4-comp key掃引7変種・飽和block）+ part P1（P1a per-pair人口・P1b group人口・P1c OOS再構成）・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-keysrc-2015z-20261215/output/xcksrc-log.json, role: log, note: "XCKSRC_OK checks=5,717,489 failures=0・part_o〜part_z（K2424全pin再現）+part_ks/part_p1・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-keysrc-2015z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
date: 2026-12-15
---

# key refinement saturation + pos_1 source remeasure (TSMI-KEYSRC)

K2424 次課題 (b)（key 細分化の系統的掃引）の決着。
出版 K2424 kit（xc_mskgeo.py）を verbatim 再利用し、
part KS（key 掃引・飽和 block）と part P1（pos_1 の
OOS 価値の源泉の人口解剖）を追加する（part O〜Z は
K2424 全 pin を同 run で再現）。本 kit 構築中に並走
レーンが K2425（TSMI-POS1SRC・20:14Z 出版）として
K2419 次課題 (a)（pos_1 の OOS 価値の源泉）を決着し
たため、P1 は独立再測定（per-pair 人口・group 人口・
per-fold train-argmin key の OOS 再構成という異なる
測定設計）として位置づけ、主成果は KS（key 細分化
飽和）に置いた。重複を README・本 item に開示。

## 設計

1. **KS0**: 出版 (dm2,d2) baseline を part T record
   から再構成（menu 491,332・CV 501,304・closed
   allfit 残差 45,917・closedfit 41,900・全て出版値
   pin）。
2. **KS1**: 4-component key (dm2,d2,wk,f)（f ∈ wk,
   bk, g, cnt, dp2, delta1, nbd）全 7 変種の
   menu13・cv13（verbatim position 5-fold CV・
   empty-train first-index 規約）・m5prefix CV・
   empty group 数・closed 残差を 2 規約（allfit＝
   全ペア fit の deployable 規約・closedfit＝closed
   ペアのみ fit の hindsight 上界）で測定。f == wk
   は出版 3-comp key に・f == cnt は d2 の関数に退化
   し両者とも出版表を厳密再現する（degeneracy
   machine pin）。
3. **飽和 block**: 各候補 4 特徴目が出版 (dm2,d2,wk)
   key の関数であることを per-record で機械検証
   （forward violation 0・28,682 × 7）・逆方向
   violations（(dm2,d2,f) group が複数 wk を持つ
   record 数・0 ⟺ 出版 partition と同一）を計数・
   3-comp groups == part U1 表 pin（7 特徴）。
4. **P1**: P1a per-pair unique-argmin 人口（att1
   15,798・tsmxm unique 13,664 出版 pin）・P1b
   in-sample group argmin 人口・P1c per-fold
   train-argmin で pos_1 を pick する key の OOS
   総計再構成（all13・m5prefix 両 CV が出版値
   499,847・499,111 に pin・per-fold は part Z1 と
   一致検証）。

## 主結果

1. **key 細分化は飽和（K2424(b) 決着）**: 候補 4 特徴
   目（bk, g, cnt, dp2, delta1, nbd）はすべて出版
   (dm2,d2,wk) key の関数（forward violation 0・全
   7 特徴・per-record 機械検証 28,682 × 7）。全
   4-comp key が出版 key と同一 partition（groups
   563・menu13 490,182・cv13 499,847・m5p_cv
   499,111・empty 59 は全行で同一）。測定済み
   a-priori 特徴集合の内部では 4 番目の key 特徴は
   存在せず、deployable な key 細分化ルートは
   (dm2,d2,wk) で尽きる。
2. **refinement lattice**: (dm2,d2,delta1) は出版
   key と同一 partition（groups 563・revviol 0）＝
   delta1 ≡ wk。g/dp2 は 543 groups（revviol
   1,018）・nbd 530（1,108）・bk/cnt 523（1,199）
   の真の粗化。wk と delta1 が格子の最大元。
3. **closed 残差の規約整理（K2424 への訂正開示）**:
   allfit（deployable）規約では dd 45,917 → ddw
   45,878（回収 39）・closedfit（hindsight 上界）
   規約では dd 41,900 → ddw 41,571（回収 329）。
   K2424 の「4,346 回収」は allfit dd と closedfit
   ddw の規約横断比較であった（各値自体は Y1/Y4
   の定義どおり正しい）。deployable な closed 残差
   は 45,878 がこの特徴集合内での表設計の到達点。
4. **K2424 X3 前提の訂正**: X3 comment「g, nbd, dp2
   は (dm2,d2,wk) group 内で変動」は偽（key の
   関数）。X3 の負の結果（2D 矩形 rule の全面敗北）
   は測定として有効のまま構造的に必然となった:
   (g,nbd) 平面は出版 key の粗化であり key に勝て
   ない。
5. **P1a（per-pair 人口）**: pos_1 が 13 変種で
   unique argmin なのは 158 ペアのみ（全 closed・
   d2 mean 63.96・wk mean 1.35 = 遠距離狭バンドの
   interleave 優位領域・tsmxm との margin sum 400・
   mode 1）。tsmxm unique 13,664 は d2 48.58・wk
   1.87 に分散。pos_1 in ties 7,642・other unique
   1,976。
6. **P1b/P1c（group・OOS 人口）**: in-sample で
   pos_1 argmin の (dm2,d2,wk) group は 19（1,910
   ペア・d2 mean 17.74・wk 2.72 = 近距離広バンド）
   vs tsmxm 360 groups / 18,816 ペア=K2422 mask 幾
   何・K2425 switch cell 人口と同一の (d2,wk) 平面
   構造。OOS train-argmin で pos_1 を pick する key
   は all13 76 / m5prefix 193 で、その test cost は
   tsmxm fallback 比 −4,362 / −5,843・per-key best
   比 +448 / +1,448・full-census argmin 一致 69/76・
   77/193。zero train margin は all13 14/76・
   m5prefix 93/193（48.2%）= K2425 の tie-breaking
   artifact 知見（zero-margin switch 54〜57%）と
   独立に整合。

## 検証

- K2424 kit 全 pin 同 run 再現（part O〜Z）+ 出版値
  hard pin（dd menu 491,332・dd CV 501,304・ddw
  menu 490,182・ddw CV 499,847・m5p_cv 499,111・
  dd closed 45,917・ddw closedfit 41,571・empty
  59・att1 15,798・tsmxm unique 13,664・Z1
  per-fold）。
- part KS/P1 固有: per-record key 存在 28,682 × 7・
  fold-sum 整合（全 key・全 13 列）・forward 関数性
  28,682 × 7・逆方向 violations 計数・3-comp groups
  == part U1（7 特徴）・cnt degeneracy 9 field・
  closedfit <= allfit・menu 単調・CV >= floor・
  P1c CV 再構成 == 出版値（all13・m5prefix）・P1c
  per-fold == part Z1・pos1 key 単調性（all13 ⊆
  m5prefix）。
- XCKSRC_OK checks=5,717,489 failures=0・3 回
  byte-identical（run log sha256 14f2cf89…・JSON
  sha256 49d3100b…・stderr 空・~34s/run・stdlib のみ・
  float 不使用・決定論的 LCG）。
- 開発中バグ 2 件（checks で即検出・誤 PASS なし）:
  (a) KS closed 残差の初期実装は closedfit picks を
  用い出版 dd 値 45,917（allfit 規約）と衝突→両規約
  を明示的に分離し両出版値に個別 pin。(b) P1b
  argmin hist の part U1 pin は index key と name
  key の比較取り違え→name key 比較へ修正。

## エピステミック状態と次課題

- 全測定は K2370〜K2424 と同一 229 合成 census（固定
  LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
  証明会計。「全候補特徴が出版 key の関数」はこの
  census 内の機械検証された事実（特徴定義は pair 幾
  何の決定論的関数のため構造的と示唆されるが、本
  kit は census 事実のみを主張）。CV は同一 census
  内の位置分割（a-priori 開示）での転移測定であり実
  df-pn 局面への外挿は別課題（mount 必須）。表は
  sound な walk 順序の費用選択で soundness に影響し
  ない。census fit で普遍定数ではない。
- 実装への含意: coordinator の表 key は (dm2,d2,wk)
  で設計完了（census 内の掃引可能な特徴集合では細
  分化も粗化も利得なし）。残る deployable な改良
  ルートは census 外（実 df-pn 局面での再フィット）
  のみ。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消
  費・check.py/build.py 未実行（repo checkout なし・慣
  例開示）・mount は scheduled task のため到達不可。
  K 番号は push 直前スキャンで確認した未使用番号
  （kit docstring の番号は暫定・検証チェーン保持の
  ため run 後不変・K2424/K2425 と同じ先例）。本 kit
  は暫定 K2425 で構築したが、構築中に並走レーンが
  K2425（TSMI-POS1SRC・20:14Z）を出版したため push
  直前再スキャンで K2426 を採番した。P1 は K2425
  AA1〜AA3 と主題が重複するため独立再測定（測定設
  計が異なる: per-pair/group 人口と per-fold
  train-argmin OOS 再構成 vs isolation curve・switch
  anatomy）として開示し、zero-margin 人口の一致
  （48.2% vs 54〜57%）を cross-kit 検証として記録
  する。KS は本 item が独自に決着する。
- 次課題: (a) 実 df-pn 探索局面での (dm2,d2,wk) 表
  の再フィット（mount 必須・K2416(c)/K2417(b)/
  K2418(b)/K2424(a) と統合・census 内の表設計は
  本 item で飽和）。(b) 第 6 変種候補 neg_32 の実装
  評価は K2425 が「頑健に OOS 正・価値は小さい」と
  決着済み——本レーンでの再測定は不要。(c) census
  外の新特徴（実探索由来・pair 幾何外）の設計は
  mount 後の実測データ待ち。
