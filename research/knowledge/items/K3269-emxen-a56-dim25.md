---
id: K3269-emxen-a56-dim25
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, weight-enumerator, pair-sum-hash, triple-sum-hash, coverage-check, negative-result, dim-25-partial, prefilter, prune-yield, gcd
aliases: [A56-LEM weight-5 and weight-6 criterion via pair-triple and triple-triple sums, A56-LEM universal without A2=0 assumption, E_3xE_24 not cyclic prefilter-only first case, E_4xE_24 not cyclic, E_6xE_22 not cyclic, E_8xE_20 not cyclic, E_9xE_18 not cyclic, E_12xE_16 not cyclic, E_14xE_14 not cyclic, dim 25 survey 10 cases, E_6xE_21 deferred 1731 candidates largest, E_10xE_18 and E_12xE_15 deferred 255 candidates, wc_basis general dimension both-even and mixed parity, prune-yield first_diff_w distribution 569 candidates, gcd>1 boundary 58/61 toward dim<=25]
relations:
  - type: resolves-open
    target: K3268
    note: "K3268 open_questions「A34-LEM の w ≥ 5 拡張（triple ハッシュ O(N^3) は実行可能圏・未実施）」を解決: A56-LEM（w = 5, 6・3-和ハッシュ O(N^3)・A_2 = 0 仮定不要で A34-LEM を強化）を証明・機械検証。あわせて open「dim ≥ 25 の境界掃引（候補数調査から）」を部分解決: dim 25 の 10 ケースを調査し軽い 7 ケースを掃引して非 cyclic（境界は 58/61・残る 3 ケースは候補数とプレフィルタ統計を記録して次回レーンへ）。"
  - type: related
    target: K3268
    note: "PRUNE-YIELD: K3268 出版 JSON（sha256 aea6adc1...・368ba4e5）の 569 候補の first_diff_w 分布を分析: A_w 比較は w ≤ min(W_C) で (6,20) 172/176・(12,14) 390/393 を排除・deep mimic は 4 + 3 本のみ。19 アンカー候補（deep mimic 7 本 + 各 first_diff 値の代表 12 本）を packed 路で再導出し g_hex・first_diff_w・min_w が全一致。A34-LEM の回帰検証も本キットの corpus で 578/578 再現。"
  - type: related
    target: K3266
    note: "補題系列の系譜: A2-LEM（K3266・w=2・約数ルート）→ A34-LEM（K3268・w=3,4・ペア和ハッシュ・A_2=0 仮定）→ A56-LEM（本項目・w=5,6・3-和ハッシュ・仮定不要）。A56-LEM は A_2 > 0 の 95 符号にも適用でき（A34-LEM の枠外を解消）、全 673 符号で検証。"
  - type: related
    target: K3263
    note: "CYC-OBS の dim 25 軽い 7 ケースへの適用。(3,24) は初めてプレフィルタのみ（A34-LEM 5 本 + A56-LEM 7 本 = 全 12 候補）で決着したケース（全語列挙 0 回）。W_C の A_6 = 276 > 0（min 6）が A56-LEM プレフィルタを決定的にした最初のケース。"
  - type: related
    target: K3319
    note: "本項目の open_questions（残る重い 3 ケースの掃引・A56-LEM の w ≥ 7 拡張）を K3319 が解決: (6,21)/(10,18)/(12,15) とも非 cyclic で境界 61/61 完結・A78-LEM（w = 7, 8・全称・証明つき）を確立。"
  - type: related
    target: K3225
    note: "境界の有限陈述を更新: gcd > 1 ∧ dim ≤ 24 ⟹ 非 cyclic（51/51・K3268）に加え、dim 25 は 7/10 掃引済み（本項目）で dim ≤ 25 境界は 58/61。⟸（min(m,n) = 2 なら cyclic）は引き続き K3225 全称定理。"
artifacts:
  - research/experiments/emxen-a56-dim25-1650z-20261225/README.md
  - research/experiments/emxen-a56-dim25-1650z-20261225/scripts/emxen_a56_dim25_verify.py
  - research/experiments/emxen-a56-dim25-1650z-20261225/outputs/emxen_a56_dim25_verify.json
  - research/experiments/emxen-a56-dim25-1650z-20261225/outputs/emxen_a56_dim25_verify.log
open_questions: "（2026-12-25 2245z 更新: 本項目の open はすべて解決済み）全称証明は THM-GCD-NONCYC（K3276）が完了。残る 3 ケース (6,21)/(10,18)/(12,15) の掃引は K3319 が完了（境界 61/61・CYC-OBS 独立ルート確認）。A56-LEM の w ≥ 7 拡張は A78-LEM（K3319）が完了。|Aut(E_4×E_6)| は K3273 で解決済み。"
date: 2026-12-25
session: 2026-12-25 1650z fastlane
---

