"""One solver job for round44.

Adapted from tracked research/experiments/w37-pair-verify-round43-20261227/certify_child.py.
Always builds the exact round43 fixed CNF (tracked residual.cnf + 12 pair units).
Supports no-proof probes and proof runs for any proof-capable PySAT solver.
Run as child of run_pool.py (or directly).
"""
import os, sys, time, json, hashlib, subprocess, lzma, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import incidence, load_orbits, R40
from pysat.solvers import Solver

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def build_fixed(idx, outdir):
    ORB = load_orbits(); A = incidence(); pv = A['pv']; r = ORB[idx]
    with open(os.path.join(R40, 'residual.cnf')) as f:
        f.readline()
        clauses_text = f.readlines()
    units = [((str(j + 1)) if (r['mask'] >> i) & 1 else ('-' + str(j + 1))) + ' 0\n'
             for i, j in enumerate(pv)]
    cnf_path = os.path.join(outdir, 'fixed.cnf')
    with open(cnf_path, 'w', newline='\n') as f:
        f.write('p cnf %d %d\n' % (372, len(clauses_text) + len(units)))
        f.writelines(units); f.writelines(clauses_text)
    clauses = []
    with open(cnf_path) as f:
        next(f)
        for line in f:
            if line.strip():
                parts = line.split()
                assert parts[-1] == '0'
                clauses.append([int(x) for x in parts[:-1]])
    return r, cnf_path, clauses

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('idx', type=int)
    ap.add_argument('outdir')
    ap.add_argument('solver')
    ap.add_argument('proof', type=int)
    ap.add_argument('config', nargs='?', default='{}')
    ap.add_argument('max_raw_mb', nargs='?', type=int, default=500)
    ap.add_argument('verify_timeout', nargs='?', type=float, default=900.0)
    ap.add_argument('tag', nargs='?', default='')
    args = ap.parse_args()
    idx = args.idx; outdir = os.path.abspath(args.outdir)
    os.makedirs(outdir, exist_ok=True)
    cfg = json.loads(args.config) if args.config else {}
    proof = bool(args.proof)
    r, cnf_path, clauses = build_fixed(idx, outdir)
    res = dict(idx=idx, k=r['k'], mask=r['mask'], pairs=r['pairs'],
               orbit_size=r['orbit_size'], known=r['known'], tag=args.tag,
               solver=args.solver, proof=proof, config=cfg,
               cnf_sha256=sha256_file(cnf_path), max_raw_mb=args.max_raw_mb)
    t0 = time.time()
    s = Solver(name=args.solver, bootstrap_with=clauses, use_timer=True,
               with_proof=proof)
    if cfg:
        s.configure(cfg)
    sat = s.solve()
    solve_dt = time.time() - t0
    stats = s.accum_stats()
    res.update(result=('SAT' if sat else 'UNSAT'), solve_time=solve_dt,
               conflicts=stats.get('conflicts'), decisions=stats.get('decisions'),
               propagations=stats.get('propagations'),
               restarts=stats.get('restarts'))
    # stage marker: solving completed; parent lets proof extraction/verification finish
    with open(os.path.join(outdir, 'solved.stage.json'), 'w') as sf:
        json.dump(res, sf, indent=1)
    if not proof:
        if sat:
            model = s.get_model()
            res['model_true_vars'] = [v for v in model if v > 0]
            res['status'] = 'SAT'
        else:
            res['status'] = 'UNSAT_NO_PROOF'
        res['total_time'] = time.time() - t0
        s.delete()
        with open(os.path.join(outdir, 'result.json'), 'w') as f:
            json.dump(res, f, indent=1)
        print(json.dumps({k: res.get(k) for k in ('idx','k','tag','solver','status','solve_time','conflicts')}), flush=True)
        return
    if sat:
        model = s.get_model()
        res['model_true_vars'] = [v for v in model if v > 0]
        res['status'] = 'SAT_REFUTES_UNSAT'
        res['total_time'] = time.time() - t0
        s.delete()
        with open(os.path.join(outdir, 'result.json'), 'w') as f:
            json.dump(res, f, indent=1)
        print(json.dumps({k: res.get(k) for k in ('idx','k','tag','solver','status','solve_time','conflicts')}), flush=True)
        return
    proof_lines = s.get_proof()
    s.delete()
    # Limit concurrent raw-proof disk usage: at most PROOF_SLOTS jobs in write/verify/xz stage.
    lockdir = os.path.join(HERE, 'locks'); os.makedirs(lockdir, exist_ok=True)
    slots = int(os.environ.get('PROOF_SLOTS', '3'))
    lockfile = None
    tlock = time.time()
    while lockfile is None:
        # remove stale locks (> 45 min old)
        for fn in os.listdir(lockdir):
            fp = os.path.join(lockdir, fn)
            try:
                if time.time() - os.path.getmtime(fp) > 2700:
                    os.remove(fp)
            except OSError:
                pass
        active = [fn for fn in os.listdir(lockdir) if fn.endswith('.lock')]
        if len(active) < slots:
            cand = os.path.join(lockdir, f'{os.getpid()}_{int(time.time())}.lock')
            try:
                fd = os.open(cand, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd)
                lockfile = cand
                break
            except OSError:
                pass
        time.sleep(0.5)
    res['proof_lock_wait'] = time.time() - tlock
    try:
        return _finish_proof(args, res, proof_lines, cnf_path, t0)
    finally:
        try: os.remove(lockfile)
        except OSError: pass

