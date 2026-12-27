"""Orbit-blocking incremental ALLSAT over the pure residual exact-cover CNF.

Uses the tracked explicit stabilizer H = Stab_{PSp(4,7)}(anchor C4), order 144,
acting on the 372 residual candidates (Hcand_144x372.u16).

For each SAT model x (96 selected candidates), its H-orbit {h(x): h in H} consists
of valid models of equal cardinality 96. Adding, for every distinct orbit member
y, the blocking clause OR_{l in y} -z_l forbids all models whose selected set is
a superset of y; equal cardinality forces equality with y. Hence one SAT call
blocks a whole H-orbit. When UNSAT, raw model count = sum over orbit
representatives of 144 / |Stab_H(x)| (orbit-stabilizer theorem); orbit size is
computed as the number of distinct h(x). Preblocked baseline orbits are counted
with their exact H-orbit sizes.
"""
import argparse, hashlib, json, os, sys, time
import numpy as np

OUT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(OUT, "..", ".."))
META = json.load(open(os.path.join(OUT, "cnf_meta.json")))
NV = META["nvars"]
CAND = META["cand"]
LINES = META["lines"]
ANCHOR = META["anchor_lines"]
ANCHOR_BITS = sum(1 << L for L in ANCHOR)
H = np.fromfile(os.path.join(ROOT, "research/experiments/w37-c4-sym-round39-20261227/Hcand_144x372.u16"), dtype=np.uint16).reshape(144, 372)
H_ORDER = 144

def validate_sel(sel):
    assert len(sel) == 96 and len(set(sel)) == 96, ("count", len(sel), len(set(sel)))
    assert all(1 <= v <= NV for v in sel)
    loads = [0] * 400
    mask = ANCHOR_BITS
    for L in ANCHOR:
        for p in LINES[L]:
            loads[p] += 1
    for v in sel:
        L = CAND[v - 1]
        assert not ((mask >> L) & 1), "duplicate line"
        mask |= 1 << L
        for p in LINES[L]:
            loads[p] += 1
    assert all(x == 2 for x in loads), ("loads", sorted(set(loads)))
    assert mask.bit_count() == 100
    assert (mask & ANCHOR_BITS) == ANCHOR_BITS
    return mask

def orbit_of(sel):
    """sel: 1-based var ids. Returns sorted distinct orbit members (each tuple of 1-based vars)."""
    base = np.array(sel, dtype=np.int64) - 1
    members = set()
    for r in range(H_ORDER):
        img = H[r, base].astype(np.int64) + 1
        members.add(tuple(sorted(int(x) for x in img)))
    return sorted(members)

def full_mask_to_sel(mask):
    return sorted(vi + 1 for vi, L in enumerate(CAND) if (mask >> L) & 1)

def load_cnf():
    cl = []
    with open(os.path.join(OUT, "residual.cnf")) as f:
        for line in f:
            if line[0] in "cp":
                continue
            cl.append([int(x) for x in line.split()[:-1]])
    return cl

