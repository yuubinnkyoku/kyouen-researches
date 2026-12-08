---
id: K1897
title: K_circ(2,7,18) = 37 決定（37点 witness・三重検査 PASS・cap 37 [K1755] と予算等号）— b=7 列 m=15..18 は予算等号レジーム（K = m+3b−2）確定・cap−1 レジームへの遷移点は m=19・37点 witness は B(2,7,18) で極大（addable=0・k=1 完全検査）・近miss (violated=2) の k≤2 完全修復探索 368,080 candidates 陰性・発見は warm start 戦略が決め手（cold 5 seed 最多 8M iteration 不発 → m=17 witness+1点 warm start から seed 31337・iter 3,405,348 で発見）・派生: (2,18,7) = 37 [K1858 転置等号]・(2,8,18) ≥ 37（セル {37..40}）・(2,9,18) ≥ 37（{37..43}）・(2,10,18) ≥ 37（{37..46}）[K1857 cross-b 埋め込み・catalog-free 検査 safe]
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, witness, b7-row, simulated-annealing, maximality, transpose-symmetry, cross-b-embedding, warm-start]
aliases: [2718 37cap decided, b7 row m18 cell, 37-point safe set, budget equality m18]
relations:
- type: depends_on
  target: K1755
  note: 上界 K_circ(2,b,m) ≤ min(m+3b−2, 6b)。(2,7,18) では cap = min(18+19, 42) = 37。witness 37 と一致し予算等号
- type: related
  target: K1858
  note: 反射 τ(x,y,z) = (x,z,y) による transpose 対称 K_circ(2,b,m) = K_circ(2,m,b)。(2,18,7) = 37 も決定
- type: related
  target: K1857
  note: cross-b 埋め込み単調性。(2,8,18)/(2,9,18)/(2,10,18) ≥ 37
- type: related
  target: K1876
  note: m=17 予算等号 36点 witness（warm start の基底）。id 保存埋め込み + 1点が本項目の warm start
- type: related
  target: K1886
  note: b=7 列の次セル (2,7,19) ∈ {37,38}。m=18 の決定により予算等号レジームの東端は m=18、m=19 が 37 なら cap−1 レジーム開始
- type: related
  target: K1892
  note: b=7 列 (2,7,20) ∈ {38,39}。m=19..22 は SA 陰性で cap−1 予想
- type: related
  target: K1893
  note: b=7 列 (2,7,21) ∈ {39,40}
- type: related
  target: K1894
  note: b=7 列 (2,7,22) ∈ {40,41}
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_18_37cap_s31337.json
  role: data
  note: 37点 witness（box [2,7,18]・warm start + seed 31337・iter 3,405,348・wall 約 9.3 分・anneal_2bm_any2.js）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2718_37.json
  role: verifier
  note: 三重検査 PASS（catalog-free Fraction C(37,4)=66,045 組 0 違反・catalog 交差 contained=0〔272,245 quads〕・構造 プロファイル (9,5,0)・Sum2 32 distinct・max 33 = 2m−3）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_18_7_37_transposed.json
  role: data
  note: transpose witness（(2,18,7) = 37・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_18_37_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,8,18) ≥ 37・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_9_18_37_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,9,18) ≥ 37・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_10_18_37_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,10,18) ≥ 37・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2718_37cap.json
  role: verifier
  note: 37点 witness の k=1 addable scan（pool=1 maximal=1・addable=0 = 38点はこの witness の 1点拡張では不可）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sa_battery_2718_37cap.json
  role: data
  note: T=37 ハント battery + provenance（cold 陰性 4 run + round32 歴史陰性 3 run・warm start 構成・発見 run・killed run 開示・ヒューリスティックであることの明記）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/warm37_s121212_0.json
  role: data
  note: warm start（m=17 s121212 witness + 1点・row 10 z=17・K1755 必要条件で唯一の候補・37点中 1 違反 quad = SA 初期状態）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/nm_e18_37_w777_v2.json
  role: data
  note: warm s777 の近miss 状態（37点・violated=2・anneal_2bm_any3.js NEARMISS_FILE で harvest）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/repair_2718_w777.json
  role: verifier
  note: 近miss 修復探索（k≤2 除去+追加・368,080 candidates・スコープ内完全・陰性）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/anneal_2bm_any3.js
  role: code
  note: any2 + NEARMISS_FILE 近miss harvest（真 witness の FLUSH_FILE 挙動は any2 と同一・軌道不変）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/repair_nearmiss.js
  role: code
  note: 近miss 状態の k≤2 完全修復探索ツール（K1755 必要条件枝刈り+catalog 包含検査・スコープ内完全）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/make_warm37_2718.js
  role: code
  note: m=17 witness から m=18 T=37 warm start 生成ツール（id 保存埋め込み+1点・必要条件で候補を列挙）
- path: research/log/2026-12-08-dimcirc-round35-2718-37cap-decided.md
  role: log
  note: 発見経緯（cold 不発 → warm start 構成 → 発見 → 三重検査 → 派生・極大性・修復陰性・出版手順・インフラ事故の開示）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=7 列 m=18 セル
  {36,37} の決定。b=7 列は m=15..17 が予算等号（34/35/36）・m=19..22 が
  cap−1 予想（{37,38}/{38,39}/{39,40}/{40,41}）の中で、m=18 は予算等号と
  cap−1 の境界セルだった。37点 witness（warm start + SA・三重検査 PASS）
  と cap 37 [K1755] の一致により K_circ(2,7,18) = 37 が決定。予算等号
  レジーム K = m+3b−2 は m=15..18 で確定し、遷移点は m=19。発見は
  m=17 witness 由来の warm start が決め手（cold 5 seed 最多 8M iteration
  は best=1..2 不発）。近miss (violated=2) の k≤2 完全修復探索も陰性。
  11×11 空盤・19 roots には影響しない。
