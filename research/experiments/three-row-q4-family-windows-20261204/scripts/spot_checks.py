# Spot checks:
# 1. Window edges: F1 at m=24 (must be non-maximal), F3 at m=23 (non-maximal),
#    F1 at m=23 a=1 (maximal), W at m=19 (maximal).
# 2. F1/F2/F2V predicted configs at m=17 -> check presence in the independent
#    enum8 m=17 witness files (4th system).
import json
from check_pattern import is_maximal_safe

def masks_to_rows(place, m):
    rows = [[], [], []]
    for c, mask in enumerate(place):
        for r in range(3):
            if mask & (1 << r): rows[r].append(c)
    return [tuple(rows[0]), tuple(rows[1]), tuple(rows[2])]

FAMS = {
    "F1": ((0,16),(6,9,12),(8,9,11)),
    "F2": ((1,4,15),(0,1),(1,7,10)),
    "F2V": ((0,11,14),(14,15),(5,8,14)),
    "F3": ((0,3,6),(6,17),(6,9,12)),
    "F4": ((5,8,11),(0,11),(11,14,17)),
    "W7": ((0,9,12),(9,),(6,9,18)),
    "STD7": ((0,3,6),(6,),(6,9,12)),
}
def trans(rows, a):
    return tuple(tuple(sorted(c+a for c in r)) for r in rows)
def rswap(rows):
    return (rows[2], rows[1], rows[0])

print("=== window edge spot checks ===")
tests = [
    ("F1", 23, 1, True),   # survives m=23
    ("F1", 24, 1, False),  # window closed at 24 -> NOT maximal (safety may hold)
    ("F1", 24, 0, False),
    ("F2", 23, 3, True),
    ("F2", 24, 4, False),
    ("F3", 22, 4, True),
    ("F3", 23, 5, False),  # stones fit at m=23 (cols 5..22) but coverage fails
    ("F4", 22, 0, True),
    ("W7", 19, 0, True),
]
for name, m, a, expect_max in tests:
    rows = trans(FAMS[name], a)
    st = [(c, r) for r, cols in enumerate(rows) for c in cols]
    res = is_maximal_safe(st, m)[0]
    print(f"{name} m={m} a={a}: maximal_safe={res} expected_maximal={expect_max} {'OK' if res == expect_max else 'MISMATCH'}")

print("\n=== predicted family configs vs my enum8 m=17 witnesses (4th system) ===")
m17 = set()
for sr in (0,1,2):
    d = json.load(open(f"results/enum8_m17_sr{sr}.json"))
    for w in d["witnesses"]:
        m17.add(tuple(masks_to_rows(w, 17)))
print("m17 witness total:", len(m17))

# predictions at m=17: F1 window 17:[0]; F2 window 17:[0,1]; F2V 17:[0,1];
# F3/F4 windows start at 18 -> not at 17.
preds = []
for name, alist in [("F1",[0]), ("F2",[0,1]), ("F2V",[0,1])]:
    for a in alist:
        for rows in (trans(FAMS[name],a), rswap(trans(FAMS[name],a))):
            preds.append((name,a,rows))
found = 0
for name, a, rows in preds:
    hit = rows in m17
    found += hit
    print(f"m17 {name} a={a} rows={rows}: {'FOUND' if hit else 'MISSING'}")
print(f"found {found}/{len(preds)}")
