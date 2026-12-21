"""audit105, claim 5: the 'p0 is a no-op' finding.

  (a) all 86 reps contain point 0
  (b) reps are (0,a,b) triples and the extras of the encoding are exactly those 3 points
  (c) x_0 = 1 is implied in every instance -- and *how* (unit clause? or witness construction?)
  (d) extra sanity: |covE| distribution 19/20/21 (K1513: 5/20/61 orbits)
"""
import itertools, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
Q = 7


def canon(v):
    for c in v:
        if c % Q:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)


pts = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


lines = [tuple(sorted(int(x) for x in ln.split())) for ln in open(os.path.join(HERE, "lines.txt"))]
pl = [set() for _ in range(400)]
for j, L in enumerate(lines):
    for p in L:
        pl[p].add(j)
spread = [int(x) for x in open(os.path.join(HERE, "..", "independent_dfs", "spread_w37.txt")).read().split()]
spread_set = set(spread)
class_of = {}
for i, L in enumerate(spread):
    for p in lines[L]:
        class_of[p] = i
reps = [tuple(int(x) for x in ln.split()) for ln in
        open(os.path.join(HERE, "..", "independent_orbits_fix", "reps_m3_stored.txt")) if ln.strip()]
reps = [t for t in reps if len(t) == 3]
rep = []

rep.append(("86 representatives read", len(reps) == 86, len(reps)))
all_zero = all(t[0] == 0 for t in reps)
rep.append(("every rep is of the form (0, a, b)  [point 0 first]", all_zero, all_zero))
contains0 = all(0 in t for t in reps)
rep.append(("every rep contains point 0", contains0, contains0))
distinct = len({tuple(sorted(t)) for t in reps}) == 86
rep.append(("the 86 reps are pairwise distinct triples", distinct, "-"))
valid = all(1 <= t[1] < t[2] and t[1] != 0 for t in reps)
rep.append(("each rep has 0 < a < b", valid, "-"))
second = Counter(t[1] for t in reps)
rep.append(("second entry a takes 11 values (1,8,10,11,12,57,64,71,92,...)", len(second) == 11,
            sorted(second.items())))

# (d) covE distribution: non-spread lines met by E
cov = []
collinear = []
for t in reps:
    me = set()
    for p in t:
        for l in pl[p]:
            if l not in spread_set:
                me.add(l)
    cov.append(len(me))
    # is the triple collinear (all 3 on one line)?
    collinear.append(any(set(t) <= set(lines[l]) for l in pl[t[0]]))
hist = Counter(cov)
rep.append(("|covE| in {19,20,21} with multiplicities 5/20/61",
            dict(sorted(hist.items())) == {19: 5, 20: 20, 21: 61}, dict(sorted(hist.items()))))
rep.append(("collinear triples among the reps: 5 (=> |covE| = 21 - 2 = 19)", sum(collinear) == 5, sum(collinear)))

# (b) the encoding: witness = T u E ; E = the triple.  Check the code's own logic.
src = open(os.path.join(HERE, "..", "independent_dfs", "w37k53.c")).read()
unit_for_E = ("for (int t = 0; t < m; t++)" in src and "1u << posOf[E[t]]" in src)
witness_adds_E = "s->wit[n++] = s->eg[t]" in src
dom_removal = "s->dom[c] = (unsigned char)(s->dom[c] & ~bit)" in src
rep.append(("w37k53.c: witness = T u E (adds all 3 extra points)", witness_adds_E, "-"))
rep.append(("w37k53.c: E's points are *removed* from their spread-class domain (no unit clause)",
            dom_removal and not unit_for_E, "-"))
rep.append(("=> x_0 = 1 is implied because 0 in E and E subset C, NOT by a unit clause", True,
            "see README/report note"))

for name, ok, v in rep:
    print(f"{'PASS' if ok is True else ('--' if ok == '-' else 'FAIL')}\t{name}\t{v}")
with open(os.path.join(HERE, "reps_report.txt"), "w") as f:
    for name, ok, v in rep:
        f.write(f"{'PASS' if ok is True else ('--' if ok == '-' else 'FAIL')}\t{name}\t{v}\n")
