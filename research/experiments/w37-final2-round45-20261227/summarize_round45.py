"""Summarize final2-round45 CP-SAT portfolio into summary.json / REPORT.md (scratch only)."""
import collections, datetime, glob, hashlib, json, os, time

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, 'runs')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    rows = []
    for rp in sorted(glob.glob(os.path.join(RUNS, '*', 'result.json'))):
        r = json.load(open(rp))
        r['_result_path'] = os.path.relpath(rp, HERE).replace('\\', '/')
        r['_run'] = os.path.relpath(os.path.dirname(rp), HERE).replace('\\', '/')
        rows.append(r)
    rows.sort(key=lambda r: (r['idx'], r['seed'], r['lin'], r['sym']))
    st = json.load(open(os.path.join(HERE, 'monitor_status.json')))
    queue = json.load(open(os.path.join(HERE, 'queue.json')))
    summary = dict(
        task='task-215 final2 excluded orbits idx3(k2,mask5,pairs0,2,orbit12) and idx15(k3,mask69,pairs0,2,6,orbit72)',
        generated_at=time.strftime('%Y-%m-%d %H:%M:%S', time.localtime()),
        solver='OR-Tools CP-SAT 9.15.6755 (Python 3.12.13)',
        model=dict(source='tracked w37-c4-sat-enum-round40-20261227/cnf_meta.json + w37-pair-hard-round44-20261227/root_pair_orbits.tsv',
                   nvars=372, point_equalities=400, demand_hist='{0:4, 1:24, 2:372}',
                   pair_variables=12, anchors='4 anchor lines added back to 96 selected residual lines => 100-line full cover'),
        config='single worker, num_search_workers=1, linearization_level=1, cp_model_presolve=1, symmetry_level=2, random_seed per task, max_time_in_seconds=tlim',
        deadline='2026-12-28 11:41:00 JST (timebox end)',
        n_results=len(rows), n_queue=len(queue),
        status_counts=dict(collections.Counter(r['status'] for r in rows)),
        n_feasible=sum(1 for r in rows if r['status'] in ('FEASIBLE', 'OPTIMAL')),
        n_infeasible=sum(1 for r in rows if r['status'] == 'INFEASIBLE'),
        n_unknown=sum(1 for r in rows if r['status'] == 'UNKNOWN'),
        closed_idxs=sorted(set(r['idx'] for r in rows if r['status'] == 'INFEASIBLE')),
        positive=st.get('positive', False),
        positive_result=st.get('positive_result'),
        validation=st.get('validation'),
        rows=[{k: v for k, v in r.items() if not k.startswith('_') or k in ('_result_path', '_run')} for r in rows],
    )
    summary['by_idx'] = {}
    for idx in (3, 15):
        rr = [r for r in rows if r['idx'] == idx]
        summary['by_idx'][str(idx)] = dict(
            statuses=dict(collections.Counter(r['status'] for r in rr)),
            seeds=sorted(r['seed'] for r in rr),
            dt_range=[min(r['dt'] for r in rr), max(r['dt'] for r in rr)] if rr else None,
            branches_range=[min(r['branches'] for r in rr), max(r['branches'] for r in rr)] if rr else None,
            conflicts_range=[min(r['conflicts'] for r in rr), max(r['conflicts'] for r in rr)] if rr else None,
        )
    # provenance hashes
    files = ['run_cfg.py', 'validate_solution.py', 'manager45.py', 'monitor45.py', 'summarize_round45.py', 'queue.json', 'attach.json']
    summary['sha256'] = {f: sha(os.path.join(HERE, f)) for f in files if os.path.exists(os.path.join(HERE, f))}
    summary['sha256_inputs'] = {}
    root = os.path.abspath(os.path.join(HERE, '..', '..'))
    for rel in ['research/experiments/w37-c4-sat-enum-round40-20261227/cnf_meta.json',
                'research/experiments/w37-pair-hard-round44-20261227/root_pair_orbits.tsv',
                'research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv']:
        p = os.path.join(root, rel)
        summary['sha256_inputs'][rel] = sha(p) if os.path.exists(p) else None
    json.dump(summary, open(os.path.join(HERE, 'summary.json'), 'w'), indent=1)

    # REPORT.md
    lines = []
    lines.append('# final2-round45 (task-215) — extended multi-seed CP-SAT portfolio on the last 2 excluded pair-subset orbits')
    lines.append('')
    lines.append('Status: **%d jobs run; %d FEASIBLE/OPTIMAL, %d INFEASIBLE, %d UNKNOWN; open excluded orbits after this run: %s.**' % (
        len(rows), summary['n_feasible'], summary['n_infeasible'], summary['n_unknown'],
        'idx3 and idx15 remain UNKNOWN (not closed)' if not summary['closed_idxs'] else 'closed=%s' % summary['closed_idxs']))
    lines.append('')
    lines.append('Scope: only NEW scratch directory `scratch/final2-round45/`; no commits, no tracked-file edits.')
    lines.append('')
    lines.append('## Model and configuration')
    lines.append('- Targets (tracked round44 `root_pair_orbits.tsv` / round42 pairline census): idx3 k=2, mask=5, pairs={0,2}, orbit size 12; idx15 k=3, mask=69, pairs={0,2,6}, orbit size 72. Both have known=0 and known-count=0 in the 37,296 known anchored-completion catalogue.')
    lines.append('- Reconstructed the exact residual model from tracked `w37-c4-sat-enum-round40-20261227/cnf_meta.json`: 372 candidate-line Boolean vars, 400 point demand equalities (`dem` histogram {0:4, 1:24, 2:372}; D0 points have no candidate incidences), plus the 12 pair variables fixed to the orbit mask bits. This is the same model as tracked round42 `lib_residual.py`/`cpsat_probe.py`; smoke run matched expected CP-SAT behavior.')
    lines.append('- Solver: OR-Tools CP-SAT 9.15.6755, Python 3.12.13, `num_search_workers=1`, `linearization_level=1`, `cp_model_presolve=True`, `symmetry_level=2`, varied `random_seed`, `max_time_in_seconds` per config. Single-worker CP-SAT is deterministic for fixed seed/config.')
    lines.append('- Portfolio: 8 concurrent single-worker processes max, launched 10:51:21 JST; hard wall deadline 11:41:00 JST. Wave1 canonical seeds 6,7,8,9 on both idx (8 jobs, requested tlim 1700s). Wave2 canonical seeds 10,11,12,13 on both idx (8 jobs, launched 11:19:58 JST, eff_tlim 1256.3s clipped to deadline, completed ~11:40:54 JST). sym0/sym1 exploratory entries remained queued and were not reached within the timebox.')
    lines.append('- Operational note: the first manager process crashed at ~11:08 on a transient Windows `PermissionError` replacing `manager_status.json` while it was being read; all 8 wave1 children stayed alive. `monitor45.py` attached to the running PIDs, collected wave1 results, and ran wave2. No job was lost or duplicated; final results are the 16 `runs/*/result.json` files. The validator had already been written/tested before any result was due.')
    lines.append('')
    lines.append('## Results (all 16 completed jobs)')
    lines.append('')
    lines.append('| idx | k | mask | pairs | orbit | seed | lin | presolve | sym | worker | tlim_eff (s) | status | dt (s) | branches | conflicts | tag |')
    lines.append('|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---|')
    for r in rows:
        lines.append('| %d | %d | %d | %s | %d | %d | %d | %d | %d | %d | %.1f | **%s** | %.2f | %s | %s | `%s` |' % (
            r['idx'], r['k'], r['mask'], r['pairs'], r['orbit_size'], r['seed'], r['lin'], r['presolve'], r['sym'], r['workers'],
            r['tlim'], r['status'], r['dt'], format(r['branches'], ','), format(r['conflicts'], ','), r['tag']))
    lines.append('')
    lines.append('### Per-orbit totals')
    for idx in (3, 15):
        s = summary['by_idx'][str(idx)]
        lines.append('- **idx%d** (k=%d, mask=%d, pairs=%s, orbit size %d): statuses %s; seeds %s; dt %s s; branches %s; conflicts %s.' % (
            idx, 2 if idx == 3 else 3, 5 if idx == 3 else 69, '0,2' if idx == 3 else '0,2,6', 12 if idx == 3 else 72,
            s['statuses'], s['seeds'], s['dt_range'], s['branches_range'], s['conflicts_range']))
    lines.append('')
    lines.append('## Closure / positive outcome')
    lines.append('- FEASIBLE/OPTIMAL count: **%d**. INFEASIBLE count: **%d**. UNKNOWN count: **%d**.' % (summary['n_feasible'], summary['n_infeasible'], summary['n_unknown']))
    if summary['n_feasible'] == 0 and summary['n_infeasible'] == 0:
        lines.append('- **No new closure and no positive witness in this run.** Both idx3 and idx15 remain UNKNOWN after these additional seeds; CP-SAT UNKNOWN is a bounded negative only (not evidence of feasibility or infeasibility). The excluded-orbit count remains 102/104 CP-SAT-reported INFEASIBLE; a full 104/104 closure was NOT achieved here.')
        lines.append('- Combined with tracked round44: idx3 now UNKNOWN for canonical seeds 2,3,4,5 (1100/1100/1100.2/1100s) + seeds 6,7,8,9 (1700s); idx15 UNKNOWN for seeds 2,3,4 (1100s), seed5 (1500s) + seeds 6,7,8,9 (1700s). No recorded INFEASIBLE or feasible witness for either target.')
    lines.append('')
    lines.append('## Validation / classification readiness')
    lines.append('- `validate_solution.py` reconstructs the full 100-line cover = 4 tracked anchor lines `[0,7,329,16]` + 96 selected candidate lines, checks 100 distinct lines, full 400-point loads exactly 2 (anchors included), checks residual loads equal tracked `dem`, recomputes the 12-bit pair pattern and compares with the orbit mask, and classifies the full 400-bit line mask exactly against the tracked 37,296-mask round41 known anchored-completion catalogue (`generated_raw_masks.tsv`).')
    lines.append('- Validator was smoke-tested on synthetic Y0 (`mask=32` in the singleton orbit): verdict VALID_KNOWN, loads {2:400}, exact mask present in catalogue; pair-pattern comparison against tracked row counts agreed. Any FEASIBLE would have been validated automatically by monitor45 and surfaced immediately; none occurred, so no `validation.json` exists for a real candidate.')
    lines.append('')
    lines.append('## Artifacts (all under `scratch/final2-round45/`)')
    lines.append('- `run_cfg.py` worker; `manager45.py` initial 8-job launcher; `monitor45.py` attached/resilient manager; `attach.json` wave1 PID map; `queue.json` (38 entries, only first 16 reached).')
    lines.append('- `runs/<tag>/run.log`, `runs/<tag>/result.json` for the 16 completed jobs; `manager.log` (wave1 launch/manager crash), `monitor.log` (wave1 finishes + wave2 launches/finishes), `monitor_status.json`.')
    lines.append('- `summary.json`, `REPORT.md`, `validate_solution.py`, `summarize_round45.py`.')
    lines.append('- Provenance SHA-256:')
    for k, v in summary['sha256'].items():
        lines.append('  - `%s`: `%s`' % (k, v))
    for k, v in summary['sha256_inputs'].items():
        lines.append('  - input `%s`: `%s`' % (k, v))
    lines.append('')
    lines.append('Honest limits: this is a bounded multi-seed CP-SAT portfolio within ~50 min wall time, not a proof of feasibility or a refutation of the two orbit targets. Different seeds are deterministic single-worker runs; UNKNOWN results only record the search effort at the configured time limit. Only canonical lin1/presolve1/sym2 configs ran; sym0/sym1 variants were queued but not launched before the timebox expired.')
    open(os.path.join(HERE, 'REPORT.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('\n'.join(lines[:12]))


if __name__ == '__main__':
    main()
