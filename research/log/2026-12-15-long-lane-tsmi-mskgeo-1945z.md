# 2026-12-15 long-lane: TSMI-MSKGEO (1945z)

## 経緯

前回セッションで K2417（TSMI-TWOCV）出版済みの状態か
ら、残課題 (a) mask 幾何・(c) closed 残差 per-pair 試行
・(d) fold 安定性を 1 本の kit で決着する方針で
TSMI-MSKGEO（xc_mskgeo.py）を構築した。出版 K2417 kit
（xc_twocv.py・sha256 bc788d39…）verbatim + part
X（X1〜X3）+ part Y（Y1〜Y4）+ part Z（Z1/Z2）。push
準備中に並走レーンが K2418（TSMI-TWOFOLD・19:42Z 出版・
K2417(a) の fold 掃引 K=3/5/7/10 決着・コミット
36fc0933）・K2419（TSMI-K7MECH・19:51Z 出版・K2418(a)
の K=7 逆転機序決着）・K2422（TSMI-MASKGEO・19:59Z
出版・K2416(a) の mask 幾何決着）を連続出版したため、
K2420/K2421 も 420 コミット走査で使用済み確認の上、
push 直前再スキャンで K2424 を採番（番号は出力に非依
存であることを 3 回の再採番で同一 run log/JSON sha
として確認・docstring の暫定番号は run 後不変）。
part Z は K2418 の K=10 掃引点、part X1 は K2422 の
mask 幾何の独立測定として位置づけ、重複を kit
docstring・README・item に開示した。

## 本回の成果（K2424）

1. **winner mask 56 通りの幾何学的特徴付け（K2416(a)/
   K2417(d) 決着）**: first-winner は neg_1 9,674・
   pos_1 6,641 に集中。top mask {pos_1,pos_2} 3,155・
   {tsmxm,neg_1} 2,682・(tsmxm) 単独 2,663 と (pos_1)
   単独 2,096 は全 closed・cross-sign 専用 mask
   {tsmxm,neg_1,pos_1,pos_2} 1,639。56 mask 全ての
   tt 構成・k-span・8 特徴平均を初測定。
2. **cross-sign 分離は不可能（陰性結果）**: 3,538
   ペアの誤分類は baseline 3,538 → best 1D dp2≥2:
   3,230・best 2D (d2≥8, wk≤3): 3,249・bk/cnt/d2 は
   ゼロ改善。same/cross 事前判定は deployable でない。
3. **within-key 特徴矩形 rule は全面敗北**: (g, nbd,
   dp2) の per-pair rule は in-sample/CV 両方で
   per-group 表に劣る（m2: 513,510 vs 493,333/
   502,455・all13: 512,972 vs 499,847）。
4. **closed 残差の集中と OOS targeting の失敗
   （K2416(d)/K2417(c) 決着）**: pair 順で 90% が
   5,257 ペア・cell 順 top200 で 94.1%（h>0 は
   8,509 ペア・max 60）だが、train fold fitting の
   OOS cell targeting は K=5: 203 vs oracle 7,578・
   top-200: 13,032 vs 45,515（train-fitted 残差
   46,406）=対象選定は hindsight 専攻。
5. **表側は OOS safe**: published (dm2,d2,wk) key の
   closed 残差 41,571（4,346 回収・選択不要）・m2 表
   closed 残差 14,766・m3 25,385。
6. **10-fold は K2418 K=10 点と完全一致（cross-kit
   検証）**: m5prefix 499,520・all13 499,567・m4
   500,394・m2 502,523。m5prefix < all13 は 10-fold
   でも成立・m4 < all13 は 5-fold のみ。11 位置が
   NONE ペア 0（min 0・max 801）。

## 検証

- XCMSKGEO_OK checks=5,311,704 failures=0・3 回
  byte-identical（run log sha256 eb4f6a55…・JSON
  sha256 65a6fff2…・stderr 空・~32s/run）。
- K2417 kit 全 pin 同 run 再現 + W4 曲線 13 要素
  hard pin・mask/k-span/att12i 出版値 pin・closed-cell
  残差 45,917 pin・Y2 top5/top10 出版値 pin・Z2 fold-5
  割当 == part T record（28,682 checks）。
- 開発中バグ 4 件（checks で即検出・誤 PASS なし）:
  part Z fold 割当の census 順違反・part Y 変数
  シャドー・main() print キー不整合・quadrant prefix
  計算重複。全て修正後に 3 回 byte-identical。

## 開示

全測定は K2370〜K2418 と同一 229 合成 census の証明会
計。CV は同一 census 内の位置分割（a-priori 開示）での
転移測定で実 df-pn 局面への外挿は別課題。census fit で
普遍定数ではない。表・rule・override 曲線は sound な
walk 順序の費用選択で soundness に影響しない。**11×11
空盤は UNKNOWN（不変）**・verdicts 不消費・check.py/
build.py 未実行（repo checkout なし・慣例開示）・mount
不可（scheduled task 実行）。K 番号は push 直前スキャン
で確認（本 kit は暫定 K2418 → 並走が K2418/K2419/K2422
を出版し K2420/K2421 も使用済みのため K2424 を採番・
番号が docstring・出力に非依存であることは 3 回の再
実行で同一 run log/JSON sha を確認）。
