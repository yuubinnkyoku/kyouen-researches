import json
from analyze_families_lib import family_windows

D = json.load(open("witnesses_m19_m23.json"))
MS = [19, 20, 21, 22, 23]
fam_members = {}
for mStr in map(str, MS):
    for sizeStr in ["7", "8"]:
        for w in D[mStr][sizeStr]:
            rows = [tuple(sorted(r)) for r in w]
            mn = min(min(r) for r in rows)
            sh = tuple(tuple(sorted(c - mn for c in r)) for r in rows)
            fam_members.setdefault(sh, set()).add((int(mStr), mn))

stats = {}
reach = {}
for sh in fam_members:
    win = family_windows(sh, max_m=30)
    maxm = max(win.keys()) if win else 0
    reach.setdefault(maxm, []).append(sh)
    for m in MS:
        if win.get(m):
            stats.setdefault(m, set()).add(sh)

print("families with window covering m (from the 478 census families):")
for m in MS:
    print(f"  m={m}: {len(stats.get(m, set()))} families")
print("\nmax window-m distribution (terminal width of each family):")
for mm in sorted(reach):
    print(f"  dies at m={mm} (window max {mm}): {len(reach[mm])} families")
print("\nfamilies reaching m=23:")
for sh in reach.get(23, []):
    win = family_windows(sh, max_m=30)
    print(f"  {sh} windows={dict(sorted({m: v for m, v in win.items() if m >= 19}.items()))}")
print("\nfamilies reaching m=22 but not 23:")
for sh in reach.get(22, []):
    win = family_windows(sh, max_m=30)
    print(f"  {sh} windows22={win.get(22)}")
# any window reaching 24+? (would contradict K0302)
over24 = [sh for sh in fam_members if max(family_windows(sh, max_m=30).keys() or [0]) >= 24]
print(f"\nfamilies with window reaching m>=24: {len(over24)}")
for sh in over24: print("  ", sh, family_windows(sh, max_m=30).get(24), family_windows(sh, max_m=30).get(25))
