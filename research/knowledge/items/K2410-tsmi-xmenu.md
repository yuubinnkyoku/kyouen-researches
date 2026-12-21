---
id: K2410
title: "K2409次課題(a)決着 TSMI-XMENU: xcert 13変種をcoordinatorのper-group menu/floor/CV機構へ組み込むと、xc13 floor 440,234=新最良単一tsmxm_merged 523,462比−83,228（−15.9%）・xc13メニューは全5キーで単一を下回り（dm2 510,695=−12,767・dm2_bucket 503,499=−19,963・g_wk 508,060=−15,402）・CV上も粗キー含む全キーでOOS有効（K2408のtsmi粗キー選択楽観の逆転・cv_menu dm2 510,805/dm2_bucket 505,621でcv_single 523,462を全キーで下回る）。xcore3（tsmixc_neg_1+tsmixc_pos_1+tsmxm_mergedの3変種）がxc13メニュー価値のほぼ全てを回収（in-sample +0〜+699・CV OOS利得も全キーでxc13以上）しcoordinator表はxcore3 per-groupメニュー（全キー）へ更新。xci12（tsmxmなし）は全キーで選択楽観（OOS利得−30〜−804）でメニュー安定化の主因はtsmxm_mergedの支配的勝率と単離"
kind: computation
status: computed
topics: [n11, walk-order, coordinator, menu, cross-validation, certificates, early-termination, measurement]
aliases: [TSMI-XMENU, XCERT-MENU, XCORE3, XC13-FLOOR]
relations:
  - {type: extends, target: K2409, note: "次課題(a)決着: xcert 13変種のmenu/floor/CV組み込み。xcert族のper-group適応は粗キー含む全キーでOOS有効で、K2408の「粗キーは単一」指針をxcert版更新"}
  - {type: extends, target: K2404, note: "part O menu機構のxcert版。xc13 floor 440,234がwalk順序適応の残る理論上限を定量化（tsmxm単一比−83,228）し、per-group表はその9.0〜24.0%を回収"}
  - {type: extends, target: K2408, note: "CV対比: tsmi族の粗キー選択楽観はxci12でも再現（全キー負）だが、tsmxm_mergedを含むxc13/xcore3は全キーでOOS正当。安定化の主因を単離"}
