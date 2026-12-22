"""Validate fast_count.count_points_fast against cubic.count_points and time it."""
import random
import time

import census
import cubic
import fast_count


def main():
    rng = random.Random(20261222)
    res = {}
    for q in (4, 9, 16, 25, 27):
        cs = [rng.randrange(q) for _ in census.MONO]
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        F = census.field(q)
        t0 = time.perf_counter()
        n_old = cubic.count_points(F, {e: F.mul(F.one, c % q) for e, c in f.items()})
        t_old = time.perf_counter() - t0
        t0 = time.perf_counter()
        n_new = fast_count.count_points_fast(q, f)
        t_new = time.perf_counter() - t0
        res[str(q)] = {"old": n_old, "new": n_new, "match": n_old == n_new,
                       "old_s": round(t_old, 3), "new_s": round(t_new, 3)}
        print("q=%d old %d (%.2fs) new %d (%.2fs) match %s"
              % (q, n_old, t_old, n_new, t_new, n_old == n_new), flush=True)

    # q=64: one full comparison with the slow counter, plus a fast-only timing
    for i in range(2):
        cs = [rng.randrange(64) for _ in census.MONO]
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        t0 = time.perf_counter()
        n_new = fast_count.count_points_fast(64, f)
        t_new = time.perf_counter() - t0
        if i == 0:
            F = census.field(64)
            t0 = time.perf_counter()
            n_old = cubic.count_points(F, {e: F.mul(F.one, c) for e, c in f.items()})
            t_old = time.perf_counter() - t0
            print("q=64 old %d (%.2fs) new %d (%.2fs) match %s"
                  % (n_old, t_old, n_new, t_new, n_old == n_new), flush=True)
            res["64"] = {"old": n_old, "new": n_new, "match": n_old == n_new,
                         "old_s": round(t_old, 2), "new_s": round(t_new, 2)}
        else:
            print("q=64 fast %d (%.2fs)" % (n_new, t_new), flush=True)
            res["64_fast2"] = {"n": n_new, "s": round(t_new, 2)}

    import json
    with open("output/fast_count_validation.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