# A56-LEM（A_5/A_6全称判定）+ dim 25 境界調査・軽い 7 ケース掃引 + PRUNE-YIELD（K3268 open の解決）

（K番号について: K3269 は出版前に search_commits で空き確認。）

## 主張

1. **A56-LEM（全称・初等・証明つき・A34-LEM の w = 5, 6 拡張）**:
   g | x^N+1（g = 1 を含む）について p_i := x^i mod g とおく
   （⟨g⟩ = {c : deg c < N, g | c} なので重量 w 語 ⟺ p-和 0 の
   w 点部分集合・K3268 と同一の設定）。このとき:
   - **A_5 = #{({i,j}, K): {i,j} ∩ K = ∅, p_i + p_j = Σ_{k∈K} p_k} / 10**
     （K は 3 点集合）
   - **A_6 = #{({A,B}): A ∩ B = ∅, Σ_A p = Σ_B p} / 10**
     （A, B は 3 点集合・{A,B} は順序なし）
   証明: 零和 5 点集合 S の各 pair {i,j} ⊂ S（C(5,2) = 10 個）は
   補 3 点集合 K = S∖{i,j} で p_i+p_j = Σ_K p を満たし（Σ_S = 0）、
   逆に pair と互いに素な 3 点集合で pair-和 = 3-和ならその和集合は
   零和 5 点集合（全単射 × 10）。6 点集合は C(6,3)/2 = 10 個の
   3 点分割を持ち、零和 ⟺ 各分割の両側 3-和が等しい。
   **A_2 = 0（p_i 相異なる）を仮定しない**（A34-LEM との相違・
   disjointness を明示的に課すため・共有元を持つ組は和の等式を
   満たしうるが 5/6 点集合を定めないので除外）。
   計算量 O(N^3)（3-和ハッシュ）。割り切れ (cnt % 10 == 0) 自体が
   補題主張の機械検証。
   検証: N ∈ {10,12,14,15,18,20,21,22,24,26,28,30,33,34,35,36} の
   全 673 候補（1 ≤ dim ≤ 18・**A_2 > 0 の 95 符号を含む**）で
   ハッシュ路 A_5/A_6 と全語列挙 A_5/A_6 が完全一致（mismatch 0）・
   A34-LEM の A_3/A_4 も A_2 = 0 の 578 符号で回帰一致。
2. **DIM25-SURVEY（computed・有限完全）**: dim 25
   （dim_of = m+n−3（両偶）・m+n−2（それ以外））の
   3 ≤ m ≤ n・gcd > 1 はちょうど **10 ケース**（機械列挙）:
   (3,24) N=72・候補 12・(4,24) N=96・13・(6,21) N=126・**1731**・
   (6,22) N=132・12・(8,20) N=160・7・(9,18) N=162・1・
   (10,18) N=180・255・(12,15) N=180・255（N=180 を共有）・
   (12,16) N=192・13・(14,14) N=196・9
   （候補数は指数列挙 × 母関数係数の二重一致）。
   **全 10 ケースで全候補 A_2 = 0（a2kill = 0）**。
   a34 kill は (3,24) 5 本・(4,24) 1 本のみ（dim 23 重い 2 ケース
   では 0 だったのと対照的・W_C の min が 6/8 と小さいケースで
   初めて kill が発生）。a56 kill は (3,24) **7 本（a34 生存者
   全滅）**・(4,24) 5 本・(6,22) 1 本。
3. **DIM25-LIGHT-SWEEP（computed・有限完全）**: 軽い 7 ケース
   （(3,24)・(4,24)・(6,22)・(8,20)・(9,18)・(12,16)・(14,14)）は
   **全候補が W_C と不一致 → 7 ケースとも非 cyclic**:
   - (3,24): 12 候補 = a34 5 + a56 7（**プレフィルタのみで決着・
     全語列挙 0 回・プロジェクト初**）。W_C は min 6・A_6 = 276
     （form × mask × packed 三重一致）で、A56-LEM が
     (A_5, A_6) = (0, 276) 以外の候補を全排除。
   - (4,24): 13 = 1 + 5 + 7 列挙・(6,22): 12 = 0 + 1 + 11・
     (8,20): 7 = 0 + 0 + 7・(9,18): 1 = 0 + 0 + 1・
     (12,16): 13 = 0 + 0 + 13・(14,14): 9 = 0 + 0 + 9
     （列挙は全語 2^25 語/候補・packed bulk-popcount 路・
     matches = 0）。
   - W_C は閉形式 × packed-basis の二重一致（全 10 ケース）・
     (3,24) は mask 列挙で三重。(9,18) の全候補（1 本）は
     Gray-code 参照路（独立実装）で全分布一致・W_C と不一致。
   - (14,14) の 9 候補はすべて A_5 = A_6 = 0 で first_diff_w ∈
     {14, 16}（W_C min 28 に対し mid-weight で初めて差が出る・
     低重量プリフィルタ無効の実例）。
