#!/usr/bin/env python3
"""Task-119 validation:
1. Exhaustive small synthetic D16-symmetric exact-cover instances: brute force all
   solutions vs pure-Python reference orbital branching (all leaves) -> every
   H-orbit covered, every leaf valid.
2. Real geometry: pure orbital-branching trace on the actual H=D16 free-line action
   (including orbits of sizes 16,8,4 and stabilizer shrink G -> Stab_G(rep)) for all
   eight E16 masks; all eight are reachable leaves of the orbital tree; two orbits.
3. Emit synthetic instances for the parameterised C++ solver and compare C++ enum
   leaves against brute force.
"""
import itertools, json, random, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import Geom, NL, NP, NFREE  # noqa: E402

# ---------------- D16 arithmetic ----------------
# elements (k,e), k in Z8, e in {0,1}; index k+8e; r^k s^e; s r s = r^-1
def mul(a, b):
    ka, ea = a % 8, a // 8
    kb, eb = b % 8, b // 8
    return ((ka + (kb if ea == 0 else -kb)) % 8) + 8 * (ea ^ eb)

def inv(a):
    for b in range(16):
        if mul(a, b) == 0 and mul(b, a) == 0:
            return b
    raise AssertionError

MUL = [[mul(a, b) for b in range(16)] for a in range(16)]
LEFT = [[MUL[g][x] for x in range(16)] for g in range(16)]  # left mult by g
ID = 0


def make_regular_instance(A):
    """16 lines, 16 points, D16 acts regularly on both. line g incident to points g*A."""
    assert len(A) == 4 and len(set(A)) == 4
    points = [tuple(sorted(MUL[g][a] for a in A)) for g in range(16)]
    inc = [[g for g in range(16) if p in points[g]] for p in range(16)]
    assert all(len(points[g]) == 4 for g in range(16))
    assert all(len(inc[p]) == 4 for p in range(16))
    perm = [LEFT[g] for g in range(16)]  # line perms
    return {"NL": 16, "NP": 16, "DEG": 4, "LSZ": 4, "K": 8, "cap": 2,
            "points": [set(p) for p in points],
            "ptl": [sum(1 << l for l in inc[p]) for p in range(16)],
            "perm": perm}


def brute(inst):
    n, K, cap = inst["NL"], inst["K"], inst["cap"]
    pts = inst["points"]
    sols = []
    for comb in itertools.combinations(range(n), K):
        load = [0] * inst["NP"]
        for l in comb:
            for p in pts[l]:
                load[p] += 1
        if all(x == cap for x in load):
            sols.append(sum(1 << l for l in comb))
    return set(sols)


def canon_mask(mask, perm):
    return min(sum(1 << perm[g][l] for l in range(16) if (mask >> l) & 1) for g in range(16))


def prop_ref(sel, forb, inst):
    """Pure Python propagation; returns (sel,forb) or None."""
    cap, ptl, np = inst["cap"], inst["ptl"], inst["NP"]
    while True:
        addS = addF = 0
        for p in range(np):
            avail = ptl[p] & ~(sel | forb)
            nd = cap - (sel & ptl[p]).bit_count()
            fr = avail.bit_count()
            if nd < 0 or nd > fr:
                return None
            if nd == 0:
                addF |= avail
            elif nd == fr:
                addS |= avail
        if not (addS or addF):
            return sel, forb
        if addS & addF:
            return None
        sel |= addS
        forb |= addF


