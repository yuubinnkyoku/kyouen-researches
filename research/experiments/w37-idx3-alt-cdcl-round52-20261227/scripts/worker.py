"""Round51 hardened proof worker (lineage: tracked round45 worker.py, round49 hardening).

Builds exact idx3 fixed CNF from tracked inputs, runs one PySAT solver,
writes evidence atomically and verifies any UNSAT proof with a fresh local
drat-trim binary. No tracked edits; all output under scratch/idx3-cdcl-round51.
"""
import os, sys, time, json, hashlib, subprocess, lzma, argparse, traceback
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import incidence, load_orbits, R40
from pysat.solvers import Solver

EXPECTED_IDX3 = '2c7520de1b860f4d7c3b9131b5a6716f49f32f3bc7ab2628725ca8ce569d699f'


def log(msg):
    print('%s %s' % (time.strftime('%Y-%m-%d %H:%M:%S'), msg), flush=True)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def atomic_json(path, obj):
    tmp = path + '.tmp.%d' % os.getpid()
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1)
        f.flush()
        os.fsync(f.fileno())
    for i in range(100):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.05)
    os.replace(tmp, path)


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


def run():
    ap = argparse.ArgumentParser()
    ap.add_argument('idx', type=int)
    ap.add_argument('outdir')
    ap.add_argument('solver')
    ap.add_argument('proof', type=int)
    ap.add_argument('config', nargs='?', default='{}')
    ap.add_argument('max_raw_mb', nargs='?', type=int, default=2800)
    ap.add_argument('verify_timeout', nargs='?', type=float, default=0.0)
    ap.add_argument('tag', nargs='?', default='')
    args = ap.parse_args()
    idx = args.idx; outdir = os.path.abspath(args.outdir)
    os.makedirs(outdir, exist_ok=True)
    cfg = json.loads(args.config) if args.config else {}
    proof = bool(args.proof)
    atomic_json(os.path.join(outdir, 'started.json'),
                dict(idx=idx, tag=args.tag, solver=args.solver, proof=proof, config=cfg,
                     pid=os.getpid(), worker_sha256=sha256_file(os.path.abspath(__file__)),
                     started=time.strftime('%Y-%m-%d %H:%M:%S'), started_epoch=time.time()))
    log('WORKER_START pid=%d idx=%d solver=%s proof=%s config=%s tag=%s' % (os.getpid(), idx, args.solver, proof, json.dumps(cfg), args.tag))
    r, cnf_path, clauses = build_fixed(idx, outdir)
    cnf_sha = sha256_file(cnf_path)
    if idx == 3:
        assert cnf_sha == EXPECTED_IDX3, ('idx3 cnf hash mismatch', cnf_sha)
    res = dict(idx=idx, k=r['k'], mask=r['mask'], pairs=r['pairs'],
               orbit_size=r['orbit_size'], known=r['known'], tag=args.tag,
               solver=args.solver, proof=proof, config=cfg,
               cnf_sha256=cnf_sha, cnf_bytes=os.path.getsize(cnf_path),
               max_raw_mb=args.max_raw_mb, verify_timeout=args.verify_timeout,
               worker_pid=os.getpid(), started_epoch=time.time())
    log('CNF_VERIFIED sha256=%s bytes=%d clauses=%d' % (cnf_sha, res['cnf_bytes'], len(clauses)))
    t0 = time.time()
    s = Solver(name=args.solver, bootstrap_with=clauses, use_timer=True,
               with_proof=proof)
    if cfg:
        s.configure(cfg)
    log('SOLVE_CALL_START t0=%.3f' % t0)
    sat = s.solve()
    solve_dt = time.time() - t0
    log('SOLVE_RETURNED sat=%s solve_time=%.3f' % (bool(sat), solve_dt))
    stats = s.accum_stats()
    res.update(result=('SAT' if sat else 'UNSAT'), sat_bool=bool(sat), solve_time=solve_dt,
               conflicts=stats.get('conflicts'), decisions=stats.get('decisions'),
               propagations=stats.get('propagations'),
               restarts=stats.get('restarts'), solve_returned_epoch=time.time())
    # stage marker: solving completed; parent/watchdog lets proof extraction/verification finish
    atomic_json(os.path.join(outdir, 'solved.stage.json'), res)
    if not proof:
        if sat:
            model = s.get_model()
            res['model_true_vars'] = [v for v in model if v > 0]
            res['status'] = 'SAT'
            atomic_json(os.path.join(outdir, 'sat_model.json'),
                        dict(idx=idx, mask=res['mask'], model_true_vars=res['model_true_vars'],
                             solver=args.solver, tag=args.tag))
        else:
            res['status'] = 'UNSAT_NO_PROOF'
        res['total_time'] = time.time() - t0
        atomic_json(os.path.join(outdir, 'result.json'), res)
        if sat:
            _validate_sat(outdir, args.tag)
        s.delete()
        log(json.dumps({k: res.get(k) for k in ('idx','k','tag','solver','status','solve_time','conflicts')}))
        return
    if sat:
        model = s.get_model()
        res['model_true_vars'] = [v for v in model if v > 0]
        res['status'] = 'SAT_REFUTES_UNSAT'
        res['total_time'] = time.time() - t0
        # Write evidence BEFORE any solver teardown: round49 observed a native
        # teardown access violation on a SAT return with proof tracing enabled.
        atomic_json(os.path.join(outdir, 'sat_model.json'),
                    dict(idx=idx, mask=res['mask'], model_true_vars=res['model_true_vars'],
                         solver=args.solver, tag=args.tag, config=cfg))
        atomic_json(os.path.join(outdir, 'result.json'), res)
        log(json.dumps({k: res.get(k) for k in ('idx','k','tag','solver','status','solve_time','conflicts')}))
        _validate_sat(outdir, args.tag)
        # Skip s.delete()/__del__: process teardown avoids the native crash; all evidence is flushed.
        sys.stdout.flush(); sys.stderr.flush()
        os._exit(0)
    proof_lines = s.get_proof()
    log('GET_PROOF_RETURNED lines=%s' % (len(proof_lines) if proof_lines is not None else None))
    s.delete()
    # Limit concurrent raw-proof disk usage: at most PROOF_SLOTS jobs in write/verify/xz stage.
    lockdir = os.path.join(HERE, 'locks'); os.makedirs(lockdir, exist_ok=True)
    slots = int(os.environ.get('PROOF_SLOTS', '1'))
    lockfile = None
    tlock = time.time()
    while lockfile is None:
        # remove stale locks (> 8 h old)
        for fn in os.listdir(lockdir):
            fp = os.path.join(lockdir, fn)
            try:
                if time.time() - os.path.getmtime(fp) > 28800:
                    os.remove(fp)
            except OSError:
                pass
        active = [fn for fn in os.listdir(lockdir) if fn.endswith('.lock')]
        if len(active) < slots:
            cand = os.path.join(lockdir, '%d_%d.lock' % (os.getpid(), int(time.time())))
            try:
                fd = os.open(cand, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd)
                lockfile = cand
                break
            except OSError:
                pass
        time.sleep(0.25)
    res['proof_lock_wait'] = time.time() - tlock
    log('PROOF_LOCK_ACQUIRED wait=%.2fs' % res['proof_lock_wait'])
    try:
        _finish_proof(args, res, proof_lines, cnf_path, t0)
    finally:
        try: os.remove(lockfile)
        except OSError: pass


