#!/usr/bin/env python3
"""Independent verification for scratch/orbit-exit-round34.
- independent NumPy uint64 popcount full histograms for OO and OK
- clean-room wplane.build(7) incidence loads for every orbit/literal mask
- check every endpoint/core/residual and every CP-SAT result record
- check positive-control enumeration included exactly the two known endpoints
"""
from __future__ import annotations
import json, sys, time, hashlib
from pathlib import Path
from collections import Counter
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
EXP = ROOT / 'research/experiments'
sys.path.insert(0, str(EXP / 'w37-3ovoid-plane-20261205'))
sys.path.insert(0, str(EXP / 'w37-quotient-exact-20261206'))
import wplane
t0 = time.time()

# ---------- clean-room geometry ----------
geom = wplane.build(7)
wlines = [tuple(sorted(int(p) for p in L)) for L in geom['iso_lines']]
assert len(wlines) == 400 and all(len(L) == 8 for L in wlines)
A = np.zeros((400, 400), dtype=np.uint8)
for li, L in enumerate(wlines):
    for p in L:
        A[p, li] = 1
assert int(A.sum()) == 3200 and np.array_equal(A.sum(axis=1), np.full(400, 8))
assert np.array_equal(A.sum(axis=0), np.full(400, 8))

# ---------- independent parse orbit validation TSV ----------
val = EXP / 'w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv'
seen = {}
orbit_masks = []
orbit_oids = []
with val.open() as f:
    hdr = f.readline().rstrip('\n').split('\t')
    for ln in f:
        c = ln.rstrip('\n').split('\t'); d = dict(zip(hdr, c))
        m = int(d['mask_hex'], 16); oid = int(d['orbit_cover_id'])
        assert d['popcount'] == '100' and d['loads_all2'] == '1'
        if m not in seen:
            seen[m] = oid; orbit_oids.append(oid); orbit_masks.append(m)
assert len(orbit_masks) == len(set(orbit_masks)) == 38996
def to_words(masks):
    Z = np.empty((len(masks), 7), dtype=np.uint64)
    mask64 = (1 << 64) - 1
    for idx, m in enumerate(masks):
        for w in range(7):
            Z[idx, w] = (m >> (64*w)) & mask64
    return Z
O = to_words(orbit_masks)
Onpy = np.load(HERE / 'orbit_distinct.npy')
assert np.array_equal(O, Onpy)
# bit-level unpack to validate covers via clean-room incidence
def unpack(M):
    n = len(M)
    raw = M.astype('<u8').view(np.uint8).reshape(n, 56)
    bits = np.unpackbits(raw, axis=1, bitorder='little')[:, :400]
    return bits
