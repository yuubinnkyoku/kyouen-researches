# grid-kernel-orbit-generators-complement（K3245 キット）

高速レーン 2026-12-25 0755z セッション。K3239（加群分類）の残 open questions 3件を
すべて解決する定理パッケージ **ORB / GEN / SPL** の証明と、独立検証キット。

- スクリプト: `scripts/grid_kernel_orbit_generators_complement_verify.py`（単一ファイル・依存なし）
- 出力: `outputs/grid_kernel_orbit_generators_complement_verify.json`（決定的・再実行で
  `meta.elapsed_sec` 以外 byte-identical を確認済み）+ `.log`
- 実行: `python3 scripts/grid_kernel_orbit_generators_complement_verify.py <out.json>`（約4〜90秒）
- 結果: **core 3728 / ext 2072 / full 3649 ケース、fail 0、RESULT: ALL PASS**
  - core 3728 は K3243 / K3244 キットと同一ケース空間・同一ケース数（センサス比較可能性アンカー）

## 0. 解決する open questions（K3239 より）

K3239 は K ≅ ⊕_φ ⊕_i F₂[x]/(φ^{c_i})（不変因子 {c_i} = {v_{φ,r}}_r から最大1個除去・0除去）
を確定したが、次を残していた:

1. **τ 軌道構造**: 各 c ∈ K の τ-軌道の長さと、軌道長ごとのセンサス（要素数・軌道数）の閉形式
2. **最小生成元数**: K の F₂[x]-最小生成元数の特徴づけと、明示的な生成元の構成
3. **τ 不変補空間**: 短完全列 0 → K → M → G → 0 の x 同変な分裂の条件

