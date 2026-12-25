# aut4n-complete-1825z-20261225 — Aut(E_4×E_n) の完全決定（n ≥ 5 両偶奇）+ COR-NO4N（偶 n ≥ 6 で cyclic 不可能）

高速レーン 2026-12-25 1825z・単一キット。単一ファイル検証器
`scripts/verify_aut4n_complete.py`（stdlibのみ・決定的・約10.7秒・
再実行 byte-identical 2回確認・`meta.elapsed_sec` 以外）が
**10 checks ALL PASS**。

## 主張

1. **THM-AUT4N-ODD（全称・初等証明）**: n ≥ 3 奇なら
   **Aut(E_4×E_n) = H_n = {(A,g,τ)}**
   （A ∈ GL(2,2)・g: Z_n → F₂² は自由・τ ∈ S_n）。
   **|Aut| = 6·4^n·n! = 24·4^{n−1}·n!**。
   - m=3: 2304 ✓・m=5: 737280 ✓（K3258 DFS 値と一致）
   ⟹ **K3258 AUT-M4 予想を解決**（m ≥ 7 側も含む全称化）。
2. **THM-AUT4N-EVEN（全称・初等証明）**: n ≥ 6 偶なら
   **Aut(E_4×E_n) = G_n**（K3256 の supergroup・Σg = 0）そのもの。
   **|Aut| = 6·4^{n−1}·n!**。
   - **|Aut(E_4×E_6)| = 4,423,680 = |G_6|**（K3256 主 open
     「完全同定」を解決・下界との差 0）
   - n ≥ 8 側の full Aut との差も 0（K3256 open「n ≥ 8 側の差の
     測定」に答え: 差 = 0）。|Aut(E_4×E_8)| = 3,963,617,280 = |G_8|。
3. **COR-NO4N（全称）**: n ≥ 6 偶で Aut = G_n は full 4n-cycle を
   含まない ⟹ **E_4×E_n は全偶数 n ≥ 6 で cyclic 不可能**
   （K3256 G-NO24 の full Aut・全 n への拡張）。
4. **COR-RATIO（K3260 open#1 の解決）**: leak 家族の ratio
   #full/(|Aut|/N): 偶 n ≥ 6 は **#full = 0**（ratio 0・R(Aut) = ∅）。
   奇 n = 3,5 は ratio 1（単一類・K3258 機械値 2304/192・
   737280/36864 と閉形式一致）。奇 n ≥ 7 の単一類は open のまま。
5. 新規確定値: **|Aut(E_4×E_7)| = 495,452,160**（= 6·4⁷·7!）。

## 証明

### 脊柱（Aut ↠ S_n・核 = 列毎置換）

- **n 偶 ≥ 6**: 1_n ∈ E_n で表現 2 価性 (u,v) / (u⊕1_4, v⊕1_n) が
  生じ dim = n+1・最小非零重量 8・最小類 = 列ペア語 C(n,2) 個
  （u=0, |v|=2・台 = 4×2 矩形）で一意。Aut は最小類を置換し
  台交差サイズ（∈ {0,4,8}）を保存するので、share-graph
  （J(n,2)）上のクリーク構造を保存する。サイズ n−1 のクリークは
  **EKR により n 個の star に限る**（pairwise-intersecting
  2-集合族でサイズ ≥ 4 は star のみ・n ≥ 6 で n−1 ≥ 5）。
  S_a ∩ S_b = {R_ab}・R_ab ∩ R_ac = 列 a ⟹ Aut ↠ S_n（像は
  (I,0,τ) で S_n 全体）・核は列毎置換。
- **n 奇 ≥ 3**: 1_n ∉ E_n で 2 価性が消え dim = n+2・最小類 =
  **重量 4 の単列語 n 個**（u = 1_4・v = e_j の補・台 = 列 j・
  互いに非交）で一意 ⟹ Aut ↠ S_n は直接・核は列毎置換。

### 列毎置換のアフィン解析（核の完全決定）

核の元 φ = (φ_1,…,φ_n)（φ_j ∈ S_4 = AGL(2,2)、φ_j(x) = A_j x ⊕ t_j）
について、語像 w' = a'⊗1 + 1⊗b' の homogeneous 部は列間で
a' に一致しなければならない（F₂² 上の関数の線形⊕定数分解は一意）
⟹ **ℓ∘A_j⁻¹ = ℓ'（∀j）から A_j = A_1（共通線形部）**（線形形は
点を分離する）。像の定数部は
b'_j = ℓ(A⁻¹t_j) ⊕ c ⊕ b_j ⊕ c' で

  Σ_j b'_j = ℓ(A⁻¹Σt) ⊕ n(c⊕c') ⊕ Σb_j

- **n 偶**: c' が落ちて Σb' = ℓ(A⁻¹Σt)（語非依存）。
  全語で valid ⟺ ∀ℓ: ℓ(A⁻¹Σt) = 0 ⟺ **Σt = 0**。
