---
id: K0328
title: n≥2の標準盤の全極大配置で故障耐性ρは一様有界か
kind: question
status: open
topics: [maximal-safe, geometry]
aliases: [B363]
relations:
- type: depends_on
  target: K0026
  note: 標準盤の安全極大配置
artifacts:
- path: research/experiments/original-claims/reports/round29-fault-witness-audit.md
  role: source
  note: 正確なρ2の5×5証人
- path: research/experiments/original-claims/reports/round70-b301-b400-original-scope-audit.md
  role: source
  note: 無界族・上界3候補・n1端点と有限カタログの区別
---

# n≥2の標準盤の全極大配置で故障耐性ρは一様有界か

ρ(S)は安全極大Sから石を除き、元から空だった点を一つでも合法に戻す最小除去数。削除場所への再着手を数えない。n≥2の標準n×nで全安全極大Sにρ(S)≤Cを保証する絶対定数Cがあるか。ρは有限整数なので、否定は任意rのρ≥r構成となる。

n1は元の空点がなくρ未定義なので対象から明示的に除外する。n≥2では全盤占有は安全でなく、安全極大には空点がある。全石除去で空点を合法に戻せるのでρは定義される。

現在の正確な5×5証人はρ2。小盤の全極大、n7の最大16、n8の八石極大408でρ≥3の証人はない。n7/n8のこれら有限族は全極大族ではない。上界3候補B364に一般証明はなく、一様上界も無界構成も未解決。全最小極大だけのρ1問題K0298とは別問題である。

## 2026-10-17 bounded advance

New finite evidence: exact fault-tolerance rho computed for all maximal sets n=2..6 (4,56,928,16860,349596 sets), 16 maximum 14-stone sets n=7, 408 eight-stone maximal sets n=8, and selected saturation witnesses (11x11 10-stone rho=1, 10x10 19-stone T rho=2, U\{25} rho=1). No rho>=3 in any tested family; max observed rho=2.

Scope clarification: 7x7 covers only maximum-size maximals; 8x8 covers only 8-stone family; 9x9+ not exhaustively enumerated. Arbitrary integer boards can have unbounded rho (K0346/K0348) but use selected point sets, not full grids.

Next steps: exhaustive enumeration for 7x7+ all maximals and 9x9+; prove or refute uniform bound on square boards. Status remains open.

## 2026-10-17 bounded advance (round 2)

New finite evidence: rho (minimum removals to make an originally empty point legal) computed for 155,167 maximal safe sets. 7x7: 16 max 14-stone (all rho=2), 1,952 13-stone (1,384 rho=1, 568 rho=2), 152,776 12-stone (149,008 rho=1, 3,768 rho=2); total 154,744, rho>=3: 0. 8x8: 408 complete 8-stone minimum maximals (all rho=1), 15 15-stone witnesses (10 rho=1, 5 rho=2); total 423, rho>=3: 0. Combined: rho=1 150,810, rho=2 4,357, rho>=3 0; max observed rho=2.

Scope clarification: evidence consistent with C=2 on tested families only. Coverage gaps: 7x7 maximals of sizes 7-11 not enumerated; 8x8 maximals of sizes 9-14 not enumerated. Arbitrary integer boards can have unbounded rho (K0346/K0348); full square boards only.

Next steps: enumerate missing maximal sizes or find general proof. Status remains open.

統合監査（2026-10-20）: 上記2026-10-17の追記はローカル研究時点の報告であり、今回すべての探索・測定を再実行したものではない。再検証の範囲は `research/experiments/local-main-integration-20261020/README.md` に記す。既存の未解決性・量化の限界を維持する。
## 2026-12-08 bounded advance (round 3, s11 lane K1917)

New finite evidence (K1917): complete rho/minb/tau/b census over ALL complete maximal-safe rows of n=3..6 plus the 7x7 rows of sizes 7 and 8 (16 + 29,752 configurations; two independent implementations, JS catalog-based and Python catalog-free integer geometry, agree on every aggregate field, 17/17 rows VERIFY PASS). All 7x7 size-7 and size-8 maximals are rho=1 (minb=1), closing the size 7-8 part of the gap below. Across all 397,208 censused configurations, rho=2 occurs only in 5x5 k=9 (2 orbits), 6x6 k=10 (21 orbits) and 6x6 k=11 (21 orbits); rho>=3 is absent. Structural separation of b and tau: the 4x4 maximum row has minb=2 on all 8 orbits yet rho=1, so absence of a singly-covered point does not imply rho>1.

