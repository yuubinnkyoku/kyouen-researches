---
id: K1842
title: 2×b×m decide の V4 等長変換軌道削減 (x 反転・y 鏡映): 代表元 47/92 で T=28 決定可能・decide_2bm_v5 (SYM_REDUCE)・(2,6,6) T=20 較正で v4/v3 出版値と完全一致・カタログ不変性 3 箱機械検証
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, decision-procedure, symmetry-reduction, isometry-orbit, resumable-search]
aliases: [v5 symmetry reduction, V4 isometry orbit reduction, orbit representatives decide, SYM_REDUCE]
relations:
- type: extends
  target: K1788
  note: decide v4 (resumable chunk) に arrangement 軌道スキップを追加した v5。探索空間・補題・カウンタは v4 と同一 (SYM_REDUCE 未設定時は挙動が v4 と完全一致)。
- type: depends_on
  target: K1755
  note: 予算定理 (v5 の前提補題は v4 と同一)。
- type: depends_on
  target: K1759
  note: 全 3 軸対和補題 (v4 と同一)。
- type: related
  target: K1787
  note: b=7 列 worklist (T28_279 等) の実探索分母を半減させる。v3→v4→v5 の系統。
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/decide_2bm_v5.js
  role: verifier
  note: v4 + SYM_REDUCE=1 (既定 OFF)。主ループ前に arrangements() を純再列挙して kept ベクトル→yield 番号の写像を構築し、各 kept arrangement の V4 軌道 {v, sigma v, rho v, sigma rho v} の kept 成員の最小 yield 番号を代表元とする。代表元でない kept arrangement はスキップ (symmetry_skipped カウンタ・state 互換フィールド追加)。SYM_REDUCE 未設定なら v4 と挙動が同一。
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/symmetry_orbits.js
  role: verifier
  note: v4 の arrangements() ジェネレータと kept 判定 (arr >= sigma(arr) 辞書式) の正確な複製。box(2,b,m) と T に対し total_yields / kept / orbit representatives / fixed-self orbits / kept-pair orbits を純列挙で確定し、--first N で先頭 N yield の役割 (REPRESENTATIVE / SYMMETRY_SKIPPED(rep@k) / XSWAP_SKIPPED) を列出力する。
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/catalog_isometry_check.js
  role: verifier
  note: カタログの等長変換不変性検査 (fail-closed)。点 id = x + 2(y + bz) を (x,y,z) に復号し、x 反転・y 鏡映・その合成・z 鏡映の全単射性と、全 quad の像がカタログに過不足なく入ることを検査。(2,7,9): 42,279 quads・(2,7,10): 56,225・(2,6,6): 8,596 がすべて不変 (0 欠損・0 余分)。
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/verify_sym_calibration.js
  role: verifier
  note: 同一 (catalog, T) の v4 全走 FLUSH と v5 SYM FLUSH の交叉検証。V1: v5 witness はすべて v4 witness。V2: 各 v5 witness w に対し h(w) (h = rho または sigma.rho のうち軌道の もう一方の kept arrangement へ写すもの) は v4 witness。V3: v4 witness 集合 == v5 witness 集合とその h 像の合併 (完全一致)。V4: witness の arrangement はすべて kept。fail-closed。
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cal_v5_nosym_2_6_6_T20.json
  role: data
  note: v5 SYM 未設定の (2,6,6) T=20 完走: 出版 v3 レポート (cal_2_6_6_T20_v3.json) と全カウンタ・解数・by_type が完全一致 (6699/3357/485874/407944/453912・8 解・{222222221111:4, 222222222110:0, 322222211111:4})。v5 の非対称モードが v4/v3 と同一である較正。
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cal_v5_sym_2_6_6_T20.json
  role: data
  note: v5 SYM_REDUCE=1 の (2,6,6) T=20 完走: kept=3357・orbit_representatives=1686 (symmetry_orbits.js と一致)・processed=1686・skipped_by_symmetry=1671・4 解 (代表元のみ)。wall は CPU 競合あり (T28_279 driver と並走)。
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cal_v5_sym_2_6_6_T20_verify.json
  role: data
  note: 交叉検証 ALL PASS: v4 の 8 witness = v5 の 4 witness + その h 像 4 の完全一致 (V1-V4 すべて true・fails 0)。flush 証跡は cal_v5_2_6_6_T20_flush_v4.jsonl (8 行) と cal_v5_2_6_6_T20_flush_v5.jsonl (4 行)。
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/orbits_2_7_9_T28.json
  role: data
  note: (2,7,9) T=28 の軌道構造: total_yields=183・kept=92・representatives=47 (fixed-self 2 [all-2s 型と (3,10)/(10,3) 型]・kept-pair 45)。先頭 10 yield はすべて REPRESENTATIVE (既処理 8 yield に冗長なし)。
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/orbits_queue_summary.json
  role: data
  note: 主要ターゲットの軌道数一覧: (2,7,8) T26: 2058→1036・(2,7,8) T25: 47320→23704・(2,7,9) T27: 10654→5346・(2,7,9) T28: 92→47・(2,7,10) T29: 553→280・(2,6,10) T26: 1026→516・(2,6,6) T20: 3357→1686・(2,5,10) T23: 690→350 (最後は本項では未走)。
