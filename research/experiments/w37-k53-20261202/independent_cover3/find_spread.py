"""Find a spread of W(3,7) and test exhaustively whether its complement has one."""
import json
import time

from solver import Solver
from w37lib import build_space


def main():
    t0 = time.time()
    sp = build_space()
    print("space built", f"{time.time()-t0:.1f}s", flush=True)
    S = Solver(sp)
    spread, exhausted = S.solve(set(range(400)), deadline=time.time() + 120)
    print("spread:", None if spread is None else len(spread), "exhausted:", exhausted,
          "nodes:", S.nodes, f"{time.time()-t0:.1f}s", flush=True)
    assert spread is not None and len(spread) == 50
    cov = [0] * 400
    for l in spread:
        for p in sp["lines"][l]:
            cov[p] += 1
    assert sorted(set(cov)) == [1]

    # exhaustive test: does the complement admit a point partition?
    S2 = Solver(sp)
    t1 = time.time()
    res, exhausted2 = S2.solve(set(range(400)) - set(spread), deadline=time.time() + 240,
                               node_limit=40_000_000)
    print("complement spread:", res is not None, "exhausted:", exhausted2,
          "nodes:", S2.nodes, f"{time.time()-t1:.1f}s", flush=True)
    out = {
        "spread": sorted(spread),
        "spread_size": len(spread),
        "complement_has_spread": res is not None,
        "complement_search_exhausted": exhausted2,
        "complement_search_nodes": S2.nodes,
        "complement_search_seconds": round(time.time() - t1, 1),
        "note": ("exhausted=True means the search tree was closed: the complement "
                 "of this spread admits no point partition by lines"
                 if exhausted2 else
                 "exhausted=False means the search hit the node/time limit; "
                 "no conclusion"),
    }
    with open("spread_and_complement_test.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "spread"}), flush=True)


if __name__ == "__main__":
    main()
