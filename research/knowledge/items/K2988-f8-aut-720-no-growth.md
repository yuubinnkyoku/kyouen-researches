---
id: K2988
title: "F8 自己同型: |Aut_F8(66880)| = 720 = |Aut_F2(66880)| = |Aut_F32(66880)|。F8 は自己同型を増やさない。F8 幾何 (105 点・15 直線・15 Eckardt・3 Eckardt/直線 の doily GQ(2,2)) に対する構造化基底の全列挙 (4320 Q タプル × 7 c2 = 30,240 候補) で 720 個 (すべて λ=1)。720 ヒットはすべて GL4(F2) の元で、F32 の 720 ヒットと同一集合 (= F2 自己同型群 S6)。F4 ⊂ F16/F64 の 25920 と対照 (F4 ⊄ F8)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F8 automorphism group of 66880: |Aut_F8(66880)| = 720 (no growth over F8)"
- "Aut_F8(66880) = Aut_F2(66880) = Aut_F32(66880) = 720; hit set equals F32's hit set"
- "F8 geometry of 66880: 105 points, 15 lines, 15 Eckardt, doily GQ(2,2)"
relations:
- type: extends
  target: K2969
  note: "F32 の |Aut_F32(66880)| = 720 と同様、F8 でも 720 のまま。ヒット集合も F32 と同一"
- type: extends
  target: K2968
  note: "対照: F16 (F4 を含む) は 25920; F8 (F4 を含まない) は 720"
- type: extends
  target: K2954
  note: "F8 クラス (66880 の F8 幾何: 105 点・15 直線・15 Eckardt; 30 F8 classes); その自己同型群"
- type: extends
  target: K2950
  note: "|Aut_F2(66880)| = 720 (Aut ≅ S6); |Aut_F8| = 720 で F2 自己同型と同一"
- type: related
  target: K2971
  note: "Aut(66880 類): F16=F64=25920 (F4 を含む), F2=F8=F32=720 (F4 を含まない)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f8_aut_count.py
  role: solver
  note: "F8 幾何 (105 点・15 直線・15 Eckardt) を f8_base_change_geometry の PTS/LINES/Fval から再構成; doily 基底の全列挙: 90×48=4320 Q タプル × 7 c2 = 30,240 候補; sample 12 点 → 係数展開の多項式恒等式検証; 0.9 s"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f8_aut_count_66880.json
  role: data
  note: "n_aut_f8 720, n_distinct_matrices 720, all_hits 720 個 (M, λ, Q, r1, r2, c2), lambdas {1:720}, n_candidates_tested 30240"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f8_aut_count_66880.log
  role: log
  note: "実行ログ: rep 66880 |Aut_F8| = 720 distinct 720 tested 30240 time 0.9s"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F8AUT/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f8_aut_count.json
  role: verifier
  note: "subagent verifyf8aut の独立検証: AGREES (幾何再構成, 全 30240 候補の再列挙 ×5, 別基底 2 つ, 720 ヒット全数, F32 集合一致)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f8_aut_count.py
  role: verifier
  note: "subagent の独立検証スクリプト (幾何再構成・全数再列挙・別基底・群検証・F2/F32 比較)"
---

## 設定

F8 クラス (66880 の F8 幾何):
- **105 点・15 直線 (各 9 点)・15 Eckardt (各直線 3 Eckardt)**;
- 直線の交差: 45 交差対 / 60 skew 対 (各直線 6 直線と交差) = **doily GQ(2,2)**。

**|Aut_F8(66880)| を構造化 frame の全列挙で数えた** (`f8_aut_count.py`):
- 幾何は `f8_base_change_geometry` の PTS/LINES/Fval から再構成
  (X(F8) 105 点, X に含まれる直線 15 本, Eckardt 15 点)。
- 基底 P0,P1 = 直線 ℓ1 上の 2 Eckardt、P2,P3 = ℓ1 に skew な ℓ2 上の 2 Eckardt
  (P=[0,1,9,73], lines 0,7)。90 順序付き共線 Eckardt 対 × 48 = 4320 Q タプル。
- r1 = c1/c0 は ℓ1 の第 3 Eckardt の座標 t'/t (一意); r2 も同様。
- c2 ∈ F8* (7 通り) を全列挙 → **30,240 候補**。
- sample 12 点 → 多項式恒等式 F(Mx)=λF(x) を係数展開で厳密検証。0.9 s。

## 結果

- **|Aut_F8(66880)| = 720**。
  - 720 個の相異なる可逆行列、すべて λ=1、恒等写像を含む。
  - **720 ヒットの全エントリが F2 (0,1)** → すべて GL4(F2) の元。
  - **F32 の 720 ヒットと同一集合**、|Aut_F2(66880)| = 720 と一致。
    → **Aut_F8(66880) = Aut_F32(66880) = Aut_F2(66880) (S6)**。
- F4 ⊂ F16/F64 の 25920 と対照: F4 を含まない F8 では自己同型は 720 のまま。
  Aut(66880 類): F2=720, F8=720, F32=720 vs F16=25920, F64=25920 (F4 を含む)。

## 検証

- ゲート `F8AUT/*` 2 個、テスト `F8AutCountTests` 2 個。
- 720 ヒットの相異性・恒等・λ=1・全エントリ F2・F32 ヒット集合一致を assert。
- 独立検証 (subagent verifyf8aut; verify_f8_aut_count.json): **AGREES** (discrepancy なし)。
  幾何 (105 点・15 直線・15 Eckardt・doily) を独立再構成、全 30240 候補の再列挙 5 通り
  (sample filter あり/なし・別基底 2 つ) がすべて 720 ヒットで一致、720 ヒット全数の
  可逆・逆元閉包・積閉包・λ=1・F2 エントリ・105 点写像、**F32 ヒット集合と完全一致**
  (差 0, 0)、F2 直接列挙 720 (GL4(F2) 20160 から) を確認。

## 限界

- 66880 の F8 クラスのみ (他の F8 類の Aut_F8 は未計算)。
- 完全性は「基底→Q タプル→(r1,r2,c2)」の全列挙が全自己同型を尽くすことに依存。
- F128/F256/F512 等の Aut は未計算。
