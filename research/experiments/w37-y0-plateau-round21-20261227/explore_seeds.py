#!/usr/bin/env python3
"""Validate/extract E16 and E24 seeds and inspect their defect/neighbourhood structure."""
import json
from collections import Counter, defaultdict
from pathlib import Path
from geom import Geom, HERE, R18, R19

g = Geom()


def load_seeds_low():
    rows = []
    for ln in (R19 / "seeds_low.tsv").read_text().splitlines():
        E, h, src = ln.split("\t")
        rec = g.eval_hex(h)
        assert rec["E"] == int(E), (src, E, rec["E"])
        rows.append((int(E), h, src, rec))
    return rows


seeds = load_seeds_low()
print("seeds_low rows:", len(seeds), "E hist:", dict(sorted(Counter(x[0] for x in seeds).items())))
e16 = {}
e24 = {}
for E, h, src, rec in seeds:
    if E == 16:
        e16.setdefault(h, []).append(src)
    if E == 24:
        e24.setdefault(h, [])
        e24[h].append(src)
print("distinct E16:", len(e16), "distinct E24:", len(e24))

# round19 GLS VISIT E24 masks (validated)
gls_e24 = {}
for fn in ("smoke_gls.tsv", "gls_main.tsv"):
    for ln in (R19 / fn).read_text().splitlines():
        if not ln.startswith("VISIT\t"):
            continue
        f = ln.split("\t")
        E, h = int(f[4]), f[5]
        if E == 24 and h not in gls_e24:
            rec = g.eval_hex(h)
            assert rec["E"] == 24
            gls_e24[h] = (fn, f[2], f[3], rec)
print("distinct round19 GLS E24:", len(gls_e24))

# D from round19 analyze.py: original lines 103 and 117?
D_orig = set(g.orig_lines[103]) | set(g.orig_lines[117])
print("orig lines 103,117 points:", sorted(g.orig_lines[103]), sorted(g.orig_lines[117]))
print("D =", sorted(D_orig))


def inspect(rec, label):
    low, high = rec["low"], rec["high"]
    S = rec["key"]
    Sset = set(S)
    # selected lines touching each defect
    lowsel = {p: [i for i in g.inc[p] if i in Sset] for p in low}
    highsel = {p: [i for i in g.inc[p] if i in Sset] for p in high}
    touch = set()
    for p in low + high:
        for i in g.inc[p]:
            if i in Sset:
                touch.add(i)
    # points on selected lines that touch defects (all 8 points of each)
    pts_on_touch = set()
    for i in touch:
        pts_on_touch |= set(g.lines[i])
    # unselected lines through defect points
    cand_def = set()
    for p in low + high:
        for i in g.inc[p]:
            if i not in Sset:
                cand_def.add(i)
    # unselected lines through all points on selected lines touching defects
    cand_repair = set()
    for p in pts_on_touch:
        for i in g.inc[p]:
            if i not in Sset:
                cand_repair.add(i)
    # candidate lines intersecting at least one defect point OR one point of F (touch)
    # note unused selected lines are in complement as free candidates only after removal
    info = {
        "label": label,
        "E": rec["E"],
        "low": low,
        "high": high,
        "low_on_D": sorted(set(low) & D_orig),
        "high_on_D": sorted(set(high) & D_orig),
        "selected_lines_touching_defects": len(touch),
        "selected_line_multiplicity": dict(sorted(Counter(
            sum(1 for p in low + high if p in g.line_sets[i]) for i in touch).items())),
        "low_selected_counts": dict(sorted(Counter(len(v) for v in lowsel.values()).items())),
        "high_selected_counts": dict(sorted(Counter(len(v) for v in highsel.values()).items())),
        "points_on_touch_lines": len(pts_on_touch),
        "unselected_lines_through_defect_points": len(cand_def),
        "unselected_lines_through_points_of_touch_lines": len(cand_repair),
    }
    return info, {"lowsel": lowsel, "highsel": highsel, "touch": sorted(touch),
                  "pts_on_touch": sorted(pts_on_touch), "cand_def": sorted(cand_def),
                  "cand_repair": sorted(cand_repair)}


out = {"e16": [], "e24_examples": []}
seen16 = set()
for h, srcs in sorted(e16.items(), key=lambda kv: (kv[1][0])):
    rec = g.eval_hex(h)
    info, extra = inspect(rec, srcs[0])
    info["hex"] = h
    info["sources"] = srcs
    out["e16"].append(info)
    print("\nE16", srcs[0], "hex", h[:20] + "...")
    print(json.dumps({k: v for k, v in info.items() if k not in ("hex", "sources")}, indent=None))
    print("  touch selected lines:", extra["touch"])
    print("  touch line point sets:", {i: sorted(g.line_sets[i]) for i in extra["touch"]})

# all E24 supports and representative examples
supports = defaultdict(list)
for h, (fn, task, it, rec) in gls_e24.items():
    supports[(tuple(rec["low"]), tuple(rec["high"]))].append(h)
print("\nE24 GLS distinct ordered supports:", len(supports), "masks:", len(gls_e24))
# example from report
ex_hex = "8204a0a241140910988d00908502826220149041440c8481822109219022114025240a410520131109029104c28422502250"
ex_rec = g.eval_hex(ex_hex)
assert ex_rec["E"] == 24
info, extra = inspect(ex_rec, "round19_report_example")
info["hex"] = ex_hex
out["e24_examples"].append(info)
print("\nE24 example:", json.dumps({k: v for k, v in info.items() if k not in ("hex",)}, indent=None))
print("  touch selected lines:", len(extra["touch"]), extra["touch"])

# choose representatives: report example + round18 E24 seeds (up to several, spread) + GLS masks with distinct supports
# deterministic: round18 E24 seeds all 27; for GLS pick every support first mask until 24 more
out["e24_round18"] = []
for h, srcs in sorted(e24.items(), key=lambda kv: (kv[1][0])):
    rec = g.eval_hex(h)
    info, extra = inspect(rec, srcs[0])
    info["hex"] = h
    info["sources"] = srcs
    out["e24_round18"].append(info)
print("\nround18 E24 masks:", len(out["e24_round18"]),
      "touch-line counts:", dict(sorted(Counter(x["selected_lines_touching_defects"] for x in out["e24_round18"]).items())),
      "cand_def:", dict(sorted(Counter(x["unselected_lines_through_defect_points"] for x in out["e24_round18"]).items())))

(HERE / "explore_seeds.json").write_text(json.dumps(out, indent=1) + "\n")
print("\nE16 touch-line-count / cand_def summary:")
for x in out["e16"]:
    print(" ", x["hex"][:12], "low", x["low"], "high", x["high"], "touch", x["selected_lines_touching_defects"],
          "cand_def", x["unselected_lines_through_defect_points"], "pts_on_touch", x["points_on_touch_lines"],
          "cand_repair", x["unselected_lines_through_points_of_touch_lines"])
