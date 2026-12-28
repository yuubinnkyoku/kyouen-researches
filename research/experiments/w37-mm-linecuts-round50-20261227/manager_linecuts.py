"""Round50 scheduler: remaining six fixed-MM cases, actual CP-SAT, integrated
enh2+r47new+r48deep6+linecuts36 model, single worker, up to 9 concurrent.

Base: idx3 MM6,8,10,12,14 seed1 tlim=2200; idx15 MM7 seeds1,2,3 tlim=2200.
The ninth slot runs short-seed retries for idx15 MM7 (seeds4,5,...) so that
idx15 MM7 gets many independent seeds before the hard end; if idx15 MM7 closes,
free slots are redirected to alternate seeds for the remaining idx3 cases.
Each UNKNOWN completion immediately schedules the next seed for that case while
time remains before the hard end (18:14:00 JST).
"""
import os, sys, json, time, subprocess, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, 'results'); LOGS = os.path.join(HERE, 'logs')
os.makedirs(RES, exist_ok=True); os.makedirs(LOGS, exist_ok=True)
NOW = datetime.datetime.now()
HARD = NOW.replace(hour=18, minute=14, second=0, microsecond=0).timestamp()
MAXCONC = 9
BASE_TL = 2200.0
RETRY_TL = 650.0
MIN_RETRY = 240.0
CASES = [(3, 6), (3, 8), (3, 10), (3, 12), (3, 14), (15, 7)]
IDX15 = (15, 7)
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
    tag = f'r50_idx{idx}_MM{mm}_s{seed}_{kind}_t{tl_r}'
    return dict(idx=idx, mm=mm, seed=seed, tlim=float(tl_r), nominal=float(tl), kind=kind, tag=tag)


def launch(job):
    logf = open(os.path.join(LOGS, job['tag'] + '.log'), 'w', encoding='utf-8')
    cmd = [sys.executable, '-u', os.path.join(HERE, 'run_case.py'), str(job['idx']), str(job['mm']),
           str(job['tlim']), str(job['seed']), job['tag'], '1', 'enh2+r47new+r48deep6+linecuts36', '1']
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
        extra = (f" MODEL selected={m['selected']} distinct={m.get('selected_distinct')} residual_ok={m['residual_loads_ok']} "
                 f"full_ok={m['full_loads_ok']} known={m['known']} refined_ok={m.get('refined_equalities_ok')} "
                 f"linecut_ok={m.get('linecut_equalities_ok')} mask={m['mask_hex']} values={m.get('values')}")
    emit(f"DONE {job['tag']} kind={job['kind']} status={st} dt={r.get('dt', 0):.2f} branches={r.get('branches')} conflicts={r.get('conflicts')} wall={wall:.1f}{extra}")
    if st in ('FEASIBLE', 'OPTIMAL'):
        emit(f"*** FEASIBLE_MODEL {job['tag']} status={st} residual_loads_ok={r['model']['residual_loads_ok']} "
             f"full_loads_ok={r['model']['full_loads_ok']} known={r['model']['known']} selected={r['model']['selected']} mask={r['model']['mask_hex']}")
    if st == 'INFEASIBLE':
        emit(f"*** CLOSED_INFEASIBLE {job['tag']} idx={job['idx']} MM={job['mm']} seed={job['seed']} kind={job['kind']} "
             f"dt={r.get('dt')} solve_dt={r.get('solve_dt')} branches={r.get('branches')} conflicts={r.get('conflicts')} deterministic_time={r.get('deterministic_time')}")
    return r


active = []
# base specs: five idx3 cases seed1 tlim2200, then idx15 MM7 seeds1,2,3 tlim2200
base_specs = [dict(idx=idx, mm=mm, seed=1, kind='base', nominal=BASE_TL) for idx, mm in CASES if (idx, mm) != IDX15]
base_specs += [dict(idx=15, mm=7, seed=s, kind='base', nominal=BASE_TL) for s in (1, 2, 3)]
next_seed = {(idx, mm): (4 if (idx, mm) == IDX15 else 2) for idx, mm in CASES}
attempts = {(idx, mm): [] for idx, mm in CASES}
closed = set()   # INFEASIBLE or FEASIBLE/OPTIMAL
rr = 0
results = {}
emit(f'MANAGER start round50 integrated enh2+r47new+r48deep6+linecuts36 hard_end={datetime.datetime.fromtimestamp(HARD).strftime("%H:%M:%S")} maxconc={MAXCONC} base_tl={BASE_TL:.0f} retry_tl={RETRY_TL:.0f} cases={CASES}')


