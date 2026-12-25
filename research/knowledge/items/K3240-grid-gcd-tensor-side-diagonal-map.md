---
id: K3240
title: "grid積テンソル積側の非互いに素一般化: 対角代数写像ψ: F_2[x]/(x^N+1) → ⊗_r F_2[x]/(x^{n_r}+1), x ↦ ⊗x^{N/n_r}（群代数A = F_2[⊕Z_{n_r}]の群要素g̃）について im ψ = F_2[⟨g̃⟩]（dim = D）・ker ψ = ideal(x^D+1)（D = lcm_r n_r/gcd(n_r,N/n_r)・dim ker = N−D）・ψ同型 ⟺ D = N ⟺ n_r互いに素・互いに素では明示的両側逆写像ω（d_r = ((N/n_r)²)^{-1} mod n_r・key identity (N/n_r)M_s ≡ δ_{rs} mod n_r・Σ(N/n_r)M_r ≡ 1 mod N）。K3230 Lemma B'（テンソルコードのcyclic輸送）は互いに素での系として回収・gcd>1では輸送はker ψ = ideal(x^D+1)で正確に障害付けされる（テンソル側にR内標準代表なし）。K3238 open候補(d)「gcd>1でのテンソル積側との対応」を解決。45タプル+8コードケース ALL PASS・決定的・proved"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, tensor-product, group-algebra, diagonal-map, kernel, non-coprime, gcd, coprime-boundary, explicit-inverse, crt-relabel, algebra-homomorphism, subgroup-algebra, k-factor
aliases: [tensor side non-coprime diagonal map, kernel of diagonal map x to tensor powers, D order formula lcm n over gcd, coprime iff algebra isomorphism, explicit inverse squared cofactor, no tensor representative in R at gcd greater than one]
relations:
  - type: resolves-open
    target: K3238
    note: "K3238（→K3239経由で継承）のopen『gcd>1でのテンソル積側との対応』候補(d)を解決。結論: テンソル積側をR = F_2[x]/(x^N+1)へ運ぶ対角写像ψの核がker ψ = ideal(x^D+1)として完全決定され（D = lcm_r n_r/gcd(n_r,N/n_r)・dim ker = N−D > 0）、ψが代数同型になるのは互いに素のとき且つそのときに限る。gcd>1ではテンソル積コードT = ⊗C_r ⊆ AのR内標準代表は存在しない（K3238/K3239のμ側カーネル記述と合わせ、gcd>1でのgrid積の代数的全体像が完成）"
  - type: related
    target: K3230
    note: "互いに素ではψはCRT relabelの代数的内容そのもので、Lemma B'（テンソルコードT = ⊗C_rのcyclic輸送ψ^{-1}(T)・X·T ⊆ Tによるx-安定性）が本項Theorem 2+3の系として回収される。T5でψ^{-1}(T)の次元（= ∏dim C_r）とx-安定性を独立nullspace経路で回帰検証"
  - type: related
    target: K3239
    note: "μ側（grid積和写像のカーネル）はK3238/K3239で任意gcd・全称的に決定済み。本項はテンソル積側の対応する全称定理で、互いに素で成り立っていたaxis-sum ↔ tensor双対（K3230）がgcd>1でどう壊れるかを正確に特徴づける: μ側はイデアル恒等式で存続する一方、テンソル側のR内輸送はker ψで消滅する"