- path: research/log/2026-12-08-dimcirc-worklist-round14-v5-symmetry-reduction.md
  role: log
  note: 発見順・較正・driver 切替・(2,7,10) T=29 arrangement 1 の重さ実測 (sliceConfigs 単独で 550s+ 未完) の記録。
scope: >-
  共円 4 点ゲーム 3D 箱 B(2,b,m) の decide 探索 (decide_2bm v1-v5 系統) に対する
  arrangement 軌道対称性: 箱の等長変換群 <x 反転, y 鏡映> (V4) が禁止カタログと
  arrangement 空間を保ち、解数が軌道上で一定であること、v4 の kept 集合では各
  軌道の kept 成員がちょうど 2 (自己対称軌道は 1) であること、よって代表元のみの
  0 解結果が全 arrangement の 0 解を含意すること。v5 ツール (SYM_REDUCE)・
  (2,6,6) T=20 較正・カタログ不変性 3 箱機械検証・主要ターゲットの代表元数確定。
---

## 命題

1. **等長変換補題 (全称)**: B(2,b,m) の等長変換 (x 反転 sigma: (x,y,z) -> (1-x,y,z)、
   y 鏡映 rho: (x,y,z) -> (x,b-1-y,z)、およびそれらの合成) は円・直線を円・直線に
   写す。ゆえに禁止 4 点組カタログは不変であり、安全集合の全体はこれらの写像で
   不変である。行集合 (row-count arrangement) への誘導作用において、各 arrangement
   A の解集合は g(A) の解集合の g 像と一致する (解数は軌道上で一定)。
2. **kept 集合の軌道構造 (全称)**: v4 の kept 判定 (x-swapped 辞書式標準化) により
   kept 集合は各 sigma 対からちょうど 1 つを含む。V4 軌道 (サイズ 4・自己対称時は
   2 以下) の kept 成員はちょうど 2 (all-2s 型・y ブロック回文型などの自己対称
   arrangement では 1)。よって代表元 (軌道の kept 成員のうち最小 yield 番号のもの)
   のみを走れば、代表元の 0 解は全 arrangement の 0 解を含意する (スキップした
   成員の解は代表元の解の等長変換像)。
3. **実測削減 (有限確定値)**: (2,7,9) T=28: 92 kept → **47 代表元** (固定 2・
   対 45)。(2,7,8) T=26: 2058→1036。(2,7,8) T=25: 47320→23704。(2,7,9) T=27:
   10654→5346。(2,7,10) T=29: 553→280。(2,6,10) T=26: 1026→516。
   (2,6,6) T=20: 3357→1686。(2,5,10) T=23: 690→350。
4. **decide_2bm_v5 (ツール・較正)**: SYM_REDUCE=1 で代表元のみを走る。較正
   (2,6,6) T=20: (a) SYM 未設定の完走が出版 v3 レポートと全カウンタ・解数・
   by_type で完全一致 (8 解)。(b) SYM_REDUCE=1 の完走は kept=3357・代表元 1686
   (symmetry_orbits.js と一致)・代表元側の 4 解。(c) 交叉検証: v4 全 8 witness =
   v5 の 4 witness + 鏡映像 4 の完全一致 (V1-V4 ALL PASS)。state 形式は v4 と
   互換 (yielded prefix resume・v4 が処理済みの kept arrangement はその軌道の
   被覆として有効・symmetry_skipped フィールド追加は v4 にとって未知フィールド
   で無害)。

## 判断規則への接続

- T28_279 は 47 代表元の 0 解で K_circ(2,7,9) <= 27 が確定する (92 不要)。
- T26_278 は 1036 代表元で K_circ(2,7,8) in {24,25} / =26 判定が可能。
- census (全解計数) には対称性削減は使えない (解の総数が必要なため v4 のまま)。

## 解釈境界

- 補題 1・2 は全称 (等長変換が円・直線を保つことは幾何的自明・カタログ不変性は
  3 箱で機械検証済みだが全箱での機械検証は代表元走行時に各カタログで実施する)。
- 削減値は有限確定 (純列挙)。実測の速度比は本項では主張しない (arrangement
  ごとの重さが一様でないため)。
- v5 の SYM_REDUCE は解の「存在」決定のみに正当化され、解数の完全な計数
  (census) には使用しない。
