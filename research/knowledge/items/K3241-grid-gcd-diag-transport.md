---
id: K3241
title: "grid積テンソルコードの対角輸送ψ^{-1}(T)の非互いに素完全決定（任意パリティ）: ψ^{-1}(T) = ideal(g_T)・g_T | x^D+1・D側切断S_Dは同じ生成元（dim ψ^{-1}(T) = (N−D) + dim S_D・T ∩ im ψ = θ(S_D)）・g_T = A/TにおけるXの最小多項式（X^D = 1）・テンソル交叉補題でT = ∩_r E_r・g_T = lcm_r g^(r)・組成因子多重度公式 mult_{A/T}(χ) = 2^B − ∏_r(2^{b_r} − v_{π_r}(g_r))・bad特徴標判定 χ bad ⟺ ∃r g_r(ζ_r) = 0（μ_{2^a} = {1}より全特徴標は奇数位数）・rad(g_T) = rad(g_char)すなわちg_char = sqfree(g_T) = gcd(g_T, x^{D'}+1)が任意パリティで成立・半単純閉形式のサポートは全パリティでそのまま。K3240 open(a)を解決。1096ケース+7443全列挙 ALL PASS・決定的・proved"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, tensor-product, diagonal-map, non-coprime, gcd, coprime-boundary, character, composition-factor, jordan-holder, uniserial, minimal-polynomial, ideal, radical, multiplicity, semisimple, even-case, k-factor
aliases: [diagonal transport of tensor code at gcd greater than one, psi inverse of tensor code is cyclic ideal, same generator on D-side section, gT divides x to D plus one, tensor intersection lemma, constraint decomposition T equals intersection of E r, gT lcm of per-coordinate generators, composition multiplicity formula 2^B minus product, bad character criterion some g r zeta r zero, character radical equals g char, g char squarefree part of g T, minpoly of induced shift on quotient algebra]
relations:
  - type: resolves-open
    target: K3240
    note: "K3240のopen(a)「ψ^{-1}(T)の構造」を解決。ψ^{-1}(T) = ideal(g_T)（g_T | x^D+1）でD側切断S_D = {w: θ(w) ∈ T}は同じ生成元のイデアル、次元恒等式 dim ψ^{-1}(T) = (N−D) + dim S_D、T ∩ im ψ = θ(S_D)。さらにg_T = A/TにおけるXの最小多項式（Krylov経路で独立検証）で、テンソル交叉補題によりT = ∩_r E_r・g_T = lcm_r g^(r)がk因子・全パリティで成立"
  - type: related
    target: K3240
    note: "T9/T10でK3240のT5境界を強化: rad(g_T) = rad(g_char)（g_char = sqfree(g_T) = gcd(g_T, x^{D'}+1)）が任意パリティで証明され、半単純T4閉形式のサポート（bad特徴標集合Λ_bad = {χ: ∃r, g_r(ζ_r) = 0}）は偶数ケースでもそのまま。変わるのは重複度（Jordanブロックサイズe_π ≤ 2^{v_2(D)}）のみ"
  - type: related
    target: K3238
    note: "μ側（im μ = ideal((x^N+1)/L)）に対しテンソル側の輸送が同程度に完全決定された。残る非対称は定量的（偶数ケースのe_π閉形式はopen）。D | lcm(n_r)とdim im μ = deg lcm(cof_r)の双対的関係はopen directionとして記録"
  - type: related
    target: K3230
    note: "互いに素での回帰: ψ同型によりdim ψ^{-1}(T) = ∏ dim C_r（T7・K3230 Lemma B'）。テンソル交叉補題はK3230の交叉計算の代数的本体の一般化"
