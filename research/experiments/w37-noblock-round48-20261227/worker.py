"""Round48 detached single-process CaDiCaL proof worker.

Loads exact hash-verified CNF, solves with PySAT CaDiCaL195/300 proof=True,
writes the complete deletion-bearing raw DRAT trace, then verifies it with a
freshly compiled drat-trim with NO subprocess timeout. Writes only its own
scratch/noblock-round48/runs/<label>.* files.
"""
import os, sys, json, time, hashlib, subprocess, argparse, threading, traceback, ctypes

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, 'runs')
DRAT = os.path.join(HERE, 'tools', 'drat-trim.exe')

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def pin_self(cpu):
    res = {'pid': os.getpid(), 'cpu': cpu, 'priority': 'high'}
    try:
        k = ctypes.windll.kernel32
        k.GetCurrentProcess.restype = ctypes.c_void_p
        h = k.GetCurrentProcess()
        k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint]
        k.SetPriorityClass.restype = ctypes.c_int
        okp = k.SetPriorityClass(h, 0x80)
        k.SetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
        k.SetProcessAffinityMask.restype = ctypes.c_int
        oka = k.SetProcessAffinityMask(h, 1 << cpu) if cpu is not None else 1
        res.update(priority_ok=bool(okp), affinity_ok=bool(oka), error=ctypes.get_last_error())
    except Exception as e:
        res['error_msg'] = repr(e)
    return res

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--label', required=True)
    ap.add_argument('--idx', type=int, required=True)
    ap.add_argument('--solver', required=True)
    ap.add_argument('--cnf', required=True)
    ap.add_argument('--proof', type=int, default=1)
    ap.add_argument('--tlim', type=float, required=True)
    ap.add_argument('--cpu', type=int, default=None)
    ap.add_argument('--config', default='')
    args = ap.parse_args()
    os.makedirs(RUNS, exist_ok=True)
    base = os.path.join(RUNS, args.label)
    jpath = base + '.json'
    logf = open(base + '.log', 'a', buffering=1, encoding='utf-8')
    def log(msg):
        line = '[%s] %s' % (time.strftime('%Y-%m-%dT%H:%M:%S%z'), msg)
        logf.write(line + '\n')
        print(line, flush=True)
    def save(obj):
        tmp = jpath + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(obj, f, indent=1)
        os.replace(tmp, jpath)
    res = dict(label=args.label, idx=args.idx, solver=args.solver, cnf=args.cnf,
               proof=bool(args.proof), tlim=args.tlim, config=args.config,
               status='STARTING', pid=os.getpid(), started=time.strftime('%Y-%m-%dT%H:%M:%S%z'))
    try:
        cnf = os.path.join(HERE, args.cnf)
        res['cnf_sha256'] = sha256_file(cnf)
        res['drat_exe'] = DRAT
        res['drat_exe_sha256'] = sha256_file(DRAT)
        res['pin'] = pin_self(args.cpu)
        log('START idx=%d solver=%s cnf=%s sha256=%s tlim=%.1f pin=%s' % (
            args.idx, args.solver, args.cnf, res['cnf_sha256'], args.tlim, res['pin']))
        t0 = time.time(); c0 = time.process_time()
        res['solve_started_unix'] = t0
        from pysat.solvers import Solver
        clauses = []
        with open(cnf, encoding='ascii') as f:
            next(f)
            for line in f:
                line = line.strip()
                if not line: continue
                assert line.endswith(' 0')
                clauses.append([int(x) for x in line.split()[:-1]])
        res['n_clauses_loaded'] = len(clauses)
        s = Solver(name=args.solver, bootstrap_with=clauses, use_timer=True, with_proof=bool(args.proof))
        if args.config:
            cfg = json.loads(args.config)
            res['config_applied'] = cfg
            for k, v in cfg.items():
                s.configure(k, v)
        res['stage'] = 'solving'; res['status'] = 'RUNNING'
        save(res)
        solve_done = threading.Event()
        def on_tlim():
            log('INTERNAL_TIMER_FIRE t=%.1f calling s.interrupt()' % (time.time() - t0))
            res['internal_timer_fired'] = True
            s.interrupt()
        timer = threading.Timer(args.tlim, on_tlim)
        timer.daemon = True
        # Hard watchdog only while solve has not returned; prevents a solver
        # ignoring interrupt from lingering past the worker window.
        def hard_stop():
            if not solve_done.is_set():
                try:
                    res.update(stage='solving', status='WATCHDOG_HARD_STOP', wall_at_watchdog=time.time()-t0,
                               cpu_at_watchdog=time.process_time()-c0)
                    save(res)
                    log('WATCHDOG_HARD_STOP wall=%.1f cpu=%.1f' % (res['wall_at_watchdog'], res['cpu_at_watchdog']))
                finally:
                    os._exit(43)
        timer.start()
        wd = threading.Timer(args.tlim + 75.0, hard_stop)
        wd.daemon = True
        wd.start()
        try:
            sat = s.solve_limited(expect_interrupt=True)
        finally:
            solve_done.set(); timer.cancel(); wd.cancel()
        solve_wall = time.time() - t0; solve_cpu = time.process_time() - c0
        res['solve_wall_s'] = solve_wall; res['solve_cpu_s'] = solve_cpu
        try:
            stats = s.accum_stats()
        except Exception:
            stats = {}
        res['solver_stats'] = stats
        log('SOLVE_RETURN result=%r wall=%.3f cpu=%.3f stats=%s' % (sat, solve_wall, solve_cpu, stats))
        if sat is None:
            res.update(stage='done', status='TIMEOUT_INTERNAL')
            try: s.delete()
            except Exception: pass
            save(res); log('DONE TIMEOUT_INTERNAL'); return
        if sat:
            res['model_true_vars'] = [v for v in s.get_model() if v > 0]
            res.update(stage='done', status='SAT')
            try: s.delete()
            except Exception: pass
            save(res); log('DONE SAT'); return
        # UNSAT: obtain full proof from PySAT.
        res['stage'] = 'extracting_proof'; res['status'] = 'UNSAT_EXTRACTING_PROOF'
        save(res)
        log('MILESTONE solver reported UNSAT at %.3f s wall / %.3f s CPU; extracting proof' % (solve_wall, solve_cpu))
        t1 = time.time()
        proof_lines = s.get_proof()
        try: s.delete()
        except Exception: pass
        res['proof_extract_s'] = time.time() - t1
        res['proof_lines_total'] = len(proof_lines)
        res['proof_lines_additions'] = sum(1 for ln in proof_lines if not ln.startswith('d '))
        raw_path = base + '.full.drat'
        t2 = time.time(); nbytes = 0
        with open(raw_path, 'w', encoding='ascii', newline='\n') as f:
            for ln in proof_lines:
                f.write(ln); f.write('\n'); nbytes += len(ln) + 1
        res['proof_write_s'] = time.time() - t2
        res['proof_full_bytes'] = nbytes
        res['proof_full_sha256'] = sha256_file(raw_path)
        res['raw_proof'] = raw_path
        res['stage'] = 'verifying'; res['status'] = 'UNSAT_VERIFYING_FULL_PROOF'
        save(res)
        log('MILESTONE proof written bytes=%d sha256=%s lines=%d (additions=%d); starting fresh drat-trim full raw proof NO TIMEOUT' % (
            nbytes, res['proof_full_sha256'], res['proof_lines_total'], res['proof_lines_additions']))
        vstdout = base + '.drat_full.log'; vstderr = base + '.drat_full.stderr'
        t3 = time.time()
        with open(vstdout, 'wb') as out, open(vstderr, 'wb') as err:
            cp = subprocess.run([DRAT, cnf, raw_path], stdout=out, stderr=err, timeout=None)
        res['drat_full'] = dict(exit=cp.returncode, elapsed_s=time.time() - t3, stdout_log=vstdout, stderr_log=vstderr)
        out_txt = open(vstdout, encoding='utf-8', errors='replace').read()
        res['drat_full']['stdout_tail'] = out_txt[-2000:]
        res['drat_full']['verified'] = (cp.returncode == 0 and 's VERIFIED' in out_txt)
        log('DRAT_FULL_RETURN exit=%d elapsed=%.3f verified=%s' % (cp.returncode, res['drat_full']['elapsed_s'], res['drat_full']['verified']))
        if res['drat_full']['verified']:
            res.update(stage='done', status='UNSAT_DRAT_VERIFIED')
            log('MILESTONE VERIFIED idx=%d solver=%s proof_sha256=%s' % (args.idx, args.solver, res['proof_full_sha256']))
        else:
            res.update(stage='done', status='PROOF_NOT_VERIFIED')
            log('DONE PROOF_NOT_VERIFIED')
        save(res)
    except Exception as e:
        res['status'] = 'ERROR'; res['error'] = repr(e); res['traceback'] = traceback.format_exc()
        try: save(res)
        except Exception: pass
        log('ERROR ' + repr(e) + '\n' + traceback.format_exc())

if __name__ == '__main__':
    main()
