---
id: K2260
title: n11プローブworklistは凍結update8計画の要求S5の16.0%のみをカバー（26,757件は構造的に未到達、計画選択352 class中290がworklist未充足）
kind: computation
status: computed
topics: [square-outcomes, search-methods, certificates, verification, provenance]
aliases: [n11-plan-alignment-0830z]
relations:
- type: depends_on
  target: K0417
  note: 凍結update8共同計画（要求S5和集合31,859・19 root・2,261 third手・選択S4 class 352）
- type: depends_on
  target: K0424
  note: 層別計画とS5終局verdict（WIN子は選択破壊として扱う規則の由来）
artifacts:
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/README.md
  role: source
  note: 第11回coverage census + 新規plan-alignment測定の方法・結果・再現手順
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/scripts/plan_align.py
  role: verifier
  note: worklist×計画×依存グラフ×実測setの機械検証join（index空間検証込み、決定論的）
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/output/plan-align-summary.txt
  role: data
  note: 到達可能性5,102/31,859・進捗L516/W288/I2・注意書き
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/output/plan-align-per-root.csv
  role: data
  note: 19 root別の要求・到達可能・実測（和集合==Rの厳密帰属）
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/output/plan-align-queue.csv
  role: data
  note: plan-required未測定行によるclass順位（679 class、上位はactive window外）
- path: research/experiments/n11-coverage-census-planalign-0830z-20261213/output/plan-align-classes.csv
  role: data
  note: 789 serving class別のplan-required行・実測・secured
- path: research/experiments/n11-plan-align-refresh-1200z-20261218/README.md
  role: source
  note: 1015z台帳版refresh（第5回台帳・INDET 0）の方法・結果・再現手順
- path: research/experiments/n11-plan-align-refresh-1200z-20261218/scripts/plan_align_refresh.py
  role: verifier
  note: 12-13版とコード非共有の再実装。3測定basis（0830Z再現・1015z台帳単独・併合）+ 選択status測定。全入力pin assert・2回実行byte一致
- path: research/experiments/n11-plan-align-refresh-1200z-20261218/output/plan-align-refresh-summary.txt
  role: data
  note: 進捗L607/W311/I0/未測定4,184（併合basis）・選択status free122/closed0/win_broken107/pending2,032
- path: research/experiments/n11-plan-align-refresh-1200z-20261218/output/census-closable-selections.csv
  role: data
  note: 未測定要求子がすべてworklist到達可能なpending選択40 class（2,864 unique子）の順位表
---

2026-12-13 0830Z plan-align census（第11回）で初めて機械検証された、
凍結update8共同計画（K0417、要求S5和集合31,859）とプローブworklist
（789 serving class・63,758行・59,962 key）の整合性測定。

## 主要結果

- **index空間**: worklistのs5_index列と計画のrequired_new_s5は
  どちらも依存グラフのs5_masks表（962,525）へのindexである。
  63,758行すべてで s5_index -> s5_masks -> "lo:hi" が行自身のkeyと
  一致（不一致0）。計画側31,859 indexはすべてs4_cost親を持つ（孤立0）。
- **到達可能性**: 計画要求S5のうちworklist行を持つのは
  **5,102/31,859（16.0%）**。残る**26,757（84.0%）はworklist行を持たず、
  現行census lane programでは測定不能**。計画が選択した352個のS4 classの
  うちworklistのserving classは62のみ、**290 classが未充足**。
  worklist全体を完走しても凍結計画は閉じない。計画laneを進めるには
  (a) 未充足290 classの子を含むplan-serving worklist拡張、または
  (b) 要求集合そのものを変える再選択refresh が構造的に必要。
- **到達可能部分の進捗**（0830Z census実測set、adoption-pending生実測を
  含む。verdict不消費）: LOSS 516 / WIN 288（選択破壊） / INDET 2 /
  未測定 4,296。正準（採用済みのみ）の参照点は2026-11-29 refreshの
  remaining_now 31,321（resolved 310）。
