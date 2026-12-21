#!/usr/bin/env python3
"""Aggregate the per-orbit C results into the final counts + invariant split."""
import json, glob, re, collections

files = sorted(glob.glob("inv_*.txt"))
tot = 0
cfg = 0
per_orbit = []
seen_orbits = set()
for fn in files:
    for line in open(fn):
        m = re.match(r"^(\d+) rep=(\d+) size=(\d+) count=(\d+) nodes=(\d+) sec=([\d.]+) inv=(\d+)", line)
        if m:
            oi, rep, size, cnt, nodes, sec, inv = m.groups()
            per_orbit.append({"orbit": int(oi), "rep": int(rep), "size": int(size),
                              "count": int(cnt), "inv_sampled": int(inv), "sec": float(sec)})
            tot += int(cnt); cfg += int(size); seen_orbits.add(int(oi))
        elif line.startswith("TOTAL_COUNT"):
            pass
norb = len(per_orbit)
print("orbits=%d configs_covered=%d" % (norb, cfg))
print("k = total_through_p =", tot)
print("implied total N = 2k =", 2*tot)
print("mean per config =", tot/cfg)

# per-config counts by orbit repetition (count is already size * per-config)
pc = collections.Counter()
for r in per_orbit:
    pc[r["count"]//r["size"] if r["size"] else 0] += 1
print("per-config count values (value: #orbits):", dict(sorted(pc.items())))
print("zero orbits:", sum(1 for r in per_orbit if r["count"] == 0))

# invariant split
sigs = collections.Counter()
hist_by_cyc = collections.Counter()
n_sig_sol = 0
for fn in sorted(glob.glob("sig_*.txt")):
    for line in open(fn):
        m = re.match(r"^SIG cnt=(\d+) cyc4=(\d+) E=(\d+) hist=([\d,]+)", line)
        if not m:
            continue
        cnt, cyc4, E, hist = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4).rstrip(",")
        sigs[(cyc4, int(E), hist)] += cnt
    # counts are unweighted samples
n_sig_sol = sum(sigs.values())
print("sample solutions with invariants =", n_sig_sol)
print("distinct (cyc4,E,hist) signatures =", len(sigs))
cyc_split = collections.Counter()
for (cyc4, E, h), c in sigs.items():
    cyc_split[cyc4] += c
print("E values:", sorted({k[1] for k in sigs}))
print("cyc4 split (cyc4: sample count):", dict(sorted(cyc_split.items())))
print("cyc4 range:", min(cyc_split), max(cyc_split))

# sanity: every signature must have sum(hist)=3003, E=468, and cyc4 = sum C(c,2)/2
bad = 0
for (cyc4, E, h), c in sigs.items():
    hv = [int(x) for x in h.split(",")][:16]
    if sum(hv) != 3003 or E != 468:
        bad += 1
    cy = sum(v*(i)*(i-1)//2 for i, v in enumerate(hv)) // 2
    if cy != cyc4:
        bad += 1
print("signature consistency violations:", bad)

json.dump({"k": tot, "implied_total": 2*tot, "orbits": norb, "configs": cfg,
           "per_orbit": per_orbit,
           "sample_solutions": n_sig_sol,
           "distinct_signatures": len(sigs),
           "cyc4_split_sample": {str(k): v for k, v in sorted(cyc_split.items())},
           "signatures": [{"cyc4": k[0], "E": k[1], "hist": k[2], "count": v} for k, v in sorted(sigs.items())]},
          open("aggregate.json", "w"), indent=1)
print("wrote aggregate.json")