Coverage gaps now: 7x7 maximals of sizes 9-11 (size-9 full enumeration in flight) and 8x8 maximals of sizes 9-14 not enumerated. Status remains open.

## 2026-12-08 bounded advance (round 4, s11 lane)

New finite evidence: the complete 7x7 size-9 maximal-safe row is now fully enumerated (K1919: 162,015 D4 orbits, 1,295,820 configurations, every witness independently re-verified for safety, maximality and orbit distinctness) and censused for rho (K1917 addendum): **all 1,295,820 configurations are rho=1** (JS catalog-based and Python catalog-free integer-geometry implementations agree on every aggregate field). This closes the size-9 part of the gap below. On 7x7, rho=2 remains confined to sizes 12-14 (2026-10-17 measurements: 16 max 14-stone all rho=2; 568 of 1,952 13-stone; 3,768 of 152,776 12-stone), while sizes 7, 8 and 9 (complete enumerations, two implementations) contain no rho=2 witness; rho>=3 remains absent across all 1,693,028 censused configurations.

Coverage gaps now: 7x7 maximals of sizes 10-11 and 8x8 maximals of sizes 9-14 not enumerated. Status remains open.

## 2026-12-21 bounded advance (round 5, K2793)

New finite evidence (K2793): **ALL 7x7 maximal-safe rows (k=7..14) are now completely enumerated and censused for rho**, closing the remaining 7x7 size 10-11 gap. Zero-pruning C++20 bitboard DFS and an independent Rust implementation (zero shared code, i128 4x4 cofactor determinant, matching canonical SplitMix64 XOR/SUM digests and every rho/minb/tau/b/guard aggregate bit-for-bit) agree across all 179,810,350 safe subsets (`1,044,780` D4 orbits, `8,357,312` configurations). Newly closed rows:
- `k=10`: `593,210` orbits (`4,745,296` configs) — largest row on 7x7; **all `rho=1`** (`minb`: `{1:591850, 2:1360}`, `max_tau=4`, `max_b=11`).
- `k=11`: `266,479` orbits (`2,131,684` configs) — **`rho=2` first appears on 7x7** (`rho`: `{1:266426, 2:53}`, `412` configs, `0.0199%`; `minb`: `{1:251655, 2:14810, 3:14}`, `max_tau=4`, `max_b=12`).
All previously published 7x7 rows (`k=7,8,9,12,13,14`) are reproduced identically. Across ALL `8,357,312` maximal safe configurations on 7x7: `rho=1` has `1,044,182` orbits (`8,352,548` configs), `rho=2` has `598` orbits (`4,764` configs), and **`rho>=3` is absent (`0`)**. Python catalog-free bigint 4x4 determinant verification checked 606 unique witness configs (768 checks) ALL PASS.

Coverage gaps now: 8x8 maximals of sizes 9-14 not enumerated (and n>=9). Status remains open.

## 2026-12-28 bounded advance（非網羅探索）

n=8..15 の標準盤へ ρ≥3 を狙う貪欲安全拡張・焼き鈍し型探索を合計4,860,000反復（重複候補を含む）実施した。保存した記録95件は探索器と異なる整数4点行列式・厳密横断数再帰で独立検査し全PASS。ρ≥3 証人は未取得。各nの最良記録は全てρ=2で、τ=2空点数は n=8..15 で 7,3,5,3,5,5,5,9。特に11×11の20石証人（石ID `1,2,5,12,27,30,39,48,54,55,56,64,81,95,97,98,99,112,113,119`、ID=`x+n*y`）は101空点のうち98空点が τ≥3、残る3空点34,73,105はτ=2。全190二石削除対のうち183対では外部点合法化なし（残余g=0）、7対では外部点1個合法（残余g=2）を独立直接mexで確認した。n9証人は136対中119対がg=0、17対がg=2。

この結果は有限標本と接近証人であり、全極大の列挙でも ρ≥3 の不存在証明でもない。K0328の一様定数上界は引き続きopen。再現コード、座標・検査出力は [実験記録](../../experiments/rho3-search-20261228/README.md) を参照。
