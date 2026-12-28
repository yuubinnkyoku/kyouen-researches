"""Round51 validation of enh2+r47new+r48deep6 + ALL 1140 line-local identities.

 A. Geometry: full1140_model re-derives all 1140 identities from base_model
    incidence and matches the tracked snapshot field-by-field; snapshot SHA256
    checked.  All 36 tracked linecuts equal the E0_OTp_4 family; all 36 tracked
    MM_MMp_4 snapshot entries equal the geometry-derived MM-direct identities.
 A2. All 37,296 tracked census masks in numpy: 96 selected, full 400-point loads
    ==2 including anchors, exact residual point equations; then every one of
    the 1140 identities evaluated (42,517,440 evaluations, zero failures
    required) plus an independent second check: sum of exact residual point
    loads over the identity's pts equals rhs on every mask.
 A3. Proto audit: for all six remaining/target tuples, model has 1758
    constraints / 525 vars; every distinct identity equality (incl. all 36
    MM_MMp_4 MM-direct ones) is literally present in model.Proto() with the
    intended coefficient vector and rhs; added-equality count is 1140.
 B. Five known fixed full models (all 372 booleans fixed to a known census
    mask) -> OPTIMAL, 0 branches / 0 conflicts, under the full1140 model.
 C. Known-infeasible control P=[0,1,2,3,4] workers=2 seed=1 -> INFEASIBLE.
 D. Prior closed fixed-MM cases (idx3 MM0, idx15 MM1, idx3 MM18) under the
    full1140 model -> INFEASIBLE.
"""
import collections
import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import numpy as np
import base_model as B
import full1140_model as N
from ortools.sat.python import cp_model

R41 = os.path.join(B.ROOT, 'research/experiments/w37-known-anchor-census-round41-20261227')
ANCHORS = [0, 7, 329, 16]
OUT = os.path.join(HERE, 'verify_full1140.out')
lines_out = []


def log(s):
    print(s, flush=True)
    lines_out.append(s)
    with open(OUT, 'a', encoding='utf-8') as f:
        f.write(s + '\n')


def scan_masks():
    masks = []
    with open(os.path.join(R41, 'generated_raw_masks.tsv'), encoding='utf-8') as f:
        for ln in f:
            if ln.startswith('#') or not ln.strip():
                continue
            lab, hx = ln.rstrip('\n').split('\t')
            masks.append(int(hx, 16))
    return masks


