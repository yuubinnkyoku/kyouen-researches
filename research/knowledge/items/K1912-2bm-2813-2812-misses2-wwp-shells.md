---
id: K1912
title: (2,8,13) T=34/T=35・(2,8,12) T=33/T=34 の misses-2 (2del+Kadd 純粋シェル) 完全排除を W・W' 側に拡張 — W→34 95,282 候補・W'→34 406,186 候補・W33→35 3,491・W→35 14,877・W'→35 105,718・(2,8,12) W→33 39,174・W'→33 136,315・W→34 7,755・W'→34 55,240、すべて safe 0 — よって (2,8,13) の安全な 34/35 点集合は W・W'・W33 の各 ≥ 3 点を欠き（K1908 と合わせ T=34 は 3 witness で ≥3 に統一）、(2,8,12) の安全な 33/34 点集合は W と W' の各 ≥ 3 点を欠く（K1909 の新 33点 witness は |W∖S|=29・|W'∖S|=26 で事後整合・非循環）・実装は K1908 の 12 純粋 viol=1 候補と 12/12 完全一致 + catalog-free Fraction 交叉検査 9/9 一致
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, b8-row, local-exclusion, edit-neighborhood, witness-rigidity, sum2-saturation]
aliases: [misses-2 shell W Wp extension, 2del+Kadd pure enumeration, witness distance 3]
relations:
- type: related
  target: K1908
  note: 同一セッションの前半成果（W33 の misses-2 (2del+3add) T=34 シェル）。本項目は W・W'・T=35・(2,8,12) 側への拡張。検証 run（w33_34_val）は K1908 の純粋 viol=1 候補 12 個を 12/12 再現
- type: related
  target: K1905
  note: misses-0/1 シェル（(0del+Kadd)/(1del+Kadd)）の出版済み完全排除。本項目の純粋 misses-2 列挙と合わせて misses ≤ 2 がすべて排除され ≥3 に強化
- type: related
  target: K1901
  note: base witness 3つ（W・W'・W33）の定義と (0del) シェル
- type: related
  target: K1909
  note: r35f が本シェル列挙と独立に発見した (2,8,12) の 33点 witness。本項目の T=33 排除（W/W' 各 ≥3 欠く）は witness 発見前に計算済みで、witness は |W∖S|=29・|W'∖S|=26 で事後整合（非循環）
- type: depends_on
  target: K1755
  note: 必要条件（行サイズ ≤ 3・全行 pair-sum distinct ⊆ [1, 2m−3]）が DFS の枝刈り。安全集合は必要条件を必ず満たすので過剰除去なし
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_2d4a_W_34.json
  role: data
  note: B(2,8,13) W→34 (2del+4add 純粋) 496/496 対・95,282 候補・safe 0・min viol=1（viol=1 が 12・viol=2 が 35）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_2d4a_Wb_34.json
  role: data
  note: B(2,8,13) W'→34 (2del+4add) 496/496・406,186 候補・safe 0・min viol=2（viol=2 は全候補中ちょうど 1 つ）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_2d4a_W33_35.json
  role: data
  note: B(2,8,13) W33→35 (2del+4add) 528/528・3,491 候補・safe 0・min viol=5
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_2d4a_W_35.json
  role: data
  note: B(2,8,13) W→35 (2del+5add) 496/496・14,877 候補・safe 0・min viol=5
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_2d4a_Wb_35.json
  role: data
  note: B(2,8,13) W'→35 (2del+5add) 496/496・105,718 候補・safe 0・min viol=5
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_2d4a_W12_33.json
  role: data
  note: B(2,8,12) W→33 (2del+3add) 496/496・39,174 候補・safe 0・min viol=1（viol=1 が 5・viol=2 が 2）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_2d4a_Wb12_33.json
  role: data
  note: B(2,8,12) W'→33 (2del+3add) 496/496・136,315 候補・safe 0・min viol=2
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_2d4a_W12_34.json
  role: data
  note: B(2,8,12) W→34 (2del+4add) 496/496・7,755 候補・safe 0・min viol=3
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_2d4a_Wb12_34.json
  role: data
  note: B(2,8,12) W'→34 (2del+4add) 496/496・55,240 候補・safe 0・min viol=5
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_2d4a_w33_34_val.json
  role: verifier
  note: 実装検証 run（W33→34 純粋 2del+3add・25,584 候補・safe 0・min viol=1）。viol=1 候補が K1908 [misses2_viol1_candidates.json] の 12 個と 12/12 完全一致・過不足なし
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/xcheck_catalogfree_summary.json
  role: verifier
  note: catalog-free Fraction 交叉検査（witness_check.py・C(n,4) 全組）9/9 一致 — 各シェルの min-viol/dump 候補の違反計数が JS catalog violOf と完全一致（1,2,1,5,2,5,1,2,3）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/dist_check_2812_33sa.json
  role: verifier
  note: K1909 の新 33点 witness との事後整合（|W∖S|=29・|W'∖S|=26 ≥ 3・非循環）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sa_2813_34_r37_results.json
  role: data
  note: T=34 SA 計 6 run（warm W33 系 3・cold 1・misses-2 warm 2）すべて found=false best=1・flush なし（ヒューリスティック）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/enum_2del4add_2813.js
  role: code
  note: 汎用 misses-2 純粋シェル列挙器（base witness・target・catalog を引数指定・K1755 枝刈り DFS・pair 単位 JSONL flush・resume 対応・viol ≤ 2 dump 採取）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/mk_xcheck.js
  role: code
  note: 交叉検査候補再構成器（dump からの候補抽出 + dump 閾値外の min-viol 候補の再導出）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/check_base_safe_2813.js
  role: code
  note: base witness の catalog 違反 0・Sum2 clean・行構造の検証器
