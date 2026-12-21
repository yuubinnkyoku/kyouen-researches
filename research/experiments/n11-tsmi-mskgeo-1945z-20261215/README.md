# N11 TSMI-MSKGEO kit (long lane 1945z, 2026-12-15)

K2416 次課題 (a)/(d)・K2417 次課題 (c)/(d) の決着キット
（winner-mask 幾何・closed 残差 per-pair 曲線・10-fold
cross-check）。出版 K2417 kit（xc_twocv.py・sha256
bc788d39…）を verbatim 再利用し、part X/Y/Z のみを追加
する（part O〜W は全 pin を同 run で再現）。

## 設計（part X/Y/Z・MSKGEO）

- **X1**: 56 interleave winner mask の per-mask census
  （tt 構成・sign・k-span・8 特徴の厳密有理数平均）。
  part V の mask/k-span/att12i 出版値に pin。
- **X2**: same-sign vs cross-sign（3,538 ペア）の分離
  可能性。8 特徴それぞれの最良単閾値（majority vote・
  tie は same と開示）と最良 2D (d2, wk) 矩形の誤分類
  数。厳密整数演算のみ。
- **X3**: within-key 特徴 (g, nbd, dp2) の per-pair 矩形
  rule（2 閾値 4 象限・fold 別 fit）を per-group 表と
  in-sample/CV で比較（部分表 {tsmxm}/m2/m3/all13・
  verbatim position 5-fold CV）。
- **Y1〜Y4**: closed (dm2,d2) 残差 45,917 の oracle
  pair 順・cell 順集中曲線（part U3 closed-cell 表に
  pin・Y2 top5/top10 は K2414 出版値 pin）、train fold
  fitting による OOS cell targeting、published
  (dm2,d2,wk) key の closed 残差、m2/m3 部分表の
  closed menu/floor/残差。per-pair 処置値は hindsight
  proof-size accounting として開示。
- **Z1/Z2**: 出版 OOS 部分表値の per-fold 分解と
  10-fold（fold = pos % 10）再測定。位置は verbatim
  generator で再列挙・NONE filter 再適用、fold-5 割当
  を part T record と機械検証（28,682 checks）。K2418
  （TSMI-TWOFOLD・並走出版）の K=10 掃引点の独立
  kit からの再導出として位置づける。

## 主結果

1. **first-winner 集中**: neg_1 9,674・pos_1 6,641。
   top mask {pos_1,pos_2} 3,155・{tsmxm,neg_1} 2,682・
   (tsmxm) 単独 2,663 と (pos_1) 単独 2,096 は全 closed
   ・cross-sign 専用 mask {tsmxm,neg_1,pos_1,pos_2}
   1,639。56 mask 全ての tt/k-span/特徴平均を初測定。
2. **cross-sign 分離不能**: baseline 3,538 に対し
   best 1D dp2≥2: 3,230・best 2D (d2≥8, wk≤3):
   3,249・bk/cnt/d2 はゼロ改善。same/cross 事前判定
   は deployable でない。
3. **within-key 矩形 rule は全面敗北**: m2 rule_cv
   513,510 vs menu CV 502,455・all13 512,972 vs
   499,847。per-pair 選択の価値は within-key 特徴に
   はなく key（group 分割）の選択にある。
4. **closed 残差の集中と OOS targeting の失敗**:
   pair 順 90% が 5,257 ペア・cell 順 top200 で
   94.1%。OOS cell targeting は K=5: 203 vs oracle
   7,578・top-200: 13,032 vs 45,515（train-fitted 残差
   46,406）=対象選定は hindsight 専攻。
5. **表側は OOS safe**: wk 3-key 化で closed 残差
   41,571（4,346 回収・選択不要の全 key 適用）・m2 表
   closed 残差 14,766・m3 25,385。
6. **10-fold は K2418 K=10 点と完全一致**: m5prefix
   499,520・all13 499,567・m4 500,394・m2 502,523。
   m5prefix < all13 は 10-fold でも成立・m4 < all13
   は 5-fold のみ（10-fold で逆転）=独立裏付け。
   11 位置が NONE ペア 0（min 0・max 801）。

## 検証層

- K2417 kit 全 pin 同 run 再現 + 出版値 hard pin（W4
  曲線 13 要素・W3 曲線・mask/k-span/att12i・closed-cell
  残差 45,917・Y2 top5/top10 出版値）。
- part X/Y/Z 固有: X1 総数 23,233 = 19,695 + 3,538・
  X2 baseline == n_cross・X3 tsmxm rule == 523,462・
  Y1 単調性・Y3 oracle >= OOS 各 K・Y4 == 45,917・
  Z1 per-fold 総和 == 出版値・m5prefix 全 fold <=
  all13・Z2 fold-5 割当 == part T（28,682 checks）・
  Z2 tsmxm == 523,462。
- XCMSKGEO_OK checks=5,311,704 failures=0・3 回
  byte-identical（run log sha256 eb4f6a55…・JSON
  sha256 65a6fff2…・stderr 空・~32s/run・stdlib のみ・
  float 不使用・決定論的 LCG）。
- 開発中バグ 4 件（checks で即検出・誤 PASS なし・
  item に開示）: (a) part Z fold 割当の census 順違反
  →修正。(b) part Y の変数シャドー→改名。(c) main()
  print のキー不整合→修正。(d) quadrant prefix 計算
  重複→修正。

## エピステミック状態

全測定は K2370〜K2418 と同一 229 合成 census（固定
LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
証明会計。CV は同一 census 内の位置分割（a-priori
開示）での転移測定であり、実 df-pn 局面への外挿は
別課題（mount 必須・K2416(c)/K2417(b)/K2418(b) と
統合）。表・rule・override 曲線は sound な walk 順序の
費用選択で soundness に影響しない。census fit で普遍
定数ではない。**11×11 空盤は UNKNOWN（不変）**・
verdicts 不消費・check.py/build.py 未実行（repo
checkout なし・慣例開示）・mount 不可（scheduled task
実行）。
