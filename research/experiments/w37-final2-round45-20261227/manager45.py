"""Portfolio manager for final2-round45 (task-215). All outputs under scratch/final2-round45."""
import argparse, glob, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, 'runs')
PY = sys.executable


def now_iso():
    return time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())


def atomic_json(path, obj):
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1)
    os.replace(tmp, path)


def scan_results():
    closed = {}
    positive = []
    for rp in glob.glob(os.path.join(RUNS, '*', 'result.json')):
        try:
            r = json.load(open(rp))
        except Exception:
            continue
        if r.get('status') in ('INFEASIBLE', 'FEASIBLE', 'OPTIMAL'):
            closed[r['idx']] = r.get('tag')
        if r.get('status') in ('FEASIBLE', 'OPTIMAL'):
            positive.append(r)
    return closed, positive


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--queue', required=True)
    ap.add_argument('--maxjobs', type=int, default=8)
    ap.add_argument('--deadline', type=float, required=True)
    ap.add_argument('--min-remain', type=float, default=45.0)
    ap.add_argument('--min-tlim', type=float, default=60.0)
    ap.add_argument('--margin', type=float, default=6.0)
    ap.add_argument('--status', default=os.path.join(HERE, 'manager_status.json'))
    ap.add_argument('--log', default=os.path.join(HERE, 'manager.log'))
    a = ap.parse_args()
    os.makedirs(RUNS, exist_ok=True)
    logf = open(a.log, 'a', buffering=1)

    def log(msg):
        logf.write('[%s] %s\n' % (now_iso(), msg))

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
    log('manager start maxjobs=%d deadline=%s (%.1f) nqueue=%d' % (a.maxjobs, time.strftime('%H:%M:%S', time.localtime(a.deadline)), a.deadline, len(tasks)))
    last_status = 0.0
    while True:
        now = time.time()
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
            val = None
            if status in ('FEASIBLE', 'OPTIMAL'):
                try:
                    rr = subprocess.run([PY, os.path.join(HERE, 'validate_solution.py'), rdir], cwd=HERE,
                                        stdout=open(os.path.join(rdir, 'validate.log'), 'w'), stderr=subprocess.STDOUT, timeout=180)
                    log('validator %s rc=%s' % (tag, rr.returncode))
                except Exception as e:
                    log('validator exception %s: %r' % (tag, e))
                vp = os.path.join(rdir, 'validation.json')
                if os.path.exists(vp):
                    try:
                        val = json.load(open(vp))
                    except Exception:
                        pass
                log('!!! %s idx=%d seed=%s status=%s nsel=%s validation=%s' % (tag, A['idx'], A['entry'].get('seed'), status, res.get('nsel') if res else None, val))
            elif status == 'INFEASIBLE':
                log('*** %s idx=%d seed=%s INFEASIBLE dt=%.1f branches=%s conflicts=%s' % (tag, A['idx'], A['entry'].get('seed'), res['dt'], res['branches'], res['conflicts']))
            else:
                log('--- %s idx=%d seed=%s %s rc=%s dt=%.1f branches=%s conflicts=%s' % (tag, A['idx'], A['entry'].get('seed'), status, rc, res['dt'] if res else -1, res.get('branches') if res else None, res.get('conflicts') if res else None))
            done[tag] = dict(tag=tag, idx=A['idx'], seed=A['entry'].get('seed'), status=status, rc=rc,
                             start=A['start'], end=end, eff_tlim=A['eff_tlim'], requested_tlim=A['entry'].get('tlim'),
                             validation=val)
            del active[tag]
            if status in ('FEASIBLE', 'OPTIMAL'):
                # positive candidate: stop the rest of the portfolio, surface immediately
                for otag, OA in list(active.items()):
                    try:
                        OA['proc'].kill()
                        log('killed active %s on positive event' % otag)
                    except Exception:
                        pass
                    try:
                        OA['fh'].close()
                    except Exception:
                        pass
                    done.setdefault(otag, dict(tag=otag, idx=OA['idx'], seed=OA['entry'].get('seed'), status='KILLED_ON_POSITIVE', start=OA['start'], end=time.time(), eff_tlim=OA['eff_tlim'], requested_tlim=OA['entry'].get('tlim')))
                active.clear()
                st = dict(updated_at=now_iso(), epoch=time.time(), finished=True, positive=True,
                          positive_result=res, validation=val, closed_idxs=sorted(scan_results()[0]),
                          n_active=0, n_done=len(done), n_launched=len(launched), n_queue=len(order),
                          active=[], done=[done[k] for k in done])
                atomic_json(a.status, st)
                log('POSITIVE FOUND -- manager exit early')
                return
        closed, positive = scan_results()
        if positive:
            log('positive result already present on scan: %s' % [r.get('tag') for r in positive])
            st = dict(updated_at=now_iso(), epoch=time.time(), finished=True, positive=True,
                      positive_result=positive[0], closed_idxs=sorted(closed),
                      n_active=0, n_done=len(done), n_launched=len(launched), n_queue=len(order),
                      active=[], done=[done[k] for k in done])
            atomic_json(a.status, st)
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
                active[tag] = dict(proc=proc, fh=fh, start=time.time(), eff_tlim=eff, idx=t['idx'], entry=t, rdir=rdir)
                launched.add(tag)
                log('launch %s idx=%d seed=%s workers=%s lin=%s sym=%s eff_tlim=%.1f requested=%.1f pid=%d' % (tag, t['idx'], t['seed'], t['workers'], t['lin'], t['sym'], eff, float(t['tlim']), proc.pid))
        if time.time() - last_status > 0.7 or True:
            now2 = time.time()
            st = dict(updated_at=now_iso(), epoch=now2, finished=False, deadline=a.deadline,
                      maxjobs=a.maxjobs, n_active=len(active), n_done=len(done), n_launched=len(launched), n_queue=len(order),
                      closed_idxs=sorted(scan_results()[0]),
                      active=[dict(tag=tag, idx=A['idx'], seed=A['entry'].get('seed'), eff_tlim=A['eff_tlim'], started=time.strftime('%H:%M:%S', time.localtime(A['start'])), elapsed=round(now2 - A['start'], 1)) for tag, A in active.items()],
                      done=[done[k] for k in done if done[k].get('status') != 'SKIPPED_CLOSED'])
            atomic_json(a.status, st)
        if time.time() > a.deadline + 30:
            log('deadline+30 reached: manager exit (active=%d)' % len(active))
            break
        time.sleep(0.3)
    # wait for any remaining children briefly, then final
    atomic_json(a.status, dict(updated_at=now_iso(), epoch=time.time(), finished=True, positive=False,
                               closed_idxs=sorted(scan_results()[0]), n_active=len(active), n_done=len(done), n_launched=len(launched), n_queue=len(order),
                               active=[dict(tag=tag, idx=A['idx']) for tag, A in active.items()], done=[done[k] for k in done]))
    log('manager exit')


if __name__ == '__main__':
    main()
