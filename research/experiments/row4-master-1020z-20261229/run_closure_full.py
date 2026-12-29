import itertools, collections, random, time
from engine import partitions
from closure import closure_check
from law4 import law4
from closure import children

def refined_sig(X):
    f = law4(X)
    ch = []
    for Y, sh in children(X):
        g = law4(Y)
        eff = (g[1] - sh) if g[0] == "P" else None
        ch.append((g[0], eff))
    return (f[0], f[1] if f[0]=="P" else None, tuple(sorted(ch)))

# --- Run 1: exhaustive s<=36, k<=6 ---
t0 = time.time()
chk = 0; fails = []
sigs1 = set()
for s in range(1, 37):
    for X in partitions(s):
        if len(X) > 6: continue
        ok, bad, ymax = closure_check(X)
        chk += 1
        sigs1.add(refined_sig(X))
        if not ok:
            fails.append((X, bad[:2]))
print("RUN1 s<=36 k<=6: checked", chk, "fails", len(fails), "sigs", len(sigs1), "time %.1fs" % (time.time()-t0))
for X,b in fails[:10]: print("  FAIL", X, b)

# --- Run 2: interior M x patterns ---
def multisets(n, vals):
    return list(itertools.combinations_with_replacement(sorted(vals, reverse=True), n))

sigs2 = set(); chk2 = 0; fails2 = []
for M in (30, 31):
    for k in range(1, 7):
        if k == 1:
            cands = [(M,)]
        else:
            cands = [tuple(sorted((M,)+r, reverse=True)) for r in multisets(k-1, (1,2,3,4,5,M))]
        for X in cands:
            ok, bad, ymax = closure_check(X)
            chk2 += 1
            sigs2.add(refined_sig(X))
            if not ok:
                fails2.append((X, bad[:2]))
print("RUN2 interior: checked", chk2, "fails", len(fails2), "sigs", len(sigs2))
for X,b in fails2[:10]: print("  FAIL", X, b)

# --- Run 3: stability at larger M (subset) ---
random.seed(1)
pats = []
for k in range(2, 7):
    pats += [r for r in multisets(k-1, (1,2,3,4,5,9))]
random.shuffle(pats); pats = pats[:120]
sigs3 = set(); chk3 = 0; fails3 = []
for M in (40, 41, 50, 51):
    for r in pats:
        X = tuple(sorted((M,)+r, reverse=True))
        ok, bad, ymax = closure_check(X)
        chk3 += 1
        sigs3.add(refined_sig(X))
        if not ok:
            fails3.append((X, bad[:2]))
print("RUN3 stability: checked", chk3, "fails", len(fails3), "sigs", len(sigs3))
for X,b in fails3[:10]: print("  FAIL", X, b)
new = sigs3 - sigs1 - sigs2
print("signatures in RUN3 not in RUN1+RUN2:", len(new))
for s_ in list(new)[:10]: print("   new sig:", s_)