def check_census(masks):
    t0 = time.time()
    log('=== A. census check: all 37,296 tracked masks x 1140 identities ===')
    log(f'full1140 snapshot {N.SNAP_NAME} sha256={N.SNAP_SHA256}')
    log(f'geometry identities={len(N.DERIVED)} distinct={len(N.DISTINCT)} families={len(N.FAMILY_SUMMARY)} '
        f'mm_direct={len(N.MM_DIRECT)} tracked36_matched={len(N.TRACKED36)}')
    n = len(masks)
    ok_n = n == 37296
    X = np.zeros((n, 372), dtype=np.int8)
    for j in range(372):
        bit = 1 << B.cand[j]
        X[:, j] = np.fromiter(((m & bit) != 0 for m in masks), dtype=np.int8, count=n)
    W = np.zeros((372, 400), dtype=np.int32)
    for j in range(372):
        for p in B.lines[B.cand[j]]:
            W[j, p] += 1
    loads_res = X.astype(np.int32) @ W
    anchor = np.zeros(400, dtype=np.int32)
    for li in ANCHORS:
        for p in B.lines[li]:
            anchor[p] += 1
    loads_full = loads_res + anchor[None, :]
    selcount = X.astype(np.int32).sum(axis=1)
    checks = {}
    checks['n_masks'] = (n == 37296, int(n))
    checks['sel96'] = (bool(np.all(selcount == 96)), int(np.count_nonzero(selcount != 96)))
    checks['full_loads2'] = (bool(np.all(loads_full == 2)), int(np.count_nonzero(~np.all(loads_full == 2, axis=1))))
    point_bad = 0
    for p in B.D1 + B.D2:
        point_bad += int(np.count_nonzero(loads_res[:, p] != B.dem[p]))
    checks['residual_point_eqs'] = (point_bad == 0, point_bad)
    log(f'census masks={n} loaded in {time.time()-t0:.2f}s sel96_ok={checks["sel96"][0]} full_loads2_ok={checks["full_loads2"][0]} point_eq_bad={point_bad}')
    sys.stdout.flush()
    # identity evaluations: direct weights from the CP-SAT constraints.
    fam_fail = collections.Counter()
    fam_eval = collections.Counter()
    total_fail = 0
    total_eval = 0
    # independent second check: sum of exact residual point loads over pts.
    pointload_fail = 0
    for c in N.DERIVED:
        idx = sorted(c['w'].keys())
        w = np.array([c['w'][l] for l in idx], dtype=np.int32)
        vals = X[:, idx].astype(np.int32) @ w
        bad = int(np.count_nonzero(vals != c['rhs']))
        vals2 = loads_res[:, c['pts']].astype(np.int32).sum(axis=1)
        bad2 = int(np.count_nonzero(vals2 != c['rhs']))
        fam = f"{c['jtype']}_{c['pointclass']}_{c['npts']}"
        fam_eval[fam] += n
        fam_fail[fam] += bad
        total_fail += bad
        total_eval += n
        pointload_fail += bad2
    log(f'identities_evaluations={total_eval} identity_failures={total_fail} (expected 42,517,440 eval, 0 fail)')
    log(f'independent_pointload_sum_evaluations={total_eval} failures={pointload_fail}')
    for fam in sorted(fam_eval):
        log(f'family {fam:16s} count={fam_eval[fam]//n:3d} evals={fam_eval[fam]:8d} failures={fam_fail[fam]}')
    # snapshot cross-checks (tracked linecuts36, MM36) evaluated directly.
    line36 = json.load(open(os.path.join(HERE, 'tracked_linecuts36_validation.json'), encoding='utf-8'))
    l36_fail = 0
    for s in line36['cuts']:
        idx = sorted(int(k) for k in s['w'])
        w = np.array([int(s['w'][str(k)]) for k in idx], dtype=np.int32)
        l36_fail += int(np.count_nonzero(X[:, idx].astype(np.int32) @ w != int(s['rhs'])))
    mm36 = json.load(open(os.path.join(HERE, 'mm_linecut_identities.json'), encoding='utf-8'))
    mm_fail = 0
    for s in mm36:
        idx = sorted(int(k) for k in s['w'])
        w = np.array([int(s['w'][str(k)]) for k in idx], dtype=np.int32)
        mm_fail += int(np.count_nonzero(X[:, idx].astype(np.int32) @ w != 8))
    log(f'tracked_linecuts36 direct eval={36*n} failures={l36_fail}; tracked MM_MMp_4 direct eval={36*n} failures={mm_fail}')
    ok = ok_n and total_fail == 0 and pointload_fail == 0 and all(v[0] for v in checks.values()) and l36_fail == 0 and mm_fail == 0
    return ok, dict(census_masks=n, identities=len(N.DERIVED), identity_evaluations=total_eval,
                    identity_failures=total_fail, independent_pointload_evaluations=total_eval,
                    independent_pointload_failures=pointload_fail,
                    tracked_linecuts36_failures=l36_fail, tracked_mm36_failures=mm_fail,
                    checks={k: dict(ok=v[0], detail=v[1]) for k, v in checks.items()},
                    families={k: dict(evals=fam_eval[k], failures=fam_fail[k]) for k in sorted(fam_eval)},
                    elapsed_s=round(time.time() - t0, 2))


def _lin_key_from_indices(pairs):
    return tuple(sorted((int(v), int(c)) for v, c in pairs))


