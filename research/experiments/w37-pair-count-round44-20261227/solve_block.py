"""Fixed-P known-model blocking solver with portfolio options and proof logging.

Usage:
  python solve_block.py --idx 57 --solver cadical195 --tlim 600 --proof [--out prefix]
Builds residual CNF + 12 fixed-P unit clauses + for each known model of P one
blocking clause negating all 96 selected variables. Solves, validates SAT models
against independent geometry/raw CNF/units, and on UNSAT writes CNF + DRAT proof
(additions-only and full), then runs drat-trim.
"""
import os, sys, time, json, argparse, hashlib, lzma, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import numpy as np
from pysat.solvers import Solver

ap = argparse.ArgumentParser()
ap.add_argument('--idx', type=int, required=True)
ap.add_argument('--solver', default='cadical195')
ap.add_argument('--tlim', type=float, default=600)
ap.add_argument('--out', default='')
ap.add_argument('--proof', action='store_true')
ap.add_argument('--block-mode', default='allvars', choices=['allvars', 'singneut', 'blocksonly'])
ap.add_argument('--label', default='')
ap.add_argument('--phase', default='none', choices=['none', 'known', 'negknown'])
ap.add_argument('--fix-known', type=int, default=-1)
ap.add_argument('--opt', default='')
args = ap.parse_args()

OUT = os.path.join(ROOT, 'scratch', 'pair-count-round44')
I = load_instance()
rows = {r['idx']: r for r in read_census_table()}
r = rows[args.idx]
pm = r['rep_mask']
X = np.load(os.path.join(OUT, 'known_X.npy'))
pms = np.load(os.path.join(OUT, 'known_pms.npy'))
known_idx = np.where(pms == pm)[0].tolist()
assert len(known_idx) == r['count'], (len(known_idx), r['count'])
labels = [lab for lab, _ in load_known_masks()]

base = [list(c) for c in I['clauses']]
units = []
for i, v in enumerate(I['pair_vars']):
    lit = (v + 1) if ((pm >> i) & 1) else -(v + 1)
    units.append([lit])
svs = set(I['sing_vars']); nvs = set(I['neut_vars'])
block_of = {}
for k, i in enumerate(known_idx):
    sel = np.nonzero(X[i])[0].tolist()
    block_of[k] = tuple(j for j in sel if j in svs)
if args.fix_known >= 0:
    # Fix ALL variables to known completion fix_known; block all known neutral
    # completions sharing the same singleton block (including the fixed model).
    target_sel = set(np.nonzero(X[known_idx[args.fix_known]])[0].tolist())
    # Fix pair + EVERY singleton variable (selected true, others false); leave
    # all 216 neutral variables free and block known neutral completions.
    units = [[(j + 1) if j in target_sel else -(j + 1)] for j in range(372) if j not in nvs]
    target_block = block_of[args.fix_known]
    siblings = [k for k in range(len(known_idx)) if block_of[k] == target_block]
    blocks = []
    for k in siblings:
        i = known_idx[k]
        neuts = [j for j in np.nonzero(X[i])[0].tolist() if j in nvs]
        blocks.append([-(j + 1) for j in neuts])
    expected_here = len(siblings)
    print(f'[fixed-known] fix_known={args.fix_known} siblings={siblings} labels={[labels[known_idx[k]] for k in siblings]} expected_neutral_completions={expected_here}', flush=True)
else:
    expected_here = r['count']
    blocks = []
    for i in known_idx:
        sel = np.nonzero(X[i])[0].tolist()
        if args.block_mode == 'singneut':
            sel = [j for j in sel if j in svs or j in nvs]
        elif args.block_mode == 'blocksonly':
            sel = [j for j in sel if j in svs]
        blocks.append([-(j + 1) for j in sel])
