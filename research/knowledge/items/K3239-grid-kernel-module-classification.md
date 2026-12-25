---
id: K3239
title: "grid積和写像μカーネルの完全F_2[x]-加群分類（任意k≥2・任意gcd・任意パリティ・単位重み非依存・proved）: K ≅ ⊕_φ ⊕_{r≠r*(φ)} F_2[x]/(φ^{v_{φ,r}})（v_{φ,r} = val_φ(cof_r)・r*は任意のargmax・不変因子は多重集合{v_{φ,r}}から最大値1個を除いたもの）。系として ann(K) = ∏_φ φ^{u_φ}（u_φ = 2番目に大きいv）・ord(τ|_K) = lcm_φ ord(x mod φ^{u_φ})・K巡回 ⟺ 各φでv>0の因子が高々2個（k=2は常に巡回でK3238 T3が系として回収・同一因子k≥3は非巡回でProp 4と整合）・τ = id on K ⟺ u_{x+1} ≤ 1 かつ他φはu = 0（崩壊境界のk≥3版）。K3238がopenとした『k≥3非同一因子のモジュール不変因子（unit依存?）』を解決: 型はunitに依存しない。33405組ALL PASS・決定的"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, kernel, module-structure, invariant-factors, cyclic-module, annihilator, tau-action, non-coprime, gcd, localization, smith-normal-form, collapse-boundary, any-parity, k-factor, order-spectrum
aliases: [kernel module classification sum-minus-max, invariant factors one-max-removed, unit-independent kernel type, second-max annihilator, cyclic criterion at most two factors]
relations:
  - type: resolves-open
    target: K3238
    note: "K3238のopen_questions『k≥3の非同一因子でのモジュール不変因子計算（per-φでunit h'_r依存の重み付き和のkernel）』を解決。結論はunit依存の否定: 同型型は重みの付値v_{φ,r}のみで決まりh'_r（単位）には依存しない。K3238のTheorem 2（次元のΣ−max式）とTheorem 3（k=2巡回・A*）とProposition 4（同一因子）はすべて本分類の系として回収される。またlog候補(b)『A* | x+1崩壊境界のk≥3版』も系5として解決（τ = id ⟺ ann(K) | x+1）"
  - type: extends
    target: K3237
    note: "K3237の互いに素カーネル記述（all-ones選択・τ=id崩壊）はu_{x+1} ≤ 1・u_φ = 0 (φ≠x+1)の特殊ケースとして本分類に位置づく"
  - type: related
    target: K3232
    note: "互いに素ではφ≠x+1が高々1因子に寄与するため各φで自動的に『v>0は高々2個』となりKは常に巡回（次元式Σρ−maxρは巡回加群F_2[x]/(ann)の次元として説明される）"
artifacts:
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/scripts/grid_gcd_kernel_module_verify.py
    role: verifier
    note: "33405組（k=2: 17ペア×全約数対・k≥3: 53タプル[k=3が39・k=4が9・k=5が3・k=6が2]・N≤540・m_φ≤16）でM0-M4 ALL PASS・stdlibのみ・決定的（再実行でJSON byte-identical）・67秒・exit 0。M1はorder spectrum（dim{c∈K: φ^j c=0} = deg(φ)·Σ min(j,c_i)）から階差で不変因子を復元し予測多重集合と照合。兄弟検証器grid_gcd_kernel_verify.pyの算術を再利用"
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/outputs/grid_gcd_kernel_module_verify.json
    role: data
    note: "タプル別集計・cyclic統計（cyclic 11459・noncyclic 19374・k=2のnoncyclicは0件=T3回帰）・決定的"
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/README.md
    role: proof
    note: "0515z addendum: Lemma A（一意最大の再帰・u_1の付値≥1強制とφ割り）+ Lemma B（同順位最大の変数変換v = Σh'_i u_iで小成分が自由になる）+ Theorem 6（Wに関する帰納法で多重集合から最大1個を除く）+ 系1-5（次元・ann・τ位数・巡回判定・崩壊境界）。単位性しか使わないため型はunit非依存"
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/outputs/grid_gcd_kernel_module_verify.log
    role: data
    note: "クリーン実行のstdout（combos=33405 fail=0・RESULT: ALL PASS・exit 0）"
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/grid-gcd-non-coprime-kernel-0445z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "証明: kit README 0515z addendum（Lemma A一意最大再帰・Lemma B同順位変数変換・Theorem 6帰納法・系1-5導出。単位性のみ使用・CRT局所化とx-同変性）。機械検証: 33405/33405 ALL PASS・決定的・M1はorder spectrumの階差復元と予測の全組照合・M2/M3はann(K)・τ位数の閉形式との完全一致・M4は巡回判定（dim K = deg ann(K) ⟺ 巡回）と予測（各φでv>0が高々2個）の全一致。回帰: k=2は常に巡回（11459組中k=2のnoncyclic 0件）でK3238 T3と整合"
open_questions: "K内部の軌道構造（τの軌道長の分布・不変因子ごとの生成元の明示構成）・Lemma Bの変数変換は非正規（h'_1依存）なので同型は標準的分裂でない: τ不変補空間の存在条件・gcd>1でのテンソル積側との対応（K3238 openから継承）・q点版・固定幅への構造補題応用（11×11枝刈りへの接続）"
date: 2026-12-25
---

