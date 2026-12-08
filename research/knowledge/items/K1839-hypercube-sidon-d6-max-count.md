---
id: K1839
title: 二値超立方体の最大共円4点 Sidon 集合の全数計数: {0,1}^6 の15点集合は TOTAL=64×N0/15 個（N0=4730850・TOTAL=20184960）、軌道恒等式 TOTAL=(2^d/target)×N0、r<p 分割バグの教訓
kind: computation
status: computed
topics: [circle-4, hypercube, sidon, capacity, counting, orbit-identity]
aliases: [d6 maximum Sidon set count, hypercube Sidon census, orbit identity TOTAL=(2^d/target)N0]
relations:
- type: depends_on
  target: K1748
  note: a(6)=15（最大サイズの決定）と d=4/d=5 の計数 240/192（較正値）を引用。本項目は K1748 の繰越課題「d=6 の15点集合の個数」を解決し、「0含有のみでも d=6 で実行時間超過の見込み」の記述を過大評価と判明させた
- type: depends_on
  target: K1742
  note: 命題C/D（共円4点=Z^d-Sidon）とxor平行移動による0簡約を引用
- type: related
  target: K1773
  note: a(7)/a(8) の下界 witness と本計数の関係（two-half d=7 拡張の前提となる0含有計数の実現可能性）
artifacts:
- path: research/experiments/hypercube-sidon-d6-max-count-20261208/README.md
  role: proof-note
  note: 軌道恒等式の証明、exactly-once 分割、r<p バグの発見と再較正、検証スタックV1-V7
- path: research/experiments/hypercube-sidon-d6-max-count-20261208/scripts/count0.js
  role: code
  note: JS主系: 差分クラス機構+include/exclude B&B（強両立グラフ・彩色上界・D-bound）+終盤ショートカット+fail-closed直接検証
- path: research/experiments/hypercube-sidon-d6-max-count-20261208/scripts/count0_py.py
  role: verifier
  note: Python独立系（直接対和・コード非共有）。d=4/d=5 全分割で JS とジョブ単位一致
- path: research/experiments/hypercube-sidon-d6-max-count-20261208/scripts/count_driver.sh
  role: code
  note: resume-safe ドライバ（出力JSON存在検査・環境リセット冪等再開）
- path: research/experiments/hypercube-sidon-d6-max-count-20261208/scripts/aggregate.py
  role: code
  note: 集計（per-(w,p)・N0・TOTAL・verifyFail・N0 mod target 整数性検査）
- path: research/experiments/hypercube-sidon-d6-max-count-20261208/output/d6_aggregate.json
  role: data
  note: N0=4730850・TOTAL=20184960・1953サブジョブ・verifyFail=0・per-(w,p) 内訳
- path: research/experiments/hypercube-sidon-d6-max-count-20261208/output/d6_subjob_summary_1of3.jsonl
  role: data
  note: 1953サブジョブの (w,p,r,count,nodes,elapsed) 要約（1of3・2of3・3of3 の~40KB分割・連結して利用）
- path: research/experiments/hypercube-sidon-d6-max-count-20261208/output/calibration.json
  role: data
  note: d=4/d=5 unsplit 較正（JS+Python・105/72→240/192）+ d=5 p=1 split 整合
- path: research/experiments/hypercube-sidon-d6-max-count-20261208/output/fixcheck_summary.json
  role: data
  note: r<p 検証バグ修正後の全分割再較正（d=4: 105ジョブ→105、d=5: 465ジョブ→72・JS/PY一致）
- path: research/log/2026-12-08-hypercube-sidon-d6-max-count.md
  role: log
  note: 新規性確認・r<p バグ経緯・限界の記録
scope: >-
  二値超立方体 {0,1}^d の共円4点ゲーム（K1742 命題C/D で Z^d-Sidon と一致）について、
  d=6 の最大（15点）Sidon 集合の総数の有限完全計数（全称定理ではない）、
  計数を可能にする軌道恒等式 TOTAL=(2^d/target)×N0 の補題（stabilizer サイズに依存せず
  線形消去）、exactly-once 分割 (w*,p,r)、および計数器入力検証の r<p バグの
  発見（部分和の被除数検査による検出）と d=4/d=5 全分割再較正による修正検証。
  a(7)≥25 の SA 探索陰性（非証明）も記録。
---

## 命題（有限完全計数・computed）

