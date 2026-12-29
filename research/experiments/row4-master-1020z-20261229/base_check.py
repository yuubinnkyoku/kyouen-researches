"""Base agreement: for every comp X and y>=0 with y+B(X)-4 == 0 (z=0),
the engine returns 0 by definition; check law4(X) value at y is 0."""
from law4 import law4, form_vals
ok = True
for X in [(), (1,), (2,), (1,1), (3,), (2,1), (4,)]:
    B = sum(X) + len(X) - 1
    y0 = 4 - B
    if y0 < 0:
        continue
    f = law4(X)
    sig = sum(X) % 2
    v = form_vals(f, sig, y0)[y0]
    print("base comp", X, "y0=", y0, "law value:", v, "OK" if v == 0 else "MISMATCH")
    ok = ok and (v == 0)
print("BASE AGREEMENT:", "ALL OK" if ok else "FAIL")
