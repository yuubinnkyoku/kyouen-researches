#!/usr/bin/env python3
"""Independent audit of round23 result JSONs + tracked hints + LP probes."""
import glob
import json
from collections import Counter
from pathlib import Path

from geom import Geom, NP, NFREE, NL

g = Geom()
print(f"geometry: {NP} points, {NFREE} free lines, {NL} total lines, Y0={len(g.y0)} lines")
assert set(g.y0_loads) == {2}
assert all(len(a) == 6 for a in g.inc)
assert all(len(L) == 8 for L in g.lines)

print("\n== tracked hints ==")
hs = json.loads(Path("tracked_hints.json").read_text())
for kind in ("e16", "e24"):
    for i, h in enumerate(hs[kind]):
        rec = g.eval_hex(h)
        print(f"{kind}:{i} E={rec['E']} I={rec['I']} hist={rec['hist']} "
              f"low={len(rec['low'])} high={len(rec['high'])} other={len(rec['other'])}")

print("\n== result JSONs ==")
for f in sorted(set(glob.glob("main_*.json") + glob.glob("*.json"))):
    if f.startswith(("tracked_hints", "lp_probe", "run_summary")):
        continue
    d = json.loads(Path(f).read_text())
    if "status" not in d:
        continue
    line = {"file": f, "tag": d.get("tag"), "model": d.get("model"),
            "status": d["status"], "wall_s": d.get("wall_s"),
            "raw_objective": d.get("raw_objective"), "raw_best_bound": d.get("raw_best_bound"),
            "E_lower_bound_even": d.get("E_lower_bound_even")}
    if "hex" in d:
        h = d["hex"]
        rec = g.eval_hex(h)  # independent decode from 400-bit mask
        chosen = [i for i in range(NL) if (int(h, 16) >> i) & 1]
        local_from_hex = [g.free_to_orig.index(o) for o in chosen]
        # recompute directly from chosen local lines
        load = [0] * NP
        for i in local_from_hex:
            for p in g.lines[i]:
                load[p] += 1
        E = sum((v - 2) ** 2 for v in load)
        I = sum(v * (v - 1) // 2 for v in load)
        assert chosen == sorted(d["chosen_orig"])
        assert local_from_hex == sorted(d["chosen_local"])
        assert h == g.mask_hex(local_from_hex)
        assert E == rec["E"] == d["E_recomputed"] == d["E"]
        assert I == rec["I"] == d["I_recomputed"] == d["I"]
        assert I - 400 == d["Q"] and 2 * (I - 400) == E
        assert sum(load) == 800 and len(chosen) == 100
        assert not (set(chosen) & set(g.y0))
        assert {str(k): v for k, v in Counter(load).items()} == d["hist"]
        line.update({"E": E, "I": I, "Q": I - 400, "hist": dict(sorted(Counter(load).items())),
                     "hex": h, "overlap_Y0": len(set(chosen) & set(g.y0)),
                     "audit": "PASS"})
    print(json.dumps(line))

print("\n== LP relaxation probes ==")
lp = json.loads(Path("lp_probe.json").read_text())
for r in lp["variants"]:
    print(f"{r['name']}: success={r['success']} min_sumI={r['fun']} Q_lp={r['Q_lp']:.6g}")
