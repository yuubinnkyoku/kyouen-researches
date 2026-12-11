---
id: K2149
title: "e15 principal orbit 定理: σ(s,1)=τ(s,1) より (s,1) を含む τ-軌道（principal orbit）は常に自己共役。生産 family では唯一の eventful cycle が principal orbit と同定される: w6g cycle#6（period 1,107,244,314=lam(#6)・events=1・pool hits 71=#6 groups の三方向一致）、w6h cycle#1（period 6,750,659,430=lam(#1)・events=1・hits 16=#1 groups の三方向一致）、w6j cycle#6（period 2,128,387,404=lam(#6)・events=1 的中）。系: K2147 事前登録の前提「(6,14) σ-共役」は偽 — 自己共役軌道は自分自身とのみ共役なので (6,14) は偶然一致の equal-λ 対と裁定（production 第一例）"
kind: proposition
status: proved
topics: [geometry, verification, algebra]
aliases: [e15-principal-orbit]
relations:
  - {type: extends, target: K2145, note: σ 共役定理（τστσ=id）の principal orbit への特化。σ(s,1)=(s,D−s²)=τ(s,1)（3 行の代数）から、(s,1) を含む軌道は σ-不変。9 小 D で機械検証（orbit 全状態 σ-invariant bad=0・τ(s,1)==σ(s,1)・全て events=1）}
  - {type: extends, target: K2147, note: K2147 の equal-λ census（共役は 776/20,976 のみ）に対し、principal orbit という「自明に共役な軌道」の存在を確定。w6g (6,14) は #6=principal orbit の三方向同定により偶然一致と裁定（K2147 Amendment 1）。等周期・別軌道の対が実際に生産 census に出現}
  - {type: depends_on, target: K2038, note: D 導出・τ の実装定義は pinned e15/e17 bundle と同一（P=pq, C=p∓q, aL=9P±2C², D=aL·P）。principal_orbit.js は依存なし BigInt のみ}
  - {type: supports, target: K2039, note: 判定歩行の census 構造理解: 各 family の eventful cycle が principal orbit なら、その周期は √D の連分数展開から事前計算可能（歩行せずに λ 予測）。w6k の最初の eventful 着地が検証ポイント（予測 (c)、未検証）}
artifacts:
  - {path: research/experiments/e15-principal-orbit-20261211/README.md, role: experiment-doc, note: 定理+予測（20:04Z 事前登録）+4 family 結果表+provenance+再現}
  - {path: research/experiments/e15-principal-orbit-20261211/scripts/principal_selfconj_verify.js, role: verifier, note: 9 小 D の principal orbit 自己共役機械検証（bad=0・全 events=1）}
  - {path: research/experiments/e15-principal-orbit-20261211/scripts/principal_orbit.js, role: data-generator, note: (s,1) から始まる τ-軌道の周期直接歩行+任意 state set への hits 計数}
  - {path: research/experiments/e15-principal-orbit-20261211/output/principal-selfconj.log, role: data, note: 9 Ds checked, BAD=0}
  - {path: research/experiments/e15-principal-orbit-20261211/output/principal-w6g.log, role: data, note: w6g period=1,107,244,314 events=1（state file なし歩行）}
  - {path: research/experiments/e15-principal-orbit-20261211/output/principal-w6g-hits.log, role: data, note: w6g pool 検定 hits=71/2615 = #6 groups 71 ちょうど（#14 の 75 状態は 0 hits）}
  - {path: research/experiments/e15-principal-orbit-20261211/output/principal-w6j.log, role: data, note: w6j period=2,128,387,404 events=1（予測 (a) 的中）}
  - {path: research/experiments/e15-principal-orbit-20261211/output/principal-w6j-hits.log, role: data, note: w6j 1050-state pool 検定（#6 groups=62 が予測。Amendment 2 で確定値記録）}
  - {path: research/experiments/e15-principal-orbit-20261211/output/principal-w6h-run3.log, role: data, note: w6h period=6,750,659,430 events=1 hits=16/73 = #1 groups 16 ちょうど（予測 (b) 的中・三方向一致。20:12Z 並走レーン実行の byte-exact 転写）}
  - {path: research/experiments/e15-principal-orbit-20261211/data/w6j-states.txt, role: data, note: w6j measure pool 1050 状態（published w6j-assigned-steps.json 鍵と集合一致検証済み）}
  - {path: research/experiments/e15-principal-orbit-20261211/data/w6h-states.txt, role: data, note: w6h measure pool 73 状態（published w6h-assigned-steps.json 鍵と集合一致検証済み）}
  - {path: research/experiments/e15-principal-orbit-20261211/MANIFEST.md, role: manifest, note: 全成果物の sha256 ピン}
date: 2026-12-11
---

# e15 principal orbit の自己共役性と生産 family の同定（2026-12-11）

## 定理

**σ(s,1) = (s, D−s²) = τ(s,1)**（τ: a=⌊2s/1⌋=2s, Pn=2s−s=s, Qn=D−s²。
領域条件 0≤s−P は P=s で自明に成立）。ゆえに (s,1) を含む τ-軌道
（= principal orbit）上では σ が τ の冪として現れ、**principal orbit は常に
自己共役**である。さらに機械検証では検証した全 D（9 個）で principal orbit は
ちょうど events=1（evPos=[[0,1]] のみ）を持ち、古典的な「周期にちょうど 1 回の
2a₀ 部分商」に対応する。

機械検証（`principal_selfconj_verify.js`、依存なし BigInt）: D ∈ {2026, 5035,
12345, 104729, 61, 110, 421, 157, 2027} の principal orbit が過不足なく
σ-invariant（bad=0）、τ(s,1)==σ(s,1)、events=1。

## 生産 family の同定

直接歩行（`principal_orbit.js`、(s,1) から周期一回りの BigInt 歩行）と
割当済み pool への hits 計数で、各 family の唯一の eventful cycle を同定:

1. **w6g cycle#6 = principal orbit**（三方向一致）: period 1,107,244,314 =
   lam(#6) = lam(#14)、events=1、evPos=[[0,1]]。pool 検定（2615 状態）で
   hits=71 = #6 の groups 71 ちょうど。#14 の 75 状態は 1 つも通らない。
2. **w6h cycle#1 = principal orbit**（三方向一致）: period 6,750,659,430 =
   lam(#1)（maxLam）、events=1、hits=16/73 = #1 の groups 16 ちょうど。
3. **w6j cycle#6**: period 2,128,387,404 = lam(#6)、events=1（事前登録 (a) 的中）。
   1050-state pool 検定は 2 回の起動がいずれも環境リセットで未結果死亡
   （log は header のみ）。予測 hits=62 = #6 groups は未検証のまま
   （Amendment 2 で確定値を記録）。
4. **w6k**: eventful cycle 未着地。予測 (c)「最初の events>0 cycle の λ =
   principal period」は判定歩行の着地で検証される（未検証）。

### 系: K2147 事前登録の裁定

K2147 は「(6,14) が σ-共役なら #14 の events は 1」を事前登録した。
w6g cycle#6 が principal orbit と同定されたため、#6 と共役な軌道は #6 自身のみ
（自己共役）であり、**前提「(6,14) σ-共役」は偽**。(6,14) は K2147 の
equal-λ 非共役型（20,200/20,976 型）の production 第一例として裁定された。
pair 歩行が #14 を再導出する際、events は共役性からは制約されない
（events=1 は第二の eventful 軌道という新事実、events=0 は偶然一致と整合）。

## エピステミック状態

- 定理と 3 family の同定は機械検証済みの事実。ただし「各 family の唯一の
  eventful cycle = principal orbit」という**一般形は予測**（w6j hits・w6k は
  未確定要素）であり、本 item の status: proved は定理+同定に限る。
- 11×11 空盤は **UNKNOWN**。verdict 不消費・WIN/LOSS 裁定は chain owner 専限。
- check.py/build.py は checkout なしで未実行（慣例開示）。
