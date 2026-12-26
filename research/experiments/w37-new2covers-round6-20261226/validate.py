"""Independently verify all valid-looking raw outputs and characterize profiles.

Reads only files under scratch/new2covers-round6; writes candidates_round6/,
summary.json and summary.txt there.
"""
import collections, glob, hashlib, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "research", "experiments", "w37-3ovoid-plane-20261205"))
import wplane
import numpy as np

geo = wplane.build(7)
lines = [tuple(L) for L in geo["iso_lines"]]
through = geo["lines_through"]
lsets = [set(L) for L in lines]
adj_sets = [set(j for j in range(400) if j != i and (lsets[i] & lsets[j])) for i in range(400)]
Y0 = sorted(json.load(open(os.path.join(ROOT, "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json")))["solution"])
cat = json.load(open(os.path.join(SCR, "catalog.json")))
KNOWN = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}
REFS = {"Y0": Y0}
for k, v in cat["round5"].items():
    REFS["r5_" + k] = sorted(v)
for nm in ("q7_m2_seed1", "q7_m2_seed2"):
    pass


def parse_raw(path):
    meta = {}
    vals = []
    try:
        for ln in open(path):
            if ln.startswith("#"):
                for tok in ln[1:].split():
                    if "=" in tok:
                        k, v = tok.split("=", 1)
                        meta[k] = v
            else:
                toks = ln.replace(",", " ").split()
                for t in toks:
                    if re.fullmatch(r"\d+", t):
                        vals.append(int(t))
    except Exception:
        return None, None
    return meta, vals


def characterize(S):
    S = sorted(S)
    assert len(S) == 100 and len(set(S)) == 100 and all(0 <= x < 400 for x in S)
    loads = [0] * 400
    for li in S:
        for p in lines[li]:
            loads[p] += 1
    prof = {str(k): loads.count(k) for k in sorted(set(loads))}
    ok = prof == {"2": 400}
    # induced adjacency
    G = {u: set(v for v in S if v in adj_sets[u]) for u in S}
    degs = collections.Counter(len(G[u]) for u in S)
    h_adj = collections.Counter()
    h_non = collections.Counter()
    for i, u in enumerate(S):
        nu = G[u]
        for v in S[i + 1:]:
            c = len(nu & G[v])
            if v in nu:
                h_adj[c] += 1
            else:
                h_non[c] += 1
    hist = {k: h_non.get(k, 0) for k in range(0, 9) if h_non.get(k, 0) or True}
    compact = {k: v for k, v in h_non.items() if v}
    label = "NEW_profile"
    for k, v in KNOWN.items():
        if compact == v:
            label = k
    return {
        "solution": S,
        "sha256_sorted_csv": hashlib.sha256(",".join(map(str, S)).encode()).hexdigest(),
        "size": len(S), "distinct": len(set(S)),
        "load_profile": prof, "all_loads_2": ok,
        "degree_histogram": dict(sorted(degs.items())),
        "adjacent_common_neighbor_hist": {str(k): v for k, v in sorted(h_adj.items())},
        "nonadjacent_common_neighbor_hist": {str(k): v for k, v in sorted(h_non.items())},
        "profile_label": label,
        "overlap_Y0": len(set(S) & set(Y0)),
        "overlaps_round5": {k: len(set(S) & set(v)) for k, v in cat["round5"].items()},
    }


def main():
    outdir = os.path.join(SCR, "candidates_round6")
    os.makedirs(outdir, exist_ok=True)
    paths = []
    for pat in ("*.txt", "results/**/*.txt", "results/**/**/*.txt"):
        paths += glob.glob(os.path.join(SCR, pat), recursive=True)
    paths = sorted(set(os.path.abspath(p) for p in paths))
    previous = {}
    sumpath = os.path.join(SCR, "summary.json")
    if os.path.exists(sumpath):
        try:
            previous = {r["sha256_sorted_csv"]: r for r in json.load(open(sumpath))}
        except Exception:
            previous = {}
    records = {}
    raw_hits = []
    for p in paths:
        if "/candidates_round6/" in p.replace("\\", "/"):
            continue
        base = os.path.basename(p)
        if base.startswith(("test_", "catalog", "summary")):
            continue
        meta, vals = parse_raw(p)
        if not meta or vals is None:
            continue
        # candidate files: header I=400 or VALID in name or log FOUND lines handled separately
        looks = meta.get("I") == "400" or "valid_w" in base or (base.endswith("_candidate.txt") and meta.get("I") == "400")
        if not looks:
            continue
        if len(vals) < 100:
            continue
        S = vals[:100]
        if len(vals) != 100:
            # candidate file might have appended data? report
            print("WARN vals len", len(vals), p)
        rec = characterize(S)
        if not rec["all_loads_2"]:
            print("INVALID marked candidate", os.path.relpath(p, SCR), rec["load_profile"])
            continue
        sha = rec["sha256_sorted_csv"]
        raw_hits.append({"raw": os.path.relpath(p, SCR), "sha": sha, "label": rec["profile_label"], "meta": meta})
        if sha in records:
            records[sha]["raw_files"].append(os.path.relpath(p, SCR))
            continue
        rec["raw_files"] = [os.path.relpath(p, SCR)]
        rec["search_meta"] = meta
        # also try locate log with FOUND/VALID
        records[sha] = rec
        name = os.path.splitext(base)[0]
        rec["candidate_id"] = name
        outpath = os.path.join(outdir, name + ".json")
        saved = {k: v for k, v in rec.items() if k not in ("search_meta",)}
        saved["search_meta"] = meta
        saved["status"] = "verified: 100 distinct isotropic lines, all 400 points load 2"
        with open(outpath, "w") as f:
            json.dump(saved, f, indent=1)
    # Also discover FOUND lines in logs that might lack corresponding candidate? ls writes file so covered.
    recs = sorted(records.values(), key=lambda r: (r["profile_label"], r["sha256_sorted_csv"]))
    json.dump(recs, open(sumpath, "w"), indent=1)
    cnt = collections.Counter(r["profile_label"] for r in recs)
    lines_out = []
    lines_out.append("unique verified 2-covers: %d" % len(recs))
    for r in recs:
        lines_out.append("%s label=%s ovY0=%d sha=%s raw=%s" % (
            r["candidate_id"], r["profile_label"], r["overlap_Y0"], r["sha256_sorted_csv"][:16],
            ",".join(r["raw_files"])))
    # overlaps with known round5 max/min
    for r in recs:
        ovs = r["overlaps_round5"]
        lines_out.append("  %s maxOvRound5=%s" % (r["candidate_id"], max(ovs.values())))
    lines_out.append("profile counts: " + json.dumps(cnt, sort_keys=True))
    open(os.path.join(SCR, "summary.txt"), "w").write("\n".join(lines_out) + "\n")
    print("\n".join(lines_out))


if __name__ == "__main__":
    main()
