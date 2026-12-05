"""verify_all.py -- take every object claimed in output/*.json and re-verify it with
the completely independent checker verify_solution.py (separate process, separate
code path: it rebuilds the 400 lines from the point coordinates alone).

Usage: python verify_all.py
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def check(ids, m, tag):
    ids = sorted(set(int(x) for x in ids))
    geo = json.load(open(os.path.join(HERE, "data", "w3_7.json")))
    pts = [list(p) for p in geo["points"]]
    path = os.path.join(OUT, f"cand_{tag}.json")
    json.dump(dict(points=ids, coordinates={str(p): pts[p] for p in ids}),
              open(path, "w"))
    r = subprocess.run([sys.executable, os.path.join(HERE, "verify_solution.py"),
                        "--solution", path, "--m", str(m)],
                       capture_output=True, text=True)
    ok = r.returncode == 0
    hist = [ln for ln in r.stdout.splitlines() if "histogram" in ln]
    return ok, (hist[0] if hist else (r.stdout + r.stderr).strip().replace("\n", " | "))


def main():
    rows, nfail = [], 0
    sources = []
    for invname in ("invariance.json", "invariance_solutions.json"):
      inv = os.path.join(OUT, invname)
      if os.path.exists(inv):
        for i, e in enumerate(json.load(open(inv))):
            for m, rec in e["m"].items():
                if rec.get("first_solution_points"):
                    sources.append((rec["first_solution_points"], int(m),
                                    f"{invname[:3]}{i}_o{e['order']}_K{e['K']}_m{m}"))
    for f in sorted(os.listdir(OUT)):
        if f.startswith("w37_m") and f.endswith(".json") and "cand" not in f:
            d = json.load(open(os.path.join(OUT, f)))
            m = int(f.split("_m")[1][0])
            sources.append((d["points"], m, f[:-5]))
    for ids, m, tag in sources:
        ok, msg = check(ids, m, tag)
        nfail += 0 if ok else 1
        rows.append(dict(tag=tag, m=m, size=len(ids), ok=ok, detail=msg))
        print(("OK  " if ok else "FAIL") + f"  {tag:28s} m={m} |S|={len(ids):3d}  {msg}")
    json.dump(rows, open(os.path.join(OUT, "verifications.json"), "w"), indent=1)
    print(f"\n{len(rows)} objects checked, {nfail} failures")


if __name__ == "__main__":
    main()
