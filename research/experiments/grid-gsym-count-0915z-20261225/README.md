# grid-gsym-count（K3251 キット）

高速レーン 2026-12-25 0945z セッション（続き）。K3250（grid-spl-classification）の
残 open question「**swap 不変セクションの個数 2^{dim(K ∩ Fix)} の (n_r, g_r) からの
直接閉形式**」を解決し、座標 swap (1 2) から**任意のケース自己同型群の部分群
Γ ≤ Aut(n, g)** へ一般化した定理パッケージ **GSYM-ORBIT / GSYM-DECOMP /
GSYM-DIM / GSYM-PHI / GSYM-EXIST / GSYM-COUNT / GSYM-INV** の証明と独立検証キット。

- スクリプト: `scripts/grid_gsym_count_verify.py`（単一ファイル・stdlibのみ）
- 出力: `outputs/grid_gsym_count_verify.json`（決定的・再実行で
  `meta.elapsed_sec` 以外 byte-identical を2回確認）+ `.log`
- 実行: `python3 scripts/grid_gsym_count_verify.py <out.json>`（約4.6秒）
- 結果: **5800 ケース・7485 軌道分割（ケースごとの全 class-refining 分割）+
  worked examples 12、fail 0、RESULT: ALL PASS**
  - K3250 回帰アンカー完全一致: sym_cases 305（core 257 + ext 48）・
    sym_exists 206（184 + 22）・L=1 480（221 + 259）・dim K=0 2639
    （1511 + 1128）・**dimk_hist 全キー完全一致**（K3250 出版出力との照合）。
  - swap 分割の個数は **3 独立ルート**（K3250 の m0 ベース solve・
    E 部分系の nullity・新閉形式）で一致。

## 0. 解決する open question（K3250 より）

K3250 SPL-SYM2 は swap 不変セクションの存在を L | L' で特徴づけ、個数を
2^{dim(K∩Fix)}（Fix := {c ∈ M : c_1 = c_2}・線形代数で決まる）と述べたが、
dim(K∩Fix) の (n_r, g_r) からの直接読み取りを残していた。本キットの答え:

**dim(K ∩ Fix(swap)) = deg cof_1 + Σ_{r≥3} deg cof_r − deg L'**
（L' = lcm(cof_r : r ≥ 3)）。さらに一般の Γ に対しては軌道分解閉形式
（GSYM-DIM）が成立し、存在判定は「各 φ | L の argmax が奇軌道上で達成される」
という組合せ的読み取りに等しい（GSYM-EXIST）。

## 1. 設定と記法（K3250 §1 と同一）

- n_r（r = 0..k−1）はサイクル長、g_r | x^{n_r}+1。cof_r := (x^{n_r}+1)/g_r、
  N := ∏_r n_r、XN1 := x^N+1、gh_r := XN1/cof_r。
- M := ⊕_r F₂[x]/(cof_r)、W := Σ_r deg cof_r、μ: M → R := F₂[x]/(XN1)、
  (a_r) ↦ Σ_r a_r·gh_r mod XN1（F₂ なので Σ は XOR）。
- L := lcm_r cof_r、u := XN1/L、uR := u mod XN1、G := im μ = ideal(u)、
  K := ker μ、S := μ⁻¹(u)（ファイバー = x 同変セクション全体・K3250 SPL-CLASS）。
- **Aut(n, g) := {γ ∈ S_k : (n_{γ(r)}, g_{γ(r)}) = (n_r, g_r) ∀r}**
  （座標置換のうちケースを保存するもの。μ∘γ = μ が成立するのはこの群）。
- Γ ≤ Aut、P := Γ の {0..k−1} 上の軌道分割、
  Fix(P) := {m ∈ M : m は P の各ブロック上定数}。
- φ は XN1 の既約因子 pool、M_φ := v_φ(XN1)、v_{φ,r} := v_φ(cof_r)。

