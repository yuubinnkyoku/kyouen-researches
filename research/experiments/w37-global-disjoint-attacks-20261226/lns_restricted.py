"""LNS ground-set expansion around LP vertex support Zfree u B.
For random T subset of U\\B, ask SAT whether a 2-cover exists using only lines in Zfree u B u T."""
import time, json, random, sys
import multiprocessing as mp
import numpy as np
import geom

d, Zfree, U, E = geom.zfree_seed()
lp = json.load(open('lp_minedit.json'))
x = np.array(lp['x']); free = lp['free']
B = [free[i] for i in range(300) if x[i] > 0.1]
base = sorted(set(Zfree) | set(B))
pool = sorted(set(U) - set(B))
assert len(base) == 154 and len(pool) == 146


def worker(q, allowed, tlname):
    try:
        from pysat.formula import CNF
        from pysat.solvers import Solver
        allowed = sorted(allowed)
        idx = {l: i + 1 for i, l in enumerate(allowed)}
        cnf = CNF()
        for p in range(400):
            lits = [idx[l] for l in d['plines'][p] if l in idx]
            k = len(lits)
            if k < 2:
                q.put(('SHORT', p)); return
            for i in range(k):
                for j in range(i + 1, k):
                    for h in range(j + 1, k):
                        cnf.append([-lits[i], -lits[j], -lits[h]])
            for omit in range(k):
                cnf.append([lits[i] for i in range(k) if i != omit])
        with Solver(name=tlname, bootstrap_with=cnf.clauses) as s:
            ok = s.solve()
            if ok:
                m = s.get_model()
                Zp = sorted(l for l in allowed if m[idx[l] - 1] > 0)
                q.put(('SAT', Zp))
            else:
                q.put(('UNSAT', None))
    except Exception as e:
        q.put(('ERR', repr(e)[:100]))


def run_one(allowed, timeout=1.0, solver='cadical195'):
    q = mp.Queue()
    p = mp.Process(target=worker, args=(q, allowed, solver))
    p.start(); p.join(timeout)
    if p.is_alive():
        p.terminate(); p.join(); return ('TIMEOUT', None)
    if not q.empty():
        return q.get()
    return ('EMPTY', None)


if __name__ == '__main__':
    rng = random.Random(20261226)
    t0 = time.time(); summary = []
    total = 0; timeouts = 0
    for k in [2, 4, 8, 12, 16, 20, 24, 32, 40]:
        st = time.time(); sats = 0; uns = 0; to = 0; trials = 0
        for trial in range(12):
            if time.time() - t0 > 55:
                break
            T = rng.sample(pool, k)
            allowed = sorted(set(base) | set(T))
            stt, Zp = run_one(allowed, timeout=1.0)
            trials += 1; total += 1
            if stt == 'SAT':
                sats += 1
                okv, checks = geom.check_cover(Zp)
                print('k', k, 'trial', trial, 'SAT verify', okv, 'edits', len(set(Zp) ^ set(Zfree)), flush=True)
                if okv:
                    json.dump(dict(solution=Zp, k=k, trial=k, source='lns_restricted'), open('CANDIDATE.json', 'w'), indent=1)
                    print('CANDIDATE FOUND', flush=True)
            elif stt == 'UNSAT':
                uns += 1
            elif stt == 'TIMEOUT':
                to += 1; timeouts += 1
            else:
                print('k', k, 'trial', trial, 'other', stt, Zp, flush=True)
        summary.append(dict(k=k, trials=trials, sat=sats, unsat=uns, timeout=to, wall=round(time.time() - st, 2)))
        print('SUMMARY k=%d %s' % (k, summary[-1]), flush=True)
    print('DONE total', total, 'timeouts', timeouts, 'wall', round(time.time() - t0, 1), flush=True)
    json.dump(dict(base=base, pool=pool, summary=summary, total=total, timeouts=timeouts, wall=round(time.time() - t0, 1)), open('lns_restricted_results.json', 'w'), indent=1)
