#!/usr/bin/env python3
"""Compact the full enumeration outputs into kit-sized JSONs.

Keeps per-target summaries (m>=5 counts, m and M histograms) for every
board, plus full circle detail (with points) for the first-appearance
targets. Full outputs are regenerated deterministically; their sha256 is
recorded in REGENERABLE-sha256.md.
"""
import json, sys, os, hashlib

FIRST_DETAIL = {  # board n -> targets whose circles get full detail
    28: ["11", "38"], 33: ["16"], 34: ["9", "13"], 36: ["46"],
    38: ["19"], 39: ["17"], 41: ["12", "62"],
}


def sha256(fn):
    h = hashlib.sha256()
    with open(fn, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def compact(fn_in, fn_out, detail_targets=None):
    j = json.load(open(fn_in))
    pt = {}
    for q, d in j["perTarget"].items():
        m_hist, M_hist = {}, {}
        for c in d["circles"]:
            m_hist[c["m"]] = m_hist.get(c["m"], 0) + 1
            M_hist[str(c["M"])] = M_hist.get(str(c["M"]), 0) + 1
        pt[q] = {"m5_count": d["m5_count"], "m_hist": m_hist, "M_hist": M_hist,
                 "n_circles": len(d["circles"])}
    out = {"n": j["n"], "targets": j["targets"], "triples": j["triples"],
           "records": j["records"], "circlesChecked": j["circlesChecked"],
           "assertFails": j["assertFails"], "perTarget": pt}
    det = {}
    if detail_targets:
        for q in detail_targets:
            det[q] = j["perTarget"][q]["circles"]
        out["first_appearance_detail"] = det
    json.dump(out, open(fn_out, "w"), sort_keys=True)
    return out


def main():
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    lines = ["# REGENERABLE full outputs", "",
             "Full per-circle outputs (with point lists for every m>=5 circle)",
             "are not part of the kit. They regenerate deterministically",
             "(3x byte-identical verified for n=28 and n=34):", ""]
    for fn in sorted(os.listdir(src)):
        if not fn.endswith(".json"):
            continue
        base = fn[:-5]
        if base.startswith("det-") or base.startswith("mut-"):
            continue  # rerun/mutation evidence, hashes optional
        full = os.path.join(src, fn)
        if base.startswith("main-"):
            n = int(base.split("-n")[1])
            out = compact(full, os.path.join(dst, base + "-compact.json"),
                          detail_targets=FIRST_DETAIL.get(n))
            lines.append(f"- `{full}` (sha256 {sha256(full)}): "
                         f"compact `{dst}/{base}-compact.json`")
        elif base.startswith("anchor-"):
            out = compact(full, os.path.join(dst, base + "-compact.json"))
            lines.append(f"- `{full}` (sha256 {sha256(full)}): "
                         f"compact `{dst}/{base}-compact.json`")
        else:
            pass
    open(os.path.join(dst, "REGENERABLE-sha256.md"), "w").write("\n".join(lines) + "\n")
    print("done")


if __name__ == "__main__":
    main()
