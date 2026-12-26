---
id: K3319-emxen-dim25-heavy
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, weight-enumerator, triple-sum-hash, quad-sum-hash, coverage-check, negative-result, dim-25, prefilter, prune-yield, gcd, determinism, env-reset-recovery
aliases: [A78-LEM weight-7 and weight-8 criterion via triple-quad and quad-quad sums, A78-LEM universal without A2=0 assumption, E_6xE_21 not cyclic 1731 candidates project-largest sweep, E_10xE_18 not cyclic, E_12xE_15 not cyclic, gcd>1 boundary 61/61 dim<=25 complete, sweep621 a56 prefilter 1729 kills all A6=0, dim 25 heavy 3 cases first_diff_w distribution 765 candidates, env reset recovery byte-exact rebuild from main]
relations:
  - type: resolves-open
    target: K3269
    note: "K3269 open_questions「残る未掃引: dim 25 の (6,21)（1731 候補）・(10,18)・(12,15)（255 候補）の W 比較」と「A56-LEM の w ≥ 7 拡張（3-和×4-和 MITM・O(N^4)）」を解決: 3 ケースとも全候補 W_C と不一致で非 cyclic（境界 61/61 完結）・A78-LEM（w = 7, 8）を証明・機械検証。"
  - type: related
    target: K3276
    note: "THM-GCD-NONCYC（m,n ≥ 3 ∧ gcd>1 ⟹ E_m×E_n 非 cyclic・全称証明済み）の重い 3 ケースに対する CYC-OBS 独立ルート（重量枚挙子・Aut-free）による計算確認。K3276 open_questions が明記した独立ルートの価値への回答。"
  - type: related
    target: K3268
    note: "補題系譜: A2-LEM（w=2・約数ルート）→ A34-LEM（w=3,4・ペア和ハッシュ・A_2=0 仮定）→ A56-LEM（w=5,6・3-和ハッシュ・仮定不要）→ A78-LEM（本項目・w=7,8・3-和×4-和突合せ・仮定不要）。"
  - type: related
    target: K3266
    note: "A78-LEM は A_2 > 0 の符号にも適用可能（A2-LEM の枠外を解消・バッテリーの 95 符号を含む）。"
  - type: related
    target: K3225
    note: "境界の有限陈述を完結: gcd > 1 ∧ dim ≤ 25 ⟹ 非 cyclic（61/61）。⟸（min(m,n) = 2 なら cyclic）は引き続き K3225 全称定理。全称版は THM-GCD-NONCYC（K3276）。"
  - type: related
    target: K3323
    note: "本項目の open_questions（A78-LEM の w ≥ 9,10 拡張・dim 26 境界掃引 (7,21)）を K3323 が解決: A910-LEM（w = 9, 10・4-和×5-和・5-和×5-和・全称・証明つき）を確立し (7,21) 全 4 候補非 cyclic で境界 62/62 完結。"
artifacts:
  - research/experiments/emxen-dim25-heavy-2245z-20261225/README.md
  - research/experiments/emxen-dim25-heavy-2245z-20261225/scripts/emxen_dim25_heavy_verify.py
  - research/experiments/emxen-dim25-heavy-2245z-20261225/scripts/merge_final.py
  - research/experiments/emxen-dim25-heavy-2245z-20261225/outputs/emxen_dim25_heavy_verify.json
  - research/experiments/emxen-dim25-heavy-2245z-20261225/outputs/emxen_dim25_heavy_verify.log
  - research/experiments/emxen-dim25-heavy-2245z-20261225/outputs/out-a78_battery-fac-sweep621.json
  - research/experiments/emxen-dim25-heavy-2245z-20261225/outputs/out-sweep1018.json
  - research/experiments/emxen-dim25-heavy-2245z-20261225/outputs/out-sweep1215.json
  - research/experiments/emxen-dim25-heavy-2245z-20261225/outputs/MANIFEST-sha256
open_questions: "（2026-12-26 0230z 更新: 本項目の open はすべて解決済み）A78-LEM の w ≥ 9,10 拡張は A910-LEM（K3323）が完了（673 符号バッテリーで全語列挙と完全一致・A_2>0 の 95 符号を含む）。dim 26 境界掃引 (7,21) は K3323 が完了（全 4 候補非 cyclic・境界 62/62・CYC-OBS 独立ルート確認）。"
date: 2026-12-25
session: 2026-12-25 2245z fastlane
---

