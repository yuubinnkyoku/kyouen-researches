"""Round49 scheduler: 9 remaining fixed-MM cases, actual CP-SAT, integrated
enh2+r47new+r48deep6 model, single worker seed1 baselines tlim=1700s launched
concurrently; any UNKNOWN is retried with alternate seeds while time remains
before the hard end.  Immediately logs closures / feasible models.
"""
import os, sys, json, time, subprocess, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, 'results'); LOGS = os.path.join(HERE, 'logs')
os.makedirs(RES, exist_ok=True); os.makedirs(LOGS, exist_ok=True)
HARD = datetime.datetime.now().replace(hour=16, minute=3, second=0, microsecond=0).timestamp()
MAXCONC = 9
BASE_TL = 1700.0
RETRY_TL = 600.0
MIN_RETRY = 240.0
CASES = [(3, 4), (3, 6), (3, 8), (3, 10), (3, 12), (3, 14), (15, 7), (15, 9), (15, 13)]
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
    tag = f'r49_idx{idx}_MM{mm}_s{seed}_{kind}_t{tl_r}'
    return dict(idx=idx, mm=mm, seed=seed, tlim=float(tl_r), nominal=float(tl), kind=kind, tag=tag)


def launch(job):
    logf = open(os.path.join(LOGS, job['tag'] + '.log'), 'w', encoding='utf-8')
    cmd = [sys.executable, '-u', os.path.join(HERE, 'run_case.py'), str(job['idx']), str(job['mm']),
           str(job['tlim']), str(job['seed']), job['tag'], '1', 'enh2+r47new+r48deep6', '1']
    p = subprocess.Popen(cmd, cwd=HERE, stdout=logf, stderr=subprocess.STDOUT)
    job['p'] = p; job['logf'] = logf; job['start'] = now()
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
        extra = f" MODEL selected={m['selected']} residual_ok={m['residual_loads_ok']} full_ok={m['full_loads_ok']} known={m['known']} refined_ok={m.get('refined_equalities_ok')} mask={m['mask_hex']} values={m.get('values')}"
    emit(f"DONE {job['tag']} kind={job['kind']} status={st} dt={r.get('dt', 0):.2f} branches={r.get('branches')} conflicts={r.get('conflicts')} wall={wall:.1f}{extra}")
    if st in ('FEASIBLE', 'OPTIMAL'):
        emit(f"*** FEASIBLE_MODEL {job['tag']} status={st} residual_loads_ok={r['model']['residual_loads_ok']} full_loads_ok={r['model']['full_loads_ok']} known={r['model']['known']} selected={r['model']['selected']} mask={r['model']['mask_hex']}")
    if st == 'INFEASIBLE':
        emit(f"*** CLOSED_INFEASIBLE {job['tag']} idx={job['idx']} MM={job['mm']} seed={job['seed']} kind={job['kind']} dt={r.get('dt')} branches={r.get('branches')} conflicts={r.get('conflicts')}")
    return r


active = []
base_specs = [dict(idx=idx, mm=mm, seed=1, kind='base', nominal=BASE_TL) for idx, mm in CASES]
retry_specs = []
next_seed = {(idx, mm): 2 for idx, mm in CASES}
attempts = {(idx, mm): [] for idx, mm in CASES}
results = {}
emit(f'MANAGER start round49 integrated enh2+r47new+r48deep6 hard_end={datetime.datetime.fromtimestamp(HARD).strftime("%H:%M:%S")} maxconc={MAXCONC} base_tl={BASE_TL:.0f} retry_tl={RETRY_TL:.0f} cases={CASES}')

while True:
    t = now()
    for job in list(active):
        rc = job['p'].poll()
        if rc is not None:
            wall = t - job['start']
            job['logf'].close(); active.remove(job)
            r = report(job, wall)
            key = (job['idx'], job['mm'])
            if r is not None:
                attempts[key].append(job['tag'])
                results[job['tag']] = r
                if r.get('status') == 'UNKNOWN':
                    seed = next_seed[key]; next_seed[key] = seed + 1
                    retry_specs.append(dict(idx=job['idx'], mm=job['mm'], seed=seed, kind='retry', nominal=RETRY_TL))
            else:
                seed = next_seed[key]; next_seed[key] = seed + 1
                retry_specs.append(dict(idx=job['idx'], mm=job['mm'], seed=seed, kind='retry', nominal=RETRY_TL))
    while len(active) < MAXCONC and (base_specs or retry_specs):
        remain = HARD - now()
        if base_specs:
            spec = base_specs.pop(0); cap = BASE_TL
        else:
            spec = retry_specs.pop(0); cap = RETRY_TL
        tl = min(cap, remain - 20.0)
        if tl < MIN_RETRY and spec['kind'] == 'retry':
            emit(f"SKIP retry idx={spec['idx']} MM={spec['mm']} seed={spec['seed']} remaining={remain:.0f}s tl={tl:.0f}<{MIN_RETRY:.0f}")
            continue
        if tl < 60.0 and spec['kind'] == 'base':
            emit(f"SKIP base idx={spec['idx']} MM={spec['mm']} remaining={remain:.0f}s tl={tl:.0f}<60")
            continue
        job = make_job(spec['idx'], spec['mm'], spec['seed'], tl, spec['kind'])
        launch(job); active.append(job)
    if not active and not base_specs and not retry_specs:
        break
    time.sleep(0.5)

out = dict(generated=datetime.datetime.now().isoformat(timespec='seconds'),
           hard_end=datetime.datetime.fromtimestamp(HARD).strftime('%H:%M:%S'),
           cuts='enh2+r47new+r48deep6', workers_per_run=1,
           manager_hours=dict(BASE_TL=BASE_TL, RETRY_TL=RETRY_TL, MIN_RETRY=MIN_RETRY, MAXCONC=MAXCONC),
           attempts={f'idx{k[0]}_MM{k[1]}': v for k, v in attempts.items()}, results=results)
with open(os.path.join(HERE, 'manager_summary.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
emit(f'MANAGER DONE results={len(results)} base_left={len(base_specs)} retry_left={len(retry_specs)}')
