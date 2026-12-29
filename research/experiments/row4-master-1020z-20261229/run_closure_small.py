from engine import partitions
from closure import closure_check

bad_total = 0; chk = 0
fails = []
for s in range(1, 27):
    for X in partitions(s):
        k = len(X)
        if k > 6:
            continue
        ok, bad, ymax = closure_check(X)
        chk += 1
        if not ok:
            bad_total += 1
            fails.append((X, bad[:2]))
print("k<=6 comps closure-checked s<=26:", chk, "fail:", bad_total)
for X, b in fails[:30]:
    print("FAIL", X, b)