- **n 奇**: 各語で c' を選べば Σb' = 0 が常に達成可能（制約なし）。

逆に共通 A +（n 偶なら Σt = 0）の全タプルは構成的に Aut に入る。
よって核 K = {(A,t): Σt = 0}（偶・6·4^{n−1}）/{(A,t)}（奇・6·4^n）で
|Aut| = n!·|K|。下界 G-EMBED（K3256）と一致 ⟹ Aut = G_n / H_n。

### COR-NO4N

π = (A,g,τ) ∈ G_n が 4n-cycle なら、列射影の軌道長 L は
4n/L ≤ 4（各列の訪問 ≤ 4 点）から L = n ⟹ **τ は n-cycle**。
返り写像 ρ_j = π^n|_{列 j} は x ↦ A^n x ⊕ h(j) で 4-cycle
でなければならないが、**アフィン 4-cycle は線形部の位数 2 を要求**
し（位数 4 のアフィン写像は B⁴ = I・B ∈ GL(2,2) の位数 ∈ {1,2,3}
から ord B = 2）、n 偶では A^n ∈ {I} ∪ {位数 3}（ord A ∈ {1,2,3}
で偶数冪は位数 2 を取れない）⟹ 矛盾。奇数 n では A^n = A
（位数 2）が可能で、これは奇数側 cyclic（K3225 CRT・K3258 の
full-cycle witness）と整合する。

## 検証（outputs/aut4n_complete_verify.json・10 checks ALL PASS）

- code_invariants: n ∈ {3,5,6,7,8} の dim（偶奇依存 n+1/n+2）・
  重量ヒストグラム・最小類（偶 = column_pairs・奇 = single_columns）・
  K3221 n=6 回帰 {0:1,8:15,12:96,16:15,24:1}。
- spine_stars: 奇 n は単列脊柱（非交・全点被覆・τ 作用自然）・
  n ∈ {5,6,7,8} は pair-star EKR 脊柱（max (n−1)-clique = star・
  クリーク数 = n・S_a∩S_b = {R_ab}）。
- pairwise_compat: 576 対の完全列挙で **compatible ⟺ 共通線形部**
  （valid ⟹ common-A の必要性を機械完結）。
- kernel_even (n=6,8): common-A タプル全て（24576/393216）で
  **valid ⟺ Σs = 0 を両方向完全**・|K_6| = 6144・|K_8| = 98304・
  G-NEC 回帰 18432。
- kernel_odd (n=3,5,7): common-A タプル全て（384/6144/98304）が
  valid（Σs 自由）・|Aut(E_3×E_4)| = 384·3! = 2304 ✓（K3258）。
- noncommon_sample: 非 common-A タプル 2000 サンプル全て invalid。
- gembed_regression: (I,0,τ) 全 720 元 + 混合 (A,g,τ) 36864
  サンプルが Aut 内（K3256 回帰）。
- no4n_cycle: τ = n-cycle 固定（共役削減）で (A,g) 全て
  （n=6: 6144・n=8: 98304）の cycle 構造を完全計算し
  **full 4n-cycle 0 個**。
- affine_algebra: 24 アフィン写像の位数 {1,2,3,4}・位数 4 ⟺ 線形部
  位数 2（6 個）・n 偶で A^n は位数 2 を取れない（n ∈ [5,16]）・
  奇数側との対比 18 ケース。
- published_regression: 2304/737280/|G_n| 公式（n=2..8）・
  |Aut| 閉形式・新値 |Aut(E_4×E_7)| = 495452160。

## エピステミック状態

THM-AUT4N-ODD/EVEN・COR-NO4N は全称証明（初等・紙）。機械は
n ∈ {3,5,6,7,8} の有限アンカー（核の完全列挙・576 対 compatibility
完全・脊柱クリーク完全・no-4n-cycle n=6,8 完全）。n ≥ 9 は
紙証明のみで個別機械確認なし（過大主張しない）。奇 n ≥ 7 の
#full = |Aut|/N 単一類は open のまま。両側偶 m,n ≥ 6 非正方
（(6,8) 型）の Aut 分類は open（本項目は (4,·) 族の閉鎖）。
11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
check.py/build.py は未実施（repo checkout を伴わない運用・慣例開示）。

## 関連

- K3256: 主 open「|Aut(E_4×E_6)| 完全同定」を解決（= |G_6|）・
  n ≥ 8 側の差 = 0・G-NO24 を full Aut・全偶数 n ≥ 6 に拡張。
- K3258: AUT-M4 予想を解決（THM-AUT4N-ODD が m ≥ 7 を含む全称証明）。
- K3260: open#1（leak 家族 ratio）を解決（偶 0・奇 n=3,5 は 1）。
- K3221/K3225/K3254/K3263: (4,6) データ回帰・CRT 奇数側・
  n=4 特異性・CYC-OBS との整合。
