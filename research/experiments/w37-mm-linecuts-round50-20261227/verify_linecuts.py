"""Round50 validation of enh2+r47new+r48deep6+linecuts36.

 A. All 37,296 tracked census masks checked in numpy: 96 selected, full 400-point
   loads ==2 including anchors, exact point equations, every enh2 cut, every
   r47new cut, all six r48deep6 refined sub-block equalities, and all 36 new
   line-level equalities (same weight vectors as the CP-SAT constraints in
   linecuts_model.py). Zero failures required.
 A2. Proto audit: each of the 36 equalities is present in the actual CP-SAT
   model as a linear equality sum w_l x_l = 8 over the intended 29 variables.
 B. Five known fixed full models (all 372 booleans fixed) -> OPTIMAL.
 C. Control P=(0,1,2,3,4): enh2, enh2+r47new, enh2+r47new+r48deep6 and the
   integrated +linecuts36 model -> INFEASIBLE.
 D. Prior closed fixed-MM cases under the integrated +linecuts36 model (must
   remain INFEASIBLE).
"""
import os, sys, json, time, collections
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import numpy as np
import base_model as B
import linecuts_model as N
from ortools.sat.python import cp_model

R41 = os.path.join(B.ROOT, 'research/experiments/w37-known-anchor-census-round41-20261227')
ANCHORS = [0, 7, 329, 16]
OUT = os.path.join(HERE, 'verify_linecuts.out')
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
            lab, hx = ln.rstrip('\n').split('\t'); masks.append(int(hx, 16))
    return masks