artifacts:
  - path: research/experiments/grid-gcd-tensor-side-0535z-20261225/scripts/grid_gcd_tensor_side_verify.py
    role: verifier
    note: "45タプル（k=2..4・N≤240・互いに素/非互いに素混在）+8コードケースでT1-T6 ALL PASS・stdlibのみ・決定的（再実行でJSON byte-identical）・0.2秒・exit 0。T1: D公式vs軌道歩行。T2: ψの行列のrank = D（独立RREF）。T3: x^D+1 ∈ ker ψ。T4: 互いに素12タプルで明示的逆写像ωのS ≡ 1 mod N・ω∘ψ = id・ψ∘ωスポット、非互いに素33タプル（N≤256）で単逆形（ω(x_r) = x^{e_r}）の全列挙で非存在。T5: ⊗C_rの次元・互いに素でψ^{-1}(T)の次元とx-安定性（独立nullspace経路）。T6: coprime ⟺ D = N"
  - path: research/experiments/grid-gcd-tensor-side-0535z-20261225/outputs/grid_gcd_tensor_side_verify.json
    role: data
    note: "タプル別D・dimker・チェック結果・コードケース結果・check_counter（fail=0）・決定的"
  - path: research/experiments/grid-gcd-tensor-side-0535z-20261225/README.md
    role: proof
    note: "完全証明: Lemma 0（ψのwell-definedness・X^N = 1）・Theorem 1（im ψ = F_2[⟨g̃⟩]部分群代数の埋め込み・ker ψ = ideal(x^D+1)・D | Nと自然全射ρ・θの基底上単射性）・Theorem 2（同型境界: D ≤ lcm(n_r) ≤ N・互いに素 ⟺ D = N）・Theorem 3（明示的両側逆写像ω・key identity (N/n_r)M_s ≡ δ_{rs} mod n_r・wraparound項がn_rM_r = Nd_r ≡ 0で消える・S ≡ 1 mod n_t ∀t ⇒ S ≡ 1 mod N）・解釈（K3230 B'回帰・gcd>1の障害）"
  - path: research/experiments/grid-gcd-tensor-side-0535z-20261225/outputs/grid_gcd_tensor_side_verify.log
    role: data
    note: "クリーン実行のstdout（tuples=45 code_cases=8 fail=0・RESULT: ALL PASS・exit 0）"
  - path: research/experiments/grid-gcd-tensor-side-0535z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/grid-gcd-tensor-side-0535z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "証明: kit README（群代数同一識別A = F_2[⊕Z_{n_r}]・評価写像p ↦ p(g̃)の像は部分群代数F_2[⟨g̃⟩]で群要素はAの基底ベクトルとして線形独立・D | Nにより自然全射R → F_2[x]/(x^D+1)が存在しθは基底上単射でker ψ = ideal(x^D+1)・D ≤ lcm(n_r) ≤ Nで同型境界・互いに素ではd_r = ((N/n_r)²)^{-1} mod n_rによる明示的逆写像が両側で恒等）。機械検証: 45+8 ALL PASS・決定的（elapsed欄以外byte-identical）・T2/T5はRREF/nullspaceの独立経路・T4非互いに素はN≤256全列挙の有限クロスチェック（定理自体は全称証明で探索不要）。手検証例: (2,2) D=1・(2,4) D=2・(2,6) D=3・(3,5) D=15=N"
open_questions: "gcd>1でのテンソル積コードT ⊆ Aの『R内代替代表』の意味論（ψ^{-1}(T)はker ψのcosetの合併・dim ψ^{-1}(T) = dim(T ∩ F_2[⟨g̃⟩]) + N − D・T ∩ F_2[⟨g̃⟩]の構造の特徴づけ）・D（対角部分群の位数）とμ側im μ = ideal((x^N+1)/L)（K3238）の間の双対的関係の有無・K3239のF_2[x]-加群分類との組み合わせによるgcd>1版axis-sum ↔ tensor双対の正しい定式化・q点版・固定幅への構造補題応用（11×11枝刈りへの接続）"
date: 2026-12-25
---

# grid積テンソル積側の非互いに素一般化（対角代数写像ψの完全決定）

## 主張 (proved・全称・任意k≥2・任意gcd・任意パリティ)

n_1,…,n_k ≥ 2・N = ∏n_r・R = F_2[x]/(x^N+1)・
A := ⊗_r F_2[x]/(x^{n_r}+1) = F_2[Z_{n_1}⊕…⊕Z_{n_k}]（群代数・
基底は単項式⊗x_r^{i_r}）とし、対角代数準同型

  **ψ: R → A,  x ↦ X := ⊗_r x^{N/n_r}**（群要素g̃ = (N/n_r mod n_r)_r）

をとる。D := ord(g̃) = **lcm_r (n_r/gcd(n_r, N/n_r))** とすると:

1. **im ψ = F_2[⟨g̃⟩]**（部分群代数として埋め込み）・dim im ψ = D。
2. **ker ψ = ideal(x^D+1)**・dim ker ψ = N − D。
   （D | N が常に成り立つので x^D+1 | x^N+1。）
3. **ψがF_2-代数同型 ⟺ D = N ⟺ n_rが互いに素**
   （常に D ≤ lcm(n_r) ≤ N・互いに素なら各gcd(n_r,N/n_r)=1でD=N・
   非互いに素ならlcm(n_r) < N）。
4. **互いに素では明示的な両側逆写像が存在する**:
   d_r := ((N/n_r)²)^{-1} mod n_r・M_r := (N/n_r)·d_r とすると
   **(N/n_r)·M_s ≡ δ_{rs} (mod n_r)**（key identity）かつ
   S := Σ_r (N/n_r)M_r ≡ 1 (mod N) であり、
   ω: A → R, ⊗x_r^{i_r} ↦ x^{Σ i_r M_r mod N} はwell-definedな代数準同型で
   **ψ∘ω = id_A・ω∘ψ = id_R**。
   （注意: d_r = (N/n_r)^{-1} mod n_r（素朴CRT）ではψ∘ωが
   座標rで(N/n_r)倍に歪み失敗する。ψは素朴CRT relabelを
   Z_Nの乗法c-捻りで合成したもの。）

## 意味論（K3238 open候補(d)の解決・K3230 Lemma B'の回帰）

