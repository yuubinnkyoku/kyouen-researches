# N11 TSMI-XRULE kit (K2413, long lane 1843z, 2026-12-15)

K2411 次課題 (a) の決着キット（EXC-RULE xcert 版: xcert
メニュー残差の特徴ベース per-pair 例外規則の実装と測定）。
出版 K2411 kit（xc_res.py・sha256 172cba91…）を verbatim
再利用し、part T のみを追加する（part O/P/Q/R/S は全
pin を同 run で再現・K2410 出版 xc13 メニュー 5 キーと
floor 440,234 は part T で新たに hard pin）。

## 設計（part T・EXC-RULE xcert 版）

NONE ペア 28,682 個すべてについて、13 xcert 変種の walk
コストと a-priori 特徴量（dm2・d2 exact・g・wk・bk・
binder 数・dp2・delta1・position fold・merged 終端型）を
record し、そこから 4 つの測定を組む:

- **T1**: より細かい a-priori キー（d2 exact・(d2,wk)・
  (dm2,d2)・(d2,g)）での xc13 per-group メニュー。
  (dm2,d2) は (dm2,bk) の、(d2,wk) は (wk) の、(d2,g) は
  (g) の細分化で、in-sample 単調性を機械検証。
- **T2**: dm2_bucket メニューの per-pair saving
  s(p) = pick コスト − best13（総和 = 出版残差 63,265・
  pin）の one-way between/total SS 分解（厳密有理数）を
  9 特徴で測定。強い層の表（d2・wk・dm2）と merged tt 別
  分解（K2411 次課題 (b) 前半）を含む。
- **T3**: dm2_bucket base 上の例外規則（override 先を
  tsmixc_neg_1 / tsmixc_pos_1 に限定）: per-d2-cell 平均
  saving 規則・best-of-two・hindsight restricted frontier
  ・top-N カーブ。ペア毎会計の機械検証つき。
- **T4**: 位置分割 5-fold CV（fold = position index % 5・
  part P と同一の a-priori 分割）: 新キーのメニューの
  汎化と、規則の fold-back base（in-sample 表）・re-fit
  base（train-fitted 表・part R の cv_menu に pin）での
  OOS 挙動。oracle 不等式は fold 毎に機械検証。

## 主結果

1. **(dm2,d2) キーが残差の 19.2% を in-sample 回収**:
   xc13 メニュー dm2_bucket 503,499 → (dm2,d2) 491,332
   （523 グループ・残差 63,265 のうち 12,167）。d2 単独
   は 504,537 で −1,038 しか回収しない（d2 exact は
   saving の最強予測子だが単独のメニューキーとしては無
   力・dm2 との交互が本質）。
2. **残差は単一 a-priori 特徴では 5.1% しか説明できない**:
   SS 比 d2 exact 0.0508（cnt はこの census では d2 と
   同一分割・0.0508）> g 0.0280 > bk 0.0149 > delta1
   0.0142 > dp2 0.0120 > dm2 0.0079 > wk 0.0071 > nbd
   0.0012。K2396 の dcls-vs-foldback saving（d2 0.428）
   と対照的に、メニュー→floor 残差は per-pair でしか
   ほぼ回収できない。
3. **k=1 条件付き切替は残差の 6.6% しか回収しない**:
   best-of-two 平均規則 499,295（saving 4,204・正 d2 cell
   14/57・override 3,779 ペア・うち負 1,652 ペア −6,126）
   は hindsight restricted frontier（499,295）にちょうど
   一致——平均規則が制限付き hindsight の上限に飽和。
   K2411 が標的とした「tsmxm → interleave-xcert k=1」サ
   ブ構造の価値は 4,204 で、残差の本体は closed ペアの
   walk 順序と全 13 変種の per-pair 選択にある。
4. **merged tt 別（K2411 (b) 前半）**: 残差 63,265 の
   77.4% は closed ペア（saving 48,941・n=22,999）。
   closed 残差は最も特徴構造化されていない（d2 SS 比
   0.0600）かつ (dm2,d2) でも 3,024 しか回収できない
   （6.2%）。certified（6,976）は d2 SS 比 0.2547・
   (dm2,d2) 回収 3,540（50.8%）・exhausted（7,348）は
   d2 SS 比 0.3291・回収 5,603（76.3%）。非 closed 残差
   は特徴でよく回収できるが closed 残差は per-pair 情報
   が本質的に必要。
5. **T4 CV: (dm2,d2) メニューが OOS でも新最良**:
   cv_menu 501,304（in-sample 491,332・inflation
   +9,972・empty train 52 グループは first-index 規約）
   で、dm2_bucket xc13 cv_menu 505,621 比 −4,317・
   xcore3 cv 505,611 比 −4,307・tsmxm 単一 523,462 比
   −22,158。d2 単独キーは 507,707 で OOS では dm2_bucket
   を下回り転移しない。
6. **k=1 例外規則の OOS**: fold-back base では cv_rule
   502,373（in-sample saving 4,204 のうち 1,126 = 26.8%
   が OOS で保持）。re-fit base では cv_rule 504,245
   （cv_base 505,621 比 −1,376）で、K2396 の「re-fit
   base 上では例外は常に悪化」とは逆に OOS でも改善。
   ただし (dm2,d2) メニュー 501,304 が OOS でも規則を
   支配し、deployable 表は (dm2,d2) キーが最良。

## 検証層

- K2411 kit の全 pin を同 run で再現（part O/P/Q/R/S
  完全一致・XCRES_OK 相当の全 check を含む）+ K2410
  出版 xc13 メニュー 5 キーと floor 440,234 を hard pin。
- part T 固有: record 数 28,682・fold 別 record 数 ==
  fold_none・tt 別 record 数 == pin・record 表が streaming
  集計（r_groups/fold_c13_tot）を完全再現・saving 総和 ==
  part S dm2_bucket 残差・SS は between+within == total
  （9 特徴 + tt 別 5 特徴）・規則会計恒等式・top-N カーブ
  単調性と端点 == hindsight restricted・CV oracle 不等式
  （fold 毎）・re-fit base == part R cv_menu 505,621。
- XCRULE_OK checks=5,279,618 failures=0・3 回
  byte-identical（run log sha256 eb39cc66…・JSON
  sha256 66c25183…・stderr 空・~28s/run・stdlib のみ・
  float 不使用・決定論的 LCG）。

## エピステミック状態

全測定は K2370〜K2411 と同一 229 合成 census（固定
LCG・568,836 ペア・126,518 未解決・NONE 28,682）の証明
会計。規則・表はすべて sound な walk 順序の費用選択で
あり、任意の選択規則が soundness を損なうことはない
（CV は費用の転移のみを測定）。表・規則は census fit
で普遍定数ではない。実 df-pn 局面への外挿は別課題。
**11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
check.py/build.py 未実行（repo checkout なし・慣例
開示）・mount 不可（scheduled task 実行）。