def _validate_sat(outdir, tag):
    log('SAT_VALIDATE_START outdir=%s' % outdir)
    try:
        cp = subprocess.run([sys.executable, os.path.join(HERE, 'validate_sat.py'), outdir],
                            capture_output=True, text=True, timeout=900)
        log('SAT_VALIDATE_RC=%s stdout_tail=%s stderr_tail=%s' % (
            cp.returncode, (cp.stdout or '')[-1500:], (cp.stderr or '')[-500:]))
        return cp.returncode
    except Exception as e:
        log('SAT_VALIDATE_EXCEPTION %r' % (e,))
        return -1


def _finish_proof(args, res, proof_lines, cnf_path, t0):
    idx = args.idx; outdir = os.path.abspath(args.outdir)
    raw_path = os.path.join(outdir, 'raw.drat')
    if proof_lines is None:
        res['status'] = 'PROOF_UNAVAILABLE'
        res['total_time'] = time.time() - t0
        atomic_json(os.path.join(outdir, 'result.json'), res)
        log('PROOF_UNAVAILABLE')
        return
    res['proof_lines_total'] = len(proof_lines)
    res['proof_lines_additions'] = sum(1 for ln in proof_lines if not ln.startswith('d '))
    max_raw = args.max_raw_mb * 1024 * 1024
    raw_bytes = 0; too_large = False
    log('RAW_WRITE_START lines=%d max_raw_mb=%d' % (len(proof_lines), args.max_raw_mb))
    with open(raw_path, 'w', newline='\n') as f:
        for i, line in enumerate(proof_lines):
            f.write(line + '\n')
            raw_bytes += len(line) + 1
            if raw_bytes > max_raw:
                too_large = True
                break
            if i and i % 500000 == 0:
                log('RAW_WRITE_PROGRESS lines=%d bytes=%d' % (i, raw_bytes))
    res['raw_proof_bytes'] = raw_bytes
    res['raw_proof_sha256'] = sha256_file(raw_path)
    log('RAW_WRITE_DONE bytes=%d sha256=%s too_large=%s' % (raw_bytes, res['raw_proof_sha256'], too_large))
    if too_large:
        res['status'] = 'PROOF_TOO_LARGE'
        res['raw_kept'] = False
        os.remove(raw_path)
        res['total_time'] = time.time() - t0
        atomic_json(os.path.join(outdir, 'result.json'), res)
        log(json.dumps({k: res.get(k) for k in ('idx','k','tag','status','raw_proof_bytes')}))
        return
    # verify fresh with locally compiled drat-trim from tracked vendor source; no short timeout
    drat_exe = os.path.join(HERE, 'drat-trim.exe')
    out_path = os.path.join(outdir, 'drat.stdout.txt')
    err_path = os.path.join(outdir, 'drat.stderr.txt')
    t1 = time.time()
    log('DRAT_TRIM_START exe=%s cnf=%s raw=%s raw_bytes=%d timeout=%s' % (
        drat_exe, cnf_path, raw_path, raw_bytes, args.verify_timeout))
    with open(out_path, 'w', encoding='utf-8', errors='replace') as fo, \
         open(err_path, 'w', encoding='utf-8', errors='replace') as fe:
        try:
            cp = subprocess.run([drat_exe, cnf_path, raw_path], stdout=fo, stderr=fe,
                                timeout=(args.verify_timeout if args.verify_timeout > 0 else None))
            drat_rc = cp.returncode; timed_out = False
        except subprocess.TimeoutExpired:
            drat_rc = -999; timed_out = True
    drat_dt = time.time() - t1
    drat_out = open(out_path, encoding='utf-8', errors='replace').read()
    drat_err = open(err_path, encoding='utf-8', errors='replace').read()
    res['drat_exit'] = drat_rc; res['drat_time'] = drat_dt; res['drat_timed_out'] = timed_out
    status_lines = [ln for ln in drat_out.splitlines() if ln.startswith('s ')]
    res['drat_status_line'] = status_lines[-1] if status_lines else ''
    res['drat_tail'] = drat_out.splitlines()[-12:]
    res['drat_stdout_path'] = out_path
    res['drat_stderr_path'] = err_path
    if drat_err.strip():
        res['drat_stderr_tail'] = drat_err.splitlines()[-6:]
    verified = (drat_rc == 0 and res['drat_status_line'].strip() == 's VERIFIED')
    res['status'] = 'UNSAT_VERIFIED' if verified else 'PROOF_NOT_VERIFIED'
    log('DRAT_TRIM_DONE rc=%s status=%r time=%.2fs timed_out=%s' % (drat_rc, res['drat_status_line'], drat_dt, timed_out))
    # compress raw (full DRAT incl deletions) for durable certificate; keep raw only if small
    xz_path = os.path.join(outdir, 'proof.drat.xz')
    t2 = time.time()
    log('XZ_START raw_bytes=%d' % raw_bytes)
    preset = 3 if raw_bytes <= (800 * 1024 * 1024) else 1
    res['xz_preset'] = preset
    with open(raw_path, 'rb') as fin, lzma.open(xz_path, 'wb', preset=preset) as fout:
        while True:
            chunk = fin.read(1 << 20)
            if not chunk: break
            fout.write(chunk)
    res['xz_bytes'] = os.path.getsize(xz_path)
    res['xz_sha256'] = sha256_file(xz_path)
    res['xz_time'] = time.time() - t2
    log('XZ_DONE xz_bytes=%d xz_time=%.2fs' % (res['xz_bytes'], res['xz_time']))
    if raw_bytes <= 2_000_000:
        res['raw_kept'] = True
    else:
        os.remove(raw_path); res['raw_kept'] = False
    res['total_time'] = time.time() - t0
    res['finished_epoch'] = time.time()
    atomic_json(os.path.join(outdir, 'result.json'), res)
    log(json.dumps({k: res.get(k) for k in ('idx','k','tag','solver','status','solve_time','conflicts','raw_proof_bytes','xz_bytes','drat_time','drat_status_line')}))
    print(json.dumps({k: res.get(k) for k in ('idx','k','tag','solver','status','solve_time','conflicts','raw_proof_bytes','xz_bytes','drat_time','drat_status_line')}), flush=True)


def main():
    try:
        run()
    except BaseException as e:
        tb = traceback.format_exc()
        try:
            outdir = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else HERE
            atomic_json(os.path.join(outdir, 'error.json'),
                        dict(error=repr(e), traceback=tb, pid=os.getpid(),
                             time=time.strftime('%Y-%m-%d %H:%M:%S'), argv=sys.argv))
        except Exception:
            pass
        print(tb, flush=True)
        raise


if __name__ == '__main__':
    main()
