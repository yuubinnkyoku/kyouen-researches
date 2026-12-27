#!/usr/bin/env python3
"""Round25 / task-115: full 300-free-line fixed-Y0 CP-SAT model + exact
lex-leader symmetry breaking under the order-16 geometric stabilizer H=Aut_geom(Y0).

Model is the tracked round23 compact chord model (same objective I=sum_p C(L_p,2),
E=2(I-400)).  Added: for every nonidentity g in H and every position t along the
fixed variable order 0..299:
    prefix p_g(t)  <=>  x[0..t-1] == (g.x)[0..t-1]
    p_g(t) -> not (x[t]=1 and (g.x)[t]=0)
where (g.x)[v] = x[g(v)] and g(v)=free_perms[g][v].
This is the standard exact lex-leader: x is lexicographically <= every H-translate.
Because H acts freely on E0 solutions (indeed any disjoint 2-cover has trivial
stabilizer in Aut(W)), each H-orbit of solutions has exactly one canonical rep.

Hint: canonical (lex-min) E16 representative, computed by pure Python audit.
"""
import argparse, json, math, sys, time
from pathlib import Path

from ortools.sat.python import cp_model
from geom import Geom, NP, NFREE, HERE

g = Geom()
ALL = list(range(NFREE))
COST = [0, 0, 1, 3, 6, 10, 15]
SEQ = list(range(NFREE))  # fixed natural order for lex comparison


def status_name(st):
    return {cp_model.OPTIMAL: "OPTIMAL", cp_model.FEASIBLE: "FEASIBLE",
            cp_model.INFEASIBLE: "INFEASIBLE", cp_model.UNKNOWN: "UNKNOWN",
            cp_model.MODEL_INVALID: "MODEL_INVALID"}.get(st, str(st))


def load_group():
    j = json.loads((Path(__file__).resolve().parent / "stab_results.json").read_text())
    fp = [tuple(p) for p in j["group"]["free_perms"]]
    assert len(fp) == 16
    ident = tuple(range(NFREE))
    nid = [i for i, p in enumerate(fp) if p != ident]
    assert len(nid) == 15
    return j, fp, nid


def bits_of(mask):
    s = set(mask)
    return tuple(1 if i in s else 0 for i in range(NFREE))


def direct_lex_ok(mask, fp, nid):
    """pure-Python semantics: bits(x) <=lex bits(g.x) for all nonidentity g."""
    y = bits_of(mask)
    S = set(mask)
    for hi in nid:
        p = fp[hi]
        z = tuple(1 if p[i] in S else 0 for i in SEQ)  # x[g(i)]
        if y > z:
            return False
    return True


def forced_prefix(mask, fp, hi):
    """Forced aux values p_t from recurrence p_0=1, p_{t+1}=p_t and (x_t==z_t)."""
    S = set(mask)
    p = fp[hi]
    ps = [1]
    for t in range(len(SEQ) - 1):
        xt = 1 if SEQ[t] in S else 0
        zt = 1 if p[SEQ[t]] in S else 0
        ps.append(ps[-1] if xt == zt else 0)
    return ps


def linear_lex_ok(mask, fp, nid):
    """Check all linear SB inequalities with the uniquely forced aux values.
    Returns False if direct lex fails (some inequality violated)."""
    S = set(mask)
    for hi in nid:
        p = fp[hi]
        ps = forced_prefix(mask, fp, hi)
        # p_0 == 1 already
        for t in range(len(SEQ)):
            xt = 1 if SEQ[t] in S else 0
            zt = 1 if p[SEQ[t]] in S else 0
            if ps[t] + xt - zt > 1:
                return False
            if t < len(SEQ) - 1:
                nx = ps[t + 1]
                if nx > ps[t]:
                    return False
                if nx > 1 - xt + zt:
                    return False
                if nx > 1 - zt + xt:
                    return False
                if nx < ps[t] - xt - zt:
                    return False
                if nx < ps[t] + xt + zt - 2:
                    return False
    return True


