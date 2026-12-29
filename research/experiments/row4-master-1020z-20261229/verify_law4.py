import pickle
from engine import partitions
from rowengine import row
from law4 import law4, form_vals, Lam

SMAX = 24
bad = 0; chk = 0; badlist = []
for s in range(1, SMAX+1):
    for X in partitions(s):
        f = law4(X)
        if f[0] == "P":
            ymax = min(f[1] + 3, 40)
        else:
            ymax = 12
        sig = s % 2
        vals = [row(4, X, y) for y in range(0, max(ymax, 10)+1)]
        lv = form_vals(f, sig, max(ymax, 10))
        chk += 1
        if vals != lv:
            bad += 1
            badlist.append((X, f, vals[:18], lv[:18]))
print("comps checked:", chk, "bad:", bad)
for b in badlist[:40]:
    print("BAD", b[0], "law:", b[1], "engine:", b[2], "lawvals:", b[3])
