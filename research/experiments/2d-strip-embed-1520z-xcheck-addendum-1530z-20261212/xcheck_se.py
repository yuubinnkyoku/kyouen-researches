#!/usr/bin/env python3
# xcheck_se.py — independent third-party cross-check of 2d-strip-embed-1520z-20261212 (K2202).
# Independent implementation: Bareiss fraction-free determinant predicate (no code shared
# with the kit's cofactor det4, bbox_analyze.py, embed_gen.py, or ablib Ptolemy),
# own dihedral-box routine (sign/swap enumeration instead of the kit's bit-flag loop),
# own full-propagation embedding closure.
import json, subprocess, sys
from itertools import combinations

BASE = "/home/user/kit_se/"

# ---------- independent predicate: Bareiss fraction-free elimination ----------
def bareiss_det4(m):
    # fraction-free Gaussian elimination (Bareiss) on a 4x4 integer matrix
    a = [row[:] for row in m]
    n = 4
    prev = 1
    for k in range(n - 1):
        # pivot: pick nonzero in column k at/below row k
        piv = None
        for r in range(k, n):
            if a[r][k] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != k:
            a[k], a[piv] = a[piv], a[k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) // prev
            a[i][k] = 0
        prev = a[k][k]
    return a[n - 1][n - 1]

def forbidden_quad_bareiss(p, q, r, s):
    m = [[p[0]*p[0]+p[1]*p[1], p[0], p[1], 1],
         [q[0]*q[0]+q[1]*q[1], q[0], q[1], 1],
         [r[0]*r[0]+r[1]*r[1], r[0], r[1], 1],
         [s[0]*s[0]+s[1]*s[1], s[0], s[1], 1]]
    return bareiss_det4(m) == 0

def verify_pts(pts):
    bad = 0
    for quad in combinations(range(len(pts)), 4):
        if forbidden_quad_bareiss(*(pts[i] for i in quad)):
            bad += 1
    return bad

# sanity checks of the predicate (known forbidden / allowed quads)
assert forbidden_quad_bareiss((0,0),(1,0),(2,0),(3,0))          # collinear
assert forbidden_quad_bareiss((0,0),(1,0),(0,1),(1,1))         # unit square concyclic
assert forbidden_quad_bareiss((0,0),(2,0),(0,2),(2,2))         # square
assert not forbidden_quad_bareiss((0,0),(1,0),(0,1),(2,3))     # generic 4 points
assert not forbidden_quad_bareiss((0,0),(1,0),(0,1),(1,2))     # non-rect parallelogram
PREDICATE_OK = 5

# ---------- own dihedral box enumeration ----------
def tight_boxes(pts):
    # 8 dihedral images: (sx*x, sy*y), (sx*y, sy*x) for sx,sy in {+1,-1}
    boxes = set()
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    for swap in (False, True):
        for sx in (1, -1):
            for sy in (1, -1):
                if swap:
                    ex = (max(ys) - min(ys)) + 1 if sy == 1 else None
                # compute directly
                if swap:
                    us = [sy * p[1] for p in pts]
                    vs = [sx * p[0] for p in pts]
                else:
                    us = [sx * p[0] for p in pts]
                    vs = [sy * p[1] for p in pts]
                boxes.add((max(us) - min(us) + 1, max(vs) - min(vs) + 1))
    return sorted(boxes)

