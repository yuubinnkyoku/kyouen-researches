---
id: K2409
title: "K2408次課題(a)決着 TSMI-XCERT: 非閉鎖ペアのnever-cross cert bound（xcert: hp=min(hi,sufMin_pos[idx])・lp=max(lo,sufMax_neg[idx])・発火条件hp>lpでcrossingが二度と成立しないことを確定）を出版TSM fin待ちに追加すると、tsmixc_pos_1総計545,589=出版tsmi_pos_1 917,356比−371,767（−40.5%）・exhausted 739ペアは228,108→29,017（−87.3%）・merged tt certifiedは229,271→56,595（−75.3%）。tsmxm_merged（merged順序+exact suffix+xcert）は523,462=出版最良単一順序比−43.0%で新最良単一sound順序（closed 406,255不変・certified 333,984→71,943・exhausted 402,224→45,264=−88.7%）。発火5,641/28,682 NONE（certified 4,907/4,944+exhausted 734/739+closed 0・機械検証）・発火の79.2%はどちらの側もfin前に発生（fin待ちは短縮でなく迂回）"
kind: computation
status: computed
topics: [n11, walk-order, pruning, certificates, measurement, coordinator, early-termination, cert-bound]
aliases: [TSMI-XCERT, XCERT, NEVER-CROSS, TSMXM-MERGED, PHASE2-FINWAIT]
relations:
  - {type: extends, target: K2408, note: "次課題(a)決着: phase-2 fin待ち設計。never-cross cert boundがexhausted 739ペアの早期認証を実現し、両側fin待ち（try_cert）を厳密に包含する早期終端として両walk族に適用可能なことを測定で確定"}
  - {type: extends, target: K2403, note: "TSM per-side suffix boundの証明会計への新適用。xcertは同じ開示済みsuffix配列の極値を使い、fin（到達不能）とは別軸のcrossing不可能証明を与える"}
  - {type: extends, target: K2401, note: "K2401(d)のphase-2 fin待ち再検討の決着。TSM-MERGED exhausted 721ペアのうち734/739がxcertで境界早期終端（exhausted 5残）"}
  - {type: related, target: K2404, note: "K2404(b)の統合決着。exhausted 739ペアのcert bound早期認証がtsmixc_pos_1で199,091（87.3%）・tsmxm_mergedで356,960（88.7%）を回収"}
