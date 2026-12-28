"""Single fixed-MM CP-SAT run with round51 actual model:
enh2+r47new+r48deep6 + all 1140 line-local identities (incl. MM_MMp_4 x36).

Usage: run_case_full.py idx mm tlim seed tag [workers=1] [mode=all1140] [lin=1]
Writes results/<tag>.json atomically and prints a single JSON line.
FEASIBLE/OPTIMAL target output is re-verified for 100 distinct lines, full
400-point loads ==2 including anchors, known-census membership, refined6 and
ALL 1140 identity equalities at solution values.
"""
import os
import sys
import json
import time

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import full1140_model as N
import base_model as B
from ortools.sat.python import cp_model

RES = os.path.join(HERE, 'results')
os.makedirs(RES, exist_ok=True)
ROOT_CUTS = N.ROOT_CUTS
CUTS_NAME = N.CUTS_NAME
ANCHORS = [0, 7, 329, 16]
R41 = os.path.join(B.ROOT, 'research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv')
_known = None


def known_masks():
    global _known
    if _known is None:
        ks = set()
        with open(R41, encoding='utf-8') as f:
            for ln in f:
                if ln.startswith('#') or not ln.strip():
                    continue
                _, hx = ln.rstrip('\n').split('\t')
                ks.add(int(hx, 16))
        _known = ks
    return _known


def write_json(path, obj):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
    try:
        os.replace(tmp, path)
    except Exception:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(obj, f, indent=1, ensure_ascii=False)
        try:
            os.remove(tmp)
        except Exception:
            pass


def main():
    idx = int(sys.argv[1]); mm = int(sys.argv[2]); tlim = float(sys.argv[3]); seed = int(sys.argv[4]); tag = sys.argv[5]
    workers = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    mode = sys.argv[7] if len(sys.argv) > 7 else 'all1140'
    lin = int(sys.argv[8]) if len(sys.argv) > 8 else 1
    P = N.TARGETS[idx]
    t0 = time.time()
    model, x, info = N.build(P, fix_mm=mm, cuts=CUTS_NAME, identities=mode)
    build_dt = time.time() - t0
    solver = N.make_solver(tlim, workers=workers, seed=seed, lin=lin, presolve=True)
    tb = time.time()
    st = solver.Solve(model)
    solve_dt = time.time() - tb
    total_dt = time.time() - t0
    name = solver.StatusName(st)
    det = getattr(solver, 'deterministic_time', None)
    if callable(det):
        try:
            det = det()
        except Exception:
            det = None
    ncon = len(model.Proto().constraints)
    nvar = len(model.Proto().variables)
    out = dict(idx=idx, P=list(P), fix_mm=mm, cuts=CUTS_NAME, identities_mode=mode,
               ncut=info.get('ncut', 0), ncut_line=info.get('ncut_line', 0),
               mm_direct=len(info.get('mm_direct_specs', [])),
               nconstraints=ncon, nvars=nvar,
               tlim=tlim, seed=seed, workers=workers, lin=lin, presolve=True,
               build_dt=round(build_dt, 3), solve_dt=round(solve_dt, 3), dt=round(total_dt, 3),
               wall_time=float(solver.WallTime()),
               branches=int(solver.NumBranches()), conflicts=int(solver.NumConflicts()),
               deterministic_time=det, tag=tag)
    out['status'] = name
    mask = None
    if st in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        sel = [j for j in range(372) if solver.Value(x[j])]
        loads_res = [0] * 400
        for j in sel:
            for p in B.lines[B.cand[j]]:
                loads_res[p] += 1
        loads_full = loads_res[:]
        for li in ANCHORS:
            for p in B.lines[li]:
                loads_full[p] += 1
        sel_cand = [B.cand[j] for j in sel]
        mask = 0
        for li in sel_cand:
            mask |= 1 << li
        resid_ok = all(loads_res[p] == B.dem[p] for p in range(400))
        full_ok = all(loads_full[p] == 2 for p in range(400))
        known = mask in known_masks()
        ref_ok = []
        for sp in info.get('refined_specs', []):
            pr = tuple(sp['pr'])
            e_pr = int(solver.Value(info['E'][pr]))
            lhs = (4 * e_pr + 2 * sum(1 for j in sp['eo'] if solver.Value(x[j])) +
                   2 * sum(1 for j in sp['H'] if solver.Value(x[j])) +
                   2 * sum(1 for j in sp['Z'] if solver.Value(x[j])))
            ref_ok.append(lhs == sp['rhs'])
        id_res = []
        for sp in info.get('identity_specs', []):
            lhs = sum(wt * int(solver.Value(x[j])) for j, wt in sp['w'])
            id_res.append(int(lhs - sp['rhs']))
        tracked_res = []
        for sp in info.get('tracked_linecut_identity_specs', []):
            lhs = sum(wt * int(solver.Value(x[j])) for j, wt in sp['w'])
            tracked_res.append(int(lhs - sp['rhs']))
        vals = {}
        for k in ('e0A', 'e0B', 'EoA', 'EoB', 'eoA2', 'eoB2', 'zA', 'zB', 'Z', 'EA', 'EB', 'MMs', 'Eo'):
            try:
                vals[k] = int(solver.Value(info[k]))
            except Exception:
                pass
        out['model'] = dict(selected=len(sel), selected_distinct=len(set(sel_cand)),
                            sel=sel, mask_hex=format(mask, 'x'),
                            residual_loads_ok=resid_ok, full_loads_ok=full_ok,
                            full_loads_hist={str(v): loads_full.count(v) for v in set(loads_full)},
                            known=known, values=vals, refined_equalities_ok=ref_ok,
                            identity_count=len(id_res),
                            identity_residual_min=min(id_res) if id_res else None,
                            identity_residual_max=max(id_res) if id_res else None,
                            identity_equalities_ok=all(v == 0 for v in id_res),
                            tracked36_count=len(tracked_res),
                            tracked36_equalities_ok=all(v == 0 for v in tracked_res),
                            check='full 400-point loads including anchor lines %s all ==2: %s; 100 distinct lines: %s' %
                                  (ANCHORS, full_ok, len(sel) == 100 and len(set(sel_cand)) == 100))
        if resid_ok and full_ok and len(sel) == 100 and len(set(sel_cand)) == 100 and all(ref_ok) \
                and all(v == 0 for v in id_res):
            out['model']['certified_load2'] = True
        else:
            out['model']['certified_load2'] = False
        with open(os.path.join(HERE, 'FEASIBLE_OR_OPTIMAL_' + tag + '.json'), 'w', encoding='utf-8') as f:
            json.dump(out, f, indent=1, ensure_ascii=False)
    if st == cp_model.FEASIBLE:
        print('*** FEASIBLE_MODEL ' + tag + ' mask=' + format(mask, 'x') + ' certified=' + str(out.get('model', {}).get('certified_load2')), flush=True)
    elif st == cp_model.OPTIMAL:
        print('*** OPTIMAL_MODEL ' + tag + ' mask=' + format(mask, 'x') + ' certified=' + str(out.get('model', {}).get('certified_load2')), flush=True)
    elif st == cp_model.INFEASIBLE:
        print('*** CLOSED_INFEASIBLE ' + tag, flush=True)
    write_json(os.path.join(RES, tag + '.json'), out)
    print(json.dumps(out, ensure_ascii=False), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
