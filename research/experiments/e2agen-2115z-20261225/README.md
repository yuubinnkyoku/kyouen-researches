# e2agen kit (2026-12-25 2115z fastlane)

K3287 E2A-GEN: E_2^a 因子の個数 a をパラメータ化した積符号族
E_2^a×E_m×E_n / E_2^a×E_n の Aut 統一分類・full cycle・cyclicity。
K3286 の繰越境界 (E_2³×E_n) を解決し、K3279/K3283/K3281/K3286 を
a ∈ {1,2} 回帰として統一する。

## 主結果

1. **THM-E2A** (a ≥ 1・m,n ≥ 3・全称): 積符号 E_2^a×E_m×E_n
   (2^a·mn 点・E_2^a = 反復符号 {0,1}) の全語は 2^a 点細胞
   C_{j,k} = {(i,j,k)} 上定数。細胞正準性 (等値類 = 細胞・分離語は
   k=4 と同一の e_0+e_j / f_0+f_k で a 非依存) より
   **Aut = S_{2^a} ≀ Aut(Q')**。Q' = ⟨1⟩+E_m×E_n は k=3 (K3281) /
   k=4 (K3286) と完全に同一の商・dim = m+n−1−[m 偶]−[n 偶]。
   |Aut| = ((2^a)!)^{mn}·|Aut(Q')|。a=1 は K3281 THM-E2MN
   (C_2^{mn}⋊Aut(Q'))・a=2 は K3286 THM-E2E2MN の回帰。
2. **full 2^a·mn-cycle**: K3286 下側 G wreath criterion
   (τ single mn-cycle ∧ 輪積 P single (2^a)-cycle) を
   K3284 WREATH-FULL (全称・任意 m) の m = 2^a 適用で
   **#full = (2^a−1)!·((2^a)!)^{mn−1}·ν** (ν = Aut(Q') 内 mn-cycle
   数)・類 ⟷ Aut(Q') の mn-cycle 類・C(c) = ⟨c⟩・
   **cyclic ⟺ gcd(m,n) = 1** (K3223 + K3276 THM-GCD-NONCYC +
   K3281・k=4 と同一の R 論法)。coprime・m≠n・4 ∉ {m,n} では
   #full = (2^a−1)!·((2^a)!)^{mn−1}·(m−1)!(n−1)! = |Aut|/(2^a·mn)
   単一類。full は偶長 single cycle → 全て奇置換 → R(∩A) = ∅
   (K3280 THM-PRODA-R 型)。
3. **COR-E2AN** (a ≥ 1・n ≥ 3): E_2^a×E_n: 細胞符号 =
   ⟨1⟩+E_n (n 偶なら E_n・n 奇なら F_2^n) で Aut(Q') = S_n より
   **Aut = S_{2^a}≀S_n・#full = (2^a−1)!·((2^a)!)^{n−1}·(n−1)!
   = |Aut|/(2^a·n) 単一類・n ≥ 3 で常に cyclic** (gcd 条件なし・
   ν_{S_n}(n-cycle) = (n−1)! > 0)。a=1 = K3279・a=2 = K3283 の
   回帰・a=3 が K3286 繰越境界 E_2×E_2×E_2×E_n
   (S_8≀S_n・#full = 7!·(8!)^{n−1}·(n−1)!) の解決。
4. **退化境界**: E_2^a×E_2 = E_2^{a+1} = 反復符号 {0,1} (dim 1):
   細胞は融合 (等値類 = 全点 1 類) し **Aut = S_{2^{a+1}}・
   #full = (2^{a+1}−1)!・cyclic**。COR-E2AN の n ≥ 3 仮定は
   本質的 (n = 2 で分離語 f_0+f_{k''} が消える)。

## 検証 (verify_e2agen.py・stdlib のみ・決定的・ALL PASS・0.4s)

- prod_k1 (18 案例 = a ∈ {1,2,3} × n ∈ 3..8): 次元 n−[n 偶]・
  細胞正準性 (等値類 = 2^a 点細胞)・細胞符号 = ⟨1⟩+E_n
  (E_n 基底との相互ランク)・重量 hist[2^a·w] = hist_Q'[w]
  (全語列挙)・細胞内 S_{2^a} 隣接交換生成元の基底所属。
- prod_k2 (18 案例 = a ∈ {1,2,3} × (m,n) ∈
  {(3,3),(3,4),(3,5),(4,4),(4,5),(5,5)}): 次元公式・細胞正準性・
  細胞符号ランク = dim・重量分布・Aut 生成元 (細胞内 S_{2^a}
  隣接交換・行/列隣接交換・m=n 転置) の基底所属。
  a=1 ケースは K3281・a=2 ケースは K3286 の回帰。
- degenerate (3 案例 = E_2^b・b ∈ {2,3,4}): dim 1・等値類 = 全点
  単一類 (細胞融合) の機械確認。
- nc1_census: S_m (m ∈ {2,4,8}) 完全列挙で full m-cycle =
  (m−1)! (WREATH-FULL 公式の nc=1 anchor・S_8 = 5040)。
- arith (39 案例): COR-E2AN #full = |Aut|/(2^a·n) (a ∈ 1..4)・
  coprime THM-E2A #full = |Aut|/(2^a·mn) (a ∈ 1..3) 恒等式。

決定性: 別 cwd 再実行で log byte-identical・JSON は meta.elapsed_sec
以外一致。

## エピステミック状態

細胞構造 (正準性・次元・細胞符号・生成元) は a ∈ {1,2,3} で機械検証
済みで、分離語の構成は a 非依存 (細胞内座標 i に触れない) なので
THM-E2A の全称性は証明による。full 計数は K3284 WREATH-FULL の
全称証明の m = 2^a 適用 (引用・m=8 センサスは (8!)^{nc} で非現実的
のため nc=1 センサスのみ)。k ≥ 5 (E_2 因子 3 個と E_m×E_n×E_k の
併用・E_2^a×E_m×E_n×E_p 型) は未着手。4 ∈ {m,n} 枝は K3275 H_n
引用 (K3286 と同一)。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
