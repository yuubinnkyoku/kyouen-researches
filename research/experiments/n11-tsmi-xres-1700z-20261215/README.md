# N11 TSMI-XRES kit (K2411, long lane 1700z, 2026-12-15)

K2410 次課題 (b) 前半の決着キット（xcert メニューと
xc13 floor の間の per-pair 残差の解剖）。出版 K2410 kit
（xc_menu.py・sha256 d6a3257a…）を verbatim 再利用し、
part S のみを追加する（part O/P/Q/R は全 pin を同 run
で再現）。

## 設計（part S・残差解剖）

xc13 floor 440,234（per-pair min over 13 xcert 変種）と
xc13 メニュー（per-group best 単一変種）の差 = per-pair
情報でしか回収できない残差を、(i) merged 終端型別・
(ii) 5 グループ化キー別の per-group 残差表・(iii) per-pair
最小値の同点構造（att13 ヒストグラム）の 3 軸で解剖す
る。グループキー自体が開示済み特徴量。

## 主結果

1. **per-pair 選択 headroom 83,228 の merged tt 別分解**:
   closed 48,178（57.9%）・certified 18,365（22.1%）・
   exhausted 16,685（20.1%）。headroom の過半は closed
   ペア（閉鎖までの最安 walk の per-pair 選択）に集中。
2. **勝者曖昧性（att13）**: per-pair 最小値を 1 変種のみ
   が達成するペアは 15,798（55.0%）・複数変種が同点
   （att13 > 1）は 12,884（44.9%）・うち 13 変種全部が
   同点は 312・12 変種同点は 3,088。tt 別同点: closed
   7,790 / certified 4,515 / exhausted 579。同点ペアは
   どの変種を選んでも floor に到達するため、メニュー
   の残差は非同点ペアの選択失敗に由来する。
3. **残差のグループ集中（dm2_bucket・76 グループ）**:
   総残差 63,265 のうち top5 グループで 25,969（41.0%）。
   top は (dm2=46, bk=5) の残差 7,107（1,441 ペア・pick
   tsmxm_merged）で、以下 (71,5) 6,485・(34,4) 4,508・
   (71,4) 4,076・(46,4) 3,793 と続く。
4. **粗キーでは残差はさらに集中**: dm2 では総残差
   70,461 の 83.6% を top5（11 グループ中）が持ち、dm2=46
   単独で 16,583。g キーでは g=1 単独で 57,821/75,708
   （76.4%）。wk では wk=2 が 26,379/71,186。g_wk では
   (1,2) が 20,789/67,826。大きなグループほど残差も大
   きく、細分化の価値はグループサイズに比例する。
5. **top 残差グループの pick は全て tsmxm_merged（dm2
   トップ群）**: 残差の正体は「グループとしては
   tsmxm_merged が最安だが、ペア単位では interleave-
   xcert 変種がより安い」サブ構造で、特徴ベース選択
   （K2396 EXC-RULE 機構の xcert 版）の直接の標的。

## 検証層

- K2410 kit の全 pin を同 run で再現（part O/P/Q/R
  完全一致 + part R: menu/floor/CV・K2409 出版 13 total
  hard pin）。
- part S 固有: per-group floor 総和 == part R xc13 floor
  （5 キー）・per-group none 総和 == 28,682（5 キー）・
  tt 別 floor 総和 == xc13 floor・att13 ヒストグラム総和
  == 28,682・tie13 整合・per-group 残差の総和 ==
  menu(xc13) − floor(xc13)（5 キー）。
- XCRES_OK checks=5,273,672 failures=0・3 回
  byte-identical（run log sha256 422b9c4e…・JSON
  sha256 6c6de01f…・stderr 空・~27.5s/run・stdlib のみ・
  float 不使用）。

## エピステミック状態

全測定は K2370〜K2410 と同一 229 合成 census（固定
LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
証明会計。残差表は census 上の測定で普遍定数ではない。
**11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
check.py/build.py 未実行（repo checkout なし・慣例
開示）・mount 不可（scheduled task 実行）。