## 2. 補題 GSYM-ORBIT（軌道分割への還元）

**(a)** Fix(Γ) = {m : m は Γ 軌道上定数}（定義から従う）。
**(b)** P は (n, g) 同値類を細分する（γ ∈ Aut は各添字の (n, g) を保存するため）。
**(c)** 逆に、(n, g) 同値類を細分する任意の分割 P はある Γ ≤ Aut の軌道分割に
等しい: 各ブロックをサイクルで回す置換 γ_P の生成群でよい（ブロックが類を
細分するので γ_P ∈ Aut）。
**(d)** μ∘γ = μ（γ ∈ Aut）: gh_{γ(s)} = gh_s（(n,g) 保存）より
μ(γ·m) = Σ_s m_s·gh_{γ(s)} = μ(m)。

よって **「全ての Γ ≤ Aut に対する Γ 不変セクションの計数」は「全ての
class-refining 分割 P に対する計数」に等しい**。検証器は各ケースで
P を全列挙する（Bell 数: k ≤ 6 で最大 203・全ケース合計 7485 分割）。

## 3. 定理 GSYM-DECOMP / GSYM-DIM（軌道分解と次元閉形式）

E := P の奇ブロック（|O| mod 2 = 1）全体、Ev := 偶ブロック全体、
cof_O := cof_r（r ∈ O・ブロック上一定）、gh_O := gh_r、
L_E := lcm(cof_O : O ∈ E)（E 空 のとき 1）とおく。

**GSYM-DECOMP（加群同型）**:
K ∩ Fix(P) ≅ ⊕_{O ∈ Ev} F₂[x]/(cof_O) ⊕ K_E（F₂[x] 加群として）。
ここで K_E := ker(μ_E)、μ_E := μ の奇ブロック部分系
μ_E: ⊕_{O∈E} F₂[x]/(cof_O) → R、(a_O) ↦ Σ_{O∈E} a_O·gh_O mod XN1。

**GSYM-DIM（次元閉形式）**:
**dim(K ∩ Fix(P)) = Σ_{O∈Ev} deg cof_O + Σ_{O∈E} deg cof_O − deg L_E**。
特に rank(μ_E) = deg L_E。

証明: Fix(P) ≅ ⊕_O F₂[x]/(cof_O)（m ↦ (a_O)・ブロック上 cof 一定なので
well-defined）。μ の Fix(P) 上の制限は
μ(a) = Σ_O a_O·|O|·gh_O = Σ_{O∈E} a_O·gh_O
（|O| 偶の項は F₂ で消える。**偶ブロックは μ に効かない**）。
よって K ∩ Fix(P) = ⊕_{O∈Ev} F₂[x]/(cof_O) ⊕ K_E。
次元: im μ_E = R の ideal(gh_O : O∈E) = ideal(gcd{gh_O})
= ideal(XN1/L_E)（恒等式 gcd(XN1/a, XN1/b) = XN1/lcm(a,b)・E 空なら
ideal(XN1) = 0）。ideal(XN1/L_E) ≅ R/ann(XN1/L_E) = R/(L_E)
（ann は (L_E)・L_E | XN1）で dim = deg L_E。
dim K_E = Σ_{O∈E} deg cof_O − deg L_E。∎

## 4. 定理 GSYM-EXIST / GSYM-COUNT（存在判定と完全計数）

**GSYM-EXIST**: Γ 不変セクション（σ(u) ∈ Fix(P) となるセクション）が
存在する ⟺ **L | L_E**。L_E | L は常に成立するので ⟺ L = L_E ⟺
**全ての φ | L で v_φ の大域 argmax が奇ブロック上の添字で達成される**。

**GSYM-COUNT**: 存在するとき **#(S ∩ Fix(P)) = 2^{dim(K ∩ Fix(P))}**、
存在しないとき 0。

