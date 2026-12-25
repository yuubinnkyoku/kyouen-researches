# claim 2026-12-25 2125z: e3auteven

- **status: OPEN**
- session: 2026-12-25 2100z fastlane
- lane: permutation-group / Aut（K3235 open「偶数因子を含む E-code 3 因子の
  Aut」・K3282 open_questions 繰越の直接解決 + k≥5 族 E_2^a×E_m×E_n×E_p の
  基礎付け）

## claim

E_m×E_n×E_p（3 重積符号・m,n,p ≥ 3・E_d = 偶数重量符号）の
偶数因子ケースの Aut 完全分類:

1. **LEM-E3W** (全称): 語 x = u⊗1⊗1 + 1⊗v⊗1 + 1⊗1⊗w
   (u ∈ E_m, v ∈ E_n, w ∈ E_p) の重量は
   **wt(x) = (mnp − αβγ)/2**・α = m−2wt(u) ∈ A_m =
   {m−4s: 0 ≤ s ≤ ⌊m/2⌋}・β, γ 同様。カーネルは定数トリプル
   (c_1,c_2,c_3)（c_i = 1 は dim_i 偶数のみ）で
   dim = m+n+p−3−[e≥1]−[e≥2]（e = 偶数因子数）。
2. **LEM-E3MIN** (全称・場合分け): 最小重量語の完全分類。
   E1 (偶数因子 1 個・n 偶数・m,p 奇数): min = m·min(n, 2p)
   (m ≤ p)・n < 2p なら p 軸シングルスライス・n > 2p なら
   n 軸ダブルスライス・n = 2p は tie 例外。E2 (偶数因子 2 個・
   m,n 偶数・p 奇数): min = min(mn, 2np, 2mp)・tie は
   m = 2p ∨ n = 2p の例外と m = n (mult)。E3 (全部偶数 ≥ 6):
   min = 2·min(np, mp, mn)・ダブルスライスのみ・tie は等次元
   (mult) のみ。混合語 (αβ 両方減らす / 負値組) は常に非競合
   (E1/E2/E3 で証明済みの不等式)。
3. **THM-E3AUT-EVEN** (クリーンレジーム・全称): m,n,p ≥ 3・
   4 ∉ {m,n,p}・偶数因子 ≥ 1・「偶数因子 = 2×奇数因子」なし:
   **Aut(E_m×E_n×E_p) = (S_m×S_n×S_p) ⋊ (等次元軸の置換)**。
   証明: min 語 = スライス指示語 → スライス回復
   (シングル = 支持集合そのもの・ダブル = 対の共通部分) →
   軸置換 τ・カーネルは面内制限符号 (⟨1⟩+E_×E_ = 既知の
   2 重商・Aut = S×S (4 ∉)) と wt-2 分離語の XOR 重量 ≤ 4 <
   dim による対角性 (4 例外の構造的原因は XOR が 1_4 に
   なりうる点)。
   全奇ケースは K3235 既証 (回帰)。
4. **COR-K5GEN** (a ≥ 1・m,n,p ≥ 3・クリーンレジーム):
   E_2^a×E_m×E_n×E_p (k = a+3): 細胞正準性 (2^a 点細胞・
   分離語 a 非依存) より **Aut = S_{2^a} ≀ ((S_m×S_n×S_p)⋊mult)**・
   商 Q'' = ⟨1⟩+E_m×E_n×E_p の Aut = E-code の Aut と一致。
   pairwise coprime で #full = (2^a−1)!·((2^a)!)^{mnp−1}·
   (m−1)!(n−1)!(p−1)! = |Aut|/(2^a·mnp) 単一類・
   cyclic ⟺ pairwise coprime (K3223 + ν > 0)・R(∩A) = ∅。
   K3287 の k = a+3 への拡張・K3282 open「k ≥ 5 E_2 族」の
   E_2^a×E_m×E_n×E_p 型の解決。
5. 検証: αβγ 重量公式の全語検証・最小語分類のバッテリー完全一致
   (クリーン + 例外ケース含む)・Aut 生成元所属・非対角カーネルの
   負例・dim 公式・grid mnp-cycle 計数 (pairwise coprime)・算術恒等式。

並走注意: 反映前に最新 main を取り直す。11×11 空盤 UNKNOWN 不変・
verdicts 不消費。

## 結果（CLOSE 時点）

- (進行中)
