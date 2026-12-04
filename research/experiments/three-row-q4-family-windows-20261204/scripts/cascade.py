# Extinction cascade: for EVERY translation family appearing in the m=19..23
# witness census (7- and 8-stone), compute the survival window and cross-check
# against the complete censuses: window(F) must predict EXACTLY the census
# members (no over-prediction at m=19..23, no missing).
import json
from analyze_families_lib import family_windows

D = json.load(open("witnesses_m19_m23.json"))
MS = [19, 20, 21, 22, 23]

# collect all families: shape -> {(m, size, a)} census membership
fam_members = {}
for mStr in map(str, MS):
    for sizeStr in ["7", "8"]:
        for w in D[mStr][sizeStr]:
            rows = [tuple(sorted(r)) for r in w]
            mn = min(min(r) for r in rows)
            sh = tuple(tuple(sorted(c - mn for c in r)) for r in rows)
            fam_members.setdefault(sh, set()).add((int(mStr), sizeStr, mn))

print(f"total translation families: {len(fam_members)}")
over_pred = []
under = []
for sh, members in fam_members.items():
    win = family_windows(sh, max_m=30)  # dict m -> [a..]
    for m in MS:
        predicted = {a for a in win.get(m, []) if 0 <= a}
        actual = {a for (mm, ss, a) in members if mm == m}
        if predicted - actual:
            over_pred.append((sh, m, sorted(predicted - actual)))
print("over-predictions (window says maximal but census lacks):", len(over_pred))
for t in over_pred[:10]: print("  OVER", t)

# also: every census member must be in its own window (sanity)
bad = 0
for sh, members in fam_members.items():
    win = family_windows(sh, max_m=30)
    for (m, ss, a) in members:
        if a not in win.get(m, []):
            bad += 1
            print("  UNDER", sh, m, ss, a)
print("census members not in own window:", bad)