証明: S ∩ Fix(P) ≠ ∅ ⟺ uR ∈ μ(Fix(P)) = ideal(XN1/L_E)。
R の元 v が ideal(a) に入る ⟺ gcd(a, XN1) | v（F₂[x] で (a) + (XN1) の
意味）で、gcd(XN1/L_E, XN1) = XN1/L_E なので、条件は
(XN1/L_E) | u = XN1/L ⟺ L | L_E。
L_E | L（各 cof_O (O∈E) はある cof_r なので）より L | L_E ⟺ L = L_E ⟺
∀φ: max_r v_{φ,r} = max_{O∈E} v_{φ,O}。
個数: S = m₀ + K（K3250 SPL-FIBER）より S ∩ Fix(P) は空でなければ
K ∩ Fix(P) の陪集で、その大きさは 2^{dim(K∩Fix(P))}。∎

## 5. 定理 GSYM-PHI / GSYM-INV（φ 毎の構造と不変因子）

**GSYM-PHI（φ 毎次元）**:
dim(K ∩ Fix(P))_φ = deg φ·(Σ_{O∈Ev} v_{φ,O} + Σ_{O∈E} s_O − max_{O∈E} s_O)
（s_O := v_φ(cof_O)、max は E 空のとき 0）。

**GSYM-INV（K_E の不変因子・K3239 の部分系制限）**:
s* := max_{O∈E} s_O、O* := argmax（同点は1個だけ除去）として
**K_E^φ ≅ ⊕_{O∈E, O≠O*} F₂[x]/(φ^{s_O})**。
K ∩ Fix(P) の不変因子は偶ブロック分 F₂[x]/(φ^{v_{φ,O}}) を加えたもの。

### GSYM-INV の証明（明示生成元・単元比補正）

局所化（DVR F₂[x]_(φ)・A := F₂[x]_(φ)）で μ_E の φ 成分は
⊕_{O∈E}(·φ^{M−s_O}h_O): ⊕_O A/(φ^{s_O}) → A/(φ^M)、
h_O := gh_O/φ^{M−s_O}（gcd(h_O, φ) = 1・**ブロックごとに異なる単元**）。

O ≠ O*（s_O ≥ 1）に対し、大域的に
- a_O := e_φ(cof_O)（φ の CRT 冪等元）
- a_{O*} := e_φ(cof_{O*})·φ^{s*−s_O}·c_O mod cof_{O*}、
  **c_O := h_O·h_{O*}^{−1} mod φ^{s*}**

とおき v_O := (a_O at O, a_{O*} at O*)。このとき:

1. **μ(v_O) = 0**: φ 成分は
   a_O·φ^{M−s_O}h_O + a_{O*}·φ^{M−s*}h_{O*} ≡ φ^{M−s_O}h_O +
   φ^{s*−s_O}·(h_O h_{O*}^{−1})·φ^{M−s*}h_{O*} = 0 (mod φ^M)
   （a_O ≡ 1 mod φ^{s_O}・a_{O*} ≡ φ^{s*−s_O}c_O mod φ^{s*}・
   誤差項は φ^{s}·gh ≡ 0 mod φ^M で消える）。
   ψ ≠ φ 成分は e_φ ≡ 0 (mod ψ^{s_ψ}) と ψ^{s_ψ}·gh ≡ 0 (mod ψ^{M_ψ})
   （cof | XN1 より c' := cof/ψ^{s_ψ} | XN1/ψ^{M_ψ}）で消える。
2. **ann(v_O) = φ^{s_O}**: a_O の ann は φ 成分で φ^{s_O}（e_φ ≡ 1 mod
   φ^{s_O}）・他素因子上 0 なので ann(a_O) = φ^{s_O}。a_{O*} は φ 成分で
   v_φ = s*−s_O（単元×φ 冪）なので ann の φ 指数は s_O・他は 0。
   よって ann(v_O) = lcm = φ^{s_O}、F₂[x]·v_O ≅ F₂[x]/(φ^{s_O})。