clauses = base + units + blocks
nv = 372
cnf_text = 'p cnf %d %d\n' % (nv, len(clauses)) + '\n'.join(' '.join(map(str, c)) + ' 0' for c in clauses) + '\n'
cnf_sha = hashlib.sha256(cnf_text.encode()).hexdigest()
print(f'[setup] idx={args.idx} solver={args.solver} expected={expected_here} known={len(known_idx)} base={len(base)} units={len(units)} blocks={len(blocks)} fix_known={args.fix_known} block_mode={args.block_mode} cnf_sha={cnf_sha}', flush=True)

phase = []
if args.phase != 'none':
    i0 = known_idx[0]
    sel0 = np.nonzero(X[i0])[0].tolist()
    if args.phase == 'known':
        phase = [j + 1 for j in sel0]
    else:
        phase = [-(j + 1) for j in range(372) if (X[i0, j] == 0)]
        # ensure every var has a phase: positive for selected, negative otherwise
        phase = [(j + 1) if j in sel0 else -(j + 1) for j in range(372)]

t0 = time.time()
s = Solver(name=args.solver, bootstrap_with=clauses, with_proof=args.proof)
if args.opt:
    opts = {}
    for kv in args.opt.split(','):
        k, v = kv.split('=')
        opts[k] = int(v)
    try:
        s.configure(opts)
        print('[configure]', opts, flush=True)
    except Exception as e:
        print('[configure failed]', opts, repr(e), flush=True)
res = None
model = None
timedout = False
# incremental polling with interrupt has overhead; for first pass run with no interrupt
# optional time-limited via solve_limited assumptions? use separate watchdog process timeout externally.
try:
    if args.phase != 'none':
        s.set_phases(phase)
    # Use interrupt-based timeout if available via helper thread
    import threading
    timer = None
    fired = {'v': False}
    if args.tlim and args.tlim > 0:
        def fire():
            fired['v'] = True
            try: s.interrupt()
            except Exception as e: print('interrupt failed', e, flush=True)
        timer = threading.Timer(args.tlim, fire)
        timer.daemon = True
        timer.start()
    if args.tlim and args.tlim > 0:
        sat = s.solve_limited(expect_interrupt=True)
    else:
        sat = s.solve()
    if timer is not None:
        timer.cancel()
    if fired['v'] and sat is None:
        timedout = True
    res = sat
    if sat is True:
        model = s.get_model()
except Exception as e:
    print('[exception]', repr(e), flush=True)
elapsed = time.time() - t0
stats = {}
try:
    stats = s.accum_stats()
except Exception:
    pass
print(f'[result] idx={args.idx} solver={args.solver} sat={res} timedout={timedout} elapsed={elapsed:.3f} stats={stats}', flush=True)

out_prefix = args.out or os.path.join(OUT, f'run_idx{args.idx}_{args.solver}_{args.label or "plain"}')
result = dict(idx=args.idx, solver=args.solver, p=pm, expected=expected_here, known_count=len(known_idx),
              sat=res, timedout=timedout, elapsed=elapsed, stats=stats, cnf_sha256=cnf_sha, cnf_clauses=len(clauses),
              phase=args.phase, block_mode=args.block_mode, label=args.label, fix_known=args.fix_known)

if res is True and model is not None:
    sel = sorted(j for j in range(372) if model[j] > 0)
    ok, why = check_model(I, sel)
    pm2 = p_of_sel(I, sel)
    knownset = set(tuple(int(j) for j in np.nonzero(X[i])[0]) for i in known_idx)
    is_known = tuple(sel) in knownset
    result.update(model_valid=ok, model_why=why, model_p=pm2, model_is_known=is_known,
                  model_vars=sel, model_selected_candidates=[I['cand'][j] for j in sel], model_full_mask_hex=hex(sum(1 << I['cand'][j] for j in sel))[2:])
    print(f'[SAT] valid={ok} why={why} p_matches={pm2==pm} is_known={is_known}', flush=True)
    json.dump(result, open(out_prefix + '.json', 'w'), indent=1)
    if not is_known and ok:
        print('EXCESS_WITNESS ' + json.dumps(result), flush=True)
        open(out_prefix + '.EXCESS.json', 'w').write(json.dumps(result, indent=1))
    try: s.delete()
    except Exception: pass
    sys.exit(0)
