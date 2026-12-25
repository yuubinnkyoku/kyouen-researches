---
id: K3251-grid-gsym-count
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, grid, kernel, module-structure, splitting, section, fiber, symmetry, group-action, orbit-partition, fixed-point, coset, invariant-factors, closed-form, census, any-parity, k-factor
aliases: [K cap Fix orbit decomposition, even orbits cancel in mu, dim closed form via odd orbit lcm, rank of odd subsystem equals deg L_E, invariant sections exist iff L equals L_E, argmax on odd orbit criterion, invariant section count 2^dim or 0, K_E invariant factors with one argmax removed, unit ratio correction for explicit generators, naive generator trap on 2 12 g 27, fully symmetric section unique for odd k, no fully symmetric section for even k, swap invariant count closed form]
relations:
  - type: resolves-open
    target: K3250
    note: "K3250 open「swap 不変セクションの個数 2^{dim(K∩Fix)} の (n_r,g_r) からの直接閉形式」を解決し、swap から任意の Γ ≤ Aut(n,g) へ一般化。(1) COR-SWAP: dim(K∩Fix(swap)) = deg cof_1 + Σ_{r≥3} deg cof_r − deg L'（L' = lcm(cof_r: r≥3)）。個数は L|L' なら 2^dim。（2）一般の軌道分割 P に対し GSYM-DIM: dim(K∩Fix(P)) = Σ_{偶ブロック} deg cof_O + Σ_{奇ブロック} deg cof_O − deg L_E、GSYM-EXIST: 存在 ⟺ L|L_E ⟺ 各 φ|L の argmax が奇ブロック上で達成、GSYM-COUNT: 個数 2^dim / 0。SPL-SYM（k=2 no-go）と SPL-SYM2（k≥3 存在判定）は共に特殊化として回収し、検証器は swap 分割で K3250 の m0 ベース計算と3独立ルートで照合（305 分割・全一致）。"
  - type: extends
    target: K3239
    note: "K3239 の不変因子分類（K^φ ≅ ⊕F₂[x]/(φ^{c_i})・{c_i} = {v_{φ,r}} から argmax 1個除去）を奇ブロック部分系 K_E = ker(μ_E: ⊕_{O∈E}F₂[x]/(cof_O) → F₂[x]/(XN1)) に制限: K_E^φ ≅ ⊕_{O∈E\\{O*}} F₂[x]/(φ^{s_O})（GSYM-INV）。離散分割（E = 全シングルトン）で K3239 本体を回収。明示生成元には単元比補正 c_O = h_O·h_{O*}^{-1} mod φ^{s*} が必要（h_O = gh_O/φ^{M−s_O} はブロックごとに異なる単元）。ナイーブ生成元は (2,12) g=(1,27) で反例（v_{x+1} = 7 < M = 8）。φ^j プロファイル検証 6938 件で不変因子そのものは補正前から数値的に確認済み。"
  - type: related
    target: K3244
    note: "GSYM-INV の系として ann(K_E) = ∏_φ φ^{secondmax_{O∈E} s_O}（K3244 PAT の部分系版）が従う。偶ブロック分を含む K∩Fix(P) の ann は lcm(∏_φ φ^{max_{O∈Ev} v_{φ,O}}, ann(K_E))。"
  - type: related
    target: K3245
    note: "セクションの全体像は K3245 SPL + K3250 SPL-CLASS（セクション = ファイバー μ⁻¹(u)・torsor）の上に、対称性による制限 S∩Fix(P) を載せた。Γ 不変セクションの個数は陪集構造から直ちに 2^{dim(K∩Fix(P))}。"
  - type: related
    target: K3248
    note: "K3248（grid-tight-witness-gside / grid-gside-witness-consume）の GSIDE 消費 u[φ][r] との接続は今後課題: 奇ブロック上の argmax 達成が witness 消費とどう対応するか（open questions 参照）。"
  - type: related
    target: K3238
    note: "k=2 対称ケースでは dim(K∩Fix(S_2)) = deg cof_1（COR-SWAP で k=2・L'=1 の特殊化）。K3238 の k=2 特異点解析に対称性制限の閉形式を供給。"
artifacts:
  - research/experiments/grid-gsym-count-0915z-20261225/README.md
  - research/experiments/grid-gsym-count-0915z-20261225/scripts/grid_gsym_count_verify.py
  - research/experiments/grid-gsym-count-0915z-20261225/outputs/grid_gsym_count_verify.json
  - research/experiments/grid-gsym-count-0915z-20261225/outputs/grid_gsym_count_verify.log
open_questions: "μ⁻¹(u) ファイバー構造の g 側（g_r の消費 u[φ][r]・K3248 GSIDE）からの直接特徴づけと、奇ブロック argmax 達成条件の g 側読み取り。GSYM の q点版・固定幅・r人対戦・d次元版への移植（K3250 から引き継ぎ・未到達）。Γ が座標置換以外のケース自己同型（例: x ↦ x⁻¹ 反転・r ↦ n_r−r）を持つ場合の不変セクション理論。SPL-TORSOR の自然性の精密化と Γ 同変分裂の関手的意味付け。K_E の不変因子と K3244 PAT 型 ann の g 側（GENG/TAB・K3249）との統合。"
date: 2026-12-25
session: 2026-12-25 0915z fastlane (0945z セッションの続き・第2キット)
---

# Γ不変セクションの完全計数: 軌道分解閉形式（K3250残openの解決・swap から任意の部分群 Γ への一般化）

## 主張 (proved・全称・任意k≥2・任意g_r | x^{n_r}+1・任意Γ ≤ Aut(n,g)・任意パリティ)

