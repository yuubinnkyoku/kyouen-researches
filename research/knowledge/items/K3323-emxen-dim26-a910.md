---
id: K3323-emxen-dim26-a910
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, weight-enumerator, quad-sum-hash, five-sum-hash, coverage-check, negative-result, dim-26, prefilter, gcd, memory-constraint, determinism
aliases: [A910-LEM weight-9 and weight-10 criterion via quad-five and five-five sums, A910-LEM universal without A2=0 assumption, E_7xE_21 not cyclic 4 candidates dim-26 sweep, gcd>1 boundary 62/62 dim<=26 complete, x^147+1 squarefree 10 factors with x^21+1 substructure, deep mimic band min_w 12 first_diff_w 12 all 4 candidates]
relations:
  - type: resolves-open
    target: K3319
    note: "K3319 open_questions「A78-LEM の w ≥ 9, 10 拡張 (A_9/A_10・C(36,5)=376,992 の 5-和ハッシュ)」と「dim 26 の境界掃引 (7,21) (N=147)」を解決: A910-LEM (w=9,10・全称・証明つき) を確立し 673 符号バッテリーで全語列挙と完全一致・(7,21) 全 4 候補非 cyclic で境界 62/62 完結。"
  - type: related
    target: K3276
    note: "THM-GCD-NONCYC (全称証明済み) の dim 26 延長に対する CYC-OBS 独立ルート (重量枚挙子・Aut-free) による計算確認。"
  - type: related
    target: K3269
    note: "補題系譜: A2-LEM (w=2・約数ルート) → A34-LEM (w=3,4・ペア和ハッシュ) → A56-LEM (w=5,6・3-和ハッシュ) → A78-LEM (w=7,8・3-和×4-和) → A910-LEM (本項目・w=9,10・4-和×5-和・5-和×5-和・O(N^5))。"
  - type: related
    target: K3225
    note: "境界の有限陈述を完結: gcd > 1 ∧ dim ≤ 26 ⟹ 非 cyclic (62/62)。⟸（min(m,n) = 2 なら cyclic）は引き続き K3225 全称定理。全称版は THM-GCD-NONCYC (K3276)。"
artifacts:
  - research/experiments/emxen-dim26-a910-0230z-20261226/README.md
  - research/experiments/emxen-dim26-a910-0230z-20261226/scripts/emxen_dim26_a910_verify.py
  - research/experiments/emxen-dim26-a910-0230z-20261226/outputs/out-a910_battery-coverage-fac147-sweep721.json
  - research/experiments/emxen-dim26-a910-0230z-20261226/outputs/out-a910_battery-coverage-fac147-sweep721.log
  - research/experiments/emxen-dim26-a910-0230z-20261226/outputs/run-all.log
  - research/experiments/emxen-dim26-a910-0230z-20261226/outputs/MANIFEST-sha256
open_questions: "A910-LEM の w ≥ 11 拡張: A_11 = #{互いに素な (5-集合, 6-集合): 5-和=6-和}/462（零和 11-集合は C(11,5)=462 対・6-和ハッシュは C(36,6)=1,947,792 で実行可能圏）・A_12 = #{互いに素な 6-集合対: 6-和相等}/462（C(12,6)/2=462）。dim 27 境界掃引: gcd>1 ∧ dim=27 は (6,24) N=144・(8,22) N=176・(10,20) N=200・(12,18) N=216・(14,16) N=224 の 5 ケース（候補数は手計算で 30/1/4/16/55・要機械二重路確認・全語 2^27 列挙は 1 候補あたり約 4-5 倍重）。"
date: 2026-12-26
session: 2026-12-26 0230z fastlane
---

# A910-LEM（A_9/A_10 全称判定）+ dim 26 境界掃引・62/62 完結（K3319 open の解決）

（K番号について: K3323 は出版前に main 上の空きを確認。）

## 主張

1. **A910-LEM（全称・初等・証明つき・A78-LEM の w = 9, 10 拡張）**:
   g | x^N+1（g = 1 を含む）について p_i := x^i mod g とおく
   （⟨g⟩ = {c : deg c < N, g | c} なので重量 w 語 ⟺ p-和 0 の
   w 点部分集合・K3268/K3269/K3319 と同一の設定）。このとき:
   - **A_9 = #{(4-集合 T, 5-集合 U): T ∩ U = ∅, Σ_T p = Σ_U p} / 126**
   - **A_10 = #{(互いに素な 5-集合対 {T,U}): Σ_T p = Σ_U p} / 126**
   （{T,U} は順序なし）
   証明: 零和 9 点集合 S の各 4 点部分集合 T ⊂ S（C(9,3)=35 個と
   同一の全単射論法・C(9,4) = 126 個）は補 5 点集合 U = S∖T で
   Σ_T p = Σ_U p（Σ_S = 0・char 2）を満たし、逆に互いに素な (T, U)
   で 4-和 = 5-和なら T ∪ U（9 点）は零和（全単射 × 126）。
   10 点集合は C(10,5)/2 = 126 個の順序なし 5 点分割を持ち、
   零和 ⟺ 各分割の両側 5-和が等しい。
   **A_2 = 0 を仮定しない**（A56/A78-LEM と同様・disjointness を
   明示的に課す）。計算量 O(N^5)（5-和ハッシュ・N = 36 で
   C(36,5) = 376,992 が実行可能圏）。
   割り切れ (cnt % 126 == 0) 自体が補題の機械検証。
   検証: K3319 と同じ 673 符号バッテリー
   （N ∈ {10,...,36}・dim ≤ 18・**A_2 > 0 の 95 符号を含む**）で
   ハッシュ路 A_9/A_10 が全語列挙と完全一致（mismatch 0）・
   A_5..A_8 も同一ループで回帰一致。A_9 > 0 は 125 符号
   （max 48,620）・A_10 > 0 は 403 符号（max 92,252）。
