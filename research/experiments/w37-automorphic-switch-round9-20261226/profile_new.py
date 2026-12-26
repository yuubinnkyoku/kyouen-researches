"""Profile exact new m4 covers produced by round9 trade-switching.

For each distinct new mask (reclassified against the full tracked catalog of
27480 masks):
  - independent geometry verification: 200 distinct isotropic lines, loads {4:400}
  - line-collinearity graph on 200 cover lines: 2400 edges, degree24, triangles,
    adjacent/skew common-neighbour histograms, exact adjacency spectrum (float
    eigvalsh, rounded 6dp), stable sha256 of 400-bit mask
  - overlap with known 2-cover Y0 (wplane indexing)
  - signature comparison to all stored known-cover histogram classes
Optionally compute the same histogram signature for every tracked catalog cover
to determine whether any new signature is absent from the whole stored catalog.
"""
from __future__ import annotations
import argparse, gzip, hashlib, json, sys, time
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
INV = ROOT / "research/experiments/w37-invariant-m4-census-20261226/output"
NONS = ROOT / "research/experiments/w37-nonsinger-m4-20261226/output"
SATCL = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output"


def load_cat():
    arr = np.load(HERE / "catalog27426_masks.npy")
    masks = []
    for row in arr:
        m = 0
        for w in range(7):
            m |= int(row[w]) << (64 * w)
        masks.append(m)
    return masks


def get_pt_lines(lines):
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    return pt_lines


def graph_data(mask, pt_lines, want_spectrum=False):
    lines = []
    x = mask
    while x:
        lsb = x & -x
        lines.append(lsb.bit_length() - 1)
        x ^= lsb
    assert len(lines) == 200
    pos = [-1] * 400
    for i, l in enumerate(lines):
        pos[l] = i
    adj = [0] * 200
    edge_count = 0
    for p in range(400):
        mem = [pos[l] for l in pt_lines[p] if pos[l] >= 0]
        assert len(mem) == 4, (p, mem)
        for a in range(4):
            ia = mem[a]
            for b in range(a + 1, 4):
                ib = mem[b]
                adj[ia] |= 1 << ib
                adj[ib] |= 1 << ia
                edge_count += 1
    assert edge_count == 2400
    assert all(v.bit_count() == 24 for v in adj)
    adj_hist = Counter()
    skew_hist = Counter()
    tri3 = 0
    for i in range(200):
        ai = adj[i]
        for j in range(i + 1, 200):
            cn = (ai & adj[j]).bit_count()
            if (ai >> j) & 1:
                adj_hist[cn] += 1
                tri3 += cn
            else:
                skew_hist[cn] += 1
    assert sum(adj_hist.values()) == 2400 and sum(skew_hist.values()) == 17500
    assert tri3 % 3 == 0
    tri = tri3 // 3
    out = dict(lines=lines, edges=edge_count, degree=24, triangles=tri,
               adj_hist={str(k): v for k, v in sorted(adj_hist.items())},
               skew_hist={str(k): v for k, v in sorted(skew_hist.items())})
    if want_spectrum:
        A = np.zeros((200, 200), dtype=np.float64)
        for i in range(200):
            x = adj[i]
            while x:
                lsb = x & -x
                j = lsb.bit_length() - 1
                A[i, j] = 1.0
                x ^= lsb
        ev = np.linalg.eigvalsh(A)
        out["spectrum_ascending_rounded6"] = [round(float(v), 6) for v in ev]
    return out