# grid積和写像μカーネルの完全F_2[x]-加群分類

## 主張 (proved・全称・任意k≥2・任意gcd・任意パリティ)

n_1,…,n_k ≥ 2・N = ∏n_r・C_r = cyclic_{n_r}(g_r)・
h_r = (x^N+1)/(x^{n_r}+1)・cof_r = (x^{n_r}+1)/g_r・
v_{φ,r} = val_φ(cof_r) とし、μ: C_1×…×C_k → F_2[x]/(x^N+1),
(a_r) ↦ Σ_r a_r h_r のカーネル K（τ = xでF_2[x]-加群）について:

**定理（加群分類）**: 各φで r*(φ) を v_{φ,r} の最大を達成する任意の添字とすると

  **K ≅ ⊕_φ ⊕_{r ≠ r*(φ)} F_2[x]/(φ^{v_{φ,r}})**

すなわち K^φ の不変因子の多重集合は {v_{φ,1},…,v_{φ,k}} から
**最大値をちょうど1個除いたもの**。重みの単位部分 h'_r に依存しない
（K3238が予想したunit依存は否定された）。

**系**（u_φ := 多重集合{v_{φ,r}}の2番目に大きい値・v>0が2個未満なら0）:

1. dim K = Σ_φ deg(φ)(Σ_r v_{φ,r} − max_r v_{φ,r})（K3238 T2は系になる）。
2. ann(K) = ∏_φ φ^{u_φ}。
3. ord(τ|_K) = lcm_φ ord(x mod φ^{u_φ})。
4. **KがF_2[x]-巡回 ⟺ 各φで v_{φ,r} > 0 なる因子rが高々2個。**
   k=2は自動的に成立し u_φ = min(v_{φ,1},v_{φ,2}) より
   ann(K) = gcd(cof_1,cof_2) = A\\* で K3238 T3（K ≅ F_2[x]/(A\\*)）が
   系として回収される。同一因子k≥3は各φでk個のv>0があるので非巡回
   （K3238 Prop 4と整合）。
5. τ = id on K ⟺ ann(K) | (x+1) ⟺ u_{x+1} ≤ 1 かつ
   φ ≠ x+1 では u_φ = 0（K3237崩壊のk≥3版の正確な境界）。

## 証明の骨格（完全版は kit README 0515z addendum）

1. **還元**: φ局所化とφ^{m−W}割りで、K^φは
   「⊕_r F_2[x]/(φ^{v_r}) → F_2[x]/(φ^W), u ↦ Σ_r φ^{W−v_r} h'_r u_r
   のkernel」にx-同変に同型（h'_rは任意の単位）。
2. **Lemma A（一意最大）**: w_1 = W > w_r (r≥2) なら kernel内で
   val(u_1) ≥ 1 が強制され（r=1項の付値はval(u_1)、他項は≥1）、
   u_1 = φb の代入で W を1つ下げた同じ問題に同型（単位不変）。
3. **Lemma B（同順位最大）**: w_1 = … = w_s = W (s≥2) なら変数変換
   v = Σ_{i≤s} h'_i u_i（A-加群自己同型・h'_1^{-1}で戻る）で条件は
   v = T_small(小成分) となり、小成分は**自由**:
   K ≅ (F_2[x]/(φ^W))^{s−1} ⊕ ⊕_{r>s} F_2[x]/(φ^{w_r})。
4. **Theorem 6**: W に関する帰納法。W=0は自明、同順位はLemma Bが
   主張する多重集合をそのまま与え、一意最大はLemma Aで W−1 に帰着し
   「多重集合から最大1個を除く」操作が保存される。∎
5. 系2-5は加群分類と構造定理（巡回 ⟺ dim K = deg ann(K)）からの
   初等帰結。

鍵: 次元の「和から最大を引く」（K3238 T2）は、加群レベルの
「多重集合から最大を1個除く」の次元影だった。

## 検証 (computed・有限)

33405組（k=2: 17ペア×全約数対・k≥3: 53タプル・N≤540・m_φ≤16・
16,8,4や8,8,8, 12,12,3, 6,6,12, 4,4,16など一意最大鎖と同順位+小成分の
両パターン、k=4が9・k=5が3・k=6が2タプル）でM0-M4 ALL PASS・67秒・
決定的（JSON byte-identical）。M1は各φのorder spectrum
dim{c ∈ K : φ^j c = 0} = deg(φ)·Σ_i min(j, c_i) を階差で復元し
（**注意: killed-by-φ^jの次元は#{c_i ≤ j}ではなくΣmin(j,c_i)**）、
予測多重集合と全組照合。M4は11459組が巡回・19374組が非巡回と
全て正確に分類（k=2の非巡回は0件）。

## エピステミック状態

主張は全称証明（kit README・単位性のみ使用）。33405組は有限サポート。
同型は型の分類であって標準的分裂ではない（Lemma Bの変数変換はh'_1依存）。
K内部の軌道構造には不触。11×11空盤UNKNOWN不変・verdicts不消費・
check.py/build.py未実施（repo checkoutなし・慣例開示）。
K番号は仮番号扱い（AGENTS.md規約）。
