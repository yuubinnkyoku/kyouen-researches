"""Run the exact orbit-subset search for every class, side and m."""

import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
Q2P1 = 50          # q^2 + 1 for q = 7
CAP = 400_000_000
TIMEOUT = 60


def main():
    names = sorted({f.split("_")[1] + "_" + f.split("_")[2]
                    for f in os.listdir(OUT) if f.startswith("orbinc_")})
    results = {}
    for name in names:
        for side in ("points", "lines"):
            path = os.path.join(OUT, f"orbinc_{name}_{side}.txt")
            if not os.path.exists(path):
                continue
            for m in range(0, 9):
                sz = m * Q2P1
                try:
                    out = subprocess.run(
                        [os.path.join(HERE, "orbsearch2.exe"), path, str(m),
                         "--size", str(sz), "--max-nodes", str(CAP)],
                        capture_output=True, text=True, timeout=TIMEOUT)
                    rec = json.loads(out.stdout.strip())
                except subprocess.TimeoutExpired:
                    rec = dict(K=None, NL=400, M=m, size=sz, nodes=None,
                               solutions=None, complete=False, timeout=True)
                results[f"{name}/{side}/m{m}"] = rec
                print("%-7s %-6s m=%d  sols=%-4s nodes=%-12s complete=%s"
                      % (name, side, m, rec.get("solutions"), rec.get("nodes"),
                         rec.get("complete")), flush=True)
    json.dump(results, open(os.path.join(OUT, "census_orbits.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
