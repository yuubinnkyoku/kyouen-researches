#!/usr/bin/env python3
"""dim_maximal_dfs_exact.py — dim_maximal_dfs.py の Fraction 厳密述語版。

dim_maximal_dfs.forbidden_quad（浮動小数点含み・引数順依存）を
check_quads_exact.forbidden_exact（Fraction 厳密）に差し替えて
maximal_census を実行する。(2,3,4) など浮動小数点慣例が境界ケースを
落とす箱の正確な族向け。出力は /tmp/maximal_exact_a_b_c.json。

使い方: python3 dim_maximal_dfs_exact.py a b c
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dim_maximal_dfs
from check_quads_exact import forbidden_exact
dim_maximal_dfs.forbidden_quad = forbidden_exact  # call-time lookup

if __name__ == '__main__':
    a, b, c = map(int, sys.argv[1:4])
    res = dim_maximal_dfs.maximal_census(a, b, c)
    out = f'/tmp/maximal_exact_{a}_{b}_{c}.json'
    with open(out, 'w') as f:
        json.dump(res, f, indent=1)
    print(out, json.dumps({k: res[k] for k in ['points', 'forbidden_quads', 'dfs_nodes', 'maximal_sizes', 's', 'capacity']}))
