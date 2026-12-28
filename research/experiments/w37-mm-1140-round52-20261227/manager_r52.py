"""Round51 scheduler: remaining five fixed-MM cases for idx3 (MM 6,8,10,12,14),
actual CP-SAT, single worker, up to 9 concurrent, round51 model
enh2+r47new+r48deep6 + all 1140 line-local identities (incl. MM_MMp_4 x36).

Hard end 19:31:30 JST. Wave 1 (9 slots): seed1 base tlim 1100 for all five
cases + seed2 extra on MM6,8,10,12. Later waves: retries with nominal 780 s
(last wave capped by remaining time), balanced round-robin over unresolved
cases by fewest active jobs / fewest attempts. Any INFEASIBLE marks the case
closed and emits immediately; any FEASIBLE/OPTIMAL is emitted with validated
model data. Each UNKNOWN completion frees its slot for the next seed while
time remains.
"""
import os
import sys
import json
import time
import subprocess
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, 'results')
LOGS = os.path.join(HERE, 'logs')
os.makedirs(RES, exist_ok=True)
os.makedirs(LOGS, exist_ok=True)
NOW = datetime.datetime.now()
HARD = NOW.replace(hour=21, minute=52, second=0, microsecond=0).timestamp()
assert HARD > time.time() + 600
MAXCONC = 9
BASE_TL = 1050.0
RETRY_TL = 700.0
MIN_RETRY = 240.0
CASES = [(3, 6), (3, 8), (3, 10), (3, 12), (3, 14)]
MODE = 'all1140'
log_path = os.path.join(HERE, 'manager.log')


def now_str():
    return datetime.datetime.now().strftime('%H:%M:%S')


def emit(msg):
    line = f'[{now_str()}] {msg}'
    print(line, flush=True)
    with open(log_path, 'a', encoding='utf-8') as f:
        f.write(line + '\n')


def now():
    return time.time()


def make_job(idx, mm, seed, tl, kind):
    tl_r = int(round(tl))
    tag = f'r52_idx{idx}_MM{mm}_s{seed}_{kind}_t{tl_r}'
    return dict(idx=idx, mm=mm, seed=seed, tlim=float(tl_r), nominal=float(tl), kind=kind, tag=tag)


def launch(job):
    logf = open(os.path.join(LOGS, job['tag'] + '.log'), 'w', encoding='utf-8')
    cmd = [sys.executable, '-u', os.path.join(HERE, 'run_case_full.py'), str(job['idx']), str(job['mm']),
           str(job['tlim']), str(job['seed']), job['tag'], '1', MODE, '1']
    p = subprocess.Popen(cmd, cwd=HERE, stdout=logf, stderr=subprocess.STDOUT)
    job['p'] = p
    job['logf'] = logf
    job['start'] = now()
    emit(f"START {job['tag']} idx={job['idx']} MM={job['mm']} seed={job['seed']} kind={job['kind']} tlim={job['tlim']:.0f} pid={p.pid} active={len(active)+1}")


def report(job, wall):
    path = os.path.join(RES, job['tag'] + '.json')
    try:
        r = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        emit(f"ERROR reading {job['tag']}: {e} (exit={job['p'].returncode})")
        return None
    st = r.get('status')
    extra = ''
    if r.get('model'):
        m = r['model']
        extra = (f" MODEL selected={m['selected']} distinct={m.get('selected_distinct')} residual_ok={m['residual_loads_ok']} "
                 f"full_ok={m['full_loads_ok']} known={m['known']} refined_ok={m.get('refined_equalities_ok')} "
                 f"identities_ok={m.get('identity_equalities_ok')} nids={m.get('identity_count')} "
                 f"certified={m.get('certified_load2')} mask={m['mask_hex']} values={m.get('values')}")
    emit(f"DONE {job['tag']} kind={job['kind']} status={st} dt={r.get('dt', 0):.2f} branches={r.get('branches')} conflicts={r.get('conflicts')} deterministic_time={r.get('deterministic_time')} wall={wall:.1f}{extra}")
    if st in ('FEASIBLE', 'OPTIMAL'):
        emit(f"*** FEASIBLE_MODEL {job['tag']} status={st} certified={r['model'].get('certified_load2')} "
             f"residual_loads_ok={r['model']['residual_loads_ok']} full_loads_ok={r['model']['full_loads_ok']} "
             f"known={r['model']['known']} nids={r['model'].get('identity_count')} mask={r['model']['mask_hex']}")
    if st == 'INFEASIBLE':
        emit(f"*** CLOSED_INFEASIBLE {job['tag']} idx={job['idx']} MM={job['mm']} seed={job['seed']} kind={job['kind']} "
             f"dt={r.get('dt')} solve_dt={r.get('solve_dt')} branches={r.get('branches')} conflicts={r.get('conflicts')} deterministic_time={r.get('deterministic_time')}")
    return r


