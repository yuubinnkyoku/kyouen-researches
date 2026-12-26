"""Compute exact line-collinearity histogram signatures for all 27,480 tracked
catalog covers and compare with round9 new-cover profiles."""
from __future__ import annotations
import gzip, json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from profile_new import load_cat, get_pt_lines, graph_data, sig_from_hists, GEOM, INV, NONS  # noqa: E402


def main():
    t0 = time.time()
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    pt_lines = get_pt_lines(lines)
    cat = load_cat()
    known = {}
    counts = Counter()
    for i, m in enumerate(cat):
        gd = graph_data(m, pt_lines, want_spectrum=False)
        assert gd["edges"] == 2400 and gd["triangles"] == 1600
        sig = sig_from_hists(gd["adj_hist"], gd["skew_hist"])
        counts[sig] += 1
        if sig not in known:
            known[sig] = dict(example_catalog_id=i, example_hex=hex(m),
                              adj_hist=gd["adj_hist"], skew_hist=gd["skew_hist"])
        if (i + 1) % 5000 == 0:
            print(f"known {i+1}/{len(cat)} elapsed={time.time()-t0:.1f}s classes={len(known)}", flush=True)
    classes = []
    for sig, v in known.items():
        classes.append(dict(count=counts[sig], **v))
    out = dict(n_catalog=len(cat), n_distinct_classes=len(classes), classes=classes,
               elapsed_s=time.time() - t0)
    (HERE / "known_catalog_hist_signatures.json").write_text(json.dumps(out, indent=1))
    print("known catalog", len(cat), "distinct exact hist signatures", len(classes), "elapsed", round(time.time() - t0, 1))
    # compare with stored known-only set (375 sigs, from raw C classes + known48 + B/C)
    stored = set()
    for fn in ("p5_02_c_analysis.json.gz", "p3_00_c_analysis.json.gz", "p3_01_c_analysis.json.gz",
               "B_pseudo_milp_analysis.json.gz", "C_outer_milp_analysis.json.gz"):
        d = json.load(gzip.open(INV / fn, "rt"))
        for h in d["hist_classes"]:
            stored.add(sig_from_hists({"2": 2400}, h["hist"]))
    ca = json.load(open(NONS / "cover_analysis.json"))
    for r in ca["records"]:
        gd = r["line_intersection_graph"]
        stored.add(sig_from_hists(gd["common_neighbors_adjacent_hist"], gd["common_neighbors_skew_hist"]))
    print("stored known sigs", len(stored), "all present in full catalog", all(s in known for s in stored), "missing", len(stored - set(known)))


if __name__ == "__main__":
    main()
