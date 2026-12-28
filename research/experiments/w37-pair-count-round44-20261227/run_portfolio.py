"""Launch several external-timeout solve_block.py processes concurrently.

Each job is a tuple solver,label,phase,blockmode,proof. Kills pid tree on timeout
(Windows taskkill /T) and records status. Usage:
 python run_portfolio.py --idx 57 --tlim 120 --jobs "cadical195:plain:none:allvars:1;..." --tag idx57a
"""
import os, sys, time, json, argparse, subprocess, shlex

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
ap = argparse.ArgumentParser()
ap.add_argument('--idx', type=int, required=True)
ap.add_argument('--tlim', type=float, default=120)
ap.add_argument('--jobs', required=True)
ap.add_argument('--tag', default='')
ap.add_argument('--outdir', default='')
args = ap.parse_args()
outdir = args.outdir or os.path.join(HERE, 'runs', args.tag or ('idx%d' % args.idx))
os.makedirs(outdir, exist_ok=True)
procs = []
t0 = time.time()
for spec in args.jobs.split(';'):
    if not spec.strip():
        continue
    parts = spec.split(':')
    solver = parts[0]
    label = parts[1] if len(parts) > 1 else solver
    phase = parts[2] if len(parts) > 2 else 'none'
    blockmode = parts[3] if len(parts) > 3 else 'allvars'
    proof = len(parts) > 4 and parts[4] == '1'
    opt = parts[5] if len(parts) > 5 else ''
    prefix = os.path.join(outdir, f'idx{args.idx}_{label}')
    logpath = prefix + '.log'
    cmd = [sys.executable, os.path.join(HERE, 'solve_block.py'), '--idx', str(args.idx), '--solver', solver,
           '--tlim', '0', '--label', label, '--phase', phase, '--block-mode', blockmode, '--out', prefix]
    if proof:
        cmd.append('--proof')
    if opt:
        cmd += ['--opt', opt]
    log = open(logpath, 'w', encoding='utf-8')
    p = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, cwd=ROOT)
    procs.append(dict(solver=solver, label=label, phase=phase, blockmode=blockmode, proof=proof, opt=opt, p=p, log=log, logpath=logpath, prefix=prefix))
    print('[launch]', solver, label, 'pid', p.pid, flush=True)
status = {}
while any(x['p'].poll() is None for x in procs):
    elapsed = time.time() - t0
    if elapsed > args.tlim:
        for x in procs:
            if x['p'].poll() is None:
                subprocess.run(['taskkill', '/F', '/T', '/PID', str(x['p'].pid)], capture_output=True)
                status[x['label']] = 'EXTERNAL_TIMEOUT'
        break
    time.sleep(0.2)
for x in procs:
    try:
        rc = x['p'].wait(timeout=5)
    except Exception:
        rc = None
    x['log'].close()
    if x['label'] not in status:
        status[x['label']] = ('EXIT_%s' % rc)
    print('[done]', x['label'], status[x['label']], 'elapsed', round(time.time() - t0, 1), flush=True)
summary = dict(idx=args.idx, tlim=args.tlim, wall=round(time.time() - t0, 2), results=status)
open(os.path.join(outdir, 'portfolio.json'), 'w').write(json.dumps(summary, indent=1))
print('PORTFOLIO ' + json.dumps(summary), flush=True)
