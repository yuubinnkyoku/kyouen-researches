"""Sample random 2-covers of W(3,7) with SAT random phases; report overlaps with Y0.
Full instance: 400 line vars, each point exactly 2 of its 8 lines."""
import sys, time, json, random
import geom
from pysat.formula import CNF
from pysat.solvers import Solver

d = geom.data()
lines = d['lines']; plines = d['plines']; Y0 = d['Y0']; y0list = d['y0']
cnf = CNF()
for p in range(400):
    ls = [l + 1 for l in plines[p]]
    for i in range(8):
        for j in range(i + 1, 8):
            for k in range(j + 1, 8):
                cnf.append([-ls[i], -ls[j], -ls[k]])
    for omit in range(8):
        cnf.append([ls[i] for i in range(8) if i != omit])
print('clauses', len(cnf.clauses), flush=True)


def run(solver_name, nsamples, seed=12345, time_limit=15.0, forbid_y0_k=0, tag='', per_sample_timeout=3.0):
    rng = random.Random(seed)
    out = []
    sat = 0
    t0 = time.time()
    for it in range(nsamples):
        phases = [rng.choice([-1, 1]) * (l + 1) for l in range(400)]
        clauses = list(cnf.clauses)
        if forbid_y0_k:
            sub = rng.sample(y0list, forbid_y0_k)
            for l in sub:
                clauses.append([-(l + 1)])
        ts = time.time()
        import threading
        try:
            with Solver(name=solver_name, bootstrap_with=clauses) as s:
                if solver_name.startswith('cadical') or solver_name.startswith('kissat'):
                    s.set_phases(phases)
                timer = threading.Timer(per_sample_timeout, s.interrupt)
                timer.start()
                try:
                    ok = s.solve_limited(expect_interrupt=True)
                finally:
                    timer.cancel()
                dt = time.time() - ts
                if ok is None:
                    out.append(dict(iter=it, timeout=True, solve_s=round(dt, 2)))
                    print('iter', it, 'TIMEOUT', round(dt, 2), flush=True)
                    if time.time() - t0 > time_limit:
                        break
                    continue
                if ok:
                    m = s.get_model()
                    S = [v - 1 for v in m[:400] if v > 0]
                    okv, checks = geom.check_cover(S)
                    ov = len(set(S) & Y0)
                    sat += 1
                    out.append(dict(iter=it, ok=okv, overlap=ov, solve_s=round(dt, 2), cover=S if ov <= 8 else None))
                    if okv and ov == 0:
                        print('DISJOINT FOUND', json.dumps(dict(iter=it, cover=S)), flush=True)
                        json.dump(dict(cover=S, overlap=0, source='sample'), open('CANDIDATE.json' if tag == '' else 'CANDIDATE_%s.json' % tag, 'w'), indent=1)
        except Exception as e:
            dt = time.time() - ts
            out.append(dict(iter=it, err=repr(e)[:100], solve_s=round(dt, 2)))
        print('iter', it, 'sat', sat, 'last', out[-1].get('overlap', out[-1].get('err')), 'dt', round(time.time() - ts, 2), flush=True)
        if time.time() - t0 > time_limit:
            break
    ovs = sorted(x['overlap'] for x in out if 'overlap' in x)
    print('DONE', solver_name, 'samples', len(out), 'sat', sat, 'overlaps', ovs, 'wall', round(time.time() - t0, 1), flush=True)
    json.dump(dict(solver=solver_name, seed=seed, overlaps=ovs, samples=out, wall=round(time.time() - t0, 1)), open('sample_%s.json' % (tag or solver_name), 'w'), indent=1)


if __name__ == '__main__':
    name = sys.argv[1] if len(sys.argv) > 1 else 'cadical195'
    ns = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 25.0
    run(name, ns, seed=20261226, time_limit=tl)