def check_identities(masks):
    t0 = time.time()
    n = len(masks)
    X = np.zeros((n, 372), dtype=np.int8)
    for j in range(372):
        bit = 1 << B.cand[j]
        X[:, j] = np.fromiter(((m & bit) != 0 for m in masks), dtype=np.int8, count=n)
    fails = collections.Counter()

    def chk(name, cond):
        bad = int(np.count_nonzero(~cond))
        if bad:
            fails[name] += bad

    if n != 37296: fails['n_masks'] += 1
    if int(X.sum(axis=1).min()) != 96 or int(X.sum(axis=1).max()) != 96:
        fails['sel96'] += int(np.count_nonzero(X.sum(axis=1) != 96))
    # loads matrices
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
    chk('full_loads2', np.all(loads_full == 2, axis=1))
    for p in B.D1 + B.D2:
        chk('point_eq', loads_res[:, p] == B.dem[p])
    # aggregates
    svars = sorted(B.svars)
    def cols_sum(idxs):
        return X[:, idxs].astype(np.int32).sum(axis=1)
    S = np.zeros((n, 12), dtype=np.int32)
    for q in range(12):
        S[:, q] = cols_sum([j for j in svars if B.sing_meta[j][2] == q])
    Ekeys = sorted(B.E_var)
    Ev = np.zeros((n, 18), dtype=np.int32)
    for k, pr in enumerate(Ekeys):
        Ev[:, k] = cols_sum(B.E_var[pr])
    MMkeys = sorted(B.MM_var)
    MMv = np.zeros((n, 36), dtype=np.int32)
    for k, ab in enumerate(MMkeys):
        MMv[:, k] = X[:, B.MM_var[ab]].astype(np.int32)
    Z = cols_sum(B.ZVars)
    MMs = MMv.sum(axis=1)
    colA6 = [k for k, pr in enumerate(Ekeys) if pr[0] < 6]
    colB6 = [k for k, pr in enumerate(Ekeys) if pr[0] >= 6]
    EA = Ev[:, colA6].sum(axis=1); EB = Ev[:, colB6].sum(axis=1)
    O6set = set(B.O6)
    E0cols = [k for k, pr in enumerate(Ekeys) if pr in O6set]
    Eo = Ev[:, [k for k, pr in enumerate(Ekeys) if pr not in O6set]].sum(axis=1)
    E0 = Ev[:, E0cols].sum(axis=1)
    O6A, O6B = set(N.O6A), set(N.O6B)
    EoAc, EoBc = set(N.EoA_pairs), set(N.EoB_pairs)
    e0A = Ev[:, [k for k, pr in enumerate(Ekeys) if pr in O6A]].sum(axis=1)
    e0B = Ev[:, [k for k, pr in enumerate(Ekeys) if pr in O6B]].sum(axis=1)
    EoA = Ev[:, [k for k, pr in enumerate(Ekeys) if pr in EoAc]].sum(axis=1)
    EoB = Ev[:, [k for k, pr in enumerate(Ekeys) if pr in EoBc]].sum(axis=1)
    zA = cols_sum(N.Z_SA); zB = cols_sum(N.Z_SB)
    Pmat = X[:, [B.pvar[q] for q in range(12)]].astype(np.int32)
    k = Pmat.sum(axis=1)
    kA = Pmat[:, :6].sum(axis=1); kB = Pmat[:, 6:].sum(axis=1)
    pvar_col = {q: B.pvar[q] for q in range(12)}
    MA = [tuple(x) for x in B.MA]; MB = [tuple(x) for x in B.MB]
    mmidx = {ab: kk for kk, ab in enumerate(MMkeys)}
    # per-q pair equation (1)
    for q in range(12):
        XA, YA, XB, YB, A, C = B.XA, B.YA, B.XB, B.YB, B.A, B.B
        others = (YA if q in XA else XA) if q in A else (YB if q in XB else XB)
        Nt = np.zeros(n, dtype=np.int32)
        for r in sorted(others):
            Nt += Ev[:, Ekeys.index(tuple(sorted((q, r))))]
        if q in A:
            Mp = [tuple(sorted((q, r))) for r in sorted(XA if q in XA else YA) if r != q]
            for a in Mp:
                for b in MB:
                    Nt += MMv[:, mmidx[(a, b)]]
        else:
            Mp = [tuple(sorted((q, r))) for r in sorted(XB if q in XB else YB) if r != q]
            for b in Mp:
                for a in MA:
                    Nt += MMv[:, mmidx[(a, b)]]
        chk(f'perq_{q}', 6 * Pmat[:, q] + S[:, q] + Nt == 12)
    chk('EA_MM', EA + MMs == 30 - 3 * kA + kB)
    chk('EB_MM', EB + MMs == 30 - 3 * kB + kA)
    chk('Zsum', Z + EA + EB + MMs == 72 + k)
    chk('parity_EA', EA % 2 == 0); chk('parity_EB', EB % 2 == 0)
    chk('parity_Z', Z % 2 == 0); chk('parity_MM', (MMs - k) % 2 == 0)
    # colour equations (4)
    for blk, Xc, Yc in [('A', B.XA, B.YA), ('B', B.XB, B.YB)]:
        SX = S[:, sorted(Xc)].sum(axis=1); SY = S[:, sorted(Yc)].sum(axis=1)
        if blk == 'A':
            XX = sum(MMv[:, mmidx[(a, b)]] for a in MA if a[0] in Xc for b in MB)
            YY = sum(MMv[:, mmidx[(a, b)]] for a in MA if a[0] in Yc for b in MB)
        else:
            XX = sum(MMv[:, mmidx[(a, b)]] for b in MB if b[0] in Xc for a in MA)
            YY = sum(MMv[:, mmidx[(a, b)]] for b in MB if b[0] in Yc for a in MA)
        Esc = Ev[:, [kk for kk, pr in enumerate(Ekeys) if pr[0] in (Xc | Yc)]].sum(axis=1)
        xa = Pmat[:, sorted(Xc)].sum(axis=1); ya = Pmat[:, sorted(Yc)].sum(axis=1)
        chk('colourX' + blk, SX + Esc + 2 * XX == 36 - 6 * xa)
        chk('colourY' + blk, SY + Esc + 2 * YY == 36 - 6 * ya)
    # round45 / enh2
    chk('E0', E0 == 12)
    chk('Z-MM', Z - MMs == 12 + 3 * k)
    chk('Eo+2Z', Eo + 2 * Z == 72 + 4 * k)
    chk('e0AB', e0A + e0B == 12)
    by_ot = {key: js for key, js in B.OT.items()}
    sval = {}
    for key, js in by_ot.items():
        sv = X[:, js].astype(np.int32).sum(axis=1); sval[key] = sv
        chk('s_range', (sv >= 0) & (sv <= 2))
    for q in range(12):
        own = 2 * Pmat[:, q] + sum(sval[(q, r)] for r in sorted(B.B if q in B.A else B.A))
        chk('owner_sum', own == 2)
    for r in range(12):
        tot = sum(sval[(q, r)] for q in sorted(B.A if r in B.B else B.B))
        chk('S_owner_target', S[:, r] == tot)
    chk('total_sing', cols_sum(svars) == 24 - 2 * k)
    # r47new
    chk('E0A_even', e0A % 2 == 0); chk('E0B_even', e0B % 2 == 0)
    chk('EoA_even', EoA % 2 == 0); chk('EoB_even', EoB % 2 == 0)
    chk('new_e0AB', e0A + e0B == 12)
    chk('EoA+E0A=EA', EoA + e0A == EA)
    chk('EoB+E0B=EB', EoB + e0B == EB)
    chk('EoA+EoB=Eo', EoA + EoB == Eo)
    chk('N1_SA8', 2 * e0A + EoB + 2 * zA == 48 + 2 * k)
    chk('N2_SB8', 2 * e0B + EoA + 2 * zB == 48 + 2 * k)
    chk('zA+zB=Z', zA + zB == Z)
    chk('new_domain', ((EoA >= 0) & (EoA <= 36) & (EoB >= 0) & (EoB <= 36) &
                       (e0A >= 0) & (e0A <= 12) & (e0B >= 0) & (e0B <= 12) &
                       (zA >= 0) & (zA <= 36) & (zB >= 0) & (zB <= 36) &
                       (e0A % 2 == 0) & (e0B % 2 == 0)))
    # r48deep6: six refined degree-8 sub-block equalities, exact same line sets
    # and coefficients as refined_model.build adds to CP-SAT.
    nref = 0
    sumA = np.zeros(n, dtype=np.int32); sumB = np.zeros(n, dtype=np.int32)
    for cut in N.REFINED_CUTS:
        pr, others, eo, Hh, Zz = N.refined_terms(cut)
        lhs = (4 * Ev[:, Ekeys.index(pr)] + 2 * cols_sum(eo) +
               2 * cols_sum(Hh) + 2 * cols_sum(Zz))
        rhs = 40 + 2 * Pmat[:, others].sum(axis=1)
        chk('refined_%s_%s' % (cut['block'], pr), lhs == rhs)
        if cut['block'] == 'A': sumA += lhs
        else: sumB += lhs
        nref += 1
        log('refined_cut %s pr=%s rhs_values=%s lhs_min=%d lhs_max=%d' %
            (cut['block'], pr, sorted(set(int(v) for v in rhs)), int(lhs.min()), int(lhs.max())))
    if nref != 6:
        fails['refined_count'] += 1
    # round50: 36 line-level equalities sum_l w_l x_l = 8, w_l = |h2[l] cap pts|.
    nl = 0
    for cut in N.CUTS:
        lhs = np.zeros(n, dtype=np.int32)
        for j, wt in cut['w']:
            lhs += wt * X[:, j].astype(np.int32)
        chk('linecut_%02d_%s_%s_E%d' % (cut['index'], cut['side'], cut['pr'], cut['Eline']),
            lhs == cut['rhs'])
        # independently: sum of the four exact residual demand-2 point equations
        psum = np.zeros(n, dtype=np.int32)
        for p in cut['pts']:
            psum += loads_res[:, p]
        chk('linecut_%02d_pointsum' % cut['index'], psum == cut['rhs'])
        nl += 1
    if nl != 36:
        fails['linecut_count'] += 1
    vals, cnts = np.unique(lhs, return_counts=True)
    log('linecut_census_lhs last=%s' % str({int(v): int(c) for v, c in zip(vals, cnts)}))
    linecut_evals = nl * n
    log('linecut_evaluations_total=%d linecut_names=36' % linecut_evals)
    # Consistency: summing the three A cuts gives 120+4*kA, the three B cuts
    # 120+4*kB (each Z_SA/Z_SB line occurs with weight2 in exactly two of the
    # three cuts, and the union of H across a block is its 72 opposite-owned
    # singletons); equivalently twice N1/N2 after reintroducing the owner terms.
    chk('refined_sum_A_eq_120_plus_4kA', sumA == 120 + 4 * kA)
    chk('refined_sum_B_eq_120_plus_4kB', sumB == 120 + 4 * kB)
    chk('refined_sum_A_eq_twiceN1_form',
        sumA == 4 * e0A + 2 * EoB + 4 * zA + 24 - 4 * kB)
    chk('refined_sum_B_eq_twiceN2_form',
        sumB == 4 * e0B + 2 * EoA + 4 * zB + 24 - 4 * kA)
    # distributions of new quantities
    for nm, arr in [('E0A', e0A), ('E0B', e0B), ('EoA', EoA), ('EoB', EoB), ('zA', zA), ('zB', zB)]:
        vals, cnts = np.unique(arr, return_counts=True)
        log(f'dist {nm} ' + str({int(v): int(c) for v, c in zip(vals, cnts)}))
    log(f'census masks={n} elapsed={time.time()-t0:.2f}s')
    log(f'refined_evaluations_total={nref * n} refined_cut_names=6')
    log(f'linecut_evaluations=%d linecut_failures={sum(v for k,v in fails.items() if k.startswith("linecut"))}' % linecut_evals)
    log(f'identity_failures_total={sum(fails.values())} identity_failures={dict(fails)}')
    return n == 37296 and not fails


