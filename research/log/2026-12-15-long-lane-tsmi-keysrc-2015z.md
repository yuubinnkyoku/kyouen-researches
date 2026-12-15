# 2026-12-15 long-lane: TSMI-KEYSRC (2015z)

## 経緯

前回セッション（K2424 TSMI-MSKGEO・20:06Z 出版）の
残課題は (a) 実 df-pn 局面での表再フィット（mount 必須
・不可）と (b) key 細分化の系統的掃引、および K2419
次課題 (a)（pos_1 の OOS 価値の源泉）であったため、
(b) と (a) の census 内側面を 1 本の kit で決着する
方針で TSMI-KEYSRC（xc_keysrc.py）を構築した。出版
K2424 kit（xc_mskgeo.py・sha256 8036b5b6…）verbatim +
part KS（key 掃引・飽和 block）+ part P1（pos_1 人口
解剖・OOS 再構成）。作業中に並走レーンが 20:14Z に
K2425（TSMI-POS1SRC）として K2419(a) を出版したため、
P1 は独立再測定（per-pair 人口・group 人口・per-fold
train-argmin key の OOS 再構成という異なる設計）とし
て位置づけ、主成果を KS（飽和）に切り替え、番号は
暫定 K2425 → push 直前スキャンで K2426 へ再採番した
（docstring の暫定番号は検証チェーン保持のため不変・
K2424/K2425 と同じ先例）。

## 本回の成果（K2426）

1. **key 細分化は飽和（K2424 次課題 (b) 決着）**: 候
   補 4 特徴目（bk, g, cnt, dp2, delta1, nbd）はすべ
   て出版 (dm2,d2,wk) key の関数（forward violation
   0・per-record 機械検証 28,682 × 7）。全 4-comp
   key が出版 key と同一 partition（groups 563・
   menu13 490,182・cv13 499,847・m5p_cv 499,111・
   empty 59 全行同一）。測定済み a-priori 特徴集合
   内で deployable な key 細分化ルートは
   (dm2,d2,wk) で尽きる。
2. **refinement lattice**: delta1 ≡ wk（同一
   partition・revviol 0）。g/dp2 543（1,018）・nbd
   530（1,108）・bk/cnt 523（1,199）は真の粗化。
   格子の最大元は wk と delta1。
3. **closed 残差の規約整理（K2424 訂正開示）**:
   allfit（deployable）規約 dd 45,917 → ddw 45,878
   （回収 39）・closedfit（hindsight）規約 41,900 →
   41,571（回収 329）。K2424 の「4,346 回収」は規約
   横断比較（各値自体は定義どおり正しい）。
4. **K2424 X3 前提の訂正**: 「(g,nbd,dp2) は group 内
   で変動」は偽（key の関数）。X3 の負の結果は測定
   として有効のまま構造的必然。
5. **P1: pos_1 の OOS 価値の源泉（K2425 と独立再測定
   で一致）**: per-pair unique は 158 のみ（全
   closed・d2≈63.96・wk≈1.35 の遠距離狭バンド・
   margin sum 400）・in-sample group は 19（1,910
   ペア・d2≈17.74・wk≈2.72 の近距離広バンド=K2422/
   K2425 の (d2,wk) 平面構造と同一）・per-fold
   train-argmin pos_1 key は all13 76 / m5prefix 193
   で zero train margin 93/193（48.2%）= K2425 の
   tie-breaking artifact 知見（54〜57%）と独立整合。
   test cost は tsmxm fallback 比 −4,362 / −5,843。

## 検証

- XCKSRC_OK checks=5,717,489 failures=0・3 回
  byte-identical（run log sha256 14f2cf89…・JSON
  sha256 49d3100b…・stderr 空・~34s/run）。
- K2424 kit 全 pin 同 run 再現 + 出版値 hard pin
  （dd/ddw menu・CV・closed・empty・att1・tsmxm
  unique・Z1 per-fold）+ KS/P1 固有 check（per-record
  key 存在・forward 関数性 28,682×7・fold-sum 整合・
  P1c CV 再構成 == 出版値・P1c per-fold == part Z1）。
- 開発中バグ 2 件（checks で即検出・誤 PASS なし）:
  KS closed 残差の closedfit/allfit 規約混同→両規約
  分離・P1b hist の index/name key 取り違え→修正。

## 開示

全測定は K2370〜K2424 と同一 229 合成 census の証明
会計。「候補特徴が key の関数」は census 内の機械検
証事実（構造的と示唆されるが census 事実のみ主張）。
CV は同一 census 内の位置分割での転移測定で実 df-pn
局面への外挿は別課題。census fit で普遍定数ではな
い。表は sound な walk 順序の費用選択で soundness
に影響しない。**11×11 空盤は UNKNOWN（不変）**・
verdicts 不消費・check.py/build.py 未実行（repo
checkout なし・慣例開示）・mount 不可（scheduled
task 実行）。P1 は K2425 と主題重複のため独立再測定
として開示（zero-margin 人口 48.2% vs 54〜57% の
cross-kit 整合を記録）。
