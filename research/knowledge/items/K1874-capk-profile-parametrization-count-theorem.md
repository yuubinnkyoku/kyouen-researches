---
id: K1874
title: cap−k プロファイル完全パラメトライゼーションと計数公式（全称・K1870 帰結 3 / K1873 帰結 4 の開放問題の解決）— branch 値 T=2b+2m−3−k の feasible 行プロファイル候補は三角形格子点 {(n3,s): n3,s ≥ 0, n3+s ≤ k}（Sum2 slack s・計数 (k+1)(k+2)/2 = 1,3,6,10,…）・線形値 T=3b+m−2−k は多角形 P_k = {(d,s): −k ≤ d ≤ k+1, 0 ≤ s ≤ k+1−d, 3d+2s ≥ k+2}（d = n3−(m−b−2)・計数 |P_k| = (k+1)(2k+3) − Σ_{d=−k}^{⌊(k+1)/3⌋}(⌊(k+1−3d)/2⌋+1) = 準多項式 2+k(k+5)/2+3q(q−1)/2+(r+1)q（q=⌊k/3⌋, r=k mod 3）= 2,5,9,15,22,30,40,51,…・第 1 階差 k+2+⌊k/3⌋・漸近 (2/3)k²）・feasibility は非負性のみ・一般域達成条件 b ≥ 2k（branch）/ b ≥ 2k+1（線形）・m=b+2 で線形 cap−k ≡ branch cap−(k+1)（接合の全称版）・5755 セル + k ≤ 200 機械検証 PASS
kind: theorem
status: proved
topics: [circle-4, 3d-box, capacity, budget-theorem, row-profile, sum2, necessary-conditions, lattice-point-count, quasi-polynomial, warm-start]
aliases: [cap minus k profile count formula, profile parametrization theorem, triangle and polygon parametrization, quasi-polynomial count, open problem cap-k growth]
relations:
- type: depends_on
  target: K1755
  note: 行対和予算定理（3 分支の予算公式）。本定理は cap 値から k 下げた全 T 値の必要条件プロファイル空間を決定
- type: depends_on
  target: K1759
  note: 行サイズ ≤ 3（プロファイル空間の定義に必要）
- type: depends_on
  target: K1848
  note: 全行 Sum2 pairwise disjoint ⊆ [1, 2m−3]（予算 U = 2m−3・slack s = U−σ の根拠）
- type: extends
  target: K1869
  note: k=0 線形側（2 プロファイル gen+full-cover）の全 k への一般化
- type: extends
  target: K1870
  note: k=1 線形側（5 プロファイル P1..P5）の全 k への一般化。帰結 3 の開放問題「cap−k のプロファイル数の一般公式 (2, 5, 9, …)」を解決: 線形側は準多項式 2+k(k+5)/2+3q(q−1)/2+(r+1)q (2, 5, 9, 15, 22, 30, 40, 51, …)。(2,8,13) T=33 の観測 9 [profile_scan_r28.json] は k=2 の値
- type: extends
  target: K1872
  note: k=0 branch 側（一意プロファイル）の全 k への一般化。候補は三角形格子点で計数 (k+1)(k+2)/2
- type: extends
  target: K1873
  note: k=1 branch 側（3 プロファイル Q1..Q3）の全 k への一般化。帰結 4 の開放問題「branch: 1, 3, … の成長様式」を解決: 三角数 1, 3, 6, 10, 15, …。m=b+2 接合 (Q2/Q3 = K1869 gen/full-cover) の全称版: 線形 cap−k と branch cap−(k+1) が T=4b−k で同一プロファイル集合
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/verify_capk_profile_thm.py
  role: code
  note: 独立機械検証器 (列挙 vs パラメトライゼーションの集合一致 k=0..6 × b=1..15 × m=2..3b+8 両領域+接合・計数達成 k=0..12・3 公式一致 k=0..200・M(k) 帰納 k=1..200)
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/verify_capk_profile_thm.json
  role: verifier
  note: 検証結果 (exact_set_cells=5755・mismatches=0・count_attainment k=0..12 全 OK・formula_agreement/M_induction/diff_formula k≤200 全 true・verdict=PASS)
- path: research/log/2026-12-08-dimcirc-round30-b7-m15-decided-handover-hunt.md
  role: log
  note: 発見経緯 (K1872/K1873 の (n3,s)/(d,s) 変数の k 一般化・第 1 階差の周期 6 帰納)
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における行プロファイル分類の
  全称定理 (K1869/K1870/K1872/K1873 の全 k 統一)。予算値から k 下げた
  すべての T 値 (k ≥ 0) における必要条件 feasible プロファイルの完全
  パラメトライゼーションと計数公式。branch 側は三角形格子点
  (計数 (k+1)(k+2)/2 = 三角数)、線形側は多角形 P_k (計数は準多項式・
  第 1 階差 k+2+⌊k/3⌋・漸近 (2/3)k²)。プロファイル数の成長は両領域
  とも k について二次 (係数 1/2 と 2/3)。cap〜cap−k の witness 探索の
  プロファイル被覆戦略の設計を全 k で可能にする。