- path: research/log/2026-12-08-dimcirc-round37-2813-misses2-shell.md
  role: log
  note: 経緯（K1908 出版 → W/W' 拡張 → T=35 → (2,8,12) → K1909 発見の受け止め → 交叉検査 → wave 3 SA 完走）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=8 列の局所構造。
  既知 witness（W・W'・W33）のまわりの misses-2 編集近傍をすべて列挙
  して排除し、安全な T 点集合（T=34/35 (m=13)・T=33/34 (m=12)）は
  いずれの既知 witness とも ≥ 3 点離れることを証明。11×11 空盤・
  19 roots には影響しない。
---

## 結果

**misses-2 純粋シェル完全排除（完全列挙）**: base から 2点除去して
K = T−(|base|−2) 点を catalog∖base から追加する（除去点の再追加を
含まない純粋シェル）すべての状態のうち K1755 必要条件（行サイズ
≤ 3・全行 pair-sum distinct ⊆ [1, 2m−3]）を満たすものを完全列挙し、
全候補が catalog 違反 ≥ 1（safe 0）:

| base | 盤 | シェル | 目標 | 除去対 | 候補 | safe | min viol |
|---|---|---|---|---|---|---|---|
| W | B(2,8,13) | 2del+4add | 34 | 496/496 | 95,282 | 0 | 1（12個） |
| W' | B(2,8,13) | 2del+4add | 34 | 496/496 | 406,186 | 0 | 2（1個） |
| W33 | B(2,8,13) | 2del+4add | 35 | 528/528 | 3,491 | 0 | 5 |
| W | B(2,8,13) | 2del+5add | 35 | 496/496 | 14,877 | 0 | 5 |
| W' | B(2,8,13) | 2del+5add | 35 | 496/496 | 105,718 | 0 | 5 |
| W | B(2,8,12) | 2del+3add | 33 | 496/496 | 39,174 | 0 | 1（5個） |
| W' | B(2,8,12) | 2del+3add | 33 | 496/496 | 136,315 | 0 | 2 |
| W | B(2,8,12) | 2del+4add | 34 | 496/496 | 7,755 | 0 | 3 |
| W' | B(2,8,12) | 2del+4add | 34 | 496/496 | 55,240 | 0 | 5 |

### 帰結（厳密）

- **(2,8,13) T=34**: 安全な 34点集合は W33 の ≥ 3 点 [K1908] に加え
  W の ≥ 3 点・W' の ≥ 3 点を欠く（3 witness で ≥3 に統一。
  K1905 の misses-0/1 排除と本項目の misses-2 排除の合わせ技）。
