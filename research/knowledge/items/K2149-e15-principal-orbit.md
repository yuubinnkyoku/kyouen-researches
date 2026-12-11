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
  - {path: research/experiments/e15-principal-orbit-20261211/output/principal-w6j-hits.log, role: data, note: "Amendment 2: w6j pool 検定完走ログ（header-only 初版 sha256 b46344ca… から差し替え・旧版は git 履歴）: RESULT period=2128387404 events=1 evPos=[[0,1]] hits=62 elapsed=1031s"}
  - {path: research/experiments/e15-principal-orbit-20261211/output/w6j-principal-hits-result.json, role: data, note: "Amendment 2: hit 62 鍵+位置の機械可読表（rotation 検証器の入力）"}
  - {path: research/experiments/e15-principal-orbit-20261211/output/w6j-hits-rotation-check.log, role: data, note: "Amendment 2: 位置レベル回転整合 V0..V4 ALL-OK・exit 0"}
  - {path: research/experiments/e15-principal-orbit-20261211/output/principal-w6j-hits-resumed-raw.log, role: data, note: "Amendment 2: resumable 実行の生ログ（launch/HIT 62 行/ckpt 10 行/RESULT/DONE）"}
  - {path: research/experiments/e15-principal-orbit-20261211/scripts/w6j_principal_hits_resumable.js, role: verifier, note: "Amendment 2: mid-walk ckpt + auto-resume つき pool 検定（歩行・hit 语义は principal_orbit.js と同一・pool 予備判定は純粋な高速化）"}
  - {path: research/experiments/e15-principal-orbit-20261211/scripts/w6j_hits_rotation_check.js, role: verifier, note: "Amendment 2: published w6j-assigned-steps との位置レベル回転整合の独立検証（V0..V4・exit 0 で ALL-OK）"}
  - {path: research/experiments/e15-principal-orbit-20261211/MANIFEST.md, role: manifest, note: 全成果物の sha256 ピン（Amendment 2 で再生成）}
  - {path: research/experiments/e15-principal-orbit-20261211/output/principal-w6k.log, role: data, note: "Amendment 3: w6k principal-period 歩行の確定値行（RESULT period=18277453592 events=1 evPos=[[0,1]] elapsed=2784s）"}
  - {path: research/experiments/e15-principal-orbit-20261211/output/principal-w6k-raw.log, role: data, note: "Amendment 3: 生ログ（launch/500M ごと進捗 37 行/RESULT/DONE・単一プロセス・リセットなし）"}
  - {path: research/experiments/e15-principal-orbit-20261211/output/w6k-principal-period-result.json, role: data, note: "Amendment 3: 機械可読結果（period/events/evPos）"}
  - {path: research/experiments/e15-principal-orbit-20261211/scripts/w6k_principal_period.js, role: data-generator, note: "Amendment 3: w6k principal-period 歩行 instrument（ckpt 500M ごと・atomic tmp+rename・auto-resume・予測 (c) の数値事前登録装置）"}
  - {path: research/experiments/e15-principal-orbit-20261211/scripts/classical_cf_period.js, role: verifier, note: "Amendment 3: 古典 m/d/a 連分数による独立再実装（終了は a_n = 2a₀・同値性証明つき・21 小 D で両実装一致）"}
  - {path: research/experiments/e15-principal-orbit-20261211/output/classical-cf-validation.log, role: data, note: "Amendment 3: 21 小 D の両実装周期一致検証（ALL-OK・exit 0）"}
  - {path: research/experiments/e15-principal-orbit-20261211/MANIFEST.md, role: manifest, note: 全成果物の sha256 ピン（Amendment 3 で再生成）}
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

## Amendment 2（2026-12-11T22:57Z）: w6j pool 検定完走 — 三方向一致の確定と位置レベル整合

20:24Z・20:46Z の両起動が環境リセットで未結果死亡していた w6j 1050-state pool
検定を、mid-walk ckpt（200M ステップごと）+ 正確な auto-resume 設計の再実行
（`scripts/w6j_principal_hits_resumable.js`・歩行/hit 语义は published
`principal_orbit.js` と同一）で完走した（22:39:34Z 起動・単一プロセス・リセット
なし・elapsed 1031s）。

