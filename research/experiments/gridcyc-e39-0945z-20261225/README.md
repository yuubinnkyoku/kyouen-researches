# gridcyc-e39（K3253 キット）

高速レーン 2026-12-25 0945z セッション（0930z の続き・第2キット）。
K3254（emxen-gcd-cyclic・出版時 K3252 から再採番）の
open question「残りの gcd>1 積ケースの cyclic 判定と全称予想の検証」に
直接着手し、2つの成果を出版する:

1. **GRID-CYC 補題（全称・証明付き）**: grid 形の点置換
   π(i,j) = (σ(i), τ(j)) が full mn-cycle ⟺ σ が m-cycle・τ が
   n-cycle・gcd(m,n) = 1。系 GRID-CLASS: Aut = S_m×S_n（自然作用）
   なら cyclic ⟺ gcd(m,n) = 1（gcd=1 方向は CRT 対角シフトそのもの・
   K3222/K3225 と双対的に完全特徴づけ）。
2. **E_3×E_9 は非 cyclic（全称）**: 最小語 36 個 = 列ペア語のみ
   （L(K_9) 構造・サイズ 8 の maximal clique 9 個 = 列 star・交差
   構造 K_9）から Aut が列置換 τ ∈ S_9 を誘導し、行置換の列非依存性
   （代数論法: a=000 の語への作用から d_j = 0、a∘σ_j⁻¹ の j 非依存性
   から σ_j = σ）で Aut = S_3×S_9 に完全同定。gcd(3,9) = 3 > 1 で
   GRID-CYC より 27-cycle なし ⟹ 非 cyclic（grid 形全 2177280 組の
   完全サイクル型解析でも 0 確認）。

- スクリプト: `scripts/gridcyc_e39_verify.py`（単一ファイル・stdlibのみ）
- 出力: `outputs/gridcyc_e39_verify.json`（決定的・再実行で
  `meta.elapsed_sec` 以外 byte-identical を2回確認）+ `.log`
- 実行: `python3 scripts/gridcyc_e39_verify.py <out.json>`（約10秒）
- 結果: **GRID-CYC 全 (m,n) ペア 760384 組の全称照合 +
  E_3×E_9 構造確認 + 回帰 7 ケース、fail 0、RESULT: ALL PASS**

## 0. 解決する open question（K3254 より）

K3254 は「残りの gcd>1 積ケース（E_4×E_6・E_6×E_6・E_3×E_9 等）の
cyclic 判定と『m,n ≥ 3 かつ gcd > 1 ⟹ 非 cyclic』全称予想の検証」を
次課題として残した。本キットは E_3×E_9 を解決し（非 cyclic）、判定を
機械化する一般補題 GRID-CYC を確立した。

## 1. GRID-CYC 補題（全称・証明）

**主張**: m×n グリッド上の grid 形点置換 π(i,j) = (σ(i), τ(j))
（σ ∈ S_m・τ ∈ S_n）がちょうど1つの mn-cycle（full cycle）を
持つ ⟺ **σ が m-cycle かつ τ が n-cycle かつ gcd(m,n) = 1**。

証明: π^k(i,j) = (σ^k(i), τ^k(j))。点 (i,j) の軌道長は
lcm(a_i, b_j)（a_i = i の σ-サイクル長・b_j = j の τ-サイクル長）。
サイクルの個数は Σ_{i,j} gcd(a_i, b_j)（各 (a_i, b_j) ペアの
a_i·b_j 個の点が gcd(a_i,b_j) 個の lcm(a_i,b_j)-サイクルに分解）。
全点が1サイクル ⟺ Σ_{i,j} gcd(a_i, b_j) = 1 ⟺ 項が1個 ⟺
σ のサイクルが1個（σ は m-cycle）かつ τ のサイクルが1個
（n-cycle）で、そのとき軌道長は lcm(m,n) であり、これが
mn に等しい（1サイクルで全点をカバー）⟺ gcd(m,n) = 1。∎

**系 GRID-CLASS**: Aut(E_m×E_n) = S_m×S_n（自然 grid 作用）なら、
E_m×E_n が cyclic 同値 ⟺ gcd(m,n) = 1。
（⟸: σ = m-cycle・τ = n-cycle の grid 形が full mn-cycle で、
これは CRT 対角シフト (i,j) ↦ (i+1, j+1) の一般形。
⟹: gcd > 1 なら grid 形に full cycle は存在しない。）

full cycle の個数（gcd = 1 のとき）は (m−1)!·(n−1)!
（m-cycle と n-cycle の選び方）。検証器は 2 ≤ m,n ≤ 6 の全
(m,n) で全 (σ,τ) 組（合計 760384 組）を列挙し、
「full cycle ⟺ criterion」と「full cycle 数 = (m−1)!(n−1)![gcd=1]」
の両方を完全照合した。

## 2. E_3×E_9 の Aut 完全同定（全称・構造的証明 + 数値確認）

**主張**: Aut(E_3×E_9) = S_3×S_9（自然 grid 作用・位数 2177280）。

証明の構造（検証器が数値確認するステップには ✓）:

- **(a) 最小語** ✓: dim = 10・1024 語・dmin = 6・最小語はちょうど
  36 個で、すべて列ペア語（a = 0, b = e_j ⊕ e_j'・2 列×3 行の
  サポート）。行ペア語（a 重量 2, b = 0）は重量 9·2 = 18、
  a 重量 2 × b 重量 2 は重量 9·2 + (3−4)·2 = 16 で最小でない
  （E_3×E_6 と違い n = 9 が奇数のため行補ペア語 b = 1_9 が
  E_9 に存在しない）。
