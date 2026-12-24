#!/usr/bin/env python3
"""Debug the eta(Ztilde) factorization step by step."""
import sys
sys.path.insert(0, '.')
import oddq_norm_model as ONM
from oddq_census_q19 import apply_patch
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from anchor_full import extract

q = 7
r = extract(q)
F0 = ONM.GF4(q)
apply_patch(F0)
G = build_geometry(q, verbose=False)
M = G['M']; F = M['F']
g2 = M['g2']
ncls = r['ncls']; d = r['d']; h = r['h']
theta = F._pow(g2, q - 1)
omega = F._pow(g2, (q - 1) // 2)
Dg2 = (g2 - F.frob(g2)) % F.n
half = (q - 1) // 2

def eta(x):
    return F._pow(x, half)

def show(x, name):
    a, b = None, None
    # split
    xq = F.frob(x)
    bb = F.mul((x - xq) % F.n, F.inv(Dg2))
    aa = (x - F.mul(bb, g2)) % F.n
    print(f"  {name}: gfq_part={aa % q} k_part={bb % q}")

# pick a failing (c,Q): c=0, Q=1 (if sec)
for (c, Q) in [(0, 1), (0, 2), (1, 3)]:
    u = (Q - c) % (q + 1); u2 = (d - c - Q) % (q + 1)
    if u == 0 or u2 == 0:
        print(f"({c},{Q}): tangent, skip"); continue
    gc = F._pow(g2, c); gd = F._pow(g2, d)
    gc2 = F.mul(gc, gc); gc4 = F.mul(gc2, gc2)
    th3c = F._pow(theta, (3 * c) % (q + 1))
    t1 = F._pow(theta, u); t2 = F._pow(theta, u2)
    psi = F.mul((1 % q - t1) % F.n, (1 % q - t2) % F.n)
    D2 = F.mul(Dg2, Dg2)
    Zt_val = F.mul(F.mul(F.mul(gc4, th3c), psi), F.mul(gd, F.inv(D2)))
    # eta of each factor
    e_gc4 = eta(gc4); e_th3c = eta(th3c); e_psi = eta(psi)
    e_gd = eta(gd); e_D2 = eta(F.inv(D2))
    prod = F.mul(F.mul(F.mul(e_gc4, e_th3c), e_psi), F.mul(e_gd, e_D2))
    eZ = eta(Zt_val)
    # formula: (-1)^c * eps(u)*eps(u2)
    eps_u = F.mul(eta((1 % q - t1) % F.n), F._pow(omega, (u - h) % (2 * (q + 1))))
    eps_u2 = F.mul(eta((1 % q - t2) % F.n), F._pow(omega, (u2 - h) % (2 * (q + 1))))
    sgn = F._pow(q - 1, c)  # (-1)^c as field elt: q-1 represents -1
    formula = F.mul(F.mul(sgn, eps_u), eps_u2)
    print(f"(c={c},Q={Q}) u={u} u2={u2}:")
    show(e_gc4, "eta(gc^4)"); show(e_th3c, "eta(theta^3c)"); show(e_psi, "eta(psi)")
    show(e_gd, "eta(gd)"); show(e_D2, "eta(D^-2)")
    show(prod, "product"); show(eZ, "eta(Zt) direct"); show(formula, "formula (-1)^c eps eps")
    # expected eta(gc4)=theta^2c, eta(th3c)=(-1)^c theta^-3c
    show(F._pow(theta, 2 * c % (q + 1)), "  expect theta^2c")
    show(F.mul(sgn, F._pow(theta, (-3 * c) % (q + 1))), "  expect (-1)^c theta^-3c")
    # eta(psi) expected: eps(u)eps(u2) * omega^{2h-u-u2} = eps eps * (-1)*omega^{-(u+u2)}
    show(F.mul(F.mul(eps_u, eps_u2), F.mul(F._pow(q - 1, 1), F._pow(omega, (-(u + u2)) % (2 * (q + 1))))), "  expect eta(psi) via eps")
