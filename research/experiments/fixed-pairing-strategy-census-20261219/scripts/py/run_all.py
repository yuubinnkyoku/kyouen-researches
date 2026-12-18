"""Run all required Kyouen tasks T1..T8 and write results.json."""
import json
import random
import time
from pathlib import Path

from kyouen_lib import forbidden_sets, point_coord
from kyouen_pairing import SafetyOracle, static_zero_danger, literal_zero_danger
from kyouen_census import count_zero_danger
from kyouen_game import GameTable, max_matching_general

HERE = Path(__file__).resolve().parent


def gen_matchings(verts):
    if not verts:
        yield ()
        return
    a = verts[0]
    for i in range(1, len(verts)):
        b = verts[i]
        rest = verts[1:i] + verts[i + 1:]
        for m in gen_matchings(rest):
            yield ((a, b),) + m


def matching_to_json(n, matching):
    out = []
    for a, b in matching:
        xa, ya = point_coord(n, a)
        xb, yb = point_coord(n, b)
        out.append([[xa, ya], [xb, yb]])
    return out


def pairs_equal(points):
    return len(set(points)) == len(points)


def run_t1():
    truth = {3: 14, 4: 194, 5: 826, 6: 2491, 7: 6364,
             8: 14564, 9: 29152, 10: 54441, 11: 95670}
    counts = {}
    for n in range(3, 10):
        t0 = time.perf_counter()
        f = forbidden_sets(n)
        dt = time.perf_counter() - t0
        assert len(f) == truth[n], (n, len(f), truth[n])
        counts[str(n)] = len(f)
        print(f"T1 n={n}: F_n={len(f)} ({dt:.3f}s)", flush=True)
    return counts


def run_t4():
    n = 3
    N = n * n
    oracle = SafetyOracle(n)
    checked = 0
    agree = 0
    t0 = time.perf_counter()
    for c in range(N):
        verts = [p for p in range(N) if p != c]
        for matching in gen_matchings(verts):
            mate = [-1] * N
            for a, b in matching:
                mate[a] = b
                mate[b] = a
            s = static_zero_danger(n, [c], mate, oracle)
            l = literal_zero_danger(n, [c], mate, oracle)
            checked += 1
            if s == l:
                agree += 1
            else:
                raise AssertionError((c, matching, s, l))
    assert checked == 945 and agree == 945
    print(f"T4: {agree}/{checked} agreements ({time.perf_counter()-t0:.3f}s)", flush=True)
    return {"openings": 9, "matchings_checked": checked, "agreements": agree}


def run_t5():
    n4_truth = {4: 15, 5: 298}
    random.seed(12345)
    configs = [(4, []), (5, [12]), (5, [0])]  # (2,2)->12 and (0,0)->0 on B5
    out = []
    for n, S0 in configs:
        N = n * n
        oracle = SafetyOracle(n)
        t0 = time.perf_counter()
        agree = 0
        for sample in range(300):
            free = [p for p in range(N) if p not in S0]
            random.shuffle(free)
            mate = [-1] * N
            for i in range(0, len(free), 2):
                a, b = free[i], free[i + 1]
                mate[a] = b
                mate[b] = a
            s = static_zero_danger(n, S0, mate, oracle)
            l = literal_zero_danger(n, S0, mate, oracle)
            assert s == l, (n, S0, sample, s, l)
            agree += 1
        s0_json = [list(point_coord(n, p)) for p in S0]
        rec = {"n": n, "S0": s0_json, "sampled": 300, "agreements": agree}
        out.append(rec)
        print(f"T5 n={n} S0={s0_json}: {agree}/300 ({time.perf_counter()-t0:.2f}s)",
              flush=True)
    return out


def run_t6():
    census = []
    # (a) n=3 all 9 openings
    reps5 = [(0, 0), (1, 0), (2, 0), (1, 1), (2, 1), (2, 2)]
    cases = []
    for p in range(9):
        x, y = point_coord(3, p)
        cases.append((3, [(x, y)]))
    cases.append((4, []))
    for (x, y) in reps5:
        cases.append((5, [(x, y)]))
    for n, pts in cases:
        S0_idx = [x + n * y for (x, y) in pts]
        max_ex = 100000 if n == 3 else 5
        r = count_zero_danger(n, S0_idx, max_examples=max_ex, node_limit=None)
        if n == 3:
            assert len(r["examples"]) == r["count"]
        examples_json = [matching_to_json(n, m) for m in r["examples"]]
        rec = {
            "n": n,
            "S0": [[x, y] for (x, y) in pts],
            "zero_danger_matchings": r["count"],
            "nodes": r["nodes"],
            "seconds": round(r["seconds"], 6),
            "complete": r["complete"],
            "examples": examples_json,
        }
        census.append(rec)
        print(f"T6 n={n} S0={pts}: count={r['count']} nodes={r['nodes']} "
              f"sec={r['seconds']:.3f} complete={r['complete']}", flush=True)
    return census


def run_t7():
    reps5 = [(0, 0), (1, 0), (2, 0), (1, 1), (2, 1), (2, 2)]
    out = []
    for n in (3, 5):
        t0 = time.perf_counter()
        table = GameTable(n)
        print(f"T7 GameTable({n}): safe_positions={table.num_safe_positions} "
              f"empty_N={table.outcome[0]} ({time.perf_counter()-t0:.2f}s)", flush=True)
        if n == 3:
            assert table.num_safe_positions == 298
            assert table.outcome[0] is True
            coords = [point_coord(3, p) for p in range(9)]
        else:
            assert table.num_safe_positions == 151394
            assert table.outcome[0] is True
            coords = reps5
        N = n * n
        for (x, y) in coords:
            c = x + n * y
            edges, degrees_desc, degree0 = table.p_pair_graph(c)
            verts = [p for p in range(N) if p != c]
            remap = {p: i for i, p in enumerate(verts)}
            mapped = [(remap[a], remap[b]) for (a, b) in edges]
            maxm, _ = max_matching_general(N - 1, mapped)
            rec = {
                "n": n,
                "c": [x, y],
                "root_is_N": bool(table.outcome[1 << c]),
                "p_pair_edges": len(edges),
                "degrees_desc": degrees_desc,
                "max_matching": maxm,
                "perfect_matching_exists": (2 * maxm == N - 1),
                "degree0_points": degree0,
            }
            out.append(rec)
            print(f"T7 n={n} c={(x,y)} root_N={rec['root_is_N']} "
                  f"edges={len(edges)} maxm={maxm}", flush=True)
    return out


def main():
    t_all = time.perf_counter()
    forbidden_counts = run_t1()
    selftest_n3 = run_t4()
    selftest_samples = run_t5()
    census = run_t6()
    opening_theory = run_t7()
    results = {
        "forbidden_counts": forbidden_counts,
        "selftest_n3": selftest_n3,
        "selftest_samples": selftest_samples,
        "census": census,
        "opening_theory": opening_theory,
    }
    out_path = HERE / "results.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
        f.write("\n")
    print(f"Wrote {out_path} in {time.perf_counter()-t_all:.2f}s", flush=True)


if __name__ == "__main__":
    main()
