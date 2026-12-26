"""One PySAT job for the fixed-Y0 residual exact-2-of-6 instance.

Reads instance.json + configs.json (produced in this scratch directory), builds
the direct compact CNF, optionally applies a variable permutation, clause/literal
reordering, preferred phases, solver parameters, and optional cube units, solves,
validates any SAT model against the ORIGINAL geometry instance, and atomically
writes results/<id>.json.

No tracked file is written.  Usage:
  python solve_one.py --config configs.json --id cadical195_pp_default
"""
from __future__ import annotations
import argparse
import gzip
import json
import os
import random
import sys
import time
import traceback
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent


def build_clauses(inst, variant):
    rows = list(inst["point_rows"])
    if variant == "point_plane":
        rows += list(inst["plane_rows"])
    elif variant != "point_only":
        raise ValueError(f"unknown variant {variant}")
    clauses = []
    for row in rows:
        vs = [i + 1 for i in row]  # 1-based CNF variables
        for a, b, c in combinations(vs, 3):
            clauses.append([-a, -b, -c])          # at most 2
        for skip in range(len(vs)):
            clauses.append([vs[j] for j in range(len(vs)) if j != skip])  # at least 2
    return clauses, len(rows)


def validate_solution(inst, chosen_local, variant):
    """Independent validation using only the audited original instance rows."""
    chosen = set(chosen_local)
    nP = len(inst["point_rows"])
    rp = [sum(1 for i in row if i in chosen) for row in inst["point_rows"]]
    rpl = [sum(1 for i in row if i in chosen) for row in inst["plane_rows"]]
    y0 = inst["y0"]
    free = inst["free_lines"]
    Z = sorted(free[i] for i in chosen_local)
    full = sorted(set(y0) | set(Z))
    checks = {
        "chosen_is_int_0_299": all(isinstance(i, int) and 0 <= i < 300 for i in chosen_local),
        "chosen_count": len(chosen_local),
        "chosen_distinct": len(chosen) == len(chosen_local),
        "residual_point_loads": {str(k): rp.count(k) for k in sorted(set(rp))},
        "residual_plane_loads": {str(k): rpl.count(k) for k in sorted(set(rpl))},
        "z_lines_count": len(Z),
        "z_lines_distinct": len(set(Z)) == len(Z),
        "z_disjoint_y0": len(set(Z) & set(y0)) == 0,
        "full_lines_count": len(full),
        "full_lines_distinct": len(set(full)) == 200,
    }
    ok = (
        checks["chosen_is_int_0_299"] and len(chosen_local) == 100
        and checks["chosen_distinct"] and rp == [2] * nP
        and checks["z_lines_count"] == 100 and checks["z_lines_distinct"]
        and checks["z_disjoint_y0"] and checks["full_lines_count"] == 200
        and checks["full_lines_distinct"]
    )
    if variant == "point_plane":
        ok = ok and rpl == [2] * nP
    mask = 0
    for l in full:
        mask |= 1 << l
    zmask = 0
    for l in Z:
        zmask |= 1 << l
    return ok, checks, {
        "z_lines": Z,
        "z_local": sorted(chosen_local),
        "full_lines": full,
        "mask_hex": format(mask, "0100x"),
        "zmask_hex": format(zmask, "0100x"),
        "y0_mask_hex": format(sum(1 << l for l in y0), "0100x"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(HERE / "configs.json"))
    ap.add_argument("--id", required=True)
    ap.add_argument("--out", default="")
    ap.add_argument("--budget", type=int, default=0, help="optional native conflict budget (calibration)")
    args = ap.parse_args()
    cfgall = json.loads(Path(args.config).read_text(encoding="utf-8"))
    cfgs = {c["id"]: c for c in cfgall["jobs"]}
    cfg = cfgs[args.id]
    inst = json.loads((HERE / "instance.json").read_text(encoding="utf-8"))
    outpath = Path(args.out) if args.out else HERE / "results" / f"{args.id}.json"
    outpath.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    rec = {
        "id": args.id, "solver": cfg["solver"], "variant": cfg.get("variant", "point_only"),
        "perm_seed": cfg.get("perm_seed", 0), "reorder_seed": cfg.get("reorder_seed", 0),
        "phase_mode": cfg.get("phase_mode", "none"), "phase_seed": cfg.get("phase_seed", 0),
        "configure": cfg.get("configure", {}), "cube": cfg.get("cube"),
        "with_proof": bool(cfg.get("with_proof", False)), "note": cfg.get("note", ""),
        "budget": args.budget, "pid": os.getpid(), "host_time": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    try:
        clauses, nrows = build_clauses(inst, cfg.get("variant", "point_only"))
        base_clauses = len(clauses)
        # random variable permutation (original local i -> solver CNF var perm[i] in 1..300)
        perm_seed = int(cfg.get("perm_seed", 0))
        if perm_seed:
            rngp = random.Random(perm_seed)
            labels = list(range(1, 301))
            rngp.shuffle(labels)
            perm = labels
        else:
            perm = list(range(1, 301))
        # Apply permutation to all base clauses.
        clauses = [[perm[lit - 1] if lit > 0 else -perm[-lit - 1] for lit in cl] for cl in clauses]
        # Optional clause order + literal order shuffle (after permutation).
        reorder_seed = int(cfg.get("reorder_seed", 0))
        if reorder_seed:
            rngr = random.Random(reorder_seed)
            rngr.shuffle(clauses)
            for cl in clauses:
                rngr.shuffle(cl)
        # Cube units added after base clauses (variables refer to solver labels already? cube defined in original local indices)
        cube = cfg.get("cube")
        cube_units = []
        if cube:
            cpoint = int(cube["point"])
            crow = inst["point_rows"][cpoint]
            pair = cube["pair"]
            assert len(pair) == 2 and all(0 <= p < 6 for p in pair)
            tlocals = [crow[pair[0]], crow[pair[1]]]
            flocals = [crow[j] for j in range(6) if j not in pair]
            for i in tlocals:
                cube_units.append(perm[i])
            for i in flocals:
                cube_units.append(-perm[i])
            clauses = clauses + [[u] for u in cube_units]
            rec["cube_locals_true"] = [i + 1 for i in sorted(tlocals)]
            rec["cube_locals_false"] = [i + 1 for i in sorted(flocals)]
        # Preferred phases (on solver variable labels).
        phase_mode = cfg.get("phase_mode", "none")
        phase_lits = None
        if phase_mode != "none":
            phseed = int(cfg.get("phase_seed", 0)) or 12345
            rngph = random.Random(phseed)
            if phase_mode == "all_false":
                phase_lits = [-v for v in range(1, 301)]
            elif phase_mode == "all_true":
                phase_lits = [v for v in range(1, 301)]
            elif phase_mode.startswith("random_p"):
                pplus = float(cfg.get("p_plus", phase_mode.split("random_p", 1)[1] or "0.5"))
                phase_lits = [v if rngph.random() < pplus else -v for v in range(1, 301)]
            elif phase_mode == "random50":
                phase_lits = [v if rngph.random() < 0.5 else -v for v in range(1, 301)]
            else:
                raise ValueError(f"unknown phase_mode {phase_mode}")
        # Optional symmetry breaking for the order-16 stabilizer G=Stab_GSp(Y0),
        # extracted and audited in stab_analysis.json.  G acts freely on the
        # 400 points and on the set of solutions (K3293: a disjoint 2-cover has
        # trivial stabilizer), and freely on each of the 16 regular free-line
        # orbits of size 16.  For the ordered concatenation of the first k
        # regular orbits, require its bit pattern y to satisfy y <=_lex g(y)
        # for all g in G.  Every G-orbit of solutions contains such a
        # lex-minimal representative (ties only if the pattern itself is
        # stabilized), so full-instance + SB is equisatisfiable with full
        # instance.  SB must NOT be combined with a non-G-invariant cube:
        # the canonical representative of a solution in that cube may lie in
        # another cube.  Aux vars are numbered from 301.
        nvars = 300
        if cfg.get("sb"):
            sab = json.loads((HERE / "stab_analysis.json").read_text(encoding="utf-8"))
            fp = sab["free_perms"]
            nid = [p for p in fp if any(p[i] != i for i in range(300))]
            assert len(nid) == 15, len(nid)
            reg = [o for o in sab["free_orbits"] if len(o) == 16]
            korb = int(cfg.get("sb_orbits", 2))
            assert 1 <= korb <= len(reg)
            seq = [v for o in reg[:korb] for v in o]
            L = len(seq)
            nextvar = 301
            sb_clauses = []
            aux_count = 0
            # p_t for t=0..L-1; p_0 is true, p_{t+1} <-> p_t & (y_t == z_t)
            for hi, g in enumerate(nid):
                ps = list(range(nextvar, nextvar + L)); nextvar += L; aux_count += L
                sb_clauses.append([ps[0]])
                for t in range(L):
                    y = perm[seq[t]]          # solver label of original local seq[t]
                    z = perm[g[seq[t]]]       # solver label of its g-image
                    assert y != z
                    if t < L - 1:
                        qn = ps[t + 1]
                        # qn -> p_t
                        sb_clauses.append([-qn, ps[t]])
                        # qn -> (y -> z), qn -> (z -> y)
                        sb_clauses.append([-qn, -y, z])
                        sb_clauses.append([-qn, y, -z])
                        # (p_t & y & z) -> qn ; (p_t & -y & -z) -> qn
                        sb_clauses.append([-ps[t], -y, -z, qn])
                        sb_clauses.append([-ps[t], y, z, qn])
                    # p_t -> not(y=1,z=0)
                    sb_clauses.append([-ps[t], -y, z])
            clauses = clauses + sb_clauses
            nvars = nextvar - 1
            rec["sb"] = {"group": "Stab_GSp(Y0)", "order": 16, "nonidentity": len(nid),
                         "orbits_used": korb, "seq_len": L, "aux_vars": aux_count,
                         "sb_clauses": len(sb_clauses), "regular_orbits_available": len(reg),
                         "seq_head": seq[:20], "method": "lex-min pattern on first k regular free-line orbits under all 15 nonidentity elements"}
        else:
            rec["sb"] = None
        rec["nvars"] = nvars
        rec["base_clauses"] = base_clauses
        rec["nrows"] = nrows
        rec["cnf_clauses"] = len(clauses)
        rec["cube_units_count"] = len(cube_units)
        rec["perm_head"] = perm[:10]
        # Import after config parse so errors get recorded.
        from pysat.solvers import Solver
        kwargs = {"bootstrap_with": clauses, "use_timer": True}
        if cfg.get("with_proof", False):
            kwargs["with_proof"] = True
        tsetup0 = time.time()
        s = Solver(name=cfg["solver"], **kwargs)
        # Solver-specific parameters: call backend configure one key at a time
        # (Glucose42's configure only handles one key per call, and is the only
        # solver besides CaDiCaL153/195/300 for which configure is meaningful).
        backend = getattr(s, "solver", None)
        for k, v in cfg.get("configure", {}).items():
            if backend is not None:
                backend.configure({k: v})
        if phase_lits is not None:
            s.set_phases(phase_lits)
            rec["phase_lits_head"] = phase_lits[:12]
        rec["setup_s"] = round(time.time() - tsetup0, 3)
        if args.budget:
            s.conf_budget(int(args.budget))
            res = s.solve_limited()
        else:
            res = s.solve()
        rec["solve_wall_s"] = round(time.time() - tsetup0, 3)
        st = s.accum_stats()
        rec["stats"] = {str(k): int(v) for k, v in st.items()}
        try:
            rec["backend_time_s"] = round(float(s.time()), 4)
        except Exception:
            pass
        if res is True:
            rec["status"] = "SAT"
            model = s.get_model()
            pos = [v for v in model if 0 < v <= 300]
            invperm = {perm[i]: i for i in range(300)}
            chosen = sorted(invperm[v] for v in pos if v in invperm)
            ok, checks, sol = validate_solution(inst, chosen, cfg.get("variant", "point_only"))
            rec["checks"] = checks
            rec["VALID"] = ok
            rec["model"] = sol
            if ok:
                # save witness immediately under witnesses/ as well
                wdir = HERE / "witnesses"
                wdir.mkdir(exist_ok=True)
                (wdir / f"{args.id}.json").write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
        elif res is False:
            rec["status"] = "UNSAT"
            if cfg.get("with_proof", False):
                proof = s.get_proof()
                ptext = "\n".join(proof) + ("\n" if proof else "")
                pdir = HERE / "proofs"
                pdir.mkdir(exist_ok=True)
                raw_path = pdir / f"{args.id}.drat"
                gz_path = pdir / f"{args.id}.drat.gz"
                with gzip.open(gz_path, "wt", encoding="utf-8", newline="\n") as fh:
                    fh.write(ptext)
                rec["proof"] = {
                    "gz": gz_path.name, "gz_bytes": gz_path.stat().st_size,
                    "uncompressed_bytes": len(ptext.encode("utf-8")),
                    "lines": len(proof),
                }
        elif res is None:
            rec["status"] = "BUDGET_EXHAUSTED"
        else:
            rec["status"] = "LIMITED_OTHER"
        s.delete()
    except BaseException as e:
        rec["status"] = "ERROR"
        rec["error"] = f"{type(e).__name__}: {e}"
        rec["traceback"] = traceback.format_exc()
    rec["wall_s"] = round(time.time() - t0, 3)
    tmp = outpath.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    os.replace(tmp, outpath)
    print(json.dumps({k: v for k, v in rec.items() if k not in ("model", "checks", "traceback", "perm_head")}, default=str), flush=True)
    return 0 if rec["status"] in ("SAT", "UNSAT", "BUDGET_EXHAUSTED") else 1


if __name__ == "__main__":
    sys.exit(main())