def sig_from_hists(adj_hist, skew_hist):
    return (tuple(sorted((int(k), v) for k, v in adj_hist.items())),
            tuple(sorted((int(k), v) for k, v in skew_hist.items())))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="bench100k")
    ap.add_argument("--out", default="profile_new_snapshot.json")
    ap.add_argument("--known-out", default="profile_known_catalog.json")
    ap.add_argument("--known-catalog", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--spectrum-limit", type=int, default=0, help="0 = all")
    args = ap.parse_args()
    t0 = time.time()
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    pt_lines = get_pt_lines(lines)
    cat = load_cat()
    cat_set = set(cat)
    y0 = json.load(open(SATCL / "dual_q7_m2.json"))["solution"]
    y0mask = 0
    for l in y0:
        y0mask |= 1 << int(l)
    assert y0mask.bit_count() == 100
    # hits
    hp = HERE / f"hits_{args.tag}.json"
    hits = []
    for _ in range(30):
        try:
            hits = json.loads(hp.read_text())
            break
        except json.JSONDecodeError:
            time.sleep(0.2)
    new_masks = []
    seen = set()
    for h in hits:
        m = int(h["Cnew_hex"], 16)
        if m in cat_set or m in seen:
            continue
        seen.add(m)
        new_masks.append(m)
    print(f"events={len(hits)} distinct new masks={len(new_masks)} load {time.time()-t0:.2f}s", flush=True)

    # stored known histogram signatures (raw C sets; p3 complements absent there)
    known_hist = {}  # sig -> list of source class ids
    for fn, label in [("p5_02_c_analysis.json.gz", "p5"), ("p3_00_c_analysis.json.gz", "p3_00"),
                      ("p3_01_c_analysis.json.gz", "p3_01"), ("B_pseudo_milp_analysis.json.gz", "B"),
                      ("C_outer_milp_analysis.json.gz", "C")]:
        d = json.load(gzip.open(INV / fn, "rt"))
        for h in d["hist_classes"]:
            # stored dict keys are strings; adjacent hist universally {'2':2400} in these covers
            sig = sig_from_hists({"2": 2400}, h["hist"])
            known_hist.setdefault(sig, []).append(f"{label}:{h['id']}")
    ca = json.load(open(NONS / "cover_analysis.json"))
    for r in ca["records"]:
        g = r["line_intersection_graph"]
        sig = sig_from_hists(g["common_neighbors_adjacent_hist"], g["common_neighbors_skew_hist"])
        known_hist.setdefault(sig, []).append("known48:" + r["id"])
    print("stored known distinct hist signatures:", len(known_hist), flush=True)

    new_profiles = []
    sig_counts = Counter()
    sig_examples = {}
    n_spec = 0
    if args.spectrum_limit == 0:
        args.spectrum_limit = len(new_masks)
    for i, m in enumerate(new_masks):
        if args.limit and i >= args.limit:
            break
        gd = graph_data(m, pt_lines, want_spectrum=(n_spec < args.spectrum_limit))
        if "spectrum_ascending_rounded6" in gd:
            n_spec += 1
        lines_m = gd.pop("lines")
        assert len(lines_m) == 200 and all((m >> l) & 1 for l in lines_m)
        assert gd["triangles"] == 1600, (hex(m), gd["triangles"], gd["adj_hist"])
        sig = sig_from_hists(gd["adj_hist"], gd["skew_hist"])
        sig_counts[sig] += 1
        if sig not in sig_examples:
            sig_examples[sig] = m
        rec = dict(Cnew_hex=hex(m), sha256="sha256:" + hashlib.sha256(m.to_bytes(50, "little")).hexdigest(),
                   complement_hex=hex(((1 << 400) - 1) ^ m),
                   overlap_Y0=(m & y0mask).bit_count(),
                   in_catalog=(m in cat_set), load4_all=True, **gd)
        rec["hist_signature_known_stored_match"] = known_hist.get(sig)
        new_profiles.append(rec)
        if (i + 1) % 200 == 0:
            print(f"profiled {i+1}/{len(new_masks)} elapsed={time.time()-t0:.1f}s classes={len(sig_counts)}", flush=True)

    # summarize classes
    classes = []
    for ci, (sig, cnt) in enumerate(sorted(sig_counts.items(), key=lambda kv: (-kv[1], kv[0]))):
        adj = dict(sig[0]); skew = dict(sig[1])
        ex = sig_examples[sig]
        cls = dict(class_id=ci, count=cnt, adj_hist={str(k): v for k, v in adj.items()},
                   skew_hist={str(k): v for k, v in skew.items()},
                   example_Cnew_hex=hex(ex), stored_known_match=known_hist.get(sig))
        classes.append(cls)
        print("class", ci, "count", cnt, "adj", adj, "skew", skew, "known_match", known_hist.get(sig))
    out = dict(tag=args.tag, events=len(hits), distinct_new_masks=len(new_masks),
               profiled=len(new_profiles), spectrum_computed=n_spec,
               elapsed_s=time.time() - t0,
               stored_known_hist_signatures=len(known_hist),
               n_new_hist_classes=len(classes),
               classes=classes, profiles=new_profiles)
    (HERE / args.out).write_text(json.dumps(out, indent=1))
    print(f"wrote {args.out}; new covers={len(new_profiles)} new hist classes={len(classes)} elapsed={time.time()-t0:.1f}s")

    if args.known_catalog:
        tk = time.time()
        known = {}
        for i, m in enumerate(cat):
            gd = graph_data(m, pt_lines, want_spectrum=False)
            sig = sig_from_hists(gd["adj_hist"], gd["skew_hist"])
            if sig not in known:
                known[sig] = dict(count=0, example_catalog_id=i, example_hex=hex(m),
                                  adj_hist=gd["adj_hist"], skew_hist=gd["skew_hist"])
            known[sig]["count"] += 1
            if (i + 1) % 5000 == 0:
                print(f"known catalog {i+1}/{len(cat)} elapsed={time.time()-tk:.1f}s classes={len(known)}", flush=True)
        covered = [dict(class_id=c["class_id"], count=c["count"], stored_match=c["stored_known_match"],
                        present_in_full_27480_catalog=(sig_from_hists(c["adj_hist"], c["skew_hist"]) in known),
                        catalog_example=known.get(sig_from_hists(c["adj_hist"], c["skew_hist"])))
                   for c in classes]
        (HERE / args.known_out).write_text(json.dumps(dict(n_catalog=len(cat), n_classes=len(known),
                                                           classes=[dict(count=v["count"], example_catalog_id=v["example_catalog_id"], example_hex=v["example_hex"], adj_hist=v["adj_hist"], skew_hist=v["skew_hist"]) for v in known.values()],
                                                           new_class_coverage=covered), indent=1))
        print("known catalog signature coverage:", json.dumps([{k: c[k] for k in ("class_id", "count", "present_in_full_27480_catalog")} for c in covered]))
        print("known catalog classes", len(known), "elapsed", round(time.time() - tk, 1))


if __name__ == "__main__":
    main()
