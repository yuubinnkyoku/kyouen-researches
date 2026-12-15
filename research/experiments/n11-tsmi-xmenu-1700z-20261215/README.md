# N11 TSMI-XMENU kit (K2410, long lane 1700z, 2026-12-15)

K2409 次課題 (a) の決着キット（xcert 13 変種の menu /
floor / CV 組み込み）。出版 K2409 kit（tsmixc.py・
sha256 c96fc533…）を verbatim 再利用し、part R のみを
追加する（part O/P/Q は全 pin を同 run で再現・part Q
の出版 13 total は新たに hard pin）。

## 設計（part R・xcert 47 ベクトル）

13 xcert 変種（tsmixc_neg/pos_k・tsmxm_merged）を 34
変種 census ベクトルへ追加（47 変種）。family:

- xc13: 13 xcert 変種
- xci12: 12 interleave-xcert 変種（tsmxm なし）
- xcore3: tsmixc_neg_1・tsmixc_pos_1・tsmxm_merged
  （出版 core4 の xcert 版。merged/tsm_merged は
  tsmxm_merged が per-pair 優越するため除外）
- sound43: 出版 sound30 + xc13
- all47: 全 34 + xc13

5 つの a-priori グループ化キー（dm2・dm2_bucket・g・
wk・g_wk）で per-group hindsight-best 単一変種メニュー・
per-pair floor・first-winner argmin（xc13/sound43）・
位置 5-fold CV（part P と同一の開示済み決定論的 fold
規約: fold = position_index % 5）を測定する。

## 主結果

1. **xc13 floor 440,234** = per-pair min over 13 xcert
   変種 = 新最良単一 tsmxm_merged 523,462 比
   **−83,228（−15.9%）**（walk 順序適応の残る理論上限の
   定量化）。sound43 floor 440,029 = 同 run の sound30
   floor 810,646 比 **−370,617（−45.7%）**・all47 floor
   405,205 = all34 floor 775,714 比 −370,509。
2. **xc13 メニューは全 5 キーで単一を下回る**: dm2
   510,695（−12,767）・dm2_bucket 503,499（−19,963）・
   g 515,942（−7,520）・wk 511,420（−12,042）・g_wk
   508,060（−15,402）。floor 83,228 のうち 9.0〜24.0%
   を per-group 表で回収。
3. **CV: xcert メニューは粗キー含む全キーで OOS 有効**
   （K2408 の tsmi 粗キー選択楽観の逆転）: xc13
   cv_menu は dm2 510,805（inflation +110・OOS 利得
   +12,657）・dm2_bucket 505,621（+2,122・+17,841）・
   g 516,253（+311・+7,209）・wk 511,435（+15・
   +12,027）・g_wk 508,828（+768・+14,634）。全キーで
   cv_single 523,462 を下回る。**xci12（tsmxm なし）は
   全キーで選択楽観**（OOS 利得 −30〜−804）で、メニュー
   を安定化させるのは tsmxm_merged の支配的勝率である
   ことを単離。
4. **xcore3（3 変種）が xc13 メニューのほぼ全価値を回収**:
   in-sample で xc13 比 +0（dm2）〜+699（g_wk）・
   CV でも dm2 510,780（OOS 利得 +12,682 は xc13 を
   上回る）・dm2_bucket 505,611（+17,851）・g 516,143
   （+7,319）・wk 511,536（+11,926）・g_wk 509,340
   （+14,122）。**coordinator の deployable 表は
   xcore3 per-group メニュー（全キー）に更新される**
   （K2408 の「粗キーは単一 tsmi_pos_1」指針の xcert
   版更新: 粗キーでも per-group が OOS 有効）。
5. argmin13（first-winner）: tsmxm_merged 13,664
   （47.6%）・tsmixc_neg_1 7,006・tsmixc_pos_1 2,300・
   以下 k=1,2,4 が残りを分け合う。merged tt 別
   exhausted 739: tsmxm 152・tsmixc_neg_1 556・
   tsmixc_pos_1 23・他 8。

## 検証層

- K2409 kit の全 pin を同 run で再現（part O/P 完全
  一致 + part Q: 出版 13 total を hard pin・dominance・
  closed 一致・発火⟹非閉鎖・term 総和 28,682）。
- part R 固有: 47 ベクトルの per-variant group sum が
  part O/Q totals と厳密一致（47 変種×5 キー）・fold
  sum 整合（47×5）・fold-group sum 整合（25）・
  argmin 総和 == 28,682（argmin13/43・tt 別 6 本）・
  menu <= family 最良単一（25 設定）・menu(sound43)
  <= menu(sound30)・menu(all47) <= menu(all34)（同
  run・5 キー）・floor(sound43) <= floor(sound30)・
  floor(xc13) <= tsmxm 総計・cv_menu >= cv_oracle_menu・
  cv_single >= cv_oracle_single（25 設定）。
- XCMENU_OK checks=5,273,654 failures=0・3 回
  byte-identical（run log sha256 fc99746b…・JSON
  sha256 a7b2831a…・stderr 空・~27s/run・stdlib のみ・
  float 不使用）。

## エピステミック状態

全測定は K2370〜K2409 と同一 229 合成 census（固定
LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
証明会計。メニューは in-sample per-group 選択
（first-winner 規約・開示）だが、CV により xcert 族
（xc13/xcore3）は全キーで OOS 妥当・xci12 は選択楽観
と分類済み（実 df-pn 局面への外挿は別課題）。
**11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
check.py/build.py 未実行（repo checkout なし・慣例
開示）・mount 不可（scheduled task 実行）。
