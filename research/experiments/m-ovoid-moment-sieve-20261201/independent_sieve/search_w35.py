#!/usr/bin/env python3
"""Bounded search for genuine m-ovoids of W(3,5) in *our* polarity (independent existence check).

If found, the sieve prediction (plane-intersection multiset, M1..M4, t3, C4) is verified
brute-force on a real q=5 object, not only on q=3.
"""
import json
import os
import sys
import time

import verify_sieve as V

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}

t0 = time.time()
G5 = V.make_geometry(5)
OUT["geometry_ok"] = V.geometry_sanity(G5)["ok"]
for m, secs in ((2, 60), (3, 90)):
    t = time.time()
    sol, nodes = V.find_m_ovoid(G5, m, cap_nodes=4_000_000, seconds=secs)
    entry = {
        "m": m,
        "found": sol is not None,
        "size": len(sol) if sol else None,
        "nodes": nodes,
        "seconds": round(time.time() - t, 2),
    }
    if sol:
        meas = V.measure(G5, sol)
        chk = V.check_against_prediction(5, m, meas, f"W(3,5) m={m} (search, our polarity)")
        entry["check"] = chk
        entry["points"] = sol
    OUT[f"m{m}"] = entry

OUT["elapsed_s"] = round(time.time() - t0, 2)
with open(os.path.join(HERE, "w35_search.json"), "w", encoding="utf-8") as f:
    json.dump(OUT, f, indent=1)
    f.write("\n")
for m in ("m2", "m3"):
    e = OUT[m]
    print(m, "found:", e["found"], "size:", e["size"], "nodes:", e["nodes"], "s:", e["seconds"])
    if e["found"]:
        print("   all_ok:", e["check"]["all_ok"], "plane split:", e["check"]["plane_split_ok"],
              "t3:", e["check"]["measured"]["t3_measured"], "pred:",
              e["check"]["predicted"]["t3"], "C4:", e["check"]["measured"]["M4"])