---

## 定理（cap−k プロファイル完全パラメトライゼーション・計数公式）

b ≥ 1・m ≥ 2・k ≥ 0 とし、U = 2m−3・R = 2b・Sum2 使用 σ = 3n3+n2・
slack s := U−σ ≥ 0。必要条件 (i) 3n3+2n2+n1 = T・(ii) σ ≤ U・
(iii) n3+n2+n1+n0 = R・(iv) n_i ≥ 0 [K1759/K1848/K1755] を満たす
プロファイルの集合を P(T) とする。

### A（branch 側・T = 2b+2m−3−k）

キー恒等式 n0 = σ−n3−U+k より n0 = k−n3−s。(ii)–(iv) を満たす
候補はちょうど

**T_k = {(n3, s) ∈ ℤ²: n3 ≥ 0, s ≥ 0, n3+s ≤ k}**　（三角形格子点）

で、プロファイルは (n3, 2m−3−s−3n3, 2b−2m+3−k+3n3+2s, k−n3−s)。
feasible ⟺ n1 ≥ 0 かつ n2 ≥ 0（n0 ≥ 0 は自動）。

- **計数 |T_k| = (k+1)(k+2)/2**（三角数 1, 3, 6, 10, 15, …）。
- **一般域達成**: 全候補が feasible ⟺ ⌈(3k+3)/2⌉ ≤ m ≤ ⌊(2b+3−k)/2⌋
  （n1 最小は (n3,s)=(0,0)・n2 最小は (k,0)）。空でない ⟺ b ≥ 2k。

### B（線形側・T = 3b+m−2−k・m ≥ b+2）

d := n3−(m−b−2) とおくと、n0 = k+1−d−s・n1 ≥ 0 ⟺ 3d+2s ≥ k+2
（m 非依存）より、候補はちょうど

**P_k = {(d, s) ∈ ℤ²: −k ≤ d ≤ k+1, 0 ≤ s ≤ k+1−d, 3d+2s ≥ k+2}**

（多角形。d の範囲は n3 ∈ [m−b−2−k, m−b−1+k] から導出）。プロファイルは
(m−b−2+d, 2m−3−s−3n3, 3b−3m+4−k+3n3+2s, k+1−d−s)。
feasible ⟺ n3 ≥ 0 かつ n2 ≥ 0（n0, n1 ≥ 0 は多角形に内蔵）。

- **計数**:
  |P_k| = Σ_{d=−k}^{k+1}(k+2−d) − #{(d,s) ∈ P̄: 3d+2s ≤ k+1}
      = **(k+1)(2k+3) − Σ_{d=−k}^{⌊(k+1)/3⌋}(⌊(k+1−3d)/2⌋+1)**
  （差し引き集合では s ≤ k+1−d が自動的に成立する）。第 1 階差は
  **diff(k) = |P_k|−|P_{k−1}| = k+2+⌊k/3⌋**、したがって
  **|P_k| = 2 + k(k+5)/2 + 3q(q−1)/2 + (r+1)q**（q = ⌊k/3⌋・r = k mod 3）。
  値: **2, 5, 9, 15, 22, 30, 40, 51, 63, 77, 92, 108, 126, …** (k=0..12)。
  漸近的に **(2/3)k² + O(k)**（branch 側は (1/2)k²）。
- **一般域達成**: 全候補が feasible ⟺ b+2+k ≤ m ≤ 3b−3k
  （n3 最小は d=−k・n2 最小は (d,s)=(k+1,0)）。空でない ⟺ b ≥ 2k+1。

### C（接合・全称版）

m = b+2 では線形 cap−k 値 3b+m−2−k = 4b−k = 2b+2m−4−k = branch
cap−(k+1) 値。プロファイル集合は (b,m,T) のみで決まるため両者は
**同一**。k=0 が K1873 の {Q2,Q3} = K1869 gen+full-cover に相当。

## 証明

**A**: (i)–(iii) より n0 = 2b−T+2n3+n2 = 2n3+n2−(2m−3)+k = σ−n3−U+k。
s := U−σ と置くと n0 = k−n3−s。(ii) は s ≥ 0・(iv) の n0 ≥ 0 は
n3+s ≤ k・n3 ≥ 0 と同値。n2 = σ−3n3 = U−s−3n3・n1 = T−3n3−2n2
は (n3,s) から一意に決まる。候補と T_k の対応は全単射。∎

**B**: n3 = m−b−2+d と置換すると n0 = 2n3+n2−b−m+2+k = k+1−d−s、
n1 = T−3n3−2n2 = 3b−3m+4−k+3n3+2s ≥ 0 ⟺ 3d+2s ≥ k+2。
d の範囲: 2·(n0 の下界式)−(n1 の上界式) で d ≥ −k、n0 の下界式を
(ii) に代入して d ≤ k+1（K1869/K1870 と同じ導出）。候補と P_k の
対応は全単射（n3 ≥ 0・n2 ≥ 0 は追加の非負性フィルタ）。

