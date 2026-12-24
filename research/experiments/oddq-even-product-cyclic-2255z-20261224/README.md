# oddq-even-product-cyclic (2255z fastlane, 2026-12-24)

**定理 (proved・K3225)**: gcd(m,n)=1 ならば (パリティは問わない)、
グリッド積符号 E_m×E_n は cyclic 符号と置換同型である。
CRT 対角シフト (i,j) ↦ (i+1,j+1) が長さ N=mn の cycle として符号を
保存する (K3222 の証明のこの部分は奇数性を使わない)。

- m,n がともに奇数: K3222 の定義集合 (軸の補集合 ∪ {0}) が適用。
- **N が偶数のとき x^N+1 は重根** (x^N+1 = f(x)^{2^v}・v = v_2(N)・
  偶数位数の1の根は GF(2^L) に存在しない) なので定義集合は使えず、
  生成多項式を直接決定する (repeated-root cyclic 符号)。

## E_2×E_n (全 n・gcd は 2 でもよい)

E_2 = {00,11} は定数語なので x(i,j) = c⊕b_j は j のみに依存し、
像 = {(u,u) : u ∈ E_n + span(1_n)} (antipodal 符号)。
u ∈ E_n ⟺ (x+1) | U(x) より

- **n 奇**: 像 = {(u,u) : u ∈ GF(2)^n} = 生成多項式 **x^n+1** の
  cyclic [2n, n] (E_n + 1_n = 奇重量語 → E_n ∪ 奇 = 全体)。
- **n 偶**: 像 = {(u,u) : u ∈ E_n} = 生成多項式 **(x^n+1)(x+1)** の
  cyclic [2n, n−1]。

検証 (n=2..7): 像が予測集合と完全一致 ✓・shift 不変 ✓・
最小次数語 == 予測生成多項式 ✓・全語が g の倍数 (mod x^{2n}+1) ✓・
g | x^{2n}+1 ✓。

## 偶数因子の積 (gcd=1・repeated-root)

| ケース | N | dim | g (hex) | deg | 因子分解 |
|--------|---|-----|---------|-----|---------|
| E_4×E_3 | 12 | 5 | 0xbd | 7 | (x+1)¹(x²+x+1)³ |
| E_4×E_5 | 20 | 7 | 0x2bf5 | 13 | (x+1)¹(x⁴+x³+x²+x+1)³ |
| E_6×E_5 | 30 | 9 | 0x29ede5 | 21 | (x+1)¹·Φ₅¹·Φ₁₅² (Φ₃⁰) |

- 各ケースで: CRT relabel で shift 不変 ✓ (定理の構成側)・g = 最小
  次数非零語・deg g = N−dim ✓・全語が g の倍数 (mod x^N+1) ✓・
  g | x^N+1 ✓・因子の重複度は x^N+1 = f^{2^v} の上限内
  (N=12,20 は 4 重根・N=30 は 2 重根)。
- x+1 が常に 1 重で入る: 積符号の語は常に偶重量
  (総重量 ≡ n·wt(a) + m·wt(b) ≡ 0 or wt(a)·(n mod 2)... m,n の
  パリティによらず偶) の構造的反映。
- E_4×E_3 と E_4×E_5 の「奇数側因子が 3 重」は m−1 = 3 と一致。
  E_6×E_5 (m=6) では Φ₁₅²・Φ₅¹・Φ₃⁰ と単純な延長にはならない
  (computed data・パターンは未帰属)。

## 境界の整理 (現時点の積の cyclic 分類)

- gcd=1: cyclic (任意パリティ・本定理)。奇×奇は K3222。
- gcd>1: E_2×E_n は全 n で cyclic (E_2 = 定数語機構・上表)。
  E_3×E_3 は非 cyclic (K3223・Aut 完全列挙)。それ以外
  (E_4×E_4・E_3×E_6 等) は未解決。

## ファイル

- scripts/even_product_cyclic.py — 本体 (積構成 → 予測集合照合 →
  shift → 最小次数語 = g → 全語の g 倍数性 → g | x^N+1 → 因子重複度)
- outputs/even_product_cyclic.json — 全結果
- outputs/even_product_cyclic.log — 実行ログ

依存は MANIFEST-dependencies.txt 参照 (なし・完全独立)。
