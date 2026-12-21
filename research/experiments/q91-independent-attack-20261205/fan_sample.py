"""fan_sample.py -- measure the cost of an exhaustive "fan" decomposition of the
3-ovoid problem for W(3,7).

Fact (verified in structure_probe.py): with P0 in S fixed, the 8 lines through P0
carry 2 further S-points each, so a choice on those 8 lines fixes all 57 points of
the plane P0^perp (17 in, 40 out).  Every one of the remaining 392 lines meets that
plane in exactly one point, so *no* line is fully determined: a complete fan gives
zero propagation.  Hence

    cost(full exhaustive search) = sum over the 21^8 = 3.78e10 fans
                                   of cost(inner DFS on the remaining 343 points).

This script samples fans uniformly (2 of 7 on each of the 8 lines) and measures the
inner cost with search_fast, so the total can be extrapolated.

Usage: python fan_sample.py --n 200 --time 2 --maxnodes 5000000 --workers 16
"""
import argparse
import json
import os
import random
import statistics
import subprocess
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, "search_fast")


def build_fans(geo, n, seed):
    lines = [tuple(l) for l in geo["lines"]]
    fan_lines = [l for l in lines if 0 in l]
    assert len(fan_lines) == 8
    rng = random.Random(seed)
    fans = []
    for _ in range(n):
        ins, outs = [0], []
        for l in fan_lines:
            rest = [p for p in l if p != 0]
            picked = rng.sample(rest, 2)
            ins += picked
            outs += [p for p in rest if p not in picked]
        fans.append((ins, outs))
    return fans


def run_one(fan, m, tlimit, maxnodes):
    ins, outs = fan
    cmd = [EXE, os.path.join(HERE, "data", "w3_7.inc"), str(m),
           "--fix-in", ",".join(map(str, ins)),
           "--fix-out2", ",".join(map(str, outs)),
           "--time", str(tlimit), "--max-nodes", str(maxnodes)]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
    return json.loads(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--time", type=float, default=2.0)
    ap.add_argument("--maxnodes", type=int, default=5_000_000)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--seed", type=int, default=99)
    ap.add_argument("--out", default=os.path.join(HERE, "output", "fan_sample.json"))
    a = ap.parse_args()

    geo = json.load(open(os.path.join(HERE, "data", "w3_7.json")))
    fans = build_fans(geo, a.n, a.seed)
    print(f"sampling {a.n} fans, m={a.m}, cap {a.maxnodes} nodes / {a.time}s each")
    import time
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        res = list(ex.map(lambda f: run_one(f, a.m, a.time, a.maxnodes), fans))
    el = time.time() - t0
    nodes = [r["nodes"] for r in res]
    done = [r for r in res if r["complete"]]
    cens = len(res) - len(done)
    tot_fans = 21 ** 8
    mean_all = statistics.mean(nodes)
    mean_done = statistics.mean([r["nodes"] for r in done]) if done else float("nan")
    est = tot_fans * mean_all
    rate = sum(nodes) / el
    summary = dict(
        m=a.m, n=len(res), wall=round(el, 2), workers=a.workers,
        censored=cens, censored_fraction=round(cens / len(res), 4),
        nodes_min=min(nodes), nodes_median=statistics.median(nodes),
        nodes_mean=round(mean_all, 1), nodes_max=max(nodes),
        mean_over_completed=round(mean_done, 1) if done else None,
        aggregate_nodes_per_second=round(rate, 1),
        per_core_nodes_per_second=round(rate / a.workers, 1),
        fans_total=tot_fans,
        estimated_total_nodes=est,
        estimated_years_single_core=est / max(rate / a.workers, 1) / 3.15e7,
        estimated_years_16_cores=est / max(rate / a.workers, 1) / 16 / 3.15e7,
        nodes=nodes, complete=[r["complete"] for r in res],
    )
    json.dump(summary, open(a.out, "w"), indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k not in ("nodes", "complete")}, indent=1))


if __name__ == "__main__":
    main()
