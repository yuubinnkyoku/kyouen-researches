# Verify sampled m=17 8-stone witnesses from the independent enum8 runs
# (4th system) with the catalog-free Fraction checker.
import json, random
from check_pattern import is_maximal_safe

def masks_to_stones(place, m):
    stones = []
    for c, mask in enumerate(place):
        for r in range(3):
            if mask & (1 << r):
                stones.append((c, r))
    return stones

ok = 0; bad = 0
for sr in (0, 1, 2):
    data = json.load(open(f"results/enum8_m17_sr{sr}.json"))
    ws = data["witnesses"]
    n = len(ws)
    random.seed(42 + sr)
    sample = ws if n <= 40 else random.sample(ws, 40)
    for w in sample:
        stones = masks_to_stones(w, 17)
        assert len(stones) == 8, (w, stones)
        assert sum(1 for s in stones if s[1] == sr) == 2
        if is_maximal_safe(stones, 17)[0]:
            ok += 1
        else:
            bad += 1
            print("BAD", sr, w)
    print(f"sr={sr}: {len(ws)} witnesses, verified sample {len(sample)}")
print(f"verified ok={ok} bad={bad}")
