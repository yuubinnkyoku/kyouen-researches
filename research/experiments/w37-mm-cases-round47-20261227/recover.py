"""Recovery scheduler after original manager's status.json os.replace PermissionError.

Original manager died 13:11:55 after launching 8 run_case children; they keep
running as orphans. This scheduler tracks those existing PIDs plus launches the
queued alternate-seed retries when a slot is free, until hard end 13:34.
"""
import os, sys, json, time, subprocess, datetime, ctypes
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, 'results'); LOGS = os.path.join(HERE, 'logs')
os.makedirs(LOGS, exist_ok=True)
hard = datetime.datetime.now().replace(hour=13, minute=34, second=0, microsecond=0)
HARD = hard.timestamp()
k32 = ctypes.windll.kernel32
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000


def alive(pid):
    h = k32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, int(pid))
    if h:
        k32.CloseHandle(h); return True
    return False


def now_str(): return datetime.datetime.now().strftime('%H:%M:%S')
def emit(msg):
    line = f'[{now_str()}] {msg}'
    print(line, flush=True)
    with open(os.path.join(HERE, 'recovery.log'), 'a', encoding='utf-8') as f:
        f.write(line + '\n')


EXISTING = {
    400: 'r47_idx15_MM9_s1_t1150',
    2604: 'r47_idx3_MM8_s1_t1150',
    6540: 'r47_idx3_MM10_s1_t1150',
    19688: 'r47_idx3_MM4_s3_retry_t900',
    21688: 'r47_idx3_MM14_s2_retry_t900',
}
PENDING = [
    dict(idx=15, mm=13, seed=3, tag='r47_idx15_MM13_s3_retry_t900', tlim=900),
    dict(idx=3, mm=12, seed=3, tag='r47_idx3_MM12_s3_retry_t900', tlim=900),
    dict(idx=3, mm=6, seed=4, tag='r47_idx3_MM6_s4_retry_t900', tlim=900),
    dict(idx=15, mm=7, seed=2, tag='r47_idx15_MM7_s2_retry_t900', tlim=900),
]
own = []
seen_existing = set()
done = []


def report(tag, dt):
    try:
        r = json.load(open(os.path.join(RES, tag + '.json'), encoding='utf-8'))
        m = r.get('model')
        extra = ''
        if m:
            extra = f" MODEL selected={m['selected']} residual_ok={m['residual_loads_ok']} full_ok={m['full_loads_ok']} known={m['known']} mask={m['mask_hex']}"
        emit(f"DONE {tag} status={r.get('status')} dt={r.get('dt', 0):.2f} branches={r.get('branches')} conflicts={r.get('conflicts')}{extra}")
    except Exception as e:
        emit(f"ERROR reading {tag}: {e}")


while True:
    now = time.time()
    # own children
    for c in list(own):
        rc = c['p'].poll()
        if rc is not None:
            c['logf'].close(); own.remove(c); report(c['job']['tag'], now - c['start'])
    # existing orphans
    for pid, tag in list(EXISTING.items()):
        if pid in seen_existing:
            continue
        if not alive(pid):
            seen_existing.add(pid); report(tag, 0)
    existing_alive = sum(1 for pid in EXISTING if pid not in seen_existing and alive(pid))
    pending_left = len(PENDING)
    if not own and not existing_alive and pending_left == 0:
        break
    while pending_left and len(own) + existing_alive < 8:
        remain = HARD - time.time()
        if remain - 25 < 575:
            emit(f"SKIP pending {PENDING[0]['tag']} remaining={remain:.0f}s (existing_alive={existing_alive}, own={len(own)})")
            PENDING.pop(0); pending_left = len(PENDING); continue
        job = PENDING.pop(0); pending_left = len(PENDING)
        tl = min(job['tlim'], max(60.0, remain - 20.0))
        logf = open(os.path.join(LOGS, job['tag'] + '.log'), 'w', encoding='utf-8')
        cmd = [sys.executable, os.path.join(HERE, 'run_case.py'), str(job['idx']), str(job['mm']), str(tl), '1', str(job['seed']), job['tag'], 'enh2', '1']
        p = subprocess.Popen(cmd, cwd=HERE, stdout=logf, stderr=subprocess.STDOUT)
        own.append(dict(job=job, p=p, start=time.time(), logf=logf))
        emit(f"START {job['tag']} idx={job['idx']} MM={job['mm']} seed={job['seed']} tlim={tl:.0f} pid={p.pid} own={len(own)} existing_alive={existing_alive} pending={pending_left}")
    time.sleep(1.0)
emit(f'RECOVERY ALL DONE completed_results={len(done)} own_finished')
print(json.dumps(done, indent=1), flush=True)
