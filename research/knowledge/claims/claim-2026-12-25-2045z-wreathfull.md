# claim 2026-12-25 2045z: wreathfull

- **status: OPEN**
- session: 2026-12-25 2030z fastlane
- lane: wreath/full-cycle（K3283 open「一般の S_m≀S_n の full
  mn-cycle 閉式・単一類予想」+「|C(c)| = 4n の一般証明」・
  1930z セッション log の次候補首位）

## claim

S_m≀S_n（imprimitive 作用・N = mn 点）の full mn-cycle を
全 m,n で完全決定し、G ≤ S_m の G≀S_n まで一般化する:

1. **criterion**: (σ_0..σ_{n−1}, τ) が full ⟺ τ が n-cycle かつ
   輪積 P = σ_{τ^{n−1}(0)}∘⋯∘σ_0 が m-cycle
2. **閉式**: #full = (m−1)!·(m!)^{n−1}·(n−1)! = |W|/(mn)
3. **単一類**: C_W(c) = ⟨c⟩（|C| = mn・一般証明）・
   類サイズ = #full（LEM-BLOCK-RECOVER による正準 block 復元）
4. **符号**: ∏_k sgn(σ_k) = (−1)^{m−1} 強制・
   R(W∩A_{mn}) = ∅ ⟺ mn 偶
5. **COR-G-WREATH**: G ≤ S_m でも criterion 同値・
   #full = (n−1)!|G|^{n−1}c_G・C = ⟨c⟩・
   full の共役類 ⟷ G 内 m-cycle の G-共役類（#classes = κ_G・
   c_G = κ_G|G|/m）・S_m で κ = 1 が単一類を回復

機械検証: 8 checks（S_m≀S_n 17 ペア完全センサス最大 1,036,800 元・
G-wreath 15 センサス・明示共役子構成の直接検証・K3279/K3283 回帰）。

並走注意: 反映前に最新 main を取り直す。K3284 は search_commits で
空き確認済み（2026-12-25 20:33Z 時点）。

## 結果（CLOSE 時点）

- (進行中)
