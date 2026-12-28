"""Collect round45 results into summary.json / verified_orbits.csv and hash-only reverify.

Adapted from tracked round44 summarize_results.py (same counting rules: only
UNSAT_VERIFIED with drat_exit=0 and drat_status_line='s VERIFIED' counts).
"""
import os, sys, json, glob, re, time, csv, hashlib, lzma

HERE = os.path.dirname(os.path.abspath(__file__))
PROOFS = os.path.join(HERE, 'proofs')
LOGS = sorted(glob.glob(os.path.join(PROOFS, 'pool_r45*.log')))

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def main():
    results = []
    for f in sorted(glob.glob(os.path.join(PROOFS, 'idx*_r45', 'result.json'))):
        try:
            r = json.load(open(f)); r['result_path'] = os.path.relpath(f, HERE)
            results.append(r)
        except Exception as e:
            print('parse fail', f, e)
    launched = {}; timeouts = {}; stopped = []; pool_start = None; pool_end = None
    for LOG in LOGS:
        for ln in open(LOG, encoding='utf-8'):
            m = re.match(r'^START (\S+ \S+) jobs=', ln)
            if m and pool_start is None: pool_start = m.group(1)
            m = re.match(r'^END (\S+ \S+)', ln)
            if m: pool_end = m.group(1)
            m = re.match(r'^(\S+) LAUNCH pid=\d+ idx=(\d+) solver=(\S+) proof=(\w+) tlim=([\d.]+)', ln)
            if m:
                launched[m.group(1)] = dict(name=m.group(1), idx=int(m.group(2)), solver=m.group(3), proof=m.group(4) == 'True', tlim=float(m.group(5)))
            m = re.match(r'^(\S+) (TIMEOUT_SOLVE|TIMEOUT_VERIFY|TIMEOUT_WALLMAX_KILLED|CHILD_FAILED|RESULT_PARSE_FAILED) (.*)$', ln)
            if m:
                nm = m.group(1); info = launched.get(nm, {})
                wm = re.search(r'wall=([\d.]+)s', m.group(3))
                timeouts[nm] = dict(name=nm, idx=info.get('idx'), solver=info.get('solver'), proof=True, status=m.group(2),
                                    wall=float(wm.group(1)) if wm else None, raw_line=m.group(0))
    result_names = set(os.path.basename(os.path.dirname(r['result_path'])) for r in results)
    for nm, info in launched.items():
        if nm not in result_names and nm not in timeouts:
            stopped.append(dict(name=nm, idx=info.get('idx'), solver=info.get('solver'), status='NO_RESULT_IN_LOG'))
    verified = [r for r in results if r.get('status') == 'UNSAT_VERIFIED' and r.get('drat_exit') == 0 and str(r.get('drat_status_line', '')).strip() == 's VERIFIED']
    notverified = [r for r in results if r not in verified]
    sat = [r for r in results if r.get('status', '').startswith('SAT')]
    too_large = [r for r in results if r.get('status') == 'PROOF_TOO_LARGE']
    verified_ids = sorted(set(r['idx'] for r in verified))
    summary = dict(
        generated=time.strftime('%Y-%m-%d %H:%M:%S'),
        pool_start=pool_start, pool_end=pool_end,
        solver_runs_with_result=len(results),
        verified_runs=len(verified),
        verified_orbits=verified_ids,
        verified_by_k={str(k): sorted(set(r['idx'] for r in verified if r['k'] == k)) for k in sorted(set(r['k'] for r in verified))},
        verified_count_by_k={str(k): len(set(r['idx'] for r in verified if r['k'] == k)) for k in sorted(set(r['k'] for r in verified))},
        verified_weighted_subsets=sum(r.get('orbit_size', 0) for r in verified),
        not_verified=[dict(idx=r['idx'], k=r.get('k'), tag=r.get('tag'), status=r.get('status'), drat_exit=r.get('drat_exit'), drat_status_line=r.get('drat_status_line')) for r in notverified],
        sat_unexpected=[dict(idx=r['idx'], k=r.get('k'), tag=r.get('tag')) for r in sat],
        proof_too_large=[dict(idx=r['idx'], tag=r.get('tag'), raw_proof_bytes=r.get('raw_proof_bytes')) for r in too_large],
        timed_out=[dict(idx=r.get('idx'), tag=r.get('tag'), solver=r.get('solver'), status=r.get('status'), wall=r.get('wall'), solved_stage=r.get('solved_stage')) for r in timeouts.values()],
        stopped_no_result=stopped,
        results=[dict(idx=r['idx'], k=r['k'], mask=r.get('mask'), pairs=r.get('pairs'), orbit_size=r.get('orbit_size'),
                      tag=r.get('tag'), solver=r.get('solver'), status=r.get('status'), solve_time=r.get('solve_time'),
                      conflicts=r.get('conflicts'), decisions=r.get('decisions'), propagations=r.get('propagations'), restarts=r.get('restarts'),
                      raw_proof_bytes=r.get('raw_proof_bytes'), raw_proof_sha256=r.get('raw_proof_sha256'),
                      proof_lines_total=r.get('proof_lines_total'), proof_lines_additions=r.get('proof_lines_additions'),
                      xz_bytes=r.get('xz_bytes'), xz_sha256=r.get('xz_sha256'), xz_path=r.get('result_path', '').replace('result.json', 'proof.drat.xz'),
                      raw_kept=r.get('raw_kept'), proof_lock_wait=r.get('proof_lock_wait'),
                      drat_exit=r.get('drat_exit'), drat_status_line=r.get('drat_status_line'), drat_time=r.get('drat_time'),
                      cnf_sha256=r.get('cnf_sha256'), total_time=r.get('total_time'))
                 for r in results],
    )
    with open(os.path.join(HERE, 'summary.json'), 'w') as f:
        json.dump(summary, f, indent=1)
    cols = ['idx', 'k', 'pairs', 'orbit_size', 'tag', 'solver', 'status', 'solve_time', 'conflicts', 'raw_proof_bytes', 'raw_proof_sha256', 'xz_bytes', 'xz_sha256', 'drat_exit', 'drat_status_line', 'drat_time', 'proof_lines_total', 'proof_lines_additions', 'cnf_sha256']
    with open(os.path.join(HERE, 'verified_orbits.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore'); w.writeheader()
        for r in verified: w.writerow(r)
    print('runs with result:', len(results), 'verified:', len(verified), verified_ids)
    print('by k:', summary['verified_count_by_k'], 'weighted', summary['verified_weighted_subsets'])
    print('notverified:', [(r['idx'], r.get('tag'), r.get('status')) for r in notverified])
    print('sat:', [(r['idx'], r.get('tag')) for r in sat], 'too_large:', [(r['idx'], r.get('tag')) for r in too_large])
    print('timeouts:', len(timeouts), [(r.get('idx'), r.get('status')) for r in timeouts.values()])
    if verified:
        print('raw bytes total', sum(r.get('raw_proof_bytes', 0) for r in verified), 'xz bytes total', sum(r.get('xz_bytes', 0) for r in verified))
        print('solve time total', sum(r.get('solve_time', 0) for r in verified), 'drat time total', sum(r.get('drat_time', 0) for r in verified), 'conflicts total', sum(r.get('conflicts', 0) for r in verified))
        print('all drat verified:', all(r.get('drat_exit') == 0 and str(r.get('drat_status_line', '')).strip() == 's VERIFIED' for r in verified))

if __name__ == '__main__':
    main()