- **互いに素**: C_r = cyclic_{n_r}(g_r)・T := ⊗_r C_r ⊆ A（テンソルコード・
  dim T = ∏dim C_r・この部分は互いに素性不要）とすると
  X·T ⊆ T（成分ごとにイデアル）なので ψ^{-1}(T) はx-安定、
  すなわち**長さNのcyclic code**でdim = ∏dim C_r。
  これがK3230 Lemma B'（CRT relabelによるテンソルコードのcyclic輸送）の
  代数的内容そのものである。
- **gcd > 1**: テンソルコードT ⊆ A自体は同じ次元で存在するが、
  Rへの輸送は**ker ψ = ideal(x^D+1)（dim N−D > 0）で正確に障害付けされる**。
  ψ^{-1}(T)はker ψのcosetの合併であってTのコピーではなく、
  また代数同型R → A自体が存在しない（主張3）。
  すなわち互いに素でのaxis-sum ↔ tensor双対（K3230）のテンソル側は
  gcd>1で消滅する。μ側（K3238: im μ = ideal((x^N+1)/L)・
  K3239: カーネルの加群分類）はイデアル恒等式として存続するので、
  双対の非対称な壊れ方が完全に決定された。

## 証明の骨格（詳細はkit README）

- **Lemma 0**: X^N = 1（各座標でn_r | N·(N/n_r)）なのでψは商の普遍性で
  well-defined・ψ(p) = p(g̃)（評価写像）。
- **Theorem 1**: ⟨g̃⟩の元はAの標準基底の互いに異なるベクトルなので
  F_2[⟨g̃⟩]は埋め込み・dim = D。D | N（ord(g̃) | 指数lcm(n_r) | N）から
  自然全射ρ: R → F_2[x]/(x^D+1)が存在し、ψ = θ∘ρ
  （θ: x ↦ g̃・F_2[Z_D]の基底{t^j}_{j<D}がD個の互いに異なる基底ベクトル
  {g̃^j}へ写るので単射）。よってker ψ = ker ρ = ideal(x^D+1)。
- **Theorem 3**: key identityはr = sでd_rの定義そのもの・r ≠ sでは
  互いに素からn_r | N/n_s。ω∘ψではwraparound項がn_rM_r = N·d_r ≡ 0 (mod N)
  で消え、指数はa·S mod Nに帰着。S ≡ 1 (mod n_t) ∀t
  （r ≠ tの項はn_t | N/n_rで消え・r = tの項はd_tの定義）なので
  S ≡ 1 (mod lcm(n_r)) = S ≡ 1 (mod N)。

## 検証

- 45タプル（k=2..4・N≤240・互いに素12+非互いに素33）+8コードケース
  ALL PASS・0.2秒・stdlibのみ・決定的（再実行でJSON byte-identical・
  elapsed欄以外）。
- T1: D公式 vs g̃の軌道歩行（45/45）。T2: ψの行列（列 = g̃^j）のrank = D
  （独立RREF経路）。T3: ψ(x^D+1) = 0。T6: coprime ⟺ D = N（45/45）。
- T4: 互いに素でS ≡ 1 (mod N)・ω∘ψ = id（全基底x^j）・ψ∘ω = id
  （スポット単項式）。非互いに素（N≤256・33タプル）で
  well-definedな単項式形ω(x_r) = x^{e_r}（e_r ≡ 0 mod N/n_r）の
  全列挙でω∘ψ = id_Rを満たす候補が存在しないことを確認
  （定理2の有限クロスチェック・一般の逆写像の非存在は証明済みで探索不要）。
- T5: dim ⊗C_r = ∏dim C_r（8/8）。互いに素7ケースで独立nullspace経路の
  ψ^{-1}(T)がdim = ∏dim C_r・全基底ベクトルがTに写る・x-安定
  （K3230 Lemma B'回帰）。非互いに素1ケースでdim ker ψ > 0。
- 手検証例: (2,2) D=1・(2,4) D=2・(2,6) D=3・(3,5) D=15=N・
  (12,12) D=1・(15,16) D=240=N。

## エピステミック状態

- 主張1-4は全称証明（kit READMEに完全証明・初等的群代数論のみ使用）。
- censusは有限サポート（N≤240タプル・N≤256探索・k≤4）。
- gcd>1での「R内代替代表」の積極的定式化は主張外（not-claimed）。
  主張は「互いに素輸送の単射類似は存在せず、障害はker ψ = ideal(x^D+1)
  である」という正確な否定的特徴づけ。
- 11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。

## 実装lesson

1. 素朴CRTのd'_r = (N/n_r)^{-1} mod n_rはψの逆でない（座標rが
   (N/n_r)倍に歪む）。正しくはd_r = ((N/n_r)²)^{-1} mod n_r。
   誤った選択は黙って失敗するのでT4のスポット検査が必須。
2. ω∘ψのwraparound項はn_rM_r = N·d_r ≡ 0 (mod N)で消える。
   座標ごとにmod N簡約してから足さないこと。
3. RREFの教訓（K3237/K3238: 挿入前に全既存ピボット列で削減）を再利用。
