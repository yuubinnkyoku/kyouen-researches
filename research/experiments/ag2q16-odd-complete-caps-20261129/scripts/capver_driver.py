#!/usr/bin/env python3
"""C-implementation driver: run capverC on all witnesses + the cone pair."""
import json, subprocess, sys

w = json.load(open("out/witnesses.json"))
g = json.load(open("out/coneG_q16.json"))
lines = []
fails = 0
def run(key, h, pts, mode):
    global fails
    r = subprocess.run(["./capverC", str(h), mode] + [f"{x},{y}" for x, y in pts],
                       capture_output=True, text=True)
    ok = (mode != "addable" and "complete_ok=1" in r.stdout and r.returncode == 0) or \
         (mode == "addable" and "addable_count=1" in r.stdout)
    if not ok:
        fails += 1
    lines.append(f"[{key} {mode}] exit={r.returncode} ok={ok}\n{r.stdout}")
    print(key, mode, "->", r.stdout.strip().replace("\n", " | "), "OK" if ok else "FAIL")
for h in (4, 5):
    for k, rec in w[f"h{h}"]["witnesses"].items():
        run(f"h{h}_k{k}", h, rec["xy"], "complete")
run("q16_T", 4, g["T_xy"], "complete")
run("q16_S", 4, g["results"][0]["S_xy"], "addable")
lines.append(f"C_FAILS={fails}\n")
open("out/capverC_results.txt", "w").write("\n".join(lines))
print("C_FAILS", fails)
sys.exit(1 if fails else 0)
