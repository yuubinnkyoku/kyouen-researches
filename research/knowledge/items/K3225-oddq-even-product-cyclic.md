---
id: K3225
title: "偶数因子を含む積の cyclic 同値 (proved): gcd(m,n)=1 なら E_m×E_n はパリティによらず cyclic 符号と置換同型 (CRT 対角シフトは N-cycle で符号を保存・奇数性は定義集合の記述にのみ必要)。N 偶数では x^N+1 = f^{2^v} (v=v_2(N)) の repeated-root cyclic で定義集合は使えず生成多項式を直接決定: E_4×E_3 → g=(x+1)(x²+x+1)³ [12,5]・E_4×E_5 → g=(x+1)Φ₅³ [20,7]・E_6×E_5 → g=(x+1)Φ₅Φ₁₅² [30,9]。E_2×E_n は全 n (gcd=2 も含む) で cyclic: n 奇 → g=x^n+1 [2n,n]、n 偶 → g=(x^n+1)(x+1) [2n,n−1] (像 = antipodal {(u,u): u ∈ E_n+span(1_n)}・E_2=定数語機構)"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, repeated-root, even-length, grid, crt, generator-polynomial, boundary
aliases: [even factor product cyclic, repeated-root product code, E2xEn all n, antipodal doubling code, E4xE3 generator, gcd 1 any parity]
relations:
  - type: extends
    target: K3222
    note: "K3222 (奇×奇・定義集合) の cyclic 性部分を任意パリティに拡張。奇数性は文字和評価 (定義集合) にのみ必要で、対角シフトによる cyclic 同値には不要"
  - type: extends
    target: K3223
    note: "K3223 境界 2 (E_2×E_n・n 奇) を全 n に拡張し統一生成多項式 (x^n+1)(x+1)^[n偶] を確定。境界 1 (E_3×E_3 非 cyclic) と合わせて積の cyclic 分類の現状を整理"
  - type: related
    target: K3221
    note: "cyclic 機構の整理: 直和は同サイズのみ (K3224)・積は gcd=1 なら常に + E_2 因子は gcd 不問・E_3×E_3 (gcd 3) は否"
  - type: related
    target: K3279
    note: "E_2×E_n の Aut 側（Aut = C_2≀S_n 同定・full 2n-cycle criterion・#full = |Aut|/(2n) 単一類・符号）は K3279 が全称確定。本項目の cyclic 構造（生成多項式）と K3223 の cyclic 同値基準 (cyclic ⟺ Aut が full cycle を含む) が #full > 0 (全 n ≥ 3) で接続"
artifacts:
  - path: research/experiments/oddq-even-product-cyclic-2255z-20261224/scripts/even_product_cyclic.py
    role: verifier
    note: "積の第一原理構成 → E_2×E_n の予測像集合との完全一致 → shift 不変 → 最小次数語 = g → 全語の g 倍数性 (mod x^N+1) → g | x^N+1 → 因子重複度"
  - path: research/experiments/oddq-even-product-cyclic-2255z-20261224/outputs/even_product_cyclic.json
    role: data
    note: "E_2×E_n (n=2..7)・E_4×E_3・E_4×E_5・E_6×E_5 の検証結果"
  - path: research/experiments/oddq-even-product-cyclic-2255z-20261224/README.md
    role: log
    note: "証明・生成多項式表・積の cyclic 分類の現状整理"
date: 2026-12-24
---

# 偶数因子を含む積の cyclic 同値

## 主張 (proved・全称)

**gcd(m,n) = 1 ならば、E_m×E_n (任意のパリティ) は cyclic 符号と
置換同型である。** CRT 対角シフト (i,j) ↦ (i+1,j+1) は
lcm(m,n) = mn = N-cycle で積符号を保存する (K3222 の証明のステップ
2 は奇数性を使わない)。奇×奇ではさらに K3222 の定義集合
(軸の補集合 ∪ {0}) が適用される。

**E_2×E_n (全 n ≥ 1・gcd(2,n) は 2 でもよい)**: E_2 = {00,11} は
定数語なので x(i,j) = c⊕b_j は j のみに依存し、像は
{(u,u) : u ∈ E_n + span(1_n)} (antipodal 符号)。
u ∈ E_n ⟺ (x+1) | U(x) により:

- **n 奇**: 像 = {(u,u) : u ∈ GF(2)^n} = 生成多項式 **x^n+1** の
  cyclic [2n, n] (1_n は奇重量 → E_n+1_n = 奇重量語 → 全体)。
- **n 偶**: 像 = {(u,u) : u ∈ E_n} = 生成多項式 **(x^n+1)(x+1)** の
  cyclic [2n, n−1]。

## N 偶数の repeated-root 構造

N が偶数のとき x^N+1 = f(x)^{2^v} (v = v_2(N)) であり、偶数位数の
1 の根は GF(2^L) (乗法群の位数 2^L−1 は奇数) に存在しないため
定義集合による記述は不可能。生成多項式を直接決定した
(最小次数非零語・全語の g 倍数性・g | x^N+1 で完全に同定):

| ケース | N | dim | g | deg | 因子分解 |
|--------|---|-----|---|-----|---------|
| E_4×E_3 | 12 | 5 | 0xbd | 7 | (x+1)¹(x²+x+1)³ |
| E_4×E_5 | 20 | 7 | 0x2bf5 | 13 | (x+1)¹Φ₅³ |
| E_6×E_5 | 30 | 9 | 0x29ede5 | 21 | (x+1)¹·Φ₅¹·Φ₁₅² (Φ₃⁰) |

- x+1 が常に 1 重で入る: 積符号の語は常に偶重量であることの
  構造的反映。
- E_4×E_3・E_4×E_5 の「奇数側因子が 3 重」は m−1 = 3 と一致するが、
  E_6×E_5 では Φ₁₅²·Φ₅¹·Φ₃⁰ となり単純な延長ではない
  (computed data・パターン未帰属・次課題)。

## 検証 (computed・有限)

- E_2×E_n (n=2..7): 像が予測集合と完全一致 ✓・shift 不変 ✓・
  最小次数語 == 予測 g ✓・全語が g の倍数 ✓・g | x^{2n}+1 ✓。
- E_4×E_3・E_4×E_5・E_6×E_5: CRT relabel で shift 不変 ✓・
  単射 (dim = (m−1)+(n−1)) ✓・deg g = N−dim ✓・全語が g の倍数 ✓・
  g | x^N+1 ✓・因子重複度が 2^v 上限内 ✓。

## 積の cyclic 分類の現状

- **gcd=1**: cyclic (任意パリティ・本定理)。奇×奇は K3222 の
  定義集合つき。
- **gcd>1**: E_2×E_n は全 n で cyclic (E_2 = 定数語機構)。E_3×E_3
  は非 cyclic (K3223・Aut 完全列挙)。E_4×E_4・E_3×E_6 等は
  未解決 (次課題)。

## エピステミック状態

定理 (gcd=1 ⟹ cyclic・E_2×E_n の統一生成多項式) は全称証明。
E_4×E_3 等の生成多項式は computed (有限完全同定・最小次数語+
倍数性検証)。因子重複度のパターン (m−1 との一致) は観察
(conjectured に準ずる・未帰属)。