3. **直和性**: Σ_{O≠O*} p_O·v_O = 0 なら O 座標（O ≠ O*）を見ると
   p_O·e_φ,O ≡ 0 (mod cof_O) ⟹ φ^{s_O} | p_O ⟹ p_O·v_O = 0。
4. **次元一致**: Σ_{O≠O*} s_O·deg φ = deg φ·(Σ_E s_O − s*) =
   dim K_E^φ（GSYM-PHI）なので、直和は K_E^φ に等しい。∎

### 重要な罠: ナイーブ生成元の失敗（記録）

補正なしの v_O = (e_φ at O, φ^{s*−s_O}e_φ at O*) は **μ(v_O) = 0 に
ならないことがある**。局所成分 φ^{M−s_O}h_O 同士のキャンセルには
単元部の一致 h_O = h_{O*} が必要だが、これは一般に偽。
実例: **(2,12) g=(1,27)、φ = x+1、離散分割**。
cof_0 = (x+1)²、cof_1 = (x+1)²ψ³（ψ = x²+x+1）、M = 8、s_0 = s_1 = 2。
gh_0 = (x+1)^6·ψ^8、gh_1 = (x+1)^6·ψ^5 なので h_0 = ψ^8、h_1 = ψ^5、
h_0 + h_1 = ψ^5(ψ³+1) は v_{x+1} = 1（ψ³+1 = (ψ+1)(ψ²+ψ+1)・
ψ+1 = x(x+1)）。よって局所和の v_{x+1} = 6+1 = 7 < 8 で μ(v) ≢ 0。
検証器の最初のフル実行がこのケースで ginv_mu を 22 件出し、
補正 c_O = h_O·h_{O*}^{−1} mod φ^{s*} を導入して全て解消した。
**不変因子の主張（GSYM-INV）自体は φ^j プロファイル検証
（gphi_profile 6938 件）で補正前から数値的に正しかった**。失敗していた
のは明示生成元の構成のほうである。

## 6. 系（特殊化・回帰アンカー）

1. **COR-SWAP（K3250 open の解決・swap 分割 P = {{1,2},{3},…}）**:
   **dim(K ∩ Fix(swap)) = deg cof_1 + Σ_{r≥3} deg cof_r − deg L'**
   （L' = lcm(cof_r : r≥3)）。個数は L | L' なら 2^{dim}、それ以外は 0。
   - k = 2: dim = deg cof_1・存在 ⟺ L = 1 → **SPL-SYM 回収**。
   - k ≥ 3: 存在 ⟺ L | L' → **SPL-SYM2 回収**（個数に閉形式が付いた）。
2. **COR-DISCRETE（Γ = 1・離散分割）**: dim = dim K = W − deg L・
   常に存在・個数 2^{dim K} = #splittings → **SPL-CLASS 回収**
   （検証器は dimK 3 ルート一致と dimk_hist 全キー一致で照合）。
3. **COR-FULL（全対称 Γ = S_k・全等価ケース）**:
   - **k 奇数**: E = {全ブロック}・L_E = cof = L より**常に存在し
     個数 2^0 = 1・正準な全対称セクションは σ(u) = (1,1,…,1)**
     （k·a·gh = a·gh = u = gh ⟺ a = 1）。
   - **k 偶数**: E 空・存在 ⟺ L = 1 ⟺ cof = 1（M = 0 の自明ケース）。
     **非自明な全等価偶数 k ケースでは全対称セクションは存在しない**
     （SPL-SYM の no-go の全 k への拡張）。
4. **COR-EVEN-FREE（偶ブロックの自由性）**: K ∩ Fix(P) は
   ⊕_{O∈Ev} F₂[x]/(cof_O) を直和因子として含む。偶ブロック上では
   カーネルは「最大限大きく」、セクションの自由度は全て偶ブロックの
   自由パラメータと奇ブロック間の干渉 K_E に分離される。