K3238/K3239/K3244/K3250 設定（記法は K3250 §1 と同一）。Aut(n,g) :=
{γ ∈ S_k : (n_{γ(r)},g_{γ(r)}) = (n_r,g_r) ∀r}、Γ ≤ Aut、P := Γ の軌道分割、
E := P の奇ブロック（|O| mod 2 = 1）全体、L_E := lcm(cof_O : O∈E)
（E 空なら 1）:

1. **GSYM-ORBIT**: Fix(Γ) は軌道分割 P のみで決まり、P は (n,g) 同値類を
   細分し、逆に class-refining な任意の P はある Γ ≤ Aut の軌道分割。
   よって「全 Γ」の検証は「全 class-refining 分割」の検証に等しい。
2. **GSYM-DECOMP**: K ∩ Fix(P) ≅ ⊕_{偶O} F₂[x]/(cof_O) ⊕ K_E
   （K_E := ker(μ_E)、μ_E := 奇ブロック部分系の μ）。偶ブロックは μ で
   消える（|O|·a·gh_O = 0 in F₂）。
3. **GSYM-DIM**: **dim(K ∩ Fix(P)) = Σ_{偶O} deg cof_O +
   Σ_{O∈E} deg cof_O − deg L_E**。rank(μ_E) = deg L_E
   （im μ_E = ideal(XN1/L_E) ≅ R/(L_E)）。
4. **GSYM-EXIST**: Γ 不変セクションが存在 ⟺ **L | L_E**（⟺ L = L_E ⟺
   各 φ | L の v_φ 大域 argmax が奇ブロック上の添字で達成される）。
5. **GSYM-COUNT**: 個数 = **2^{dim(K∩Fix(P))}**（存在時）/ 0（非存在時）。
6. **GSYM-PHI**: φ 毎次元
   dim = degφ·(Σ_{偶O} v_{φ,O} + Σ_{O∈E} s_O − max_{O∈E} s_O)。
7. **GSYM-INV**: K_E^φ ≅ ⊕_{O∈E, O≠O*} F₂[x]/(φ^{s_O})（O* = argmax 1個）。
   明示生成元 v_O = (e_φ at O, e_φ·φ^{s*−s_O}·c_O at O*) は
   **単元比補正 c_O = h_O·h_{O*}^{−1} mod φ^{s*}**（h_O := gh_O/φ^{M−s_O}）
   を要求する。ann(v_O) = φ^{s_O}。

## 系

- **COR-SWAP**（K3250 open の直接の答え）: swap 分割 {{1,2},{3},…} で
  **dim(K∩Fix) = deg cof_1 + Σ_{r≥3} deg cof_r − deg L'**。k=2 で SPL-SYM、
  k≥3 で SPL-SYM2 を回収（個数閉形式が新規）。
- **COR-FULL**: 全等価ケースの全対称 Γ = S_k で、k 奇数なら**常にただ1つの
  全対称セクション** σ(u) = (1,1,…,1) が存在（dim = 0）。k 偶数で非自明
  （cof ≠ 1）なら全対称セクションは存在しない（SPL-SYM no-go の拡張）。
- **COR-DISCRETE**: Γ = 1 で個数 2^{dimK} = #splittings（SPL-CLASS 回収・
  dimK 3ルート・dimk_hist 全キーで回帰照合）。
- **COR-EVEN-FREE**: K∩Fix(P) は偶ブロック分 ⊕_{偶O}F₂[x]/(cof_O) を直和
   因子として含む（偶ブロック上カーネルは最大）。

## 検証

単一ファイル検証器（stdlibのみ・決定的・約4.6秒・byte-identical 再実行2回）。
core 3728 + ext 2072 = 5800 ケース・**軌道分割 7485**（各ケースの全
class-refining 分割・Bell 数最大 203）+ worked examples 12、
**ALL PASS・fail 0**。チェック: gdim/grank/gexist/gcount/gbasis 各 7497・
gphi_dim 13469・gphi_profile 6938（不変因子の完全決定・dim φ^j N^φ ∀j）・
ginv_mu 5287（補正済み生成元）・genum 6954（dim ≤ 6 で S∩Fix(P) 全列挙・
μ = u・ann = L〔K3250 SPL-CLASS(b) 回帰〕）・discrete 3種 5800・
swap_routes 305（K3250 の m0 ベース計算との3ルート一致）。
**K3250 出版出力との回帰アンカー完全一致**: cases 5800/3728/2072・
L1 480/221/259・uniq 2639/1511/1128・sym_cases 305/257/48・
sym_exists 206/184/22・dimk_hist 全キー（スクリプト内照合・MATCH）。

## 記録すべき罠（ナイーブ生成元の反例）

K3239 型の明示生成元として自然に思いつく v_O = (e_φ at O,
φ^{s*−s_O}e_φ at O*) は一般に μ(v_O) ≠ 0。局所成分 φ^{M−s_O}h_O の
キャンセルには単元部 h_O の一致が必要だが、h_O = gh_O/φ^{M−s_O} は
ブロックごとに異なる。最初の反例: (2,12) g=(1,27)・φ = x+1・離散分割
（h_0 = ψ^8・h_1 = ψ^5・ψ = x²+x+1・v_{x+1}(h_0+h_1) = v(ψ^5(ψ³+1)) = 1
より局所和の v = 7 < M = 8）。補正 c_O = h_O·h_{O*}^{−1} mod φ^{s*} で
解消。不変因子の主張自体は φ^j プロファイル検証で補正前から成立。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo方針）。K3251 は出版時点の
  最新 main で空き確認済み。