def audit_lex(j, fp, nid):
    import random
    rng = random.Random(115)
    # tracked hints + all H images
    h = json.loads((Path(__file__).resolve().parent / "tracked_hints.json").read_text())
    f2o = {o: i for i, o in enumerate(g.free_to_orig)}
    def local_from_hex(hh):
        v = int(hh, 16)
        return [f2o[o] for o in range(400) if (v >> o) & 1]
    n_ok = 0
    tests = 0
    orbit_hist = {}
    for hh in h["e16"] + h["e24"]:
        m = local_from_hex(hh)
        for hi in range(16):
            mm = [fp[hi][i] for i in m]
            d = direct_lex_ok(mm, fp, nid)
            l = linear_lex_ok(mm, fp, nid)
            assert d == l, (hh, hi, d, l)
            tests += 1
            if d: n_ok += 1
    # random masks at varied densities; also verify each H-orbit has a unique distinct canonical rep when action free
    hist_free = {}
    for trial in range(300):
        density = rng.choice([0.1, 0.25, 1 / 3, 0.5, 0.75])
        mask = [i for i in range(NFREE) if rng.random() < density]
        orb = {}
        for hi in range(16):
            mm = tuple(sorted(fp[hi][i] for i in mask))
            orb[mm] = mm
            d = direct_lex_ok(mm, fp, nid)
            l = linear_lex_ok(mm, fp, nid)
            assert d == l, ("random mismatch", trial, hi, d, l)
            tests += 1
        reps = [mm for mm in orb if direct_lex_ok(mm, fp, nid)]
        # every orbit has at least one; if action free on distinct orbit points, exactly one
        assert len(reps) >= 1
        if len(orb) == 16:
            assert len(reps) == 1, (trial, len(reps), len(orb))
            hist_free[1] = hist_free.get(1, 0) + 1
        else:
            k = len(reps)
            hist_free[k] = hist_free.get(k, 0) + 1
    return {"tests": tests, "tracked_image_ok_count": n_ok,
            "random_free_orbit_rep_counts": {str(k): v for k, v in sorted(hist_free.items())},
            "note": "On each random mask with full 16-element orbit exactly one distinct lex-min representative; forced aux satisfies all linear SB iff direct lex holds."}


def canonical_E16():
    """Return canonical lex-min representative in the orbit of tracked E16:0
    and the global lex-min among all eight H-images of the four tracked seeds."""
    j = json.loads((Path(__file__).resolve().parent / "stab_results.json").read_text())
    fp = [tuple(p) for p in j["group"]["free_perms"]]
    allimgs = j["E16"]["all_images"]
    hexes = sorted(allimgs)
    def local_from_hex(hh):
        v = int(hh, 16)
        chosen = [o for o in range(400) if (v >> o) & 1]
        return [g.free_to_orig.index(o) for o in chosen]
    masks = {hh: local_from_hex(hh) for hh in hexes}
    # orbit of tracked E16:0
    m0 = local_from_hex(j["E16"]["seeds"][0]["hex"])
    orbA = {tuple(sorted(fp[hi][i] for i in m0)) for hi in range(16)}
    assert len(orbA) == 4
    canonA = min(orbA, key=bits_of)
    # global lex-min among all 8
    allmask = set(tuple(sorted(masks[hh])) for hh in hexes)
    canonAll = min(allmask, key=bits_of)
    rec = g.eval_mask(list(canonAll))
    assert rec["E"] == 16 and rec["hist"] == {1: 8, 2: 384, 3: 8}
    hexcanon = g.mask_hex(list(canonAll))
    # report both canonical representatives: orbit of tracked E16:0 and global min
    hexA = g.mask_hex(list(canonA))
    print(f"CANONICAL_E16 orbit_of_tracked_E16:0 = {hexA} global_min_all8 = {hexcanon}", flush=True)
    return list(canonAll), rec, hexcanon


