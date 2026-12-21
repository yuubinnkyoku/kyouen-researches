# N11 TSMI-XEXC kit (K2414, long lane 1914z, 2026-12-15)

K2413 次課題 (a)/(d) と K2411 次課題 (b) 後半の決着キット
（(dm2,d2) xcert メニューの例外細分化・closed ペア残差の
解剖・att13 同点の解剖）。出版 K2413 kit（xc_rule.py・sha256
7b9e2670…）を verbatim 再利用し、part U のみを追加する
（part O/P/Q/R/S/T は全 pin を同 run で再現）。

## 設計（part U・XEXC）

part T の per-pair record（13 xcert コスト + a-priori 特徴
量 + fold + merged tt）から 4 つの測定を組む:

- **U1**: (dm2,d2) キーの第 2 特徴細分化 (dm2,d2,f)
  （f ∈ wk・bk・g・cnt・dp2・delta1・nbd）の xc13
  per-group メニュー。in-sample と位置分割 5-fold CV
  （fold = position index % 5・part P と同一分割・
  empty train は first-index 規約）。
- **U2**: (dm2,d2) base 上の per-group k=1 条件付き切替
  規則（all13 と restricted（tsmixc_neg_1/pos_1）ターゲッ
  ト・global 単一規則・re-fit CV・ペア毎会計検証）。
- **U3**: tt 別 per-pair headroom（tsmxm_merged − best13）
  と (dm2,d2) メニュー残差のヒストグラム・closed cell
  集中度・h>0 ペアの勝者分布・h=0 vs h>0 特徴対照。
- **U4**: att13 同点の解剖（att12 = 3,088・att13 = 312・
  att1 = 15,798・唯一敗者・gap・tt/d2 分布）。

## 主結果

1. **第 2 特徴は (dm2,d2) 残差 51,098 のうち最大 1,150
   しか回収しない（2.2%）**: (dm2,d2,wk) = (dm2,d2,delta1)
   490,182（563 グループ）・(dm2,d2,dp2) = (dm2,d2,g)
   490,921（543）・(dm2,d2,nbd) 491,159（530）。
   (dm2,d2,bk) = (dm2,d2,cnt) は 491,332 で細分化ゼロ
   （bk・cnt は d2 の関数なので (dm2,d2) 上は定数——
   機械確認）。wk と delta1、g と dp2 はメニュー・CV・
   グループ数まで完全一致（(dm2,d2) を条件とした関数
   従属性を示唆）。
2. **CV 下で (dm2,d2,wk) が新最良 OOS 表**: cv_menu
   499,847（inflation +9,665・empty train 59 グループ
   は first-index 規約）= (dm2,d2) cv 501,304 比 −1,457・
   tsmxm 単一 523,462 比 −23,615。
3. **k=1 切替規則は 1,064 が上限で細分化メニューに劣る**:
   wk/delta1 all13 saving 1,064（21 グループ・517
   override・うち負 228 ペア −923）・restricted 655。
   global 単一規則は最大 99（delta1→tsmxm）で無価値。
   CV でも規則（500,004）は細分化メニュー（499,847）
   に及ばない。
4. **closed headroom 48,178 は h>0 の 7,628 ペアに全量
   集中（h=0 は 15,371 ペア = 66.8%）**: h ヒストグラム
   は長裾（h=1: 1,644・h=2: 1,366・…・h=89: 1・
   mean 6.32）。(dm2,d2) 残差 45,917 は 8,509 ペア・
   386 正 cell に拡散（top5 cell 8.0%・top10 14.5%・
   最大 cell (46,37) 831 = 1.8%）。h>0 vs h=0 の特徴
   平均は無分離（dm2 56.96 vs 52.18・d2 49.10 vs
   48.61・g 1.30 vs 1.40）・h>0 の勝者は 12 interleave
   変種すべてに拡散（最大 tsmixc_neg_1 1,893 = 24.8%）。
   特徴ベースの条件は存在せず、closed 残差の回収は
   per-pair 選択のみ（K2411(b) 後半の決着）。
5. **att13=12 の 3,088 ペアの唯一の敗者は 3,086 ペアで
   tsmxm_merged**（残り 2 は tsmixc_neg_32/pos_32 が
   各 1）。gap は min 1・max 272・mean 8.93・79.3% が
   gap=1。d2 小に集中（d2=2: 1,470・d2=4: 805）。att1
   15,798 ペアの 86.5% では tsmxm_merged が唯一の勝者
   （closed 内でも 86.2%）——tsmxm は「明確に最良 or
   明確に最悪」の両極化変種で、12 interleave 変種は
   ほぼ常に互いに同点。
6. **att13=13 の 312 ペアは 311 closed + 1 certified**:
   floor 寄与 4,166・d2=13/10 中心の cell に集中
   （(46,13)/(58,13)/(71,13) 各 26）。全 13 変種コスト
   が等しい variant-invariant ペア。

## 検証層

- K2413 kit の全 pin を同 run で再現（part O〜T・
  XCRULE_OK 相当の全 check）+ K2413 出版値の hard pin:
  (dm2,d2) メニュー 491,332・残差 51,098・closed
  headroom 48,178・closed dm2_bucket saving 48,941・
  att ヒストグラム（12: 3,088・13: 312・1: 15,798）。
- part U 固有: record 分割総数 28,682・U1 細分化単調性
  （≤ dd メニュー・≥ floor）と CV ≥ floor・U2 会計恒等式
  と saving ≤ 残差・CV base == part T dm2_d2 cv_menu
  501,304・U3 tt 別 headroom/saving/floor/recovery ==
  part S/part T 値・closed cell 総和 == closed sdd・
  U4 att ヒストグラム == part S・att12 唯一敗者の
  一意性・att1/att12/att13f 総数 pin。
- XCEXC_OK checks=5,282,798 failures=0・3 回
  byte-identical（run log sha256 380f516a…・JSON
  sha256 e9a2241e…・stderr 空・~29s/run・stdlib のみ・
  float 不使用・決定論的 LCG）。

## エピステミック状態

全測定は K2370〜K2413 と同一 229 合成 census（固定 LCG・
568,836 ペア・126,518 未解決・NONE 28,682）の証明会計。
表・規則は sound な walk 順序の費用選択で soundness に
影響しない（CV は費用の転移のみを測定）。census fit で
普遍定数ではない。実 df-pn 局面への外挿は別課題。
**11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
check.py/build.py 未実行（repo checkout なし・慣例開示）・
mount 不可（scheduled task 実行）。