## 7. 検証設計（チェック一覧）

各ケース（core 3728 = K3243〜K3250 と同一ケース空間・ext 2072）の
全 class-refining 分割 P（合計 7485）について:

| check | 内容 | 件数 |
|---|---|---|
| gdim | dim 閉形式 vs E 部分系 nullity の線形代数 | 7497 |
| grank | rank(μ_E) = deg L_E（ideal 論の数値確認） | 7497 |
| gexist | L \| L_E vs 線形方程式 μ_E(a) = u の可解性 | 7497 |
| gcount | 2^dim / 0 の陪集構造 vs LA | 7497 |
| gbasis | K∩Fix(P) 基底の Fix 性・μ = 0・次元 | 7497 |
| gphi_dim | dim N^φ = degφ·ΣC_φ（N := K∩Fix(P)） | 13469 |
| gphi_profile | dim φ^j N^φ = degφ·Σ_{c>j}(c−j) ∀j（不変因子完全決定） | 6938 |
| ginv_mu | 補正済み明示生成元 v_O の μ(v_O) = 0 | 5287 |
| genum | dim ≤ 6 で S∩Fix(P) 全列挙: 個数・μ = u・ann = L（K3250 SPL-CLASS(b) 回帰） | 6954 |
| discrete_* | 離散分割で dimK 3 ルート・常在・2^dimK | 5800 |
| swap_routes | swap 分割で K3250 の m0 ベース計算と 3 ルート一致 | 305 |
| we | 手計算 worked examples 12 件 | 12 |

回帰アンカー（K3250 出版出力 JSON との完全一致をスクリプト内で照合）:
cases 5800/3728/2072・L1 480/221/259・uniq 2639/1511/1128・
sym_cases 305/257/48・sym_exists 206/184/22・**dimk_hist 全キー**。
結果: **k3250_anchor: MATCH**。

## 8. worked examples（手計算・検証器内蔵）

- WE1 (3,3,3) g=1・1 ブロック（S_3）: dim 0・存在・個数 1（σ(u)=(1,1,1)）。
  swap 分割: dim 3・存在・個数 8。
- WE2 (4,4,4,4) g=1・swap: dim 8・存在・**256**（K3250 WE6 の swap-inv 256 と一致）。
- WE3 (4,4,4,4) g=1・1 ブロック（S_4・偶）: dim 4・不存在・0（COR-FULL 偶数 no-go）。
- WE4 (4,4,4,4) g=1・{{1,2,3},{4}}: dim 4・存在・16。
- WE5 (2,2) g=1・1 ブロック: dim 2・不存在・0（SPL-SYM）。
- WE6 (2,2,2) g=1・1 ブロック（C_3・奇）: dim 0・存在・1。swap: dim 2・存在・4。
- WE7 (3,3,5) g=(3,3,1)・swap: dim 2・不存在・0（K3250 WE8 の swap-inv 0 と一致）。
- WE8 (2,2,2,2) g=1・{{1,2},{3,4}}: dim 4・不存在・0。{{1,2},{3},{4}}: dim 4・存在・16。
  1 ブロック（C_4・偶）: dim 2・不存在・0。

## 9. 実装上のバグ記録（再発防止）

1. **ナイーブ生成元の数学的欠陥**（§5 の罠・最重要）: 単元比補正
   c_O = h_O·h_{O*}^{−1} mod φ^{s*} が必要。(2,12) g=(1,27) が最初の反例。
2. case_partitions のクラス横断連結後に再正規化を忘れた非バグ的ミス
   （非連続インデックスクラスでブロック順が非標準化し swap_missing・
   hist 不一致 120 件）。連結後に _canon を適用して解消。
3. lin_solve の rref タプル形状・worked examples の defaultdict 渡しなど
   初歩的実装ミス（線形代数ルートが即座に捕まえた）。

## 10. 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- K番号 K3251 は出版時点の最新 main で空き確認済み。