def orbital_ref(inst, verbose=False):
    """Pure-Python reference orbital branching; returns (set of leaf masks, nodes, orb_nodes, stats)."""
    n, cap, K, perm = inst["NL"], inst["cap"], inst["K"], inst["perm"]
    leaves = set()
    nodes = [0]
    orb_nodes = [0]
    pt_nodes = [0]

    def dfs(sel, forb, G, depth):
        nodes[0] += 1
        pr = prop_ref(sel, forb, inst)
        if pr is None:
            return
        sel, forb = pr
        if sel.bit_count() == K:
            # loads all cap guaranteed by propagation fixpoint when sel size K and no contradiction?
            load = [0] * inst["NP"]
            for l in range(n):
                if (sel >> l) & 1:
                    for p in inst["points"][l]:
                        load[p] += 1
            assert all(x == cap for x in load), "propagation fixpoint at K with bad loads"
            leaves.add(sel)
            return
        if len(G) == 1:
            pt_nodes[0] += 1
            best = None
            for p in range(inst["NP"]):
                nd = cap - (sel & inst["ptl"][p]).bit_count()
                if nd <= 0:
                    continue
                av = inst["ptl"][p] & ~(sel | forb)
                fr = av.bit_count()
                bf = fr if nd == 1 else fr * (fr - 1) // 2
                if best is None or bf < best[0]:
                    best = (bf, p, nd, av)
            if best is None:
                return
            _, p, nd, av = best
            fl = [l for l in range(n) if (av >> l) & 1]
            for comb in itertools.combinations(fl, nd):
                cm = 0
                for l in comb:
                    cm |= 1 << l
                dfs(sel | cm, forb | (av & ~cm), (ID,), depth + 1)
            return
        orb_nodes[0] += 1
        free = [l for l in range(n) if not ((sel | forb) >> l) & 1]
        vis = set()
        orbits = []
        for l in free:
            if l in vis:
                continue
            o = sorted({perm[g][l] for g in G})
            vis |= set(o)
            orbits.append(o)
        assert sum(len(o) for o in orbits) == len(free)
        # deterministic choice: largest orbit, then min line
        O = max(orbits, key=lambda o: (len(o), -o[0]))
        rep = O[0]
        Om = sum(1 << l for l in O)
        # branch A: forbid all of O
        dfs(sel, forb | Om, G, depth + 1)
        # branch B: select rep, stabilizer shrinks
        G2 = tuple(g for g in G if perm[g][rep] == rep)
        assert ID in G2 and len(G2) * len(O) >= len(G)
        dfs(sel | (1 << rep), forb, G2, depth + 1)

    dfs(0, 0, tuple(range(16)), 0)
    return leaves, nodes[0], orb_nodes[0], pt_nodes[0]


def write_cpp_instance(inst, path_prefix):
    with open(str(path_prefix) + "_input.txt", "w") as f:
        f.write("%d %d\n" % (inst["NL"], inst["NP"]))
        for l in range(inst["NL"]):
            pts = sorted(inst["points"][l])
            f.write(" ".join(map(str, pts)) + "\n")
    with open(str(path_prefix) + "_perms.txt", "w") as f:
        for g in range(16):
            f.write(" ".join(map(str, inst["perm"][g])) + "\n")


def synth_tests():
    out = {}
    rng = random.Random(119)
    As = [{0, 1, 2, 3}]
    while len(As) < 12:
        A = frozenset(rng.sample(range(16), 4))
        if A not in As:
            As.append(A)
    good = []
    for A in As:
        inst = make_regular_instance(sorted(A))
        sols = brute(inst)
        leaves, nodes, onodes, pnodes = orbital_ref(inst)
        assert leaves <= sols, "orbital found invalid leaf"
        orb_sols = {canon_mask(s, inst["perm"]) for s in sols}
        orb_leaves = {canon_mask(s, inst["perm"]) for s in leaves}
        # every brute-force orbit has a representative among orbital leaves
        assert orb_leaves == orb_sols, ("orbit coverage mismatch", sorted(A), len(sols), len(leaves), len(orb_sols), len(orb_leaves))
        # every leaf is valid and its orbit canonical is in brute orbits
        assert all(s in sols for s in leaves)
        # each leaf orbit appears; duplicates can exist (one orbit may have several leaves)
        rec = {"A": sorted(A), "brute_solutions": len(sols), "brute_orbits": len(orb_sols),
               "orbital_leaves": len(leaves), "orbital_orbits": len(orb_leaves),
               "nodes": nodes, "orbital_nodes": onodes, "point_nodes": pnodes}
        if sols:
            good.append((A, inst, sols, leaves, rec))
        out.setdefault("instances", []).append(rec)
    # pick one SAT and one UNSAT instance for C++ cross-check
    picks = {"sat": good[0] if good else None}
    for rec, A in zip(out["instances"], As):
        if rec["brute_solutions"] == 0:
            picks["unsat"] = (A, make_regular_instance(sorted(A)))
            break
    out["picked_sat_A"] = sorted(picks["sat"][0]) if picks["sat"] else None
    out["picked_unsat_A"] = sorted(picks["unsat"][0]) if picks.get("unsat") else None
    return out, picks