# A78-LEM（A_7/A_8全称判定）+ dim 25 重い 3 ケース掃引・境界 61/61 完結 + PRUNE-YIELD 拡大（K3269 open の解決）

（K番号について: K3319 は出版前に main 上の空きを確認。）

## 主張

1. **A78-LEM（全称・初等・証明つき・A56-LEM の w = 7, 8 拡張）**:
   g | x^N+1（g = 1 を含む）について p_i := x^i mod g とおく
   （⟨g⟩ = {c : deg c < N, g | c} なので重量 w 語 ⟺ p-和 0 の
   w 点部分集合・K3268/K3269 と同一の設定）。このとき:
   - **A_7 = #{(3-集合 T, 4-集合 U): T ∩ U = ∅, Σ_T p = Σ_U p} / 35**
   - **A_8 = #{(互いに素な 4-集合対 {T,U}): Σ_T p = Σ_U p} / 35**
   （{T,U} は順序なし）
   証明: 零和 7 点集合 S の各 3 点部分集合 T ⊂ S（C(7,3) = 35 個）は
   補 4 点集合 U = S∖T で Σ_T p = Σ_U p（Σ_S = 0）を満たし、
   逆に互いに素な (T, U) で 3-和 = 4-和なら T ∪ U（7 点）は零和
   （全単射 × 35）。8 点集合は C(8,4)/2 = 35 個の順序なし 4 点分割を
   持ち、零和 ⟺ 各分割の両側 4-和が等しい。
   **A_2 = 0 を仮定しない**（A56-LEM と同様・disjointness を明示的に
   課す・共有元を持つ組は和の等式を満たしうるが 7/8 点集合を定めない
   ので除外）。計算量 O(N^4)（3-和 × 4-和の突合せ・MITM）。
   割り切れ (cnt % 35 == 0) 自体が補題主張の機械検証。
   検証: K3269 と同じ 673 符号バッテリー
   （N ∈ {10,...,36}・dim ≤ 18・**A_2 > 0 の 95 符号を含む**）で
   ハッシュ路 A_7/A_8 が全語列挙と完全一致（mismatch 0）・
   A_5/A_6 も回帰一致。A_7 > 0 は 117 符号（max 31824）・
   A_8 > 0 は 505 符号（max 63090）。
2. **SWEEP-621（computed・有限完全）**: (6,21) N=126・全 1731 候補
   （プロジェクト最大）を A2→A34→A56 プレフィルタ + 生存者全語
   2^25 列挙で決着:
   - a2 kill 0・a34 kill 0・**a56 kill 1729**（kill 全部が
     (A_5, A_6) = (0, 0)・first_diff_w = 6・A_6 値分布は {0: 1729}
     で W_C の A_6 = 21 と一致する候補はプレフィルタ生存者のみ）。
   - 生存者 2 本（g = 0x2c58b000000b162c000002c58b・
     0x3468d000000d1a34000003468d・deg 101）: ともに
     (A_5, A_6) = (0, 21)・min_w = 6 で W_C の (A_5, A_6, min) と
     一致するが first_diff_w = 27 で上位係数が不一致 →
     **matches = 0 → (6,21) 非 cyclic**。両生存者とも Gray 参照路
     （独立実装）== packed 路。
3. **SWEEP-1018 / SWEEP-1215（computed・有限完全）**:
   (10,18)・(12,15)（N=180 共有・255 候補ずつ）は a2/a34 kill 0・
   全候補全語 2^25 列挙で **matches = 0 → ともに非 cyclic**。
   - (10,18): W_C min 20・(A_5, A_6) = (0, 0)。
     first_diff_w 分布 {10: 5, 12: 28, 16: 5, 18: 33, **20: 175**,
     24: 2, 30: 3, 32: 2, 36: 2}（69% が min で一致する deep
     mimic 帯・W_C との不一致は全て w ≤ 36 で確定）。
   - (12,15): W_C min 12・(A_5, A_6) = (0, 0)。
     first_diff_w 分布 {10: 5, **12: 228**, 18: 4, 20: 5, 24: 3,
     30: 10}（89% が min で一致）。
   - cand#0 は両ケースとも Gray 参照路 == packed 路。