1. **{0,1}^6 の最大（15点）Sidon 集合の総数は TOTAL = 64 × N0 / 15 = 20184960 個**
   （N0 = 0 を含む 15 点 Sidon 集合の個数 = 4730850。全 1953 サブジョブ完走・
   fail-closed 直接検証 verifyFail=0・N0 ≡ 0 mod 15）。
2. **軌道恒等式（補題）**: xor 平行移動作用（q による座標別反転 x_i ↦ q_i ⊕ x_i）は
   game-Sidon 性を保存し、サイズ target の集合の軌道ごとに |O| = 2^d/s・
   「0 を含む元の個数」= target/s（s = Stab サイズ）なので
   **TOTAL = (2^d / target) × N0**（s に依存せず線形に消去）。
   d=4: 105→240、d=5: 72→192 が出版値（K1748）と一致し機械検証済み。
   系として N0 ≡ 0 mod target が必然（被除数検査は計数の自己検証器になる）。
3. **較正**: d=4 で N0=105（105分割ジョブ→105・JS/PY一致）、d=5 で N0=72
   （465分割ジョブ→72・JS/PY一致）。いずれも unsplit・split 両方式で出版値一致。

## 系（計数の内訳から）

0 を含む 15 点 Sidon 集合の最小ハミング重み別内訳は w*=1: 2,916,780・w*=2: 1,809,450・
w*=3: 4,620・w*≥4: 0。すなわち 0 を含む最大 Sidon 集合はすべて重み ≤3 の点を含む（全数による有限盤の事実）。

## 証明（計数の骨格）

0 を含む 15 点集合 S は (w*, p, r) =（S∖{0} の最小ハミング重み、その重みの最小番号、
S∖{0,p} の最小番号）で exactly-once 分割される（各値は well-defined・r < p は正当:
S∖{0}={16,3,…} は w*=1, p=16, r=3）。全署名 1953 通りを独立に完走した。
各サブジョブは S0={0,p,r} から候補（重み ≥ w、重み w なら p 超、r 超）の
include/exclude B&B（強両立グラフ・貪欲彩色上界・D-bound・終盤 k=target−1/−2
ショートカットは部分木列挙と厳密等価）で数え上げ、各完了集合は独立実装の
直接対和検査で fail-closed 検証（verifyFail 全サブジョブ 0）。
軌道恒等式により TOTAL に変換。

## 根拠と限界

- 較正: d=4/d=5 の unsplit 計数 105/72 は出版値と一致（JS+Python）。修正後の全分割
  （105/465 ジョブ）も 105/72 に完全一致（ジョブ単位 JS=PY・0 不一致）。
  d=6 は 1953 サブジョブ完走・verifyFail=0・N0 ≡ 0 (mod 15)・
  p=1 の unsplit vs Σ_r split 一致（V5: 579,900）・(1,16) の unsplit vs Σ_r split 一致
  （V5b: 431,238・r<p 修正ジョブが 99.96% を占める）・再走ジョブの count/nodes 一致。
- **r<p 検証バグ**: 初回走行で 286 サブジョブが入力検証 `r <= p` により誤棄却され、
  部分和 2,939,680 は N0 mod 15 = 10 ≠ 0 で即時検出された。検証を `r == p || r == 0`
  に緩和し（重み条件不変）、d=4/d=5 全分割再較正で修正を検証後、286 サブジョブを
  再実行して全数を確定。r>p の既完走分は影響なし（旧検証 ⊂ 新検証）。
- TOTAL は有限盤 {0,1}^6 への完全計数であり全称定理ではない。a(6)=15 自体は K1748 依存。
  円4点ゲームとの等価性は K1742 命題C/D（全称証明）に依存。
- a(7)≥25 の SA 探索（4 seed × 1e8 iters）は陰性（best 23・証明ではない）。
  K1748 の「0含有 {0,1}^6 Sidon 計数は d=6 で実行時間超過の見込み」は
  本実験により過大評価と判定（1953ジョブ約2時間・2コア）。


## 来歴（2026-12-08・ID再採番）

本項目は当初 id: K1838 として出版された（0377bec3・2026-12-08T02:53:28Z）が、
同じ id: K1838 を使う先着項目 K1838-circ-2-7-7-t24-decided.md（6663bd14・
2026-12-08T02:27:34Z・dimcirc worklist ラウンド12）が26分先に着地していたため、
repo慣例（2026-11-16 の K0869 ID衝突修復: 後着側を再採番）に従い
K1839 に再採番した（本項目の内容・検証状態・artifacts は再採番前と同一）。
K1748 のフォローアップ参照も K1839 に更新した。
詳細: research/log/2026-12-08-k1838-id-collision-repair.md。
