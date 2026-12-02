"""Parallel symmetry-reduced decision run for q = 7.

alpha(H') = max(q-1, 1 + alpha(M)),  M = H' - N[v0]  (252 vertices).
alpha(M) = max over K-orbit representatives x of Gc_252 of
           (max clique of Gc_252 containing x),
where K = Stab_Aut(H')(v0) has order q and 36 orbits of size q on V(M).

Each branch is "does a 31-clique of Gc_252 contain x?" with a presolved lower
bound of 30, so a branch that completes without finding one certifies that this
orbit contributes no 31-clique.  All 36 complete  =>  alpha(M) = 30  =>  alpha(H') = 31.
"""
from __future__ import annotations

import json
import queue
import subprocess
import sys
import threading
import time

EXE = "./mis.exe"
GRAPH = "Gc_q7_252.txt"
SECONDS = float(sys.argv[1]) if len(sys.argv) > 1 else 100.0
NWORK = int(sys.argv[2]) if len(sys.argv) > 2 else 8
TARGET = 31          # clique size in Gc_252 we must rule out
BEST0 = 30           # known lower bound (witness)


def orbit_reps():
    """K-orbit representatives of V(M), in the labels of Gc_q7_252.txt."""
    aut = json.load(open("aut_q7.json"))
    comp = json.load(open("comp_q7.json"))
    # comp["rest_of"][old H'-label] = label inside Gc_q7_252.txt
    k_label = {int(old): int(br) for old, br in comp["rest_of"].items()}
    reps = []
    for o in aut["stab_v0_orbits"]:
        mem = o["members"]
        if all(v in k_label for v in mem):
            reps.append((o["size"], k_label[mem[0]], mem))
    reps.sort()
    return reps


def main():
    reps = orbit_reps()
    n_orbits = len(reps)
    total_pts = sum(r[0] for r in reps)
    print(f"# K-orbits on M: {n_orbits} (sizes {sorted({r[0] for r in reps})}), "
          f"covering {total_pts} vertices", flush=True)
    assert total_pts == 252, total_pts

    work = queue.Queue()
    for i, (sz, rep, mem) in enumerate(reps):
        work.put((i, rep))
    out = []
    lock = threading.Lock()
    t0 = time.time()

    def worker():
        while True:
            try:
                i, rep = work.get_nowait()
            except queue.Empty:
                return
            cmd = [EXE, "-f", GRAPH, "-F", str(rep), "-b", str(BEST0),
                   "-k", str(TARGET), "-s", str(SECONDS), "--json"]
            r = subprocess.run(cmd, capture_output=True, text=True)
            rec = {"branch": i, "rep": rep, "size": SECONDS}
            try:
                rec.update(json.loads(r.stdout.strip().splitlines()[-1]))
            except Exception:
                rec["error"] = r.stdout + r.stderr
            with lock:
                out.append(rec)
                done = len(out)
            if done % 6 == 0 or done == n_orbits:
                print(f"# {done}/{n_orbits} elapsed {time.time()-t0:.0f}s "
                      f"nodes {sum(o.get('nodes', 0) for o in out)}", flush=True)

    th = [threading.Thread(target=worker, daemon=True) for _ in range(NWORK)]
    for t in th:
        t.start()
    for t in th:
        t.join()

    out.sort(key=lambda r: r["branch"])
    found = [r for r in out if r.get("best", 0) >= TARGET]
    timed = [r for r in out if not r.get("completed", 0)]
    nodes = sum(r.get("nodes", 0) for r in out)
    res = {"graph": GRAPH, "target": TARGET, "orbits": n_orbits,
           "branches": len(out), "nodes": nodes, "wall_seconds": time.time() - t0,
           "seconds_cap": SECONDS, "found_31": bool(found),
           "incomplete": len(timed), "threads": NWORK,
           "closed": bool(not found and not timed),
           "detail": out}
    json.dump(res, open("results_q7_branches.json", "w"), indent=0)
    print(json.dumps({k: v for k, v in res.items() if k != "detail"}), flush=True)
    if res["closed"]:
        print("# CONCLUSIVE: no 31-clique in Gc_252 => alpha(M)=30 => alpha(H')=31", flush=True)
    else:
        print(f"# INCOMPLETE: {len(timed)} branches timed out, {len(found)} found 31", flush=True)


if __name__ == "__main__":
    main()
