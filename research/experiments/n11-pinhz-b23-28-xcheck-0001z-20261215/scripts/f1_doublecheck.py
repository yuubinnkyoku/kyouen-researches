#!/usr/bin/env python3
"""f1_doublecheck.py <repo-root> -- node-exact comparison of the
double-measured rows r19133 / r52025 between the 1530z kit
(n11-pinhorizon-side-1530z-20261214) and the b16 kit
(n11-pinhorizon16-side-1915z-20261214), finding F1 of the 0001z
third-party xcheck. Fields 4-8 for gate, fields 3-8,10- for third
(wallS excluded), per the series convention."""
import sys, os
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
E = os.path.join(ROOT, "research/experiments")
A = os.path.join(E, "n11-pinhorizon-side-1530z-20261214/output")
B = os.path.join(E, "n11-pinhorizon16-side-1915z-20261214/output")
def core_third(line):
    f = line.strip().split(",")
    return f[2:8] + f[9:]
checks = 0; bad = []
def CK(c, l):
    global checks; checks += 1
    if not c: bad.append(l)
for row in ["r19133", "r52025"]:
    ga = open(f"{A}/{row}.gate.fields4-8").read().strip()
    gb = open(f"{B}/{row}.gate.fields4-8").read().strip()
    CK(ga == gb, f"{row}: gate.fields4-8 identical ({ga} vs {gb})")
    for pp in range(1, 5):
        la = [l for l in open(f"{A}/{row}.15000000.pp{pp}.out") if l.startswith("replay,")][0].strip().split(",")
        lb = [l for l in open(f"{B}/{row}.15000000.pp{pp}.out") if l.startswith("replay,")][0].strip().split(",")
        CK(la[3:8] == lb[3:8], f"{row}: pp{pp} fields4-8 identical")
    ta = core_third(open(f"{A}/{row}.third.A.15000000").read())
    tb = core_third(open(f"{B}/{row}.third.A.15000000").read())
    tbb = core_third(open(f"{B}/{row}.third.B.15000000").read())
    CK(ta == tb, f"{row}: third.A core identical across kits")
    CK(ta == tbb, f"{row}: b16 third A/B pair-identical")
    CK(open(f"{A}/{row}.done").read().split() == open(f"{B}/{row}.done").read().split(),
       f"{row}: done markers identical")
    CK(open(f"{A}/{row}.third.done").read().split() == open(f"{B}/{row}.third.done").read().split(),
       f"{row}: third.done markers identical")
print(f"F1_DOUBLECHECK_OK checks={checks} BAD={len(bad)}")
for x in bad: print("BAD", x)
sys.exit(1 if bad else 0)
