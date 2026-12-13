#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""分支別 mu2..mu7 閉形式の決定的抽出（d=2..70）。

各分支（k0 / m1 / m2 / m3 / kd・一般分支は対象外）について、各 mu_j の
d に対する値列を走査し、極大な d 区間ごとの線形公式 mu_j = slope*d + const
を抽出する（決定的アルゴリズム・例外は明示的行として残る）。
あわせて代表 d（=12, 可能なら 15）で各 mu_j の最小深さ witness の
W1 からの差分（removed/added）を記録し、値の実現構成の特定資料とする。
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from s0_minnorm_theorem import candidate, norm_of, blocks_of
from mu4_hierarchy_check import layers, mus_from_layers


def load(mu_path):
    table = {}
    for line in open(mu_path):
        p = line.rstrip("\n").split("\t")
        if p[0] == "d":
            continue
        d, k = int(p[0]), int(p[1])
        table[(d, k)] = [int(v) for v in p[4:10]]
    return table


def piecewise(ds, vs):
    """ds（昇順）上の vs の極大線形区間 [(d0, d1, slope, const), ...] を返す。"""
    out = []
    i = 0
    n = len(ds)
    while i < n:
        if i + 1 >= n:
            out.append((ds[i], ds[i], 0, vs[i]))
            break
        s = vs[i + 1] - vs[i]
        j = i + 1
        while j + 1 < n and vs[j + 1] - vs[j] == s:
            j += 1
        out.append((ds[i], ds[j], s, vs[i] - s * ds[i]))
        i = j
        if j == n - 1:
            break
    return out


def witness_diff(W1, X):
    R = sorted(t for t in W1 if t not in X)
    A = sorted(t for t in X if t not in W1)
    return R, A


def witness_for(Ps, target):
    for P in Ps:
        for X, inc in P.items():
            if inc == target:
                return X
    return None


def main():
    mu_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "mu_all_d70.tsv")
    table = load(mu_path)
    dmax = max(d for d, k in table)
    branches = {"k0": lambda d, k, dd: k == 0,
                "m1": lambda d, k, dd: min(k, 2 * dd - k) == 1 and k <= dd,
                "m2": lambda d, k, dd: min(k, 2 * dd - k) == 2 and k <= dd,
                "m3": lambda d, k, dd: min(k, 2 * dd - k) == 3 and k <= dd,
                "kd": lambda d, k, dd: k == dd}
    lines = []
    tsv = ["branch\tmu_j\td_from\td_to\tslope\tconst\tformula"]
    for bname, pred in branches.items():
        lines.append(f"===== branch {bname}")
        for j in range(6):
            ds, vs = [], []
            for d in range(2, dmax + 1):
                ks = [k for k in range(0, 2 * d + 1) if pred(d, k, d)]
                if not ks:
                    continue
                k = ks[0]
                ds.append(d)
                vs.append(table[(d, k)][j])
            pieces = piecewise(ds, vs)
            for (d0, d1, s, c) in pieces:
                if d0 == d1:
                    lines.append(f"  mu{j+2}: d={d0}: value {c} (isolated)")
                    tsv.append(f"{bname}\tmu{j+2}\t{d0}\t{d1}\t0\t{c}\t{c}")
                else:
                    lines.append(f"  mu{j+2}: d={d0}..{d1}: {s}*d{'+' if c >= 0 else ''}{c}")
                    tsv.append(f"{bname}\tmu{j+2}\t{d0}\t{d1}\t{s}\t{c}\t{s}*d+({c})")
        # representative witness diffs at d=12 (and d=15 if in range)
        for drep in (12, 15):
            ks = [k for k in range(0, 2 * drep + 1) if pred(drep, k, drep)]
            if not ks:
                continue
            k = ks[0]
            s0 = (drep - k) % (2 * drep)
            W, Ps = layers(drep, s0, depth=6)
            mus = mus_from_layers(Ps, jmax=7)
            W1 = tuple(candidate(drep, s0))
            lines.append(f"  -- witness diffs at d={drep} k={k} s0={s0} mus={mus}")
            for j, v in enumerate(mus):
                X = witness_for(Ps, v)
                if X is None:
                    continue
                R, A = witness_diff(W1, X)
                lines.append(f"    mu{j+2}={v}: R={R} A={A}")
    with open(os.path.join(HERE, "branch_formulas.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    with open(os.path.join(HERE, "branch_formulas.tsv"), "w") as f:
        f.write("\n".join(tsv) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
