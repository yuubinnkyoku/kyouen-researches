#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
骨格定理 (fixednorm_skeleton) と census (fixednorm_census) の系統的交差検証。

骨格定理: G_3(s0,c) は n >= n0 で s(n) = 2n+1 - D_infty。
各ゲームについて n in {n0, n0+1} で census（完全列挙）による直接確認を行う。
あわせて各 s 値に定理B 2n+1 <= k + 2*C(k,4)/5 が成り立つことを検査する。

すべての census は有限完全列挙（枝刈りDFS・対として naive 全数列挙とも一致済み）。
"""
import json
import sys
import time

import fixednorm_census as fc
import fixednorm_skeleton as fs


def theoremB_ok(n, s, d=3):
    if s is None:
        return True
    rhs = s + 2 * fc.comb(s, 2 * d - 2) / (2 * d - 1)
    return 2 * n + 1 <= rhs + 1e-9


def main():
    skeleton_file = sys.argv[1] if len(sys.argv) > 1 else 'skeleton_results.json'
    with open(skeleton_file) as f:
        games = json.load(f)
    lines = []
    fails = 0
    nchecked = 0
    for g in games:
        s0, c, dinf, n0 = g['s0'], g['c'], g['D_infty'], g['n0']
        if dinf == 0:
            # rigid: 禁止集合なし => s(n)=2n+1 は自明 (census 不要)
            lines.append(f"G3({s0},{c}): D_inf=0 rigid, s(n)=2n+1 (trivial, skipped)")
            continue
        for n in (n0, n0 + 1):
            t0 = time.time()
            s, wm, _ = fc.census_s(n, 3, s0, c)
            dt = time.time() - t0
            pred = 2 * n + 1 - dinf
            ok = (s == pred)
            b_ok = theoremB_ok(n, s)
            fails += 0 if (ok and b_ok) else 1
            nchecked += 1
            lines.append(
                f"G3({s0},{c}) n={n}: census s={s} skeleton-predict={pred} "
                f"theoremB={'OK' if b_ok else 'VIOLATION'} ({dt:.1f}s) "
                f"{'OK' if ok and b_ok else 'MISMATCH'}")
    print('\n'.join(lines))
    print(f"# crosscheck: games={len(games)} census_points={nchecked} "
          f"fails={fails} " + ("ALL PASS" if fails == 0 else "FAIL"))
    with open('crosscheck_results.json', 'w') as f:
        json.dump({'lines': lines, 'fails': fails, 'census_points': nchecked}, f, indent=1)


if __name__ == '__main__':
    main()
