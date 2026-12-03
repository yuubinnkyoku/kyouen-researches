---
id: K1559
title: "N_T1(6,q) の独立閉形式（twisted Burnside・補題TB・PGL(2,q) 類解析・定理B/C）と K1557 最終恒等式の全称化・素数では (p³−24p²+201p−2c)/720 の準多項式（c は 8 値・c12 は 4 値）"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, k6-subsets, finite-geometry, quasi-polynomial]
aliases: [w86, t1-closed-form, twisted-burnside, renumbered-from-K1558]
relations:
  - type: extends
    target: K1557
    note: "K1557 が残した未解決問題『N_T1 の独立閉形式』（残差定義のみで型和 = Burnside 差の最終恒等式が機械照合にとどまる）を解決。twisted Burnside の単一和閉形式 G_split = Σ_ε/(q³−q) を新規導出し、N_T1 = G_split − Σ_{X≠T1,split}N_X が残差を経由しない第 2 経路の全称閉形式であることを証明。これにより K1557 定理T の最終恒等式が全称定理に格上げされ、N_T1 ≥ 0 も全称化（9700 体機械照合は実装検証の位置づけに）。"
  - type: related
    target: K1558
    note: "同日並走レーン w85 による同じ定理の独立導出（E0: subset-partition 恒等式）。両レーンが互いを知らないまま同じ K1558 番号を取得したため番号重複が発生（w85 は d7f174ba が先に push、本項は d3ddc8a0）。AGENTS.md 規約（main に先に存在する番号は変更しない）により本項が K1558 から K1559 に再採番された（w87 で実施・旧 K1558-t1-closed-form.md は削除済み）。N_T1 閉形式が twisted Burnside と E0 の2経路で独立に導出されたことは相互補強。"
  - type: related
    target: K1541
    note: "NPGLbig（Burnside 級数）の再実装を『もう一方の系統』として使用。補題TB の H = PSL 適用で N^PSL − N^PGL = Σ_ε/|PGL| が全称的に従い、K1541/K1542 差と twisted 単一和の恒等的一致が全称証明になった（それ以前は 9700 体機械照合）。"
  - type: related
    target: K1542
    note: "NPSLbig の再実装を使用。G_split twist == burn == type の三方一致を 9700 体で assert。"
  - type: related
    target: K1553
    note: "nExact_c（S3 類別軌道数の全称閉形式）を splitSum の構成要素として引用（定理C の証明は X≠T1 の閉形式の全称性に依存）。"
  - type: related
    target: K1543
    note: "定理1（PGL 軌道は Stab ⊆ PSL のとき 2 分裂）が分裂軌道数 = Σ_X [split_X]N_X^true の数え上げの根拠。"
  - type: extended_by
    target: K1561
    note: "系D の崩壊形（3 次部分の類間共通性・c12 の 4 値の初等的導出）が K1561 で記号導出により全称確定（c12 = 312+45χ₄+20χ₃ の初等閉形式・1 次係数まで類間普遍・周期 60・多項式は 8 種）。本項の限界欄の残課題は解決済みに更新。"
