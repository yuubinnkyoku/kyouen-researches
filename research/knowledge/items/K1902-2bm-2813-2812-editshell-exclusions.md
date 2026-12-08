---
id: K1902
title: (2,8,13) T=34/T=35・(2,8,12) T=33/T=34 の編集シェル完全排除 — 既知 3 witness（W・W'・W33 [K1901]）のまわりの (1除去+K追加) シェルを完全列挙し、W33→34 は 362 候補・W33→35 は 36 候補・W→34 は 1,258 候補・W'→34 は 5,238 候補・W→35 は 193 候補・W'→35 は 1,860 候補・(2,8,12) W→33 は 530 候補・W'→33 は 1,629 候補、すべて違反 ≥ 1（safe 0）— よって (2,8,13) の安全な 34/35 点集合は W・W'・W33 の各 ≥ 2 点を欠き、(2,8,12) の安全な 33/34 点集合は W と W' の ≥ 2 点ずつを欠く（K=2 シェルは2実装完全一致・K=3/4 シェルは K=2 で交叉検証済みの単一実装・開示）
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, b8-row, local-exclusion, edit-neighborhood, sum2-saturation, witness-rigidity]
aliases: [2813 2812 edit shell exclusion, surgery enumeration K extensions, witness distance]
relations:
- type: related
  target: K1901
  note: 本項目の base witness 3つ（W・W'・W33）と (0del+1add)/(0del+2add) シェルは K1901 で出版済み。本項目は (1del+Kadd) シェルに拡張
- type: related
  target: K1898
  note: 同じ手術列挙手法の b=8 m=12/13 適用。(2,7,19) T=38 では 6 状態だったものが b=8 では数百〜数千規模
- type: depends_on
  target: K1755
  note: 必要条件（行サイズ ≤ 3・全行 pair-sum distinct ⊆ [1, 2m−3]）が列挙の枝刈り。安全集合は必要条件を必ず満たすので過剰除去なし
- type: related
  target: K1857
  note: (2,8,12) の結果は cross-m 単調性で m ≥ 12 の b=8 列にも波及（埋め込みで safe 性保存）
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/surgery_2813_W33_34.json
  role: data
  note: W33→34 (1del+2add) 362 候補・safe 0・best viol=1 が 4つ（slim 形式: removed/added/violated・witness は base∖removed∪added で再構成可能）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/surgery_2813_W33_35.json
  role: data
  note: W33→35 (1del+3add) 36 候補・safe 0・best viol=4
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/surgery_2813_W_34.json
  role: data
  note: W→34 (1del+3add) 1,258 候補・safe 0・best viol=1 が 4つ
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/surgery_2813_Wb_34.json
  role: data
  note: W'→34 (1del+3add) 5,238 候補・safe 0・best viol=3
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/surgery_2813_W_35.json
  role: data
  note: W→35 (1del+4add) 193 候補・safe 0・best viol=4
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/surgery_2813_Wb_35.json
  role: data
  note: W'→35 (1del+4add) 1,860 候補・safe 0・best viol=5
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/surgery_2812_W_33.json
  role: data
  note: B(2,8,12) W→33 (1del+2add) 530 候補・safe 0・best viol=1 が 2つ
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/surgery_2812_Wb_33.json
  role: data
  note: B(2,8,12) W'→33 (1del+2add) 1,629 候補・safe 0・best viol=2
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/surgery_crosscheck_2813.json
  role: verifier
  note: 2実装（surgery_ext_2813.js 平型ループ・surgery_ext_k.js 再帰型）の K=2 シェル完全一致記録（W33→34 362/362・W12→33 530/530・Wb12→33 1,629/1,629・集合一致）と K=3 単一実装の開示
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/surgery_ext_2813.js
  role: code
  note: K=2 手術列挙器（1除去+2追加・K1755 必要条件フィルタ・quadIdx 違反計数）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/surgery_ext_k.js
  role: code
  note: 一般 K 手術列挙器（再帰型・K=2 で平型と完全一致を検証済み）
- path: research/log/2026-12-08-dimcirc-round35d-2813-2812-editshell-exclusions.md
  role: log
  note: 経緯（W33 手術 → K 一般化 → (2,8,12) 適用 → 交叉検証 → viol=1 warm start からの SA 継続）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=8 列 m=12/m=13
  セルの局所構造結果。既知 3 witness の編集近傍（≤1 除去・必要な
  追加）を完全に列挙し、T=34/35（m=13）・T=33/34（m=12）の witness
  が存在する場合はすべて既知 witness から ≥ 2 点の距離があることを
  証明。11×11 空盤・19 roots には影響しない。
---

## 結果

**編集シェル完全排除（完全列挙）**: base から 1点除去して K 点追加
（K = 必要数）して目標サイズに至るすべての状態のうち K1755 必要条件
（行サイズ ≤ 3・全行 pair-sum distinct ⊆ [1, 2m−3]）を満たすものを
完全列挙し、全候補が catalog 違反 ≥ 1（safe 0）:

