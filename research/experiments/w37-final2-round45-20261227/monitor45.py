"""Attach to the 8 already-running round45 CP-SAT workers and continue the portfolio.

Robust against transient Windows sharing errors while status files are read by observers.
All state/output stays under scratch/final2-round45.
"""
import argparse, ctypes, ctypes.wintypes as wt, glob, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, 'runs')
PY = sys.executable
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
STILL_ACTIVE = 259


def now_iso():
    return time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())


def pid_alive(pid):
    if not pid:
        return False
    k = ctypes.WinDLL('kernel32', use_last_error=True)
    k.OpenProcess.restype = wt.HANDLE
    k.OpenProcess.argtypes = [wt.DWORD, wt.BOOL, wt.DWORD]
    h = k.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, int(pid))
    if not h:
        return False
    try:
        code = wt.DWORD(0)
        ok = k.GetExitCodeProcess(h, ctypes.byref(code))
        return bool(ok) and code.value == STILL_ACTIVE
    finally:
        k.CloseHandle(h)


def atomic_json(path, obj):
    data = json.dumps(obj, indent=1)
    for _ in range(5):
        tmp = path + '.tmp%d' % os.getpid()
        try:
            with open(tmp, 'w') as f:
                f.write(data)
            try:
                os.replace(tmp, path)
            except PermissionError:
                # destination transiently open by a reader: retry shortly
                time.sleep(0.05)
                try:
                    os.replace(tmp, path)
                except PermissionError:
                    try:
                        os.remove(tmp)
                    except OSError:
                        pass
                    return False
            return True
        except OSError:
            time.sleep(0.05)
    return False


def read_json(path):
    try:
        with open(path, 'rb') as f:
            return json.loads(f.read().decode('utf-8'))
    except Exception:
        return None


