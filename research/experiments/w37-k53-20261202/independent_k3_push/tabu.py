"""Fast tabu search for large 3-safe sets in W(3,7) (GQ(7,7)).

State: S (bool, |S| = n fixed), C[L] = |S cap L|.

Energy (minimised):      E(S) = wE * excess(S) - lowk(S)
    excess = sum_L max(0, C[L]-3)        (0  <=>  S is 3-safe)
    lowk   = #{L : C[L] <= 2}            (lines not yet saturated at 3)

Why the lowk term: at fixed n = |S|, sum_L C[L] = 8n, so
    lowk <= 1200 + excess - 8n  (holds with equality iff every line with
    C <= 2 has exactly 2 points and every other line is exactly 3 apart from
    the excess).  Hence E >= (wE-1)*excess - (1200-8n), i.e. lowering excess
    always pays off by at least wE-1, while the lowk term gives the search a
    gradient on the huge excess-neutral plateau.

Exact swap delta (remove r in S, add a not in S), with the single shared line
handled exactly:
    d_excess = T2[a] - D4[r] - e3
    d_lowk   = K3[r] - K2[a] - e3 + k2
    T2[a] = #{lines of a with C>=3},  D4[r] = #{lines of r with C>=4}
    K2[a] = #{lines of a with C==2},  K3[r] = #{lines of r with C==3}
    e3 = [shared line C==3], k2 = [shared line C==2]   (0 if not collinear)
so  d_E = ADD[a] - REM[r] - (wE-1)*e3 - k2,  ADD = wE*T2 + K2, REM = wE*D4 + K3.

Neighbourhood: rows = points of overfull lines (every improving move has
D4[r] >= 1, so it lies there); columns = points a not in S with small T2[a]
plus random padding.  Deltas are exact for the pairs evaluated (see --selftest,
which checks them against brute force).
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np

import common as K

BIG = np.int16(30000)


class Tabu:
    def __init__(self, LINES, INC, LT, seed=0):
        self.LINES, self.INC, self.LT = LINES, INC, LT
        self.rng = np.random.default_rng(seed)
        self.INC64 = INC.astype(np.int64)
        self.neg = LT < 0
        self.LTz = np.where(self.neg, 0, LT).astype(np.int64)

    def rebuild(self, S):
        return np.bincount(self.INC[S].ravel(), minlength=K.M).astype(np.int16)

    def delta_brute(self, C, r, a, wE):
        """Brute-force energy delta of the swap r->a (audit only)."""
        def energy(c):
            c = c.astype(np.int32)
            return int(wE * np.maximum(c - 3, 0).sum() - (c <= 2).sum())
        e0 = energy(C)
        c = C.copy()
        c[self.INC[r]] -= 1
        c[self.INC[a]] += 1
        return energy(c) - e0

    def run(self, n, steps, init_pts=None, tenure=7, jitter=4, stall=5000,
            kick=6, restart_prob=0.0, wE=4, rows_cap=60, cols_cap=150,
            cols_t=2, cols_min=40, verbose=False, audit=0, patience=0):
        rng = self.rng
        N = K.N
        S = np.zeros(N, dtype=bool)
        if init_pts is None:
            S[rng.choice(N, n, replace=False)] = True
        else:
            pts = list(init_pts)
            rng.shuffle(pts)
            S[pts[:n]] = True
            if S.sum() < n:                      # grow from a smaller seed
                while S.sum() < n:
                    S[int(rng.integers(0, N))] = True
        if int(S.sum()) != n:
            raise ValueError(f"init size {int(S.sum())} != n {n}")
        C = self.rebuild(S)
        exc = K.excess(C)
        lowk = int((C <= 2).sum())
        energy = wE * exc - lowk
        bestS, best_exc, best_energy = S.copy(), exc, energy
        tabuA = np.zeros(N, np.int32)
        tabuR = np.zeros(N, np.int32)
        last_improve = 0
        moves = 0
        t0 = time.time()
        INC, LTz, neg = self.INC64, self.LTz, self.neg
        mark = np.zeros(N, dtype=bool)
        audit_left = audit
        for step in range(1, steps + 1):
            if best_exc == 0:
                break
            CL = C[INC]
            T2 = (CL >= 3).sum(1).astype(np.int16)
            D4 = (CL >= 4).sum(1).astype(np.int16)
            K2 = (CL == 2).sum(1).astype(np.int16)
            K3 = (CL == 3).sum(1).astype(np.int16)

            VL = np.flatnonzero(C >= 4)
            if VL.size == 0:
                break
            raw = self.LINES[VL].ravel()      # POINTS of the overfull lines
            mark[raw] = True
            R = np.flatnonzero(mark)
            mark[raw] = False
            R = R[S[R]]                      # only points of S can be removed
            if R.size > rows_cap:
                R = R[rng.integers(0, R.size, rows_cap)]

            A = np.flatnonzero((T2 <= cols_t) & (~S))
            if A.size > cols_cap:
                A = A[rng.integers(0, A.size, cols_cap)]
            elif A.size < cols_min:
                pool = np.flatnonzero(~S)
                take = min(cols_min - A.size, pool.size)
                A = np.concatenate([A, pool[rng.integers(0, pool.size, take)]])

            sub = C[LTz[R][:, A]]
            coll = ~neg[R][:, A]
            e3 = coll & (sub == 3)
            k2 = coll & (sub == 2)
            ADD = (wE * T2 + K2)[A]
            REM = (wE * D4 + K3)[R]
            D = ADD[None, :] - REM[:, None] - (wE - 1) * e3 - k2

            ok = tabuR[R][:, None] <= step
            Dm = np.where(ok & (tabuA[A][None, :] <= step), D, BIG)
            m = Dm.min()
            if m >= BIG:
                Dm = np.where(ok, D, BIG)
                m = Dm.min()
            if m >= BIG:
                Dm = D
                m = Dm.min()
            elif m > 0:                      # aspiration
                m2 = D.min()
                if energy + m2 < best_energy:
                    Dm, m = D, m2

            if audit_left > 0:
                bad = 0
                for ri in range(min(R.size, 8)):
                    for ai in range(min(A.size, 8)):
                        if int(D[ri, ai]) != self.delta_brute(C, int(R[ri]), int(A[ai]), wE):
                            bad += 1
                print(f"audit step {step}: {min(R.size,8)*min(A.size,8)} pairs, "
                      f"mismatches={bad}", flush=True)
                audit_left -= 1

            flat = Dm.ravel()
            idx = np.flatnonzero(flat == m)
            pick = int(idx[0]) if idx.size == 1 else int(idx[rng.integers(idx.size)])
            ri, ai = divmod(pick, A.size)
            r, a = int(R[ri]), int(A[ai])

            # incremental bookkeeping with the exact pair terms
            d_exc = int(T2[a]) - int(D4[r]) - int(e3[ri, ai])
            d_low = int(K3[r]) - int(K2[a]) - int(e3[ri, ai]) + int(k2[ri, ai])
            exc += d_exc
            lowk += d_low
            energy += wE * d_exc - d_low
            assert energy == wE * exc - lowk

            S[r] = False
            S[a] = True
            C[INC[r]] -= 1
            C[INC[a]] += 1
            moves += 1
            tabuR[a] = step + tenure + int(rng.integers(jitter + 1))
            tabuA[r] = step + tenure + int(rng.integers(jitter + 1))
            if exc < best_exc or (exc == best_exc and energy < best_energy):
                best_exc, best_energy = exc, energy
                bestS = S.copy()
                if verbose:
                    print(f"  step {step} excess {exc} lowk {lowk} energy {energy}",
                          flush=True)
            if exc < best_exc:
                best_exc = exc
            if step - last_improve > stall:
                if restart_prob > 0 and rng.random() < restart_prob:
                    S[:] = False
                    S[rng.choice(N, n, replace=False)] = True
                else:
                    S[:] = bestS
                    for _ in range(kick):
                        rr = np.flatnonzero(S)
                        aa = np.flatnonzero(~S)
                        S[int(rr[rng.integers(rr.size)])] = False
                        S[int(aa[rng.integers(aa.size)])] = True
                C = self.rebuild(S)
                exc = K.excess(C)
                lowk = int((C <= 2).sum())
                energy = wE * exc - lowk
                tabuA[:] = 0
                tabuR[:] = 0
                last_improve = step
            if patience and moves > patience and best_exc > 0:
                break
        dt = time.time() - t0
        return {"n": n, "best_excess": int(best_exc),
                "best_points": sorted(int(p) for p in np.flatnonzero(bestS)),
                "moves": moves, "seconds": round(dt, 2),
                "moves_per_sec": round(moves / max(dt, 1e-9), 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=143)
    ap.add_argument("--steps", type=int, default=300000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--tenure", type=int, default=7)
    ap.add_argument("--jitter", type=int, default=4)
    ap.add_argument("--stall", type=int, default=5000)
    ap.add_argument("--kick", type=int, default=6)
    ap.add_argument("--restart-prob", type=float, default=0.0)
    ap.add_argument("--wE", type=int, default=4)
    ap.add_argument("--rows-cap", type=int, default=60)
    ap.add_argument("--cols-cap", type=int, default=150)
    ap.add_argument("--cols-t", type=int, default=2)
    ap.add_argument("--cols-min", type=int, default=40)
    ap.add_argument("--initw", default="")
    ap.add_argument("--grow", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--out", default="")
    ap.add_argument("--log", default="")
    args = ap.parse_args()

    LINES, INC, LT = K.load_board()
    eng = Tabu(LINES, INC, LT, seed=args.seed)
    init = None
    if args.initw:
        if not os.path.exists(args.initw):
            raise SystemExit(f"missing {args.initw}")
        with open(args.initw, "r", encoding="utf-8") as f:
            init = sorted(json.load(f)["points"])
        print(f"init from {args.initw}: {len(init)} points", flush=True)

    logf = open(args.log, "a", encoding="utf-8") if args.log else None

    def note(msg):
        print(msg, flush=True)
        if logf:
            logf.write(msg + "\n")
            logf.flush()

    n = args.n
    total_moves = 0
    while True:
        res = eng.run(n, args.steps, init_pts=init, tenure=args.tenure,
                      jitter=args.jitter, stall=args.stall, kick=args.kick,
                      restart_prob=args.restart_prob, wE=args.wE, verbose=True,
                      rows_cap=args.rows_cap, cols_cap=args.cols_cap,
                      cols_t=args.cols_t, cols_min=args.cols_min,
                      audit=2 if args.selftest else 0)
        total_moves += res["moves"]
        ok = res["best_excess"] == 0
        chk = K.verify_set(res["best_points"], LINES, INC) if ok else None
        note(f"n={n} seed={args.seed} wE={args.wE} best_excess={res['best_excess']} "
             f"hist={chk['line_hist'] if ok else '-'} moves={res['moves']} "
             f"({res['moves_per_sec']}/s {res['seconds']}s)")
        if ok:
            out = args.out or f"w_{n}_seed{args.seed}.json"
            K.write_json({
                "kind": "w37_3safe_witness", "board": K.BOARD_PATH,
                "size": chk["size"], "line_hist": chk["line_hist"],
                "max_line_count": chk["max_line_count"],
                "points": res["best_points"], "verification": chk,
                "search": {"method": "restricted tabu, fixed n, energy = wE*excess - lowk",
                           "seed": args.seed, "wE": args.wE,
                           "moves_total": total_moves,
                           "params": {"tenure": args.tenure, "jitter": args.jitter,
                                      "stall": args.stall, "kick": args.kick,
                                      "cols_t": args.cols_t}},
            }, out)
            note(f"   -> wrote {out}")
            if not args.grow:
                break
            init = res["best_points"]
            n += 1
            if n > 150:
                break
        else:
            if args.out:
                K.write_json({"n": n, "seed": args.seed,
                              "best_excess": res["best_excess"],
                              "points": res["best_points"]}, args.out)
            break
    note(f"TOTAL_MOVES={total_moves}")
    if logf:
        logf.close()


if __name__ == "__main__":
    main()
