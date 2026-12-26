"""Build W(3,7) line-intersection instance + catalog-derived seed pools.

Writes only under scratch/new2covers-round6.
"""
import gzip, json, os, sys, time, hashlib
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "research", "experiments", "w37-3ovoid-plane-20261205"))
import wplane

geo = wplane.build(7)
lines = [tuple(L) for L in geo["iso_lines"]]
through = geo["lines_through"]
assert len(lines) == 400 and len(through) == 400
lsets = [set(L) for L in lines]
adj = [[j for j in range(400) if j != i and (lsets[i] & lsets[j])] for i in range(400)]
assert all(len(a) == 56 for a in adj)

with open(os.path.join(SCR, "instance.txt"), "w") as f:
    f.write("400 400\n")
    for i in range(400):
        f.write(" ".join(map(str, lines[i])) + "\n")
    for i in range(400):
        f.write(" ".join(map(str, adj[i])) + "\n")
    for p in range(400):
        f.write(" ".join(map(str, through[p])) + "\n")

Y0 = sorted(json.load(open(os.path.join(ROOT, "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json")))["solution"])
with open(os.path.join(SCR, "seed_Y0.txt"), "w") as f:
    f.write("\n".join(map(str, Y0)) + "\n")


def loads(S):
    L = [0] * 400
    for li in S:
        for p in lines[li]:
            L[p] += 1
    return L

assert all(x == 2 for x in loads(Y0))

# decode p5 catalog masks
p5path = os.path.join(ROOT, "research/experiments/w37-invariant-m4-census-20261226/output/p5_02_c_covers.tsv.gz")
rows = []
with gzip.open(p5path, "rt") as f:
    header = f.readline().rstrip("\n").split("\t")
    for ln in f:
        parts = ln.rstrip("\n").split("\t")
        rows.append(dict(zip(header, parts)))
print("p5 rows", len(rows), "header", header)
p5 = []
for r in rows:
    m = int(r["mask_hex"], 16)
    S = [i for i in range(400) if (m >> i) & 1]
    L = loads(S)
    okm4 = len(S) == 200 and all(x == 4 for x in L)
    if not okm4:
        print("BAD m4 decode idx", r["idx"], len(S), {x: L.count(x) for x in set(L)})
        break
    p5.append(S)
else:
    print("p5 all decoded as 200 lines with every point load 4; overlapsY0 sample", [len(set(S) & set(Y0)) for S in p5[:10]])
    print("tsv overlapY0 col sample", [int(r["overlap_Y0"]) for r in rows[:10]])
    print("sha sample", hashlib.sha256(np.array(sorted(p5[0]), dtype="<u2").tobytes()).hexdigest(), rows[0]["sha256"])

# other sources
def read_masks(path):
    out = []
    with gzip.open(path, "rt") as f:
        header = f.readline().rstrip("\n").split("\t")
        # locate mask column
        mi = None
        for cand in ("mask_hex", "mask", "lines_mask"):
            if cand in header:
                mi = header.index(cand)
        if mi is None:
            print("no mask col in", path, header); return out
        for ln in f:
            parts = ln.rstrip("\n").split("\t")
            try:
                m = int(parts[mi], 16)
            except Exception:
                continue
            S = [i for i in range(400) if (m >> i) & 1]
            out.append(S)
    return out

cat = {"p5_02": p5}
for src, fn in [("p3_00", "p3_00_c_covers.tsv.gz"), ("p3_01", "p3_01_c_covers.tsv.gz"),
                ("B_pseudo", "B_pseudo_milp_covers.tsv.gz"), ("C_outer", "C_outer_milp_covers.tsv.gz")]:
    try:
        A = read_masks(os.path.join(ROOT, "research/experiments/w37-invariant-m4-census-20261226/output", fn))
        good = [S for S in A if len(S) == 200 and all(x == 4 for x in loads(S))]
        print(src, "rows", len(A), "decoded valid m4", len(good))
        cat[src] = good
    except Exception as e:
        print(src, "skip", repr(e))

# Round5 14 certificates
r5 = {}
import glob
for path in sorted(glob.glob(os.path.join(ROOT, "research/experiments/w37-local-2covers-round5-20261226/candidates/*.json"))):
    d = json.load(open(path))
    r5[os.path.basename(path)[:-5]] = d["solution"]
print("round5 candidates", len(r5))

# K3310 etc maybe listed elsewhere; locate any tracked p3/p5 reps
out = {"Y0": Y0, "p5": p5, "round5": r5,
       "counts": {k: len(v) for k, v in cat.items()}}
for k, v in cat.items():
    if k != "p5": out[k] = v
# save compact as JSON lines / plain JSON
with open(os.path.join(SCR, "catalog.json"), "w") as f:
    json.dump(out, f)
with open(os.path.join(SCR, "y0.txt"), "w") as f:
    f.write("".join("%d\n" % x for x in Y0))
print("wrote instance/catalog; p5", len(p5), "other counts", {k: len(v) for k,v in cat.items() if k != 'p5'})