計数: 高さ k+2−d の帯の総数 Σ_{d=−k}^{k+1}(k+2−d) = (k+1)(2k+3)
から、3d+2s ≤ k+1 を満たす点
#{(d,s): −k ≤ d ≤ ⌊(k+1)/3⌋, 0 ≤ s ≤ ⌊(k+1−3d)/2⌋}
（この領域では s ≤ k+1−d が自動）を差し引く。

第 1 階差: w_k(d) := #s（d ごとの幅) とすると w_k(−k) = w_k(k+1) = 1
で、d ∈ [−k+1, k] の寄与は 3d ≤ k+2 なら 1−[d ≢ k (mod 2)]、
3d ≥ k+3 なら 1。よって diff(k) = 2+2k−M(k)、
M(k) = #{d ∈ [−k+1, ⌊(k+2)/3⌋]: d ≢ k (mod 2)}。
k → k+6 で区間は左に 6（各奇偶 3 個ずつ）・右に 2（各 1 個ずつ）
拡がり目標奇偶は不変 (k+6 ≡ k mod 2) なので **M(k+6) = M(k)+4**。
k = 1..6 の直接計算で M(k) = k−⌊k/3⌋ が成立するため、周期 6 帰納で
全 k で成立。ゆえに diff(k) = 2k+2−k+⌊k/3⌋ = **k+2+⌊k/3⌋**。
和を取ると Σ_{k'=1}^{k}(k'+2) = k(k+5)/2・
Σ_{k'=1}^{k}⌊k'/3⌋ = 3q(q−1)/2+(r+1)q（⌊k'/3⌋ = j は j ≥ 1 で
3 個ずつ、q は r+1 個）より準多項式を得る。∎

**C**: 同一 (b, m, T) における同一の制約集合なので自明。∎

## 独立機械検証 (verify_capk_profile_thm.py・verdict=PASS)

- **(a) 集合一致**: 列挙 (早期打ち切りなし) vs パラメトライゼーションが
  k=0..6 × b=1..15 × m=2..3b+8 の両領域 + 接合 (k=0..5) で
  **5755 チェック・mismatches=0**（境界の脱落も含めて完全一致）。
- **(b) 計数達成**: 一般域セル (branch: b=2k+4, m=⌈(3k+3)/2⌉+1・
  線形: b=2k+6, m=b+2+k) で k=0..12 の全公式値が実際に達成される
  （branch (k+1)(k+2)/2・線形の多角形/床和/準多項式の三重一致）。
- **(c) 公式一致**: 多角形直接計数・床和公式・準多項式が k=0..200 で
  完全一致。
- **(d) M(k) 帰納**: M(k) = k−⌊k/3⌋ と M(k+6) = M(k)+4 が k=1..200
  で確認（証明は上記の周期 6 帰納・有限基底は機械検証）。
- **(e) 第 1 階差**: diff(k) = k+2+⌊k/3⌋ が k=1..200 で確認。

整合性: k=0 線形 2 [K1869]・k=1 線形 5 [K1870]・(2,8,13) T=33 の
観測 9 = k=2 [profile_scan_r28.json]・branch k=0/1 は 1/3
[K1872/K1873] とすべて一致。

## 帰結

1. **開放問題の解決 (K1870 帰結 3・K1873 帰結 4)**: cap−k のプロファイル
   数は branch が三角数 (k+1)(k+2)/2・線形が準多項式
   2+k(k+5)/2+3q(q−1)/2+(r+1)q。成長は両側とも二次（係数 1/2 と
   2/3）。観測されていた 2, 5, 9, … の列の一般項が確定。
2. **探索戦略の全称設計**: cap〜cap−k の任意のターゲット T で、
   witness の必要プロファイルが (n3,s) 三角形 / (d,s) 多角体の格子点
   として陽に列挙できる。Sum2-perfect (s=0) 側は warm start・
   slack あり (s 大) 側は cold any2 が到達しやすい、という
   r27/r28 で実証された戦略の設計根拠が全 k で与えられる。
3. **一般域の有限性**: 全候補が feasible になるには b ≥ 2k
   (branch) / b ≥ 2k+1 (線形) が必要。k が b に対して大きい
   （深い deficit ターゲット）では候補の一部が常に構造的に不可能で、
   探索すべきプロファイル空間は公式より小さくなる。
4. **m=b+2 接合**: branch 分類 (k ≥ 1) と線形分類 (k ≥ 0) が
   T = 4b−k のセル族で一枚に繋がる (K1873 帰結 3 の全称化)。

## エピステミック整理

本定理は必要条件空間の分類であり witness の存在には言及しない。
証明は K1759・K1848（証明済み）を前提とする純代数導出（本体は上記）。
機械検証は代数証明の検査。11×11 空盤・19 roots は全時点 UNKNOWN・
verdict 不消費。check.py/build.py 未実行 (sandbox に repo checkout
なし・慣例開示)。