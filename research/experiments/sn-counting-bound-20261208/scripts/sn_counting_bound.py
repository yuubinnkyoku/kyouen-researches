#!/usr/bin/env python3
"""sn_counting_bound.py — 極大安全集合の3点組被覆計数下界（全称）の機械検証。

定理A（k=4全称排除）: n>=7 で n^2-4 <= 4(2n-3) が不成立（曲線サイズの自明上界
  直線<=n・円<=2n（各横行と高々2点）のみを使用）。
定理C（一般必要条件）: k>=4 の極大安全集合には n^2-k <= C(k,3)(2n-3) が必要。
  下界関数 LB(n) = min{k>=4 : n^2-k <= C(k,3)(2n-3)}、n側上限
  n_max(k) = C(k,3) + sqrt(C(k,3)^2 - 3C(k,3) + k)。

検査:
  1. k=4境界: n<=6 で必要条件成立・n>=7 で不成立（整数 n=3..20 で確認）。
  2. LB(n) 表（n=3..1000）と n_max(k) 境界（k=4..20）。
  3. 既知 s_n（s_3..s_9 = 5,5,5,6,7,8,9: K1916/K0032/K0033）>= LB(n) の整合。
  4. 既知の非空行18行（n3k5..n7k9）がすべて必要条件を満たすこと
     （必要条件は空行の証明であって非空行の存在と矛盾してはならない）。
  5. 漸近: LB(10^6) と (3n)^(1/3) の比較。
"""
import json
import math
from math import comb, sqrt

def necessary_condition(n, k):
    """3点組被覆必要条件: n^2-k <= C(k,3)(2n-3)。k<4 は3点組なしで被覆不能（恒偽）。"""
    if k < 4:
        return False
    return n * n - k <= comb(k, 3) * (2 * n - 3)

def LB(n):
    for k in range(4, 10 * n + 100):
        if necessary_condition(n, k):
            return k
    return None

def n_max(k):
    c = comb(k, 3)
    return c + math.sqrt(c * c - 3 * c + k)

checks = {}

# 1. k=4 境界
k4 = {}
for n in range(3, 21):
    k4[n] = necessary_condition(n, 4)
checks['k4_necessary_condition_by_n'] = k4
checks['k4_excluded_for_all_n_ge_7'] = all(not k4[n] for n in range(7, 21))
checks['k4_holds_for_n_le_6'] = all(k4[n] for n in range(3, 7))
checks['k4_threshold_4_plus_2sqrt2'] = 4 + 2 * sqrt(2)

# 2. LB表・n_max境界
lb_table = {}
for n in range(3, 1001):
    lb_table[n] = LB(n)
checks['LB_table_n3_to_1000'] = lb_table
nmax = {k: n_max(k) for k in range(4, 21)}
checks['n_max_by_k'] = nmax
# LB段差の境界検証: LB(n)=k ⟺ n_max(k-1) < n <= n_max(k)
step_ok = True
for n in range(3, 1001):
    k = lb_table[n]
    lo = n_max(k - 1) if k > 4 else 0.0
    if not (lo < n <= n_max(k)):
        step_ok = False
checks['LB_step_boundaries_consistent'] = step_ok

# 3. 既知 s_n との整合
known_sn = {3: 5, 4: 5, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9}
checks['known_sn'] = known_sn
checks['known_sn_ge_LB_all'] = all(known_sn[n] >= lb_table[n] for n in known_sn)

# 4. 既知非空行がすべて必要条件を満たす
known_nonempty_rows = [
    (3, 5), (4, 5), (4, 6), (4, 7), (5, 5), (5, 6), (5, 7), (5, 8), (5, 9),
    (6, 6), (6, 7), (6, 8), (6, 9), (6, 10), (6, 11), (7, 7), (7, 8), (7, 9),
]
checks['known_nonempty_rows_all_satisfy_necessary_condition'] = all(
    necessary_condition(n, k) for (n, k) in known_nonempty_rows)

# 5. 漸近
checks['LB_1e6'] = LB(10**6)
checks['asymptotic_3n_third_root_1e6'] = (3 * 10**6) ** (1.0 / 3.0)

# 全体判定
all_pass = (checks['k4_excluded_for_all_n_ge_7'] and checks['k4_holds_for_n_le_6']
            and checks['LB_step_boundaries_consistent'] and checks['known_sn_ge_LB_all']
            and checks['known_nonempty_rows_all_satisfy_necessary_condition'])
result = {
    'theorem_A_k4_universal_exclusion': {
        'statement': 'no maximal safe 4-set on n x n for n >= 7 (curve size bound: line <= n, circle <= 2n)',
        'k4_necessary_condition_holds_iff_n_le_6': checks['k4_holds_for_n_le_6'],
        'excluded_n_ge_7': checks['k4_excluded_for_all_n_ge_7'],
        'threshold': 4 + 2 * sqrt(2),
    },
    'theorem_C_necessary_condition': 'n^2 - k <= C(k,3)(2n-3) for any maximal safe k-set (k>=4) on n x n, n>=3',
    'LB_definition': 'LB(n) = min{k>=4 : n^2-k <= C(k,3)(2n-3)}; s_n >= LB(n) for all n>=3',
    'n_max_by_k': {str(k): nmax[k] for k in nmax},
    'LB_selected': {str(n): lb_table[n] for n in [3, 6, 7, 18, 19, 38, 39, 68, 69, 110, 111, 166, 167, 238, 239, 328, 500, 1000]},
    'known_sn_consistency': 's_3..s_9 = 5,5,5,6,7,8,9 all >= LB(n): ' + str(checks['known_sn_ge_LB_all']),
    'known_nonempty_rows_check': checks['known_nonempty_rows_all_satisfy_necessary_condition'],
    'asymptotic': {'LB_1e6': checks['LB_1e6'], 'third_root_3n_1e6': checks['asymptotic_3n_third_root_1e6']},
    'ALL_CHECKS_PASS': bool(all_pass),
}

with open(__file__.replace('scripts/', 'output/').replace('.py', '.json'), 'w') as f:
    json.dump(result, f, indent=1)
print(json.dumps(result, indent=1))