def build(hint_mask, hint_rec, fp, nid, sb=True, workers=16, seed=1, time_limit=300.0,
          lex_scope="full"):
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x_{i}") for i in ALL]
    model.Add(sum(x[i] for i in ALL) == 100)
    L = [model.NewIntVar(0, 6, f"L_{p}") for p in range(NP)]
    for p in range(NP):
        model.Add(L[p] == sum(x[i] for i in g.inc[p]))
    Ip = [model.NewIntVar(0, 15, f"I_{p}") for p in range(NP)]
    for p in range(NP):
        for a in range(1, 6):
            model.Add(Ip[p] >= a * L[p] - a * (a + 1) // 2)
    model.Add(sum(Ip) >= 400)
    obj = sum(Ip)
    # complete hint on original variables (canonical E16)
    S = set(hint_mask)
    for i in ALL:
        model.AddHint(x[i], 1 if i in S else 0)
    for p in range(NP):
        model.AddHint(L[p], hint_rec["load"][p])
        model.AddHint(Ip[p], COST[hint_rec["load"][p]])
    stats = {"sb": sb, "lex_len": len(SEQ), "sb_aux": 0, "sb_constraints": 0}
    if sb:
        seq = SEQ
        Lseq = len(seq)
        for hi in nid:
            perm = fp[hi]
            pv = [model.NewBoolVar(f"lex_{hi}_{t}") for t in range(Lseq)]
            stats["sb_aux"] += Lseq
            model.Add(pv[0] == 1)
            stats["sb_constraints"] += 1
            for t in range(Lseq - 1):
                xt = x[seq[t]]
                zt = x[perm[seq[t]]]
                nxt = pv[t + 1]
                cur = pv[t]
                # nxt <= cur ; nxt <= (xt == zt) in both directions
                model.Add(nxt <= cur)
                model.Add(nxt <= 1 - xt + zt)
                model.Add(nxt <= 1 - zt + xt)
                # lower bound: cur AND equal -> nxt
                model.Add(nxt >= cur - xt - zt)
                model.Add(nxt >= cur + xt + zt - 2)
                stats["sb_constraints"] += 5
                # forced aux hint from canonical x
                ps = forced_prefix(hint_mask, fp, hi)
                model.AddHint(pv[t], ps[t])
            for t in range(Lseq):
                xt = x[seq[t]]
                zt = x[perm[seq[t]]]
                # not (cur=1, xt=1, zt=0)
                model.Add(pv[t] + xt - zt <= 1)
                stats["sb_constraints"] += 1
            ps = forced_prefix(hint_mask, fp, hi)
            model.AddHint(pv[Lseq - 1], ps[Lseq - 1])
    model.Minimize(obj)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_search_workers = workers
    solver.parameters.random_seed = seed
    solver.parameters.log_search_progress = True
    solver.parameters.log_to_stdout = True
    return model, solver, obj, x, stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--time", type=float, default=300.0)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--tag", default="sb_full300_w16_s1")
    ap.add_argument("--no-sb", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    j, fp, nid = load_group()
    t0 = time.time()
    audit = audit_lex(j, fp, nid)
    print("LEX_AUDIT " + json.dumps(audit), flush=True)
    hint_mask, hint_rec, hint_hex = canonical_E16()
    print(f"HINT canonical E16 E={hint_rec['E']} hist={hint_rec['hist']} hex={hint_hex}", flush=True)
    assert direct_lex_ok(hint_mask, fp, nid) and linear_lex_ok(hint_mask, fp, nid)
    assert len(hint_mask) == 100
    # verify canonical is the lex-min among its 16 translates
    orb = {tuple(sorted(fp[hi][i] for i in hint_mask)) for hi in range(16)}
    assert len(orb) == 4  # stabilizer order4
    assert hint_mask == list(min(orb, key=bits_of))
    assert int(hint_hex, 16) == int(g.mask_hex(hint_mask), 16)
    tbuild = time.time()
    model, solver, obj, x, stats = build(hint_mask, hint_rec, fp, nid, sb=not a.no_sb,
                                          workers=a.workers, seed=a.seed, time_limit=a.time)
    build_s = time.time() - tbuild
    print(f"BUILD stats={stats} build_s={build_s:.3f}", flush=True)
    t1 = time.time()
    st = solver.Solve(model)
    wall = time.time() - t1
    sname = status_name(st)
    raw_obj_val = solver.ObjectiveValue() if sname in ("OPTIMAL", "FEASIBLE") else None
    raw_bound = solver.BestObjectiveBound()
    out = {"task": "task-115", "round": 25, "tag": a.tag, "model": "compact+lexleader_full300",
           "sb": not a.no_sb, "workers": a.workers, "seed": a.seed, "time_limit": a.time,
           "build_s": round(build_s, 3), "wall_s": round(wall, 3), "solver_wall_s": round(solver.WallTime(), 3),
           "status": sname, "num_branches": solver.NumBranches(), "num_conflicts": solver.NumConflicts(),
           "raw_objective": raw_obj_val, "raw_best_bound": raw_bound,
           "hint": {"kind": "canonical_E16_orbitA_global_lex_min", "hex": hint_hex, "E": hint_rec["E"]},
           "lex_audit": audit, "sb_stats": stats}
    I_lb = int(math.ceil(raw_bound - 1e-6))
    out["I_lower_bound_int"] = I_lb
    out["Q_lower_bound_int"] = I_lb - 400
    out["E_lower_bound_even"] = 2 * (I_lb - 400)
    if raw_obj_val is not None:
        I_val = int(round(raw_obj_val))
        assert abs(raw_obj_val - I_val) < 1e-6
        E_val = 2 * (I_val - 400)
        out["I"] = I_val
        out["Q"] = I_val - 400
        out["E"] = E_val
        chosen = [i for i in ALL if solver.Value(x[i]) == 1]
        assert len(chosen) == 100
        rec = g.eval_mask(chosen)
        hexmask = g.mask_hex(chosen)
        rec2 = g.eval_hex(hexmask)
        assert rec["E"] == rec2["E"] == E_val, (rec["E"], rec2["E"], E_val)
        assert rec["I"] == I_val
        assert direct_lex_ok(chosen, fp, nid), "solver solution not lex-min!"
        assert linear_lex_ok(chosen, fp, nid)
        chosen_orig = sorted(g.free_to_orig[i] for i in chosen)
        out.update({"hex": hexmask, "chosen_local": chosen,
                    "chosen_orig": chosen_orig,
                    "hist": {str(k): v for k, v in rec["hist"].items()},
                    "low": rec["low"], "high": rec["high"], "other": rec["other"],
                    "I_recomputed": rec["I"], "E_recomputed": rec["E"],
                    "independent_hex_roundtrip_ok": True,
                    "y0_overlap": len(set(chosen_orig) & set(g.y0)),
                    "is_canonical_lex_leader_under_H": True,
                    "canonical_equals_hint": sorted(chosen) == sorted(hint_mask)})
    print("RESULT " + json.dumps(out), flush=True)
    if a.out:
        Path(a.out).write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