| base | 盤 | シェル | 目標 | 候補 | safe | best viol |
|---|---|---|---|---|---|---|
| W33 | B(2,8,13) | 1del+2add | 34 | 362 | 0 | 1（4つ） |
| W33 | B(2,8,13) | 1del+3add | 35 | 36 | 0 | 4 |
| W | B(2,8,13) | 1del+3add | 34 | 1,258 | 0 | 1（4つ） |
| W' | B(2,8,13) | 1del+3add | 34 | 5,238 | 0 | 3 |
| W | B(2,8,13) | 1del+4add | 35 | 193 | 0 | 4 |
| W' | B(2,8,13) | 1del+4add | 35 | 1,860 | 0 | 5 |
| W | B(2,8,12) | 1del+2add | 33 | 530 | 0 | 1（2つ） |
| W' | B(2,8,12) | 1del+2add | 33 | 1,629 | 0 | 2 |

（(0del+1add)/(0del+2add) シェルは K1901 出版済み: W 7/9・W' 13/34・
W33 3 候補・safe は W の 201 のみ。）

### 帰結（厳密）

- **(2,8,13) T=34**: 安全な 34点集合は W33 の ≥ 2 点を欠く
  （0del+1add 3 候補 [K1901] と 1del+2add 362 候補で misses-0/1 を
  排除）。同様に W の ≥ 2 点（0del+2add 9 [K1901] + 1del+3add 1,258）・
  W' の ≥ 2 点（34 + 5,238）を欠く。
- **(2,8,13) T=35**: 安全な 35点集合は W・W'・W33 の各 ≥ 2 点を欠く
  （W33: misses-0 は W の 35-不活性 [K1901]・misses-1 は 36 候補。
  W/W': misses-0 は 35-不活性 [K1901]・misses-1 は 1del+4add の
  193/1,860 候補で排除）。
- **(2,8,12) T=33**: 安全な 33点集合は W と W' の ≥ 2 点ずつを欠く
  （misses-0: k=1 陰性 [K1901]・misses-1: 530/1,629 候補）。
  r28 の T=33 SA 6 seed × 8M 陰性と合わせ (2,8,12) = 32 仮説を強く
  支持（非証明・セル {32..34} 維持）。
- **(2,8,12) T=34**: 安全な 34点集合は W と W' の ≥ 2 点ずつを欠く。
  misses-0: B(2,8,12) 内の必要条件通過候補は W 側 0 つ（9 候補は
  すべて z=12 点を含む）・W' 側 5 つ（[60,75] v5・[58,64] v9・
  [60,114] v9・[114,126] v11・[60,134] v11・すべて違反 [K1901 列挙の
  B(2,8,12) 制限]。misses-1: K=3 列挙（B(2,8,13) で実施・U=23
  フィルタは U=21 フィルタの上位集合なので B(2,8,12) 候補を落とさ
  ない）の B(2,8,12) 制限・すべて違反。

### 列挙の完全性と実装

- 枝刈りは K1755 必要条件のみ。安全集合は必要条件を必ず満たす
  （行サイズ 4 は同行 4点の共線・等和ペアは平行 2 行の共円
  [K1755/K1759]）ので過剰除去なし。
- 追加点が base に既に含まれる組合せは重複（除去点の再追加は
  (0del+(K−1)add) シェルに一致し K1901 で陰性）。
- 違反計数は quadIdx 経由で追加点を含む quad のみ走査（base は
  safe・除去点を含む quad は集合内に 4 点揃わない）。
- **2実装**: 平型ループ実装（surgery_ext_2813.js）と再帰型一般 K
  実装（surgery_ext_k.js）が K=2 シェル 3つ（W33→34・W12→33・
  Wb12→33）で候補集合完全一致（362/362・530/530・1,629/1,629）。
  K=3/4 シェル 5つは再帰型単一実装（同コードパスを K=2 で交叉検証
  済み・開示）。
- catalog は r28 で C(208,4)/C(192,4) 全 4-subset 双方向照合 PASS
  済み（cat_check2_2_8_13.json・cat_check_2_8_12.json.out）。

### 観察（ヒューリスティック）

- W33→34 の best viol=1 候補 4つ（例: −185+[194,169]）と W→34 の
  best viol=1 候補 4つ（例: −185+[194,169,201]）は T=34 SA warm
  start として使用可（本 round で 2 run 起動・log 参照）。
- (2,8,12) T=33 の viol=1 候補 −185+[163,105] は (2,8,12) T=33
  SA warm start として使用可（同上）。
- W' はどのシェルでも best viol ≥ 2 と、W 系（viol=1 到達）より
  剛性が高い。Sum2 予算（W' 16/23 vs W 19/23）と剛性は逆相関
  っぽい（2例・非主張）。

## エピステミック状態

- 上記の帰結は列挙スコープ内で完全・厳密。T=34/35/33 全体の非存在
  は主張しない（(2,8,13) {33..35}・(2,8,12) {32..34} 維持）。
- witness が存在する場合は既知 3 witnessのいずれからも ≥ 2 点
  （W33 は T=34/35 とも ≥ 2 点）離れている必要がある。
- SA 陰性はヒューリスティック・非証明（log 参照）。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