- **(b) 交差グラフ** ✓: 最小語の交差サイズは 0（共通列なし）か
  3（共通列の 3 行）で、交差グラフは L(K_9)（36 頂点・14 正則・
  252 辺）。
- **(c) maximal clique 復元** ✓: L(K_9) のサイズ 8 の maximal
  clique はちょうど 9 個で列 star（列 j を含む 8 個の列ペア語）に
  一致し、star 間の交差は |star_j ∩ star_j'| = 1（j ≠ j'・
  共通する列ペアは {j,j'} の1個）で K_9 の辺構造を復元する
  （n ≥ 4 の line graph 復元の本ケースへの適用）。
- **(d) Aut の構造化**: π ∈ Aut は重量（ hence 最小語集合）を
  保存し、L(K_9) のグラフ同型を誘導する。よってサイズ 8 の
  maximal clique 系（= 列 star 系）を保存し、列の置換 τ ∈ S_9 と
  各列内の行置換 σ_j が定まり、π(i,j) = (σ_j(i), τ(j)) の形に
  構造化される（列 star の語は列内の全行で 1 なので、最小語だけでは
  行は分離されない点が E_3×E_6 との違い）。
- **(e) 行置換の列非依存性（代数論法）**: π が語 (a,b) を語
  (a',b') に写すとすると、w'(i,j) = a_{σ_j⁻¹(i)} ⊕ b_{τ⁻¹(j)} が
  (a',b') 型であることから a_{σ_j⁻¹(i)} ⊕ a'_i = b'_j ⊕ b_{τ⁻¹(j)}
  =: d_j が行 i に依存しない。零語 (a,b) = (000, 000) の像は
  零語（a' = 000, b' = 000）なので a'_i = 0 = d_j、すなわち
  d_j = 0（全 j）。すると a_{σ_j⁻¹(i)} = a'_i が全 j で成り立ち、
  a' = a∘σ_j⁻¹ が j 非依存。E_3 の重量 2 語 {011, 101, 110} への
  成分置換の作用は faithful（a∘σ⁻¹ = a∘σ'⁻¹ ∀a ∈ E_3 ⟹ σ = σ'）
  なので σ_j = σ（全列共通）。∎
- **(f) grid 形は Aut** ✓: (a,b) ↦ (a∘σ⁻¹, b∘τ⁻¹) は E_3, E_9 を
  保存する（成分置換は重量を保存）ので、全 grid 形 (σ,τ) ∈
  S_3×S_9 が Aut。検証器は無作為 200 組の語保存を数値確認
  （200/200・構造的自明性のサンプリング検証）。

## 3. E_3×E_9 は非 cyclic（全称）

gcd(3,9) = 3 > 1 なので GRID-CLASS より grid 形に full 27-cycle は
存在せず、Aut = S_3×S_9（§2）より Aut 全体にも存在しない。
検証器は grid 形全 2177280 組の完全サイクル型解析でも
full 27-cycle 0 を確認（GRID-CYC の数値的裏付け・両ルート一致）。

## 4. 回帰アンカー

- **E_3×E_6（K3254）**: grid 形全組で full 18-cycle 0
  （gcd(3,6) = 3・GRID-CLASS 予測と一致・K3254 の Aut 完全列挙
  4320 = |S_3×S_6| とも整合）。
- **gcd = 1 ケース (2,3), (2,5), (3,4), (3,5), (4,5)**:
  grid 形 full N-cycle の個数 = (m−1)!(n−1)!（CRT 対角シフト型・
  K3222/K3225 の gcd=1 cyclic 機構と一致）。
- **GRID-CYC 補題そのもの**: 2 ≤ m,n ≤ 6 の全 25 ペア・全
  (σ,τ) 組 760384 個で「full cycle ⟺ criterion」完全一致。

## 5. 積の cyclic 分類の現状（更新後）

- **gcd = 1**: cyclic（任意パリティ・K3225・GRID-CLASS の ⟸ 方向）。
- **gcd > 1**: E_2×E_n は全 n で cyclic（K3225・定数語機構・
  Aut ≠ S_2×S_n なので GRID-CLASS の適用外）。
  E_3×E_3（K3223・Aut = (S_3×S_3)⋊C_2）・E_4×E_4（K3254・
  Aut = AGL(4,2)）・E_3×E_6（K3254・Aut = S_3×S_6）・
  **E_3×E_9（本キット・Aut = S_3×S_9）は非 cyclic**。
- **m,n ≥ 3 かつ gcd > 1 ⟹ 非 cyclic 予想**: E_3×E_6 と E_3×E_9 は
  GRID-CLASS で機械化された。残る反例候補は Aut が S_m×S_n を
  厳密に超えるケース（E_4×E_4 型）で、E_4×E_6・E_6×E_6 が次課題。

## エピステミック状態

- GRID-CYC・GRID-CLASS: **全称証明**（軌道長 lcm の初等的計算・
  完全）。
- E_3×E_9 の Aut = S_3×S_9: **全称の構造的証明**（(a)〜(e)・
  (d)(e) は紙上・(a)(b)(c)(f) は数値確認、(f) は 200 組サンプリング
  + 構造的自明性）。
- E_3×E_9 非 cyclic: Aut 同定 + GRID-CLASS から全称的に従う。
  数値側は grid 形全 2177280 組の完全サイクル型解析（exhaustive）。
- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