def check_proto():
    log('=== A3. Proto audit: all 1140 equalities literally present ===')
    ok = True
    summary = {}
    # expected derived key multiplicity and root x-only multiplicity.
    want_mult = collections.Counter()
    for c in N.DERIVED:
        want_mult[N.wkey(c)] += 1
    root_counts = collections.Counter()
    rmodel, rx, rinfo = N.R.build([0, 2], fix_mm=6, cuts=N.ROOT_CUTS)
    ridx = {j: rx[j].Index() for j in range(372)}
    rr_idx_to_j = {v: j for j, v in ridx.items()}
    for con in rmodel.Proto().constraints:
        if not con.has_linear():
            continue
        lin = con.linear
        if len(lin.domain) != 2 or lin.domain[0] != lin.domain[1]:
            continue
        if any(int(v) not in rr_idx_to_j for v in lin.vars):
            continue
        mp = {int(v): int(c) for v, c in zip(lin.vars, lin.coeffs)}
        wk = (tuple(sorted((rr_idx_to_j[j], mp[ridx[j]]) for j in range(372) if ridx[j] in mp)), int(lin.domain[0]))
        root_counts[wk] += 1
    assert len(rmodel.Proto().constraints) == 618
    for idx, mm in [(3, 6), (3, 8), (3, 10), (3, 12), (3, 14), (15, 7)]:
        P = B.TARGETS[idx]
        model, x, info = N.build(P, fix_mm=mm, cuts=N.CUTS_NAME, identities='all1140')
        idx_of = {j: x[j].Index() for j in range(372)}
        ncon = len(model.Proto().constraints)
        nvar = len(model.Proto().variables)
        got = collections.Counter()
        n_xonly_eq = 0
        for con in model.Proto().constraints:
            if not con.has_linear():
                continue
            lin = con.linear
            if len(lin.domain) != 2 or lin.domain[0] != lin.domain[1]:
                continue
            if len(lin.vars) == 0 or any(int(v) not in idx_of.values() for v in lin.vars):
                continue
            n_xonly_eq += 1
            mp = {int(v): int(c) for v, c in zip(lin.vars, lin.coeffs)}
            wk = (tuple(sorted((j, mp[idx_of[j]]) for j in range(372) if idx_of[j] in mp)), int(lin.domain[0]))
            got[wk] += 1
        missing = []
        wrongcount = []
        for wk, mult in want_mult.items():
            need = mult + root_counts.get(wk, 0)
            if got[wk] < mult:
                missing.append(wk)
            elif got[wk] != need:
                wrongcount.append((wk, got[wk], need))
        # distinct keys with got>=mult (in case root eq adds count).
        matched = sum(1 for wk, mult in want_mult.items() if got[wk] >= mult)
        # tracked MM direct and tracked linecuts explicitly
        mm_ok = 0
        for sp in info['mm_direct_specs']:
            wk = (tuple(sorted((idx_of[j], wt) for j, wt in sp['w'])), sp['rhs'])
            if got[wk] >= 1:
                mm_ok += 1
        l36_ok = 0
        for sp in info['tracked_linecut_identity_specs']:
            wk = (tuple(sorted((idx_of[j], wt) for j, wt in sp['w'])), sp['rhs'])
            if got[wk] >= 1:
                l36_ok += 1
        good = (ncon == 1758 and nvar == 525 and info['ncut_line'] == 1140 and len(info['identity_specs']) == 1140
                and len(info['mm_direct_specs']) == 36 and not missing and matched == len(want_mult)
                and mm_ok == 36 and l36_ok == 36 and n_xonly_eq >= len(want_mult))
        ok = ok and good
        summary[f'idx{idx}_MM{mm}'] = dict(constraints=ncon, vars=nvar, identities=info['ncut_line'],
                                          mm_direct=len(info['mm_direct_specs']), distinct_keys=len(want_mult),
                                          matched=matched, missing=len(missing), mm_direct_found=mm_ok,
                                          tracked36_found=l36_ok, xonly_eqs=n_xonly_eq, good=good)
        log(f'proto idx={idx} MM={mm} constraints={ncon} vars={nvar} identities={info["ncut_line"]} '
            f'distinct_keys_matched={matched}/{len(want_mult)} missing={len(missing)} mm_direct_found={mm_ok}/36 '
            f'tracked36_found={l36_ok}/36 xonly_eqs={n_xonly_eq} good={good}')
    # also verify root x-only count for transparency
    log(f'root model P=[0,2] MM6 x-only equalities={sum(root_counts.values())} distinct={len(root_counts)}; added equality count={len(N.DERIVED)}')
    return ok, summary


