#!/usr/bin/env python3
"""Independent analyzer/validator for round18 ls.exe TSV outputs.

Recomputes every best mask from the original tracked geometry:
  * mask is a set of 100 lines outside Y0 (disjoint from Y0 by bit check),
  * residual free-line loads at all 400 points, E=sum(load-2)^2,
  * E == reported bestE, E=2*I-800,
  * load histogram (number of points at each residual load),
  * if E==0: full 2-cover disjoint from Y0 (i.e. m=4 cover Y0 union Z);
    also skew-common-neighbour profile histogram for classification.
Usage: analyze.py file1.tsv [file2.tsv ...] [--json out.json]
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FRAME = ROOT / "research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt"


def load_geom():
    raw = FRAME.read_text().splitlines()
    lines = [tuple(map(int, raw[401 + i].split())) for i in range(400)]
    y0 = sorted(map(int, raw[801].split()))
    info = json.loads((HERE / "free_to_orig.json").read_text())
    free = info["free_to_orig"]
    assert sorted(free) == sorted(set(range(400)) - set(y0))
    return lines, set(y0), free


def check_mask(hexstr, lines, y0set, free):
    s = hexstr.strip()
    assert len(s) == 100, f"hex len {len(s)}"
    mask = int(s, 16)
    assert 0 <= mask < (1 << 400)
    bits = [i for i in range(400) if mask >> i & 1]
    assert len(bits) == 100, f"popcount {len(bits)}"
    assert not (set(bits) & y0set), "mask touches Y0"
    loads = [0] * 400
    for li in bits:
        for p in lines[li]:
            loads[p] += 1
    E = sum((l - 2) ** 2 for l in loads)
    I = sum(l * (l - 1) // 2 for l in loads)
    assert E == 2 * I - 800
    hist = Counter(loads)
    return {
        "E": E, "I": I, "load_hist": {str(k): hist[k] for k in sorted(hist)},
        "mask_orig_hex": s, "mask_free_hex": format(sum(1 << free.index(i) for i in bits), "075x"),
        "free_lines": [free.index(i) for i in bits],
    }


def profile_hist(bits, lines):
    """Skew-common-neighbour profile of induced 100-line intersection graph."""
    bset = list(bits)
    adj = {u: set() for u in bset}
    # two lines intersect iff share a point; precompute via point incidence
    p_lines = defaultdict(list)
    for u in bset:
        for p in lines[u]:
            p_lines[p].append(u)
    for p, us in p_lines.items():
        for i in range(len(us)):
            for j in range(i + 1, len(us)):
                adj[us[i]].add(us[j]); adj[us[j]].add(us[i])
    h = Counter()
    for i in range(len(bset)):
        u = bset[i]
        for j in range(i + 1, len(bset)):
            v = bset[j]
            if v in adj[u]:
                continue
            h[len(adj[u] & adj[v])] += 1
    return {str(k): h[k] for k in sorted(h)}, sum(len(x) for x in adj.values()) // 2


def parse_tsv(path):
    tasks, hits = [], []
    for ln in Path(path).read_text().splitlines():
        c = ln.split("\t")
        if c[0] == "TASK":
            mode = c[1]
            if mode in ("tabu", "sa"):
                tasks.append({"mode": mode, "task": int(c[2]), "steps": int(c[4]), "ms": float(c[5]),
                              "bestE": int(c[6]), "finalE": c[7], "hits": int(c[8]),
                              "firstStep": int(c[9]), "firstMs": float(c[10]), "hex": c[11],
                              "extra": c[12:]})
            elif mode == "descent":
                tasks.append({"mode": "descent", "task": int(c[2]), "steps": int(c[3]), "ms": float(c[4]),
                              "bestE": int(c[6]), "hex": c[7], "startE": int(c[8].split("=")[1])})
        elif c[0] == "HIT":
            mode = c[1]
            hits.append({"mode": mode, "task": int(c[2]), "step": int(c[3]), "ms": float(c[4]),
                         "E": int(c[5]), "hex": c[6], "extra": c[7:]})
    return tasks, hits


def main():
    args = sys.argv[1:]
    outjson = None
    if "--json" in args:
        i = args.index("--json"); outjson = args[i + 1]; args = args[:i] + args[i + 2:]
    lines, y0set, free = load_geom()
    all_summary = {}
    for path in args:
        tasks, hits = parse_tsv(path)
        mode = tasks[0]["mode"] if tasks else (hits[0]["mode"] if hits else "?")
        bests = Counter(t["bestE"] for t in tasks)
        starts = Counter(t.get("startE") for t in tasks if "startE" in t)
        masks = {}
        for t in tasks:
            r = check_mask(t["hex"], lines, y0set, free)
            assert r["E"] == t["bestE"], (path, t["task"], r["E"], t["bestE"])
            masks.setdefault(t["hex"], []).append(t["task"])
        valid = [m for m in masks if check_mask(m, lines, y0set, free)["E"] == 0]
        rec = {"mode": mode, "tasks": len(tasks), "hits": len(hits), "valid_E0_tasks": len(valid),
               "bestE_hist": {str(k): v for k, v in sorted(bests.items())},
               "minE": min(bests) if bests else None,
               "distinct_best_masks": len(masks),
               "mean_steps": round(sum(t["steps"] for t in tasks) / len(tasks), 1) if tasks else 0,
               "total_steps": sum(t["steps"] for t in tasks)}
        if mode == "descent":
            rec["startE_hist"] = {str(k): v for k, v in sorted(starts.items())}
            rec["mean_startE"] = round(sum(k * v for k, v in starts.items()) / max(1, len(tasks)), 2)
        if valid:
            rec["valid_masks"] = []
            for m in valid:
                r = check_mask(m, lines, y0set, free)
                ph, edges = profile_hist([i for i in range(400) if int(m, 16) >> i & 1], lines)
                r["profile"] = ph; r["induced_edges"] = edges
                rec["valid_masks"].append(r)
        # summary of defect histograms for low-bestE masks
        low = {}
        for e in sorted(bests)[:6]:
            hs = Counter()
            for t in tasks:
                if t["bestE"] == e:
                    r = check_mask(t["hex"], lines, y0set, free)
                    hs[tuple(sorted((k, v) for k, v in r["load_hist"].items() if k != "2"))] += 1
            low[str(e)] = {str(k): v for k, v in hs.items()}
        rec["lowE_load_defects"] = low
        all_summary[Path(path).name] = rec
        print(f"== {Path(path).name} mode={mode} tasks={len(tasks)} hits={len(hits)} valid={len(valid)} minE={rec['minE']} distinctBest={len(masks)} totalSteps={rec['total_steps']}")
        if mode == "descent":
            print(f"   startE mean={rec['mean_startE']} hist={rec['startE_hist']}")
        print(f"   bestE_hist={rec['bestE_hist']}")
        for e, hs in low.items():
            if int(e) <= 24:
                print(f"   E={e} defect(load:count excluding2) -> {hs}")
    if outjson:
        Path(outjson).write_text(json.dumps(all_summary, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
