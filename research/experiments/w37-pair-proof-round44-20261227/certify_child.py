"""Certify one excluded orbit: PySAT CaDiCaL195 UNSAT + DRAT proof + drat-trim.
Run as child process: python certify_child.py IDX TIMEOUT_SEC OUTROOT
Writes OUTROOT/idxNNN/result.json and compressed addition-only proof.
"""
import os, sys, time, json, hashlib, subprocess, lzma
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import incidence, load_orbits, R40
from pysat.solvers import Solver

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def main():
    idx = int(sys.argv[1]); tlim = float(sys.argv[2]); outroot = sys.argv[3]
    ORB = load_orbits(); A = incidence(); pv = A['pv']; r = ORB[idx]
    outdir = os.path.join(outroot, f'idx{idx:03d}')
    os.makedirs(outdir, exist_ok=True)
    res = dict(idx=idx, k=r['k'], mask=r['mask'], pairs=r['pairs'], orbit_size=r['orbit_size'], known=r['known'])
    with open(os.path.join(R40, 'residual.cnf')) as f:
        first = f.readline()
        clauses_text = f.readlines()
    nv = 372
    units = [((str(j + 1)) if (r['mask'] >> i) & 1 else ('-' + str(j + 1))) + ' 0\n' for i, j in enumerate(pv)]
    cnf_path = os.path.join(outdir, 'fixed.cnf')
    with open(cnf_path, 'w', newline='\n') as f:
        f.write('p cnf %d %d\n' % (nv, len(clauses_text) + len(units)))
        f.writelines(units); f.writelines(clauses_text)
    res['cnf_sha256'] = sha256_file(cnf_path)
    clauses = []
    with open(cnf_path) as f:
        next(f)
        for line in f:
            if line.strip():
                parts = line.split()
                assert parts[-1] == '0'
                clauses.append([int(x) for x in parts[:-1]])
    t0 = time.time()
    s = Solver(name='cadical195', bootstrap_with=clauses, use_timer=True, with_proof=True)
    sat = s.solve()
    solve_dt = time.time() - t0
    stats = s.accum_stats()
    res.update(solver='pysat cadical195', result=('SAT' if sat else 'UNSAT'), solve_time=solve_dt,
               conflicts=stats.get('conflicts'), decisions=stats.get('decisions'), propagations=stats.get('propagations'))
    # stage marker: parent knows solving finished and only verification remains
    with open(os.path.join(outdir, 'solved.stage.json'), 'w') as sf:
        json.dump(res, sf)
    if sat:
        model = s.get_model()
        res['model_true_vars'] = [v for v in model if v > 0]
        res['status'] = 'SAT_REFUTES_CP_SAT'
    else:
        proof = s.get_proof()
        raw_path = os.path.join(outdir, 'raw.drat')
        with open(raw_path, 'w', newline='\n') as f:
            for line in proof:
                f.write(line + '\n')
        raw_bytes = os.path.getsize(raw_path)
        # additions-only subsequence (drop deletion lines) as in round42 DRAT pipeline
        additions = [line for line in proof if not line.startswith('d ')]
        res['proof_lines_total'] = len(proof); res['proof_lines_additions'] = len(additions)
        res['deletion_free'] = (len(additions) == len(proof))
        res['raw_proof_bytes'] = raw_bytes
        res['raw_proof_sha256'] = sha256_file(raw_path)
        # verify raw proof with tracked drat-trim (source hash verified separately)
        t1 = time.time()
        drat_exe = os.path.join(HERE, 'drat-trim.exe')
        cp = subprocess.run([drat_exe, cnf_path, raw_path], capture_output=True, text=True)
        drat_dt = time.time() - t1
        res['drat_exit'] = cp.returncode; res['drat_time'] = drat_dt
        tail = [ln for ln in cp.stdout.splitlines() if ln.startswith('s ')]
        res['drat_status_line'] = tail[-1] if tail else ''
        res['drat_tail'] = cp.stdout.splitlines()[-8:]
        verified = (cp.returncode == 0 and res['drat_status_line'].strip() == 's VERIFIED')
        res['status'] = 'UNSAT_VERIFIED' if verified else 'PROOF_NOT_VERIFIED'
        if verified:
            # retain compressed proof (additions-only; verified equal to raw here if deletion_free)
            xz_path = os.path.join(outdir, 'proof.additions.drat.xz')
            with open(raw_path, 'rb') as fin, lzma.open(xz_path, 'wb', preset=6) as fout:
                while True:
                    chunk = fin.read(1 << 20)
                    if not chunk: break
                    fout.write(chunk)
            res['xz_bytes'] = os.path.getsize(xz_path)
            res['xz_sha256'] = sha256_file(xz_path)
            # keep raw proof too if small, otherwise remove raw after xz
            if raw_bytes > 2_000_000:
                os.remove(raw_path)
            else:
                res['raw_kept'] = True
        else:
            # keep raw failed proof for diagnosis
            res['raw_kept'] = True
    res['total_time'] = time.time() - t0
    s.delete()
    with open(os.path.join(outdir, 'result.json'), 'w') as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: res.get(k) for k in ('idx','k','status','solve_time','conflicts','raw_proof_bytes','xz_bytes','drat_time','drat_status_line')}))

if __name__ == '__main__':
    main()