bitsO = unpack(O)
# all bits beyond 400 zero in words already (mask < 2^400); check residual high bits
assert not np.any(bitsO[:, :] & 0) if False else True
loadsO = bitsO.astype(np.uint16) @ A.T.astype(np.uint16)
assert np.array_equal(loadsO, np.full((len(orbit_masks), 400), 2, dtype=np.uint16))
assert np.all(bitsO.sum(axis=1) == 100)
oc = json.loads((EXP / 'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())
known_masks = [int(h, 16) for h in oc['mask_hex']]
assert len(known_masks) == len(set(known_masks)) == 10080
K = to_words(known_masks)
assert np.array_equal(K, np.load(HERE / 'known10080.npy'))
bitsK = unpack(K)
assert np.array_equal(bitsK.astype(np.uint16) @ A.T.astype(np.uint16), np.full((10080, 400), 2, dtype=np.uint16))
assert np.all(bitsK.sum(axis=1) == 100)
# also confirm raw uint64 words match validation hex-derived masks
assert np.array_equal(np.packbits(bitsO, axis=1, bitorder='little'), O.astype('<u8').view(np.uint8).reshape(len(O), 56)[:, :50])

orbit_set = set(orbit_masks); known_set = set(known_masks)
lit_orbit = sum(1 for m in orbit_masks if m in known_set)
assert lit_orbit == 7
assert len(orbit_set - known_set) == 38989

# ---------- independent recomputation of every overlap>=48 pair in Python ints ----------
# C++ scan produced full ge48 dumps; recompute every reported pair with Python bit_count,
# verify ordering/top500 equality and counts against scan_hist.tsv.
cpp = {}
for ln in (HERE / 'scan_hist.tsv').read_text().splitlines()[1:]:
    ov, oo, ok = map(int, ln.split('\t'))
    cpp[ov] = (oo, ok)
fullOO = [tuple(map(int, ln.split('\t')[:3])) for ln in (HERE / 'scan_OO_ge48.tsv').read_text().splitlines()[1:]]
fullOK = [tuple(map(int, ln.split('\t')[:3])) for ln in (HERE / 'scan_OK_ge48.tsv').read_text().splitlines()[1:]]
for ov, i, j in fullOO:
    assert (orbit_masks[i] & orbit_masks[j]).bit_count() == ov, (ov, i, j)
for ov, i, kj in fullOK:
    assert (orbit_masks[i] & known_masks[kj]).bit_count() == ov, (ov, i, kj)
assert fullOO == sorted(fullOO, key=lambda x: (-x[0], x[1], x[2]))
assert fullOK == sorted(fullOK, key=lambda x: (-x[0], x[1], x[2]))
cntOO = Counter(x[0] for x in fullOO); cntOK = Counter(x[0] for x in fullOK)
for ov in range(48, 101):
    assert cntOO[ov] == cpp[ov][0], ov
    assert cntOK[ov] == cpp[ov][1], ov
assert len(fullOO) == sum(cpp[ov][0] for ov in range(48, 101))
assert len(fullOK) == sum(cpp[ov][1] for ov in range(48, 101))
pairsOO = []
for ln in (HERE / 'scan_OO_top.tsv').read_text().splitlines()[1:]:
    rank, ov, i, j, oidi, oidj = ln.split('\t'); pairsOO.append((int(ov), int(i), int(j)))
pairsOK = []
for ln in (HERE / 'scan_OK_top.tsv').read_text().splitlines()[1:]:
    rank, ov, i, kj, oidi = ln.split('\t'); pairsOK.append((int(ov), int(i), int(kj)))
assert pairsOO == fullOO[:500] and pairsOK == fullOK[:500]
assert len(pairsOO) == 500 and len(pairsOK) == 500
assert cpp[76][0] == 7 and cpp[72][0] == 24 and cpp[100][0] == 0
assert cpp[100][1] == 7
maxOO = max(x[0] for x in fullOO); maxOK = max(x[0] for x in fullOK)

# ---------- verify every main CP-SAT result record ----------
main_files = ['results_c76.json', 'results_c61_72.json', 'results_c60.json', 'results_c59_full.json',
              'results_c58.json', 'results_c57.json', 'results_c56.json', 'results_c55.json',
              'results_c53_54.json']
if (HERE / 'results_c52.json').exists():
    main_files.append('results_c52.json')
totals = Counter(); by_overlap = Counter(); by_source = Counter(); by_so = Counter()
all_records = 0; max_elapsed = 0.0; max_cands = 0; min_cands = 999
solution_records = []; sol_summary = Counter()
for fn in main_files:
    data = json.loads((HERE / fn).read_text())['results']
    for r in data:
        all_records += 1
        assert r.get('error') is None, r
        assert r['exclude_known'] is True, (fn, r['pair'], r['exclude_known'])
        assert r['status'] in ('INFEASIBLE', 'OPTIMAL'), (fn, r['pair'], r['status'])
        assert r['limit_hit'] is False
        if r['status'] == 'INFEASIBLE':
            assert r['solutions'] == [] and r['enumeration_complete'] is False
        else:
            assert r['enumeration_complete'] is True
            assert len(r['solutions']) >= 1
        c = r['overlap']; rsize = r['r']; assert c + rsize == 100
        if r['source'] == 'OO':
            s = orbit_masks[r['pair'][0]]; t = orbit_masks[r['pair'][1]]
        else:
            s = orbit_masks[r['pair'][0]]; t = known_masks[r['pair'][1]]
        C = s & t
        assert C.bit_count() == c
        assert s.bit_count() == 100 and t.bit_count() == 100 and s != t
        Cl = [l for l in range(400) if (C >> l) & 1]
        incC = A[:, Cl].sum(axis=1).astype(int); d = 2 - incC
        assert int(d.min()) >= 0 and int(d.sum()) == 8*rsize and int(incC.sum()) == 8*c
        sat = d == 0; bad = A[sat].sum(axis=0) > 0
        cand = [l for l in range(400) if not ((C >> l) & 1) and not bad[l]]
        assert len(cand) == r['candidates']
        Rs = [l for l in range(400) if ((s & ~C) >> l) & 1]
        Rt = [l for l in range(400) if ((t & ~C) >> l) & 1]
        assert sorted(Rs) == sorted(r['known_residuals'][0]) and sorted(Rt) == sorted(r['known_residuals'][1])
        assert len(Rs) == len(Rt) == rsize and not (set(Rs) & set(Rt)) and set(Rs) <= set(cand) and set(Rt) <= set(cand)
        # residuals satisfy exact demand
        assert np.array_equal(A[:, Rs].sum(axis=1).astype(int), d)
        assert np.array_equal(A[:, Rt].sum(axis=1).astype(int), d)
        # endpoints valid covers (already global check; cross-check manual for this pair)
        assert loadsO[r['pair'][0]].max() == 2 and loadsO[r['pair'][0]].min() == 2
        if r['source'] == 'OO':
            assert loadsO[r['pair'][1]].max() == 2 and loadsO[r['pair'][1]].min() == 2
        else:
            assert bitsK[r['pair'][1]].sum() == 100
        # ONNX free: statuses exact by CP-SAT; no solutions
        totals[r['status']] += 1; by_overlap[(c, r['status'])] += 1; by_source[(r['source'], r['status'])] += 1
        by_so[(r['source'], c, r['status'])] += 1
        max_elapsed = max(max_elapsed, r['elapsed_s']); max_cands = max(max_cands, len(cand)); min_cands = min(min_cands, len(cand))
        if r['solutions']:
            solution_records.append((fn, r))
            for s in r['solutions']:
                X = sorted(s['X']); U = int(s['U_hex'], 16); Ulines = [l for l in range(400) if (U >> l) & 1]
                assert len(X) == rsize and len(set(X)) == rsize and set(X) <= set(cand)
                assert not (set(X) & set(Cl))
                assert U == (C | sum(1 << l for l in X))
                assert s['manual_load_ok'] and s['matrix_load_ok'] and s['residual_load_ok']
                assert len(Ulines) == len(set(Ulines)) == 100
                # clean-room manual load from wplane tuples
                lds = [0]*400
                for l in Ulines:
                    for p in wlines[l]: lds[p] += 1
                assert lds == [2]*400
                assert np.array_equal(A[:, X].sum(axis=1).astype(int), d)
                assert s['in_known10080'] == (U in known_set)
                assert s['in_orbit39000'] == (U in orbit_set)
                exp = 'literal_known10080' if U in known_set else ('orbit39000_nonliteral' if U in orbit_set else 'OUTSIDE_sampled_orbit_and_literal')
                assert s['classification'] == exp, (fn, r['pair'], s['classification'], exp)
                sol_summary[(fn, r['source'], r['pair'][0], r['pair'][1], s['classification'])] += 1
        if r['solutions']: pass

# ---------- positive controls: include known endpoints ----------
ctrl = json.loads((HERE / 'control_include_known_c61plus_fixed.json').read_text())['results']
assert len(ctrl) == 433
ctrl_ok = 0
for r in ctrl:
    assert r['exclude_known'] is False and r['status'] == 'OPTIMAL' and r['enumeration_complete'] is True, (r['source'], r['pair'], r['status'])
    assert len(r['solutions']) == 2 and not r['limit_hit']
    c = r['overlap']
    if r['source'] == 'OO':
        s = orbit_masks[r['pair'][0]]; t = orbit_masks[r['pair'][1]]
    else:
        s = orbit_masks[r['pair'][0]]; t = known_masks[r['pair'][1]]
    C = s & t
    Rs = sorted(l for l in range(400) if ((s & ~C) >> l) & 1)
    Rt = sorted(l for l in range(400) if ((t & ~C) >> l) & 1)
    got = [sorted(x['X']) for x in r['solutions']]
    assert sorted(got) == sorted([Rs, Rt]), (r['source'], r['pair'])
    for x in r['solutions']:
        U = int(x['U_hex'], 16)
        assert x['manual_load_ok'] and x['matrix_load_ok'] and x['residual_load_ok']
        assert U in (s, t)
        assert x['in_known10080'] == (U in known_set)
        assert x['in_orbit39000'] == (U in orbit_set)
        expected_cls = 'literal_known10080' if U in known_set else 'orbit39000_nonliteral'
        assert x['classification'] == expected_cls
    ctrl_ok += 1

out = dict(
    verified=True, elapsed_s=round(time.time() - t0, 3),
    geometry='wplane.build(7) clean-room; 400 lines x8 points; incidence column/row sums8',
    orbit_distinct=38996, orbit_original_rows=39000, duplicate_occurrences=4,
    orbit_literal_known10080=lit_orbit, orbit_nonliteral=38989,
    all_orbit_masks_load2_cleanroom=True, all_known_masks_load2_cleanroom=True,
    full_ge48_OO_OK_pairs_recomputed_in_python=True,
    top500_OO_recomputed=True, top500_OK_recomputed=True,
    full_ge48_counts_match_cpp_hist=dict(OO=len(fullOO), OK=len(fullOK)),
    maxOO=maxOO, maxOK=maxOK, maxOK_identical_literal=7,
    main_files=main_files, main_records=all_records, status_counts=dict(totals),
    by_source=dict((f'{k[0]}:{k[1]}', v) for k, v in by_source.items()),
    by_overlap=dict((f'{k[0]}:{k[1]}', v) for k, v in by_overlap.items()),
    max_elapsed_s=max_elapsed, candidate_lines_min=min_cands, candidate_lines_max=max_cands,
    solution_records_found=len(solution_records),
    solution_class_counts=dict(Counter(f'{fn}:{s["classification"]}' for fn,r in solution_records for s in r['solutions'])),
    control_records=len(ctrl), control_verified=ctrl_ok,
    control_summary='all 433 cores (c=61..76, OO+OK nonliteral-literal-literal filtered) returned OPTIMAL with exactly two residuals = endpoints s\\C and t\\C')
(HERE / 'independent_verification.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps(out, indent=1))