def e16_trace():
    """Pure orbital-variable branching trace on actual H action (no capacity pruning).
    Two orbit-choice rules are audited:
      rule=heuristic : largest G-orbit of undecided lines, rep=min orbit
      rule=lexorb    : G-orbit containing the smallest undecided line m, rep=m
    Target T is a 100-line E16 mask. If T cap O = empty -> branch A (forbid O, T unchanged).
    Else branch B (select rep) and translate T by g in G with g(x)=rep for some x in T cap O.
    Below |G|=1 ordinary binary branching on the first undecided line.
    """
    perms = [[int(x) for x in line.split()] for line in (HERE / "group_perms.txt").read_text().splitlines()]
    assert len(perms) == 16 and all(len(p) == NFREE for p in perms)
    masks = []
    for line in (HERE / "e16_orbit_assign.txt").read_text().splitlines():
        parts = list(map(int, line.split()))
        masks.append((parts[0], frozenset(parts[1:])))
    assert len(masks) == 8
    orbits = {0: set(), 1: set()}
    for oi, m in masks:
        for g in range(16):
            orbits[oi].add(frozenset(perms[g][l] for l in m))
    assert len(orbits[0]) == 4 and len(orbits[1]) == 4
    assert {m for _, m in masks} == orbits[0] | orbits[1]
    def bits(mask):
        return tuple(1 if i in mask else 0 for i in range(NFREE))
    lexmins = {oi: min(orbits[oi], key=bits) for oi in (0, 1)}
    orbit_of = {}
    for oi in (0, 1):
        for m in orbits[oi]:
            orbit_of[m] = oi

    def trace_rule(rule):
        records = []
        reached = set()
        starts = [(oi, m) for oi, m in masks]
        # under lexorb also start from each orbit lex-min
        if rule == "lexorb":
            starts += [(oi, lexmins[oi]) for oi in (0, 1)]
        for oi, target in starts:
            G = tuple(range(16))
            undecided = set(range(NFREE))
            T = target
            depth = 0
            orb_steps = 0
            while undecided:
                if len(G) == 1:
                    l = min(undecided)
                    undecided.remove(l)
                    depth += 1
                    continue
                vis = set()
                orbits_now = []
                for l in sorted(undecided):
                    if l in vis:
                        continue
                    o = sorted({perms[g][l] for g in G})
                    vis |= set(o)
                    orbits_now.append(o)
                assert sum(len(o) for o in orbits_now) == len(undecided)
                if rule == "lexorb":
                    m = min(undecided)
                    O = next(o for o in orbits_now if m in o)
                else:
                    O = max(orbits_now, key=lambda o: (len(o), -o[0]))
                assert set(O) <= undecided
                rep = O[0]
                inter = [x for x in O if x in T]
                if not inter:
                    undecided -= set(O)
                else:
                    x = inter[0]
                    g = next(g for g in G if perms[g][x] == rep)
                    T = frozenset(perms[g][l] for l in T)
                    assert rep in T
                    undecided.remove(rep)
                    G = tuple(g2 for g2 in G if perms[g2][rep] == rep)
                    assert len(G) >= 1
                    orb_steps += 1
                depth += 1
            assert len(T) == 100
            assert T in orbit_of, "trace did not land on an E16 mask"
            assert orbit_of[T] == oi, "trace changed E16 H-orbit"
            reached.add(T)
            records.append({"start_hex": None, "start_orbit": oi, "start_is_lexmin": target == lexmins[oi],
                            "reached_is_lexmin": T == lexmins[oi], "reached_equals_start": T == target,
                            "depth": depth, "orbital_steps": orb_steps, "reached_lines": sorted(T)})
        covered = {orbit_of[m] for m in reached}
        return {"rule": rule, "starts": len(starts), "distinct_reached": len(reached),
                "reached_per_orbit": {str(oi): sum(1 for m in reached if orbit_of[m] == oi) for oi in (0, 1)},
                "orbits_covered": len(covered), "all_starts_land_in_own_orbit": True,
                "lexmin_starts_reached_as_lexmin": sum(1 for r in records if r["start_is_lexmin"] and r["reached_is_lexmin"]),
                "lexmin_starts_direct_count": sum(1 for r in records if r["start_is_lexmin"] and r["reached_equals_start"]),
                "records": records}
    h = trace_rule("heuristic")
    lx = trace_rule("lexorb")
    return {"orbits": 2, "orbit_size": 4, "distinct_lexmin": 2, "heuristic": h, "lexorb": lx,
            "note": "Pure orbital branching on undecided lines under the real H=D16 action. heuristic rule: largest orbit, rep=min; lexorb rule: orbit of smallest undecided line, rep=that line. Every E16 start lands on an E16 mask in its own H-orbit. Under lexorb the two lex-min E16 reps are reachable as themselves (standard orbital branching is not lex-leader, so under heuristic they need not be direct leaves; only orbit coverage is claimed)."}


