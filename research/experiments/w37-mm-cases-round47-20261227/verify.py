"""Soundness verification of reconstructed round47 model.

1. Exhaustively check every added aggregate/cut identity on all 37,296 tracked
   known census masks (round41 generated_raw_masks.tsv): full loads=2, 96
   residual candidates, all per-q/global/colour/owner-target equations and
   parity/E0/balance identities from round44/45/46.
2. Fixed-model acceptance: fix all 372 booleans to a known mask for each of
   P=(0,1),(1,2),(0,6),(1,2,6),(0,1,7,8) -> expect OPTIMAL.
3. Known-infeasible control P=(0,1,2,3,4) -> expect INFEASIBLE (~0.59s in r46).
"""
import os, sys, json, time, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model as M
from ortools.sat.python import cp_model

R41 = os.path.join(M.ROOT, 'research/experiments/w37-known-anchor-census-round41-20261227')
ANCHORS = [0, 7, 329, 16]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify.out')
lines_out = []


def log(s):
    print(s, flush=True)
    lines_out.append(s)


def check_identities():
    pairs = M.pairs
    svars = sorted(M.svars); nvars = sorted(M.nvars)
    by_target = {q: [j for j in svars if M.sing_meta[j][2] == q] for q in range(12)}
    by_ot = {k: v for k, v in M.OT.items()}
    E = M.E_var; MM = M.MM_var; ZV = M.ZVars
    A, B = M.A, M.B
    errs = collections.Counter()
    n = 0; pk_hist = collections.Counter(); sel_hist = collections.Counter()
    t0 = time.time()
    with open(os.path.join(R41, 'generated_raw_masks.tsv'), encoding='utf-8') as f:
        for ln in f:
            if ln.startswith('#') or not ln.strip():
                continue
            lab, hx = ln.rstrip('\n').split('\t'); m = int(hx, 16); n += 1
            x = [1 if (m >> M.cand[j]) & 1 else 0 for j in range(372)]
            sel = [j for j in range(372) if x[j]]
            sel_hist[len(sel)] += 1
            if len(sel) != 96:
                errs['sel96'] += 1
            # full loads
            loads = [0] * 400
            for j in sel:
                for p in M.lines[M.cand[j]]:
                    loads[p] += 1
            for li in ANCHORS:
                for p in M.lines[li]:
                    loads[p] += 1
            if any(v != 2 for v in loads):
                errs['full_loads2'] += 1
            # exact point equations residual
            for p in M.D1 + M.D2:
                s = sum(x[j] for j in range(372) if p in M.h2[j] or p in M.h1[j])
                if s != M.dem[p]:
                    errs['point_eq'] += 1
            P = {q for q in range(12) if x[M.pvar[q]]}
            k = len(P); kA = len(P & A); kB = len(P & B); pk_hist[(kA, kB)] += 1
            S = {q: sum(x[j] for j in by_target[q]) for q in range(12)}
            Ev = {pr: sum(x[j] for j in js) for pr, js in E.items()}
            MMv = {ab: x[j] for ab, j in MM.items()}
            Z = sum(x[j] for j in ZV)
            MMs = sum(MMv.values())
            EA = sum(v for pr, v in Ev.items() if pr[0] < 6)
            EB = sum(v for pr, v in Ev.items() if pr[0] >= 6)
            E0 = sum(Ev[pr] for pr in M.O6)
            Eo = sum(Ev[pr] for pr in M.Ecross - M.O6)
            # per-q pair equation (1)
            for q in range(12):
                others = (M.YA if q in M.XA else M.XA) if q in A else (M.YB if q in M.XB else M.XB)
                N = sum(Ev[tuple(sorted((q, r)))] for r in others)
                if q in A:
                    Mp = [tuple(sorted((q, r))) for r in (M.XA if q in M.XA else M.YA) if r != q]
                    N += sum(MMv[(a, b)] for a in Mp for b in M.MB)
                else:
                    Mp = [tuple(sorted((q, r))) for r in (M.XB if q in M.XB else M.YB) if r != q]
                    N += sum(MMv[(a, b)] for b in Mp for a in M.MA)
                if 6 * x[M.pvar[q]] + S[q] + N != 12:
                    errs['perq'] += 1
            # global (2)(3)
            if EA + MMs != 30 - 3 * kA + kB: errs['EA_MM'] += 1
            if EB + MMs != 30 - 3 * kB + kA: errs['EB_MM'] += 1
            if Z + EA + EB + MMs != 72 + k: errs['Zsum'] += 1
            # parity
            if EA % 2 or EB % 2 or Z % 2 or (MMs - k) % 2: errs['parity'] += 1
            # colour equations (4)
            for blk, X, Y in [('A', M.XA, M.YA), ('B', M.XB, M.YB)]:
                SX = sum(S[q] for q in X); SY = sum(S[q] for q in Y)
                if blk == 'A':
                    MMXX = sum(MMv[(a, b)] for a in M.MA if a[0] in X for b in M.MB)
                    MMYY = sum(MMv[(a, b)] for a in M.MA if a[0] in Y for b in M.MB)
                else:
                    MMXX = sum(MMv[(a, b)] for b in M.MB if b[0] in X for a in M.MA)
                    MMYY = sum(MMv[(a, b)] for b in M.MB if b[0] in Y for a in M.MA)
                Esc = sum(v for pr, v in Ev.items() if pr[0] in (X | Y))
                if SX + Esc + 2 * MMXX != 36 - 6 * len(P & X): errs['colourX' + blk] += 1
                if SY + Esc + 2 * MMYY != 36 - 6 * len(P & Y): errs['colourY' + blk] += 1
            # round45 E0=12, explicit balances
            if E0 != 12: errs['E0'] += 1
            if Z - MMs != 12 + 3 * k: errs['Z-MM'] += 1
            if Eo + 2 * Z != 72 + 4 * k: errs['Eo+2Z'] += 1
            e0A = sum(Ev[pr] for pr in M.O6 if pr[0] < 6); e0B = sum(Ev[pr] for pr in M.O6 if pr[0] >= 6)
            if e0A + e0B != 12: errs['e0AB'] += 1
            # enh2 owner-target aggregates and sums of D1 equations
            for key, js in by_ot.items():
                sv = sum(x[j] for j in js)
                own, t = key
                if sv < 0 or sv > 2: errs['s_range'] += 1
            for q in range(12):
                if 2 * x[M.pvar[q]] + sum(sum(x[j] for j in by_ot[(q, r)]) for r in sorted(M.B if q in A else M.A)) != 2:
                    errs['owner_sum'] += 1
            for r in range(12):
                if S[r] != sum(sum(x[j] for j in by_ot[(q, r)]) for q in sorted(M.A if r in M.B else M.B)):
                    errs['S_owner_target'] += 1
            # extra implied total singleton count
            if sum(x[j] for j in svars) != 24 - 2 * k: errs['total_sing'] += 1
    dt = time.time() - t0
    log(f'census masks={n} elapsed={dt:.2f}s selected_var_hist={dict(sel_hist)} P(kA,kB)_hist={dict(pk_hist)}')
    log(f'identity_failures={dict(errs)}')
    return n == 37296 and not errs


