---
id: K3056
title: "**点カウントだけから Frobenius 類が決まる (最小 k)**: 25 類の trace word について t₁..t₄ (#X over F_q,F_{q²},F_{q³},F_{q⁴}) が 25 類を分離し、**t₁..t₃ は C5 と C20 を分離できない** (C5: [1,3,1,7]; C20: [1,3,1,−1,1,3,1,7])。F2 に現れる 18 類は t₁..t₃ で分離 (k=3)。また 36 F2 形の χ_C は q=2,4,8,16,32,64 の **6 点カウントのみから Newton 恒等式で復元**でき、キャラクタ表からの χ_C と 36/36 一致 (不一致 0)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "four point counts #X(F_q), #X(F_{q^2}), #X(F_{q^3}), #X(F_{q^4}) determine the W(E6) Frobenius class among all 25"
- "three point counts suffice for the 18 classes represented at F2; C5 and C20 collide at t1,t2,t3"
- "chi_C recovered from six point counts q=2..64 via Newton identities for all 36 F2 reps"
relations:
- type: extends
  target: K3054
  note: "L_C の trace word t₁..t_order と charpoly を使った点カウント決定性"
- type: extends
  target: K3055
  note: "18 zeta 型の分離には t₁..t₃ で十分; 25 類全体では k=4 が必要"
- type: related
  target: K3022
  note: "t=1+χ6 と #X=q²+1+q·t から t_d = (N_d−q^{2d}−1)/q^d"
- type: related
  target: K3023
  note: "trace power と Newton 恒等式による charpoly 復元の元データ"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/zeta_weil_polynomials.py
  role: solver
  note: "trace word から prefix 分離表 (25 類 / 18 F2 類) と Newton 再構成 (36 reps, t1..t6) を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_weil_polynomials.json
  role: data
  note: "minimal_prefix (first_separating_k_25_classes 4, 18 類 3, collisions_at_k3_on_25 [[C20,C5]], prefix_25/18), point_count_reconstruction (36 rows, mismatches [])"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_weil_polynomials.log
  role: log
  note: "実行ログ: minimal k 25 classes 4, collision C20/C5, 18 F2 classes 3; Newton reconstruction mismatches 0"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ZETA/minimal_prefix_..., ZETA/chi_from_six_point_counts_... ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_zeta_ds_answer.md
  role: verifier
  note: "deepseek 独立計算も k=4 (C5/C20), 18 類 k=3, Newton 再構成 0/36 mismatch を確認"
---

## 設定

K3022: #X(F_q)=q²+1+q·t(C), t(C)=1+χ6(C)。
K3054: 25 個の L_C が相異なり、zeta 関数は C を決定する。
ここでは「点カウント N_d = #X(F_{q^d}) から直接 C を復元するには何個必要か」を調べる。

N_d から t_d = (N_d − q^{2d} − 1)/q^d が復元でき、t_d = 1 + χ6(g^d) である。
各クラスの trace word (t_1,...,t_order) は K3054 の JSON にある。

## 結果 (zeta_weil_polynomials.py)

### 1. trace prefix によるクラス分離

| k | 25 類中の相異なる signature 数 | 18 F2 類中の相異なる signature 数 |
|---|---|---|
| 1 | 9 | 8 |
| 2 | 19 | 15 |
| 3 | 24 | **18** |
| 4 | **25** | 18 |

- **25 類**: 最小 k=4。k=3 で残る唯一の衝突は **C5 / C20**。
  - C5: word [1, 3, 1, 7] (order 4)
  - C20: word [1, 3, 1, −1, 1, 3, 1, 7] (order 8)
  つまり #X(F_q), #X(F_{q²}), #X(F_{q³}) が一致しても #X(F_{q⁴}) で分かれる。
  C5 と C20 は L_C が異なる (K3054) ので isospectral ではない。
- **18 F2 出現類** (36 F2 形の zeta 型): 最小 k=3。k=2 では衝突が残る:
  [C13,C25], [C14,C23], [C21,C7]。
- したがって F_q 上の立方曲面の Frobenius 類を点カウントだけで決めるには
  **4 フィールド (q,q²,q³,q⁴)** の点カウントで十分 (25 類全体); F2 形 (18 zeta 型)
  なら **3 フィールド** で十分。
- 注意: k=1,2 の衝突群は JSON `minimal_prefix.prefix_25/18` に全記録。

### 2. 6 点カウントからの Newton 再構成 (36 形)

q=2,4,8,16,32,64 の点カウント N_1..N_6 (いずれも直接数え上げ field; K3057) から
t_1..t_6 → p_k = t_k−1 = χ6(g^k) を経て Newton 恒等式で χ_C(x)=det(x−g|E6) を
再構成した。36 F2 形すべてで、キャラクタ表・class_power_map から求めた χ_C と
**完全一致 (mismatches 0/36)**。t_d の割り算も 36×6 回すべて整数 (剰余 0)。
- したがって F2 形の χ_C・L_C・zeta 関数は、q=2..64 の 6 個の点カウントだけで
  完全に再現できる (点カウント→Newton→L_C→Z_X)。
- 独立 deepseek subagent も 0/36 mismatch を確認 (同じ 6 field)。

## 検証

- ゲート `ZETA/minimal_prefix_...`、`ZETA/chi_from_six_point_counts_...`、
  テスト `ZetaWeilPolynomialTests` (4 件)。
- opencode deepseek 独立計算: k=4 (C5/C20)、18 類 k=3 (k=2 の 3 衝突)、
  Newton 0/36 を独立確認 (31 checks 全 pass)。
- lead 計算 + 直接検証 (q=2 は PG(3,2) 15 点・35 直線の直接評価)。

## 限界

- 点カウントは q=2^d の characteristic 2 tower に基づく; 一般 q の点カウントは
  公式 P_C(q) 依存 (K3060)。
- t_1..t_4 が分離するのは 25 類の有限計算。k の意味は「F_q,F_{q²},...」の
  同時点カウント (同一の底面 C に対する base change)。
- C5/C20 の t₁..t₃ 一致は偶然ではなく両者の trace word の構造 (order 4 vs 8)。
