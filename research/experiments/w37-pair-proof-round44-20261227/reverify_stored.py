"""Post-hoc: decompress each stored xz proof, confirm raw hash, and optionally
re-run the freshly compiled drat-trim against fixed.cnf. Writes reverify.json."""
import os, sys, json, glob, hashlib, lzma, subprocess, time, argparse
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
PROOFS = os.path.join(HERE, 'proofs')
EXE = os.path.join(HERE, 'drat-trim.exe')

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def one(r, do_drat):
    idx = r['idx']; tag = r.get('tag'); outdir = os.path.join(PROOFS, f'idx{idx:03d}_{tag}_{r["solver"].replace("cadical","cad")}{"_w"+str(r.get("wave","")) if False else ""}')
    # locate actual dir from result_path recorded by summarize (relative to HERE)
    rp = r.get('result_path') or ''
    outdir = os.path.join(HERE, os.path.dirname(rp))
    xz = os.path.join(outdir, 'proof.drat.xz'); cnf = os.path.join(outdir, 'fixed.cnf')
    tmp = os.path.join(outdir, 'reverify.raw.drat')
    h = hashlib.sha256(); n = 0
    with lzma.open(xz, 'rb') as fin, open(tmp, 'wb') as fout:
        while True:
            b = fin.read(1 << 20)
            if not b: break
            h.update(b); n += len(b); fout.write(b)
    raw_ok = (h.hexdigest() == r.get('raw_proof_sha256') and n == r.get('raw_proof_bytes'))
    rec = dict(idx=idx, tag=tag, solver=r.get('solver'), xz_sha256_ok=(sha256_file(xz) == r.get('xz_sha256')),
               raw_hash_after_xz=h.hexdigest(), raw_bytes_after_xz=n, raw_hash_matches_result=raw_ok, drat=None)
    if do_drat and raw_ok:
        t = time.time()
        cp = subprocess.run([EXE, cnf, tmp], capture_output=True, text=True)
        lines = [ln for ln in cp.stdout.splitlines() if ln.startswith('s ')]
        rec['drat'] = dict(exit=cp.returncode, status_line=(lines[-1] if lines else ''), time=time.time()-t,
                           verified=(cp.returncode == 0 and bool(lines) and lines[-1].strip() == 's VERIFIED'))
    try: os.remove(tmp)
    except OSError: pass
    return rec

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--drat', action='store_true'); ap.add_argument('--workers', type=int, default=2)
    args = ap.parse_args()
    res = []
    for f in sorted(glob.glob(os.path.join(PROOFS, 'idx*_w*', 'result.json'))):
        r = json.load(open(f))
        if r.get('status') != 'UNSAT_VERIFIED': continue
        r['result_path'] = os.path.relpath(f, HERE); res.append(r)
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        recs = list(ex.map(lambda r: one(r, args.drat), res))
    out = dict(time=time.strftime('%Y-%m-%d %H:%M:%S'), did_drat=args.drat, records=recs)
    with open(os.path.join(HERE, 'reverify.json'), 'w') as fh: json.dump(out, fh, indent=1)
    for r in recs:
        print(r['idx'], r['tag'], 'xz_ok', r['xz_sha256_ok'], 'raw_ok', r['raw_hash_matches_result'],
              'drat', (r['drat'] or {}).get('status_line'), (r['drat'] or {}).get('exit'))

if __name__ == '__main__':
    main()
