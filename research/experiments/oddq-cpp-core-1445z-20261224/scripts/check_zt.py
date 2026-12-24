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
d = r['d']
theta = F._pow(g2, q - 1)
Dg2 = (g2 - F.frob(g2)) % F.n
for (c, Q) in [(0, 1), (0, 2), (1, 3)]:
    u = (Q - c) % (q + 1); u2 = (d - c - Q) % (q + 1)
    gc = F._pow(g2, c); gd = F._pow(g2, d)
    gc2 = F.mul(gc, gc); gc4 = F.mul(gc2, gc2)
    th3c = F._pow(theta, (3 * c) % (q + 1))
    t1 = F._pow(theta, u); t2 = F._pow(theta, u2)
    psi = F.mul((1 % q - t1) % F.n, (1 % q - t2) % F.n)
    D2 = F.mul(Dg2, Dg2)
    Zt_val = F.mul(F.mul(F.mul(gc4, th3c), psi), F.mul(gd, F.inv(D2)))
    # split
    xq = F.frob(Zt_val)
    bb = F.mul((Zt_val - xq) % F.n, F.inv(Dg2))
    aa = (Zt_val - F.mul(bb, g2)) % F.n
    print(f"(c={c},Q={Q}): my Zt_val split=({aa % q},{bb % q}) | extract Zt={r['Zt'][f'{c}|{Q}']}")