active = []
base_specs = []
for idx, mm in CASES:
    base_specs.append(dict(idx=idx, mm=mm, seed=1, kind='base', nominal=BASE_TL))
# first-wave extras: seed2 on MM6,8,10,12 (keeps 9 concurrent workers busy from t=0)
for idx, mm in [(3, 6), (3, 8), (3, 10), (3, 12)]:
    base_specs.append(dict(idx=idx, mm=mm, seed=2, kind='base', nominal=BASE_TL))
assert len(base_specs) == 9
next_seed = {(idx, mm): 3 for idx, mm in CASES}
attempts = {(idx, mm): [] for idx, mm in CASES}
closed = set()
rr = 0
results = {}
emit(f'MANAGER start round51 model={MODE} hard_end={datetime.datetime.fromtimestamp(HARD).strftime("%H:%M:%S")} maxconc={MAXCONC} base_tl={BASE_TL:.0f} retry_tl={RETRY_TL:.0f} min_retry={MIN_RETRY:.0f} cases={CASES}')


def pick_retry_spec(remain):
    """Pick next retry: unresolved cases, fewest active jobs then fewest attempts, round-robin."""
    global rr
    others = [c for c in CASES if c not in closed]
    if not others:
        return None
    nominal = RETRY_TL
    tl = min(nominal, remain - 20.0)
    if tl < MIN_RETRY:
        return None
    nact = {c: sum(1 for j in active if (j['idx'], j['mm']) == c) for c in others}
    minact = min(nact.values())
    cand = [c for c in others if nact[c] == minact]
    minatt = min(len(attempts[c]) for c in cand)
    cand = [c for c in cand if len(attempts[c]) == minatt]
    c = cand[rr % len(cand)]
    rr = (rr + 1) % max(1, len(cand))
    return dict(idx=c[0], mm=c[1], seed=next_seed[c], kind='retry', nominal=nominal, tl=tl)


while True:
    t = now()
    for job in list(active):
        rc = job['p'].poll()
        if rc is not None:
            wall = t - job['start']
            job['logf'].close()
            active.remove(job)
            r = report(job, wall)
            key = (job['idx'], job['mm'])
            attempts[key].append(job['tag'])
            if r is not None:
                results[job['tag']] = r
                st = r.get('status')
                if st in ('INFEASIBLE', 'FEASIBLE', 'OPTIMAL'):
                    closed.add(key)
                else:
                    pass
            else:
                next_seed[key] = next_seed.get(key, 3) + 1
    while len(active) < MAXCONC:
        remain = HARD - now()
        if base_specs:
            spec = base_specs.pop(0)
            nominal = BASE_TL
            tl = min(nominal, remain - 20.0)
            if tl < 60.0:
                emit(f"SKIP base idx={spec['idx']} MM={spec['mm']} remaining={remain:.0f}s tl={tl:.0f}<60")
                continue
            spec['nominal'] = nominal
            spec['tl'] = tl
        else:
            spec = pick_retry_spec(remain)
            if spec is None:
                break
        job = make_job(spec['idx'], spec['mm'], spec['seed'], spec['tl'], spec['kind'])
        next_seed[(spec['idx'], spec['mm'])] = spec['seed'] + 1
        launch(job)
        active.append(job)
    if not active and not base_specs:
        remain = HARD - now()
        if remain < MIN_RETRY + 20.0 or all(c in closed for c in CASES):
            break
    time.sleep(0.5)

out = dict(generated=datetime.datetime.now().isoformat(timespec='seconds'),
           hard_end=datetime.datetime.fromtimestamp(HARD).strftime('%H:%M:%S'),
           model=MODE, workers_per_run=1,
           manager_hours=dict(BASE_TL=BASE_TL, RETRY_TL=RETRY_TL, MIN_RETRY=MIN_RETRY, MAXCONC=MAXCONC),
           closed=[f'idx{k[0]}_MM{k[1]}' for k in sorted(closed)],
           attempts={f'idx{k[0]}_MM{k[1]}': v for k, v in attempts.items()}, results=results)
with open(os.path.join(HERE, 'manager_summary.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
emit(f'MANAGER DONE results={len(results)} base_left={len(base_specs)} active_left={len(active)} closed={sorted(closed)}')