- **(2,8,13) T=35**: 安全な 35点集合は W33・W・W' の各 ≥ 3 点を欠く
  （K1905 の ≥2 から強化）。
- **(2,8,12) T=33**: 安全な 33点集合は W と W' の各 ≥ 3 点を欠く。
  セルは {33..34} [K1909]。K1909 の SA 発見 witness S は
  |W∖S|=29・|W'∖S|=26 で本排除と事後整合（witness は列挙完了後に
  知った・非循環）。
- **(2,8,12) T=34**: 安全な 34点集合は W と W' の各 ≥ 3 点を欠く。
  K1909 の新 witness は B(2,8,12) 内で cap 34 まで完全不活性
  [K1909] なので、T=34 は「3 witness のどの近傍にもない」集合のみ
  が残る。

### 列挙の完全性と実装

- 枝刈りは K1755 必要条件のみ（安全集合は必要条件を必ず満たすの
  で過剰除去なし）。純粋シェル（再追加なし）は misses-0/1 が
  K1901/K1905 で出版済みであるため、misses ≤ 2 の全範囲をカバー。
- base はすべて catalog 違反 0・Sum2 clean（check_base_safe_2813.js:
  W viol=0 maxRow=3 sums 19、W' viol=0 maxRow=2 sums 16、W33 viol=0
  maxRow=3 sums 20、U=23）。違反計数は追加点を含む quad のみ走査
  （base は safe・除去点を含む quad は 4 点揃わない）。
- **K1908 との実装一致**: 検証 run（W33→34 純粋 2del+3add・25,584
  候補・safe 0・min viol=1）の viol=1 候補は K1908 の純粋 misses-2
  候補 12 個と 12/12 完全一致・過不足なし
  （enum_2d4a_w33_34_val.*）。
- **catalog-free 交叉検査 9/9**: 各シェルの min-viol/dump 候補
  9 個（B(2,8,13) 6 個・B(2,8,12) 3 個・サイズ 33–35）を
  witness_check.py（Fraction 完全幾何・C(n,4) 全組・catalog 不使用）
  で再計数し、JS catalog violOf と全一致（1,2,1,5,2,5,1,2,3）
  （xcheck_catalogfree_summary.json）。
- ペア単位の JSONL flush・resume 対応。セッション中の環境リセット
  （21:44Z・実行中プロセス消失）で W12_33/Wb12_33 は 325/191 対から
  resume して完走（集計は JSONL から再計算・重複なし）。
- catalog は r28 で C(208,4)/C(192,4) 全 4-subset 双方向照合 PASS 済み。

### 観察（ヒューリスティック・非主張）

- W' は全シェルで W より剛性が高い（W'→34 は 406,186 候補中
  viol=2 が 1 つのみ・W→34 は viol=1 が 12 個）。K1905 の
  1del シェル（W' best viol=3 vs W best viol=1）と同傾向。
- T=35 は 3 witness とも min viol ≥ 5 で、T=34（min viol=1）より
  局所障壁が一段高い。
- T=34 SA 計 6 run（warm W33 系 3・cold 1・misses-2 warm 2・
  seed 777/31337/20251208/424242/777001/777002・8–12M iters）は
  すべて best=1 で viol=1 障壁に到達し不発（sa_2813_34_r37_results.json）。
  厳密シェルとヒューリスティックの両面で T=34 近傍は硬い。
  K=33 仮説を支持するが非証明（セル {33..35} 維持）。

## エピステミック状態

- 上記の帰結は列挙スコープ内で完全・厳密。T=34/35/33 全体の
  非存在は主張しない（(2,8,13) {33..35}・(2,8,12) {33..34} [K1909]
  維持）。
- witness が存在する場合は既知 3 witness のいずれからも ≥ 3 点
  離れている必要がある（T=34 は 3 witness・T=35 は 3 witness・
  (2,8,12) T=33/34 は W/W' の 2 witness）。
- SA 陰性はヒューリスティック・非証明。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。