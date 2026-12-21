"""Structural analysis of the minimum blocking sets of AG(2,5)."""

import itertools
import json
from collections import Counter, defaultdict

import ag2_tau_exact as geo

Q = 5
N = 25
lm, pl, full, dirs, sanity = geo.build_plane(Q)
raw = json.load(open("ag2_tau_raw.json", encoding="utf-8"))
mins = raw["results"]["5"]["min_masks"]
print("minimum blocking sets:", len(mins))

# rebuild line -> point list in exactly the order used by build_plane
line_pts = []
add, mul = geo.field_tables(Q)
idx = {(x, y): y * Q + x for y in range(Q) for x in range(Q)}
for m in range(Q):
    for b in range(Q):
        line_pts.append([idx[(x, (mul[m][x] + b) % Q)] for x in range(Q)])
for c in range(Q):
    line_pts.append([idx[(c, y)] for y in range(Q)])
assert len(line_pts) == 30
for i, ln in enumerate(line_pts):
    mask = sum(1 << p for p in ln)
    assert mask == lm[i], i

def coord(p):
    return (p % Q, p // Q)

def points(mask):
    return [i for i in range(N) if mask >> i & 1]

def line_hits(mask):
    return [len(set(ln) & set(points(mask))) for ln in line_pts]

def line_counts_hist(mask):
    h = Counter(line_hits(mask))
    return tuple(sorted(h.items()))

def contains_line(mask):
    return any(mask & x == x for x in lm)

no_line = [m for m in mins if not contains_line(m)]
with_line = [m for m in mins if contains_line(m)]
print("with a line:", len(with_line), " no line:", len(no_line))

# ---- intersection profiles over the 30 lines -------------------------------
prof = Counter()
for m in mins:
    prof[line_counts_hist(m)] += 1
print("\nline-intersection profiles (all 28,375 min sets):")
for k, v in prof.most_common():
    print(f"  {v:6d}  {k}")

prof_nl = Counter()
for m in no_line:
    prof_nl[line_counts_hist(m)] += 1
print("\nprofiles of the 10,000 no-line min sets:")
for k, v in prof_nl.most_common():
    print(f"  {v:6d}  {k}")

# ---- parallel-class distribution profiles ---------------------------------
# profile per direction: sorted tuple (descending) of the 5 line intersections
par_prof = Counter()
for m in no_line:
    t = []
    for d in range(Q + 1):
        counts = []
        for i in range(d * Q, d * Q + Q):
            counts.append(len(set(line_pts[i]) & set(points(m))))
        t.append(tuple(sorted(counts, reverse=True)))
    par_prof[tuple(t)] += 1
print("\nparallel-class profiles of the 10,000 no-line min sets:")
for k, v in par_prof.most_common():
    print(f"  {v:6d}  {k}")

# ---- translation orbits ---------------------------------------------------
def translate(mask, a, b):
    out = 0
    for p in points(mask):
        x, y = coord(p)
        out |= 1 << (((y + b) % Q) * Q + (x + a) % Q)
    return out

trans_rep = {}
for m in no_line:
    orbit = [translate(m, a, b) for a in range(Q) for b in range(Q)]
    r = min(orbit)
    trans_rep.setdefault(r, 0)
    trans_rep[r] += 1
print("\ntranslation orbits of the 10,000 no-line min sets:", len(trans_rep))
print("orbit sizes:", Counter(trans_rep.values()))

# ---- affine (GL(2,5) on translation classes) orbits -----------------------
GL = []
for a in range(Q):
    for b in range(Q):
        for c in range(Q):
            for d in range(Q):
                if (a * d - b * c) % Q:
                    GL.append((a, b, c, d))
print("|GL(2,5)| =", len(GL))

def gl_image(mask, g):
    a, b, c, d = g
    out = 0
    for p in points(mask):
        x, y = coord(p)
        X = (a * x + b * y) % Q
        Y = (c * x + d * y) % Q
        out |= 1 << (Y * Q + X)
    return out

gl_classes = defaultdict(list)
for rep in trans_rep:
    canon = min(gl_image(rep, g) for g in GL)
    gl_classes[canon].append(rep)
print("\nAGL(2,5) orbits on the 10,000 no-line min sets:", len(gl_classes))
for canon, reps in sorted(gl_classes.items(), key=lambda kv: -len(kv[1])):
    total = sum(trans_rep[r] for r in reps)
    print(f"  orbit size {total:5d}  ({len(reps)} translation classes)")

out = {}
out["summary"] = {
    "count_min_with_line": len(with_line),
    "count_min_no_line": len(no_line),
    "profiles_all": {str(k): v for k, v in prof.items()},
    "profiles_no_line": {str(k): v for k, v in prof_nl.items()},
    "parallel_profiles_no_line": {str(k): v for k, v in par_prof.items()},
    "translation_orbits": len(trans_rep),
    "translation_orbit_sizes": dict(Counter(trans_rep.values())),
    "agl_orbits": len(gl_classes),
    "agl_orbit_sizes": sorted(
        (sum(trans_rep[r] for r in reps) for reps in gl_classes.values()), reverse=True
    ),
    "examples": {},
}
for canon, reps in gl_classes.items():
    # pick a representative with lexicographically smallest point list
    rep = min(reps, key=lambda r: points(r))
    ex = sorted(coord(p) for p in points(rep))
    out["summary"]["examples"][str(ex)] = {
        "orbit_size": sum(trans_rep[r] for r in reps),
        "line_profile": str(line_counts_hist(rep)),
    }

with open("ag2q5_structure.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print("\nwrote ag2q5_structure.json")
print("\nrepresentative coordinate sets per AGL orbit (no-line sets):")
for ex, dat in out["summary"]["examples"].items():
    print(" ", ex, " orbit size", dat["orbit_size"], " profile", dat["line_profile"])

m0 = no_line[0]
hits = line_hits(m0)
print("\ndirect verification of one no-line minimum blocking set:")
print(" coords:", sorted(coord(p) for p in points(m0)))
print(" line hits sorted:", sorted(hits))
print(" minimum hit over the 30 lines:", min(hits), " maximum:", max(hits))
