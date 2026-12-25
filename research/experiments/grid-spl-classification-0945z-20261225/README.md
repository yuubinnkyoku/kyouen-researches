# grid-spl-classification（K3250 キット）

高速レーン 2026-12-25 0945z セッション。K3245（ORB/GEN/SPL）の残 open question
「**SPL分裂の標準性: argmax選択はtie-break依存の非標準的分裂。x同変分裂の選択独立な
特徴づけ・全分裂の分類**」を解決する定理パッケージ **HDIV / SPL-CLASS / SPL-TORSOR /
SPL-UNIQ / SPL-FIBER / SPL-SYM / SPL-SYM2 / SPL-FLIP** の証明と独立検証キット。

- スクリプト: `scripts/grid_spl_classification_verify.py`（単一ファイル・stdlibのみ）
- 出力: `outputs/grid_spl_classification_verify.json`（決定的・再実行で
  `meta.elapsed_sec` 以外 byte-identical を2回確認）+ `.log`
- 実行: `python3 scripts/grid_spl_classification_verify.py <out.json>`（約3秒）
- 結果: **core 3728 / ext 2072 = 5800 ケース、fail 0、RESULT: ALL PASS**
  - core 3728 は K3243 / K3244 / K3245 / K3246 / K3248 と同一ケース空間・同一ケース数
    （センサス比較可能性アンカー）。回帰アンカー: L=1 が core 221 ケース
    （K3245「L = 1（K = M）が 221」完全一致）、dim K = 0 が core 1511 ケース
    （K3245 mg分布「0: 1511」完全一致 = GEN の mg=0 ⟺ SPL-UNIQ の K=0 の交叉検証）。

## 0. 解決する open question（K3245 より）

K3245 SPL は短完全列 0 → K → M → G → 0 の x 同変分裂の**存在**を示したが、
分裂は argmax selector の tie-break に依存する非標準的な選択であると明示し、
「x同変分裂の選択独立な特徴づけ・全分裂の分類」を残していた。本キットの答え:

1. **全分裂の分類**: x 同変セクションの全体はファイバー μ⁻¹(u) そのものと標準全単射
   し、**#splittings = |K| = 2^{dim K} = 2^{W − deg L}**（SPL-CLASS / SPL-FIBER）。
   セクション全体は K ≅ Hom_{F₂[x]}(G, K) の主等質空間（torsor）（SPL-TORSOR）。
2. **標準性の完全判定**: 分裂が一意 ⟺ K = 0 ⟺ cof_r が対ごとに互いに素 ⟺ H = 1
   （SPL-UNIQ）。一意のとき μ: M → G は同型で**正準セクションは μ⁻¹**。
   K ≠ 0 なら 2^{dim K} ≥ 2 個の分裂があり、いかなる選択も非一意。
3. **対称性との非両立**: (1 2) 座標対称ケースで swap 不変セクションは
   L | lcm(cof_r: r≥3) のときのみ存在（SPL-SYM2）。特に k=2 対称・L≠1 では
   **存在しない**（SPL-SYM）: 座標swapと両立する分裂構成はこのクラスでは不可能。
4. **tie-break の本質的依存**: φ | L に argmax 同点があるとき、最小/最大添字の
   tie-break は**常に異なる**セクションを与える（SPL-FLIP・全称定理）。
   センサス 1487/1487（同点ケース全てで flip がセクションを変える）。

## 1. 設定と記法（K3245 §1 と同一・K3238/K3239/K3244 から継承）

- n_r（r = 1..k）はサイクル長、g_r | x^{n_r}+1。**cof_r := (x^{n_r}+1)/g_r**、
  N := ∏_r n_r、XN1 := x^N+1、gh_r := XN1/cof_r。
- M := ⊕_r F₂[x]/(cof_r)、W := Σ_r deg cof_r、μ: M → F₂[x]/(XN1)、
  (a_r) ↦ Σ_r a_r·gh_r mod XN1（F₂[x]-線形・x 同変）。