4. **PRUNE-YIELD（K3268 出版 JSON の分析・computed）**:
   569 候補の first_diff_w 分布:
   - (6,20): {6: 2, 8: 21, 10: 22, 12: 127, 20: 1, 24: 1, 32: 2}
   - (12,14): {8: 2, 12: 29, 14: 38, 16: 45, 18: 24, 20: 16,
     21: 22, 24: 214, 28: 3}
   **A_w 係数比較は w ≤ min(W_C)（12 / 24）で 172/176・390/393 を
   排除**し、残る deep mimic は (6,20) 4 本（first_diff ≤ 32）・
   (12,14) 3 本（28）のみ。分布表は K3268 JSON（sha256
   aea6adc1...・出版 368ba4e5）からの写取で、**19 アンカー候補**
   （deep mimic 7 本 + 各 first_diff 値の代表 12 本）を本キットの
   packed 路で再導出し first_diff_w・min_w・g | x^N+1 が全一致
   （写取の検証）。dim ≥ 25 の重いケースでは A_2〜A_6 プレフィルタ
   → 生存者全語列挙が最適戦略であることを定量化。
5. **COVERAGE-DIM25（有限全称・機械検証）**: 3 ≤ m ≤ n・gcd > 1・
   dim ≤ 25 は **61 ケース**（dim ≤ 24 の 51 + dim 25 の 10）。
   掃引済み **58**（51 + 本項目の 7）。残る 3 ケース（次回レーン）:
   (6,21) 1731 候補（プロジェクト最大・a34 kill 0・A56 プレフィルタ
   は C(126,3) ≈ 33 万 triple/候補で全候補 ~15-30 分と推定）・
   (10,18)/(12,15) 255 候補（N=180 共有）。
6. **FAC（computed・機械検証）**: x^N+1 の既約因子分解を新規 9 N
   （72, 96, 126, 132, 160, 162, 180, 192, 196）で scratch から導出
   （N=196 は Φ_49/Φ_98 の 21 次因子 ×2・mult=4・N=192 は mult=64）。
   K3267 JSON の 14 N の hex 表と全一致（アンカー・N=160 は
   dim 25 の (8,20) とアンカーの両方で重複確認）。
7. **WC-BASIS-GEN（技術的寄与）**: E_m×E_n の明示基底の一般次元版。
   K3268 の wc_basis は両偶（ident あり・m+n−3 本）専用だった
   （dim 23 の両ケースは両偶）。本キットは ident なし
   （m または n が奇数・m+n−2 本・v_b を b = 1..n−1 まで取る）を
   含む一般版を実装し、閉形式 × mask × packed で検証
   （(3,24) 三重・他 9 ケース form × packed 二重）。

## 検証（computed・有限完全・決定的）

単一ファイル検証器 scripts/emxen_a56_dim25_verify.py
（stdlib のみ・決定的・約 4.2 分・別 cwd 再実行で log byte-identical・
JSON は meta.elapsed_sec 以外 byte-identical）が **6 checks ALL PASS**:
- **fac_verify**: K3267 アンカー 14 N 全一致 + 新規 9 N。
- **a56lem_small**: 673 符号（A_2 > 0 の 95 を含む）で A_5/A_6 の
  ハッシュ路 == 全語列挙（mismatch 0）・A34-LEM 回帰 578/578・
  A2-LEM 再検証 673/673。
- **dim25_survey_sweep**: 10 ケースの候補数二重路・W_C 二重/三重路・
  プレフィルタ統計・軽い 7 ケース matches = 0。
- **ref_cross**: (9,18) 全候補で Gray 参照路 == packed 路。
- **prune_yield**: 分布表整合（総数 176/393・cum@12 = 172・
  cum@24 = 390）+ 19 アンカー再導出全一致。
- **coverage_dim25**: 61 ケース（51 + 10）・掃引 58・繰越 3。

## エピステミック状態

- A56-LEM は全称・初等（上記の証明・検証器 docstring に同一内容）。
  673 符号の一致は有限検証であって証明の代わりではない
  （証明は紙の上で完結）。
- 7 ケースの「非 cyclic」判定は証明済み（CYC-OBS の有限完全適用）。
  うち (3,24) は A34/A56-LEM プレフィルタのみ（全語列挙なし）で、
  排除根拠はすべて重量枚挙子係数の不一致（A_3/A_4/A_5/A_6）で
  ある点を明示（プレフィルタ kill = W 不一致の証明）。
- 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の全称予想は**未証明のまま**
  （dim ≤ 25 で 58/61 ケースまで計算証拠・一般論なし）。
- PRUNE-YIELD の分布表の出典は K3268 出版 JSON（写取・アンカー
  再導出で検証済み・出版 JSON 自体は main で byte-exact 検証済み）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