artifacts:
  - path: research/experiments/w86-t1-closed-form-20261203/proof.md
    role: proof
    note: "§1 補題TB（3 行証明）・§2 PGL(2,q) 類目録（サイズは d=2 で torus 正規化群の q(q±1)/2・d≥3 で φ(d)/2 類 × q(q±1)、ε_split(d) ⟺ d|(q−1)/2・ε_ns(d) ⟺ d|(q+1)/2・parabolic ε=+1、Fix_6 は分割 2+2+2/1+1+2+2/3+3/1+1+4/1+5/6 で d∈{2,3,4,5,6} と char3/5 parabolic のみ）・§3 Σ_ε 閉形式と定理B・§4 定理C（N_T1 独立閉形式・最終恒等式の全称化・非負性の全称化）・§5 系D（準多項式と崩壊形）・§6 検証 4 系統・§7 w85 重複中止の記録・§8 限界。"
  - path: research/experiments/w86-t1-closed-form-20261203/README.md
    role: summary
    note: "実行記録（sweep/direct/census/expand）・19 体の直接全数検証表・実装の系統分離（gsplitSigma が新規・w84.js は verbatim 転写）・w85 中止経緯。"
  - path: research/experiments/w86-t1-closed-form-20261203/w86.js
    role: verifier
    note: "4 モード。sweep: 9700 体で twist==burn==type 三方・N_T1 残差==split 二路・整数性・非負性・可除性。direct: 全群要素掃引 Σ_g ε(g)Fix_6(g)（要素数 q³−q assert・特異代表元除外）+ C(q+1,6) 全 subset BFS + 逐軌道 stab 全走査（T1 = stab 自明）+ PSL-BFS 直接分裂。census: w84 README 19 体表を正本埋め込み全照合。expand: 32 剰余類の 3 次補間（4 点 fit + 2 点検証）+ 崩壊形の 17981 素数全検証。fix6FromCycles は一般形（C(c1,2)c4・c1c5・C(c1,6)）。"
  - path: research/experiments/w86-t1-closed-form-20261203/outputs/w86_sweep.txt
    role: data
    note: "全素数冪 q ≤ 100000（9700 体・奇数 9684）PASS ログ（554ms）。"
  - path: research/experiments/w86-t1-closed-form-20261203/outputs/w86_direct.txt
    role: data
    note: "19 体（q = 5..47、w84 census と同範囲）の全数検証ログ。Σ_g εFix_6 の掃引総和が gsplitSigma と厳密一致、T1・分裂軌道数の直接計数が閉形式と全一致。"
  - path: research/experiments/w86-t1-closed-form-20261203/outputs/w86_census.txt
    role: data
    note: "出版 19 体表との全照合ログ。"
  - path: research/experiments/w86-t1-closed-form-20261203/outputs/w86_expand.txt
    role: data
    note: "32 類の 3 次補間表（類ごと 6 素数）と崩壊形 N_T1(p) = (p³−24p²+201p−2c)/720、c = c12(p mod 12)+72[5|p−1]、c12 = {1:377, 5:337, 7:287, 11:247} の 17981 素数検証。"
  - path: research/log/2026-12-03-w86-t1-closed-form.md
    role: log
scope: "全素数冪 q。PGL(2,q) の P¹(F_q) 6 点部分集合軌道のうち安定化群が自明（T1 型）の軌道数 N_T1(6,q) の独立閉形式と、K1557 最終恒等式の全称化。sweep は q ≤ 100000 の全素数冪 9700 体、direct は q ≤ 47 の 19 体全数、expand は素数 p < 200000"
evidence: "全称証明（補題TB: 指数 2 部分群の twisted Burnside・定理B: PGL(2,q) の類目録と ε/Fix_6 の全称解析による Σ_ε 単一和閉形式・定理C: 型目録 + 分裂則 + X≠T1 閉形式（K1557/K1553）と組み合わせて N_T1 = G_split − splitSum が T1 軌道数である全称証明、最終恒等式（型和 = Burnside 差）と N_T1 ≥ 0 が全称的に従う）+ 系D（p ≥ 7 で N_T1(p) が p mod 120 の 32 類上の 3 次準多項式であることは全称、係数は類ごと 4 点有理補間 + 2 点独立検証、崩壊形は 17981 素数で検証）+ 機械検証 4 系統（sweep 9700 体: twist==burn==type 三方一致・N_T1 残差==split 二路一致・整数性・非負性、direct 19 体: 類解析非依存の全要素掃引 Σ_g εFix_6 が gsplitSigma と厳密一致 + 全 subset BFS + 逐軌道 stab + PSL-BFS、census: w84 出版 19 体表全照合、expand: 32 類補間 + 崩壊形全素数検証）。機械検証は実装検証であり主張の根拠は証明（proof.md §1–§5）"
---

# N_T1 の独立閉形式（twisted Burnside）と最終恒等式の全称化

## 命題

q を素数冪、Γ = PGL(2,q)、Γ⁺ = PSL(2,q)、X = P¹(F_q)。

1. **補題 TB（twisted Burnside、全称）**: G が有限集合 Y に作用し
   H ⊴ G が指数 2、ε を G/H の指標とするとき、H に 2 分裂する
   G-軌道数は G_split = (1/|G|)Σ_{g∈G} ε(g)|Y^g|。
   （N^H − N^G = (1/|G|)(Σ_H Fix − Σ_{G∖H} Fix)。）
