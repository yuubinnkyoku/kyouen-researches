# 4th-system verification of a random sample of the published m=19..23
# witnesses (all 7-stone + 30 random 8-stone per width) with the catalog-free
# Fraction checker.
import json, random
from check_pattern import is_maximal_safe

D = json.load(open("witnesses_m19_m23.json"))
random.seed(20261204)
ok = bad = 0
for mStr in ["19", "20", "21", "22", "23"]:
    m = int(mStr)
    for sizeStr in ["7", "8"]:
        ws = D[mStr][sizeStr]
        sample = ws if sizeStr == "7" else random.sample(ws, min(30, len(ws)))
        for w in sample:
            stones = [(c, r) for r, cols in enumerate(w) for c in cols]
            good, msg = is_maximal_safe(stones, m)
            if good and len(stones) == int(sizeStr): ok += 1
            else:
                bad += 1
                print("BAD", m, sizeStr, w, msg)
print(f"verified ok={ok} bad={bad}")
