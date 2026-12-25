# e2n-boundary-2030z-20261225: E2N-BOUNDARY — E_2×E_n の Aut 同定・full 2n-cycle 計数・単一類・A 交叉（K3279）

session: 2026-12-25 1930z fastlane 第3成果（K3279 として出版）

## 目的

K3297（emxenreconcile・K3277→K3297 リナンバー後）の merged open #4
「E_2×E_n の Aut = C_2≀S_n と #full = (n−1)!·2^{n−1} = |Aut|/(2n) 単一類の
既存扱い確認」を解決する定理パッケージ E2N-BOUNDARY の検証キット。
K3221-K3225（oddq スレッド）は E_2×E_n の cyclic 構造（生成多項式 x^n+1 等）
を扱うが Aut 同定・#full 計数は含まないことを確認済み（新規領域）。

主張（すべて全称・紙証明は K 項目本文）:

1. **COR-E2N-AUT**: n ≥ 3 で **Aut(E_2×E_n) = C_2≀S_n**（ペア保存置換群
   π(2j+i) = 2τ(j) + (i⊕ε(j))）で **|Aut| = 2^n·n!**。
   n = 2 は例外（E_2×E_2 = 反復符号 {0,1}・Aut = S_4 = 24）。
   n = 1 は C_2 = S_2（wreath と整合）。
   証明: R(p,q) ⟺ X(p) = X(q) ∀X ∈ C が Aut 不変な二項関係で、
   n ≥ 3 では R(p,q) ⟺ 同列（ペア）。ゆえに Aut はペア構造を保存し
   Aut ≤ C_2≀S_n。逆にペア保存置換は [w;w] 型語を [w∘τ⁻¹; w∘τ⁻¹] に
   写すので C_2≀S_n ≤ Aut（W = F₂^n（n 奇）は τ 不変全体・
   W = E_n（n 偶）は重量保存で τ 不変）。
2. **COR-E2N-FULL**: n ≥ 3 で **full 2n-cycle ⟺ [τ は n-cycle ∧
   Σ_j ε(j) 奇]**。**#full = (n−1)!·2^{n−1} = |Aut|/(2n)** で
   **単一共役類**（C_Aut(c) = ⟨c⟩: full 2n-cycle の S_{2n} 内中心化群は
   ⟨c⟩ で wreath 内も ⟨c⟩・類サイズ |Aut|/(2n) = #full）。
3. **COR-E2N-SIGN**: **sgn(ε,τ) = (−1)^{Σε}**（列置換は sign(τ)^2 = +1・
   flip は各列 1 互換）。**Aut ∩ A_{2n} = {Σε 偶}**（指数 2・
   |Aut ∩ A| = 2^{n−1}·n!）。full は Σε 奇なので全て奇置換で
   R(Aut ∩ A_{2n}) = ∅（2n 偶・K3278 REMARK-EVEN-TRIVIAL と整合・
   LEM-HN-SIGN の C_2≀S_n 類似）。

## 構成

- `scripts/verify_e2n.py` — 単一ファイル検証器（stdlib のみ・決定的・約 0.3 秒）
- `outputs/verify_e2n.json` — 機械可読結果（決定的・elapsed なし）
- `outputs/verify_e2n.log` — 全行ログ（決定的）
- `MANIFEST-sha256` — 上記 3 ファイルの SHA-256

## checks（5 個・ALL PASS）

1. **code_model** — n=2..6: E_2×E_n = {[w;w] : w ∈ W}（W = F₂^n（n 奇）/
   E_n（n 偶））を生成元モデル（u ∈ E_2・v ∈ E_n・X(2j+i) = u_i⊕v_j）
   の全列挙像と直接照合・dim = n − [n 偶]。
2. **aut_brute** — n=2,3,4: S_{2n} 完全列挙（24, 720, 40320 置換全部）で
   |Aut| = 24, 48, 384（emxenreconcile R6 出版値回帰）。
   n ≥ 3 では brute Aut が構成した C_2≀S_n と集合として完全一致。
3. **full_census** — n=3,4,5: C_2≀S_n 完全列挙（48, 384, 3840 元全部）:
   full ⟺ criterion の両方向完全一致・#full = 8, 48, 384 =
   (n−1)!·2^{n−1}・全 full 奇・C_Aut(c) = ⟨c⟩（各 full の中心化群が
   その冪集合と完全一致）・共役軌道サイズ = #full（単一類の直接確認）。
4. **sign_formula** — n=3,4,5: 全要素で sgn = (−1)^{Σε}（違反 0）・
   |Aut ∩ A_{2n}| = 2^{n−1}·n!（指数 2・直接計数）。
5. **regressions** — emxenreconcile R6 値・K3225 cyclic 主張との整合
   （#full > 0 ⟺ cyclic・K3223 の cyclic 同値基準）・K3278
   REMARK-EVEN-TRIVIAL（全 full 奇）・K3259 FULL-CYC-CLASS 枠組み
   （#full = |Aut|/N・単一類）との接続。

## 決定性・運用

- stdlib のみ（itertools・json・math・os・sys・time のみ使用・time は
  計測に出力しない）・乱数なし・別 cwd 再実行で log/JSON byte-identical
  確認済み。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo
  checkout なし運用（repo 慣例開示）。
- 全称主張の紙証明は K 項目本文。本キットは有限アンカー
  （n ≤ 6 の完全列挙）で、全称はこれに依存しない初等証明で確立。
