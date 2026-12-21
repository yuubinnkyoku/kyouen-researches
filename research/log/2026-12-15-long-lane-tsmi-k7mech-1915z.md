# 2026-12-15 long-lane: TSMI-K7MECH (1915z)

## 経緯

同セッションで K2417（TSMI-TWOCV）・K2418
（TSMI-TWOFOLD）を出版済み。本セッションは K2418 item
の次課題 (a)（K=7 逆転の機序）を決着するため K2419
（xc_k7m.py）を構築・実行・出版した。出版 K2418 kit
（xc_fold.py）を verbatim 再利用し part Y を追加。

## 本回の成果（K2419）

1. **K=7 逆転は構造変化でなく粗収支の僅差シフト
   （K2418(a) の決着）**: size5→size9 フローは K=7 で
   better 78 / worse 57・粗利得 822 / 粗損失 683
   （純 +139）に対し K=5 は better 56 / worse 55・
   646 / 1,261（純 −615）。pick 変化キー数は同程度
   で、敗北キーの粗損失が K=5 の約半分（683 vs
   1,261）なのが反転の主因。
2. **新規 pick は全 K で pos_1 が過半**: K=7 の利得
   78 キーで pos_1 41（53%）・pos_8 24。変種 6〜9 の
   OOS 価値は pos_1（と pos_8）に集中。
3. **per-fold s5−s9 は K=7 で符号混合**: [53, −43,
   196, −39, 71, −93, −6]（fold 3 の +196 が最大寄
   与）。flow5_13 も同型（K=7 で純 +44・K=5 で純
   −736）。
4. **純 +139 は粗フロー 1,505 の 9%**: K=7 逆転は
   僅差現象で、K2418 の「中間サイズ（4〜9）が頑健・
   特定 size は分割依存」を機構面から補強。

## 検証

- XCK7M_OK checks=5,283,200 failures=0・3 回
  byte-identical（run log sha256 ea65f081…・JSON
  sha256 c33c8f02…・stderr 空・~31s/run）。
- K2418 kit 全 pin 同 run 再現 + X2 曲線 4 本 hard
  pin + Y1 fold 行総和 pin + Y2 フロー pin（粗利得−
  粗損失 == 曲線差・全 K・両フロー）。

## 環境障害の記録

本 kit の初回構築・run1 実行（XCK7M_OK checks=
5,283,200 failures=0・全測定値確定）後に実行環境リ
セットが発生し、ローカルの kit・出力ファイルを喪失。
出版済み K2418 kit（GitHub 上の xc_fold.py・git blob
SHA a0880958…）から byte 完全一致で再取得し part Y
を再適用、再実行で失われた run1 と全測定値・checks
数が完全一致した。決定論的 kit + GitHub 出版の組が
環境障害に頑健であることを実証（item に開示済み）。

## 開示

全測定は K2370〜K2418 と同一 229 合成 census の証明会
計。CV は同一 census 内の位置分割（fold =
pos_idx % K・a-priori 開示）での転移測定で実 df-pn
局面への外挿は別課題。census fit で普遍定数ではない。
表・チェーンは sound な walk 順序の費用選択で
soundness に影響しない。**11×11 空盤は UNKNOWN（不
変）**・verdicts 不消費・check.py/build.py 未実行（repo
checkout なし・慣例開示）・mount 不可（scheduled task
実行）。K 番号は push 直前スキャンで確認（kit
docstring の暫定番号は検証チェーン保持のため run 後
不変）。
