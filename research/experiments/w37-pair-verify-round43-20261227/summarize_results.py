"""Summarize round43 independent DRAT verification results."""
import os, sys, json, hashlib, collections, csv
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import load_orbits
ORB = load_orbits()
P = os.path.join(HERE, 'proofs')

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for c in iter(lambda: f.read(1 << 20), b''): h.update(c)
    return h.hexdigest()

rows = []
for r in ORB:
    d = os.path.join(P, f"idx{r['idx']:03d}", 'result.json')
    if os.path.exists(d):
        j = json.load(open(d)); j['_has_result'] = True
        rows.append(j)
    else:
        rows.append(dict(idx=r['idx'], k=r['k'], mask=r['mask'], pairs=r['pairs'], orbit_size=r['orbit_size'], known=r['known'], status='NOT_ATTEMPTED'))
ver = [r for r in rows if r.get('status') == 'UNSAT_VERIFIED']
byk = collections.Counter(r['k'] for r in ver)
excl = [r for r in ORB if r['known'] == 0]
known = [r for r in ORB if r['known'] == 1]
print('orbits', len(ORB), 'known feasible orbits', [(r['idx'], r['k'], r['orbit_size'], r['count']) for r in known])
print('excluded orbits', len(excl), 'weighted subsets', sum(r['orbit_size'] for r in excl))
print('verified', len(ver), 'weighted subsets', sum(r['orbit_size'] for r in ver))
print('verified by k', dict(sorted(byk.items())))
print('verified weighted by k', {k: sum(r['orbit_size'] for r in ver if r['k'] == k) for k in sorted(byk)})
for k in sorted(set(r['k'] for r in excl)):
    ex = [r['idx'] for r in excl if r['k'] == k]
    v = [r['idx'] for r in ver if r['k'] == k]
    rem = [i for i in ex if i not in v]
    print(f'k={k}: excluded {len(ex)} verified {len(v)} remaining {len(rem)} -> {rem}')
print('nonverified results:')
for r in rows:
    if r.get('status') not in ('UNSAT_VERIFIED', 'NOT_ATTEMPTED'):
        print(' ', r['idx'], r['k'], r['status'], {k: r.get(k) for k in ('solve_time', 'wall', 'solved_stage')})
# sanity: deletions / proof presence
bad = []
for r in ver:
    d = os.path.dirname(os.path.join(P, f"idx{r['idx']:03d}", 'result.json'))
    xz = os.path.join(d, 'proof.drat.xz')
    if not os.path.exists(xz): bad.append((r['idx'], 'missing xz'))
    elif sha256(xz) != r['xz_sha256']: bad.append((r['idx'], 'xz hash mismatch'))
    if r.get('drat_exit') != 0 or r.get('drat_status_line', '').strip() != 's VERIFIED': bad.append((r['idx'], 'drat not verified'))
print('integrity bad', bad)
csvex = os.path.join(HERE, 'verified_orbits.csv')
cols = ['idx','k','mask','pairs','orbit_size','solve_time','conflicts','decisions','raw_proof_bytes','xz_bytes','xz_sha256','raw_proof_sha256','drat_time','drat_exit','drat_status_line','deletion_lines','proof_lines_total','proof_file']
with open(csvex, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
    for r in sorted(ver, key=lambda z: z['idx']):
        w.writerow({c: r.get(c) for c in cols})
# hashes manifest
with open(os.path.join(HERE, 'SHA256SUMS.txt'), 'w') as f:
    for r in sorted(ver, key=lambda z: z['idx']):
        xz = os.path.join('proofs', f"idx{r['idx']:03d}", 'proof.drat.xz')
        f.write(f"{r['xz_sha256']}  {xz}\n")
    for name in ['common.py','exactcover.cpp','exactcover.exe','gen_instance.py','build_fixed_cnf.py','certify_child.py','certify_pool.py','drat-trim.exe','probe_sat_idx11.py']:
        fp = os.path.join(HERE, name)
        if os.path.exists(fp): f.write(f'{sha256(fp)}  {name}\n')
summary = dict(
    total_orbits=len(ORB), excluded_orbits=len(excl), excluded_weighted_subsets=sum(r['orbit_size'] for r in excl),
    verified_orbits=len(ver), verified_weighted_subsets=sum(r['orbit_size'] for r in ver),
    verified_by_k={str(k): v for k, v in sorted(byk.items())},
    verified_weighted_by_k={str(k): sum(r['orbit_size'] for r in ver if r['k'] == k) for k in sorted(byk)},
    verified_idx=sorted(r['idx'] for r in ver),
    not_verified_excluded=[dict(idx=r['idx'], k=r['k'], orbit_size=r['orbit_size'], status=next((z['status'] for z in rows if z['idx'] == r['idx']), 'NOT_ATTEMPTED')) for r in excl if r['idx'] not in {z['idx'] for z in ver}],
    proof_engine='PySAT caDiCaL195 (with_proof=True), full raw DRAT with deletion lines, verified by tracked-source drat-trim compiled locally',
    total_proof_lines=sum(r.get('proof_lines_total', 0) for r in ver),
    total_deletion_lines=sum(r.get('deletion_lines', 0) for r in ver),
    drat_trim_source_sha256='78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d',
    drat_trim_binary_sha256=sha256(os.path.join(HERE,'drat-trim.exe')),
    total_xz_bytes=sum(r.get('xz_bytes', 0) for r in ver),
    total_raw_proof_bytes=sum(r.get('raw_proof_bytes', 0) for r in ver),
    total_conflicts=sum(r.get('conflicts', 0) for r in ver),
    total_solve_time=sum(r.get('solve_time', 0) for r in ver),
    total_drat_time=sum(r.get('drat_time', 0) for r in ver),
)
json.dump(summary, open(os.path.join(HERE, 'summary.json'), 'w'), indent=1)
print('TOTAL xz bytes', summary['total_xz_bytes'], 'raw bytes', summary['total_raw_proof_bytes'], 'conflicts', summary['total_conflicts'], 'solve', round(summary['total_solve_time'], 1), 'drat', round(summary['total_drat_time'], 1))
allbytes = 0; nfiles = 0
for dp, dn, fn in os.walk(HERE):
    for x in fn:
        allbytes += os.path.getsize(os.path.join(dp, x)); nfiles += 1
print('scratch bytes now', allbytes, '= %.1f MB' % (allbytes / 2**20), 'files', nfiles)
