"""Collect round44 results into summary.json / verified_orbits.csv."""
import os, sys, json, glob, collections, time, re
HERE = os.path.dirname(os.path.abspath(__file__))
PROOFS = os.path.join(HERE, 'proofs')
ROUND43_SUMMARY = os.path.join(HERE, '..', '..', 'research', 'experiments',
                               'w37-pair-verify-round43-20261227', 'summary.json')

def load_pool_results():
    out = {}
    for f in glob.glob(os.path.join(PROOFS, 'summary_*.json')):
        d = json.load(open(f))
        for r in d.get('results', []):
            name = r.get('name') or r.get('job_name')
            # parent summary stores job specs separately; derive name from idx/tag/solver
            if not name:
                # running entries only have idx/tag/solver
                pass
            out[(r.get('idx'), r.get('tag'), r.get('solver'), r.get('proof'))] = r
    return out

def main():
    results = []
    for f in sorted(glob.glob(os.path.join(PROOFS, 'idx*_w*', 'result.json'))):
        try:
            r = json.load(open(f)); r['result_path'] = os.path.relpath(f, HERE)
            results.append(r)
        except Exception as e:
            print('parse fail', f, e)
    # pool timeout summaries (if parent reached normal end) + parse pool log (parent was stopped manually)
    timeouts = {}
    launched = {}
    logpath = os.path.join(PROOFS, 'pool_proof44.log')
    if os.path.exists(logpath):
        for ln in open(logpath, encoding='utf-8'):
            m = re.match(r'^(\S+) LAUNCH pid=\d+ idx=(\d+) solver=(\S+) proof=(\w+) tlim=([\d.]+)', ln)
            if m:
                launched[m.group(1)] = dict(name=m.group(1), idx=int(m.group(2)), solver=m.group(3), proof=m.group(4) == 'True', tlim=float(m.group(5)))
            m = re.match(r'^(\S+) (TIMEOUT_SOLVE|TIMEOUT_VERIFY|TIMEOUT_WALLMAX_KILLED|CHILD_FAILED) (.*)$', ln)
            if m:
                nm = m.group(1); info = launched.get(nm, {})
                wm = re.search(r'wall=([\d.]+)s', m.group(3))
                timeouts[nm] = dict(name=nm, idx=info.get('idx'), tag='cad195_w1' if '_cad195_w1' in nm else ('cad300_w2' if '_cad300_w2' in nm else 'cad195_w2'),
                                    solver=info.get('solver'), proof=True, status=m.group(2),
                                    wall=float(wm.group(1)) if wm else None, raw_line=m.group(0))
    result_names = set(os.path.basename(os.path.dirname(r['result_path'])) for r in results)
    stopped = []
    for nm, info in launched.items():
        if nm not in result_names and nm not in timeouts:
            stopped.append(dict(name=nm, idx=info.get('idx'), solver=info.get('solver'),
                                status='STOPPED_BY_OPERATOR_NO_RESULT'))
    for f in glob.glob(os.path.join(PROOFS, 'summary_*.json')):
        d = json.load(open(f))
        for r in d.get('results', []):
            if r.get('status') in ('TIMEOUT_SOLVE', 'TIMEOUT_VERIFY', 'TIMEOUT_WALLMAX_KILLED', 'CHILD_FAILED'):
                key = (r.get('idx'), r.get('tag'), r.get('solver'), r.get('proof'))
                timeouts[key] = r
    verified = [r for r in results if r.get('status') == 'UNSAT_VERIFIED']
    notverified = [r for r in results if r.get('status') == 'PROOF_NOT_VERIFIED']
    sat = [r for r in results if r.get('status', '').startswith('SAT')]
    too_large = [r for r in results if r.get('status') == 'PROOF_TOO_LARGE']
    verified_ids = sorted(set(r['idx'] for r in verified))
    summary = dict(
        generated=time.strftime('%Y-%m-%d %H:%M:%S'),
        solver_runs_with_result=len(results),
        verified_runs=len(verified),
        verified_orbits=verified_ids,
        verified_by_k={str(k): sorted(set(r['idx'] for r in verified if r['k'] == k))
                       for k in sorted(set(r['k'] for r in verified))},
        verified_count_by_k={str(k): len(set(r['idx'] for r in verified if r['k'] == k))
                             for k in sorted(set(r['k'] for r in verified))},
        not_verified=[dict(idx=r['idx'], tag=r.get('tag'), status=r['status']) for r in notverified],
        sat_unexpected=[dict(idx=r['idx'], tag=r.get('tag')) for r in sat],
        proof_too_large=[dict(idx=r['idx'], tag=r.get('tag'), raw_proof_bytes=r.get('raw_proof_bytes')) for r in too_large],
        timed_out=[dict(idx=r.get('idx'), tag=r.get('tag'), solver=r.get('solver'),
                        status=r.get('status'), wall=r.get('wall'), solved_stage=r.get('solved_stage'))
                   for r in timeouts.values()],
        stopped_no_result=stopped,
        results=[dict(idx=r['idx'], k=r['k'], tag=r.get('tag'), solver=r.get('solver'),
                      status=r.get('status'), solve_time=r.get('solve_time'), conflicts=r.get('conflicts'),
                      decisions=r.get('decisions'), propagations=r.get('propagations'), restarts=r.get('restarts'),
                      raw_proof_bytes=r.get('raw_proof_bytes'), raw_proof_sha256=r.get('raw_proof_sha256'),
                      proof_lines_total=r.get('proof_lines_total'), proof_lines_additions=r.get('proof_lines_additions'),
                      xz_bytes=r.get('xz_bytes'), xz_sha256=r.get('xz_sha256'), xz_path=r.get('result_path','').replace('result.json','proof.drat.xz'),
                      drat_exit=r.get('drat_exit'), drat_status_line=r.get('drat_status_line'), drat_time=r.get('drat_time'),
                      cnf_sha256=r.get('cnf_sha256'), total_time=r.get('total_time'))
                 for r in results],
    )
    with open(os.path.join(HERE, 'summary.json'), 'w') as f:
        json.dump(summary, f, indent=1)
    # csv
    cols = ['idx','k','tag','solver','status','solve_time','conflicts','raw_proof_bytes','raw_proof_sha256','xz_bytes','xz_sha256','drat_exit','drat_status_line','drat_time','cnf_sha256']
    with open(os.path.join(HERE, 'verified_orbits.csv'), 'w', newline='') as f:
        import csv
        w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore'); w.writeheader()
        for r in verified:
            w.writerow(r)
    print('runs with result:', len(results), 'verified:', len(verified), verified_ids)
    print('by k:', summary['verified_count_by_k'])
    print('notverified:', [(r['idx'], r.get('tag'), r.get('status')) for r in notverified])
    print('sat:', [(r['idx'], r.get('tag')) for r in sat], 'too_large:', [(r['idx'], r.get('tag')) for r in too_large])
    print('timeouts:', len(timeouts))
    if verified:
        print('raw bytes total', sum(r.get('raw_proof_bytes',0) for r in verified), 'xz bytes total', sum(r.get('xz_bytes',0) for r in verified))
        print('solve time total', sum(r.get('solve_time',0) for r in verified), 'drat time total', sum(r.get('drat_time',0) for r in verified), 'conflicts total', sum(r.get('conflicts',0) for r in verified))

if __name__ == '__main__':
    main()
