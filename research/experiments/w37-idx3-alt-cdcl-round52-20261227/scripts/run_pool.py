"""Round51 hardened parallel proof pool (lineage: tracked round45 run_pool.py).

Root-detached parent for up to --parallel workers. Append-only JSONL events
(outroot/events_<tag>.jsonl) are the telemetry/watchdog interface; telemetry
failures never kill workers. A child without solved.stage.json is killed at
tlim+2s. After solved.stage.json exists, extraction/verification is allowed
tlim+verify_timeout+300s when verify_timeout>0; verify_timeout<=0 means no
post-solve verification deadline. --wallmax 0 disables the global wall kill.
"""
import os, sys, json, time, subprocess, argparse, traceback
HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--jobs', required=True)
    ap.add_argument('--outroot', required=True)
    ap.add_argument('--parallel', type=int, default=3)
    ap.add_argument('--wallmax', type=float, default=0.0)
    ap.add_argument('--resume', action='store_true')
    ap.add_argument('--tag', default='pool')
    args = ap.parse_args()
    jobs = json.load(open(args.jobs))
    outroot = os.path.abspath(args.outroot)
    os.makedirs(outroot, exist_ok=True)
    pending = list(jobs); running = {}; done = {}
    t0 = time.time()
    logpath = os.path.join(outroot, 'pool_%s.log' % args.tag)
    log = open(logpath, 'a', encoding='utf-8')
    evpath = os.path.join(outroot, 'events_%s.jsonl' % args.tag)
    evf = open(evpath, 'a', encoding='utf-8')

    def event(kind, **kw):
        try:
            d = dict(event=kind, t=time.time(), iso=time.strftime('%Y-%m-%d %H:%M:%S'), **kw)
            evf.write(json.dumps(d, sort_keys=True) + '\n'); evf.flush()
        except Exception:
            pass

    def emit(msg):
        try:
            print(msg, flush=True)
        except Exception:
            pass
        try:
            log.write(msg + '\n'); log.flush()
        except Exception:
            pass

    emit('START %s jobs=%d parallel=%d wallmax=%s tag=%s pool_pid=%d' % (
        time.strftime('%Y-%m-%d %H:%M:%S'), len(jobs), args.parallel, args.wallmax, args.tag, os.getpid()))
    event('START', pool_pid=os.getpid(), jobs_total=len(jobs), parallel=args.parallel,
          wallmax=args.wallmax, tag=args.tag, jobs=[j.get('name') for j in jobs])

    def job_name(j):
        return j.get('name') or 'idx%03d_%s' % (j['idx'], j.get('tag', ''))

    def read_result(path):
        for i in range(20):
            try:
                return json.load(open(path, encoding='utf-8'))
            except Exception:
                time.sleep(0.05)
        return None

    while pending or running:
        try:
            if args.wallmax and time.time() - t0 > args.wallmax:
                for name, (p, st, j, outdir, logf) in list(running.items()):
                    if p.poll() is None:
                        try: p.kill()
                        except Exception: pass
                        try: p.wait(timeout=5)
                        except Exception: pass
                    try: logf.close()
                    except Exception: pass
                    r = dict(idx=j['idx'], tag=j.get('tag', ''), solver=j.get('solver'), proof=j.get('proof', False),
                             status='TIMEOUT_WALLMAX_KILLED', wall=time.time()-st,
                             solved_stage=os.path.exists(os.path.join(outdir, 'solved.stage.json')))
                    done[name] = r
                    emit('%s TIMEOUT_WALLMAX_KILLED wall=%.2fs solved_stage=%s' % (name, time.time()-st, r['solved_stage']))
                    event('TIMEOUT_WALLMAX_KILLED', name=name, pid=p.pid, wall=time.time()-st, solved_stage=r['solved_stage'])
                running.clear(); pending.clear(); break
            while pending and len(running) < args.parallel:
                j = pending.pop(0); name = job_name(j)
                outdir = os.path.join(outroot, name)
                os.makedirs(outdir, exist_ok=True)
                resfile = os.path.join(outdir, 'result.json')
                if args.resume and os.path.exists(resfile):
                    r = read_result(resfile)
                    if r is not None:
                        done[name] = r
                        emit('%s cached %s solve=%.3f conflicts=%s' % (name, r.get('status'), r.get('solve_time', 0), r.get('conflicts')))
                        event('CACHED', name=name, status=r.get('status'))
                        continue
                for fn in ('solved.stage.json', 'result.json', 'error.json'):
                    fp = os.path.join(outdir, fn)
                    if os.path.exists(fp): os.remove(fp)
                logf = open(os.path.join(outdir, 'child.log'), 'w', encoding='utf-8')
                cmd = [sys.executable, '-u', os.path.join(HERE, 'worker.py'), str(j['idx']), outdir,
                       j['solver'], '1' if j.get('proof', False) else '0',
                       json.dumps(j.get('config', {})), str(j.get('max_raw_mb', 2800)),
                       str(j.get('verify_timeout', 0)), j.get('tag', '')]
                p = subprocess.Popen(cmd, stdout=logf, stderr=subprocess.STDOUT, cwd=HERE)
                running[name] = (p, time.time(), j, outdir, logf)
                msg = ('%s LAUNCH pid=%d idx=%d solver=%s proof=%s tlim=%s verify_timeout=%s config=%s' % (
                    name, p.pid, j['idx'], j['solver'], j.get('proof', False), j.get('tlim', 0),
                    j.get('verify_timeout', 0), json.dumps(j.get('config', {}))))
                emit(msg)
                event('LAUNCH', name=name, pid=p.pid, ppid=os.getpid(), at=time.time(),
                      idx=j['idx'], solver=j['solver'], proof=bool(j.get('proof', False)),
                      tlim=float(j.get('tlim', 0)), verify_timeout=float(j.get('verify_timeout', 0)),
                      config=j.get('config', {}), outdir=outdir, tag=j.get('tag', ''))
            time.sleep(0.15)
            for name in list(running.keys()):
                p, st, j, outdir, logf = running[name]
                rc = p.poll(); elapsed = time.time() - st
                resfile = os.path.join(outdir, 'result.json')
                stagefile = os.path.join(outdir, 'solved.stage.json')
                tlim = float(j.get('tlim', 4200.0)); vlim = float(j.get('verify_timeout', 0.0))
                if rc is not None:
                    del running[name]
                    try: logf.close()
                    except Exception: pass
                    if os.path.exists(resfile):
                        r = read_result(resfile)
                        if r is not None:
                            done[name] = r
                            msg = '%s %s solve=%.3f conflicts=%s raw_bytes=%s xz=%s verify=%.2fs wall=%.2fs' % (
                                name, r.get('status'), r.get('solve_time', 0), r.get('conflicts'),
                                r.get('raw_proof_bytes', 0), r.get('xz_bytes', 0), r.get('drat_time', 0) or 0, elapsed)
                            emit(msg)
                            event('RESULT', name=name, pid=p.pid, status=r.get('status'),
                                  result=r.get('result'), solve_time=r.get('solve_time'),
                                  conflicts=r.get('conflicts'), decisions=r.get('decisions'),
                                  raw_proof_bytes=r.get('raw_proof_bytes'), xz_bytes=r.get('xz_bytes'),
                                  drat_exit=r.get('drat_exit'), drat_status_line=r.get('drat_status_line'),
                                  drat_time=r.get('drat_time'), drat_timed_out=r.get('drat_timed_out'),
                                  wall=elapsed, rc=rc, outdir=outdir, tag=j.get('tag', ''))
                            continue
                    r = dict(idx=j['idx'], tag=j.get('tag', ''), solver=j.get('solver'), proof=j.get('proof', False),
                             status='CHILD_FAILED', rc=rc, wall=elapsed,
                             solved_stage=os.path.exists(stagefile))
                    done[name] = r
                    emit('%s CHILD_FAILED rc=%s wall=%.2fs solved_stage=%s' % (name, rc, elapsed, r['solved_stage']))
                    event('CHILD_FAILED', name=name, pid=p.pid, rc=rc, wall=elapsed, solved_stage=r['solved_stage'])
                    continue
                if not os.path.exists(stagefile) and elapsed > tlim + 2.0:
                    try: p.kill()
                    except Exception: pass
                    try: p.wait(timeout=5)
                    except Exception: pass
                    try: logf.close()
                    except Exception: pass
                    del running[name]
                    r = dict(idx=j['idx'], tag=j.get('tag', ''), solver=j.get('solver'), proof=j.get('proof', False),
                             status='TIMEOUT_SOLVE', wall=elapsed, tlim=tlim, solved_stage=False, pid=p.pid)
                    done[name] = r
                    emit('%s TIMEOUT_SOLVE wall=%.2fs tlim=%s' % (name, elapsed, tlim))
                    event('TIMEOUT_SOLVE', name=name, pid=p.pid, wall=elapsed, tlim=tlim, solved_stage=False)
                elif os.path.exists(stagefile) and vlim > 0 and elapsed > tlim + vlim + 300.0:
                    try: p.kill()
                    except Exception: pass
                    try: p.wait(timeout=5)
                    except Exception: pass
                    try: logf.close()
                    except Exception: pass
                    del running[name]
                    r = dict(idx=j['idx'], tag=j.get('tag', ''), solver=j.get('solver'), proof=j.get('proof', False),
                             status='TIMEOUT_VERIFY', wall=elapsed, tlim=tlim, solved_stage=True, pid=p.pid)
                    done[name] = r
                    emit('%s TIMEOUT_VERIFY wall=%.2fs' % (name, elapsed))
                    event('TIMEOUT_VERIFY', name=name, pid=p.pid, wall=elapsed, tlim=tlim, solved_stage=True)
        except Exception:
            tb = traceback.format_exc()
            emit('ORCHESTRATOR_EXCEPTION_NONFATAL ' + tb.replace('\n', ' | '))
            event('ORCHESTRATOR_EXCEPTION_NONFATAL', traceback=tb)
            time.sleep(1.0)
            continue
    summary = dict(tag=args.tag, started=time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(t0)),
                   ended=time.strftime('%Y-%m-%d %H:%M:%S'), wall=time.time()-t0,
                   jobs=jobs, results=list(done.values()))
    spath = os.path.join(outroot, 'summary_%s.json' % args.tag)
    tmp = spath + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=1); f.flush(); os.fsync(f.fileno())
    for i in range(100):
        try:
            os.replace(tmp, spath); break
        except PermissionError:
            time.sleep(0.05)
    emit('END %s wall=%.1fs' % (time.strftime('%Y-%m-%d %H:%M:%S'), time.time()-t0))
    from collections import Counter
    cnt = Counter(r.get('status') for r in done.values())
    for st, c in cnt.items():
        emit('%s: %d -> %s' % (st, c, [n for n in sorted(done) if done[n].get('status') == st]))
    event('END', wall=time.time()-t0, counts=dict(cnt), summary_path=spath, done=sorted(done))
    try: log.close()
    except Exception: pass
    try: evf.close()
    except Exception: pass


if __name__ == '__main__':
    try:
        main()
    except BaseException:
        try:
            with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'POOL_FATAL.txt'), 'a') as f:
                f.write(time.strftime('%Y-%m-%d %H:%M:%S ') + traceback.format_exc() + '\n')
        except Exception:
            pass
        raise
