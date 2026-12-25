---
id: K3264-evhol
kind: theorem-package
status: proved
topics: permutation-group, holomorph, alternating-group, conjugacy-class, full-cycle, orbit-structure, multiplier-image, sign-character, squarefree-kernel
aliases: [EVHOL, THM-EVHOL even holomorph orbit structure, Hol(C_N) cap A_N, R(G) = R(Hol) for N odd, #full(G) = #full(Hol) for N odd, sf-covered orbit splitting rule, #orbits(G) = prod k_p + prod_sf (k_p-1) prod_nonsf k_p, ratio(G) = 2 ratio(Hol) for N odd nonsquare, im mu^G = im mu^Hol cap E_N, #orbits 2k-1 for Hol(C_{p^k}) cap A_{p^k} k odd, N=675 composite split 10 orbits]
relations:
  - type: depends_on
    target: K3260
    note: "THM-COUNT・LEM-MU（mu は共役指数 ghg^{-1} = h^v の v）・R の定義を継承する。"
  - type: depends_on
    target: K3261
    note: "E_N の完全決定（COR-E・THM-LERCH）を全域で使用する。G = Hol ∩ A_N = {m_{u,b} : u ∈ E_N}（N 奇）。"
  - type: depends_on
    target: K3262
    note: "Hol(C_N) の軌道タイプ (j_p) と類空間 X = prod_{j_p>=1} U(p^{j_p})・部分群分類を継承する。"
  - type: extends
    target: K3262
    note: "K3262 open「1+p^jZ ⊆ E_{p^k} の軌道論的な意味（Hol ∩ A の多軌道構造）は未整理」を解決する。包含は sf-被覆タイプの軌道がちょうど 2 分裂することの表現である。"
  - type: related
    target: K3277
    note: "[2026-12-25 2030z 補記] K3277 THM-HOL-A（1930z・19:25Z 出版）は本項目の THM-EVHOL 2-4 の独立再導出だった（当時互いを参照せず）。分裂規則の表現は異なるが同値（sf-被覆 ⟺ 全 translation 型素冪成分の指数偶）で、数値は完全一致（N=27 の {1,1,1,3,3}・ratio 18 等・K3277 hol_a_census は奇 N 3..81 の 40 値）。相互証拠として位置づける。"
  - type: related
    target: K3278
    note: "open「leak 家族 Aut(E_m×E_n) ∩ A への本枠組みの適用」を (m,n)=(4,·) 族について解決: LEM-HN-SIGN で H_n の符号 = sign(A)^n・奇 n で H_n∩A は指数 2・偶 n で G_n ≤ A_{4n}・R は 4n 偶で常に ∅。一般 (m,n) は open 継続。"
artifacts:
  - research/experiments/evhol-1315z-20261225/README.md
  - research/experiments/evhol-1315z-20261225/scripts/evhol_verify.py
  - research/experiments/evhol-1315z-20261225/outputs/evhol_verify.json
  - research/experiments/evhol-1315z-20261225/outputs/evhol_verify.log
open_questions: "一般の G ≤ A_N（Hol∩A 以外）での im mu^G と E_N の関係: im mu^G ≤ E_N は K3261 COR-ALTN-LB の証明そのものであるが、等号に近い群の特徴づけは未整理。[2026-12-25 2030z 更新: leak 家族への適用は K3278 が (4,·) 族で解決（H_n∩A 指数 2・G_n ≤ A_{4n}・R=∅）。一般 (m,n) の Aut ∩ A（正方の転置符号を含む）は open 継続。] d 次元版（Z/dZ 上のアフィン群の偶成分）への拡張。"
date: 2026-12-25
session: 2026-12-25 1315z fastlane
---

# K3264: 偶ホロモーフ Hol(C_N) ∩ A_N の軌道構造の完全決定（K3262 open #3 の解決）

## 主張（proved・全称）

G := Hol(C_N) ∩ A_N（N 点上の置換群）・R(G) = {⟨h⟩ ≤ G : h は full N-cycle}（K3260）とする。

### THM-EVHOL

1. **N 偶**: full N-cycle はすべて奇置換（sgn = (−1)^{N−1}）なので **R(G) = ∅**。
2. **N 奇**: full N-cycle はすべて偶置換なので **R(G) = R(Hol(C_N))・#full(G) = #full(Hol(C_N)) = ∏_p (p−1)p^{2k_p−2}**。また N 奇では並進 t_b はすべて偶（sgn(t_b) = (−1)^{N−gcd(b,N)} = +1）なので
   **G = {m_{u,b} : u ∈ E_N, b ∈ Z/N}・|G| = N·|E_N|**（E_N は K3261 の符号核）。
3. **N 奇平方**: E_N = U(N)（K3261 COR-E）なので G = Hol であり、軌道構造は K3262 の通り。
4. **N 奇非平方**: K3262 のタイプ (j_p)（ord_U(a) = ∏ p^{j_p}）の Hol-軌道 O に対し:
   - **分裂規則**: O の G-軌道への分裂数 = [類空間 X : proj(E_N)]。ここで X = ∏_{p: j_p ≥ 1} U(p^{j_p})（K3262 の類空間）で、G の作用は m_{u,b} 共役による c-類の u-倍（b(1−a) ≡ 0 mod p^{j_p} により b は類に効かない）。proj(E_N) = X 例外なく、**sf(N) ⊆ {p : j_p ≥ 1}（sf-被覆）のときちょうど指数 2**（sf 成分の Jacobi 符号制約）。すなわち **sf-被覆軌道はちょうど 2 つに分裂し、それ以外は 1 つのまま**。
   - **乗数像**: **im μ^G_O = im μ^{Hol}_O ∩ E_N**（普遍）。μ は K3260 LEM-MU の共役指数。sf-被覆のとき im μ^{Hol}_O ⊆ E_N（1+p^{j}Z ⊆ E・非 sf 成分は偶指数）で等号、非被覆のとき指数 2。証明: g = m_{u,b} ∈ N_{Hol}(⟨m_{a,c}⟩) の μ(g) は j_p = 0 成分で u と一致し、j_p ≥ 1 成分で 1+p^{j_p}Z に属し、sgn(μ(g)) = sgn(u)（両者の sf 符号寄与が一致するため）。
   - **閉形式**:
     **#orbits(G) = ∏_p k_p + ∏_{p ∈ sf(N)} (k_p − 1) · ∏_{p ∉ sf(N)} k_p**
     **ratio(G) = #classes = 2 · ∏_p p^{k_p − 1} = 2·ratio(Hol)**
   - THM-COUNT 整合: 各 Hol-軌道の寄与 φ(N)/|im μ| は分裂（被覆: 2 軌道 × 同一 im μ）または指数 2（非被覆: im μ 半減）でちょうど倍化し、Σ^G = 2·Σ^{Hol}。これは #full(G) = #full(Hol)・|G| = |Hol|/2 と整合する。
5. **N = p^k（k 奇）**: #orbits(G) = **2k − 1**。軌道 0 = {⟨t⟩} は単一（im μ^G = E_{p^k}・指数 2）で、j ≥ 1 の k−1 個の Hol-軌道はそれぞれ 2 つに分裂（サイズ (p−1)p^{j−1}/2 ずつ・im μ^G = im μ^{Hol} = 1+p^jZ）。K3262 open #3 の「1+p^jZ ⊆ E_{p^k} の軌道論的な意味」の答え: **この包含は sf-被覆軌道の 2 分裂として現れる**。

### 証明の骨子（紙・初等）

- (1)(2): N-cycle の符号 (−1)^{N−1}・K3261 THM-LERCH（sgn(m_{u,b}) = sgn_N(u)·sgn(t_b)）。
- (4) 分裂規則: 共役 m_{u,b} m_{a,c} m_{u,b}^{-1} = m_{a, uc + b(1−a)} で c-類は u 倍される（(1−a) ≡ 0 mod p^{j_p}）。類空間 X 上の E_N 像は、sf-被覆のとき「sf 成分の Jacobi 符号積 = +1」という指数 2 の制約を受け、それ以外は他の sf-prime が符号を吸収して全射。
- (4) 乗数像: μ(g) の成分ごとの値と sgn(μ(g)) = sgn(u) の確認（j ≥ 1 成分は u・μ ともに ≡ 1 mod p で符号 +1 を寄与）。

## 検証（computed・有限アンカー）

`scripts/evhol_verify.py`（stdlib のみ・決定的・約 2.6 秒）が **5 checks ALL PASS**:

1. **census_evenhol**: N = 奇 3..49 ∪ {63, 75, 81, 125}（28 N 値）。R 集合の一致（G と Hol）・#full 一致と閉形式・THM-COUNT（G と Hol の両方）・軌道数閉形式・ratio 倍化・Hol-軌道ごとの分裂数（sf-被罩規則）・G-軌道ごとの im μ^G = im μ^{Hol} ∩ E_N と指数 2 の簿記。
2. **pk_anchors**: N = 27（5 軌道・サイズ [1,1,1,3,3]・ratio 18 = 2·9）・N = 125（5 軌道・[1,2,2,10,10]・ratio 50 = 2·25）・N = 81（平方: G = Hol・同一構造）。
3. **composite_split**: N = 675 = 27·25（sf-被覆軌道が存在する最小の合成数）。類空間ルート（K3262 COR-PK の類空間と E_675 の像の指数）で全 6 タイプを検証し、#orbits(G) = 6 + 4 = 10 を確認（j_3 ≥ 1 の 4 タイプが 2 分裂・j_3 = 0 の 2 タイプは単一）。全部分群列挙ではないことを開示（類空間と部分群の対応は K3262 で機械検証済み）。
4. **even_n**: N = 2..20 偶で R(G) = ∅。
5. **k326x_regression**: E_9/E_15/E_25/E_27（K3261）・Hol(C_9)/Hol(C_25)/Hol(C_27) の軌道数・ratio・im μ（K3260/K3262 出版値と完全一致・Hol(C_27) im μ 位数 {18,3,9}・Hol(C_9) im μ 集合 {1,4,7} と U(9)）。

決定性: 別 cwd 再実行で log・JSON ともに byte-identical（elapsed は出力に含めない設計）。

## エピステミック状態

- THM-EVHOL は**全称証明**（紙・初等）。機械は N ≤ 125 の完全センサス + N = 675 の類空間ルートという有限アンカー。
- セッション内で検証器の μ の誤実装（アフィン乗数を収集してしまい、K3262 出版値 Hol(C_27) im μ 位数 {18,3,9} と矛盾する [9,9,18] を出力）を発見・修正した。手計算（h = m_{10,1} on Z/27 で m_{4,0} h m_{4,0}^{-1} = m_{10,4} = h⁴ ゆえ μ(m_{4,0}) = 4 はアフィン乗数と一致するが、μ(t_b) ∈ {1,10,19} は一致しない）で K3260 の定義（共役指数）が正と確認し、検証器を修正後に ALL PASS。**出版値との回帰比較が新実装のバグを捉えた事例**。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。

## リナンバーの記録

本項目は当初 K3263 として出版された（出版コミット 21715c73・fetch-back 7/7 byte-exact）。並走 1300z セッションが emxen-cycobs を K3263 としてリナンバー出版（13:45:31Z・07260d60）していたため K 番号が二重採番され、本項目を K3264 にリナンバーした（内容は同一・参照のみ更新）。K3264 は search_commits で空き確認済み。