def _finish_proof(args, res, proof_lines, cnf_path, t0):
    idx = args.idx; outdir = os.path.abspath(args.outdir)
    raw_path = os.path.join(outdir, 'raw.drat')
    res['proof_lines_total'] = len(proof_lines)
    res['proof_lines_additions'] = sum(1 for ln in proof_lines if not ln.startswith('d '))
    raw_path = os.path.join(outdir, 'raw.drat')
    max_raw = args.max_raw_mb * 1024 * 1024
    raw_bytes = 0; too_large = False
    with open(raw_path, 'w', newline='\n') as f:
        for line in proof_lines:
            f.write(line + '\n')
            raw_bytes += len(line) + 1
            if raw_bytes > max_raw:
                too_large = True
                break
    res['raw_proof_bytes'] = raw_bytes
    res['raw_proof_sha256'] = sha256_file(raw_path)
    if too_large:
        res['status'] = 'PROOF_TOO_LARGE'
        res['raw_kept'] = False
        os.remove(raw_path)
        res['total_time'] = time.time() - t0
        with open(os.path.join(outdir, 'result.json'), 'w') as f:
            json.dump(res, f, indent=1)
        print(json.dumps({k: res.get(k) for k in ('idx','k','tag','status','raw_proof_bytes')}), flush=True)
        return
    # verify fresh with locally compiled drat-trim from tracked vendor source
    drat_exe = os.path.join(HERE, 'drat-trim.exe')
    t1 = time.time()
    try:
        cp = subprocess.run([drat_exe, cnf_path, raw_path], capture_output=True,
                            text=True, timeout=args.verify_timeout)
        drat_out = cp.stdout; drat_err = cp.stderr; drat_rc = cp.returncode
        timed_out = False
    except subprocess.TimeoutExpired as e:
        drat_out = (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
        drat_err = (e.stderr or b'').decode('utf-8', 'replace') if isinstance(e.stderr, bytes) else (e.stderr or '')
        drat_rc = -999; timed_out = True
    drat_dt = time.time() - t1
    res['drat_exit'] = drat_rc; res['drat_time'] = drat_dt; res['drat_timed_out'] = timed_out
    status_lines = [ln for ln in drat_out.splitlines() if ln.startswith('s ')]
    res['drat_status_line'] = status_lines[-1] if status_lines else ''
    res['drat_tail'] = drat_out.splitlines()[-8:]
    if drat_err:
        res['drat_stderr_tail'] = drat_err.splitlines()[-4:]
    verified = (drat_rc == 0 and res['drat_status_line'].strip() == 's VERIFIED')
    res['status'] = 'UNSAT_VERIFIED' if verified else 'PROOF_NOT_VERIFIED'
    # keep raw only for small proofs; compress raw (full DRAT incl deletions)
    xz_path = os.path.join(outdir, 'proof.drat.xz')
    with open(raw_path, 'rb') as fin, lzma.open(xz_path, 'wb', preset=3) as fout:
        while True:
            chunk = fin.read(1 << 20)
            if not chunk: break
            fout.write(chunk)
    res['xz_bytes'] = os.path.getsize(xz_path)
    res['xz_sha256'] = sha256_file(xz_path)
    if raw_bytes <= 2_000_000:
        res['raw_kept'] = True
    else:
        os.remove(raw_path); res['raw_kept'] = False
    res['total_time'] = time.time() - t0
    with open(os.path.join(outdir, 'result.json'), 'w') as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: res.get(k) for k in ('idx','k','tag','solver','status','solve_time','conflicts','raw_proof_bytes','xz_bytes','drat_time','drat_status_line')}), flush=True)

if __name__ == '__main__':
    main()
