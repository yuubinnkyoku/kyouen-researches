"""Independent verification of quotient_search output against the geometry.

Three separate checks, none of which trusts the C program:

1. The dumped system is compared field by field with a fresh
   model_for(name, rep, q, m, force=True) from quotient.py, so the C program
   was definitely solving the quotient system and not something else.
2. Every solution bit string is re-checked against every equation of that
   fresh Model in Python integer arithmetic.
3. Every solution is expanded to a point set (or line set) and fed to
   quotient.verify_solution against the full W(3,q), which checks every line
   (or every point) of the geometry, not only the orbit representatives.

Nothing is written outside the experiment directory.

Usage:
  python verify_solutions.py --cell p3_01 --side points \
      --system output/systems/p3_01_points.txt \
      --sol output/search_runs/p3_01_points.sols.txt \
      --log output/search_runs/p3_01_points.log \
      --out output/search_runs/p3_01_points.json
"""
import argparse
import json
from pathlib import Path

import quotient as Q
import dump_system as D

HERE = Path(__file__).resolve().parent


def parse_system(path):
    """Read the plain-text system back (no geometry involved)."""
    meta = {}
    forced = {}
    cons = []
    for raw in Path(path).read_text().splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        f = line.split()
        key = f[0]
        if key == "c":
            rhs = int(f[1])
            k = int(f[2])
            terms = [(int(f[3 + 2 * i]), int(f[4 + 2 * i])) for i in range(k)]
            assert len(f) == 3 + 2 * k, line
            cons.append((rhs, terms))
        elif key == "forced":
            forced[int(f[1])] = int(f[2])
        else:
            meta[key] = f[1] if len(f) > 1 else ""
    return meta, forced, cons


def parse_log(path):
    """key/value lines of the C run plus sol lines if they went to stdout."""
    stats, sols = {}, []
    for raw in Path(path).read_text().splitlines():
        if raw.startswith("sol "):
            sols.append(raw.split()[1])
            continue
        f = raw.split()
        if len(f) == 2 and not raw.startswith("#"):
            stats[f[0]] = f[1]
    return stats, sols


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", required=True)
    ap.add_argument("--side", choices=["points", "lines"], default="points")
    ap.add_argument("--system", required=True)
    ap.add_argument("--sol", default=None)
    ap.add_argument("--log", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    meta, forced, cons = parse_system(args.system)
    stats, log_sols = parse_log(args.log) if args.log else ({}, [])
    bits = []
    if args.sol and Path(args.sol).exists():
        for raw in Path(args.sol).read_text().splitlines():
            if raw.startswith("sol "):
                bits.append(raw.split()[1])
    bits = bits or log_sols

    # ---- 1. the dump must be exactly what quotient.py builds now ----------
    mod, info, geo = D.build(args.cell, int(meta["q"]), int(meta["m"]),
                            args.side, D.load_reps())
    pts, lines, variables, side = geo
    dump_ok = (int(meta["nvars"]) == mod.nvars and
               int(meta["ncons"]) == len(mod.cons) and
               int(meta["trivial_fail"]) == (1 if mod.trivial_fail else 0) and
               forced == dict(mod.forced) and
               cons == [(r, list(t)) for r, t in mod.cons])
    out = dict(cell=args.cell, side=args.side, system=str(args.system),
               dump_matches_model=dump_ok,
               nvars=mod.nvars, ncons=len(mod.cons),
               trivial_fail=bool(mod.trivial_fail),
               target_size=info["target_size"], m=info["m"], q=info["q"],
               stats=stats,
               reported_solutions=int(stats.get("solutions", -1)),
               n_solution_lines=len(bits),
               checked=0, all_constraints_ok=None, all_verified=None,
               sizes=[], max_bad_lines=None, duplicate_solutions=0,
               bad_solutions=[])
    if not dump_ok:
        out["note"] = "dump does not match model_for: verification aborted"
        print(f"[{args.cell}/{args.side}] DUMP MISMATCH -- aborting")
        if args.out:
            json.dump(out, open(args.out, "w"), indent=1)
        return 1

    # ---- 2 + 3. check every solution --------------------------------------
    sizes = set()
    ok_cons = True
    ok_ver = True
    max_bad = 0
    seen = set()
    target = info["target_size"]
    m = info["m"]
    for b in bits:
        assert len(b) == mod.nvars, (len(b), mod.nvars)
        sol = [i for i, ch in enumerate(b) if ch == "1"]
        if tuple(sol) in seen:
            out["duplicate_solutions"] += 1
        seen.add(tuple(sol))
        # (2) equations
        for rhs, terms in mod.cons:
            lhs = sum(w for v, w in terms if b[v] == "1")
            if lhs != rhs:
                ok_cons = False
                out["bad_solutions"].append(dict(kind="equation", sol=b))
                break
        # (3) full geometry
        size, bad = Q.verify_solution(pts, lines, variables, sol, m, side=side)
        sizes.add(size)
        max_bad = max(max_bad, bad)
        if size != target or bad != 0:
            ok_ver = False
            out["bad_solutions"].append(dict(kind="geometry", sol=b,
                                             size=size, bad_lines=bad))
        out["checked"] += 1
    out["all_constraints_ok"] = ok_cons
    out["all_verified"] = ok_ver
    out["sizes"] = sorted(sizes)
    out["max_bad_lines"] = max_bad

    # "trivial_fail" is exact: Model.__init__ found a constraint contradicted
    # by the forced variables alone, so nothing has to be searched.
    complete = (stats.get("status") in ("exhausted", "trivial_fail") and
                stats.get("capped") == "0" and stats.get("timeout") == "0" and
                stats.get("limited") == "0")
    out["search_complete"] = complete
    out["solutions"] = len(bits)
    out["ok"] = bool(complete and ok_cons and ok_ver and
                     len(bits) == out["reported_solutions"] and
                     out["duplicate_solutions"] == 0)
    if args.out:
        json.dump(out, open(args.out, "w"), indent=1)

    print(f"[{args.cell}/{args.side}] dump_matches_model={dump_ok} "
          f"reported={out['reported_solutions']} lines={len(bits)} "
          f"status={stats.get('status')} complete={complete}")
    print(f"    solutions={len(bits)} sizes={sorted(sizes)} "
          f"max_bad_lines={max_bad} equations_ok={ok_cons} "
          f"geometry_ok={ok_ver} duplicates={out['duplicate_solutions']} "
          f"ok={out['ok']}")
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
