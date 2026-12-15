# 2026-12-15 long-lane: TSMI-MENU (1700z)

## 経緯

前回長期レーン（K2402 SKIP-WHY + K2403 TSM-INTERLEAVE,
1600z）の次課題(c)「TSMI の per-group メニューへの組み
込み（sound18 メニュー 891,317 をどれだけ下回るか・
census 内で測定可能）」を決着した（K2404・tsmi_menu.py）。
出版 K2403 kit（tsm_inter.py・sha256 3551b7c6…）の TSMI
walk と出版 K2401 kit（tsm_walk.py・sha256 4d7218ae…）の
census 生成・walk 系を verbatim 再利用し、新規 part O
（34 変種測定・5 グループ化キー × 8 family メニュー・
pin 再現）のみを追加。

## 本回の成果（K2404）

1. **sound30 メニュー（dm2,d2bucket）880,656** = 出版
   sound18 メニュー 891,317 比 **−10,661（−1.2%）**。
   粗いキーでは大幅: dm2 917,250（−116,602・−11.3%）・
   g 917,030（−132,413・−12.6%）・wk 891,284（−14,865）・
   g_wk 888,560（−15,817）。TSMI の利得は per-group 適応
   が既に効いた fine キーでは限定的で、グループ化が粗い
   ほど TSMI がグループ内を救済する構造。
2. **core4（merged・tsm_merged・tsmi_neg_1・tsmi_pos_1 の
   4 変種のみ）**: dm2 917,346（sound30 比 +96）・g
   917,254（+224）・wk 892,149（+865）・g_wk 890,474
   （+1,914）・dm2_bucket 882,057（+1,401）。粗キーでは
   4 変種で sound30 改善の 99.9% を回収。core6
   （+tsmhyb×2）は dm2_bucket 881,446（+790）。
   coordinator の表は粗キー用 core4・fine キー用
   sound30/core6 で十分。
3. **floors**: sound30 floor **810,646**（sound18
   812,448 比 −1,802・sound15 812,573 比 −1,927）= sound
   族新最良。all22 777,516 との差 +33,130 は非 sound 変種
   （SS/HYB）の per-pair 優位で TSMI では未回収。
   all34 775,714・core4 841,387・core6 815,053。
4. **menu 分解（sound30・dm2_bucket）**: merged→menu
   recoverable 660,951（ギャップ 730,961 の 90.4%）・
   menu→floor per-pair residual 70,010。argmin30:
   closed は merged 15,371 首位・certified は tsmhyb_neg
   2,127 / tsmi_neg_1 965 / tsmhyb_pos 925 / tsm_merged
   905・exhausted は tsmhyb_neg 443 / tsmhyb_pos 271 /
   inter_neg_1 22 / hybs_pos 3（TSMI は exhausted で
   argmin 0 件・K2403 と同一観測）。
5. **argmin30 ヒストグラム（76 グループ）**: merged 26・
   tsm_merged 6・tsmhyb_neg 12・tsmhyb_pos 2・TSMI 系 30
   （k=1 が 16・k=2 が 5・k=4 が 5・k=8 が 3・k=16 が 1）。

## 検証

- kit: TSMIMENU_OK checks=3,385,780・failures=0・4 回
  byte-identical（run log sha256 2ad86dd7…・JSON sha256
  da079ed3…・stderr 空・~20s/run・決定論的 LCG・stdlib
  のみ・float 不使用）。
- 全出版 pin 再現（pairs/unresolved/NONE・34 変種 totals・
  tt cost 分解・floors 4 種・tsmi12 hindsight 847,223・
  argmin15・all22/sound18 メニュー 5 キー・グループ数
  11/76/10/7/31）。
- 11×11 空盤は UNKNOWN 維持・verdicts 不消費・check.py/
  build.py は repo checkout なし（慣例開示）・mount 不可。

## 引き継ぎ

- 次課題は K2404 item 参照: (a) core4/sound30 メニューの
  CV 検証（K2394 nested CV の適用・in-sample 過適応の
  定量・census 内で測定可能）(b) phase-2 fin 待ち設計
  （exhausted 739 ペアの cert bound 早期認証・census 内
  測定可能）(c) 実 df-pn 探索局面での core4 表再フィット
  （mount 必須・K2401(a)/K2403(a) と統合）。
- 並走が活発（本日別レーンが K2400/K2405 LAT4 系・K2401
  INVARIANT・K2402/K2403 LOCALISATION を出版・16:46Z に
  K2420/K2421 再採番）。push 前の最新 main 再取得と
  K 番号スキャンは必須。K2404 は本セッションで使用済み・
  次は K2406 以降（K2405 は LAT4-DIAG-ALLM が使用）。