def check_proto():
    """Audit that each of the 36 equalities is literally in the built CP-SAT proto."""
    ok = True
    for idx, mm in [(3, 6), (3, 8), (3, 10), (3, 12), (3, 14), (15, 7)]:
        P = B.TARGETS[idx]
        model, x, info = N.build(P, fix_mm=mm)
        idx_of = {j: x[j].Index() for j in range(372)}
        found = []
        for con in model.Proto().constraints:
            if not con.has_linear():
                continue
            lin = con.linear
            if len(lin.domain) != 2 or lin.domain[0] != 8 or lin.domain[1] != 8:
                continue
            if len(lin.vars) != 29:
                continue
            mp = dict(zip(lin.vars, lin.coeffs))
            if all(v == 1 for v in lin.coeffs) and len(mp) == 29:
                continue
            found.append(mp)
        matched = 0
        for cut in N.CUTS:
            want = {idx_of[j]: wt for j, wt in cut['w']}
            inside = [mp for mp in found if mp == want]
            if len(inside) != 1:
                ok = False
                log('PROTO_MISSING_OR_DUP cut=%d matches=%d' % (cut['index'], len(inside)))
            else:
                matched += 1
        ncon = len(model.Proto().constraints)
        nvar = len(model.Proto().variables)
        log('proto idx=%d MM=%d constraints=%d vars=%d linecut_constraints_matched=%d/36 ncut=%d ncut_line=%d' %
            (idx, mm, ncon, nvar, matched, info['ncut'], info['ncut_line']))
        ok = ok and matched == 36 and ncon == 654 and nvar == 525 and info['ncut'] == 6 and info['ncut_line'] == 36
    return ok