elif res is False:
    result['status'] = 'UNSAT'
    print(f'[UNSAT] idx={args.idx} solver={args.solver} elapsed={elapsed:.3f}', flush=True)
    if args.proof:
        proof = s.get_proof()
        assert isinstance(proof, list) and len(proof) > 0
        add_lines = [l for l in proof if not l.startswith('d ')]
        del_lines = [l for l in proof if l.startswith('d ')]
        assert add_lines and add_lines[-1] == '0', add_lines[-5:]
        result.update(proof_total_lines=len(proof), proof_add_lines=len(add_lines), proof_del_lines=len(del_lines))
        cnf_path = out_prefix + '.cnf'
        add_path = out_prefix + '.additions.drat'
        full_path = out_prefix + '.full.drat'
        open(cnf_path, 'w', encoding='ascii').write(cnf_text)
        add_bytes = ('\n'.join(add_lines) + '\n').encode('ascii')
        full_bytes = ('\n'.join(proof) + '\n').encode('ascii')
        open(add_path, 'wb').write(add_bytes)
        open(full_path, 'wb').write(full_bytes)
        result.update(cnf_path=os.path.basename(cnf_path), cnf_bytes=len(cnf_text.encode()),
                      additions_bytes=len(add_bytes), additions_sha256=hashlib.sha256(add_bytes).hexdigest(),
                      additions_lines=len(add_lines), full_bytes=len(full_bytes), full_sha256=hashlib.sha256(full_bytes).hexdigest())
        # xz compress full proof
        open(full_path + '.xz', 'wb').write(lzma.compress(full_bytes, preset=6))
        # additions is the chosen deletion-free proof per round42 experience
        chosen = add_path
        drat_exe = os.path.join(OUT, 'drat-trim.exe')
        try:
            p = subprocess.run([drat_exe, cnf_path, chosen], capture_output=True, text=True, timeout=180)
            result['drat_exit'] = p.returncode
            result['drat_stdout_tail'] = '\n'.join(p.stdout.splitlines()[-15:])
            result['drat_status'] = 'VERIFIED' if ('s VERIFIED' in p.stdout and p.returncode == 0) else 'NOT_VERIFIED'
            print('[drat] status=%s exit=%s\n%s' % (result['drat_status'], p.returncode, result['drat_stdout_tail']), flush=True)
        except Exception as e:
            result['drat_status'] = 'ERROR:' + repr(e)
        if result.get('drat_status') != 'VERIFIED' and len(del_lines) > 0:
            chosen = full_path
            try:
                p = subprocess.run([drat_exe, cnf_path, chosen], capture_output=True, text=True, timeout=180)
                result['drat_full_exit'] = p.returncode
                result['drat_full_stdout_tail'] = '\n'.join(p.stdout.splitlines()[-10:])
                result['drat_full_status'] = 'VERIFIED' if ('s VERIFIED' in p.stdout and p.returncode == 0) else 'NOT_VERIFIED'
                print('[drat full] status=%s exit=%s' % (result['drat_full_status'], p.returncode), flush=True)
            except Exception as e:
                result['drat_full_status'] = 'ERROR:' + repr(e)
    json.dump(result, open(out_prefix + '.json', 'w'), indent=1)
    try: s.delete()
    except Exception: pass
    sys.exit(0)
else:
    result['status'] = 'TIMEOUT' if timedout else 'UNKNOWN'
    print(f'[TIMEOUT/UNKNOWN] idx={args.idx} solver={args.solver} elapsed={elapsed:.3f}', flush=True)
    json.dump(result, open(out_prefix + '.json', 'w'), indent=1)
    try: s.delete()
    except Exception: pass
    sys.exit(2)
