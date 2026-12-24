# Claim: ANCHOR-TRANSFER バンドル（K3181）— 1100z 2026-12-24

Status: CLOSED（K3181 として出版。キット:
research/experiments/oddq-anchor-transfer-1100z-20261224/、
log: research/log/log-2026-12-24-oddq-anchor-transfer-1100z.md）

高速レーン 1030z 継続セッション。T3 証明の解剖（ρ 除去）を完成させ、
 verifier 7 素数検証まで落とした。主結果:

**UNIF-HALFBIT（統一半ビット公式、tangent C≠0 は proved）**:
- asym 行の secant+tangent 全類で δ = χ(−1)·χ(det(Y_i, g_c))
  （i は非消滅錨）。secant は K3176 SEC-CHAR（proved）。
- **tangent C≠0 を本セッションで証明**: VIETA 退化極限で
  y₀^{alg} = −(Cβ+2Aα)/2α² = ∓s/α（TANSEC の D₁D₂ = 0 から
  (Cβ+2Aα)² = 4s²α²）、非消滅錨の det = ∓4sα で χ が一致。
- C=0 行は A スケーリング錨（Y₁ = A·Nu, Y₂ = A·(λ²Nu−4Nv)）で
  全行に統一（kit Z₁ = Nu では C=0 secant で χ(A) のズレ）。
  tangent C=0（c₀）は verified only。

**ANCHOR-SWAP（computed、証明は未解決）**:
- Y_i^{ρa} = κ_i·τ_K·Y_{σ(i)}^a、σ ∈ {id, swap}。
  **parallel 変種（σ = id）が q=17（行13↔17）・q=23（行6↔16）で
  初出現**。σ なしの旧定式化は q=17 で必ず失敗（q≤13 検証では
  非検出だった分岐）。
- 不変積 κ₁κ₂ = (Y₁^{ρa}Y₂^{ρa})/(η·Y₁^aY₂^a) はラベリングに依存せず
  **χ(κ₁κ₂) = −1 全行成立**。

**RHO-TRANSFER（derived、主結果）**:
- E[ρa][P] = χ(−1)·(−1)^{m+isB+flip}·χ(κ₁(a))·v̂_a(ê)·u[P]^{ε₂}
  （m = [c_P(ρa)+h ≥ ncls]、flip = [crossed ∧ sec]、isB = tangent
  部分ケース）。**E の ρ 行は行 a のチャート関数と明示的符号だけ
  で再構成できる**（ρ の除去）。
- 前セッション記録の「sign = (−1)^{m+1}」は **chN = χ(−1) 因子が
  欠落**（q≡1 mod 4 では検出不可、q=7,11 で 100% 失敗で発覚）。
- 導出は UNIF-HALFBIT + ANCHOR-SWAP + T1c + 随伴恒等式
  det(μx,y) = det(x,μ^q y) + ext フリップ χ(det Y₁) = −χ(det Y₂)。
  全 435 エントリ q≤23 で 0 失敗。

**T3-RANK1 / T3-UW（computed）**:
- T3(a,P) = E[a][sP]·E[ρa][P] は rank-1（q≤23 全長方形 0 失敗）。
- T3(a,P)·T3(a,sP) = w_a·w_{ρa} = χ(−1)（0 失敗）。
  **T3-RANK1 + μ(sP) = χ(−1)μ(P) ⟹ UW (K3179)**（初等）。
  証明負担は (i) ANCHOR-SWAP、(ii) T1c、(iii) 単一行チャート
  対積+u 因子の rank-1 分解、に分解された。

**ディスク法則 γ_q = −χ(−2)（computed）**:
- χ(Δ_c(a)) = γ_q·(−1)^c·χ(t_a+t(c)) の行非依存定数が
  **γ_q = −χ(−2)**（7素数: 5,7,13,23 で +1、11,17,19 で −1、全一致）。

**EPS-XOR（derived + computed）**: ε₁(a,sP) ⊕ ε₂(ρa,P) = ξ(P)（P のみ、0 失敗）。
**ξ(P) の閉形式（addendum）**: ξ(P) = [(P+h) mod ncls < (d−P−h) mod ncls]
——T1c から初等導出（QED、notes §6.1）、7素数51ペアで ξ 表と一致。

**検証規模**: q ∈ {5,7,11,13,17,19,23}、全主張 0 失敗
（verify_anchor_transfer.py、anchor_transfer.json）。
