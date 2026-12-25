---
id: K3238
title: "grid積和写像μの非互いに素全般化（任意gcd・任意パリティ・k≥2・proved）: G = ideal(gcd(g_r h_r)) = ideal((x^N+1)/L)・dim G = deg L（L = lcm(cof_r)）・dim K = Σdim C_r − deg L = Σ_φ deg(φ)(Σ_r v_{φ,r} − max_r v_{φ,r})（v_{φ,r} = val_φ(cof_r)）。k=2ではKはF_2[x]-加群として巡回: K ≅ F_2[x]/(A*)（A* = gcd(cof_1,cof_2)）でτ = id on K ⟺ A* | (x+1)（K3237の崩壊の正確な境界・互いに素は十分で非必要・E_3×E_3はdim 2でτは3-cycle）・ord(τ|_K) | gcd(n_1,n_2)。同一因子k≥3ではK ≅ (F_2[x]/(cof))^{k−1}。K3237がopenとして記録したgcd≠1カーネル構造・E_3×E_3・φ≠x+1カップリング・像イデアル鎖の非互いに素一般化を解決。13967組ALL PASS・決定的"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, kernel, image, non-coprime, gcd, lcm, ideal-chain, localization, module-structure, cyclic-module, annihilator, tau-action, collapse-boundary, all-ones-word, any-parity, k-factor, e3-times-e3, identical-factors
aliases: [non-coprime grid-sum kernel, universal lcm dimension formula, kernel cyclic module classification, collapse boundary A-star divides x-plus-one, image ideal chain generalization]
relations:
  - type: resolves-open
    target: K3237
    note: "K3237のopen_questions『gcd≠1でのカーネル構造（f_φ|n_rが複数rに起こる場合のφ≠x+1カップリング・E_3×E_3が最初の対象・星分解のmin(ρ_r,ρ_s)≥2ケースが現れるか）・μの像イデアル鎖の非互いに素一般化』を解決。E_3×E_3: dim K = 2・K ≅ F_2[x]/(x²+x+1)・τは非零元3つを3-cycleで巡回（崩壊τ=idは失敗）。min v ≥ 2のペアカーネルはgcd>1で現れる（(4,4) g=1: A*=(x+1)^4の単一ジョルダン塊・(6,6) g=1: 両φ成分でmin v=2）。像イデアル鎖は各φごとに1本の鎖 ideal(φ^{m−v_{φ,r}}) で和は最大項、カーネルはφごとに『和から最大を引く』のdeg(φ)重み版"
  - type: extends
    target: K3232
    note: "K3232/K3237の次元式 dim K = Σρ−maxρ は非互いに素ではφ≠x+1成分もカップリングするため不成立。正確な一般式は dim K = Σ_φ deg(φ)(Σ_r v_{φ,r}−max_r v_{φ,r})（v_{φ,r} = val_φ((x^{n_r}+1)/g_r)）で、互いに素ではx+1のみが複数因子に寄与しv_{x+1,r} = ρ_rとして旧式に帰着"
  - type: extends
    target: K3231
    note: "k=2の dim K = κ1κ2 は非互いに素では dim K = deg gcd(cof_1,cof_2) に置き換わる。κ1κ2 = val_{x+1}(gcd(cof)) は互いに素奇数の特殊ケース"
  - type: extends
    target: K3230
    note: "生成多項式閉形式 gcd(g_1h_1,…,g_kh_k, x^N+1) はCRT relabel不使用のイデアル恒等式として mutual coprimality なしで成立（Theorem 1）。ただしgcd>1ではim μは軸和grid符号のrelabelではない（E_3×E_3: 軸和dim 8 vs im μ dim 2）"
  - type: related
    target: K3234
    note: "K3234/K3235のgrid(m,n) cyclicity境界（軸和grid符号・τが単一N-cycleか）とは別対象。本項はμの多項式定式化内の構造で、軸和符号のcyclicity/Autには影響しない"
