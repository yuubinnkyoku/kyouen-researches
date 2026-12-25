"""Sample random 2-covers using child processes with hard per-sample timeout.
Full 400-line instance: each point exactly 2 of its 8 lines."""
import sys, time, json, random, os
import multiprocessing as mp
import geom

d = geom.data()
plines = d['plines']; Y0 = d['Y0']; y0list = d['y0']
_CNF = None


def get_cnf():
    global _CNF
    if _CNF is None:
        from pysat.formula import CNF
        cnf = CNF()
        for p in range(400):
            ls = [l + 1 for l in plines[p]]
            for i in range(8):
                for j in range(i + 1, 8):
                    for k in range(j + 1, 8):
                        cnf.append([-ls[i], -ls[j], -ls[k]])
            for omit in range(8):
                cnf.append([ls[i] for i in range(8) if i != omit])
        _CNF = cnf
    return _CNF


def worker(q, solver_name, seed, forbid):
    try:
        cnf = get_cnf()
        rng = random.Random(seed)
        phases = [rng.choice([-1, 1]) * (l + 1) for l in range(400)]
        clauses = list(cnf.clauses)
        for l in forbid:
            clauses.append([-(l + 1)])
        from pysat.solvers import Solver
        with Solver(name=solver_name, bootstrap_with=clauses) as s:
            if solver_name.startswith('cadical') or solver_name.startswith('kissat'):
                s.set_phases(phases)
            ok = s.solve()
            if ok:
                m = s.get_model()
                S = [v - 1 for v in m[:400] if v > 0]
                q.put(S)
            else:
                q.put('UNSAT')
    except Exception as e:
        try:
            q.put('ERR:' + repr(e)[:100])
        except Exception:
            pass


def sample(solver_name='cadical195', timeout=2.0, seed=1, forbid=()):
    q = mp.Queue()
    p = mp.Process(target=worker, args=(q, solver_name, seed, list(forbid)))
    t = time.time()
    p.start()
    p.join(timeout)
    dt = time.time() - t
    if p.is_alive():
        p.terminate()
        p.join()
        return None, dt
    if not q.empty():
        return q.get(), dt
    return 'EMPTY', dt


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--solver', default='cadical195')
    ap.add_argument('--n', type=int, default=20)
    ap.add_argument('--timeout', type=float, default=2.0)
    ap.add_argument('--forbid', type=int, default=0)
    ap.add_argument('--wall', type=float, default=25.0)
    ap.add_argument('--out', default='sample_mp.json')
    args = ap.parse_args()
    rng = random.Random(20261226)
    t0 = time.time(); results = []; sat = 0
    for it in range(args.n):
        forbid = rng.sample(y0list, args.forbid) if args.forbid else []
        # worker needs its own rng seed; forbid chosen here
        res, dt = sample(args.solver, args.timeout, seed=rng.randrange(1 << 30), forbid=forbid)
        if isinstance(res, list):
            okv, checks = geom.check_cover(res)
            ov = len(set(res) & Y0)
            sat += 1
            rec = dict(iter=it, ok=okv, overlap=ov, solve_s=round(dt, 2), cover=res if ov <= 6 else None)
            results.append(rec)
            print('iter', it, 'SAT ov', ov, 'dt', round(dt, 2), 'ok', okv, flush=True)
            if okv and ov == 0:
                json.dump(dict(cover=res, overlap=0, source='sample_mp'), open('CANDIDATE.json', 'w'), indent=1)
                print('CANDIDATE FOUND', flush=True)
        else:
            results.append(dict(iter=it, status=str(res), solve_s=round(dt, 2)))
            print('iter', it, 'status', res, 'dt', round(dt, 2), flush=True)
        if time.time() - t0 > args.wall:
            break
    ovs = sorted(r['overlap'] for r in results if 'overlap' in r)
    print('DONE solver', args.solver, 'trials', len(results), 'sat', sat, 'overlaps', ovs, 'wall', round(time.time() - t0, 1), flush=True)
    json.dump(dict(solver=args.solver, forbid=args.forbid, overlaps=ovs, results=results), open(args.out, 'w'), indent=1)
