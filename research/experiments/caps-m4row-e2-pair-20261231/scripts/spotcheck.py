#!/usr/bin/env python3
"""spotcheck.py — independent product-form verification of the e-scan
boundaries (Num_prod, no constructor): Num(a, e, 2) >= 0 and Num(a, e+1, 2) < 0."""
import json

def prodr(xs):
    r = 1
    for x in xs: r *= x
    return r

def Num_prod(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = ((t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3)))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

# boundaries to check: (a, e) pairs from the scans
checks = [(60, 142), (61, 144), (62, 147), (63, 149), (64, 152),
          (65, 154), (66, 157), (67, 159), (68, 162), (69, 164),
          (70, 167), (71, 169), (72, 171)]
out = []
fail = 0
for (a, e) in checks:
    v_at = Num_prod(a, e, 2)
    v_after = Num_prod(a, e + 1, 2)
    ok = (v_at >= 0) and (v_after < 0)
    if not ok:
        fail += 1
        print(f"SPOTCHECK FAIL a={a} e={e}: Num(e)={v_at} Num(e+1)={v_after}")
    out.append({"a": a, "e": e, "num_at_e_nonneg": v_at >= 0,
                "num_at_e_plus_1_negative": v_after < 0,
                "digits_at_e": len(str(abs(v_at)))})
    # also verify the e(3) boundaries for a=63,64,68,69
for (a, e) in [(63, 394), (64, 400), (68, 426), (69, 432)]:
    v_at = Num_prod(a, e, 3)
    v_after = Num_prod(a, e + 1, 3)
    ok = (v_at >= 0) and (v_after < 0)
    if not ok:
        fail += 1
        print(f"SPOTCHECK FAIL e3 a={a} e={e}")
    out.append({"a": a, "e3": e, "num_at_e_nonneg": v_at >= 0,
                "num_at_e_plus_1_negative": v_after < 0})
print(f"spotcheck: {len(out)} boundaries, {fail} failures")
with open(__file__.replace("scripts/spotcheck.py", "output/spotcheck.json"), "w") as f:
    json.dump(out, f, indent=1)
