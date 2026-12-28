"""Parent parallel certifier with per-orbit wall timeout (kills child on timeout)."""
import os, sys, json, time, subprocess, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import load_orbits

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ids', required=True)
    ap.add_argument('--tlim', type=float, default=20.0)
    ap.add_argument('--parallel', type=int, default=6)
    ap.add_argument('--outroot', default=os.path.join(HERE, 'proofs'))
    ap.add_argument('--tag', default='run')
    args = ap.parse_args()
    ids = [int(x) for x in args.ids.split(',')]
    os.makedirs(args.outroot, exist_ok=True)
    pending = list(ids)
    running = {}
    done = {}
    t0 = time.time()
    log = open(os.path.join(args.outroot, f'pool_{args.tag}.log'), 'a')
    def emit(msg):
        print(msg, flush=True); log.write(msg + '\n'); log.flush()
    emit(f'START {time.strftime("%H:%M:%S")} ids={ids} tlim={args.tlim} parallel={args.parallel}')
    while pending or running:
        while pending and len(running) < args.parallel:
            idx = pending.pop(0)
            resfile = os.path.join(args.outroot, f'idx{idx:03d}', 'result.json')
            if os.path.exists(resfile):
                try:
                    r = json.load(open(resfile))
                    if r.get('status') == 'UNSAT_VERIFIED':
                        done[idx] = r
                        emit(f'idx={idx} cached {r["status"]} solve={r.get("solve_time"):.2f} conflicts={r.get("conflicts")}')
                        continue
                except Exception:
                    pass
            cmd = [sys.executable, os.path.join(HERE, 'certify_child.py'), str(idx), str(args.tlim), args.outroot]
            p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            running[idx] = (p, time.time())
        time.sleep(0.1)
        for idx in list(running.keys()):
            p, st = running[idx]
            rc = p.poll()
            if rc is not None:
                out = p.stdout.read()
                elapsed = time.time() - st
                del running[idx]
                resfile = os.path.join(args.outroot, f'idx{idx:03d}', 'result.json')
                if os.path.exists(resfile):
                    r = json.load(open(resfile)); done[idx] = r
                    emit(f'idx={idx} {r["status"]} solve={r.get("solve_time",0):.3f} conflicts={r.get("conflicts")} raw_bytes={r.get("raw_proof_bytes",0)} xz={r.get("xz_bytes",0)} verify={r.get("drat_time",0):.2f}s total={elapsed:.2f}s')
                else:
                    r = dict(idx=idx, status='CHILD_FAILED', rc=rc, output=out[-2000:])
                    done[idx] = r
                    emit(f'idx={idx} CHILD_FAILED rc={rc} out={out[-500:]!r}')
            else:
                resfile = os.path.join(args.outroot, f'idx{idx:03d}', 'result.json')
                stagefile = os.path.join(args.outroot, f'idx{idx:03d}', 'solved.stage.json')
                elapsed = time.time() - st
                # Kill if still solving beyond wall limit (+2s), or if verification
                # itself hangs for more than 600s after solving finished.
                kill = (not os.path.exists(stagefile) and elapsed > args.tlim + 2.0) or \
                       (os.path.exists(stagefile) and elapsed > args.tlim + 600.0)
                if kill and not os.path.exists(resfile):
                    p.kill(); out = p.stdout.read(); del running[idx]
                    r = dict(idx=idx, status='TIMEOUT', wall=time.time() - st,
                             solved_stage=os.path.exists(stagefile))
                    done[idx] = r
                    emit(f'idx={idx} TIMEOUT wall={time.time()-st:.2f}s killed')
    summary = dict(ids=ids, tlim=args.tlim, wall=time.time() - t0, results=[done[i] for i in sorted(done)])
    with open(os.path.join(args.outroot, f'summary_{args.tag}.json'), 'w') as f:
        json.dump(summary, f, indent=1)
    emit(f'END {time.strftime("%H:%M:%S")} wall={time.time()-t0:.1f}s')
    from collections import Counter
    for st, c in Counter(r.get('status') for r in done.values()).items():
        emit(f'{st}: {c} -> {[i for i in sorted(done) if done[i].get("status")==st]}')

if __name__ == '__main__':
    main()