def check_fixed_and_control(masks):
    want = [(0, 1), (1, 2), (0, 6), (1, 2, 6), (0, 1, 7, 8)]
    found = {}
    for m in masks:
        P = tuple(q for q in range(12) if (m >> B.cand[B.pvar[q]]) & 1)
        if P in want and P not in found:
            found[P] = m
        if len(found) == len(want):
            break
    ok = True
    ALL = N.CUTS_NAME
    for P in want:
        m = found[P]
        model, x, info = N.build(P, cuts=ALL)
        for j in range(372):
            model.Add(x[j] == (1 if (m >> B.cand[j]) & 1 else 0))
        solver = B.make_solver(60.0, 1, 1, 1, True)
        st = solver.Solve(model)
        log(f'fixed known P={P} cuts={ALL} status={solver.StatusName(st)} {solver.WallTime():.2f}s branches={solver.NumBranches()} conflicts={solver.NumConflicts()} ncut={info["ncut"]} ncut_line={info["ncut_line"]}')
        ok = ok and st == cp_model.OPTIMAL
    for P in want:
        m = found[P]
        model, x, info = B.build(P, cuts='enh2')
        for j in range(372):
            model.Add(x[j] == (1 if (m >> B.cand[j]) & 1 else 0))
        solver = B.make_solver(20.0, 1, 1, 1, True)
        st = solver.Solve(model)
        log(f'fixed known P={P} cuts=enh2 status={solver.StatusName(st)} {solver.WallTime():.2f}s')
        ok = ok and st == cp_model.OPTIMAL
    P = [0, 1, 2, 3, 4]
    for cuts in ['enh2', 'enh2+r47new', 'enh2+r47new+r48deep6', ALL]:
        model, x, info = N.build(P, cuts=cuts)
        solver = B.make_solver(120.0 if cuts == ALL else 60.0, 2, 1, 1, True)
        t0 = time.time(); st = solver.Solve(model); dt = time.time() - t0
        log(f'control P={P} cuts={cuts} workers=2 seed=1 status={solver.StatusName(st)} time={dt:.3f}s branches={solver.NumBranches()} conflicts={solver.NumConflicts()} ncur=%d ncut_line=%d' % (len(model.Proto().constraints), info.get('ncut_line', 0)))
        ok = ok and st == cp_model.INFEASIBLE
    return ok


