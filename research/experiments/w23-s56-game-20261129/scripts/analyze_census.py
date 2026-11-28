#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Summarize the census JSONs of the W_23 s=4/5/6 games into a report-ready
summary (layer tables, family cross-tabs, reach profiles, move profiles).
Writes output/summary_analysis.json and prints a human-readable digest."""
import json
import sys
from collections import defaultdict

BASE = "output"


def load(s):
    with open(f"{BASE}/census_w23_s{s}.json") as f:
        return json.load(f)


def table3(rows):
    """rows = [k, g, c, count] -> nested dict"""
    t = defaultdict(dict)
    for k, g, c, cnt in rows:
        t[k][c] = t[k].get(c, 0) + cnt
    return t


def table4(rows):
    t = defaultdict(dict)
    for k, g, c, mv, cnt in rows:
        t[(k, c)][mv] = t[(k, c)].get(mv, 0) + cnt
    return t


def main():
    out = {}
    for s in (4, 5, 6):
        d = load(s)
        res = {"s": s, "checks": d["checks"], "terminal_type_counts": d["terminal_type_counts"]}
        # layer x G
        layers = {}
        for k, g, v in d["xkg"]:
            layers.setdefault(k, {})[g] = v
        res["layers"] = {str(k): layers[k] for k in sorted(layers)}
        # class signatures
        sig = table3(d["xkg_sig"])
        res["sig_by_k"] = {str(k): {str(c): v for c, v in sig[k].items()} for k in sorted(sig)}
        # reach aggregated over sig (rows are [k, g, sig, reach, count])
        reach = table4(d["xkg_reach"])
        reach_by_k = defaultdict(dict)
        for (k, c), h in reach.items():
            for rr, v in h.items():
                reach_by_k[k][rr] = reach_by_k[k].get(rr, 0) + v
        res["reach_by_k"] = {str(k): {str(rr): v for rr, v in reach_by_k[k].items()} for k in sorted(reach_by_k)}
        # moves per (k, sig)
        mv = table4(d["xkg_moves"])
        res["moves_by_k_sig"] = {
            f"{k},{c}": {str(m): v for m, v in h.items()} for (k, c), h in sorted(mv.items())
        }
        # multiplicity histograms aggregated over G (G is parity-determined, so
        # the histogram per k is the interesting object; keep the G split too)
        for name, key in (("m8", "xkg_m8"), ("m11", "xkg_m11"), ("m12", "xkg_m12"),
                          ("m16", "xkg_m16"), ("mT", "xkg_mT"), ("c8", "xkg_c8")):
            t = table3(d[key])
            res[f"{name}_by_k"] = {str(k): {str(c): v for c, v in t[k].items()} for k in sorted(t)}
        # does any multiplicity class split G within a layer? (expect: no)
        splits = []
        for key in ("xkg_m8", "xkg_m11", "xkg_m12", "xkg_m16", "xkg_mT", "xkg_c8"):
            per = defaultdict(dict)  # (k, class) -> {g: count}
            for k, g, c, cnt in d[key]:
                per[(k, c)][g] = per[(k, c)].get(g, 0) + cnt
            for (k, c), gg in per.items():
                if len(gg) > 1:
                    splits.append((key, k, c, gg))
        res["g_splits_by_class"] = splits
        # sig classes splitting G (expect: no)
        sig_split = []
        per = defaultdict(dict)
        for k, g, c, cnt in d["xkg_sig"]:
            per[(k, c)][g] = per[(k, c)].get(g, 0) + cnt
        for (k, c), gg in per.items():
            if len(gg) > 1:
                sig_split.append((k, c, gg))
        res["g_splits_by_sig"] = sig_split
        out[f"s{s}"] = res
    with open(f"{BASE}/summary_analysis.json", "w") as f:
        json.dump(out, f, indent=1)

    # human digest
    for s in (4, 5, 6):
        r = out[f"s{s}"]
        print(f"===== s={s} =====")
        print("layers (k: {G: count}):", {int(k): v for k, v in sorted(r["layers"].items(), key=lambda x: int(x[0]))})
        print("G splits by class:", len(r["g_splits_by_class"]), "by sig:", len(r["g_splits_by_sig"]))
        print("reach by k:", {int(k): v for k, v in sorted(r["reach_by_k"].items(), key=lambda x: int(x[0]))})
        print()


if __name__ == "__main__":
    main()
