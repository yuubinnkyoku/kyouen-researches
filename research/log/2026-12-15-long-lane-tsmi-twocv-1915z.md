# 2026-12-15 long-lane: TSMI-TWOCV (1915z)

## 経緯

前回長期レーンセッションで K2416（TSMI-KTIE）を出版
（再採番 K2415→K2416 含む）し fetch-back 検証まで完
了済み。本セッションは K2416 item の次課題 (b)（2 変種
表 {tsmxm, tsmixc_pos_2} の CV 測定）を決着するため
K2417（xc_twocv.py）を構築・実行・出版した。出版
K2416 kit（xc_ktie.py・sha256 7d7407c7…）を verbatim
再利用し part W（W1〜W4）のみを追加。(c) は mount 必
須のため本レーンでは実施不可。

## 本回の成果（K2417）

1. **2 変種表 {tsmxm, tsmixc_pos_2} は OOS でも
   deployable——OOS 利得の 89.0% を回収（K2416(b) の
   決着）**: CV メニュー 502,455（in-sample 493,333・
   inflation 9,122）。単一 tsmxm CV 523,462 に対する
   OOS 利得 21,007 は 13 変種表の OOS 利得 23,615 の
   89.0%（in-sample 90.5% とほぼ同等）。pos_2 が第 2
   変種として正しいことは OOS でも維持（pos_16 は CV
   511,191 と 8,736 劣る）。
2. **OOS 下では変種追加が過適合**: 4 変種表 {tsmxm,
   pos_2, pos_4, neg_1} CV 499,734 は 13 変種表 CV
   499,847 を 113 上回る。in-sample では 13 変種が最
   良（490,182 < 491,279）だが CV で順序が逆転する。
   deployable 表は in-sample 最良より小さい。
3. **出版順序 5 変種 prefix {tsmxm, pos_2, pos_4,
   neg_1, neg_16} が OOS 最良 CV 499,111**: W4 固定順
   序曲線は size 5 で最小を取り以降上昇（非単調・
   size 6 以降の追加は全て悪化）。size 4 値 499,734
   は W1 の 4 変種表 CV と一致（交差検証）。
4. **実装順序は全 census から事前固定が正しい**: W3
   per-fold train-greedy は size 6 で最小 499,623 に
   留まり W4 固定順序の 499,111 に劣る。fold 4 の
   train-greedy は 4 番目に neg_1 でなく neg_32 を誤
   選択して OOS を悪化させる。順序事前固定 + 表のみ
   fold fit が最も安定。
5. **W2 floor 系統の対照**: {tsmxm,pos_2} 469,776
   （回収 64.5%）・{tsmxm,pos_2,pos_4} 465,605
   （69.5%）・{tsmxm,pos_2,pos_16} 458,268（78.3%）・
   {tsmxm,pos_2,pos_4,neg_1} 463,197（72.4%）・
   {tsmxm,pos_16} 464,068（71.4%）・{tsmxm,pos_16,
   neg_32} 449,854（88.4%）。

## 検証

- XCTWOCV_OK checks=5,282,918 failures=0・3 回
  byte-identical（run log sha256 25059b89…・JSON
  sha256 8f8ec7d8…・stderr 空・~35s/run）。
- K2416 kit 全 pin 同 run 再現 + part W 固有 pin
  （W1 in-sample 値 == V3 出版値・empty_train_groups
  59 全表共通・W3/W4 size 1 == 523,462・size 13 ==
  all13 CV 499,847・W4 order == V3 出版順序・W3/W4
  size 2/3 一致）。
- 開発中バグ 2 件（checks で即検出・誤 PASS なし）:
  heredoc 由来の indent SyntaxError・W_SUBSETS 入れ
  子鎖誤認による隣接単調性 check の 5 件 FAIL→明示
  的鎖 W_CHAIN_A/B/C へ修正。

## 開示

全測定は K2370〜K2416 と同一 229 合成 census の証明会
計。CV は同一 census 内の位置分割（fold =
position_index % 5・a-priori 開示）での転移測定で実
df-pn 局面への外挿は別課題。census fit で普遍定数では
ない。表・チェーンは sound な walk 順序の費用選択で
soundness に影響しない。**11×11 空盤は UNKNOWN（不
変）**・verdicts 不消費・check.py/build.py 未実行（repo
checkout なし・慣例開示）・mount 不可（scheduled task
実行）。K 番号は push 直前スキャンで確認（kit
docstring の暫定番号は検証チェーン保持のため run 後
不変）。
