"""Vectorized round48 validation of enh2+r47new (fast replacement for verify_new.py).

A. All 37,296 tracked census masks checked in numpy: 96 selected, full 400-point
   loads ==2 including anchors, exact point equations, every enh2 cut and every
   r47new cut.  Zero failures required.
B. Five known fixed full models (all 372 booleans fixed) -> OPTIMAL.
C. Control P=(0,1,2,3,4): enh2 and enh2+r47new -> INFEASIBLE (enh2 fingerprint
   588 br / 0 cf expected).
D. Fingerprints on enh2-closed fixed-MM cases, enh2 (base copy) vs enh2+r47new.
"""
import os, sys, json, time, collections
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import numpy as np
import base_model as B
import newcuts_model as N
from ortools.sat.python import cp_model

R41 = os.path.join(B.ROOT, 'research/experiments/w37-known-anchor-census-round41-20261227')
ANCHORS = [0, 7, 329, 16]
OUT = os.path.join(HERE, 'verify_fast_new.out')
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
    # distributions of new quantities
    for nm, arr in [('E0A', e0A), ('E0B', e0B), ('EoA', EoA), ('EoB', EoB), ('zA', zA), ('zB', zB)]:
        vals, cnts = np.unique(arr, return_counts=True)
        log(f'dist {nm} ' + str({int(v): int(c) for v, c in zip(vals, cnts)}))
    log(f'census masks={n} elapsed={time.time()-t0:.2f}s')
    log(f'identity_failures_total={sum(fails.values())} identity_failures={dict(fails)}')
    return n == 37296 and not fails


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
    for P in want:
        m = found[P]
        model, x, info = N.build(P, cuts='enh2+r47new')
        for j in range(372):
            model.Add(x[j] == (1 if (m >> B.cand[j]) & 1 else 0))
        solver = B.make_solver(20.0, 1, 1, 1, True)
        st = solver.Solve(model)
        log(f'fixed known P={P} cuts=enh2+r47new status={solver.StatusName(st)} {solver.WallTime():.2f}s branches={solver.NumBranches()} conflicts={solver.NumConflicts()}')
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
    for cuts in ['enh2', 'enh2+r47new']:
        model, x, info = N.build(P, cuts=cuts)
        solver = B.make_solver(60.0, 2, 1, 1, True)
        t0 = time.time(); st = solver.Solve(model); dt = time.time() - t0
        log(f'control P={P} cuts={cuts} workers=2 seed=1 status={solver.StatusName(st)} time={dt:.3f}s branches={solver.NumBranches()} conflicts={solver.NumConflicts()}')
        ok = ok and st == cp_model.INFEASIBLE
    return ok


def check_fingerprints():
    trials = [(3, 0, 5419, 131), (15, 1, 7525, 182), (3, 18, 13342, 709)]
    for idx, mm, pb, pc in trials:
        P = B.TARGETS[idx]
        for cuts in ['enh2', 'enh2+r47new']:
            model, x, info = N.build(P, fix_mm=mm, cuts=cuts)
            solver = B.make_solver(180.0, 1, 1, 1, True)
            t0 = time.time(); st = solver.Solve(model); dt = time.time() - t0
            log(f'fingerprint idx={idx} MM={mm} cuts={cuts} status={solver.StatusName(st)} time={dt:.3f}s branches={solver.NumBranches()} conflicts={solver.NumConflicts()} prior_enh2={pb}/{pc}')


if __name__ == '__main__':
    open(OUT, 'w').close()
    t0 = time.time()
    masks = scan_masks()
    ok1 = check_identities(masks)
    ok2 = check_fixed_and_control(masks)
    check_fingerprints()
    log(f'OVERALL={"PASS" if ok1 and ok2 else "FAIL"} elapsed={time.time()-t0:.1f}s')
    sys.exit(0 if ok1 and ok2 else 1)