2. **FAC-147（computed・有限完全）**: x^147+1（147 = 3·7² 奇 →
   squarefree・mult 1）= 10 既約因子・degs [1, 2, 3, 3, 6, 6, 21, 21,
   42, 42] を scratch から導出（積検証・is_irred 全因子）。
   二重構造: 21 | 147 より x^21+1 の 6 因子（degs [1,2,3,3,6,6]）は
   部分集合（残り 4 因子は degs [21,21,42,42]）。
   候補数（deg g = 121）は指数列挙 × 母関数係数の二重路で **4**
   （手計算「除外因子族 {21,3,2} の 2×2×1 = 4 通り」と一致）。
3. **SWEEP-721（computed・有限完全）**: (7,21) N=147・dim 26 の
   全 4 候補を A2 → A34 → A56 プリフィルタ（W_C: min 14・
   A_2..A_10 = 0）で処理すると**全候補生存**（A_2..A_6 = 0 で
   W_C と一致）→ 全語 2^26 列挙（packed bulk-popcount 路 +
   Gray 参照路クロスチェック 4/4 一致）で全候補 W 不一致:
   - 4 候補とも min_w = 12・A_3..A_10 = 0・**first_diff_w = 12**
     （A_12 > 0 vs W_C の A_12 = 0）の deep mimic 帯。
   - **matches = 0 → (7,21) 非 cyclic**。
   - a78/a910 プリフィルタ（O(N^4)/O(N^5)）は N = 147 で
     C(147,4) = 19.4M・C(147,5) = 534M がメモリ制約を超えるため
     適用外（バッテリー規模 N ≤ 36 の道具・全語列挙が全係数比較で
     決着）。W_C min 大 → 低重量プリフィルタ無効の
     (10,18)/(12,15) 型（K3319 PRUNE-YIELD）と整合。
4. **COVERAGE-DIM26（有限全称・機械検証）**: 3 ≤ m ≤ n・gcd > 1・
   dim ≤ 26 は 62 ケース（dim ≤ 25 の 61 + dim 26 の (7,21) のみ）で
   **全て掃引済み →「gcd > 1 ∧ dim ≤ 26 ⟹ 非 cyclic」の有限陈述が
   62/62 で完結**（K3319 の 61/61 から 1 ケース追加）。
   全称版は THM-GCD-NONCYC（K3276）が既に証明済みで、本結果は
   CYC-OBS（重量枚挙子・Aut-free）独立ルートによる計算確認。

## 検証（computed・有限完全・決定的）

単一ファイル検証器 scripts/emxen_dim26_a910_verify.py
（stdlib のみ・決定的・K3319 kit 全関数の逐語移植 + a910_hash +
候補単位 checkpoint・resume-safe）が 4 checks **ALL PASS**:
- **fac147**: x^147+1 の scratch 因子分解（積検証・is_irred・
  x^21+1 部分集合構造）+ 候補数二重路（enum × 母関数 = 4）。
- **a910_battery**: 673 符号で A_9/A_10 ハッシュ路 == 全語列挙
  （mismatch 0）+ A_5..A_8 回帰。checked=673・a2pos=95 を assert。
- **sweep721**: 4 候補・プリフィルタ + 生存者 4 本の全語 2^26
  列挙（Gray クロスチェック込み）・matches = 0。
- **coverage**: 62 ケース・掃引 62/62。
決定性: 別 cwd で全 stage を fresh に再実行し checks 部分が
byte-identical（out-det witness・経過時間は除外比較）。
resume-safe: 初回実行の a78 段巻き込み版を kill した後、
バッテリー ckpt から再開して 2 分で完走（ckpt 機構の実証）。

## エピステミック状態

- A910-LEM は全称・初等（上記の証明・検証器 docstring に同一内容）。
  673 符号の一致は有限検証であって証明の代わりではない
  （証明は紙の上で完結）。
- (7,21) の「非 cyclic」判定は CYC-OBS の有限完全適用（計算結果）。
  全称定理 THM-GCD-NONCYC（K3276）は別ルートで証明済みであり、
  本結果はその独立確認（相互検証）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
