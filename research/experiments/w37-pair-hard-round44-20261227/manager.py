"""Dynamic CP-SAT portfolio manager for scratch/pair-hard-round44.

- Reads queue.json (list of task dicts; reloaded on each loop so it can be appended while running).
- Runs at most --maxjobs single/multi-worker CP-SAT processes concurrently.
- Skips tasks for idx already closed (any result.json with status INFEASIBLE).
- Never launches a task past --deadline: requested tlim is clipped to remaining wall time.
- On FEASIBLE/OPTIMAL completion, invokes validate_solution.py immediately.
- Writes manager_status.json atomically; exits when stop file exists and no active jobs,
  or when deadline+30s passed (children are limited to end before deadline).
"""
import argparse, glob, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, 'runs')
PY = sys.executable

def atomic_json(path, obj):
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1)
    os.replace(tmp, path)

def now_iso():
    return time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--queue', default=os.path.join(HERE, 'queue.json'))
    ap.add_argument('--maxjobs', type=int, default=16)
    ap.add_argument('--deadline', type=float, required=True)
    ap.add_argument('--min-remain', type=float, default=60.0)
    ap.add_argument('--min-tlim', type=float, default=180.0)
    ap.add_argument('--margin', type=float, default=8.0)
    ap.add_argument('--stopfile', default=os.path.join(HERE, 'manager.stop'))
    ap.add_argument('--status', default=os.path.join(HERE, 'manager_status.json'))
    ap.add_argument('--log', default=os.path.join(HERE, 'manager.log'))
    a = ap.parse_args()
    logf = open(a.log, 'a', buffering=1)
    def log(msg):
        logf.write('[%s] %s\n' % (now_iso(), msg))

    tasks = {}
    order = []
    def reload_queue():
        if not os.path.exists(a.queue):
            return 0
        try:
            arr = json.load(open(a.queue))
        except Exception as e:
            log('queue parse error: %r' % (e,))
            return 0
        new = 0
        for t in arr:
            tag = t['tag']
            if tag not in tasks:
                t = dict(t)
                t.setdefault('workers', 1); t.setdefault('lin', 1); t.setdefault('presolve', 1)
                t.setdefault('sym', 2); t.setdefault('extra', {}); t.setdefault('tlim', 1200.0)
                tasks[tag] = t; order.append(tag); new += 1
        return new

    def scan_results():
        closed = {}
        for rp in glob.glob(os.path.join(RUNS, '*', 'idx*', 'result.json')):
            try:
                r = json.load(open(rp))
            except Exception:
                continue
            if r.get('status') == 'INFEASIBLE':
                closed[r['idx']] = r.get('tag')
        return closed

    active = {}
    done = {}
    launched = set()
    log('manager start maxjobs=%d deadline=%s (%.1f) py=%s' % (a.maxjobs, time.strftime('%H:%M:%S', time.localtime(a.deadline)), a.deadline, PY))
    n0 = reload_queue(); log('initial queue tasks: %d' % n0)
    last_status = 0.0
    last_state_sig = None
    while True:
        now = time.time()
        new = reload_queue()
        if new:
            log('queue reload: +%d tasks (total %d)' % (new, len(tasks)))
        closed = scan_results()
        # reap finished
        for tag in list(active):
            A = active[tag]
            rc = A['proc'].poll()
            if rc is None:
                continue
            try:
                A['fh'].close()
            except Exception:
                pass
            end = time.time(); rdir = A['rdir']
            res = None
            rp = os.path.join(rdir, 'result.json')
            if os.path.exists(rp):
                try:
                    res = json.load(open(rp))
                except Exception as e:
                    log('result parse error %s: %r' % (tag, e))
            status = res['status'] if res else 'NO_RESULT'
            if status in ('FEASIBLE', 'OPTIMAL'):
                vp = os.path.join(rdir, 'validation.json')
                if not os.path.exists(vp):
                    try:
                        rr = subprocess.run([PY, os.path.join(HERE, 'validate_solution.py'), rdir], cwd=HERE,
                                            stdout=open(os.path.join(rdir, 'validate.log'), 'w'), stderr=subprocess.STDOUT, timeout=120)
                        log('validator %s rc=%s' % (tag, rr.returncode))
                    except Exception as e:
                        log('validator exception %s: %r' % (tag, e))
                v = None
                if os.path.exists(vp):
                    try:
                        v = json.load(open(vp)); 
                    except Exception:
                        pass
                log('!!! %s idx=%d seed=%s status=%s sel=%d validation=%s' % (tag, A['idx'], A['entry'].get('seed'), status, len(res.get('sel', [])) if res else -1, (v or {}).get('verdict')))
            elif status == 'INFEASIBLE':
                log('*** %s idx=%d seed=%s INFEASIBLE dt=%.1f branches=%s conflicts=%s' % (tag, A['idx'], A['entry'].get('seed'), res['dt'], res['branches'], res['conflicts']))
            else:
                log('--- %s idx=%d seed=%s %s rc=%s dt=%.1f branches=%s conflicts=%s' % (tag, A['idx'], A['entry'].get('seed'), status, rc, res['dt'] if res else -1, res.get('branches') if res else None, res.get('conflicts') if res else None))
            done[tag] = dict(tag=tag, idx=A['idx'], seed=A['entry'].get('seed'), status=status, rc=rc,
                             start=A['start'], end=end, eff_tlim=A['eff_tlim'], requested_tlim=A['entry'].get('tlim'),
                             stderr_tail=None)
            del active[tag]
        # launch
        state_sig = []
        if now < a.deadline - a.min_remain:
            for tag in order:
                if len(active) >= a.maxjobs:
                    break
                if tag in launched:
                    continue
                t = tasks[tag]
                if t['idx'] in closed:
                    launched.add(tag); done.setdefault(tag, dict(tag=tag, idx=t['idx'], status='SKIPPED_CLOSED', seed=t.get('seed'))); continue
                rem = a.deadline - now
                if rem < a.min_remain:
                    break
                eff = min(float(t['tlim']), rem - a.margin)
                if eff < a.min_tlim:
                    continue
                rdir = os.path.join(RUNS, tag, 'idx%d' % t['idx'])
                os.makedirs(rdir, exist_ok=True)
                cmd = [PY, '-u', os.path.join(HERE, 'run_cfg.py'), str(t['idx']), '%.3f' % eff,
                       '--workers', str(t['workers']), '--seed', str(t['seed']),
                       '--lin', str(t['lin']), '--presolve', str(t['presolve']), '--sym', str(t['sym']),
                       '--extra', json.dumps(t['extra']), '--outdir', rdir, '--tag', tag,
                       '--reqtlim', '%.3f' % float(t['tlim'])]
                fh = open(os.path.join(rdir, 'run.log'), 'wb')
                proc = subprocess.Popen(cmd, cwd=HERE, stdout=fh, stderr=subprocess.STDOUT)
                active[tag] = dict(proc=proc, fh=fh, start=time.time(), eff_tlim=eff, idx=t['idx'], entry=t, rdir=rdir)
                launched.add(tag)
                log('launch %s idx=%d seed=%s workers=%s lin=%s sym=%s eff_tlim=%.1f requested=%.1f pid=%d' % (tag, t['idx'], t['seed'], t['workers'], t['lin'], t['sym'], eff, float(t['tlim']), proc.pid))
                state_sig.append(tag)
        # status
        if time.time() - last_status > 0.7 or state_sig:
            now = time.time()
            st = dict(updated_at=now_iso(), epoch=now, deadline=a.deadline, maxjobs=a.maxjobs,
                      n_active=len(active), n_done=len(done), n_launched=len(launched), n_queue=len(order),
                      closed_idxs=sorted(closed), active=[dict(tag=tag, idx=A['idx'], seed=A['entry'].get('seed'), eff_tlim=A['eff_tlim'], started=time.strftime('%H:%M:%S', time.localtime(A['start'])), elapsed=round(now - A['start'], 1)) for tag, A in active.items()],
                      done=[done[k] for k in done if done[k].get('status') != 'SKIPPED_CLOSED'])
            atomic_json(a.status, st); last_status = now
        if os.path.exists(a.stopfile) and not active:
            log('stopfile present and no active jobs: exit'); break
        if time.time() > a.deadline + 30:
            log('deadline+30 reached: exit (active=%d)' % len(active)); break
        time.sleep(0.3)
    atomic_json(a.status, dict(updated_at=now_iso(), epoch=time.time(), finished=True, closed_idxs=sorted(scan_results()),
                               n_active=len(active), n_done=len(done), n_launched=len(launched), n_queue=len(order),
                               active=[dict(tag=tag, idx=A['idx']) for tag, A in active.items()],
                               done=[done[k] for k in done if done[k].get('status') != 'SKIPPED_CLOSED']))
    log('manager exit')

if __name__ == '__main__':
    main()