artifacts:
  - path: research/experiments/grid-gcd-diag-transport-0609z-20261225/scripts/grid_diag_transport_verify.py
    role: verifier
    note: "1096コードケース（98長さタプル・k=2..5・N≤256・互いに素/半単純非互いに素/偶数非互いに素混在）+12補題スポット+7443補題全列挙でALL PASS・stdlibのみ・決定的（再実行でJSON byte-identical・elapsed欄以外）・74秒・exit 0。T1: x安定・g_T | x^D+1・次元。T2: S_Dイデアル・同一生成元・次元恒等式・T ∩ im ψ = θ(S_D)。T3: Krylov最小多項式 = g_T・X^D = 1。T6: ∩E_r次元・lcm分解。T9: rad等式（全ケース）。T10: π一次部分の次元を独立線形代数（ker π(X)^{2^{v_2(D)}}の原像）と特徴標公式で照合（N≤64・649ケース・全パリティ）"
  - path: research/experiments/grid-gcd-diag-transport-0609z-20261225/outputs/grid_diag_transport_verify.json
    role: data
    note: "コンパクト決定的JSON: 集計stats+failed_cases・長さタプル別ロールアップ107件・補題スポット12+全列挙7443・census（偶数552ケース中125ジャンプ・ヒストグラム{1:48,2:13,3:42,4:6,5:4,6:2,7:7,9:3}・ショーケース10件）・ジャンプ125ケースのスリム記録（n・g・D・g_T・g_char・g^(r)・次元・チェックビットマスクck）"
  - path: research/experiments/grid-gcd-diag-transport-0609z-20261225/README.md
    role: proof
    note: "完全証明: T1（TはAのイデアル・ψ^{-1}(T)のx安定性とg_T | x^D+1）・T2（ρの核の切断・同一生成元・次元恒等式・T ∩ im ψ = θ(S_D)）・T3（Ann(A/T) = ideal(g_T)・最小多項式）・テンソル交叉補題（直和分解W = W⊕U'⊕V'⊕Zの16項分解と共通項）・T6（∩E_rとlcm）・T9/T10（単項列環のassociated graded・F_{2^a}⊗F_{2^b} = F_{2^lcm}^{gcd}・Jordan-Hölder・μ_{2^a} = {1}パリティ事実・bad特徴標判定とrad公式）・T4半単純閉形式・T7/T8・censusと局所模型価値法（(2,4)→(x+1)²・(2,16),(1,(x+1)^13)→(x+1)^7の手計算）・not-claimed明記"
  - path: research/experiments/grid-gcd-diag-transport-0609z-20261225/outputs/grid_diag_transport_verify.log
    role: data
    note: "クリーン実行のstdout（cases=1096 pass=1096 fail=0 lemma=12/12 lemma_brute=7443/7443・RESULT: ALL PASS・exit 0）"
  - path: research/experiments/grid-gcd-diag-transport-0609z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/grid-gcd-diag-transport-0609z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "証明: kit README（T1-T10+テンソル交叉補題の完全証明。核: TはAのイデアルなのでψ^{-1}(T)はx安定イデアル、ψ = θ∘ρでD側切断が同じ生成元、Ann_{F_2[x]}(A/T) = ψ^{-1}(T)でg_T = X̄の最小多項式、交叉補題は直和の共通項、T9/T10はA_{r,π} = F_2[x]/(π^{2^{b_r}})の単項列環性とassociated graded・Frobenius対角軌道（サイズlcm deg）・Jordan-Hölder加法性・char 2でμ_{2^a} = {1}）。機械検証: 1096+12+7443 ALL PASS・決定的（elapsed欄以外byte-identical）・T10は独立線形代数経路（ker π(X)^{2^{v_2(D)}}原像の次元）と特徴標公式の全照合・補題は2×2全列挙6561+3×2/2×3全直線441の集合実装で独立検証。手検証例: (2,4),(x+1,1)→g_T = (x+1)²・(2,16),(1,(x+1)^13)→g_T = (x+1)^7・(2,24),(x+1,1)→g_T = (x³+1)^4"
open_questions: "偶数（非半単純）ケースでの重複度e_π = v_π(g_T)の閉形式（局所模型z_r = x_r+1での価値法はc_rの2付値がb_r以上のとき単項式崩壊でeを読み取れるが、混合モノミアルz_1+z_2+…の両側価値解析は未解決・e_π ≤ 2^{v_2(D)}は既知・奇数値3,5,7の発生はcensus記録済み）・XのA/T上のJordanブロックサイズの完全決定（T10の組成因子数とは別）・D（対角部分群位数）とμ側dim im μ = deg lcm(cof_r)（K3238）の双対的関係・q点版・固定幅への構造補題応用（11×11枝刈りへの接続）"
date: 2026-12-25
---

# grid積テンソルコードの対角輸送の非互いに素完全決定（K3240 open(a)解決・radicalと組成多重度の全パリティ公式）

## 主張 (proved・全称・任意k≥2・任意gcd・任意パリティ)

K3240の設定（R = F_2[x]/(x^N+1)・A = ⊗_r F_2[x]/(x^{n_r}+1) = F_2[⊕Z_{n_r}]・
対角写像ψ: R → A, x ↦ X = ⊗x^{N/n_r}・D = ord(g̃) = lcm_r n_r/gcd(n_r,N/n_r)・
ρ: R → F_2[x]/(x^D+1)・θ: x ↦ g̃（単射・ψ = θ∘ρ））で、
C_r = cyclic_{n_r}(g_r)・T := ⊗_r C_r とすると:

1. **ψ^{-1}(T) = ideal(g_T)はRのイデアル（長さNのcyclic code）で
   g_T | x^D+1**（TはAのイデアルなのでψ^{-1}(T)はx安定・ker ψ ⊆ ψ^{-1}(T)）。
2. **S_D := {w ∈ F_2[x]/(x^D+1): θ(w) ∈ T}は同じ生成元g_Tのイデアル**で
   **dim ψ^{-1}(T) = (N−D) + dim S_D**・**T ∩ im ψ = θ(S_D)**。
3. **g_T = A/TにおけるX̄の最小多項式**（Ann(A/T) = ψ^{-1}(T)）で
   **X^D = 1 in A/T**。