artifacts:
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/scripts/grid_gcd_kernel_verify.py
    role: verifier
    note: "13967組（k=2: 60ペア×全約数対8281・k≥3: 26タプル5686・N≤256・k≤4）でX1-X9/R1-R3/T5a-c ALL PASS・stdlibのみ・決定的（再実行でJSON byte-identical）・57秒・exit 0。カーネル基底は線形代数とは独立に多項式余剰で再検証（X4）"
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/outputs/grid_gcd_kernel_verify.json
    role: data
    note: "タプル別集計（combos・dimK min/max・τ=id計数・A*次数最大値・ann(K)次数・τ位数）・showcase 8件（E_3×E_3・(3,6)崩壊例・(4,4) Jordan塊・K3230反例回帰ほか）・決定的"
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/README.md
    role: proof
    note: "Theorem 1-3 + Proposition 4-5の完全証明（成分埋め込み・φ局所化・成分像イデアル・鎖和としての像・k=2グラフパラメトライズとunit補正・同一因子の分裂和・互いに素回帰と崩壊境界の鋭化）・E_3×E_3明示・not-claimed（軸和relabel不存在・k≥3 unit依存・有限census）・実装lesson 4件"
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/outputs/grid_gcd_kernel_verify.log
    role: data
    note: "クリーン実行のstdout（combos=13967 fail=0・RESULT: ALL PASS・exit 0）"
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "証明: kit README Theorem 1-3 + Proposition 4-5（初等・イデアル算術のみ・CRT局所化とグラフパラメトライズ）。機械検証: 13967/13967 ALL PASS・決定的・3独立ルート（rank-nullity・∏−lcm・φ付値）で次元照合・kernel basisは多項式余剰で独立検証。回帰: K3231 κ式・K3232/K3237 Σρ−maxρ・K3230反例ケース dim 2・K3237 all-ones崩壊（互いに素1668組でR3全要素形状一致）。新事実: gcd>1でもτ=id on Kとなる組がcensus 496+件（A* | x+1が正確な境界）・min v≥2のペアカーネル存在"
open_questions: "k≥3の非同一因子でのモジュール不変因子計算（per-φでunit h'_r依存の重み付き和のkernel・censusはann(K)とτ位数のみ記録）・gcd>1でのテンソル積側との対応（テンソル積は単射でカーネル自明のままか）・A* | x+1崩壊境界のk≥3版の正確な特徴づけ・q点版・固定幅への構造補題応用"
date: 2026-12-25
---

# grid積和写像μの非互いに素全般化

## 主張 (proved・全称)

n_1,…,n_k ≥ 2（**互いに素性は仮定しない**）・k ≥ 2・N = ∏n_r・
C_r = cyclic_{n_r}(g_r)（g_r | x^{n_r}+1）・h_r = (x^N+1)/(x^{n_r}+1)・
cof_r = (x^{n_r}+1)/g_r・L = lcm(cof_1,…,cof_k) とする。
和写像 μ: C_1×…×C_k → F_2[x]/(x^N+1), (a_r) ↦ Σ_r a_r h_r について:

1. **像**: G = im μ = ideal(gcd(g_1h_1,…,g_kh_k, x^N+1)) = ideal((x^N+1)/L)。
   **dim G = deg L**。
2. **カーネル次元**（3形式）:
   dim K = Σ_r dim C_r − deg L = deg(∏_r cof_r) − deg L
   = Σ_φ deg(φ)·(Σ_r v_{φ,r} − max_r v_{φ,r})（v_{φ,r} = val_φ(cof_r)）。
3. **k=2のモジュール構造**: A\* := gcd(cof_1, cof_2) として
   **K ≅ F_2[x]/(A\*)**（F_2[x]-加群・τ = x・巡回・annihilator (A\*)）。
   - dim K = deg A\*
   - τ|_K = id ⟺ A\* | (x+1)
   - ord(τ|_K) = min{s ≥ 1 : A\* | x^s+1} は gcd(n_1,n_2) の約数
   - K = 0 ⟺ A\* = 1
