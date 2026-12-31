---
id: K8284
title: "K_min(m) = min(maxprime(2m), maxprime(2m+1)) − 1: mult m のパターン最小最大指数の閉形式"
kind: proposition
status: proved
topics: [three-row-q4, mult, pattern, number-theory, kmin]
aliases: [kmin-closed-form, kmin-spectrum]
relations:
  - {type: generalizes, target: K8270, note: "achievability 閾値 (K_min<=4 ⟺ 非強制) を全 m の厳密な K_min スペクトルへ一般化"}
  - {type: depends_on, target: K8269, note: "mult 閉形式 mult=(D-S)/2 とパターン構造 (D=prod(f_i+1)、S=1 iff 全 f_i 偶)"}
  - {type: related, target: K8281, note: "census 1e9 の mult 集合との整合 (K_min=4 クラスの特定に使用)"}
artifacts:
  - {path: research/experiments/three-row-q4-scan4-1e10-20261231/scripts/kmin_check.js, role: verification-code, note: "patternsOf との全数比較 (m<=1000) と K8270 K 値の交叉検証"}
  - {path: research/experiments/three-row-q4-scan4-1e10-20261231/output/kmin_check_output.txt, role: output, note: "0 mismatch の実行記録"}
date: 2026-12-31
---

# K_min の閉形式

## 命題 (全称、証明済み)

3 行 q=4 固定幅ゲーム (comp2) の mult 値 m の**パターン理論的最小最大指数**を

K_min(m) := min { max f_i : パターン {f_i} が mult m を実現 }

と定義する (S=0/S=1 両側のパターン全体で取る最小)。このとき任意の m >= 1 で

**K_min(m) = min( maxprime(2m), maxprime(2m+1) ) − 1**

が成り立つ。ここで maxprime(n) は n の最大素因子 (n >= 2)。

## 証明

K8269 により mult m のパターンは D = prod(f_i+1) ∈ {2m, 2m+1}、
S = 1 iff 全 f_i 偶 (そのとき全 f_i+1 は奇数 >= 3) に対応する:

1. **S=0 パターン ⟺ 2m の因子分解** (各因子 f_i+1 >= 2)。S=1 パターン ⟺ 2m+1 の奇因子分解 (各因子 f_i+1 >= 3, 奇)。
2. **細分単調性**: 因子分解中の因子 c = ab (a, b >= 2) は a, b へ置き換えられ、max(a,b) <= c/2 < c。よって任意の因子分解から素因数分解へ段階的に細分すると max factor は狭義に減少する (自明な因子 1 はパターンに出ない)。したがって各 D の max factor の最小値は素因数分解で達成され、その値は maxprime(D)。
3. f_i = (因子) − 1 より K^S0(m) = maxprime(2m) − 1、K^S1(m) = maxprime(2m+1) − 1 (2m+1 >= 3 は奇、m = 1 でも 2m = 2 から K^S0 = 1)。K_min は両側の最小。

## 系

- **系1**: K_min(m) <= 4 ⟺ 2m が 5-smooth または 2m+1 = 3^a 5^b。
  (K8270 の achievability 分類「f <= 5 で実現可能」の閉形式的言い換え。)
- **系2**: K_min は 3 も 5 も取らない (maxprime = 4, 6 は不可能)。
  値域は {1, 2, 4} ∪ {p − 1 : p 素数, p >= 7}。
- **系3**: K_min(m) = 1 ⟺ m が 2 冪。K_min(m) = 4 ⟺
  [maxprime(2m) = 5 かつ maxprime(2m+1) >= 5] または
  [maxprime(2m+1) = 5 かつ maxprime(2m) >= 5]。
  m <= 200 では 27 個: {5,7,10,15,20,22,25,30,37,45,50,60,62,67,75,80,90,
  100,112,120,125,135,150,160,180,187,200}。

## 検証 (独立計算との一致)

`kmin_check.js` (scan4 kit): K8270 kit の `patternsOf` によるパターン完全列挙
(定義通りの K_min) と閉形式が m <= 1000 で 0 mismatch。K8270 が出版した
forced 60 mult (<= 100) の K 値と 60/60 一致。isAchievableF5(m) ⟺
K_min(m) <= 4 が m <= 1000 で 0 mismatch。

## 限界

- K_min はパターン理論的な値 (achievability) であり、実際の span の初出
  (first occurrence) とは区別される (初出 >= K_min は自明、等号は一般に偽)。
- S=1 パターンの実際の実現は s=1 と Pell member のみ (K8274/K8277) という
  制約は本命題と独立であり、不在・初出の主張では両方を併用する必要がある。