def check_fixed_and_control(masks):
    log('=== B/C. five fixed known models OPTIMAL + known-infeasible control ===')
    want = [(0, 1), (1, 2), (0, 6), (1, 2, 6), (0, 1, 7, 8)]
    found = {}
    for m in masks:
        P = tuple(q for q in range(12) if (m >> B.cand[B.pvar[q]]) & 1)
        if P in want and P not in found:
            found[P] = m
        if len(found) == len(want):
            break
    ok = True
    fixed = {}
    for P in want:
        m = found[P]
        model, x, info = N.build(P, cuts=N.CUTS_NAME, identities='all1140')
        for j in range(372):
            model.Add(x[j] == (1 if (m >> B.cand[j]) & 1 else 0))
        solver = B.make_solver(60.0, 1, 1, 1, True)
        st = solver.Solve(model)
        name = solver.StatusName(st)
        good = st == cp_model.OPTIMAL and int(solver.NumBranches()) == 0 and int(solver.NumConflicts()) == 0
        ok = ok and good
        fixed[str(P)] = dict(status=name, wall_time=solver.WallTime(), branches=int(solver.NumBranches()),
                             conflicts=int(solver.NumConflicts()), constraints=len(model.Proto().constraints),
                             good=bool(good))
        log(f'fixed known P={P} cuts={N.CUTS_NAME} status={name} {solver.WallTime():.3f}s '
            f'branches={solver.NumBranches()} conflicts={solver.NumConflicts()} constraints={len(model.Proto().constraints)} good={good}')
    P = [0, 1, 2, 3, 4]
    model, x, info = N.build(P, cuts=N.CUTS_NAME, identities='all1140')
    solver = B.make_solver(120.0, 2, 1, 1, True)
    t0 = time.time()
    st = solver.Solve(model)
    dt = time.time() - t0
    name = solver.StatusName(st)
    good = st == cp_model.INFEASIBLE
    ok = ok and good
    control = dict(status=name, time=dt, wall_time=solver.WallTime(), branches=int(solver.NumBranches()),
                   conflicts=int(solver.NumConflicts()), deterministic_time=(solver.deterministic_time() if callable(solver.deterministic_time) else solver.deterministic_time),
                   constraints=len(model.Proto().constraints), variables=len(model.Proto().variables), good=bool(good))
    log(f'control P={P} cuts={N.CUTS_NAME} workers=2 seed=1 status={name} time={dt:.3f}s '
        f'branches={solver.NumBranches()} conflicts={solver.NumConflicts()} constraints={len(model.Proto().constraints)} good={good}')
    return ok, dict(fixed_known=fixed, control_known_infeasible=control)


def check_fingerprints():
    log('=== D. prior closed fixed-MM cases under full1140 model ===')
    trials = [(3, 0, 5419, 131), (15, 1, 7525, 182), (3, 18, 13342, 709)]
    ok = True
    res = {}
    for idx, mm, pb, pc in trials:
        P = B.TARGETS[idx]
        model, x, info = N.build(P, fix_mm=mm, cuts=N.CUTS_NAME, identities='all1140')
        solver = B.make_solver(300.0, 1, 1, 1, True)
        t0 = time.time()
        st = solver.Solve(model)
        dt = time.time() - t0
        name = solver.StatusName(st)
        good = st == cp_model.INFEASIBLE
        ok = ok and good
        res[f'idx{idx}_MM{mm}'] = dict(status=name, time=dt, solve_dt=solver.WallTime(),
                                        branches=int(solver.NumBranches()), conflicts=int(solver.NumConflicts()),
                                        deterministic_time=(solver.deterministic_time() if callable(solver.deterministic_time) else solver.deterministic_time),
                                        constraints=len(model.Proto().constraints), prior_enh2=f'{pb}/{pc}', good=bool(good))
        log(f'prior_closed_fixedMM idx={idx} MM={mm} cuts={N.CUTS_NAME} status={name} time={dt:.3f}s '
            f'branches={solver.NumBranches()} conflicts={solver.NumConflicts()} deterministic_time={(solver.deterministic_time() if callable(solver.deterministic_time) else solver.deterministic_time):.3f} '
            f'prior_enh2={pb}/{pc} constraints={len(model.Proto().constraints)} good={good}')
    return ok, res


if __name__ == '__main__':
    open(OUT, 'w').close()
    t0 = time.time()
    masks = scan_masks()
    okA, dA = check_census(masks)
    okP, dP = check_proto()
    okBC, dBC = check_fixed_and_control(masks)
    okD, dD = check_fingerprints()
    good = okA and okP and okBC and okD
    log(f'checks: census={okA} proto={okP} fixed5_control={okBC} prior_closed_fixedMM={okD}')
    log(f'OVERALL={"PASS" if good else "FAIL"} elapsed={time.time()-t0:.1f}s')
    out = dict(generated=time.strftime('%Y-%m-%dT%H:%M:%S%z'), snapshot_sha256=N.SNAP_SHA256,
               overall='PASS' if good else 'FAIL', elapsed_s=round(time.time() - t0, 2),
               census=dA, proto=dP, fixed_control=dBC, prior_closed=dD)
    with open(os.path.join(HERE, 'verify_full1140.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    sys.exit(0 if good else 1)