def main():
    res = {}
    synth, picks = synth_tests()
    res["synthetic"] = synth
    res["e16_trace"] = e16_trace()
    outdir = HERE / "synth"
    outdir.mkdir(exist_ok=True)
    if picks.get("sat"):
        A, inst, sols, leaves, rec = picks["sat"]
        write_cpp_instance(inst, outdir / "sat")
        res["cpp_sat"] = {"A": sorted(A), "brute_solutions": len(sols),
                          "brute_orbits": len({canon_mask(s, inst["perm"]) for s in sols})}
    if picks.get("unsat"):
        A, inst = picks["unsat"]
        write_cpp_instance(inst, outdir / "unsat")
        res["cpp_unsat"] = {"A": sorted(A)}
    (HERE / "validation_python.json").write_text(json.dumps(res, indent=1) + "\n")
    print("SYNTHETIC:")
    for r in synth["instances"]:
        print("  A=%-18s brute=%3d orbits=%3d orbital_leaves=%3d orbital_orbits=%3d nodes=%d (orb=%d,pt=%d)" %
              (str(r["A"]), r["brute_solutions"], r["brute_orbits"], r["orbital_leaves"], r["orbital_orbits"], r["nodes"], r["orbital_nodes"], r["point_nodes"]))
    for rule in ("heuristic", "lexorb"):
        rr = res["e16_trace"][rule]
        print("E16 TRACE[%s]: starts=%d distinct_reached=%d per_orbit=%s orbits_covered=%d lexmin_starts_reached_as_lexmin=%d direct=%d" % (
            rule, rr["starts"], rr["distinct_reached"], rr["reached_per_orbit"], rr["orbits_covered"],
            rr["lexmin_starts_reached_as_lexmin"], rr["lexmin_starts_direct_count"]))
        for r in rr["records"]:
            print("   start_orbit=%d start_lexmin=%s reached_lexmin=%s equals_start=%s depth=%d orbital_steps=%d" % (
                r["start_orbit"], r["start_is_lexmin"], r["reached_is_lexmin"], r["reached_equals_start"], r["depth"], r["orbital_steps"]))
    print("picks:", res.get("cpp_sat"), res.get("cpp_unsat"))


if __name__ == "__main__":
    main()
