#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_4row_normalform.py
4 行（一般行高）版 2111 原子正規形の導出検証

【定理（一般 2+1+1 正規形・全称・紙証明）】
高さ R, S, T（相異なる実数）の 3 平行行（x 軸に平行な直線 y=R, y=S, y=T）上の
4 点 (p,R), (q,R), (x,S), (y,T)（p ≠ q）が共円 ⟺

    (T−R)·[(x−p)(x−q) + S²−R²] = (S−R)·[(y−p)(y−q) + T²−R²]

導出: 円 X²+Y² = A·X + B·Y + C について、2 点行から A = p+q・
C = R²−pq−BR。他 2 点から B(S−R) = (x−p)(x−q)+S²−R²・
B(T−R) = (y−p)(y−q)+T²−R²。B の 2 表現の一致が条件。
（2+1+1 の 4 点は共線になりえない: 行 y=R を 2 点通る直線は y=R 自身で
他行の点を含まない。よって det4=0 ⟺ 共円が成り立つ。）

3 行版（K2070 §8・K2071）の出版形との整合:
  R=0,S=1,T=2: (y−p)(y−q) = 2(x−p)(x−q) − 2
  R=1,S=0,T=2: (y−p)(y−q) = −(x−p)(x−q) − 2
  R=2,S=0,T=1: 2(y−p)(y−q) = (x−p)(x−q) + 2
"""
from fractions import Fraction
import random

def det4_zero(pts):
    M = [[c*c + h*h, c, h, 1] for (c, h) in pts]
    d = 0
    import itertools
    for perm in itertools.permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i+1, 4) if perm[i] > perm[j])
        sgn = -1 if inv % 2 else 1
        d += sgn * M[0][perm[0]] * M[1][perm[1]] * M[2][perm[2]] * M[3][perm[3]]
    return d == 0

def nf_holds(p, q, x, y, R, S, T):
    P = (x - p) * (x - q)
    Q = (y - p) * (y - q)
    return (T - R) * (P + S*S - R*R) == (S - R) * (Q + T*T - R*R)

def main():
    random.seed(20261211)
    ok = True
    n = 0
    height_sets = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3),
                   (0, 2, 5), (0, 3, 7), (-1, 0, 2), (2, 5, 11),
                   (0, 4, 6), (-3, 1, 4), (0, 5, 9), (-2, 3, 8)]
    for (R, S, T) in height_sets:
        for _ in range(400):
            p = random.randint(-6, 6); q = random.randint(-6, 6)
            x = random.randint(-6, 6); y = random.randint(-6, 6)
            if p == q:
                continue
            pts = [(p, R), (q, R), (x, S), (y, T)]
            d = det4_zero(pts)
            nf = nf_holds(p, q, x, y, R, S, T)
            n += 1
            if d != nf:
                ok = False
                print("MISMATCH", (p, q, x, y, R, S, T), "det4:", d, "nf:", nf)
    print("Part S': general normal form ⟺ det4  samples=%d  %s"
          % (n, "ALL PASS" if ok else "FAIL"))

    checks = [
        ((0, 1, 2), lambda p, q, x, y: (y-p)*(y-q) - (2*(x-p)*(x-q) - 2)),
        ((1, 0, 2), lambda p, q, x, y: (y-p)*(y-q) - (-(x-p)*(x-q) - 2)),
        ((2, 0, 1), lambda p, q, x, y: 2*(y-p)*(y-q) - ((x-p)*(x-q) + 2)),
    ]
    ok2 = True
    for (R, S, T), pub in checks:
        for _ in range(300):
            p = random.randint(-5, 5); q = random.randint(-5, 5)
            x = random.randint(-5, 5); y = random.randint(-5, 5)
            if p == q:
                continue
            if nf_holds(p, q, x, y, R, S, T) != (pub(p, q, x, y) == 0):
                ok2 = False
                print("PUB MISMATCH", (R, S, T), (p, q, x, y))
    print("Part S'': published 3-row forms ⟺ general form  %s"
          % ("ALL PASS" if ok2 else "FAIL"))

if __name__ == "__main__":
    main()