artifacts:
  - {path: research/experiments/n11-tsmi-xcert-1700z-20261215/scripts/tsmixc.py, role: measurement, note: "出版K2408 kit（tsmi_cv.py・sha256 5fcc589f…）verbatim + tsmixc/tsmxm walk（never-cross xcert・会計単位追加なし）+ part Q（13変種・ペア毎機械検証・pin）・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-xcert-1700z-20261215/output/tsmixc-log.json, role: log, note: "TSMIXC_OK checks=5,244,718 failures=0・part_o/part_p（K2408全pin再現）+part_q（xcert 13変種・fires・fin split・739分解）・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-xcert-1700z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# Never-cross cert bound for non-closed terminations (TSMI-XCERT)

K2408 次課題 (a) の決着。出版 walk の非閉鎖終端
（certified/exhausted）は両側の fin（hi/lo が今後改善不能）
を待つ（try_cert: hi_fin AND lo_fin）=「phase-2 fin 待ち」
で、merged 順序では 739 ペアが fin 待ちすら叶わず
exhausted する（402,256 walk）。本 kit はペアの verdict
（閉じない）が fin より早く確定する場合があることを
cert bound として定式化し、census 内で完全測定する。

## 設計

1. **never-cross cert bound（xcert・computed）**: hp = hi
   が今後到達できる最良（最小）A/B 値 = min(現在の hi,
   現 index の sufMin_pos)（pos 側走査済みで hi 未設定なら
   None = hi 永久未設定）・lp = lo が今後到達できる最良
   （最大）A/B 値 = max(現在の lo, sufMax_neg)（同様）。
   **hp > lp（または None 側あり）なら発火**: 未来の全
   hi 値 >= hp > lp >= 未来の全 lo 値 ゆえ crossing 条件
   （hi <= lo）は二度と成立せず、非閉鎖がその場で
   確定する（term_type = "xcert"）。両側 fin の点では
   hp = hi > lo = lp が成り立つため xcert は both-fin
   条件を厳密に包含し、try_cert 先評価の規約で
   strictly earlier でのみ報告される。
2. **会計と soundness**: xcert は出版の会計点（r4 境界・
   update 直後・side 枯渇）で try_cert の後に評価し、
   会計単位を追加しない（各点は既に 1 bcheck で fin
   評価を被覆しており、出版 walk も hi_fin+lo_fin の
   複数評価を 1 bcheck として計上するのと同一規約）。
   bound は出版 TSM fin と同じ開示済み suffix 配列
   （(dx,dy) の決定論的関数・残り全 listed probe を被覆
   = 全 occupied probe を被覆）の整数交叉比較で、任意
   占有で sound。証明書は (発火時 hi, lo, 両 index) +
   配列で独立検証可能。

## 命題

1. **tsmixc_pos_1 総計 545,589（computed）** = 出版
   tsmi_pos_1 917,356 比 **−371,767（−40.5%）**。merged
   tt 分解: closed 459,977（不変・tsmi closed pin と
   一致・機械検証）・certified 229,271 → **56,595
   （−75.3%）**・exhausted 228,108 → **29,017（−87.3%）**。
   k 曲線は tsmi と同型（k=32 で 742,405）。
2. **tsmxm_merged 総計 523,462 = 新最良単一 sound 順序
   （computed）**: 出版最良単一 tsmi_pos_1 917,356 比
   **−43.0%**・tsm_merged 1,142,463 比 −54.2%・merged
   1,541,607 比 −66.1%。closed 406,255（merged pin
   不変）・certified 333,984 → **71,943（−78.5%）**・
   exhausted 402,224 → **45,264（−88.7%）**。xcert 導入
   後は closed 優位（tsmixc_pos_1 比 −53,722）が非閉鎖
   劣位（+31,595）を上回り、**interleave 族の
   phase-1 depth 優位は merged 順序が逆転する**。
3. **exhausted 739 ペアの早期認証（computed・K2408(a)/
   K2401(d)/K2404(b) の直接回答）**: 全 13 変種で
   734/739 が xcert 発火（残り 5 は try_cert と同点で
   certified 報告・tsmxm では 5 ペアが exhausted）。
   739 上のコスト: tsmixc_pos_1 228,108 → 29,017
   （**saving 199,091 = 87.3%**）・tsmxm_merged
   402,224 → 45,264（**saving 356,960 = 88.7%**）。
   phase-2 fin 待ちに起因する削減余地はほぼ回収。
4. **発火の構造（computed）**: 発火 5,641/28,682 NONE
   ペア（19.7%）・merged tt 別: certified 4,907/4,944 +
   exhausted 734/739 + **closed 0（ペア毎機械検証:
   発火 ⟹ merged 非閉鎖 AND 同変種 tsmi 非閉鎖）**。
   fin split（tsmixc_pos_1）: with_fin 1,170 /
   **before_fin 4,471（79.2%）**——発火の 8 割は「どちら
   の側もまだ fin でない」段階で起こり、never-cross
   bound は fin 待ちの短縮ではなく大半の迂回を実現
   する（phase-2 設計の転換）。
5. **機械検証（computed）**: ペア毎に優越 u_x <= u_ref・
   closed 一致・closed/certified term でのコスト等価・
   certified/exhausted term での extremes 一致・
   発火 ⟹ 非閉鎖（2 経路）。集計 pin: tsmixc closed
   cost == tsmi 同変種 closed pin・tsmxm closed cost ==
   merged closed pin 406,255・739 baseline pin（tsmi
   228,108/変種・tsm_merged 402,224 = PIN_TOT−closed−
   certified 導出）・total 優越・発火数整合・
   merged-closed 発火 0・term 数総和 == 28,682。

## 検証層

- K2408 kit 全 pin を同 run で再現（part O: 34 変種
  totals・tt cost・floors・menus・argmin・exhausted
  739/739・part P: CV 40 設定・fold 分布）。
- TSMIXC_OK checks=5,244,718 failures=0・3 回実行
  byte-identical（run log sha256 673ff261…・JSON sha256
  bcbd22bc…・stderr 空）・~25.5 s/run・決定論的 LCG・
  stdlib のみ・float 不使用・乱数は開示済み固定 seed LCG
  のみ。

## grade と次課題

- grade: 命題 1〜5 は computed 完全測定（229 合成局面・
  開示済み固定 seed LCG）。xcert の soundness は構成証明
  （未来 hi >= hp > lp >= 未来 lo）+ census 全ペア機械
  検証の両方。walk 会計は census への測定で普遍定数では
  ない。実 df-pn 局面への外挿は別課題。
- 意義: (i) K2408(a) に定量回答——exhausted 739 ペアは
  xcert で 87〜89% 削減され、phase-2 fin 待ち設計は
  「fin を待つ」から「crossing 不可能を証明する」へ
  転換するのが正解と確定。(ii) tsmxm_merged 523,462 が
  新最良単一 sound 順序で、coordinator の単一順序候補は
  merged 順序 + xcert に更新される。(iii) 発火の 79% が
   both-fin 前であることから、fin 機構は終端判定には
  過剰であり side 切替（probes 節約）用途に主価値が
  残る。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。K 番号は push 直前スキャンで確認した未使用番号
  （kit docstring の番号は暫定・検証チェーン保持のため
  run 後不変）。
- 次課題: (a) xcert 13 変種を menu/floor/CV 機構へ組み
  込み（xcert 族 floor・per-group メニュー・CV——
  coordinator 表の xcert 版再構築・tsmxm_merged の
  per-group 優越の検証・census 内で測定可能）【→ K2410
  で決着: xc13 floor 440,234 = tsmxm_merged 単一比
  −83,228（−15.9%）。xc13 メニューは全 5 キーで単一を
  下回り（dm2 510,695・dm2_bucket 503,499・g_wk
  508,060）、CV でも粗キー含む全キーで OOS 有効
  （K2408 の粗キー選択楽観の逆転）。xcore3
  （tsmixc_neg_1+tsmixc_pos_1+tsmxm_merged）がほぼ全
  価値を回収し coordinator 表は xcore3 per-group メ
  ニュー（全キー）へ更新。xci12 は全キーで選択楽観で、
  メニュー安定化の主因は tsmxm_merged の支配的勝率】。(b) 発火
  しない残りペアの解剖（tsmixc 42 certified 同点・
  tsmxm 5 exhausted——bound の残り slack の定性・census
  内で測定可能）。(c) 実 df-pn 探索局面での xcert 再
  フィット（mount 必須・K2401(a)/K2403(a)/K2404(c)/
  K2408(b) と統合）。(d) with_fin/before_fin の merged
  tt 別分解と発火 r4 分布（census 内で測定可能）。