- L := lcm_r(cof_r)、u := XN1/L、G := im μ = ideal(u) ≅ F₂[x]/(L)。
- **K := ker μ**、dim K = W − deg L。τ := M 上の成分ごとの x 乗算。
- H := ann(K) = ∏_φ φ^{u_φ}、u_φ := v_φ(cof) の第二最大値（k ≥ 2。K3244 PAT）。
- φ は XN1 の既約因子全体の pool、v_{φ,r} := v_φ(cof_r)、M_φ := v_φ(XN1)。
- K3239 分類: K^φ ≅ ⊕_i F₂[x]/(φ^{c_i})、{c_i} = {v_{φ,r}} から argmax 1個除去。
- 慣例: ann(0) = (1)。F₂ なので加算は XOR。u の R = F₂[x]/(XN1) での代表は
  u mod XN1（L = 1 のとき u = XN1 ≡ 0）。
- dim_{F₂} F₂[x]/(f) = deg f（cof = 1 なら 0）。

## 2. 補題 HDIV（H | L・常に）

**主張**: 全ての (n_r, g_r) で H | L。

証明: v_φ(L) = v_φ(lcm(cof_r)) = max_r v_{φ,r} ≥ secondmax_r v_{φ,r} = u_φ。
全ての φ で u_φ ≤ v_φ(L) なので H = ∏φ^{u_φ} | ∏φ^{v_φ(L)} | L。∎

**系 HDIV-K**: L は K の全要素を殺す: K[L] := {c ∈ K : L·c = 0} = K。
（c ∈ K の ann(c) = (A)、A | H | L より L·c = 0。）

**系 HDIV-HOM**: Hom_{F₂[x]}(G, K) ≅ K[L] = K（写像 φ ↦ φ(u)。well-defined:
L·u ≡ 0 (mod XN1) より L·φ(u) = φ(L·u) = 0。逆に c ∈ K（L·c = 0 自明）から
φ_c(p·u) = p·c が well-defined。F₂[x]-線形同型）。

HDIV は本キットの全定理の基盤であり、K3245 SPL の「ann(m) = (L) を満たす m の存在」
（argmax selector）と合わせてファイバー全体がセクションを与えることを可能にする。

## 3. 定理 SPL-CLASS（全 x 同変分裂の分類）

### 主張

**(a) 全単射**: x 同変セクション σ: G → M（μ∘σ = id_G）の全体とファイバー
S := μ⁻¹(u) = {m ∈ M : μ(m) = u mod XN1} は σ ↦ σ(u) で全単射。
逆写像: m ∈ S に対し σ_m(p·u) := p·m。

**(b)** 全ての m ∈ S は ann(m) = (L) を満たし、P_m := F₂[x]·m は τ 不変で
M = K ⊕ P_m、μ|_{P_m}: P_m → G は同型。

**(c) 個数**: **#splittings = |S| = |K| = 2^{dim K} = 2^{W−deg L}**。
τ 不変補空間（F₂[x] 部分加群としての K の補空間）の個数も同じ（セクション ↔
補空間 P = im σ は全単射）。

### 証明

(a) **単射**: u は G = ideal(u) を F₂[x]-加群として生成するので σ は σ(u) で決まる。
**well-defined（σ_m の構成）**: p·u = 0 (in R) ⟺ XN1 | p·u ⟺ L | p
（ann_R(u) = (L)）。m ∈ S なら L·m = 0（SPL-FIBER、下記）なので p·m = 0 が従い、
σ_m は well-defined・F₂[x]-線形・μ∘σ_m = id（μ(m) = u）。
**全射**: σ の m := σ(u) は μ(m) = u を満たし、σ(p·u) = p·m より σ = σ_m。

(b) m ∈ S: (L) ⊆ ann(m) は L·m = 0。逆に a·m = 0 なら a·u = μ(a·m) = 0 (in R)
より L | a。よって ann(m) = (L)、dim F₂[x]m = deg L。μ|_{P_m} 単射
（μ(x^i m) = x^i u ≠ 0 for i < deg L、ann(u) = (L) より独立）より
K ∩ P_m = 0、dim K + deg L = W より M = K ⊕ P_m。