def scan_results():
    closed = {}
    positive = []
    for rp in glob.glob(os.path.join(RUNS, '*', 'result.json')):
        r = read_json(rp)
        if not r:
            continue
        if r.get('status') in ('INFEASIBLE', 'FEASIBLE', 'OPTIMAL'):
            closed[r['idx']] = r.get('tag')
        if r.get('status') in ('FEASIBLE', 'OPTIMAL'):
            positive.append(r)
    return closed, positive


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--queue', required=True)
    ap.add_argument('--attach', required=True)
    ap.add_argument('--deadline', type=float, required=True)
    ap.add_argument('--maxjobs', type=int, default=8)
    ap.add_argument('--min-remain', type=float, default=45.0)
    ap.add_argument('--min-tlim', type=float, default=60.0)
    ap.add_argument('--margin', type=float, default=6.0)
    ap.add_argument('--status', default=os.path.join(HERE, 'monitor_status.json'))
    ap.add_argument('--log', default=os.path.join(HERE, 'monitor.log'))
    a = ap.parse_args()
    logf = open(a.log, 'a', buffering=1)

    def log(msg):
        try:
            logf.write('[%s] %s\n' % (now_iso(), msg))
        except Exception:
            pass

    tasks = []
    seen = set()
    for t in json.load(open(a.queue)):
        t = dict(t)
        t.setdefault('workers', 1); t.setdefault('lin', 1); t.setdefault('presolve', 1)
        t.setdefault('sym', 2); t.setdefault('extra', {}); t.setdefault('tlim', 1700.0)
        if t['tag'] not in seen:
            seen.add(t['tag']); tasks.append(t)
    order = [t['tag'] for t in tasks]
    bytag = {t['tag']: t for t in tasks}
    active = {}
    done = {}
    launched = set()
    att = json.load(open(a.attach))
    for tag, info in att.items():
        if tag not in bytag:
            continue
        active[tag] = dict(pid=int(info['pid']), start=float(info.get('start', time.time())),
                           eff_tlim=float(info.get('eff_tlim', bytag[tag]['tlim'])),
                           idx=bytag[tag]['idx'], entry=bytag[tag], rdir=os.path.join(RUNS, tag),
                           attached=True)
        launched.add(tag)
    log('monitor attach n=%d nqueue=%d deadline=%s' % (len(active), len(tasks), time.strftime('%H:%M:%S', time.localtime(a.deadline))))

    def finish_active(tag, A, rc=None):
        rdir = A['rdir']
        res = read_json(os.path.join(rdir, 'result.json'))
        status = res['status'] if res else 'NO_RESULT'
        val = None
        if status in ('FEASIBLE', 'OPTIMAL'):
            try:
                subprocess.run([PY, os.path.join(HERE, 'validate_solution.py'), rdir], cwd=HERE,
                               stdout=open(os.path.join(rdir, 'validate.log'), 'w'), stderr=subprocess.STDOUT, timeout=180)
                log('validator %s done' % tag)
            except Exception as e:
                log('validator exception %s: %r' % (tag, e))
            val = read_json(os.path.join(rdir, 'validation.json'))
            log('!!! %s idx=%d seed=%s status=%s nsel=%s validation=%s' % (tag, A['idx'], A['entry'].get('seed'), status, res.get('nsel') if res else None, val))
        elif status == 'INFEASIBLE':
            log('*** %s idx=%d seed=%s INFEASIBLE dt=%.1f branches=%s conflicts=%s' % (tag, A['idx'], A['entry'].get('seed'), res['dt'], res['branches'], res['conflicts']))
        else:
            log('--- %s idx=%d seed=%s %s rc=%s dt=%s branches=%s conflicts=%s' % (tag, A['idx'], A['entry'].get('seed'), status, rc, res.get('dt') if res else None, res.get('branches') if res else None, res.get('conflicts') if res else None))
        done[tag] = dict(tag=tag, idx=A['idx'], seed=A['entry'].get('seed'), status=status, rc=rc,
                         start=A['start'], end=time.time(), eff_tlim=A['eff_tlim'], validation=val,
                         branches=res.get('branches') if res else None, conflicts=res.get('conflicts') if res else None,
                         dt=res.get('dt') if res else None)
        return status, res, val

    last_status = 0.0
    while True:
        now = time.time()
        for tag in list(active):
            A = active[tag]
            rp = os.path.join(A['rdir'], 'result.json')
            res = read_json(rp) if os.path.exists(rp) else None
            alive = pid_alive(A['pid'])
            if res is None and alive:
                continue
            if res is None and not alive:
                # give writer a moment to flush result file
                time.sleep(0.5)
                res = read_json(rp) if os.path.exists(rp) else None
                if res is None:
                    finish_active(tag, A, rc='DIED_NO_RESULT')
                    del active[tag]
                    continue
            status, res, val = finish_active(tag, A, rc=0)
            del active[tag]
            if status in ('FEASIBLE', 'OPTIMAL'):
                for otag, OA in list(active.items()):
                    try:
                        subprocess.run(['taskkill', '/PID', str(OA['pid']), '/F'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    except Exception:
                        pass
                    try:
                        log('killed active %s pid=%s on positive event' % (otag, OA['pid']))
                    except Exception:
                        pass
                    done.setdefault(otag, dict(tag=otag, idx=OA['idx'], seed=OA['entry'].get('seed'), status='KILLED_ON_POSITIVE', start=OA['start'], end=time.time(), eff_tlim=OA['eff_tlim']))
                active.clear()
                st = dict(updated_at=now_iso(), epoch=time.time(), finished=True, positive=True,
                          positive_result=res, validation=val, closed_idxs=sorted(scan_results()[0]),
                          n_active=0, n_done=len(done), n_launched=len(launched), n_queue=len(order),
                          active=[], done=[done[k] for k in done])
                atomic_json(a.status, st)
                log('POSITIVE FOUND -- monitor exit early')
                return
        closed, positive = scan_results()
        if positive:
            r = positive[0]
            rdir = os.path.join(RUNS, r.get('tag', ''))
            val = read_json(os.path.join(rdir, 'validation.json'))
            st = dict(updated_at=now_iso(), epoch=time.time(), finished=True, positive=True,
                      positive_result=r, validation=val, closed_idxs=sorted(closed),
                      n_active=len(active), n_done=len(done), n_launched=len(launched), n_queue=len(order),
                      active=[dict(tag=t, idx=x['idx'], pid=x['pid'], started=time.strftime('%H:%M:%S', time.localtime(x['start'])), elapsed=round(time.time()-x['start'], 1)) for t, x in active.items()],
                      done=[done[k] for k in done])
            atomic_json(a.status, st)
            log('POSITIVE FOUND scan -- monitor exit')
            return
        if now < a.deadline - a.min_remain:
            for tag in order:
                if len(active) >= a.maxjobs:
                    break
                if tag in launched:
                    continue
                t = bytag[tag]
                if t['idx'] in closed:
                    launched.add(tag)
                    done.setdefault(tag, dict(tag=tag, idx=t['idx'], status='SKIPPED_CLOSED', seed=t.get('seed')))
                    continue
                rem = a.deadline - now
                if rem < a.min_remain:
                    break
                eff = min(float(t['tlim']), rem - a.margin)
                if eff < a.min_tlim:
                    continue
                rdir = os.path.join(RUNS, tag)
                os.makedirs(rdir, exist_ok=True)
                cmd = [PY, '-u', os.path.join(HERE, 'run_cfg.py'), str(t['idx']), '%.3f' % eff,
                       '--seed', str(t['seed']), '--lin', str(t['lin']), '--presolve', str(t['presolve']),
                       '--sym', str(t['sym']), '--workers', str(t['workers']),
                       '--extra', json.dumps(t['extra']), '--outdir', rdir, '--tag', tag,
                       '--reqtlim', '%.3f' % float(t['tlim'])]
                fh = open(os.path.join(rdir, 'run.log'), 'wb')
                proc = subprocess.Popen(cmd, cwd=HERE, stdout=fh, stderr=subprocess.STDOUT)
                active[tag] = dict(pid=proc.pid, start=time.time(), eff_tlim=eff, idx=t['idx'], entry=t, rdir=rdir, attached=False, proc=proc, fh=fh)
                launched.add(tag)
                log('launch %s idx=%d seed=%s workers=%s lin=%s sym=%s eff_tlim=%.1f requested=%.1f pid=%d' % (tag, t['idx'], t['seed'], t['workers'], t['lin'], t['sym'], eff, float(t['tlim']), proc.pid))
        if time.time() - last_status > 1.0:
            now2 = time.time()
            st = dict(updated_at=now_iso(), epoch=now2, finished=False, deadline=a.deadline, maxjobs=a.maxjobs,
                      n_active=len(active), n_done=len(done), n_launched=len(launched), n_queue=len(order),
                      closed_idxs=sorted(scan_results()[0]),
                      active=[dict(tag=tag, idx=A['idx'], seed=A['entry'].get('seed'), pid=A['pid'], eff_tlim=A['eff_tlim'], started=time.strftime('%H:%M:%S', time.localtime(A['start'])), elapsed=round(now2 - A['start'], 1)) for tag, A in active.items()],
                      done=[done[k] for k in done if done[k].get('status') != 'SKIPPED_CLOSED'])
            if atomic_json(a.status, st):
                last_status = now2
        if time.time() > a.deadline + 30:
            log('deadline+30 reached: monitor exit (active=%d)' % len(active))
            break
        time.sleep(0.25)
    st = dict(updated_at=now_iso(), epoch=time.time(), finished=True, positive=False, closed_idxs=sorted(scan_results()[0]),
              n_active=len(active), n_done=len(done), n_launched=len(launched), n_queue=len(order),
              active=[dict(tag=tag, idx=A['idx'], pid=A['pid']) for tag, A in active.items()], done=[done[k] for k in done])
    atomic_json(a.status, st)
    log('monitor exit')


if __name__ == '__main__':
    main()