4. **COVERAGE-DIM25（有限全称・機械検証）**: 3 ≤ m ≤ n・gcd > 1・
   dim ≤ 25 の 61 ケース（dim ≤ 24 の 51 + dim 25 の 10）が
   **全て掃引済み →「gcd > 1 ∧ dim ≤ 25 ⟹ 非 cyclic」の有限陈述が
   61/61 で完結**（K3269 の 58/61 から 3 ケース追加）。
   全称版は THM-GCD-NONCYC（K3276）が既に証明済みで、本結果は
   CYC-OBS（重量枚挙子・Aut-free）独立ルートによる計算確認。
5. **PRUNE-YIELD 拡大（computed）**: 重い 3 ケース 765 候補の
   first_diff_w 分布を記録（上記）。(6,21) では A56 プレフィルタが
   99.9% の候補を排除（1729/1731・残り 2 本の全語列挙のみ）で、
   「A_6 > 0 のケースでは a56 プレフィルタ → 生存者列挙が最適」
   （K3269 PRUNE-YIELD の予測）を最重ケースで確定。(10,18)/(12,15)
   では W_C の min が大きくプレフィルタ kill 0・全語列挙が必須
   （255 候補 × 2^25 語を約 38/27 分で決着）。
6. **FAC-126/180（computed・機械検証）**: x^126+1 = (x^63+1)^2
   （13 因子 × mult 2・K3267 anchor 63 と照合）・
   x^180+1 = (x^45+1)^4（8 因子・degs [1,2,4,4,4,6,12,12] × mult 4）を
   scratch から導出。候補数は指数列挙 × 母関数係数の二重路で
   1731/255/255（K3269 出版 JSON と完全一致）。

## 検証（computed・有限完全・決定的）

単一ファイル検証器 scripts/emxen_dim25_heavy_verify.py
（stdlib のみ・決定的・K3269 kit 全関数の逐語移植 + a78_hash +
候補単位 checkpoint・resume-safe）が 3 lane 構成で **6 checks
ALL PASS**（正規最終成果は scripts/merge_final.py が stage JSON を
機械マージ・coverage は swept_all=True で 61/61）:
- **fac**: x^126+1/x^180+1 の scratch 因子分解 + K3267 anchor 63 照合
  + 候補数二重路（enum × 母関数）= K3269 出版値。
- **sweep621**: 1731 候補・a2/a34/a56 プレフィルタ + 生存者 2 本の
  全語 2^25 列挙（Gray クロスチェック込み）・matches = 0。
- **sweep1018 / sweep1215**: 255 候補ずつの全語 2^25 列挙
  （packed bulk-popcount 路）・matches = 0。
- **a78_battery**: 673 符号で A_7/A_8 ハッシュ路 == 全語列挙
  （mismatch 0）+ A_5/A_6 回帰。
- **coverage**: 61 ケース・掃引 61/61。
回帰: (9,18) 1 候補・(14,14) 9 候補の g_hex・first_diff_w・min_w が
K3269 出版 JSON と完全一致（逐語移植の検証）。
決定性: a78 stage を別 cwd で再実行し detail が byte-identical
（env reset 前後の 2 回・out-det witness）。

## 障害と回復の記録（23:33Z env reset）

- 21:31Z env reset（2125z disclosure）に続き、本セッション中の
  23:33Z にも env reset が発生し、ローカルの laneC 完了出力
  （out-sweep1215・23:30Z 完了・出版前）とマージ成果が喪失。
- 回復: laneA/laneB 出力と検証器は result1/result2 として main に
  出版済みだったため、main から取得して git blob SHA-1 が
  4/4 一致（byte-exact 復元）を確認の上、sweep1215 のみ再実行
  （候補単位 checkpoint 付き・約 27 分）して同一結果を再取得。
  再実行の cand#0 gray==packed True・a78 別 cwd 再実行 byte-identical
  で決定性を確認。
- 教訓: 重い計算は完了したら段階出版（本セッションの result1/result2
  分割が効いた）。env reset 後は main からの byte-exact 復元 +
  再実行で喪失観察を検証できる。

## エピステミック状態

- A78-LEM は全称・初等（上記の証明・検証器 docstring に同一内容）。
  673 符号の一致は有限検証であって証明の代わりではない
  （証明は紙の上で完結）。
- 3 ケースの「非 cyclic」判定は CYC-OBS の有限完全適用
  （計算結果）。全称定理 THM-GCD-NONCYC（K3276）は別ルートで
  証明済みであり、本結果はその独立確認（相互検証）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