def check_fixed_and_control():
    # load census to find masks with required P
    want = [(0, 1), (1, 2), (0, 6), (1, 2, 6), (0, 1, 7, 8)]
    found = {}
    with open(os.path.join(R41, 'generated_raw_masks.tsv'), encoding='utf-8') as f:
        for ln in f:
            if ln.startswith('#') or not ln.strip():
                continue
            lab, hx = ln.rstrip('\n').split('\t'); m = int(hx, 16)
            P = tuple(q for q in range(12) if (m >> M.cand[M.pvar[q]]) & 1)
            if P in want and P not in found:
                found[P] = m
            if len(found) == len(want):
                break
    ok = True
    for P in want:
        m = found[P]
        model, x, info = M.build(P, cuts='enh2')
        for j in range(372):
            model.Add(x[j] == (1 if (m >> M.cand[j]) & 1 else 0))
        solver = M.make_solver(20.0, 1, 1, 1, True)
        st = solver.Solve(model)
        name = solver.StatusName(st)
        log(f'fixed known P={P} status={name} {solver.WallTime():.2f}s')
        ok = ok and st in (cp_model.OPTIMAL, cp_model.FEASIBLE)
    # known-infeasible control P=(0,1,2,3,4)
    P = [0, 1, 2, 3, 4]
    model, x, info = M.build(P, cuts='enh2')
    solver = M.make_solver(30.0, 2, 1, 1, True)
    t0 = time.time(); st = solver.Solve(model); dt = time.time() - t0
    name = solver.StatusName(st)
    log(f'control P={P} status={name} time={dt:.2f}s branches={solver.NumBranches()} conflicts={solver.NumConflicts()}')
    ok = ok and st == cp_model.INFEASIBLE
    return ok


if __name__ == '__main__':
    ok1 = check_identities()
    ok2 = check_fixed_and_control()
    log(f'OVERALL={"PASS" if ok1 and ok2 else "FAIL"}')
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines_out) + '\n')
    sys.exit(0 if ok1 and ok2 else 1)