本キットの答え: (1) 軌道長 = ord(x mod ann(c))、センサスは per-φ 因子分解で完全決定（ORB）。
(2) 最小生成元数 = max_φ max(0, #{r: v_{φ,r} > 0} − 1)、生成元は CRT 冪等元と gh の φ-unit 部から
明示構成可能（GEN）。(3) 分裂は**常に**存在する（SPL・argmax selector による明示構成）。

## 1. 設定と記法（K3238 / K3239 / K3244 から継承）

- n_r（r = 1..k）はサイクル長、g_r | x^{n_r}+1。**cof_r := (x^{n_r}+1)/g_r**、
  N := ∏_r n_r、XN1 := x^N+1、gh_r := XN1/cof_r。
- M := ⊕_r F₂[x]/(cof_r)、W := Σ_r deg cof_r、μ: M → F₂[x]/(XN1)、
  (a_r) ↦ Σ_r a_r·gh_r mod XN1（F₂[x]-線形・x 同変）。
- L := lcm_r(cof_r)、u := XN1/L、G := im μ = ideal(u) ≅ F₂[x]/(L)。
- **K := ker μ**、dim K = W − deg L。τ := M 上の成分ごとの x 乗算（K を保つ）。
- H := ann(K) = ∏_φ φ^{u_φ}、u_φ := v_φ(cof) の第二最大値（k ≥ 2。K3244 PAT）。
- φ は XN1 の既約因子全体の pool。v_{φ,r} := v_φ(cof_r)、M_φ := v_φ(XN1)。
- K3239 分類: K^φ := ker(φ^{M_φ}|_K) ≅ ⊕_i F₂[x]/(φ^{c_i})、
  多重集合 {c_i} = {v_{φ,r}: r} から argmax（同点は最小添字）1個を除いたもの（0除去）。
  n_φ := #{c_i} = max(0, #{r: v_{φ,r} > 0} − 1)。
- F₂ なので加算は XOR。p ∈ F₂[x] の「x 乗算」= ビットシフト。
- 慣例: ann(0) = (1)。v_φ(0) = +∞ として扱う。gcd(A, x) = 1（A | x^m+1 型なので常に成立）。

## 2. 定理 ORB（軌道構造とセンサスの閉形式）

### 補題 L1（軌道長 = annihilator の位数）

c ∈ K、A := ann(c) のモニック生成元（A | H）とすると
**|orbit_τ(c)| = ord(x mod A) := min{t ≥ 1: A | x^t+1}**（A = 1 のとき値 1）。

証明: τ^i(c) = x^i·c（加群作用）。i ≥ j として
x^i c = x^j c ⟺ x^j·(x^{i−j}+1)·c = 0。x^j は M 上可逆（gcd(x, cof_r) = 1 各成分で成立）で
K を保つので、⟺ (x^{i−j}+1)·c = 0 ⟺ A | x^{i−j}+1。よって軌道長は
min{t ≥ 1: x^t c = c} = min{t ≥ 1: A | x^t+1} = ord(x mod A)。∎

系: ann は軌道上一定（ann(x^i c) = ann(c): x^i が ann(c) を保つ可逆乗法）。
τ = id on K ⟺ H | x+1。ord(τ|_K) = ord(x mod H)（= K3244 POI の lcm pairwise と一致）。

### 定理 ORB-C（ann-exact センサスの per-φ 因子分解）

N(A) := #{c ∈ K: ann(c) = (A)} とする。c ↦ (c_φ)_φ（c_φ := K^φ 成分、CRT/冪等元射影）は
全単射で ann(c) = ∏_φ ann(c_φ)（互いに素な primary 部の積）なので

**N(A) = ∏_φ N_φ(a_φ)**、a_φ := v_φ(A)。

各 φ について（d := deg φ、K^φ の不変因子 c_1, …, c_{n_φ}）:

- N_φ(0) = 1（K^φ の零元のみ）
- a ≥ 1 に対し **N_φ(a) = 2^{d·Σ_i min(a−1, c_i)} · (2^{d·#{i: c_i ≥ a}} − 1)**

導出: R_i := F₂[x]/(φ^{c_i})、y ∈ R_i、y = φ^b·(unit) (b < c_i) のとき
ann_{R_i}(y) = (φ^{c_i−b})、y = 0 のとき ann = (1)。
T_φ(a) := #{y ∈ K^φ: v_φ(ann(y)) ≤ a} = ∏_i #{y ∈ R_i: c_i − v(y) ≤ a or y = 0}
= ∏_i 2^{d·min(a, c_i)} = 2^{d·Σ_i min(a, c_i)}
（b := c_i − a ≤ 0 ⟺ a ≥ c_i のとき全要素、b ≥ 1 のとき #(φ^b) = 2^{d(c_i−b)} = 2^{da}、
b = 0 のとき非零で v ≥ c_i は 0 個で y=0 のみ → 1 = 2^{d·min(a,c_i)} with a=0。
厳密には: v(y) ≥ c_i − a ⟺ y ∈ (φ^{max(0,c_i−a)})、その濃度は 2^{d·min(a,c_i)}）。
N_φ(a) = T_φ(a) − T_φ(a−1) で、Σ min(a,c_i) − Σ min(a−1,c_i) = #{c_i ≥ a} より公式を得る。∎

### 系（センサス恒等式）

- **Σ_{A | H} N(A) = 2^{dim K}**: ∏_φ T_φ(u_φ) = 2^{Σ_φ d_φ Σ_i c_i} = 2^{dim K}（K3239 次元公式）。
  A | H のみ現れる（(H) ⊆ ann(c) より ann(c) | H）。
- **N(A) ≡ 0 mod ord(x mod A)**（軌道が ann ごとに等長分割するというだけの理由で成立する
  非自明な整除性。divis 7739 + poly_divis 80210 チェック）。
- 軌道数: #orbits = Σ_A N(A)/ord(x mod A)。Burnside による独立照合
  （#orbits = (1/ordτ)·Σ_{t<ordτ} 2^{nullity(T^t+I)}、burnside 2217 ケース）。
- 軌道長センサス: by_len[ℓ] = Σ_{A: ord(x mod A)=ℓ} N(A)/ℓ。

## 3. 定理 GEN（最小生成元数と明示構成）

### 主張

**min #gens_{F₂[x]}(K) = max_φ n_φ = max_φ max(0, #{r: v_{φ,r} > 0} − 1) =: mg**、
かつ生成元は次の明示構成で得られる（k = 1 なら K = M で mg = 0）。

### 構成（φ ごと、r ごと）

φ を固定し n_φ ≥ 1 とする。r* := argmax_r v_{φ,r}（同点は最小添字）、v* := v_{φ,r*}。
各 r ≠ r*（v := v_{φ,r} ≥ 1）に対し:

- e_r := cof_r の φ^v 部の CRT 冪等元（F₂[x]/(cof_r) において φ^v 部で 1、他 primary 部で 0）
- u_r := (gh_r / φ^{M_φ−v}) mod φ^v（gh_r の φ-unit 部。v_φ(gh_r) = M_φ − v に注意）
- t := u_r · φ^{v*−v} · (u_{r*})^{-1} mod φ^{v*}（u_{r*} は r* 版の unit 部。**v_φ(t) = v*−v**）
- e_{r*} := cof_{r*} の φ^{v*} 部の CRT 冪等元、a_{r*} := e_{r*}·t mod cof_{r*}
- **k_{φ,r} := (0, …, e_r (r 番目), …, a_{r*} (r* 番目), …) ∈ M**

大域生成元: g_j := XOR_{φ: n_φ > j} k_{φ, j番目}（j = 0..mg−1）。K は線形なので g_j ∈ K。

### 証明

(1) **k_{φ,r} ∈ K**: μ(k) = e_r·gh_r + a_{r*}·gh_{r*} mod XN1。
φ 部: v_φ(e_r·gh_r) = M_φ − v で e_r·gh_r ≡ φ^{M_φ−v}·u_r (mod φ^{M_φ})、
a_{r*}·gh_{r*} ≡ t·φ^{M_φ−v*}·u_{r*} = u_r·φ^{v*−v}·u_{r*}^{-1}·φ^{M_φ−v*}·u_{r*}
= u_r·φ^{M_φ−v} (mod φ^{M_φ})。和 ≡ 0 (mod φ^{M_φ})。
ψ ≠ φ 部: v_ψ(e_r) ≥ v_{ψ,r}（冪等元は他 primary で 0）、v_ψ(e_{r*}) ≥ v_{ψ,r*} より
各項の v_ψ ≥ M_ψ。よって μ(k) は XN1 の全 primary 冪で割り切れ、deg < deg XN1 より 0。

(2) **ann(k_{φ,r}) = (φ^{v})**: 成分 r の ann は (φ^v)（e_r は φ^v 部の単元×1、他 0）。
成分 r* の ann は (φ^{v*−v_φ(t)}) = (φ^{v*−(v*−v)}) = (φ^v)。
他成分は 0。ann は成分 ann の lcm なので (φ^v)。

(3) **{k_{φ,r}} は K^φ を生成**: 射影 proj_r: K^φ → F₂[x]/(φ^{v_{φ,r}})（r 成分の φ 部）は
F₂[x]-線形。r ≠ r* 上で proj_r(k_{φ,r'}) = 0 (r' ≠ r)、proj_r(k_{φ,r}) = 1（単元）。
よって Σ_{r'} p_{r'}·k_{φ,r'} = 0 ⟹ 各 r で φ^{v_r} | p_r、すなわち cyclic 部分加群
F₂[x]k_{φ,r} は独立直和。|⊕_r F₂[x]k_{φ,r}| = ∏_r 2^{d·v_r} = 2^{d·Σ c_i} = |K^φ|
（K3239）。よって一致。

(4) **最小性（Nakayama）**: K^φ/φK^φ は F₂[x]/(φ) 上 n_φ 次元（dim_{F₂} = d·n_φ。
キットでは dim K^φ − dim φK^φ = d·n_φ を行列で直接照合、nakayama 2567）。
任意の生成系の像はこの商を F₂[x]/(φ)-加群として生成し、1 個の生成元の張る像は
高々 1 次元なので #gens ≥ n_φ（各 φ）。よって #gens ≥ mg。
構成 (3) と φ 横断バッチ（primary 分解は関手的なので span は φ 部ごとに直和）で
mg 個で生成可能。∎

キットでは (1)(2) を μ(k) = 0・L·a ≡ 0 等の多項式演算で、(3) を
「τ^j g_j (j = 0..d−1) の rank = d」の直接行列検証で（gen_span 3728）、
(4) を Nakayama 次元の行列照合で確認。

## 4. 定理 SPL（τ 不変補空間・拡大の分裂）

### 主張

L ≠ 1 なら（L = 1 なら K = M で自明）、次の m ∈ M が存在し、
P := F₂[x]·m ⊆ M は τ 不変で **M = K ⊕ P**（F₂[x] 加群として）、μ|_P: P → G は同型。
よって短完全列 0 → K → M → G → 0 は**常に** x 同変に分裂する（K3239 open「存在条件」の
答え: 条件なし・常に存在）。

### 構成（argmax selector）

各 φ（u_φ ≥ 1、すなわち φ | L）に対し r*(φ) := argmax_r v_{φ,r}（同点は最小添字）、
a_{r*(φ)} := XOR_{φ: r*(φ)=r} e_φ(r)（e_φ(r) は cof_r の φ^{v_{φ,r}} 部の CRT 冪等元）。
m := (a_1, …, a_k)、w := μ(m)。

### 証明

(1) **gcd(w, XN1) = u**: v_φ(w) を見る。φ | L のとき r* 項の φ  valuation は
v_φ(e_{r*}·gh_{r*}) = 0 + M_φ − v_{r*} = M_φ − v_φ(L)。
他の r の項は v_φ(a_r·gh_r) ≥ v_{φ,r} + M_φ − v_{φ,r} = M_φ > M_φ − v_φ(L)
（a_r は φ | L 側の冪等元 XOR で v_φ(a_r) ≥ v_{φ,r}；v_{φ,r} = 0 でも ≥ M_φ）。
同点 r'（v_{φ,r'} = v_{r*}）は φ の冪等元をもらえないので v_φ(a_{r'}) ≥ v_{φ,r'}、
よって項の v_φ ≥ M_φ。したがって r* 項が φ-adic 主導桁を独占し
v_φ(w) = M_φ − v_φ(L)。φ ∤ L（全 r で v_{φ,r} = 0）なら全項で v_φ ≥ M_φ で
v_φ(w) = M_φ。よって gcd(w, XN1) = ∏_φ φ^{M_φ − v_φ(L)} = XN1/L = u。

(2) **ann(m) = (L)**: L·a_r ≡ 0 (mod cof_r) 各 r（v_φ(L) + v_φ(a_r) ≥ v_{φ,r}:
r = r*(φ) では v_φ(L) = v_{φ,r} ≥ v_{φ,r} ✓、他は v_φ(a_r) ≥ v_{φ,r} ✓）より (L) ⊆ ann(m)。
逆に {m, τm, …, τ^{degL−1}m} が線形独立（rank = deg L、キットで直接照合）なので
ann(m) の次数 ≥ deg L、よって ann(m) = (L)。

(3) **σ: G → M、x^i·w ↦ x^i·m は well-defined**: ann(w) = (XN1/u) = (L) ⊆ ann(m) = (L)。
F₂[x]-線形・μ∘σ = id_G（μ(m) = w、μ が x 同変）。

(4) **M = K ⊕ P**: P = im σ は F₂[x] 部分加群（τ 不変）。μ|_P 単射
（μ(x^i m) = x^i w、{x^i w}_{i<degL} は F₂[x]/(XN1) で独立: v_φ(w) = M_φ − v_φ(L) < M_φ
かつ w = u·unit なので ideal(u) は F₂[x]/(L) と同型、dim = deg L）。
dim P = deg L、dim K = W − deg L、K ∩ P = 0（rank 照合）より M = K ⊕ P。∎

注意: 分裂は argmax の tie-break に依存する**非標準的**な選択である（標準的な
x 同変分裂が常に存在するとは限らないことが点数の大きいケースの挙動から示唆されるが、
本キットは非標準構成の存在のみを主張する）。SPL により M ≅ K ⊕ F₂[x]/(L) という
加群分解も従う（τ の M 全体での構造は K 側と G 側の直和に完全に帰着）。

## 5. 検証設計（チェック一覧）

すべて単一ケース内で、複数の独立ルートで照合:

| チェック | 件数 | 内容 |
|---|---|---|
| dim | 3728 | dim K の3ルート一致: 直接核・W−degL・K3239閉形式 Σ d_φ Σ c_i |
| spectrum | 2567 | nullity(φ^j(T)) = d_φ·Σ_i min(j, c_i)（j = 1..u_φ+1、K3239 アンカー） |
| sumN | 3728 | Σ_{A\|H} N(A) = 2^{dimK} |
| divis | 7739 | N(A) ≡ 0 mod ord(x mod A)（A | H ごと） |
| enum_full | 2151 | dim K ≤ 8: K の全要素 2^{dimK} 個を列挙し、ann を CRT 射影で直接計算、N(A)・軌道長・軌道数が公式と完全一致 |
| enum_len | 64 | 8 < dim K ≤ 14: 全要素の軌道長センサスが by_len と一致 |
| burnside | 2217 | #orbits = (1/ordτ) Σ_t 2^{nullity(T^t+I)} |
| gen_phi / gen_span | 2567 / 3728 | 明示生成元の μ=0・個数・τ^j g の rank = d |
| nakayama | 2567 | dim K^φ − dim φK^φ = d_φ·n_φ、dim K^φ = d_φ Σ c_i |
| cyc_reg | 2217 | K3239 基準4: K cyclic ⟺ mg = 1 ⟺ d = deg H |
| k2_reg | 3728 | k = 2 では常に mg ≤ 1（回帰） |
| spl_w / spl_P / spl_annw / spl_direct / spl_equiv / spl_iso | 3507×6 | gcd(w,XN1)=u・L·m=0・dim F₂[x]m = degL・P τ-安定・K∩P=0・μ 同変・μ\|_P 単射 |
| spl_trivial | 221 | L = 1 ⟺ K = M |
| tauid_reg | 3728 | τ = id ⟺ H \| x+1 |
| poly_sumN / poly_divis | 5721 / 80210 | 純多項式ルート（行列なし）で N(A) 公式・整除性・総和を独立再計算 |

- core: K3243/K3244 と同一ケース空間（N = ∏n ≤ 256・safe_n・divisor cap 付きタプル
  グリッド、k = 2..5、計 3728）。ext: 追加タプル 2072（poly ルートのみ）。
  full: g_r = 1 タプル 3649（poly ルートのみ）。
- worked examples 6件（明示的期待値つき）: E3×E3 (g=(3,3)) センサス {1:1, 3:1}、
  4×4 g=1 {1:2, 2:1, 4:3}、3×6 g=(7,21) {1:2}、6×6×6 g=(7,27,21) {1:2, 2:1, 3:2, 6:1}、
  3×5 {1:2}、2×4 g=1（L = x⁴+1・u = x⁴+1）。
- 決定性: 再実行で `meta.elapsed_sec` 以外 byte-identical（2回 + キット内 1回で確認）。

## 6. census anatomy（core 3728 の観察、有限データ）

- mg 分布: 0: 1511, 1: 1672, 2: 445, 3: 86, 4: 12, 5: 2。mg = 5 は (n, n, n, n) 型の
  4因子同型タプル等。k = 2 では mg ≤ 1（cyc_reg と整合: k=2 は常に cyclic）。
- ord(τ|_K) 分布: 1: 2690（τ = id、H | x+1）、2: 299, 3: 341, 4: 118, 5: 73, 6: 59,
  7: 46, 8: 27, 9: 27, 10: 10, 11: 14, 12: 4, 13: 4, 14: 1, 15: 10, 16: 5
  （観測最大 16 ≤ Burnside cap 40、全 d ≥ 1 ケースで Burnside 照合が走った）。
- 軌道長センサス総計（census_len_total）は 1..16 に分布、長さ 1（固定点）7225 軌道。
- SPL: deg L ≥ 1 が 3507 ケース、L = 1（K = M）が 221 ケース。

## 7. not claimed（エピステミック開示）

- 本キットは**加群レベルの有限ケース検証 + 上記の紙レベルの一般証明**からなる。
  証明本文（§2–§4）は任意の (n_r, g_r) に対する全称主張であり、コードはその
  特殊ケースの機械照合である。有限センサス（§6）は有限データの観察としてのみ提示。
- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。check.py / build.py は未実施
  （repo checkout を伴う運用は長期レーン側の管理）。
- K番号は仮番号（出版時の最新 main で確認済み: K3245 は空き）。
- q 点版・固定幅・r 人対戦への拡張は本キットのスコープ外（未到達）。
- GEN の最小性は F₂[x]-加群としての生成元数（F₂-線形空間としての次元とは別物）。

## 8. ファイル

- `scripts/grid_kernel_orbit_generators_complement_verify.py`: 検証器本体
- `outputs/grid_kernel_orbit_generators_complement_verify.json`: 全カウンタ・ヒストグラム・worked examples
- `outputs/grid_kernel_orbit_generators_complement_verify.log`: 実行ログ
- `MANIFEST-sha256`, `MANIFEST-dependencies.txt`: 完全性・依存
