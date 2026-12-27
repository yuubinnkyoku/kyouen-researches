#!/usr/bin/env python3
"""Task-119 export: read tracked geometry/group/E16 data, emit scratch inputs."""
import json, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R25 = ROOT / "research/experiments/w37-y0-orbits-round25-20261227"
R24 = ROOT / "research/experiments/w37-y0-cover-round24-20261227"
shutil.copyfile(R25 / "geom.py", HERE / "geom.py")
shutil.copyfile(R24 / "solve_cover.cpp", HERE / "solve_cover_round24_reference.cpp")
shutil.copyfile(R24 / "input_free300.txt", HERE / "input_free300.txt")
shutil.copyfile(R25 / "stab_results.json", HERE / "stab_results.json")
shutil.copyfile(R25 / "tracked_hints.json", HERE / "tracked_hints.json")
sys.path.insert(0, str(HERE))
from geom import Geom, NP, NFREE, NL  # noqa: E402

g = Geom()
j = json.loads((R25 / "stab_results.json").read_text())
fp = [tuple(p) for p in j["group"]["free_perms"]]
assert len(fp) == 16 and fp[0] == tuple(range(NFREE))
assert all(sorted(p) == list(range(NFREE)) for p in fp)

# group permutations, one line per g: 300 ints local->local
(HERE / "group_perms.txt").write_text(
    "\n".join(" ".join(map(str, p)) for p in fp) + "\n")

# free line orbits (verify they are H-orbits)
orb = j["free_line_orbits"]["orbits"]
seen = set()
for o in orb:
    assert len(set(o)) == len(o)
    assert fp[0][o[0]] == o[0]
    for gi in range(16):
        assert sorted(fp[gi][x] for x in o) == sorted(o)
    seen |= set(o)
assert seen == set(range(NFREE))
assert sorted(len(o) for o in orb) == [4] + [8] * 5 + [16] * 16
(HERE / "free_orbits.txt").write_text(
    "# count=%d sizes:%s\n" % (len(orb), sorted(len(o) for o in orb)) +
    "\n".join(" ".join(map(str, o)) for o in orb) + "\n")

# E16: all 8 H-images of the 4 tracked seeds (two H-orbits of 4)
f2o = {o: i for i, o in enumerate(g.free_to_orig)}
def local_from_hex(hh):
    v = int(hh, 16)
    chosen = [o for o in range(NL) if (v >> o) & 1]
    return sorted(f2o[o] for o in chosen)

e16_hex = sorted(j["E16"]["all_images"])
e16 = []
for hh in e16_hex:
    m = local_from_hex(hh)
    assert len(m) == 100
    rec = g.eval_mask(m)
    assert rec["E"] == 16 and rec["hist"] == {1: 8, 2: 384, 3: 8}
    e16.append((hh, m))
assert len(set(tuple(m) for _, m in e16)) == 8
# H-orbits from stab_results listing
line_orb = None
with open(HERE / "e16_orbit_assign.txt", "w") as f:
    for oi, members in enumerate(j["E16"]["orbits_under_H"]):
        seen_o = set()
        for hh in members:
            m = local_from_hex(hh)
            seen_o.add(tuple(m))
        for m in sorted(seen_o):
            f.write("%d %s\n" % (oi, " ".join(map(str, m))))
with open(HERE / "e16_masks.txt", "w") as f:
    for hh, m in e16:
        rec = g.eval_mask(m)
        f.write("%s %s\n" % (" ".join(map(str, m)), hh))

# E24 images (48) for optional reachability checks
e24 = []
e24_hex = sorted(set(hh for s in j["E24"]["seeds"] for hh in s["orbit_hexes"]))
assert len(e24_hex) == 48
for hh in e24_hex:
    m = local_from_hex(hh)
    rec = g.eval_mask(m)
    assert rec["E"] == 24
    e24.append(m)
with open(HERE / "e24_masks.txt", "w") as f:
    for m in e24:
        f.write(" ".join(map(str, m)) + "\n")

# known lex-min E16 representatives under the fixed natural order 0..299
def bits(m):
    s = set(m)
    return tuple(1 if i in s else 0 for i in range(NFREE))
canon = {}
for hh, m in e16:
    orb_m = {tuple(sorted(fp[gi][i] for i in m)) for gi in range(16)}
    c = min(orb_m, key=bits)
    canon.setdefault(c, set()).add(tuple(m))
print("export ok; distinct E16 H-orbits by lex-min:", len(canon))
for oi, members in enumerate(j["E16"]["orbits_under_H"]):
    ms = {tuple(sorted(local_from_hex(hh))) for hh in members}
    reps = [tuple(min({tuple(sorted(fp[gi][i] for i in m)) for gi in range(16)}, key=bits)) for m in ms]
    print(" orbit", oi, "distinct lex-min reps:", len(set(reps)))