def pick_retry_spec(remain):
    """Pick next retry spec: idx15 MM7 gets every free slot while unresolved; otherwise round-robin over other unresolved cases."""
    global rr
    if IDX15 not in closed:
        # always feed idx15 MM7 when no base spec remains and a slot is free
        nominal = RETRY_TL
        tl = min(nominal, remain - 15.0)
        if tl < MIN_RETRY:
            return None
        seed = next_seed[IDX15]
        return dict(idx=15, mm=7, seed=seed, kind='retry', nominal=nominal, tl=tl)
    others = [c for c in CASES if c != IDX15 and c not in closed]
    if not others:
        return None
    # prefer the unresolved case with fewest active jobs, round-robin tie-break
    for k in range(len(others)):
        c = others[(rr + k) % len(others)]
        if sum(1 for j in active if (j['idx'], j['mm']) == c) == 0:
            rr = (rr + k + 1) % len(others)
            nominal = BASE_TL if remain >= BASE_TL + 30.0 else RETRY_TL
            tl = min(nominal, remain - 15.0)
            if tl < MIN_RETRY:
                return None
            return dict(idx=c[0], mm=c[1], seed=next_seed[c], kind='retry', nominal=nominal, tl=tl)
    # all others have an active job; fill spare slot with a short retry on first unresolved other
    c = others[rr % len(others)]; rr = (rr + 1) % len(others)
    tl = min(RETRY_TL, remain - 15.0)
    if tl < MIN_RETRY:
        return None
    return dict(idx=c[0], mm=c[1], seed=next_seed[c], kind='retry', nominal=RETRY_TL, tl=tl)


while True:
    t = now()
    for job in list(active):
        rc = job['p'].poll()
        if rc is not None:
            wall = t - job['start']
            job['logf'].close(); active.remove(job)
            r = report(job, wall)
            key = (job['idx'], job['mm'])
            attempts[key].append(job['tag'])
            if r is not None:
                results[job['tag']] = r
                st = r.get('status')
                if st in ('INFEASIBLE',):
                    closed.add(key)
                elif st in ('FEASIBLE', 'OPTIMAL'):
                    closed.add(key)
                else:
                    # UNKNOWN (or unexpected status): next attempt for this case gets next seed
                    pass
            else:
                # crashed/missing result: skip this seed on the next attempt
                next_seed[key] = next_seed.get(key, 2) + 1
    while len(active) < MAXCONC:
        remain = HARD - now()
        if base_specs:
            spec = base_specs.pop(0); nominal = BASE_TL
            tl = min(nominal, remain - 15.0)
            if tl < 60.0:
                emit(f"SKIP base idx={spec['idx']} MM={spec['mm']} remaining={remain:.0f}s tl={tl:.0f}<60")
                continue
            spec['nominal'] = nominal; spec['tl'] = tl
        else:
            spec = pick_retry_spec(remain)
            if spec is None:
                break
        job = make_job(spec['idx'], spec['mm'], spec['seed'], spec['tl'], spec['kind'])
        # consume this seed now
        next_seed[(spec['idx'], spec['mm'])] = spec['seed'] + 1
        launch(job); active.append(job)
    if not active and not base_specs:
        remain = HARD - now()
        if remain < MIN_RETRY + 15.0 or all(c in closed for c in CASES):
            break
    time.sleep(0.5)

out = dict(generated=datetime.datetime.now().isoformat(timespec='seconds'),
           hard_end=datetime.datetime.fromtimestamp(HARD).strftime('%H:%M:%S'),
           cuts='enh2+r47new+r48deep6+linecuts36', workers_per_run=1,
           manager_hours=dict(BASE_TL=BASE_TL, RETRY_TL=RETRY_TL, MIN_RETRY=MIN_RETRY, MAXCONC=MAXCONC),
           closed=[f'idx{k[0]}_MM{k[1]}' for k in sorted(closed)],
           attempts={f'idx{k[0]}_MM{k[1]}': v for k, v in attempts.items()}, results=results)
with open(os.path.join(HERE, 'manager_summary.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
emit(f'MANAGER DONE results={len(results)} base_left={len(base_specs)} active_left={len(active)} closed={sorted(closed)}')
