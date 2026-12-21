"""Parallel per-profile CP-SAT driver.

Work queue of (q, K, profile) tasks; N worker processes each pull a task, build the
profile-fixed model, solve with a wall-clock limit, verify witnesses, and append a JSON
line.  Results are streamed to results.jsonl.
"""
import argparse
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def work(task):
    t0 = time.time()
    q, K, prof, tlim, seed, kind = task
    import solver as S
    from w3q import get_board
    b = get_board(q)
    cap = K - q * q
    if kind == "cap":
        m, x = S.cap_model(q, K)
        status, dt, s = S.solve(m, tlim, seed=seed)
        C = [p for p in range(b.n) if s.Value(x[p])] if status in ("OPTIMAL", "FEASIBLE") else None
        return dict(q=q, K=K, kind="cap", status=status, secs=round(dt, 2), size=K if C else None)
    if kind == "blocking_free":
        m, x = S.free_blocking_model(q, K)
        status, dt, s = S.solve(m, tlim, seed=seed)
        C = [p for p in range(b.n) if s.Value(x[p])] if status in ("OPTIMAL", "FEASIBLE") else None
        rep = S.verify_witness(q, C, K) if C else None
        return dict(q=q, K=K, kind="blocking_free", status=status, secs=round(dt, 2),
                    witness=C, verify=rep)
    # profile task
    m, x, y = S.build_model(q, K, profile=prof, cap=cap)
    status, dt, s = S.solve(m, tlim, seed=seed)
    C = [p for p in range(b.n) if s.Value(x[p])] if status in ("OPTIMAL", "FEASIBLE") else None
    rep = S.verify_witness(q, C, K, prof) if C else None
    return dict(q=q, K=K, kind="profile", profile={str(j): t for j, t in prof.items()},
                E=sum((j - 1) * t for j, t in prof.items()), status=status, secs=round(dt, 2),
                witness=C, verify=rep)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=13)
    ap.add_argument("--tlim", type=float, default=40.0)
    ap.add_argument("--budget", type=float, default=900.0, help="wall seconds for the whole run")
    ap.add_argument("--ks", default="53,54")
    ap.add_argument("--calib", action="store_true")
    ap.add_argument("--out", default="results.jsonl")
    args = ap.parse_args()

    sys.path.insert(0, str(HERE))
    from w3q import enumerate_profiles

    tasks = []
    if args.calib:
        # ---- calibration ladder -------------------------------------------------
        # (a) q=5: tau = 29 -> k=28 must be UNSAT.  how many profiles does the
        #     moment identity leave at q=5?  (parent's question)
        profs28, X, (emin, emax), cap = enumerate_profiles(5, 28)
        for p, E in profs28:
            tasks.append((5, 28, p, args.tlim, 0, "profile"))
        print(f"q=5 K=28: {len(profs28)} profile tasks", flush=True)
        # (b) q=5 k=29 SAT (known tau = 29), free model
        tasks.append((5, 29, None, args.tlim, 0, "blocking_free"))
        # (c) q=7 k=55 SAT (pencil family witness, profile t6=8 known from K1490)
        tasks.append((7, 55, None, args.tlim, 0, "blocking_free"))
        tasks.append((7, 55, {1: 392, 6: 8}, args.tlim, 0, "profile"))
        # (d) q=7 cap ladder: max cap must be q^2+1 = 50 (SAT 50, UNSAT 51)
        tasks.append((7, 50, None, args.tlim, 0, "cap"))
        tasks.append((7, 51, None, args.tlim, 0, "cap"))
        # (e) q=7 k=52 UNSAT (published lower bound 53) - 9 profiles
        profs52, X52, _, _ = enumerate_profiles(7, 52)
        for p, E in profs52:
            tasks.append((7, 52, p, args.tlim, 0, "profile"))
        print(f"q=7 K=52: {len(profs52)} profile tasks", flush=True)
    for K in [int(x) for x in args.ks.split(",")]:
        profs, X, (emin, emax), cap = enumerate_profiles(7, K)
        # most-constrained first (largest max load), then larger E
        for p, E in sorted(profs, key=lambda z: (-max(j for j, t in z[0].items() if t > 0), -z[1])):
            tasks.append((7, K, p, args.tlim, 0, "profile"))
        print(f"q=7 K={K}: {len(profs)} profile tasks queued", flush=True)

    out = (HERE / args.out).open("a", buffering=1)
    t_start = time.time()
    done = 0
    launched = 0
    results = []
    with mp.Pool(args.workers) as pool:
        it = pool.imap_unordered(work, tasks)
        while True:
            if time.time() - t_start > args.budget:
                print(f"BUDGET reached after {done}/{len(tasks)} tasks", flush=True)
                pool.terminate()
                break
            try:
                r = it.next(timeout=5)
            except mp.TimeoutError:
                continue
            except StopIteration:
                break
            done += 1
            out.write(json.dumps(r) + "\n")
            results.append(r)
            st = r["status"]
            tag = f"q={r['q']} K={r['K']}"
            if r["kind"] == "profile":
                tag += f" prof={r['profile']} E={r['E']}"
            print(f"[{done}/{len(tasks)} {time.time()-t_start:6.1f}s] {tag} -> {st} ({r['secs']}s)"
                  + ("  WITNESS!" if r.get("witness") else ""), flush=True)
            if r.get("witness"):
                with open(HERE / f"witness_q{r['q']}_k{r['K']}.json", "w") as f:
                    json.dump({"q": r["q"], "K": r["K"], "profile": r["profile"],
                               "points": r["witness"], "verify": r["verify"]}, f)
    out.close()

    # summary
    from collections import Counter
    for key in sorted({(r["q"], r["K"]) for r in results}):
        sub = [r for r in results if (r["q"], r["K"]) == key]
        c = Counter(r["status"] for r in sub)
        print(f"SUMMARY q={key[0]} K={key[1]}: {dict(c)} of {len(sub)}", flush=True)
    print("total wall", round(time.time() - t_start, 1), "s; tasks done", done, "/", len(tasks))


if __name__ == "__main__":
    main()