---

## 結果

**K_circ(2,7,18) = 37（決定）**。下界は 37点 witness（三重検査 PASS）・
上界は cap = min(m+3b−2, 6b) = min(37, 42) = 37 [K1755] で、両者が一致し
予算等号（K = m+3b−2 = 37）。

### Witness

- 37点集合 1本（B(2,7,18)・point id 列は artifact JSON 参照）・
  anneal_2bm_any2.js（published 必要条件パターン生成 SA・git blob sha1
  42fb1073 で main と byte-exact）・**warm start**（後述）・seed 31337 で
  iter 3,405,348（wall 約 9.3 分）で発見。
- **三重検査 PASS (wcheck_2718_37.json・出版前に再実行で同一結果を再現)**:
  1. catalog-free Fraction 検査: C(37,4) = 66,045 組全列挙・0 違反。
  2. catalog 交差: cat_2_7_18.json（252点・272,245 quads・ローカル再生成。
     box_catalog.js は (2,7,10)=140/56,225・(2,7,19)=266/316,278 の
     既刊値で較正済み）で contained = 0。
  3. 構造: プロファイル (n3,n2,n1) = (9,5,0)（14 行全部使用）・
     Sum2 32 個全部 distinct・max 33 = 2m−3 = U（予算 33 中 32 使用）。

### 発見経緯: warm start が決め手（方法論的観察・ヒューリスティック）

- **cold start は不発**: round32 歴史陰性 3 run（s12345 best=1・
  s777 best=2・s31337 best=2）+ r35 の s121212 8M iteration（best=1・
  約 20.6 分）いずれも best=0 に到達せず。s424242/s8888 は決定後
  打ち切り（flush なし・battery JSON に開示）。
- **warm start 構成 (make_warm37_2718.js)**: m=17 予算等号 36点 witness
  （s121212・K1876）を B(2,7,18) に id 保存埋め込み（id = x+2(y+7z) は
  c に依存しない）+ 1点追加。K1755 必要条件（行サイズ ≤ 3・Sum2 distinct
  ≤ U=33）を満たす候補は**唯一**（row 10・z=17）。この 37点状態は
  1 違反 quad（SA 初期状態・safe ではない）。
- **warm run**: s777 は 1.5M+0.5M で best=1 不発、**s31337 が iter
  3,405,348 で発見**。近miss harvest（any3）・修復探索（後述）は
  このセルでは決め手ではなかった。
- 単一セルの観察であり一般化しない。ただし m=19..22（cap−1 予想セル）
  の T=cap ハントにも同じ warm start 構成が適用可能。

### 極大性 (addable scan・k=1 完全検査)

- **37点 witness は B(2,7,18) で極大**（addable = 0・pool=1 maximal=1）。
  38点集合はこの既知 witness の 1点拡張では得られない（K = cap なので
  38点不存在は cap から従うが、addable=0 は witness 単体の性質として記録）。

### 近miss 修復探索（スコープ内完全・陰性）

- warm s777 run から harvest した近miss（37点・violated=2・
  anneal_2bm_any3.js）について、違反 quad 被覆点集合 V（8点）から
  k≤2 点除去 + 任意 2 点追加の全候補 368,080 個を K1755 必要条件
  枝刈り付きで完全探索（repair_nearmiss.js）→ **陰性**。
  この近miss は深さ ≤2 の編修では witness に到達しない。

### 派生結果（すべて catalog-free 検査 safe・66,045 quads 0 違反）

- **(2,18,7) = 37 [K1858 転置等号]**: 反射 τ(x,y,z) = (x,z,y) による
  transpose witness。K_circ(2,18,7) = K_circ(2,7,18) = 37 が決定。
- **(2,8,18) ≥ 37** [K1857 cross-b 埋め込み]: セルは
  {37..40}（cap = min(18+22, 48) = 40）。
- **(2,9,18) ≥ 37**: セルは {37..43}（cap = min(18+25, 54) = 43）。
- **(2,10,18) ≥ 37**: セルは {37..46}（cap = min(18+28, 60) = 46）。

## エピステミック状態

- 決定 K_circ(2,7,18) = 37 は witness（三重検査・出版前再現）と
  cap 37 [K1755] の一致により厳密。
- 極大性主張は k=1 完全 scan による厳密な「この witness の 1点拡張不可」。
- 近miss 修復陰性はスコープ（k≤2）内の完全探索だが、witness 不存在の
  主張ではない。SA 陰性（cold）はヒューリスティック。
- warm start 方法論の有効性は単一セルの観察（ヒューリスティック）。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- b=7 列の現況: m=7 = 23・m=9 = 27・m=10 {28,29}・m=11..13
  {cap−1, cap}（SA 陰性）・m=14 {32,33}・**m=15..18 予算等号
  34/35/36/37（m=18 は本項目で決定）**・m=19 {37,38}・m=20 {38,39}
  （K1892）・m=21 {39,40}（K1893）・m=22 {40,41}（K1894）。