# ---------- load witnesses ----------
def load_witness(fn, a_expect, b_expect, T_expect):
    d = json.load(open(BASE + "witnesses/" + fn))
    assert d["a"] == a_expect and d["b"] == b_expect and d["T"] == T_expect, fn
    w = d["witness"]
    assert len(w) == T_expect and len(set(w)) == T_expect, fn
    pts = [(i // d["b"], i % d["b"]) for i in w]  # (x, y)
    # cross-check against witnessXY when present
    if "witnessXY" in d and d["witnessXY"]:
        wxy = [tuple(p) for p in d["witnessXY"]]
        assert sorted(wxy) == sorted(pts), fn + " witnessXY mismatch"
    return {"a": d["a"], "b": d["b"], "T": d["T"], "pts": pts, "fn": fn}

W = []
for a in range(8, 18):
    fn = "ext88_8x8_15.json" if a == 8 else f"extdiag_{a}x{a}_{a+7}.json"
    W.append({"group": "chain", "src": f"chain a={a}", **load_witness(fn, a, a, 15 if a == 8 else a + 7)})
for a in range(15, 41):
    grp = "extras" if a <= 25 else "extras2"
    W.append({"group": grp, "src": f"{grp} a={a}", **load_witness(f"extras_{a}x{a}.json", a, a, json.load(open(BASE + "witnesses/extras_%dx%d.json" % (a, a)))["T"])})
# baseline published witnesses with point sets
PUB = [
    {"group": "pub", "src": "pub (7,7)@14", **load_witness("cal_77_14.json", 7, 7, 14)},
    {"group": "pub", "src": "pub (7,9)@16", **load_witness("cp5_7x9_16.json", 7, 9, 16)},
    {"group": "pub", "src": "pub (7,12)@18", **load_witness("cp5_7x12_18.json", 7, 12, 18)},
    {"group": "pub", "src": "pub (8,8)@15", **load_witness("ext88_8x8_15.json", 8, 8, 15)},
    {"group": "pub", "src": "pub (8,9)@17", **load_witness("cp5_8x9_17.json", 8, 9, 17)},
    {"group": "pub", "src": "pub (9,9)@16", **load_witness("extdiag_9x9_16.json", 9, 9, 16)},
]

OK = 0; BAD = 0
def check(name, cond, detail=""):
    global OK, BAD
    if cond: OK += 1; print(f"OK   {name} {detail}")
    else:    BAD += 1; print(f"BAD  {name} {detail}")

# ---------- X2: verify all 36 witnesses with Bareiss + recompute tight boxes ----------
boxes_pub = {w["source"]: w for w in json.load(open(BASE + "output/boxes.json"))["witnesses"]}
allbad = 0
for w in W:
    bad = verify_pts(w["pts"])
    allbad += bad
    tb = tight_boxes(w["pts"])
    exp = [tuple(b) for b in boxes_pub[w["src"]]["tightBoxes"]]
    if bad or sorted(tb) != sorted(exp):
        print(f"  witness {w['src']}: bad={bad} mine={tb} pub={exp}")
check("X2a all-36-witnesses Bareiss forbidden=0", allbad == 0, f"total_bad={allbad}")
mismatch = [w["src"] for w in W if sorted(tight_boxes(w["pts"])) != sorted(tuple(b) for b in boxes_pub[w["src"]]["tightBoxes"])]
check("X2b tight boxes 36/36 match boxes.json", not mismatch, str(mismatch))
check("X2c T values match boxes.json", all(boxes_pub[w["src"]]["T"] == w["T"] for w in W))

# ---------- X3: full-propagation closure vs improved_faces.json ----------
AUDIT = [(w, b) for w in range(7, 18) for b in range(w, 25)]  # 7<=w<=17, w<=b<=24
def canon(w, b): return (min(w, b), max(w, b))

baseline = {}
for w in W + PUB:
    sa, sb = w["a"], w["b"]
    for (cw, cb) in AUDIT:
        if (sa <= cw and sb <= cb) or (sb <= cw and sa <= cb):
            if w["T"] > baseline.get((cw, cb), (0,))[0]:
                baseline[(cw, cb)] = (w["T"], w["src"] + " src")

def closure(box_witnesses):
    new = dict(baseline)
    for w in box_witnesses:
        for (ew, eh) in tight_boxes(w["pts"]):
            for (cw, cb) in AUDIT:
                if (ew <= cw and eh <= cb) or (eh <= cw and ew <= cb):
                    if w["T"] > new.get((cw, cb), (0,))[0]:
                        new[(cw, cb)] = (w["T"], w["src"], (ew, eh))
    return new

new36 = closure(W)                 # 36 witnesses' boxes (kit scope)
new_all = closure(W + PUB)         # + the 6 published baseline witnesses' boxes

imp_pub = {(f["face"][0], f["face"][1]): f for f in json.load(open(BASE + "output/improved_faces.json"))["faces"]}
imp36 = {k: v for k, v in new36.items() if v[0] > baseline.get(k, (0,))[0]}
imp_all = {k: v for k, v in new_all.items() if v[0] > baseline.get(k, (0,))[0]}

check("X3a improved-face count (36-box closure) == 83", len(imp36) == 83, f"mine={len(imp36)} pub={len(imp_pub)}")
same = True
for k, f in imp_pub.items():
    m = imp36.get(k)
    if m is None or m[0] != f["newLower"] or baseline.get(k, (0,))[0] != f["baseline"] or tuple(f["box"]) != m[2] or f["source"] != m[1].replace("chain ", "chain ").replace("extras2 ", "extras2 "):
        same = False
        print("  face mismatch:", k, "pub:", f, "mine:", m, "baseline:", baseline.get(k))
extra = set(imp36) - set(imp_pub)
missing = set(imp_pub) - set(imp36)
check("X3b all 83 faces field-identical (newLower/baseline/source/box)", same and not extra and not missing, f"extra={sorted(extra)} missing={sorted(missing)}")
# completeness: do the 6 pub witnesses' own tight boxes add improvements?
extra_all = {k: v for k, v in imp_all.items() if k not in imp36}
check("X3c pub-witness tight boxes add no further improved faces", not extra_all, f"added={sorted(extra_all)}")
for w in PUB:
    print(f"  pub tight box {w['src']}: {tight_boxes(w['pts'])}")

# ---------- X4: frontier witnesses regeneration + verification ----------
fw = json.load(open(BASE + "output/frontier_witnesses.json"))["frontier"]
fw_ok = True
for f in fw:
    (w_, b_) = f["face"]; T = f["T"]
    src = f["source"]  # e.g. "chain a=11"
    grp, a_s = src.split(" a=")
    a = int(a_s)
    srcw = next(x for x in W if x["src"] == src)
    pts = srcw["pts"]
    # regenerate: find translation with d=0 identity placing pts in the face board
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    mnx, mny = min(xs), min(ys)
    emb = [(x - mnx, y - mny) for (x, y) in pts]
    ex = max(x for x, y in emb) + 1; ey = max(y for x, y in emb) + 1
    idxs = sorted(x * b_ + y for (x, y) in emb)
    ok_extent = (ex, ey) == tuple(f["box"])
    ok_in = all(0 <= x < w_ and 0 <= y < b_ for (x, y) in emb)
    ok_match = idxs == sorted(f["witness"])
    ok_bad = verify_pts(emb)
    if not (ok_extent and ok_in and ok_match and ok_bad == 0 and len(idxs) == T):
        fw_ok = False
        print(f"  frontier {w_}x{b_}: extent={(ex,ey)} in={ok_in} match={ok_match} bad={ok_bad}")
check("X4a 8 frontier witnesses regenerated (d=0 translation) and Bareiss-verified", fw_ok)
# also verify with the kit's own verify_witness.py and compare to verify_frontier.json
vf_pub = json.load(open(BASE + "output/verify_frontier.json"))
vf_ok = True
for f in fw:
    (w_, b_) = f["face"]
    r = subprocess.run(["python3", BASE + "scripts/verify_witness.py", str(w_), str(b_), str(f["T"]), json.dumps(f["witness"])], capture_output=True, text=True)
    out = json.loads(r.stdout)
    exp = vf_pub[f"{w_}x{b_}"]
    if out != exp:
        vf_ok = False
        print(f"  verify_frontier mismatch {w_}x{b_}: {out} vs {exp}")
check("X4b kit verify_witness.py rerun matches verify_frontier.json (8/8 WITNESS-OK)", vf_ok)

# ---------- X5: README consistency ----------
readme = open(BASE + "README.md").read()
tbl_ok = all(s in readme for s in ["| (9,11) | **≥18** |", "| (9,12) | **≥19** |", "| (11,13) | **≥20** |",
                                  "| (11,14) | **≥21** |", "| (11,15) | **≥22** |", "| (11,16) | **≥23** |",
                                  "| (13,16) | **≥24** |", "| (15,16) | **≥25** |"])
check("X5a README frontier table rows present", tbl_ok)
for k, v in [("cap(9,b) ≥ b+7 for b = 10,11,12", None), ("cap(11,b) ≥ b+7 for b = 13..16", None)]:
    check(f"X5 README strip growth law stated: {k[:24]}", k in readme)
check("X5b README states 83 faces", "83 面" in readme and "7≤w≤17・w≤b≤24" in readme.replace("\\n", "\n"))
# tight-box table vs boxes.json
for a, box in [(10, (9, 10)), (11, (9, 11)), (12, (9, 12)), (13, (11, 13)), (14, (11, 14)), (15, (11, 15)), (16, (11, 16)), (17, (13, 16))]:
    src = f"chain a={a}"
    exp = [list(b) for b in tight_boxes(next(x for x in W if x["src"] == src)["pts"])]
    check(f"X5c tight box chain a={a} == {box}", tuple(box) in [tuple(b) for b in exp] and tuple(box) == tuple(min(exp, key=lambda t: t[0])), str(exp))

# ---------- findings ----------
print()
print(f"XCHECK_SE_OK={OK} BAD={BAD}")
print()
# reproducibility probe: published embed_gen.py vs published improved_faces.json
print("NOTE rerun of published embed_gen.py produced", sum(1 for l in open(BASE + "rerun_embed_gen.txt") if l.startswith("cap(")), "improved faces vs published 83 (script/output propagation-semantics mismatch)")