def baseline_orbits():
    """Parse tracked round38 base_out.tsv (118 validated models), compute H-orbits."""
    path = os.path.join(ROOT, "research/experiments/w37-c4-enum-round38-20261227/base_out.tsv")
    orbits = {}
    labels = {}
    for line in open(path):
        idx_s, hexmask, depth = line.split()
        mask = int(hexmask, 16)
        sel = full_mask_to_sel(mask)
        validate_sel(sel)
        members = orbit_of(sel)
        key = members[0]
        if key not in orbits:
            orbits[key] = members
        labels[mask] = idx_s
    return orbits, labels

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--phases", default="y0", choices=["y0", "none", "random"])
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--preblock-baseline", type=int, default=0)
    ap.add_argument("--max-orbits", type=int, default=0, help="0=until UNSAT")
    ap.add_argument("--time", type=float, default=0, help="soft wall budget seconds (checked between solves)")
    ap.add_argument("--config", default=None)
    ap.add_argument("--outdir", default=None)
    args = ap.parse_args()

    outdir = args.outdir or OUT
    os.makedirs(outdir, exist_ok=True)
    tag = args.tag
    models_path = os.path.join(outdir, f"{tag}_orbits.tsv")
    progress_path = os.path.join(outdir, f"{tag}_progress.log")
    result_path = os.path.join(outdir, f"{tag}_result.json")
    prog = open(progress_path, "w", buffering=1)
    def log(msg):
        prog.write(msg + "\n")
        print(msg, flush=True)

    from pysat.solvers import Solver
    cl = load_cnf()
    kw = dict(name=args.solver, bootstrap_with=cl, use_timer=True)
    if args.config:
        kw["config"] = json.loads(args.config)
    t0 = time.time()
    s = Solver(**kw)
    log(f"START tag={tag} solver={args.solver} phases={args.phases} preblock_baseline={args.preblock_baseline} construct_s={time.time()-t0:.3f} cnf_sha={META['cnf_sha256'][:16]}")

    Y0_SET = set(META["y0_vars"])
    if args.phases == "y0":
        s.set_phases([v if v in Y0_SET else -v for v in range(1, NV + 1)])
    elif args.phases == "random":
        import random
        rng = random.Random(args.seed or 1)
        s.set_phases([v if rng.random() < 0.25 else -v for v in range(1, NV + 1)])

    preblocked = {}
    preblocked_raw = 0
    base_labels = {}
    if args.preblock_baseline:
        borbs, base_labels = baseline_orbits()
        assert len(borbs) == 87, len(borbs)
        assert sum(len(v) for v in borbs.values()) == 12132, sum(len(v) for v in borbs.values())
        for key, members in borbs.items():
            for m in members:
                # validate every orbit member geometry
                validate_sel(list(m))
                ok = s.add_clause([-v for v in m])
                assert ok is not False
            preblocked[key] = len(members)
            preblocked_raw += len(members)
        log(f"PREBLOCK baseline_orbits={len(borbs)} raw_models={preblocked_raw} clauses_added={preblocked_raw} elapsed_s={time.time()-t0:.3f}")

    records = []
    raw_total = preblocked_raw
    n_orbits = 0
    status = "RUNNING"
    with open(models_path, "w", buffering=1) as mf:
        mf.write("# orbit_idx\telapsed_s\tsolve_s\torbit_size\tstab_order\traw_cumulative\tfull_mask_hex\tselected_vars_0based\n")
        while True:
            if args.max_orbits > 0 and n_orbits >= args.max_orbits:
                status = "ORBIT_LIMIT"
                break
            if args.time > 0 and time.time() - t0 >= args.time:
                status = "TIME_BUDGET"
                break
            ts = time.time()
            sat = s.solve()
            solve_s = time.time() - ts
            if not sat:
                status = "UNSAT"
                break
            model = s.get_model()
            sel = sorted(lit for lit in model if 1 <= lit <= NV)
            try:
                full_mask = validate_sel(sel)
            except AssertionError as e:
                log(f"VALIDATION_FAIL sel={sel} err={e}")
                raise
            members = orbit_of(sel)
            osize = len(members)
            assert H_ORDER % osize == 0
            # validate every distinct orbit member independently against full geometry
            for mem in members:
                mfull = validate_sel(list(mem))
                assert mfull not in preblocked, ("preblocked model re-found", hex(mfull))
            assert all(len(mem) == 96 for mem in members)
            # add blocking clause for each distinct orbit member
            for mem in members:
                ok = s.add_clause([-v for v in mem])
                assert ok is not False
            cum = raw_total + osize
            records.append({
                "orbit_idx": n_orbits, "elapsed_s": time.time() - t0, "solve_s": solve_s,
                "orbit_size": osize, "stab_order": H_ORDER // osize,
                "full_mask_hex": f"{full_mask:0100x}", "sel_zero_based": [v - 1 for v in sel],
                "raw_cumulative": cum,
            })
            mf.write(f"{n_orbits}\t{time.time()-t0:.4f}\t{solve_s:.4f}\t{osize}\t{H_ORDER//osize}\t{cum}\t{full_mask:0100x}\t" + " ".join(str(v - 1) for v in sel) + "\n")
            raw_total = cum
            n_orbits += 1
            st = s.accum_stats()
            log(f"ORBIT idx={n_orbits-1} size={osize} stab={H_ORDER//osize} raw_cumulative={raw_total} elapsed_s={time.time()-t0:.3f} solve_s={solve_s:.4f} rate_orbits={n_orbits/(time.time()-t0):.3f}/s rate_raw={raw_total/(time.time()-t0):.1f}/s conflicts={st.get('conflicts')} decisions={st.get('decisions')} learned={st.get('learned')}")
            # checkpoint JSON after every orbit
            ck = {
                "tag": tag, "status": "RUNNING", "solver": args.solver, "phases": args.phases,
                "preblock_baseline": args.preblock_baseline, "preblocked_orbits": len(preblocked), "preblocked_raw": preblocked_raw,
                "new_orbits": n_orbits, "raw_total": raw_total, "elapsed_s": time.time() - t0,
                "orbit_size_hist": {str(k): sum(1 for r in records if r["orbit_size"] == k) for k in sorted(set(r["orbit_size"] for r in records))},
                "records": records, "stats": st,
            }
            json.dump(ck, open(result_path, "w"), indent=1)
    # final
    st = s.accum_stats()
    elapsed = time.time() - t0
    orbit_hist = {str(k): sum(1 for r in records if r["orbit_size"] == k) for k in sorted(set(r["orbit_size"] for r in records))}
    # expected raw from orbit-stabilizer as independent summation
    raw_from_sizes = sum(r["orbit_size"] for r in records) + preblocked_raw
    res = {
        "tag": tag, "status": status, "solver": args.solver, "phases": args.phases, "seed": args.seed,
        "preblock_baseline": args.preblock_baseline, "preblocked_orbits": len(preblocked), "preblocked_raw": preblocked_raw,
        "new_orbits": n_orbits, "total_orbits_counted": len(preblocked) + n_orbits,
        "raw_total": raw_from_sizes, "raw_total_matches_cum": raw_from_sizes == raw_total,
        "orbit_size_hist": orbit_hist, "elapsed_s": elapsed,
        "rate_orbits_per_s": n_orbits / elapsed if elapsed > 0 else None,
        "rate_raw_models_per_s": raw_from_sizes / elapsed if elapsed > 0 else None,
        "final_stats": st, "solver_time": s.time(), "nof_clauses_after": s.nof_clauses(),
        "orbits_file": models_path, "orbits_sha256": hashlib.sha256(open(models_path, "rb").read()).hexdigest(),
        "records": records,
        "baseline_counts": {k: int(v) for k, v in __import__("collections").Counter(base_labels.values()).items()} if base_labels else {},
    }
    json.dump(res, open(result_path, "w"), indent=1)
    log(f"END status={status} new_orbits={n_orbits} preblocked_orbits={len(preblocked)} total_raw={raw_from_sizes} elapsed_s={elapsed:.3f} rate_raw={raw_from_sizes/elapsed if elapsed>0 else 0:.1f}/s stats={st}")
    s.delete()

if __name__ == "__main__":
    main()
