---
id: K2261
title: n11凍結update8計画を閉じる最小のplan-serving worklist拡張は26,757行（再選択参照43,163より16,406行小さい）。帰属は26,742行/258未充足class+15行/10の「行持ち」class（7791は要求57に対し行56で+1行がないと選択が閉じない）
kind: computation
status: computed
topics: [square-outcomes, search-methods, certificates, verification, provenance]
aliases: [n11-plan-ext-scope-0910z]
relations:
- type: depends_on
  target: K2260
  note: 0830Z plan-alignment測定（到達可能性16.0%・290/352未充足）を拡張スコープ測定へ直接拡張
- type: depends_on
  target: K0417
  note: 凍結update8共同計画（要求S5和集合31,859・19 root・選択S4 class 352）
artifacts:
- path: research/experiments/n11-plan-ext-scope-0910z-20261213/README.md
  role: source
  note: 拡張スコープ測定の方法・結果・再現手順
- path: research/experiments/n11-plan-ext-scope-0910z-20261213/scripts/plan_ext_scope.py
  role: verifier
  note: worklist×計画×依存グラフ×0830Z実測setの決定論的join（ピンassert・2回実行byte一致）
- path: research/experiments/n11-plan-ext-scope-0910z-20261213/output/plan-ext-classes.csv
  role: data
  note: 拡張行を必要とする268 class（258未充足+10行持ち）の要求子数・欠損行数・担当root
- path: research/experiments/n11-plan-ext-scope-0910z-20261213/output/plan-ext-per-root.csv
  role: data
  note: 19 root別の拡張コスト（2,391〜5,614行）・選択class内訳・WIN破壊数
- path: research/experiments/n11-plan-align-refresh-1200z-20261218/output/selection-per-class-1015z-combined.csv
  role: data
  note: 352選択class別の選択status（BASE-1015Z-C）。free 32 / closed 0 / win_broken 24 / pending 296
- path: research/experiments/n11-plan-align-refresh-1200z-20261218/output/census-closable-selections.csv
  role: data
  note: 拡張なしで閉じ得るpending選択40 class（2,864 unique到達可能子）の順位表
---

2026-12-13 0910Z、K2260（0830Z plan-alignment）の直接フォローとして、凍結
update8計画を閉じるために必要なplan-serving worklist拡張のスコープを機械測定
した（キット `n11-plan-ext-scope-0910z-20261213`・決定論2回実行byte一致・
ピンは0830Zキットと同一）。

## 主要結果

- **s5_masksのindex→key単射性**: 962,525 indexに重複key 0件。index空間の
  到達可能性とkey空間のそれが一致することが確定し、0830Zのindex空間設定は
  完結した。
- **最小拡張: 26,757行**（要求S5のうち現在worklist行を持たない26,757 keyに
  1行ずつ）。2026-11-29のjoint greedy再選択の記録参照値43,163（要求自体が
  変わる）より**16,406行小さく**、「worklistを拡張して凍結計画を維持」が
  「再選択」をこの軸で支配する。
- **帰属（0830Z読みの精密化）**: 26,757行 = 未充足class由来26,742行/258 class
  ＋**行持ち（served）class由来15行/10 class**（重複0）。後者は「そのclassの
  worklist行が要求子を全て覆っていない」ケースで、**7791（0830Z censusで
  56/56完全plan-alignedと紹介されたqueue class）は要求57に対し行56で、+1行が
  ない限り選択は現在のworklistだけでは閉じない**。他は22095（+4）・21934
  （+3）・5160/11490/12857/13392/14338/16903/22925（各+1）。逆に290未充足
  classのうち32 classは他classの行で要求子が全て到達済み（cross-class被覆）
  で拡張不要。
- **class別コスト**: 268 class・総和26,770行 vs 単一化26,757行（重複率1.000倍
  ・選択class間の要求子はほぼ互いに素）。中央値107行・最大115行（18390・
  24454）。
- **root別拡張コスト**: 2,391行（first=48）〜5,614行（first=4）。WIN破壊済み
  選択はroot 48で6件・root 5と12で各5件・root 49で4件・root 38で3件。
  LOSS完備（要求子すべてLOSS実測）の選択は**0件**（まだどの選択classも
  閉じていない）。
- **累積被覆曲線**（安いroot順）: 最初の10 rootで17,527行（65.5%）。root 3
  と4は+0行（未到達keyは他rootの拡張と完全共有）。最後の5 rootの合計追加は
  534行のみ。root別の拡張はrootごとほぼ加法的だが、末尾で共有が強い。

## 2026-12-18 1200Z refresh（`n11-plan-align-refresh-1200z-20261218`・K2260 refresh節参照）

1015z台帳（INDET 0）取り込み後の選択status再測定。選択statusは選択classの
属性（同一classの全third手群は同じstatus）:

- **win_broken 107 group / 24 class**（0830Z比 +10 group: root 24 +4・
  root 38/48/49 +2ずつ）。root別破壊数は 48:15・12:13・5:11・38:10・
  24/49:9・16:7 に増加。
- **closed は引き続き 0**（非free 320 class中）。凍結計画の選択は
  1つも閉じておらず、破壊のみが進行。
- **拡張なしで閉じ得るpending選択は40 class / 188 group / 2,864 unique
  未測定子**（すべてworklist到達可能。head: 327:107・33260:103・
  11009:102・25956:102・25218:100・34117:100…）。残る256 pending classは
  構造的に未到達子を持ち本項の拡張待ち。40 classを全部閉じても
  1,844 pending groupが残る。
- 再選択参照値43,163はall_loss_full 7 class（すべて計画選択外）と
  破壊107件より前の値であり、現データでの再選択コスティング再実行が
  次の自然な測定（選択肢集合は3ピン成果物からは導出不可）。

## 解釈上の注意

- 「実測」はbattery/ledger coverageであって正準chain採用ではなく、WIN破壊数は
  選択の再選択必要性の目安であって計画の反証ではない。verdict不消費。
- 26,757行は「凍結計画を完全到達可能にする」ための構造的最小値であって、
  計画が閉じること（全要求子のLOSS実測）を保証しない。
- 測定時点: 2026-12-13 0910Z（0830Z census実測setベース）。worklist再構築時は
  本項の数値は過去の測定値となる（statusはcomputedのまま残す）。
  1200Z refreshの測定時点は1015z台帳（2026-12-18）。

標準11x11空盤と19個の中央応手rootはすべてUNKNOWNのまま。
