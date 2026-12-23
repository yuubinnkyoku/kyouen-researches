# oddq-norm-model-1400z (2026-12-23)

高速レーン 1400z セッション。K3050 (1238z、偶数 q の Coxeter
トーラス不変 census 全称証明) が「残るは奇数 q ≥ 11」と明示的に
残していた奇数 q 側の構造定理を、**奇数 q ノルム模型**の中で
**全称証明**した。K item: K3051。

## 主結果

1. **奇数 q ノルム模型 (§0)**: q 奇素数、E = GF(q⁴)、K = GF(q²)、
   K⁻ = {z : z^{q²} = −z}、τ ∈ K⁻*、B(x,y) = Tr_{K/GF(q)}((x^{q²}y −
   xy^{q²})/τ)。σ = ω^{q²−1} は Sp(B) に含まれ点・直線に自由作用、
   両側 2(q+1) 軌道 × (q²+1)/2。ラベル = dlog_{g₂}(N_{E/K}(x))
   mod 2(q+1) が軌道と全単射。
2. **楕円 2 次曲面 (Lem 0.3)**: Z_c = {Tr(c⁻¹N(x)) = 0} は
   非退化 (極形式の根基が 0) で零点数 q²+1、すなわち Q⁻(3,q)。
   直線を含まない。c ∈ K*/GF(q)* の q+1 個が点集合を分割。
3. **K⁻ の構造補題 (Lem 1.1-1.4)**: K⁻* の全元は E* の非平方
   (ζ² = −1 の根は両方 K に属する、ノルム対比で矛盾)。
   χ_K(τ²) = τ^{q²−1} = −1 で class(τ²) は奇。τ_K² は GF(q) の
   非平方。c ↦ τ²/c は K*/GF(q)* 上の不動点なし対合
   (χ_K(s) = (χ_q(s))^{q+1} = 1 が鍵)。
4. **2-ovoid ペアリング定理 (Thm 2.1、全奇数 q で PROVED)**:
   **Z_c ∪ Z_{τ²/c} は W(3,q)_τ の 2-ovoid**。全 B-等方線と
   ちょうど 2 点で交わる。(q+1)/2 ペアが点集合を σ 不変
   2-ovoid 分割に分割する。
   - 拡散線 (L = y₀K): ラベルのパリティ議論。class(τ²) が奇
     (Lem 1.2) なので π_{c'} = π_c + 1 で、ちょうど片方の
     quadric が L と 2 点で交わる。
   - 非拡散線: 判定子の完全平方恒等式
     **D_c·D_{c'} = W²、W^q = −W** (式 2.8-2.9)。W ≠ 0 なら
     W² は GF(q) の非平方 (Lem 1.3) で χ 積 = −1、W = 0 なら
     φ(s) = φ(μ/s) = 0 で両方接線。混合ケースは不存在。
     正規化 m(u,v) = ττ_K (v の GF(q)* スケールで可能) のもとで
     m²μ = (m²)^q が定数項を消し、
     φ(s)φ(μ/s) = (ν₀τ_K²·u + 2tτ^{2q}/ν₀)² が完全平方になる。
5. **census 検証 (§3、q = 3,5,7,11,13,17)**: 両側完全 census が
   K1822 閉形式 (点側偶数 m のみ C((q+1)/2, m/2)、線側
   m ∈ {0,1,(q+1)/2,q,q+1} 個数 1,1,2(q−1),1,1) と完全一致。
   q = 11, 13 の未走査セルと q = 17 全体が新規。
   ただし**完全性 (これらのみ、の証明) は q ≤ 17 の有限列挙**で
   あり、奇数 q ≥ 19 では予想のまま (K1822 と整合)。
   存在部分は定理 2.1 により全奇数 q で確定。
6. **偶数 q との対比 (§4)**: K3050 の κ 恒等式に対し、奇数 q は
   判定子完全平方恒等式 + トレースゼロ証人 W で同じ
   「ペア合併 = 2-ovoid」構造を得る。

## 構成

- scripts/oddq_norm_model.py — GF(q⁴) 表・軌道・ラベル・n 行列・
  MITM census (両側)。
- scripts/structure_analysis.py — quadric 類・ペアリング・解
  ブロック構造 (q ≤ 7 は解全列挙)。
- scripts/pairing_analysis.py — q = 11,13,17 のペアリング・
  ブロック検証。
- scripts/delta_identify.py — ペアリング余集合 δ = τ²·GF(q)*
  の特定 (q ≤ 13)。
- scripts/discriminant_test.py — χ 積 = −1 と D_{c'} = ν·D_c·
  (平方) の経験的発見。
- scripts/verify_theorem.py — 恒等式 (2.8)(2.9)・ケース分析の
  機械検証 (q = 3..17、全線軌道×全 quadric、ALL PASS)。
- scripts/gen_outputs.py — census vs K1822 照合 + ペアリング
  パリティ式 + δ 検査 → outputs/census_pairing.json。
- notes/oddq-norm-model.md — 完全証明 (§0-5、英語)。
- outputs/ — census_pairing.json、verify_theorem.log、
  discriminant_test.log、MANIFEST-sha256。

## 再現

```
cd (キット root)
PYTHONPATH=scripts python3 scripts/gen_outputs.py 3 5 7 11 13 17
PYTHONPATH=scripts python3 scripts/verify_theorem.py 3 5 7 11 13 17
# q=17 は census MITM 含め数分以内
```

## 範囲と限界

- 定理 2.1 (2-ovoid ペアリング) は**全奇数 q で証明済み**。
  恒等式 (2.8)(2.9) の各ステップは手証明 + q ≤ 17 全線軌道で
  機械検証の二重化。
- census 完全性は有限列挙 (q ≤ 17)。奇数 q ≥ 19 の完全性は
  今後課題 (メモリ制限上 MITM は q ≤ 17 まで。q = 19 は
  C 実装か別手法が必要)。
- K3050 の偶数 q census 定理の「奇数 q ケース」のうち、
  m = 2 (とペア合併による偶数 m の存在) は本定理で全奇数 q
  について定理化された。m-ovoid 完全性 (V 族のみ) は未証明。
