"""Parallel job pool for round44. Jobs come from a JSON list.

Each job: {idx, tag, solver, proof, config, tlim, max_raw_mb, verify_timeout}
Parent kills a child that exceeds tlim+2s before its solved.stage.json exists.
After solve stage exists, verification/proof writing is allowed tlim+verify_timeout+300s.
Optional --wallmax kills everything still running at total wall budget.
"""
import os, sys, json, time, subprocess, argparse, shutil
HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--jobs', required=True)
    ap.add_argument('--outroot', required=True)
    ap.add_argument('--parallel', type=int, default=12)
    ap.add_argument('--wallmax', type=float, default=0.0)
    ap.add_argument('--resume', action='store_true')
    ap.add_argument('--tag', default='pool')
    args = ap.parse_args()
    jobs = json.load(open(args.jobs))
    outroot = os.path.abspath(args.outroot)
    os.makedirs(outroot, exist_ok=True)
    pending = list(jobs); running = {}; done = {}
    t0 = time.time()
    logpath = os.path.join(outroot, f'pool_{args.tag}.log')
    log = open(logpath, 'a', encoding='utf-8')
    def emit(msg):
        print(msg, flush=True); log.write(msg + '\n'); log.flush()
    emit(f'START {time.strftime("%Y-%m-%d %H:%M:%S")} jobs={len(jobs)} parallel={args.parallel} wallmax={args.wallmax}')
    def job_name(j):
        return j.get('name') or f"idx{j['idx']:03d}_{j.get('tag','')}"
    while pending or running:
        if args.wallmax and time.time() - t0 > args.wallmax:
            # hard stop everything not completed
            for name, (p, st, j, outdir, logf) in list(running.items()):
                if p.poll() is None:
                    p.kill()
                    try: p.wait(timeout=5)
                    except Exception: pass
                r = dict(idx=j['idx'], tag=j.get('tag',''), solver=j.get('solver'), proof=j.get('proof', False),
                         status='TIMEOUT_WALLMAX_KILLED', wall=time.time()-st,
                         solved_stage=os.path.exists(os.path.join(outdir, 'solved.stage.json')))
                done[name] = r
                emit(f'{name} TIMEOUT_WALLMAX_KILLED wall={time.time()-st:.2f}s solved_stage={r["solved_stage"]}')
                try: logf.close()
                except Exception: pass
            running.clear()
            pending.clear()
            break
        while pending and len(running) < args.parallel:
            j = pending.pop(0); name = job_name(j)
            outdir = os.path.join(outroot, name)
            os.makedirs(outdir, exist_ok=True)
            resfile = os.path.join(outdir, 'result.json')
            if args.resume and os.path.exists(resfile):
                try:
                    r = json.load(open(resfile)); done[name] = r
                    emit(f'{name} cached {r.get("status")} solve={r.get("solve_time",0):.3f} conflicts={r.get("conflicts")}')
                    continue
                except Exception:
                    pass
            # clear stale markers for a fresh attempt
            for fn in ('solved.stage.json', 'result.json'):
                fp = os.path.join(outdir, fn)
                if os.path.exists(fp): os.remove(fp)
            logf = open(os.path.join(outdir, 'child.log'), 'w', encoding='utf-8')
            cmd = [sys.executable, os.path.join(HERE, 'worker.py'), str(j['idx']), outdir,
                   j['solver'], '1' if j.get('proof', False) else '0',
                   json.dumps(j.get('config', {})), str(j.get('max_raw_mb', 500)),
                   str(j.get('verify_timeout', 900.0)), j.get('tag', '')]
            p = subprocess.Popen(cmd, stdout=logf, stderr=subprocess.STDOUT)
            running[name] = (p, time.time(), j, outdir, logf)
            emit(f'{name} LAUNCH pid={p.pid} idx={j["idx"]} solver={j["solver"]} proof={j.get("proof",False)} tlim={j.get("tlim",0)} config={j.get("config",{})}')
        time.sleep(0.15)
        for name in list(running.keys()):
            p, st, j, outdir, logf = running[name]
            rc = p.poll(); elapsed = time.time() - st
            resfile = os.path.join(outdir, 'result.json')
            stagefile = os.path.join(outdir, 'solved.stage.json')
            tlim = float(j.get('tlim', 20.0)); vlim = float(j.get('verify_timeout', 900.0))
            if rc is not None:
                del running[name]
                try: logf.close()
                except Exception: pass
                if os.path.exists(resfile):
                    try:
                        r = json.load(open(resfile)); done[name] = r
                        emit(f'{name} {r.get("status")} solve={r.get("solve_time",0):.3f} conflicts={r.get("conflicts")} raw_bytes={r.get("raw_proof_bytes",0)} xz={r.get("xz_bytes",0)} verify={r.get("drat_time",0):.2f}s wall={elapsed:.2f}s')
                    except Exception as e:
                        r = dict(idx=j['idx'], status='RESULT_PARSE_FAILED', error=str(e)); done[name] = r
                        emit(f'{name} RESULT_PARSE_FAILED {e}')
                else:
                    r = dict(idx=j['idx'], tag=j.get('tag',''), solver=j.get('solver'), proof=j.get('proof',False),
                             status='CHILD_FAILED', rc=rc, wall=elapsed,
                             solved_stage=os.path.exists(stagefile))
                    done[name] = r
                    emit(f'{name} CHILD_FAILED rc={rc} wall={elapsed:.2f}s solved_stage={r["solved_stage"]}')
                continue
            if not os.path.exists(stagefile) and elapsed > tlim + 2.0:
                p.kill()
                try: p.wait(timeout=5)
                except Exception: pass
                try: logf.close()
                except Exception: pass
                del running[name]
                r = dict(idx=j['idx'], tag=j.get('tag',''), solver=j.get('solver'), proof=j.get('proof',False),
                         status='TIMEOUT_SOLVE', wall=elapsed, tlim=tlim, solved_stage=False)
                done[name] = r
                emit(f'{name} TIMEOUT_SOLVE wall={elapsed:.2f}s tlim={tlim}')
            elif os.path.exists(stagefile) and elapsed > tlim + vlim + 300.0:
                p.kill()
                try: p.wait(timeout=5)
                except Exception: pass
                try: logf.close()
                except Exception: pass
                del running[name]
                r = dict(idx=j['idx'], tag=j.get('tag',''), solver=j.get('solver'), proof=j.get('proof',False),
                         status='TIMEOUT_VERIFY', wall=elapsed, tlim=tlim, solved_stage=True)
                done[name] = r
                emit(f'{name} TIMEOUT_VERIFY wall={elapsed:.2f}s')
    summary = dict(tag=args.tag, started=time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(t0)),
                   wall=time.time()-t0, jobs=jobs, results=list(done.values()))
    with open(os.path.join(outroot, f'summary_{args.tag}.json'), 'w') as f:
        json.dump(summary, f, indent=1)
    emit(f'END {time.strftime("%Y-%m-%d %H:%M:%S")} wall={time.time()-t0:.1f}s')
    from collections import Counter
    cnt = Counter(r.get('status') for r in done.values())
    for st, c in cnt.items():
        emit(f'{st}: {c} -> {[n for n in sorted(done) if done[n].get("status")==st]}')

if __name__ == '__main__':
    main()