**RESULT: period=2,128,387,404 = lam(#6)（EXPECTED と一致）・events=1・
evPos=[[0,1]]・hits=62/1050 = measure census cycle#6 の groups 62 ちょうど。**
予測 (a) の未検証残項（hits=62）が的中し、**w6j cycle#6 = principal orbit の
三方向一致が確定**（period・events・pool hits、w6g/w6h と同型）。

**第4 leg（位置レベル回転整合・新規）**: published
`e15-cf-step-conjugacy-20261211/data/w6j-assigned-steps.json` に対し、全 62 hit で
`pi == (principal 歩行 pos + 532,094,478) (mod 2,128,387,404)` が成立
（δ は (s,1)=1237742654826/1 の published pi から導出・(s,1) は pos=0 で hit）。
measure の cycle#6 と principal orbit が同一 cyclic 列の回転差のみであることを
位置レベルで機械確認（`scripts/w6j_hits_rotation_check.js`・V0..V4 ALL-OK・exit 0）。
hit 62 状態 = measure cycle#6 割当済み 62 状態は τ-軌道の互いに素性から従う。

**w6k**: principal-period 歩行を 22:39:27Z に開始（in flight・ckpt 500M ごとの
multi-session 設計・共有ツリー work/w6k-principal-period/ に resume protocol）。
予測 (c) の数値を判定歩行の着地に先立って計算する装置であり、周期閉鎖までは
結果ではない。w6k の eventful cycle は依然未着地で、予測 (c) は未検証のまま。

エピステミック更新: 「各 family の唯一の eventful cycle = principal orbit」は
w6g/w6h/w6j で三方向一致（w6j はさらに位置レベル整合）となったが、w6k 未検証
のため一般命題としては依然 **予測**。status: proved は定理+3 family 同定に限る。
11×11 空盤は **UNKNOWN**。verdicts 不消費・WIN/LOSS 裁定は chain owner 専限。
check.py/build.py は checkout なしで未実行（慣例開示）。

## Amendment 3（2026-12-11T23:27Z）: w6k principal-period 歩行閉鎖 — 予測 (c) の数値事前登録

Amendment 2 で開始した w6k principal-period 歩行
（`scripts/w6k_principal_period.js`・22:39:27Z 起動・単一プロセス・リセットなし・
ckpt 500M ごとの multi-session 設計は保険として機能したまま未使用）が
23:25Z に閉鎖した（elapsed 2784s）。

**RESULT: period = 18,277,453,592・events=1・evPos=[[0,1]]。**
w6k の principal orbit（branch neg(17305348,12046613)・D 29 桁・s 15 桁）は
18,277,453,592 ステップで閉じ、(s,1) は軌道内で唯一の |Q|=1 状態
（w6g/w6h/w6j と同型・「周期中ちょうど 1 回の 2a₀ 部分商」構造）。

- **予測 (c) の数値事前登録**: 予測 (c)「w6k の最初の eventful cycle の
  λ = principal period」の数値が **18,277,453,592 に pinned** された。
  本数値は判定歩行（w6k run1l・21:49Z レーン所有・本レーン未触・着地前）に
  一切アクセスせず独立に計算された。run1l の census が最初の eventful cycle を
  着地させたとき、その λ がこの数値と一致すれば (c) が検証される。
  **着地まで (c) は予測のまま**（本 amendment は (c) の検証を主張しない）。
- **整合性**: 本 item の結果表が当初から載せていた w6k の周期推定 ~18.3G と
  測定値 18.28G は整合。最初の 30M ステップの整除性・正値不変量は起動時に
  独立実装で検証済み（bad=0）。
- **独立検証（古典的連分数による再実装・in flight）**: 終了条件の異なる独立実装
  `scripts/classical_cf_period.js`（古典 m/d/a 連分数漸化式・終了は状態回帰でなく
  部分商 a_n = 2a₀。同値性: 0 < m_n ≤ a₀・d_n ≥ 1 より a_n = 2a₀ ⟺
  (m_n,d_n)=(a₀,1) が証明され、21 個の小 D で両実装の周期が完全一致
  〔`output/classical-cf-validation.log`・ALL-OK・exit 0〕）による
  w6k 再歩行を 23:27:58Z に起動（ckpt 500M ごと・multi-session）。
  23:36Z のコンテナリセットで一度死亡（ckpt n=0 で損失なし）・23:39:34Z 再起動。
  閉鎖時に結果を記録する。
- 成果物: `output/principal-w6k.log`（確定値行）・`output/principal-w6k-raw.log`
  （生ログ）・`output/w6k-principal-period-result.json`（機械可読）・
  `scripts/w6k_principal_period.js`・`scripts/classical_cf_period.js`+
  `output/classical-cf-validation.log`。

エピステミック更新: w6k は principal period の数値が確定した段階であり、
eventful cycle との一致（予測 (c)）は判定歩行の着地待ち。「各 family の唯一の
eventful cycle = principal orbit」は一般命題として依然 **予測**。
status: proved は定理+3 family 同定に限る。
11×11 空盤は **UNKNOWN**。verdicts 不消費・WIN/LOSS 裁定は chain owner 専限。
check.py/build.py は checkout なしで未実行（慣例開示）。