def check_fingerprints():
    """Prior closed fixed-MM cases must remain INFEASIBLE under the integrated model."""
    trials = [(3, 0, 5419, 131), (15, 1, 7525, 182), (3, 18, 13342, 709)]
    ok = True
    for idx, mm, pb, pc in trials:
        P = B.TARGETS[idx]
        cuts = N.CUTS_NAME
        model, x, info = N.build(P, fix_mm=mm, cuts=cuts)
        solver = B.make_solver(300.0, 1, 1, 1, True)
        t0 = time.time(); st = solver.Solve(model); dt = time.time() - t0
        log(f'prior_closed_fixedMM idx={idx} MM={mm} cuts={cuts} status={solver.StatusName(st)} time={dt:.3f}s branches={solver.NumBranches()} conflicts={solver.NumConflicts()} prior_enh2={pb}/{pc} ncur=%d ncut_line=%d' % (len(model.Proto().constraints), info.get('ncut_line', 0)))
        ok = ok and st == cp_model.INFEASIBLE
    return ok


if __name__ == '__main__':
    open(OUT, 'w').close()
    t0 = time.time()
    masks = scan_masks()
    ok1 = check_identities(masks)
    okp = check_proto()
    ok2 = check_fixed_and_control(masks)
    ok3 = check_fingerprints()
    good = ok1 and okp and ok2 and ok3
    log(f'checks: census={ok1} proto={okp} fixed5_control={ok2} prior_closed_fixedMM={ok3}')
    log(f'OVERALL={"PASS" if good else "FAIL"} elapsed={time.time()-t0:.1f}s')
    sys.exit(0 if good else 1)
