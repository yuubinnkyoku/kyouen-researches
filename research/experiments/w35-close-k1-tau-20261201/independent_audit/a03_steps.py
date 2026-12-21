"""Sum the per-seed step counts recorded by independent_w37_m3.

Read-only. Prints sums and comparisons with K1474's quoted totals.
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
BASE = os.path.join(ROOT, "research/experiments/w35-2ovoid-class-20261201/independent_w37_m3")


def rows(name):
    out = []
    with open(os.path.join(BASE, name), "r", encoding="utf-8") as f:
        for line in f:
            p = line.split()
            if not p or p[0] != "SEED":
                continue
            out.append({
                "seed": int(p[1]), "m": int(p[2]), "F": int(p[3]),
                "best_step": int(p[4]), "steps": int(p[5]),
                "seconds": float(p[6]), "size": int(p[7]),
            })
    return out


p1 = rows("phase1_seeds.txt")
p2 = rows("phase2_seeds.txt")
m5 = rows("m5_seeds.txt")
for name, r in (("phase1", p1), ("phase2", p2), ("m5", m5)):
    print(f"{name}: n={len(r)} sum_steps={sum(x['steps'] for x in r):,} "
          f"sum_sec={sum(x['seconds'] for x in r):.1f} "
          f"best_step_max={max(x['best_step'] for x in r):,} "
          f"F={sorted({x['F'] for x in r})} sizes={sorted({x['size'] for x in r})}")

m3_total = sum(x["steps"] for x in p1) + sum(x["steps"] for x in p2)
print(f"m3 actual total = {m3_total:,}")
print(f"m5 actual total = {sum(x['steps'] for x in m5):,}")
print(f"m3+m5 actual    = {m3_total + sum(x['steps'] for x in m5):,}")
print()
print("K1474 quotes: m3=851,004,608 m5=134,120,704 total=985,125,312")
print(f"m3 delta = {851004608 - m3_total:,}")
print(f"m5 delta = {134120704 - sum(x['steps'] for x in m5):,}")
print(f"total delta = {985125312 - (m3_total + sum(x['steps'] for x in m5)):,}")
print()
print("cap-derived: phase1 208*2,931,? ; 208*3,000,000 =", f"{208*3000000:,}")
print("2048*? ; phase2 64*8,000,000 =", f"{64*8000000:,}")
print("phase1+phase2 caps =", f"{208*3000000 + 64*8000000:,}")
print("m5 cap 64*3,000,000 =", f"{64*3000000:,}")
