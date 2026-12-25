# agrid-hola-1930z-20261225: A-INTERSECT — (S_m×S_n)∩A_{mn} と Hol(C_N)∩A_N の full N-cycle 類構造

session: 2026-12-25 1930z fastlane（K3277 として出版）

## 目的

K3261 open「COR-ALTN-LB の等号特徴づけ（grid 群の A_N 内埋め込みとの接続）」
と K3262 open「1+p^jZ ⊆ E_{p^k} の軌道論的意味（Hol ∩ A の多軌道構造）」を
一挙に解決する定理パッケージ A-INTERSECT の検証キット。

主張（すべて全称・紙証明は K 項目本文）:

1. **LEM-FIBER**: N 奇・c full N-cycle・⟨c⟩ ⊆ A_N のとき μ: N_Γ(⟨c⟩) → U(N)
   のファイバー上で符号は一定（ker μ = ⟨c⟩ ≤ A_N）。im μ_{Γ∩A} = im μ_Γ ∩ E_N。
2. **THM-GRID-A**: m,n 奇・互いに素・G = (S_m×S_n)∩A_{mn} は
   #full = (m−1)!(n−1)!・**ratio ちょうど 2・類数ちょうど 2**（各類サイズ |G|/N）・
   軌道数 1+[N 平方]・im μ_G = E_{mn}・c^a ~ c ⟺ a ∈ E_{mn}。
   m=1 で K3260 COR-ALTN / K3261 COR-ALTN-UNIV を回収。
3. **COR-GRID-A-D**: d 次元 (n_1,...,n_d) 奇・互いに素でも同一結論
   （#full = Π(n_i−1)!・ratio 2・類数 2・軌道 1+[N 平方]・im μ = E_N）。
4. **THM-HOL-A**: N 奇・G' = Hol(C_N)∩A_N は
   R(G') = R(Hol)（full-cycle 乗数は常に E_N 内）・
   ratio(G') = ratio(Hol)·(1+[N 非平方])・
   per-orbit 分裂規則（分裂 ⟺ N 非平方 ∧ im μ_O ⊆ E_N ⟺ 全 translation 型
   素冪成分 q^k の k 偶）・im μ_{G'} = im μ_O ∩ E_N。

## 構成

- `scripts/verify_agrid.py` — 単一ファイル検証器（stdlib のみ・決定的・約 9 秒）
- `outputs/verify_agrid.json` — 機械可読結果（meta.elapsed_sec 以外決定的）
- `outputs/verify_agrid.log` — 全行ログ
- `MANIFEST-sha256` — 上記 3 ファイルの SHA-256

## checks（5 個・ALL PASS）

1. **grid_a_small** — (1,3),(1,5),(1,7),(1,9),(3,5),(3,7) の Γ = S_m×S_n
   全列挙: #full・|G|・類数 2・類サイズ |G|/N・軌道数 1+[N 平方]・
   im μ = E_N・Σφ/|im μ| = 類数・ratio 2。(1,9) は K3260 出版値
   （2 軌道 × 3360・|N_{A_9}(⟨c⟩)| = 54・#full 40320）と完全一致。
2. **grid_a_structural** — 正規化群ルート（任意 d）: (3,5),(3,7),(5,7),(5,9),
   (7,9),(3,25),(9,25),(1,9),(1,15),(1,21),(3,5,7),(1,3,25):
   |N_Γ(⟨c⟩)| = N·φ(N)・μ(x_a) = a・ファイバー符号一定・
   sgn(x_a) = Lerch(a,N)・im μ_Γ = U(N)・im μ_G = E_N・
   N_Γ(⟨c⟩) ⊆ A ⟺ N 平方（(9,25): 27000 元全偶を実測）・ratio 2・類数 2。
   (9,25) の重い全要素 μ 検証は N ≤ 120 は全要素・超は正規元 + 97 每
   標本（直接符号検証つき）。
3. **hol_a_census** — 奇 N 3..81 全 40 値の完全センサス: full cycle 全偶・
   R(G') = R(Hol)・per-orbit 分裂規則（im μ_O ⊆ E_N 予言 = 成分タイプ予言 =
   実測分裂）・im μ_{G'} = im μ_O ∩ E_N・ratio(G') = ratio(Hol)·(1+[非平方])・
   類数 = ratio・THM-COUNT 軌道レベル整合。
   目玉: N=27（軌道 {1,2,6} → {1,1,1,3,3}・ratio 9 → 18・類数 18）・
   N=45（{1,2} → {1,2}・5-translation 成分 k=1 が分裂妨害）・
   N=63/75（混合成分）・N=81（4 軌道・ratio 27・平方で不変）。
4. **lerch_cross** — K3261 THM-LERCH の直接サイクル分解 vs 閉形式
   （触れた全 N・1572 組）+ grid 符号公式 sgn((σ_i)) = Π sgn(σ_i)^{N/n_i}
   （10 ペア・433,578 組）。
5. **regressions** — K3260 A_9・K3262 Hol(C_9)/(C_25)/(C_27) 軌道データ・
   Hol(C_27)∩A per-orbit（translation 軌道は分裂せず j=1,2 軌道は分裂）・
   COR-ALTN m=1（A_3/A_5/A_7 類数 2）。

## 決定性

別 cwd 再実行で log は byte-identical・JSON は meta.elapsed_sec 以外
byte-identical（2026-12-25 1930z に 2 回実行で確認済み）。

## エピステミック状態

定理本体（LEM-FIBER・THM-GRID-A・COR-GRID-A-D・THM-HOL-A）は紙の全称証明
（K3260 THM-COUNT/COR-POW・K3261 THM-LERCH/COR-E/LEM-CRT-SIGN・
K3262 COR-PK/COR-CRT・K3253 GRID-CYC を引用）。機械検証は有限アンカー
（全列挙は (3,7) まで・正規化群ルートは (9,25)/(3,5,7) まで・
Hol センサスは N ≤ 81）。計算結果を全称定理として過大主張しない。
11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費・check.py/build.py は
repo checkout なし運用の慣例開示。
