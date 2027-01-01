---
id: K8447
title: "CAPS クロス除数問題 対角掃引ゼロ統計の厳密化: Corollary DIAG-ZEROS (K8446 の構造ゼロブロックを対角 a=k+j で読み下ろすと、掃引ゼロ集合は [k_lo, ⌊(j−1)/v⌋] を含み k=⌊(j−1)/v⌋+1 セルは正 — v=3 深域掃引の zeros_max=⌊(j−1)/3⌋・n_zeros=⌊(j−1)/3⌋−9 の下界が定理含意に昇格)"
kind: proposition
status: proved
topics: [caps-counting-class-theorem, cross-divisor-problem, structural-zero, t0-column, diagonal-scan, finite-census, machine-verification, corollary]
aliases: [DIAG-ZEROS]
relations:
  - depends_on K8446
  - related K8445
  - related K8441
artifacts:
  - path: research/experiments/caps-m4row-zerosdiag-20270101/README.md
    role: source
  - path: research/experiments/caps-m4row-zerosdiag-20270101/scripts/probe_zerosdiag.py
    role: source
  - path: research/experiments/caps-m4row-zerosdiag-20270101/output/zerosdiag_census.json
    role: data
  - path: research/experiments/caps-m4row-zerosdiag-20270101/MANIFEST.sha256
    role: manifest
  - path: research/log/2027-01-01-1330z-fast-lane-caps-m4-zerosdiag.md
    role: log
---

# K8447: 対角掃引ゼロ統計の厳密化 Corollary DIAG-ZEROS

## 主張 (証明済み部分)

全整数 v≥1, j≥6 (よって a=k+j≥6)、q = ⌊(j−1)/v⌋ として:

- **(i)** d_k(0)|(k+j, v) = 0 for all 0 ≤ k ≤ q
- **(ii)** d_{q+1}(0)|(q+1+j, v) = NumL_a(q+1+j, q+1, v) > 0

すなわち frontier 掃引 (対角 a=k+j、k は k_lo から増加) のゼロ集合は
**[k_lo, ⌊(j−1)/v⌋] を過不足なく含む下界が定理保証され**、その直後のセル
k=⌊(j−1)/v⌋+1 は必ず正 (T0+1 セル、値は NumL)。

## 証明 (K8446 DKZ-EXACT からの形式的帰結)

- (i): k ≤ q ⟺ kv ≤ j−1 ⟺ k(v+1) ≤ k+j−1 ⟺ k ≤ ⌊(k+j−1)/(v+1)⌋
  = T0(k+j, v)。対角セル (k, a=k+j) に K8446 (i) (d_k(0)=0 for k≤T0)
  を適用。
- (ii): j−1 = vq+r (0≤r≤v−1) とおくと a = q+1+j = (v+1)q+r+2 なので
  T0(a,v) = ⌊(a−1)/(v+1)⌋ = q + ⌊(r+1)/(v+1)⌋ = q。
  よってセル k=q+1 は盤 a の T0+1 セルそのものであり、K8446 (ii) の
  崩壊 d_{T0+1}(0) = NumL_a(a, T0+1, v) と (iii) NumL = W·Q > 0 を適用。

## 掃引統計への帰結と証明/観測の区別

- **証明済み**: v=3 掃引 (k_lo=10) では n_zeros ≥ ⌊(j−1)/3⌋−9 かつ
  zeros_max ≥ ⌊(j−1)/3⌋ が定理保証 (下界)。セル ⌊(j−1)/3⌋+1 は正。
- **有限観測** (K8446 は同一盤の k≥T0+2 には何も言わないため含意外):
  深域掃引 j∈{455, 482, 509} (1330z lane) でゼロは過不足なく
  [10, ⌊(j−1)/3⌋] (n_zeros = 142/151/160, zeros_max = 151/160/169)、
  追加ゼロなし (G3: [q+2, q+10) 窓でも 0)。
- **実用**: 掃引の n_zeros は ⌊(j−1)/v⌋−k_lo+1 と一致しなければ実装
  バグ。全ての記録掃引がこの整合検査を通す (G5)。

## 機械検証 (kit caps-m4row-zerosdiag-20270101)

- G1: (i) 格子 v∈{1,2,3}, j∈[6,80]: 5,956 チェック違反 0
- G2: (ii) 崩壊等式 + 正値 (格子最小値 46,080 > 0): 225 チェック違反 0
- G3: [q+2, q+10) 追加ゼロなし (有限観測): 1,800 チェック違反 0
- G4: 疎拡張 j∈{100,200,300}, v∈{1,2,3}: 1,110 チェック違反 0
- G5: 記録掃引定数 (455,142,151)/(482,151,160)/(509,160,169): 6 チェック違反 0
- 計 9,097 チェック違反 0。engine.py は出版済み gold-standard
  (sha256 f92c0050…、caps-m4row-dkzexact kit と同一バイト列)。

## エピステミックな位置づけ

(i)(ii) は K8446 (全称定理、hand proof + 機械検証済み) からの形式的帰結であり
**proved**。「ゼロが過不足なく [k_lo, ⌊(j−1)/v⌋] である」ことのうち
k≥T0+2 側 (追加ゼロなし) は有限観測であり、全称主張の一部ではない。
CONJ-BEATTY (K8445) のフロンティア側には影響しない (ゼロ統計はフロンティア
手前の構造のみを扱う)。

check.py/build.py not run (PC unreachable, scheduled task). 11x11 empty
board UNKNOWN. Verdicts NOT consumed.
