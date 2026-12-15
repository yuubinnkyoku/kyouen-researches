# N11 TSMI-KEYSRC kit (long lane 2015z, 2026-12-15)

K2424 次課題 (b)（key 細分化の系統的掃引）の決着キット。
出版 K2424 kit（xc_mskgeo.py・sha256 8036b5b6…）を
verbatim 再利用し、part KS/P1 のみを追加する（part
O〜Z は全 pin を同 run で再現）。

## 設計（part KS/P1・KEYSRC）

- **KS0**: 出版 (dm2,d2) baseline を part T record から
  再構成（menu 491,332 / CV 501,304 / allfit closed
  残差 45,917・全て pin）。
- **KS1**: 4-component key (dm2,d2,wk,f)（f ∈ wk, bk,
  g, cnt, dp2, delta1, nbd）の全 13 変種・m5prefix
  menu・verbatim position 5-fold CV（empty-train
  first-index 規約）・empty group 数・closed 残差を
  2 規約（allfit＝全ペア fit の deployable 規約・
  closedfit＝closed ペアのみ fit の hindsight 上界）で
  測定。f == wk は出版 3-component key に・f == cnt は
  d2 の関数に退化し両者とも出版表を厳密再現する
  （degeneracy machine pin）。
- **飽和 block**: 候補 4 特徴目がすべて出版
  (dm2,d2,wk) key の関数であることを per-record で
  機械検証（forward-map 整合・28,682 checks × 7）・
  逆方向 violations（(dm2,d2,f) group が複数 wk を
  持つ数・0 ⟺ 出版 partition と同一）を計数・
  3-component group 数を part U1 表に pin。
- **P1**: pos_1（tsmixc_pos_1・c13 index 7）の OOS
  価値の源泉。P1a per-pair unique-argmin 人口（att1
  15,798 / tsmxm 13,664 pin）・P1b in-sample group
  argmin 人口・P1c per-fold train-argmin で pos_1 を
  pick する key（all13・m5prefix 両 CV で CV 総計を
  再構成し出版値 499,847 / 499,111 に pin）。K2425
  （TSMI-POS1SRC・並走出版）との重複は独立再測定
  として開示。

## 主結果

1. **key 細分化は飽和（K2424(b) 決着）**: 候補 4 特徴
   目（bk, g, cnt, dp2, delta1, nbd）はすべて出版
   (dm2,d2,wk) key の関数（forward violation 0・全
   7 特徴・per-record 機械検証）。全 4-component key
   が出版 key と同一 partition（groups 563・menu
   490,182・CV 499,847・m5prefix CV 499,111・empty 59
   は全行で同一）。測定済み a-priori 特徴集合の内部
   では 4 番目の key 特徴は存在せず、deployable な
   key 細分化ルートは (dm2,d2,wk) で尽きる。
2. ** refinement lattice**: (dm2,d2,delta1) は出版
   key と同一 partition（563・逆方向 violations 0）。
   g/dp2 543（revviol 1,018）・nbd 530（1,108）・
   bk/cnt 523（1,199）は真の粗化。wk と delta1 が
   格子の最大元。
3. **closed 残差の規約整理（K2424 への訂正開示）**:
   allfit（deployable）規約では dd 45,917 → ddw
   45,878（回収 39）・closedfit（hindsight 上界）規約
   では dd 41,900 → ddw 41,571（回収 329）。出版
   「4,346 回収」は allfit dd と closedfit ddw の
   規約横断比較であった（各値自体は Y1/Y4 の定義
   どおり正しい）。deployable な closed 残差は
   45,878 がこの特徴集合内での表設計の到達点。
4. **K2424 X3 前提の訂正**: X3 comment「g, nbd, dp2 は
   (dm2,d2,wk) group 内で変動」は偽（key の関数）。
   X3 の負の結果（2D 矩形 rule の全面敗北）は測定
   として有効なまま構造的に必然となった：(g,nbd)
   平面は出版 key の粗化であり key に勝てない。
5. **P1a（per-pair 人口）**: pos_1 が 13 変種で unique
   argmin なのは 158 ペアのみ（全 closed・d2 mean
   63.96・wk mean 1.35 = 遠距離狭バンドで
   interleave 優位領域・tsmxm との margin sum 400・
   mode 1）。tsmxm unique 13,664 は d2 48.58・wk
   1.87 に分散。
6. **P1b/P1c（group・OOS 人口）**: in-sample で
   pos_1 argmin の (dm2,d2,wk) group は 19（1,910
   ペア・d2 mean 17.74・wk 2.72 = 近距離広バンド）。
   OOS train-argmin で pos_1 を pick する key は
   all13 76 / m5prefix 193 で、その test cost は
   tsmxm fallback 比 −4,362 / −5,843・per-key best
   比 +448 / +1,448・full-census argmin 一致 69/76・
   77/193。zero train margin は m5prefix で 93/193
   （48.2%）= K2425 の tie-breaking artifact 知見
   （54〜57%・switch cell 人口）と独立に整合。

## 検証層

- K2424 kit 全 pin 同 run 再現（part O〜Z）+ 出版値
  hard pin（dd menu 491,332 / dd CV 501,304 / ddw
  menu 490,182 / ddw CV 499,847 / m5prefix CV
  499,111 / dd closed 45,917 / ddw closedfit 41,571
  / empty 59 / att1 15,798 / tsmxm unique 13,664 /
  Z1 per-fold）。
- part KS/P1 固有: per-record key 存在 28,682 × 7・
  fold-sum 整合（全 key・全 13 列）・forward 関数性
  28,682 × 7・逆方向 violations 計数・3-comp groups
  == part U1（7 特徴）・cnt degeneracy 9 field・
  closedfit <= allfit・menu 単調・CV >= floor・
  P1c CV 再構成 == 出版値（all13・m5prefix）・
  P1c per-fold == part Z1・pos1 key 単調性（all13
  ⊆ m5prefix）。
- XCKSRC_OK checks=5,717,489 failures=0・3 回
  byte-identical（run log sha256 14f2cf89…・JSON
  sha256 49d3100b…・stderr 空・~34s/run・stdlib のみ・
  float 不使用・決定論的 LCG）。
- 開発中バグ 2 件（checks で即検出・誤 PASS なし）:
  (a) KS closed 残差の初期実装は closedfit picks を
  用い出版 dd 値 45,917（allfit 規約）と衝突→両規約
  を明示的に分離し両出版値に個別 pin。(b) P1b argmin
  hist の part U1 pin は index key と name key の
  比較取り違え→name key 比較へ修正。

## エピステミック状態

全測定は K2370〜K2424 と同一 229 合成 census（固定
LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
証明会計。「全候補特徴が出版 key の関数」はこの
census 内の機械検証された事実（特徴定義は pair 幾何
の決定論的関数のため構造的と示唆されるが、本 kit は
census 事実のみを主張）。CV は同一 census 内の位置分
割（a-priori 開示）での転移測定であり実 df-pn 局面へ
の外挿は別課題（mount 必須）。表は sound な walk 順序
の費用選択で soundness に影響しない。**11×11 空盤は
UNKNOWN（不変）**・verdicts 不消費・check.py/build.py
未実行（repo checkout なし・慣例開示）・mount 不可
（scheduled task 実行）。
