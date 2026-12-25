# aint2-even-2030z-20261225: A-INTERSECT-2 — leak 族の A_{4n} 交叉と偶数側の自明性（K3278）

session: 2026-12-25 1930z fastlane 第2成果（K3278 として出版）

## 目的

K3277 open「leak 族（Aut(E_4×E_n) = H_n 等・K3273/K3275）の A_N 交叉の類構造」
と「N 偶での A_N 交叉族」、K3264 open「leak 家族 Aut(E_m×E_n) ∩ A への本枠組み
の適用」を解決する定理パッケージ A-INTERSECT-2 の検証キット。

主張（すべて全称・紙証明は K 項目本文）:

1. **LEM-HN-SIGN**: H_n = {(A,g,τ)}（K3273・4n 点作用 π(4j+x) =
   4τ(j)+(Ax⊕g(j))）の要素の置換符号は **sign(A,g,τ) = sign(A)^n**。
   ここで sign(A) は A ∈ GL(2,2) の F₂²∖{0}（3 点）上の符号
   （ord 1,3: +1・ord 2: −1）。証明: π = t_{g∘τ⁻¹} ∘ m_A ∘ σ_τ で
   列並進 t_h は各列で id か固定点なし対合（二重互換・常に偶）・
   列置換 σ_τ は sign(τ)^4 = +1・m_A は各列に sign(A)。
2. **COR-HN-A-ODD**: n ≥ 3 奇では H_n ∩ A_{4n} =
   {(A,g,τ) : ord A ∈ {1,3}}（A 射影の核・指数 2）で
   **|H_n ∩ A_{4n}| = 3·4^n·n!**。R(H_n ∩ A_{4n}) = ∅（REMARK 参照）。
3. **COR-GN-EVEN**: n ≥ 6 偶では G_n = {(A,g,τ) : XOR_j g(j) = 0}
   （K3256/K3273・Aut(E_4×E_n)）は sign(A)^n = +1 なので
   **G_n ≤ A_{4n}**（|G_n| = 6·4^{n−1}·n!・n=6 で 4,423,680 元全部が偶）。
   R(G_n) = ∅ は K3273 COR-NO4N（criterion (A+I)G≠0 が Σg=0 で死ぬ）。
4. **REMARK-EVEN-TRIVIAL**: 長さ L の cycle は符号 (−1)^{L−1} なので
   **L 偶の full L-cycle は常に奇置換**。ゆえに点数が偶数の族の A_N 交叉は
   full cycle を持たない: grid 片側偶（mn 偶）・Hol(C_N) N 偶（K3264
   THM-EVHOL 1 と同一結論）・leak (4,n) 全 n（4n 偶）。K3277 open の
   「N 偶での A_N 交叉族」はこの自明性で閉じる（E_N = {a ≡ 1 mod 4} の
   軌道論が未整理、という問いの答え: 交叉は空なので整理すべきものがない）。

## 構成

- `scripts/verify_aint2.py` — 単一ファイル検証器（stdlib のみ・決定的・約 3.4 秒）
- `outputs/verify_aint2.json` — 機械可読結果（決定的・elapsed なし）
- `outputs/verify_aint2.log` — 全行ログ（決定的）
- `MANIFEST-sha256` — 上記 3 ファイルの SHA-256

## checks（6 個・ALL PASS）

1. **hn_sign_n3** — n=3 の H_3 完全列挙（2,304 元）: 符号公式違反 0・
   #full = 192（K3275 出版値）・全 full 奇・full の ord(A) = {2}・
   |H_3∩A_12| = 1152 = 3·4³·3!（直接計数）。
2. **hn_sign_factors** — n=5,6,7,8 の因子符号の完全検証:
   全 4^n 個の h で t_h 偶（n=8 は 65,536 個全部）・全 n! 個の τ で
   σ_τ 偶（n=8 は 40,320 個全部）・全 6 個の A で sign(m_A) = sign(A)^n・
   分解恒等式 π = t_{g∘τ⁻¹}∘m_A∘σ_τ を 3,000 標本で検証・
   直接符号 vs 公式を各 n 2,000+ 標本（n=6,8 は G_n 制約標本を含む）で検証。
   因子が全て完全検証済みなので、分解を通して公式は全要素に対して成立。
3. **hn_fulls** — n=5: full は criterion 集合（ord A=2 ∧ τ n-cycle ∧
   (A+I)G≠0）と完全一致（必要性は非 ord-2 A 完全・(A+I)G=0 完全の両方向
   0 反例）で #full = 36,864（K3275 出版値）・全 full 奇。
   n=7: criterion 方向を (A,g) 全組 × τ₀ で完全（24,576 組全部 full）。
4. **gn_even** — n=6: |G_6| = 4,423,680（K3273 出版値）・G_6 標本 6,144 元の
   直接符号全て +1・G_6 ∩ (ord-2 A, 6-cycle τ) の完全掃引 368,640 組が
   全部非 full（K3273 COR-NO4N 回帰）。n=8: |G_8| = 3,963,617,280 算術 +
   標本 6,144 元全部 +1。
5. **even_trivial** — Hol(C_N) N 偶 4..80（39 値）完全センサス:
   full の偶置換 0・#full(N) = 素冪成分センサスの積（CRT 乗法性・39/39 一致）。
   grid 片側偶 (2,3),(2,5),(3,4),(5,4),(3,8),(5,6): 全 full 奇・
   #full = (m−1)!(n−1)!。
6. **regressions** — K3275 #full（192, 36,864）・K3273 |Aut|（2,304, 737,280,
   4,423,680）・emxenreconcile（K3297）の (3,4)/(4,5)/(4,6) 値
   （#full = |Aut|/N 単一類計数と整合）・K3264 THM-EVHOL 1 even_n
   （N ≤ 20 偶の R(Hol∩A) = ∅ は check 5 に包含）。

決定性: stdlib のみ・乱数なし・別 cwd 再実行で log・JSON とも
byte-identical（elapsed は出力に含めない設計）。

## エピステミック状態

- LEM-HN-SIGN / COR-HN-A-ODD / COR-GN-EVEN / REMARK-EVEN-TRIVIAL は
  **全称証明**（紙・初等）。機械検証は有限アンカー（H_3 完全列挙・
  n=5,6,7,8 の因子完全検証 + 標本・n=5 full 完全・n=7 criterion 方向完全・
  Hol N ≤ 80 偶・grid ≤ (5,6)）であり、定理の本体は紙の上にある。
- REMARK-EVEN-TRIVIAL は (−1)^{L−1} の一行観察だが、K3277 open の
  偶数側問いを閉じ、K3264 THM-EVHOL 1（N 偶 R = ∅）と同一結論を
  別ルート（cycle 符号の初等事実）から回収する。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費・check.py/build.py
  は repo checkout なし運用の慣例開示。