2. **定理 B（Σ_ε 閉形式、全称・新規導出）**: q 奇数のとき
   PGL(2,q) の類解析（parabolic: 個数 q²−1・ε = +1・
   Fix = [char3]C(q/3,2)+[char5]q/5、split 位数 d: ε = +1 ⟺
   d|(q−1)/2・類サイズ d=2 で q(q+1)/2・d≥3 で φ(d)/2 類 × q(q+1)、
   nonsplit 位数 d: ε = +1 ⟺ d|(q+1)/2・類サイズ d=2 で q(q−1)/2・
   d≥3 で φ(d)/2 類 × q(q−1)、Fix_6 > 0 は d ∈ {2,3,4,5,6} のみで
   分割 2+2+2/1+1+2+2/3+3/1+1+4/1+5/6 に対応）により
   Σ_ε(6,q) = C(q+1,6) + (q²−1)([char3]C(q/3,2)+[char5]q/5)
   + q(q+1)/2·(−1)^m(C(m,3)+C(m,2))   (m=(q−1)/2)
   + [3|q−1]q(q+1)C((q−1)/3,2) + [4|q−1]q(q+1)(−1)^((q−1)/4)(q−1)/4
   + [5|q−1]·2q(q+1)·2(q−1)/5 + [6|q−1]q(q+1)(−1)^((q−1)/6)(q−1)/6
   + q(q−1)/2·(−1)^m'·C(m',3)   (m'=(q+1)/2)
   + [3|q+1]q(q−1)C((q+1)/3,2) + [6|q+1]q(q−1)(−1)^((q+1)/6)(q+1)/6
   であり、**G_split(6,q) = Σ_ε/(q³−q)**（q 偶数は 0）。
   PSL の類構造を使わない独立導出（K1541/K1542 とは別系統）。
3. **定理 C（N_T1 独立閉形式、全称・主結果）**:
   **N_T1 = G_split − Σ_{X≠T1,split}N_X**
   （splitSum = N_C5 + [q≡1(4)](N_C2s+N_V4A) + [q≡3(4)]N_C2n
   + Σ_c cond_c·nExact_c + [12|q−1]N_D12sp + [8|q−1]N_S4 + [f偶]N_S5）。
   K1557 の型目録・分裂則・X≠T1 閉形式（すべて全称）と組み合わせると
   これが T1 軌道数であることが全称的に従い、
   **K1557 定理T の最終恒等式（分裂則重み付け型和 = N^PSL − N^PGL）が
   全称定理に格上げ**される。N_T1 ≥ 0 も全称化
   （K1557 では残差の非負性は 9700 体機械検証のみだった）。
   残差 N^PGL − Σ_{X≠T1}N_X との一致も全称的（2 つの全称閉形式）。
4. **系 D（素数の準多項式）**: p ≥ 7 素数では N_T1(p) は
   p mod 120 の各剰余類（32 類）上で p の 3 次多項式（全称構造）。
   係数の機械決定で **32 類すべての 3 次部分が共通**という崩壊:
   **N_T1(p) = (p³ − 24p² + 201p − 2c)/720、
   c = c12(p mod 12) + 72·[5|p−1]、c12 = {1: 377, 5: 337, 7: 287,
   11: 247}**。7 ≤ p < 200000 の全 17981 素数で検証。
   72 は 5|p−1 での G_split d=5 項 (+4/5) と N_C5 (=1) の差 −1/5 の
   定数寄与 (1/5)·360、c12 の 4 値は p mod 4 / p mod 3 の
   切り替えの定数項への痕跡。
   崩壊形は K1561 で記号導出により全称確定（1 次部分まで類間普遍・
   c12 = 312+45χ₄+20χ₃ の初等閉形式・周期は 60）。

## 数値（T1、q ≤ 47）

17: 1, 19: 2, 23: 5, 25: 7, 27: 10, 29: 13, 31: 17, 32: 18,
37: 34, 41: 50, 43: 60, 47: 83（q ≤ 16 は 0）。
w84 census 19 体表と全一致（direct 全数検証でも再確認）。

## 現在の根拠と限界

- proof.md §1–§5 が全称証明（補題TB・類解析・定理C・系D の構造）。
  機械検証 4 系統は実装の正しさの確認: sweep 9700 体
  （twist==burn==type 三方・N_T1 残差==split 二路・整数性・非負性・
  可除性、554ms）、direct 19 体（類解析非依存の全要素掃引
  Σ_g ε(g)Fix_6(g) が gsplitSigma と厳密一致 + C(q+1,6) 全 subset BFS
  + 逐軌道 stab 全走査 + PSL-BFS 直接分裂、q=47 で 164 軌道）、
  census（w84 出版 19 体表の正本埋め込み全照合）、expand
  （32 類 4 点補間 + 2 点検証 + 崩壊形 17981 素数）。
- 限界: 系D の崩壊形（3 次部分の類間共通性・c12 の 4 値の初等的導出）は
  K1561 で解決済み（記号導出により全称確定・c12 = 312+45χ₄+20χ₃・周期 60）。
  direct は q ≤ 47、sweep は q ≤ 100000、expand は p < 200000。
- w85（D12ns 鏡映定数の独立検証器）は並走実行の commit `21479951`
  が同一定理を出版済みだったため重複として出版中止（log に記録）。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体がなく
  未実行（慣例的開示）。