artifacts:
  - {path: research/experiments/n11-tsmi-xmenu-1700z-20261215/scripts/xc_menu.py, role: measurement, note: "出版K2409 kit（tsmixc.py・sha256 c96fc533…）verbatim + part R（xcert 47ベクトル・5 family×5キー menu/floor/argmin/CV）・K2409出版13 totalをhard pin・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-xmenu-1700z-20261215/output/xcmenu-log.json, role: log, note: "XCMENU_OK checks=5,273,654 failures=0・part_o/part_p/part_q（K2409全pin再現）+part_r（floors・menus・argmin13/43・CV 25設定）・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-xmenu-1700z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# xcert variants into the coordinator menu/floor/CV machinery (TSMI-XMENU)

K2409 次課題 (a) の決着。K2409 で新最良単一 sound 順序
となった tsmxm_merged（523,462）と 12 interleave-xcert
変種を、K2404 の per-group adaptive menu 機構と K2408
の CV 機構へ組み込み、coordinator の deployable 表を
xcert 版に再構築する。

## 設計

1. **47 ベクトル（computed）**: 13 xcert 変種
   （tsmixc_neg/pos_k・tsmxm_merged）を 34 変種 census
   ベクトルへ追加。family: xc13（13 xcert）・xci12
   （12 interleave-xcert・tsmxm なし）・xcore3
   （tsmixc_neg_1・tsmixc_pos_1・tsmxm_merged——出版
   core4 の xcert 版。merged/tsm_merged は tsmxm_merged
   が per-pair 優越（K2409 機械検証）するため除外）・
   sound43（出版 sound30 + xc13）・all47（全 34 + xc13）。
2. **測定（computed）**: 5 つの a-priori キー（dm2・
   dm2_bucket・g・wk・g_wk）で per-group hindsight-best
   単一変種メニュー・per-pair floor・first-winner
   argmin（xc13/sound43）・位置 5-fold CV（part P と同一
   の開示済み決定論的規約: fold = position_index % 5）。
   K2409 kit は verbatim（part O/P/Q 全 pin 再現）で、
   part Q の出版 13 total は新たに hard pin。

## 命題

1. **xc13 floor 440,234（computed）** = per-pair min
   over 13 xcert 変種 = tsmxm_merged 523,462 比
   **−83,228（−15.9%）**。これが xcert 族の walk 順序
   適応の残る理論上限。sound43 floor 440,029 = 同 run
   の sound30 floor 810,646 比 **−370,617（−45.7%）**・
   all47 floor 405,205 = all34 floor 775,714 比
   −370,509（xcert 変種の追加が sound 族 floor を
   半減させる）。
2. **xc13 メニューは全 5 キーで単一を下回る
   （computed）**: dm2 510,695（−12,767）・dm2_bucket
   503,499（−19,963）・g 515,942（−7,520）・wk
   511,420（−12,042）・g_wk 508,060（−15,402）。floor
   83,228 の 9.0%（g）〜24.0%（dm2_bucket）を per-group
   表で回収。
3. **CV: xcert メニューは粗キー含む全キーで OOS 有効
   （computed・K2408 粗キー指針の逆転）**: xc13
   cv_menu は dm2 510,805（inflation +110・OOS 利得
   +12,657）・dm2_bucket 505,621（+2,122・+17,841）・
   g 516,253（+311・+7,209）・wk 511,435（+15・
   +12,027）・g_wk 508,828（+768・+14,634）。全キーで
   cv_single 523,462 を下回る。**xci12（tsmxm なし）は
   全キーで選択楽観**（OOS 利得 −30〜−804・cv_single
   545,589 を下回れない）で、メニューを安定化させる
   のが tsmxm_merged の支配的勝率（argmin13 13,664 =
   47.6%）であることを単離した。K2408 で tsmi 族の
   粗キー（dm2）メニューが選択楽観になった観測は
   「粗キーでは per-group 選択が統計量不足」という
   一般則ではなく「安定した支配変種の不在」に起因
   する。
4. **xcore3 が xc13 のほぼ全価値を回収（computed）**:
   in-sample で xc13 比 +0（dm2・xcore3 510,695 は
   xc13 と同一）〜+699（g_wk）・CV でも dm2 510,780
   （OOS 利得 +12,682 は xc13 +12,657 を上回る）・
   dm2_bucket 505,611（+17,851）・g 516,143（+7,319）・
   wk 511,536（+11,926）・g_wk 509,340（+14,122）。
   **coordinator の deployable 表は「xcore3 per-group
   メニュー（全キー）」に更新される**（3 変種のみ・
   出版 core4 指針の xcert 版・粗キーでも per-group が
   OOS 有効）。
5. **argmin13（computed）**: tsmxm_merged 13,664
   （47.6%）・tsmixc_neg_1 7,006・tsmixc_pos_1 2,300・
   tsmixc_pos_4 1,213・tsmixc_pos_2 985・tsmixc_neg_4
   849・tsmixc_pos_8 754・tsmixc_neg_8 641・tsmixc_neg_2
   532・以下細。merged tt 別 exhausted 739: tsmxm 152・
   tsmixc_neg_1 556・tsmixc_pos_1 23・他 8（exhausted
   ペアの過半は interleave-xcert k=1 が最安）。

## 検証層

- K2409 kit 全 pin を同 run で再現（part O/P 完全
  一致 + part Q: 出版 13 total hard pin・dominance・
  closed 一致・発火⟹非閉鎖・term 総和 28,682）。
- part R 固有の機械検証: 47 ベクトルの per-variant
  group sum が part O/Q totals と厳密一致（47 変種×
  5 キー）・fold sum 整合（47×5）・fold-group sum
  整合（25）・argmin 総和 == 28,682（argmin13/43・
  merged tt 別 6 本）・menu <= family 最良単一（25
  設定）・menu(sound43) <= menu(sound30)・
  menu(all47) <= menu(all34)（同 run・5 キー）・
  floor(sound43) <= floor(sound30)・floor(xc13) <=
  tsmxm 総計・cv_menu >= cv_oracle_menu・
  cv_single >= cv_oracle_single（25 設定）。
- XCMENU_OK checks=5,273,654 failures=0・3 回
  byte-identical（run log sha256 fc99746b…・JSON
  sha256 a7b2831a…・stderr 空・~27s/run）。

## grade・意義・開示

- grade: 命題 1〜5 は computed 完全測定（229 合成
  局面・開示済み固定 seed LCG・K2370〜K2409 と同一
  census）。メニューは in-sample per-group 選択
  （first-winner 規約・開示）だが CV により xcert 族
  （xc13/xcore3）は全キー OOS 妥当・xci12 は選択楽観
  と分類済み。実 df-pn 局面への外挿は別課題。
- 意義: (i) coordinator 表の xcert 版が確定——
  xcore3 per-group メニュー（全キー・OOS 検証済み・
  最良 dm2_bucket 505,611 = 単一比 −17,851）。(ii)
  xc13 floor 440,234 が per-pair 選択の残る領分を
  定量化（83,228）。(iii) K2408 の粗キー選択楽観の
  機構が「支配変種の有無」に特定され、指針が条件
  付きで更新される。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts
  不消費・check.py/build.py 未実行（repo checkout
  なし・慣例開示）・mount（bank/ledger/df-pn 環境）は
  scheduled task のため到達不可。K 番号は push 直前
  スキャンで確認した未使用番号（kit docstring の番号
  は暫定・検証チェーン保持のため run 後不変）。
- 次課題: (a) xci12 選択楽観の機構解剖（tsmxm が
  安定化する理由の定性——グループ別 pick の fold 間
  揺れの測定・census 内で測定可能）。(b) xc13 floor
  440,234 とメニューの間の per-pair 残差 63,265〜
  75,708 の特徴ベース選択（K2396 EXC-RULE 機構の
  xcert 版・census 内で測定可能）【→ K2411 で前半決着:
  headroom 83,228 の 57.9% は closed ペア（48,178）・
  att13 同点ペア 44.9%（12,884）で残差は非同点ペアの
  選択失敗に由来・dm2_bucket 残差 63,265 の 41.0% は
  top5 グループ（top は (46,5) の 7,107・pick 全て
  tsmxm_merged）・粗キーでは g=1 単独で 57,821/75,708
  = 76.4%——残差は「グループでは tsmxm_merged 最安
  だがペア単位では interleave-xcert k=1 がより安い」
  サブ構造に集中し EXC-RULE xcert 版の標的を特定】。
  (c) 実 df-pn 探索局面での xcore3 表再フィット
  （mount 必須・K2401(a)/K2403(a)/K2404(c)/K2408(b)/
  K2409(c) と統合）。(d) 非発火ペア解剖（K2409(b)
  継承・census 内で測定可能）。