- **root別**（厳密帰属: 19 root別要求和集合のunion == R）: 要求は
  first=38の3,024からfirst=1の6,146まで。実測が進んでいるのは
  first=48（278: L169/W109）・first=5（228）・first=12（167）。
  未進展はfirst=3（0）・first=1（13）・first=26（19）。
  WIN集中（新規実測なしでも再選択が必要）: first=36/48/12/25/24/49。
- **plan-aligned queue**: plan-required未測定行の多いclass順位は
  327（107）・33260（103）・11009（102）・25956（102）…（679 class）。
  上位はすべて計画選択classかつ93-100% plan-requiredだが、
  probe_order 45k-60k に位置しcensus active window（1..2165）の外。
- **census queueとの整合**: 現行closeout queue頭のうち
  4137（56/56）・8816（56/56）・7948（57/57）・7791（56/56）は
  完全plan-required（同一コストで計画も進む）。20423・4725・8247・6239
  は1-2/56のみ（class closure・free class確保が価値）。

## 2026-12-18 1200Z refresh（1015z台帳版・`n11-plan-align-refresh-1200z-20261218`）

第5回台帳refresh（1015z・INDET 0・rows 3,224）を取り込んだ再測定。
12-13版とコード非共有の再実装で、BASE-0830Z（12-13 census実測setの
再構成）が本項目の全出版値を正確に再現（rows 3,296 / keys 3,078 /
L516/W288/I2/未測定4,296 / serving-class cut 747-32-74）したうえで、
新basis（12-13 raw snapshot + 170th/180th + 1015z台帳）で測定:

- **進捗（到達可能5,102 key）**: **LOSS 607 / WIN 311 / INDET 0 /
  未測定 4,184**（12-13比 LOSS +91・WIN +23・INDET消滅）。
  台帳単独basisでは L589/W268/I0/4,245。
- **選択status（新規測定・K2261系の更新）**: 2,261 third手群 =
  free 122（== free_thirds）/ **closed 0** / **win_broken 107**
  （12-13比 +10: root 24 +4・root 38/48/49 +2ずつ）/
  pending 2,032。選択class単位では free 32 / closed 0 /
  win_broken 24 / pending 296（served 45・unserved 251）。
  **凍結計画の選択は1つも閉じていない**。
- **census-closable pending選択**: 未測定要求子がすべてworklist
  到達可能なpending選択は **40 class / 188 group / 2,864 unique子**
  （head: 327:107・33260:103・11009:102・25956:102…）。
  現行lane programが凍結計画を進められるのはこの40 classのみ。
- **class-health cross**: all_loss_full 7 class（1016, 10237, 10968,
  11779, 19299, 20417, 23482）は **0/7 が計画選択**。census closeout
  の確保classは凍結計画の外側で、laneの閉鎖は再選択通貨になるだけで
  凍結計画を直接進めない。served選択62 class中16 classがwin_hitで、
  16 ⊆ 24 win_broken（class level破壊の追加死なし）。
- **raw-vs-ledger residue**: 12-13 raw snapshotの466行が1015z台帳に
  不在（L355/W102/I9）・plan-requiredでは61 key（L18/W43）が台帳
  basis外。+10破壊のうち8件はraw-only WIN由来。
- 2回実行byte一致。X-A（class-health 789 class再現）・X-B（per-root
  19 root再現）・X-C1..C4（12-13出版値再現）・X-D（conflict 0）PASS。

## 解釈上の注意

- 「実測」はbattery/ledger coverageであり正準chain採用ではない
  （楽観上界）。WINは選択破壊だが計画は再選択で回避可能（plan-fatal
  ではない）。closeout queue（free class確保・再選択通貨）と
  plan-aligned queue（凍結計画の要求測定）は別目的の順位であり、
  2026-11-29時点のjoint greedy再選択は43,163 > 31,859で現状は
  凍結計画の方が安い。
- 測定時点: 2026-12-13 0830Z census（measured keys 3,078/59,962、
  row-secured 58 class、競合0）。worklistが再構築された場合は
  本項の数値は過去の測定値となる（statusはcomputedのまま残す）。
  1200Z refreshの測定時点は1015z台帳（2026-12-18）。

標準11x11空盤と19個の中央応手rootはすべてUNKNOWNのまま。
