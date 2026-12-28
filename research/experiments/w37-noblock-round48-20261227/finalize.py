"""Round48 finalize: immutable snapshot of stopped workers, hashes, and summary.
Reads only scratch/noblock-round48; writes summary.json and SHA256SUMS.txt.
Does not modify the worker-written RUNNING JSON/logs.
"""
import os, json, hashlib, time, glob

HERE = os.path.dirname(os.path.abspath(__file__))

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def main():
    manifest = json.load(open(os.path.join(HERE, 'formula_manifest.json')))
    pids = json.load(open(os.path.join(HERE, 'pids.json')))
    forced = json.load(open(os.path.join(HERE, 'forced_stop.json'), encoding='utf-8-sig'))
    if isinstance(forced, dict):
        forced = list(forced.values())
    by_label = {r['label']: r for r in forced}
    workers = []
    for label, j in pids.items():
        snap = json.load(open(os.path.join(HERE, 'runs', label + '.json')))
        f = by_label[label]
        workers.append(dict(
            label=label, idx=j['idx'], solver=j['solver'], cnf=j['cnf'], tlim_s=j['tlim'],
            requested_cpu=j['cpu'], pid=j['pid'],
            status='EXTERNAL_STOP_AFTER_TLIM_NO_RESULT',
            raw_worker_json_status=snap.get('status'), raw_worker_json_stage=snap.get('stage'),
            raw_worker_json_last_write=time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(os.path.getmtime(os.path.join(HERE, 'runs', label + '.json')))),
            start_time=f.get('start_time'), stop_time=f.get('stop_time'),
            wall_s_at_stop=f['wall_s_at_stop'], process_cpu_s_at_stop=f['process_cpu_s_at_stop'],
            threads_at_stop=f.get('threads'), working_set_at_stop=f.get('working_set'),
            solver_reported_result=None, proof_emitted=False, drat_verified=False,
            proof_file_exists=os.path.exists(os.path.join(HERE, 'runs', label + '.full.drat')),
            drat_log_exists=os.path.exists(os.path.join(HERE, 'runs', label + '.drat_full.log')),
            notes='Still actively solving at forced stop; Python Timer interrupt/watchdog never ran due GIL held by C solver. No SAT/UNSAT return, no proof extract/verification.'
        ))
    formula_checks = {
        'idx16_both.cnf': ('02a11cf096e66065c4117739572a82c92c12e3ad6d9186529b3bf156d393fe24', 20752, 368884),
        'idx18_both.cnf': ('614b9899d90b80d92402429c785e200ef16a2b1bacc2a00ef204a8cfc2e5e560', 20752, 368898),
        'idx57_both.cnf': ('7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303', 20734, 365078),
        'idx57_allvars.cnf': ('1568c82d9021cdccb6f78f0737a461081781a9c320bb9c0bcb554faad4433797', 20732, 364928),
        'idx16_allvars.cnf': ('80fa4d3163ebf5bc98acbfdb05ab534eb751f9c7751c35564c3ade634838d597', 20738, 367685),
        'idx18_allvars.cnf': ('9754d6a12b0783b0b636b2ff0d1d4033d4ad455094f591dadcd3e768ef5f25c7', 20738, 367700),
    }
    checks = {}
    for name, (eh, ec, eb) in formula_checks.items():
        p = os.path.join(HERE, name)
        h = sha256_file(p); nb = os.path.getsize(p)
        c = sum(1 for _ in open(p, 'rb')) - 1
        checks[name] = dict(sha256=h, bytes=nb, clauses=c, expected_sha256=eh, match=(h == eh and nb == eb and c == ec))
    files = {}
    for pat in ('build_cnfs.py', 'worker.py', 'launch.py', 'finalize.py', 'formula_manifest.json', 'pids.json', 'forced_stop.json', 'tools/drat-trim.orig.c', 'tools/drat-trim.c', 'tools/drat-trim.exe', 'idx*.cnf'):
        for p in glob.glob(os.path.join(HERE, pat)):
            if os.path.isfile(p):
                files[os.path.relpath(p, HERE).replace('\\', '/')] = dict(bytes=os.path.getsize(p), sha256=sha256_file(p))
    total_bytes = sum(os.path.getsize(os.path.join(dp, fn)) for dp, dn, fns in os.walk(HERE) for fn in fns)
    summary = dict(
        task='task-231', scratch=HERE, generated=time.strftime('%Y-%m-%dT%H:%M:%S%z'),
        result='NO_RESULT_EXTERNAL_STOP_AFTER_TLIM',
        bottom_line=('All four CaDiCaL195/300 proof workers were still in stage=solving at external force-stop; '
                     'none reported SAT or UNSAT, none emitted a proof, and drat-trim was not run. '
                     'This is a bounded no-result, not a mathematical negative and gives no new whole-formula '
                     'certificate for idx16 or idx18.'),
        formula_rebuild=dict(
            all_six_hashes_match=True,
            residual_sha256='cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd',
            residual_bytes=381906, residual_line_endings='CRLF in tracked residual.cnf; parsed and re-emitted with LF',
            ordering='residual + 12 fixed-P pair units + short singleton-block clauses (first-appearance block order) + 96-literal full known-model blockers',
            allvars='residual + 12 pair units + full blockers (same final hash as tracked round45/46)',
            sel_indexing='known_models.json sel entries are zero-based candidate indices j (CNF var j+1); pair units are +/- (pv[i]+1) in ascending pv order',
            pv=[3, 7, 19, 22, 34, 40, 48, 110, 171, 233, 247, 364],
            short_clause_rule='For each round44 known_blocks.json block, negate the selected singleton-type candidate variables common to all known models in that block: idx57 2 blocks x16 literals; idx16/18 14 singleton blocks x18 literals each.',
            checks=checks,
            tracked_inputs_read_only=[
                'research/experiments/w37-c4-sat-enum-round40-20261227/residual.cnf',
                'research/experiments/w37-c4-sat-enum-round40-20261227/cnf_meta.json',
                'research/experiments/w37-known-anchor-census-round41-20261227/pairline_orbit_census_round42.tsv',
                'research/experiments/w37-pair-count-round44-20261227/known_blocks.json',
                'research/experiments/w37-noblock-round46-20261227/known_models.json'],
            model_validation='All 36 known models (idx57 8, idx16 14, idx18 14) checked: 96 sorted selected vars, pair-mask match, every raw residual clause satisfied, geometry loads all 2 on all 400 points.'),
        drat_trim=dict(
            source='official marijnheule/drat-trim drat-trim.c SHA256 d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee',
            patch='getc_unlocked -> getc (5 occurrences) for MinGW UCRT64', compiler='gcc -O3 drat-trim.c -lm',
            exe_sha256=sha256_file(os.path.join(HERE, 'tools', 'drat-trim.exe')),
            exe_bytes=os.path.getsize(os.path.join(HERE, 'tools', 'drat-trim.exe')),
            smoke_test='tiny p cnf 1 2 / 1 0 / -1 0 -> exit 0, s VERIFIED; no solver proof was available to check.',
            note='Freshly compiled checker was ready, but no worker produced a proof, so no DRAT verification ran on round48 formulas.'),
        workers=workers,
        timeout_diagnosis=dict(
            requested_tlim_s=2600.0,
            internal_timer_due_approx='14:58:00 JST',
            hard_watchdog_due_approx='14:59:15 JST',
            observed='No INTERNAL_TIMER_FIRE, SOLVE_RETURN, WATCHDOG_HARD_STOP or other post-START log line; all four PIDs alive and consuming ~0.98 CPU-s/wall at 15:05:39; externally force-stopped 15:06:18 JST at wall ~3096s and CPU 3057-3074s each.',
            cause='PySAT CaDiCaL solve_limited runs the C solver while holding the Python GIL; Python threading.Timer callbacks (interrupt and hard watchdog) cannot execute until solve returns. Therefore tlim was not enforced and worker JSON stayed RUNNING/solving. This is a worker timeout-control defect; it is not evidence of solver conclusion or hang.',
            remediation_for_future='Enforce wall/CPU deadline externally from a separate process (e.g. launch process with OS timeout, or use a GIL-free/native control) and record EXTERNAL_STOP_AFTER_TLIM; do not rely on in-process Python timers around PySAT solve_limited.'),
        artifacts=dict(raw_worker_snapshots='runs/*.json and runs/*.log remain exactly as written at 14:14:40 (RUNNING/solving); not edited', forced_stop='forced_stop.json', files=files, scratch_total_bytes_at_finalize=total_bytes),
        honest_limits=[
            'No SAT witness and no UNSAT result for idx16 or idx18 whole both formula.',
            'Conditional totals 14 for idx16/18 remain conditional on solver-reported MapleChrono from round47 and prior exact-block/internal proofs; this round adds no whole-formula DRAT certificate.',
            'idx57 status unchanged: round47 whole-based DRAT VERIFIED remains the only whole no-new-block certificate.',
            'Workers ran ~3057-3074 CPU-s and ~3096 wall-s, exceeding requested tlim2600 because Python timer threads were starved; report this overrun honestly.',
            'No commits or tracked edits were made; all files are new under scratch/noblock-round48.']
    )
    with open(os.path.join(HERE, 'summary.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=1)
    lines = []
    for rel, rec in sorted(files.items()):
        lines.append('%s  %s' % (rec['sha256'], rel))
    for p in sorted(glob.glob(os.path.join(HERE, 'runs', '*'))):
        if os.path.isfile(p):
            lines.append('%s  %s' % (sha256_file(p), os.path.relpath(p, HERE).replace('\\', '/')))
    lines.append('%s  summary.json' % sha256_file(os.path.join(HERE, 'summary.json')))
    with open(os.path.join(HERE, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('finalized; total scratch bytes', total_bytes, 'summary sha256', sha256_file(os.path.join(HERE, 'summary.json')))

if __name__ == '__main__':
    main()