SPL-FIBER（fiber ⊆ S、すなわち L·m = 0 がファイバー上自動）:
K3245 SPL の argmax selector m_sel は ann(m_sel) = (L)・gcd(w, XN1) = u
（w := μ(m_sel)）を満たす。c を pegcd(w, XN1) = (u, s) の s（s·w ≡ u mod XN1）
とすると m₀ := c·m_sel は μ(m₀) = u・L·m₀ = c·(L·m_sel) = 0、すなわち m₀ ∈ S。
ファイバーは m₀ + K（μ の線形性）。HDIV-K より全ての c' ∈ K で L·c' = 0 なので
L·(m₀ + c') = 0、**ファイバーの全要素が S に属する**（S = ファイバー）。

注意（正規化の非自明点）: c は w/u の逆元ではない。w/u は XN1 と素とは限らない
（φ ∤ L での項間キャンセルが v_φ(w) を M_φ 超過させうる。実例: (3,3,5) g=(3,3,1)
で w = 38·u、38 = x·(x⁴+x+1) は Φ₁₅ 因子をもち XN1 と非素）。Bézout 経由の
c·w ≡ u (mod XN1) は常に可解（gcd(w, XN1) = u | u）で正しい正規化を与える。

(c) |S| = |m₀ + K| = |K| = 2^{dim K}。dim K = W − deg L は3ルート一致
（直接核・W−degL・K3239閉形式 Σ_φ degφ·Σ_i c_i）。∎

### 定理 SPL-TORSOR（セクション空間のアフィン構造）

セクション全体 Sec はアーベル群 Hom_{F₂[x]}(G, K) ≅ K（HDIV-HOM）の
**主等質空間**: σ, σ' ∈ Sec に対し δ := σ + σ' は F₂[x]-線形で
μ(δ(g)) = g + g = 0 より δ ∈ Hom(G, K)。逆に σ ∈ Sec・φ ∈ Hom(G, K) に対し
σ + φ ∈ Sec。作用は自由（φ(u) = 0 ⟹ φ = 0）かつ推移的。
要素ごとには m, m' ∈ S の差 m + m' ∈ K で、S = m₀ + K のアフィン構造そのもの。

## 4. 定理 SPL-UNIQ（一意性と正準性）

**主張**: 以下は同値: (i) x 同変分裂が一意、(ii) K = 0、(iii) dim K = 0、
(iv) cof_r が対ごとに互いに素、(v) H = 1。
このとき（かつそのときに限り）μ: M → G は F₂[x]-加群同型で、
**正準（選択独立）セクションは μ⁻¹**。

証明: (i) ⟺ |S| = 1 ⟺ |K| = 1 ⟺ (ii)（SPL-CLASS (c)）。dim K = Σ_r deg cof_r −
deg lcm = Σ_φ degφ·(Σ_r v_{φ,r} − max_r v_{φ,r}) で、各 φ の寄与は
第二最大値 u_φ に等しい（Σ − max = 第二最大値以下の総和…正確には
Σ_r v_{φ,r} − max_r v_{φ,r} = 0 ⟺ 正値は高々1座標）。よって dim K = 0 ⟺
全 φ で u_φ = 0 ⟺ H = 1 ⟺（各 φ が高々1つの cof_r を割る）⟺ 対ごとに素。
(ii) のとき μ は単射+全射（G = im μ）で同型。∎

K ≠ 0 のとき #splittings = 2^{dim K} ≥ 2 であり、いかなる構成も選択を含む。
K3245 の「標準的な x 同変分裂が常に存在するとは限らない」という示唆はこの判定式
で確定: **正準分裂が存在するのは K = 0（cof_r 対ごとに素）のみ**。

## 5. 定理 SPL-SYM / SPL-SYM2（座標対称性との両立可能性）

設定: n_1 = n_2 かつ g_1 = g_2（座標 swap (1 2) はケースの自己同型。
cof_1 = cof_2・gh_1 = gh_2 に注意）。

### SPL-SYM（k = 2 の no-go）

**主張**: k = 2 で L ≠ 1 なら、swap 不変（m_1 = m_2）なセクションは存在しない。

証明: swap 不変な m = (a, a) は μ(m) = a·gh_1 + a·gh_2 = 0 ≠ u
（L ≠ 1 なら u ≢ 0）。∎

系: このクラスでは座標swapと両立する（swap と可換な）分裂構成は存在しない。
セクションでない m = (a,a) は全て K に入る。

### SPL-SYM2（一般 k の存在判定）

L' := lcm(cof_r : r ≥ 3)（k = 2 なら 1）とおく。

**主張**: swap 不変セクションが存在する ⟺ **L | L'**。存在するときその個数は
2^{dim(K ∩ Fix)}（Fix := {c ∈ M : c_1 = c_2}、線形代数で決定）。

証明: swap 不変な m = (a, a, m_3, …) の μ 像は μ(m) = Σ_{r≥3} m_r·gh_r
（第1,2項は F₂ で相殺）なので、u ∈ ideal(gh_r : r ≥ 3) が必要。
ideal(gh_r : r≥3) = ideal(gcd(XN1, gh_3, …)) = ideal(XN1/L')
（恒等式 gcd(XN1/a, XN1/b) = XN1/lcm(a,b)）。u = XN1/L ∈ ideal(XN1/L') ⟺
∃c: u ≡ c·XN1/L' (mod XN1) ⟺ LL' | L' − cL ⟺ L | L'
（必要性は L | L'−cL、十分性は c = L'/L）。
十分方向: u ∈ ideal(gh_r: r≥3) なら m := (0, 0, a_3, …) ∈ ファイバーで、
SPL-FIBER（§3）より m ∈ S。個数: S ∩ Fix = (m₀ + K) ∩ Fix は
K ∩ Fix の陪集（空または）で、個数は線形代数の解空間次元で決まる。∎

k = 2 では L' = 1 なので「L | 1 ⟺ L = 1」と SPL-SYM を回収。

## 6. 定理 SPL-FLIP（tie-break 依存の全称保証）

設定: ある φ | L で argmax が同点（|T| ≥ 2、T := {r : v_{φ,r} = v_φ(L)}、
v_φ(L) ≥ 1）。セレクタ A（同点は最小添字 r₁ = min T）とセレクタ B
（同点は最大添字 r₂ = max T、r₁ ≠ r₂）。双方とも K3245 SPL の要件
（gcd(w, XN1) = u・ann = (L)・任意の tie-break で有効）を満たす。
m₀_A = c_A·m_A・m₀_B = c_B·m_B を §3 の正規化（ファイバーの要素）とする。

**主張**: m₀_A ≠ m₀_B（セクションとして異なる）。

証明: (1) v_φ(c_A) = v_φ(c_B) = 0。c_A·w_A ≡ u (mod XN1) で
v_φ(w_A) = M_φ − v_φ(L) = v_φ(u) < M_φ（K3245・φ | L）。
v_φ(c_A) ≥ 1 なら v_φ(c_A·w_A) > v_φ(u) なので
v_φ(c_A·w_A − u) = v_φ(u) < M_φ となり XN1 | c_A·w_A − u に矛盾。
（c_A は s mod XN1 だが、XN1·q の加減は v_φ ≥ M_φ > 0 の項の加減で
φ-unit 性を保つ。）
(2) v_φ(m_A[r₁]) = 0: m_A[r₁] = e_φ(r₁) ⊕ (他 ψ の冪等元たち) で
e_φ(r₁) は φ-unit（φ^{v_{φ,r₁}} 部で 1）、他は v_φ ≥ v_{φ,r₁} ≥ 1。
(3) v_φ(m_B[r₁]) ≥ v_{φ,r₁} ≥ 1: m_B は φ の冪等元を r₂ に与え、
r₁ のスロットに入る e_ψ (ψ ≠ φ) は全て v_φ ≥ v_{φ,r₁}。
(4) v_φ(m₀_A[r₁]) = 0（unit×unit、cof_{r₁} での剰余で保存:
cof_{r₁} = φ^{v_{φ,r₁}}·rest の倍数の加減は φ-unit を保つ）、
v_φ(m₀_B[r₁]) ≥ v_{φ,r₁} ≥ 1（φ^{v_{φ,r₁}} 倍の剰余保存）。
よって m₀_A[r₁] ≠ m₀_B[r₁]。∎

（キットの flip は同点 φ 全てを一斉に最大添字へ振る実装だが、最初の同点 φ に
上の議論を適用すれば同じ結論を得る。）センサス: 同点ケース 1487 個全てで
flip がセクションを変えた（1487/1487・定理と整合）。

## 7. 検証設計（チェック一覧）

| チェック | 件数 | 内容 |
|---|---|---|
| dim3 / rank_mu | 5800 / 5800 | dim K の3ルート一致（直接核・W−degL・K3239閉形式）・rank μ = deg L |
| hdiv / hdiv_basis | 5800 / 5800 | H \| L（多項式ルート）・L·b = 0 を核基底 b 全てで（加群ルート） |
| mu_basis | 5800 | μ(b) = 0（核基底の検証） |
| sel_gcd / sel_ann | 5800 / 5800 | K3245 回帰: argmax selector の gcd(w,XN1)=u・ann=(L)（**ext 2072ケースを含む拡大検証**。K3245 は core のみ行列検証） |
| sel_norm / m0_ann | 5800 / 5800 | μ(m₀) = u（Bézout 正規化）・ann(m₀) = (L) |
| fiber_L / fiber_mu | 5796 / 5796 | ファイバー全要素（列挙: core dim K≤14・ext dim K≤10）で L·m = 0・μ(m) = u |
| fiber_ann | 5796 | ファイバー要素の ann(m) = (L)（dim K≤8 の 5729 ケースは全要素、超えは先頭32要素） |
| direct | 5796 | M = K ⊕ F₂[x]m・dim F₂[x]m = deg L（セクションサンプル: m₀ と m₀+基底） |
| uniq3 | 5800 | dim K=0 ⟺ H=1 ⟺ cof 対ごとに素 |
| k2dim | 3816 | k=2: dim K = deg gcd(cof_1, cof_2) |
| flip_valid / flip 変化 | 1487 | flipped selector の妥当性（gcd・ann）と m₀ の変化（全称定理 SPL-FLIP の機械照合・1487/1487 変化） |
| sym_pred / sym_count / sym_k2 | 305 / 302 / 45 | L \| L' 判定（多項式ルート）= 線形代数ルート・列挙個数一致・k=2 no-go |
| worked | 8 | 手計算期待値（WE1–WE8・下記）の全照合 |

- core: K3243〜K3248 と同一ケース空間（N = ∏n ≤ 256・safe_n・divisor cap 付き
  タプルグリッド、k = 2..5、計 3728）。ext: 追加タプル 2072。
- worked examples 8件（多項式はビットエンコードの整数で明示）:
  - WE1 (2,2) g=1: L=5, u=5, H=5, dimK=2, nspl=4, m₀=(1,0), tie→flip 変化, swap-inv 0
  - WE2 (2,4) g=1: L=17, u=17, H=5, dimK=2, nspl=4, m₀=(0,1), tie なし
  - WE3 (3,3) g=3: L=7, u=219, H=7, dimK=2, nspl=4, m₀=(1,0), flip 変化, swap-inv 0
  - WE4 (2,3) g=(3,9): L=3, u=63, H=1, dimK=0, **nspl=1・正準 = μ⁻¹**, m₀=(1,0)
  - WE5 (3,5) g=1: L=231, u=443, H=3, dimK=1, nspl=2, tie あり
  - WE6 (4,4,4,4) g=1: L=17, u=3¹², H=17, dimK=12, nspl=4096, m₀=(1,0,0,0),
    **swap-inv 256 = 2^8**（L | L'=17・c∈K で c₁=c₂, c₃=c₄ の次元8）
  - WE7 (3,3) g=9: L=1, M=0, dimK=0, nspl=1（零セクション）, swap-inv 1
  - WE8 (3,3,5) g=(3,3,1): L=231, H=7, dimK=2, nspl=4, **swap-inv 0**（L=231 ∤ L'=33）
- 決定性: 再実行で `meta.elapsed_sec` 以外 byte-identical（2回確認・約3秒/回）。

## 8. census anatomy（5800ケースの観察・有限データ）

- dim K（= log₂ #splittings）ヒストグラム core: 0: 1511, 1: 959, 2: 512, 3: 262,
  4: 201, 5: 86, 6: 66, 7: 33, 8: 32, 9: 20, 10: 21, 11: 6, 12: 16, 13: 1, 15: 1, 16: 1。
  ext: 0: 1128, 1: 552, 2: 206, …, 最大 14。
- 一意分裂（dim K = 0）: core 1511（K3245 の mg=0 センサスと完全一致 —
  mg = 0 ⟺ H = 1 ⟺ K = 0 の交叉検証になっている）、ext 1128、計 2639 (45.5%)。
- L = 1（M = 0・零セクションのみ）: core 221（K3245 アンカー完全一致）、ext 259。
- 同点（φ | L に argmax tie）: 1487 ケース、**全てで flip がセクションを変える**
  （SPL-FLIP は全称定理なのでこれは必然だが、実装の正確性の独立確認）。
- (1 2) 対称ケース: 305、うち swap 不変セクション存在 206（core 内訳: 対称 257・
  k=2 対称 43（L≠1 は 29・全て swap-inv 0・SPL-SYM 準拠）・L=1 対称 70）。

## 9. not claimed（エピステミック開示）

- 本キットは**加群レベルの有限ケース検証 + 上記の紙レベルの一般証明**からなる。
  §2–§6 の証明は任意の (n_r, g_r) に対する全称主張であり、コードはその特殊ケース
  の機械照合である。§8 の有限センサスは有限データの観察としてのみ提示。
  （SPL-FLIP は全称定理だが、センサスの 1487/1487 はその実装確認であって証拠ではない。）
- swap 不変セクションの個数 2^{dim(K ∩ Fix)} の閉形式（dim(K ∩ Fix) を
  (n_r, g_r) から直接読む組合せ式）は残 open。線形代数での計算法は確立済み。
- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。check.py / build.py は未実施
  （repo checkout を伴う運用は長期レーン側の管理）。
- K番号は仮番号（出版時の最新 main で確認する）。本キットは仮番号 K3249 で作業し、出版直前の最新 main 再取得で 0910z セッションが K3249（grid-gen-mg-gside・GEN の g 側判定式 GENG/TAB）を出版済みと判明したため K3250 に再採番した（AGENTS.md 規約）。
- q点版・固定幅・r人対戦・d次元版への移植は本キットのスコープ外（未到達）。
- K3245 の argmax selector 自体の性質（gcd・ann・任意 tie-break で有効）は本キット
  では回帰検証したのみで、その帰属は K3245。本キットの新規寄与は
  ファイバー = セクション全体の同定・個数公式・一意性判定・torsor 構造・
  対称性判定（SPL-SYM/SYM2）・tie-break 全称分離（SPL-FLIP）。

## 10. ファイル

- `scripts/grid_spl_classification_verify.py`: 検証器本体
- `outputs/grid_spl_classification_verify.json`: 全カウンタ・センサス・worked examples
- `outputs/grid_spl_classification_verify.log`: 実行ログ
- `MANIFEST-sha256`, `MANIFEST-dependencies.txt`: 完全性・依存
