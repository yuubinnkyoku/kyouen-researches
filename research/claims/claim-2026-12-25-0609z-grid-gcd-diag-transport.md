---
claim_id: claim-2026-12-25-0609z-grid-gcd-diag-transport
session: 2026-12-25 0609z fastlane
status: CLOSED
created: 2026-12-25
items: [K3241]
---

# claim: テンソルコードの対角輸送ψ^{-1}(T)の完全決定（K3240 open(a)の解決・radicalと組成多重度の全パリティ公式）

## 目標

K3240（0535z・対角写像ψの完全決定）がopen_questions (a)として残した
「ψ^{-1}(T)の構造: dim ψ^{-1}(T) = dim(T ∩ F_2[⟨g̃⟩]) + N − Dの幾何的意味・
T ∩ F_2[⟨g̃⟩]の特徴づけ」を全称定理として解決する。さらに偶数ケースで
g_char（奇数部特徴標積）とg_Tの乖離の正体を、サポートではなく
重複度の跳躍であると決定する。

## 主張（仮番号 K3241・全称・任意k≥2・任意gcd・任意パリティ）

K3240設定（R・A・ψ・D・ρ・θ）でT = ⊗_r C_r:

1. ψ^{-1}(T) = ideal(g_T)・g_T | x^D+1・dim = N − deg g_T。
2. S_D = {w: θ(w) ∈ T}は同じ生成元・dim ψ^{-1}(T) = (N−D) + dim S_D・
   T ∩ im ψ = θ(S_D)。
3. g_T = A/T上のX̄の最小多項式・X^D = 1 in A/T。
4. テンソル交叉補題（全列挙検証済み）→ T = ∩_r E_r・g_T = lcm_r g^(r)。
5. 組成多重度公式: dim(A/T)_π = Σ_{χ: minpoly λ(χ)=π}[2^B − ∏_r(2^{b_r}−v_{π_r}(g_r))]。
6. bad判定: χ bad ⟺ ∃r g_r(ζ_r) = 0（μ_{2^a} = {1}・全根は奇数位数）。
   rad(g_T) = rad(g_char)・g_char = sqfree(g_T) = gcd(g_T, x^{D'}+1)。
7. 半単純閉形式（T4）のサポートは全パリティでそのまま。

## 検証計画

- 決定的検証スクリプト（stdlibのみ・再実行でbyte-identical JSON）:
  1096コードケース（98長さタプル・k=2..5・N≤256・3クラス混在）。
  T1-T3: x安定・整除・次元・S_D同一生成元・Krylov最小多項式（独立経路）。
  T6: ∩E_r次元・lcm分解。T9: rad等式（全ケース・任意パリティ）。
  T10: π一次部分次元を特徴標公式と独立線形代数（ker π(X)^{2^{v_2(D)}}原像）
  で全π照合（N≤64・649ケース）。補題: 12スポット+2×2全列挙6561+
  3×2/2×3全直線441（集合実装で独立）。
- 計算結果を全称定理として過大主張しない。主張1-7はREADME完全証明・
  スクリプトは有限チェック。census（ジャンプ統計）は有限サポート。
- 11×11はUNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。

## 備考

- K番号は仮番号（AGENTS.md規約）・push直前に最新mainで再確認する。
  0609z時点の最新main 338c8a04（06:00:20Z）でitemsへの最終出版は
  K3240（60886d92・修復64f697e5）・K3241は未使用。
- 本件はK3240 open_questions (a)の直接の解決。偶数ケースのe_π閉形式は
  openとして継承（局所模型価値法の進展はcensus・READMEに記録）。

## CLOSE（2026-12-25 0609zセッション・出版コミット ed38985e）

- fetch-back verified 9/9 byte-exact（kit 6ファイル・K item・claim・log、
  すべて出版時点のセッションstagingと一致・raw text照合）。
- kit再実行ALL PASS・決定的（1096ケース+12補題スポット+7443補題全列挙・
  77秒・JSON byte-identical・elapsed欄以外）。
- 証明 T1-T10+テンソル交叉補題レビュー済み（TはAのイデアル・ψ = θ∘ρ・
  Ann(A/T) = ψ^{-1}(T)・直和の共通項・単項列環associated graded・
  F_{2^a}⊗F_{2^b} = F_{2^lcm}^{gcd}・Jordan-Hölder・μ_{2^a} = {1}）。
- K3240 open(a)を解決。rad(g_T) = rad(g_char)によりK3240 T5は
  「g_char | g_T」から「g_char = sqfree(g_T)」へ強化。
- push直前の並走コミット27316c24（n11長期レーン・別ファイル）と衝突なし。