4. **テンソル交叉補題** (U_1⊗U_2)∩(V_1⊗V_2) = (U_1∩V_1)⊗(U_2∩V_2)
   （直和分解による初等証明・2×2全列挙6561+3×2/2×3全直線441で独立検証）。
   帰納法で **T = ∩_r E_r**（E_r = C_r⊗(⊗_{s≠r}A_s)）・
   **S_D = ∩_r S^(r)**・**g_T = lcm_r g^(r)** がk因子・全パリティで成立。
5. **組成多重度公式 (T10)**: n_r = 2^{b_r}n'_r（n'_r奇数）・B = Σb_r・
   根タプルχ = (ζ_r)（ζ_r ∈ μ_{n'_r}・minpoly ζ_r = π_r）・
   λ(χ) = ∏ζ_r^{c_r} に対し、F_2[X]-加群A/Tの組成因子で
   S_{π(λ)} = F_2[x]/(π(λ))の個数は
   **[2^B − ∏_r(2^{b_r} − v_{π_r}(g_r))]/deg π(λ)**、
   π-一次部分の次元は
   **dim(A/T)_π = Σ_{χ: minpoly λ(χ)=π}[2^B − ∏_r(2^{b_r}−v_{π_r}(g_r))]**。
6. **bad特徴標判定とradical (T9)**: χがbad（A/Tに組成因子を寄与）
   ⟺ **∃r: g_r(ζ_r) = 0**（char 2ではμ_{2^a} = {1}なので全根は自動的に
   奇数位数・K3240のg_char計算の「奇数部制限」は空振り）。よって
   **rad(g_T) = rad(g_char)**、すなわち任意パリティで
   **g_char = sqfree(g_T) = gcd(g_T, x^{D'}+1)**（D' = Dの奇数部）。
   半単純T4閉形式のサポートは全パリティでそのまま成立し、
   変わるのは重複度のみ（e_π ≤ 2^{v_2(D)}）。
7. 半単純（全n_r奇数）では **g_T = ∏_{Λ_bad} minpoly(λ(χ))**
   （Λ_bad = ∪_r ζ_r^{c_r}·μ_{D_{−r}}・D_{−r} = lcm_{s≠r}m_s）。
8. 互いに素では **dim ψ^{-1}(T) = ∏dim C_r**（K3230 Lemma B'回帰）。
   全g_r = 1 → g_T = 1・あるg_r = x^{n_r}+1 → g_T = x^D+1（dim = N−D）。

## 主要な発見

- **「奇数部制限」の空振り**: F̄_2には非自明な2べき根が存在しない
  （x^{2^a}−1 = (x−1)^{2^a}）ので、特徴標は全て自動的に奇数位数。
  K3240のT5でg_charを「奇数部で計算」していた区別は実は意味を
  持たず、g_charは常にg_Tのsquarefree part。偶数ケースで起きるのは
  サポートの変化ではなく2べき重複度の跳躍のみ（census: 552偶数
  ケース中125ジャンプ・ヒストグラム{1:48,2:13,3:42,4:6,5:4,6:2,7:7,9:3}）。
- **Ann(A/T) = ψ^{-1}(T)**: 輸送イデアルは商加群の消滅イデアルそのもの。
  これがg_Tの最小多項式性（T3）と組成因子経由のradical計算（T9）を繋ぐ。
- **局所模型価値法**: π = x+1でz_r = x_r+1とおくとX = ∏(1+z_r)^{c_r}・
  S = ideal(∏z_r^{v_r})。c_rの2付値がb_r以上のときX−1は単項式に崩壊し
  e_πを価値計算で読み取れる: (2,4),(x+1,1) → X = 1+z_2²・S = z_1A →
  e = 2（g_T = (x+1)²）・(2,16),(1,(x+1)^13) → X = 1+z_2²・S = z_2^13A →
  e = ceil(13/2) = 7（g_T = (x+1)^7）。censusと一致。

## エピステミック状態

- 主張1-8は全称証明（kit READMEに完全証明）。
- census（ジャンプ統計・ショーケース）は有限サポート
  （98タプル・N≤256・k≤5・コード族cap付き）。
- 偶数ケースのe_π閉形式はnot-claimed（open_questionsへ記録・
  局所模型はc_rの高2付値ケースのみで、混合モノミアルケースは未解決）。
- 11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。

## 検証

- 1096コードケース+12補題スポット+7443補題全列挙 ALL PASS・
  74秒・stdlibのみ・決定的（再実行でJSON byte-identical・elapsed欄以外）。
- T10は独立二経路: 特徴標列挙（GF(2^m)・決定的最小既約多項式）と
  線形代数（ker π(X)^{2^{v_2(D)}}の原像次元）の全π照合（649ケース）。
- 補題は集合実装（spanの全列挙・bit-spreadテンソル埋め込み）で
  線形代数コアと独立。
- 出力: research/experiments/grid-gcd-diag-transport-0609z-20261225/
