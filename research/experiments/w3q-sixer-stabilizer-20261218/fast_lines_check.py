"""Validate fast_lines.count_lines_fast against lines_on_surface.count_lines at q=9 and q=16."""
import json
import random
import time

import census
import fast_lines
import lines_on_surface as L


def main():
    rng = random.Random(11)
    out = {}
    for q in (9, 16):
        cs = [rng.randrange(q) for _ in census.MONO]
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        t0 = time.perf_counter()
        a = L.count_lines(f, q)
        t1 = time.perf_counter() - t0
        t0 = time.perf_counter()
        b = fast_lines.count_lines_fast(q, f)
        t2 = time.perf_counter() - t0
        out[str(q)] = {"slow": a, "fast": b, "match": a == b,
                       "slow_s": round(t1, 2), "fast_s": round(t2, 2)}
        print(q, out[str(q)], flush=True)
    with open("output/fast_lines_validation.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