4. **同一因子 (n_r,g_r) 全等・k≥3**: K ≅ (F_2[x]/(cof))^{k−1}
   （ann(K) = (cof)・dim K = (k−1)·deg cof・ord(τ|_K) = ord(x mod cof)）。

## K3237との関係（openの解決）

- **E_3×E_3（指定された最初の対象）**: cof = x²+x+1・A\* = x²+x+1・
  dim K = 2・K ≅ F_2[x]/(x²+x+1)・τは非零3元を3-cycleで巡回。
  K3237の崩壊（τ = id・all-ones選択）は失敗する。
- **φ≠x+1カップリング**: 互いに素ではφ≠x+1は高々1因子に寄与したが、
  gcd>1では複数因子が同じφ-鎖に入り、鎖の和としての像
  ideal(φ^{m−max v})・カーネルの「和から最大を引く」が各φでdeg(φ)重みで
  起こる。これが像イデアル鎖の非互いに素一般化。
- **min ρ ≥ 2**: 互いに素では排除されていたがgcd>1で現れる
  （(4,4) g=1: K ≅ F_2[x]/((x+1)^4)・単一ジョルダン塊・τ位数4）。
- **崩壊境界の鋭化**: τ = id on K（k=2）⟺ A\* | x+1。互いに素は十分条件
  にすぎない（(3,6), g=(x²+x+1, (x⁶+1)/(x+1)): A\* = x+1でK = {0,(1_3,1_6)}・
  τ = id・gcd(3,6)=3。census 496件のgcd>1崩壊例）。

## 証明の骨格（完全版は kit README）

1. 成分埋め込み ι_r(a) = a h_r は単射で像は ideal(g_r h_r)（F_2[x]が整域）。
2. 和のイデアル = gcd のイデアル（PIR）→ Theorem 1。val_φ(g_r h_r) = m_φ − v_{φ,r}。
3. φ局所化（CRT）: K = ⊕_φ K^φ・成分像は ideal(φ^{m−v_{φ,r}})（鎖）・
   和の像は ideal(φ^{m−max v}) → rank-nullity で Theorem 2。
4. k=2: ν^φ(c_1,c_2) ≡ 0 ⟺ c_1φ^δh'_1 + c_2h'_2 ≡ 0 (mod φ^{μ_2}) で
   K^φは「掛け算by φ^δ·unit のグラフ」→ valid c_1 は ideal(φ^{e\*}) で
   μ_1 − e\* = min(v_1,v_2) = val_φ(A\*) → K ≅ ⊕_φ F_2[x]/(φ^{val_φ(A\*)})
   = F_2[x]/(A\*)（すべてx-同変）。
5. 同一因子: Σa_r ≡ 0 (mod x^n+1) ⟺ cof | Σu_r（u ↦ guの加群同型）で
   分裂和のkernel ≅ (F_2[x]/(cof))^{k−1}。

## 検証 (computed・有限)

13967組（k=2: 8281・k≥3: 5686・N ≤ 256・k ≤ 4・全約数対）で
X1-X9（次元3形式・生成元恒等式・kernel basis多項式独立検証・像所属・
cyclicity・annihilator一致・τ位数・τ=id境界の双方向）・
R1-R3（K3231/K3232/K3237回帰・all-ones形状全要素一致）・
T5a-c（同一因子）ALL PASS。決定的（再実行でJSON byte-identical）・57秒。

## エピステミック状態

主張1-4は全称証明（kit README・初等）。13967組は有限サポート。
gcd>1ではim μは軸和grid符号のCRT relabelではない（relabelが存在しない）。
k≥3の非同一因子のモジュール型はunit依存でopen（censusはann(K)・τ位数を記録）。
11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施
（repo checkoutなし・慣例開示）。K番号は仮番号扱い（AGENTS.md規約）。
