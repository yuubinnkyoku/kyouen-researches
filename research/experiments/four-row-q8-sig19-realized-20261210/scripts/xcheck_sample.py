# xcheck_sample.py -- targeted Python re-scan cross-check against the Node sweep:
#   * all excluded-div slopes (13)
#   * a stratified random sample of excluded slopes across A bands
#   * all found slopes are covered by verify_members.py separately
import json, random, sys, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, ".")
from sig19_slope_solver import slope_case, locally_solvable, scan_slope

random.seed(20261210)
rows = [json.loads(l) for l in open("sweep_1000.jsonl")]
js = {(r["A"], r["B"], r["case"]): r for r in rows}
exdiv = [r for r in rows if r["verdict"] == "excluded-div"]
excl = [r for r in rows if r["verdict"] == "excluded"]
bands = [(150, 400), (400, 600), (600, 800), (800, 1001)]
sample = list(exdiv)
for lo, hi in bands:
    pool = [r for r in excl if lo < r["A"] <= hi]
    sample += random.sample(pool, min(6, len(pool)))
print(f"cross-checking {len(sample)} slopes (13 excluded-div + {len(sample)-13} excluded sample)", flush=True)
mismatch = 0
for r in sorted(sample, key=lambda r: r["A"]):
    A, B, case = r["A"], r["B"], r["case"]
    t0 = time.time()
    pr = scan_slope(A, B, case)
    ok = pr["verdict"] == r["verdict"]
    mismatch += 0 if ok else 1
    print(("OK " if ok else "MISMATCH ") + f"A={A} B={B} case={case} "
          f"js={r['verdict']} py={pr['verdict']} t={time.time()-t0:.1f}s", flush=True)
print(f"SUMMARY mismatch={mismatch}/{len(sample)}", flush=True)
