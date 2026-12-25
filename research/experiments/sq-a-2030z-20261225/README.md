# sq-a-2030z-20261225: SQUARE-A — 正方ケースの A 交叉と積符号 Aut の R 完全分類（K3280）

session: 2026-12-25 1930z fastlane 第4成果（K3280 として出版）

## 目的

K3278 open の残件「m = n 正方の (S_m×S_m)⋊C_2 の A 交叉・転置の符号
(−1)^{m(m−1)/2} 次第」を解決し、積符号 Aut の A 交叉の full N-cycle
生存 R の完全分類 THM-PRODA-R にまとめる。

主張（すべて全称・紙証明は K 項目本文）:

1. **LEM-SQ-SIGN**: grid 作用 (σ,τ) ∈ S_m×S_n の mn 点符号は
   **sgn_{mn}(σ,τ) = sgn(σ)^n·sgn(τ)^m**（(σ,τ) = (σ,id)∘(id,τ)・
   (σ,id) は大きさ n の m ブロック置換）。転置 T の符号は
   **sgn(T) = (−1)^{C(m,2)}**（m(m−1)/2 個の互換）。
2. **COR-SQ-A**（m ≥ 3 正方・m ≠ 4・Aut = (S_m×S_m)⋊C_2 は K3234）:
   - **m 奇**: Aut∩A_{m²} は指数 2（|∩A| = (m!)²）で
     {(σ,τ): sgnσ = sgnτ} ⊔ T·{(σ,τ): sgnσ·sgnτ = sgn(T)}。
   - **m ≡ 2 (mod 4)**: grid 部は sgn^m = +1 で全偶・T は奇なので
     **∩A = S_m×S_m**（指数 2）。
   - **m ≡ 0 (mod 4)**: grid 部全偶・T 偶なので **Aut ≤ A_{m²}**
     （K3278 COR-GN-EVEN（G_n ≤ A_{4n}）の新しい同型現象）。
   - **全 m ≥ 3 で R(Aut∩A_{m²}) = ∅**: K3276（gcd(m,m) = m > 1 ⟹
     非 cyclic）+ K3223 criterion（cyclic ⟺ Aut が full cycle を含む）
     で R(Aut) = ∅。
3. **COR-SQ-AGL**（m = 4・Aut = AGL(4,2) は K3234/K3297）:
   **AGL(4,2) ≤ A_16**（transvection 生成: d ≥ 3 で各 transvection は
   2^{d−2} 個の 2-cycle = 偶・並進は 2^{d−1} 個 = 偶。d = 2 の
   AGL(2,2) = S_4 は例外）。**16-cycle なし**（ord(A,b) ∈ {ord A,
   2·ord A}・GL(4,2) の Sylow-2 = UT(4,2) は exponent 4 で order 8
   なし ⟹ order 16 なし）。よって m = 4 も m ≡ 0 (mod 4) 类に合流:
   **m ≡ 0 (mod 4)（m ≥ 4）で一様に Aut ≤ A_{m²}・R = ∅**。
4. **THM-PRODA-R**（m,n ≥ 2・完全分類）:
   **R(Aut(E_m×E_n)∩A_{mn}) ≠ ∅ ⟺ gcd(m,n) = 1 ∧ m,n 奇**。
   - (⇐) K3277 THM-GRID-A: (m-cycle, n-cycle) は full mn-cycle かつ
     sgn = (−1)^{(m−1)n+(n−1)m} = (−1)^{m+n} = +1（m,n 奇）。
   - (⇒) gcd > 1（m,n ≥ 3）は K3276 で R(Aut) = ∅・min(m,n) = 2 は
     K3279 で full 全奇・gcd = 1 ∧ mn 偶は K3278 REMARK-EVEN-TRIVIAL
     （L 偶の full cycle は常に奇）・m = n ≥ 3 は本項目 COR-SQ-A。
   これで積符号 Aut の A 交叉の R は全 (m,n) で決定完了
   （生存は「互いに素かつ両奇」のみ）。

## 構成

- `scripts/verify_sqa.py` — 単一ファイル検証器（stdlib のみ・決定的・約 4 秒）
- `outputs/verify_sqa.json` — 機械可読結果（決定的・elapsed なし）
- `outputs/verify_sqa.log` — 全行ログ（決定的）
- `MANIFEST-sha256` — 上記 3 ファイルの SHA-256

## checks（7 個・ALL PASS）

1. **sq_sign_factors** — m=3,5,6,8: (σ,id)/(id,τ) の完全符号センサス
   （S_8 は 40,320×2 全部）+ T 符号直接計算 + 乗法性の (3,3)/(5,5)
   完全検証（36/14,400 対）。因子が完全なので (σ,τ) = (σ,id)∘(id,τ)
   の乗法性を通して grid 部全体が検証済み。
2. **sq_census_33** — (3,3): S_9 完全列挙（362,880 置換）で |Aut| = 72
   （K3223/K3234 回帰）・構成群と集合一致・生成元 membership・
   |∩A| = 36 = (3!)²・構造一致・full 9-cycle 0。
3. **sq_census_55** — (5,5): 構成 28,800（K3234 回帰）の完全符号
   センサス: #even = 14,400 = (5!)²・∩A 構造一致・full 25-cycle 0
   （完全走査）。
4. **sq_census_66** — (6,6): 因子完全センサス（720+720）から grid 部
   518,400 全偶・T 奇 ⟹ ∩A = S_6×S_6・full 36-cycle 0（grid/T余剰
   とも完全走査・軌道早期打ち切り）。
5. **sq4_agl** — GL(4,2) 完全符号センサス: **20,160 全偶**
   （transvection 生成の直接アンカー）・GL(3,2) 168 全偶（d=3 回帰）・
   並進 16 全偶・AGL(4,2) 322,560 完全走査で 16-cycle 0。
6. **proda_r** — 分類の各枝の機械アンカー: (3,5)/(5,7) full 偶
   （正方向・K3277 回帰）・(3,4) CRT 対角シフト full 12-cycle 奇
   （gcd=1・mn 偶）・(2,2)/(2,3)/(2,4) full 全奇（K3279 回帰）・
   (3,6) S_3×S_6 完全走査 full 0（gcd>1・K3276 回帰）・
   (3,3)/(5,5)/(6,6)/(4,4) full 0（正方）。
7. **regressions** — K3223/K3234/K3297 R6/K3276/K3277/K3278/K3279。

## 決定性・運用

- stdlib のみ・乱数なし・別 cwd 再実行で log/JSON byte-identical 確認済み。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo
  checkout なし運用（repo 慣例開示）。
- 全称主張の紙証明は K 項目本文。本キットは有限アンカー（m ≤ 8 因子・
  m ≤ 6 完全列挙・AGL(4,2) 完全走査）で、全称はこれに依存しない
  初等証明（ブロック符号・transvection 生成・K3276/K3278/K3279 の
  既確立定理）で成立。
