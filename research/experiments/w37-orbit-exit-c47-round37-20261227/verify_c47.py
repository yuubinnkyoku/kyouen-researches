#!/usr/bin/env python3
"""Independent clean-room audit of round37 c47 results and spwalk hits.
Adapted from tracked round36 verify_low36.py.  Does not call extract_multi,
finalize_spwalk_multi, annotate_hit_orbits or build_summary_c47.  It replays
raw results_c47.json from tracked geometry, rebuilds raw scan counts from the
scratch ge47 dumps, revalidates all extracted artifacts and raw spwalk stdout,
recomputes outside profiles, and independently maps positive hit terminals to
tracked round36 six-orbit census rows.  It reports new/unmatched/miss anomalies
instead of asserting their absence.  verified=true means internal consistency.
"""
from __future__ import annotations
import json, sys, hashlib
from pathlib import Path
from collections import Counter, defaultdict
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
EXP = ROOT / 'research/experiments'
sys.path.insert(0, str(EXP / 'w37-3ovoid-plane-20261205'))
import wplane

geom = wplane.build(7)
lines = [tuple(sorted(int(p) for p in L)) for L in geom['iso_lines']]
through = geom['lines_through']
assert len(lines) == 400 and all(len(L) == 8 for L in lines)

def ml(m):
    out = []
    while m:
        lb = m & -m
        out.append(lb.bit_length() - 1)
        m ^= lb
    return out

def loads(ls):
    z = [0] * 400
    for l in ls:
        for p in lines[l]:
            z[p] += 1
    return z

# Raw tracked inputs.
val = EXP / 'w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv'
orbit_rows = []
with val.open() as f:
    hdr = f.readline().rstrip('\n').split('\t')
    for ln in f:
        d = dict(zip(hdr, ln.rstrip('\n').split('\t')))
        m = int(d['mask_hex'], 16)
        assert m.bit_count() == 100 and d['popcount'] == '100' and d['loads_all2'] == '1'
        orbit_rows.append((int(d['orbit_cover_id']), m))
orbit_by_oid = dict(orbit_rows)
assert len(orbit_rows) == 39000 and len(orbit_by_oid) == 39000 and len(set(orbit_by_oid.values())) == 38996
orbit_masks = [0] * 38996
with (HERE / 'orbit_distinct_map.tsv').open() as f:
    f.readline()
    for ln in f:
        i, oid, h = ln.rstrip('\n').split('\t')
        orbit_masks[int(i)] = int(h, 16)
        assert orbit_by_oid[int(oid)] == int(h, 16)
assert len(set(orbit_masks)) == 38996 and set(orbit_masks) == set(orbit_by_oid.values())
orbit_set = set(orbit_masks)
known = [int(h, 16) for h in json.loads((EXP / 'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())['mask_hex']]
assert len(known) == 10080 == len(set(known))
known_set = set(known)
lit_idx = {i for i, m in enumerate(orbit_masks) if m in known_set}
assert len(lit_idx) == 7

# Regenerated hist/top files must exactly equal tracked round34 files.
track = EXP / 'w37-orbit-exit-round34-20261227'
scan_hashes = {}
for fn in ['scan_hist.tsv', 'scan_OO_top.tsv', 'scan_OK_top.tsv']:
    a = hashlib.sha256((HERE / fn).read_bytes()).hexdigest()
    b = hashlib.sha256((track / fn).read_bytes()).hexdigest()
    assert a == b, (fn, a, b)
    scan_hashes[fn] = a

known1428 = set(x.strip() for x in (EXP / 'w37-orbit-flips-round27-20261227/out/known1428_hex.txt').read_text().splitlines() if x.strip())
assert len(known1428) == 1428

# Six-orbit PSp classification of known1428 seeds from tracked round36 census.
FULL = EXP / 'w37-full-known-orbit-round36-20261227'
union_path = FULL / 'out/union_membership_49191.tsv'
union_lines = union_path.read_text().splitlines()
uhdr = union_lines[0].split('\t')
o_cols = ['O1_Y0', 'O2_literal_row1', 'O3_literal_row7', 'O4_K3550_row0', 'O5_literal_row34', 'O6_literal_row12']
assert uhdr[2:8] == o_cols and uhdr[8] == 'union'
short = {'O1_Y0': 'O1', 'O2_literal_row1': 'O2', 'O3_literal_row7': 'O3',
         'O4_K3550_row0': 'O4', 'O5_literal_row34': 'O5', 'O6_literal_row12': 'O6'}
expected_profile = {'O1': 'Y0_type', 'O2': 'Y0_type', 'O3': 'H_B',
                    'O4': 'H_A', 'O5': 'H_B', 'O6': 'H_A'}
seed_orbit = {}
seed_orbit_counts = Counter()
for row in range(10080):
    c = union_lines[row + 1].split('\t')
    assert int(c[0]) == row and c[1] == 'literal_known10080' and c[8] == '1'
    bits = [int(x) for x in c[2:8]]
    assert sum(bits) == 1
    sh = short[o_cols[bits.index(1)]]
    seed_orbit[f'{known[row]:0100x}'] = sh
    seed_orbit_counts[sh] += 1
assert seed_orbit_counts == {'O1': 1512, 'O2': 1512, 'O3': 1512, 'O4': 2016, 'O5': 1512, 'O6': 2016}
known1428_orbit_counts = Counter(seed_orbit[h] for h in known1428)
assert sum(known1428_orbit_counts.values()) == 1428

def profile(m):
    L = ml(m)
    adj = [0] * 400
    for p in range(400):
        for l in through[p]:
            adj[l] |= sum(1 << q for q in through[p] if q != l)
    assert all(a.bit_count() == 56 for a in adj)
    hist = Counter()
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            a, b = L[i], L[j]
            if (adj[a] >> b) & 1:
                continue
            hist[(adj[a] & adj[b] & m).bit_count()] += 1
    return {str(k): hist[k] for k in sorted(hist)}, sum(hist.values())

expected_profiles = {
    'H_A': {'0': 2356, '1': 1664, '2': 456, '3': 72, '4': 2},
    'H_B': {'0': 2296, '1': 1744, '2': 476, '3': 32, '4': 2},
    'Y0_type': {'0': 2422, '1': 1592, '2': 416, '3': 104, '4': 16},
}

tag, c = 'c47', 47
d = json.loads((HERE / f'results_{tag}.json').read_text())
arg = d['arguments']; R = d['results']
assert (arg['source'], arg['min_overlap'], arg['max_overlap']) == ('BOTH', c, c)
assert arg['time'] == 5.0 and arg['workers'] == 16 and arg['max_solutions'] == 100
assert not arg['include_known'] and not arg['no_enumerate'] and arg['allow_literal_literal'] == False
status = Counter(r['status'] for r in R)
assert set(status) == {'INFEASIBLE', 'OPTIMAL'} and all('error' not in r for r in R)
sol_rows = []
u_occ = defaultdict(list)
source_status = {}
for src in ['OO', 'OK']:
    rs = [r for r in R if r['source'] == src]
    source_status[src] = dict(solved=len(rs), status=dict(Counter(r['status'] for r in rs)))
for r in R:
    assert r['overlap'] == c and r['r'] == 100 - c
    assert r['limit_hit'] is False
    assert r['exclude_known'] is True and r['max_solutions'] == 100
    if r['source'] == 'OO':
        sm, tm = orbit_masks[int(r['pair'][0])], orbit_masks[int(r['pair'][1])]
    else:
        sm, tm = orbit_masks[int(r['pair'][0])], known[int(r['pair'][1])]
    C = sm & tm
    assert C.bit_count() == c
    rs = ml(sm & ~C); rt = ml(tm & ~C); rem = 100 - c
    assert len(rs) == len(rt) == rem and not (set(rs) & set(rt))
    if r['status'] == 'INFEASIBLE':
        assert r['enumeration_complete'] is False
        assert r['solutions'] == []
        continue
    assert r['status'] == 'OPTIMAL' and r['enumeration_complete'] is True and len(r['solutions']) >= 1
    C_lines = ml(C)
    incC = loads(C_lines)
    for s in r['solutions']:
        X = s['X']; Xset = set(X); U = int(s['U_hex'], 16)
        assert len(X) == len(Xset) == rem and all(0 <= l < 400 for l in X)
        assert not (Xset & set(C_lines))
        assert U == (C | sum(1 << l for l in X))
        assert len(Xset & set(rs)) < rem and len(Xset & set(rt)) < rem
        incX = loads(X)
        assert all(incC[p] + incX[p] == 2 for p in range(400))
        UL = ml(U)
        assert len(UL) == len(set(UL)) == 100 and U.bit_count() == 100
        assert loads(UL) == [2] * 400, (tag, r['source'], r['pair'], s['U_hex'])
        inK = U in known_set; inO = U in orbit_set
        cls = ('literal_known10080' if inK else 'orbit39000_nonliteral' if inO else 'OUTSIDE_sampled_orbit_and_literal')
        assert cls == s['classification']
        assert s['manual_load_ok'] and s['matrix_load_ok'] and s['residual_load_ok']
        assert s['in_known10080'] == inK and s['in_orbit39000'] == inO
        sol_rows.append((r, s, U, cls))
        u_occ[U].append((r['source'], tuple(r['pair']), cls, tuple(X)))
assert sum(len(r['solutions']) for r in R) == len(sol_rows)

# Raw scan counts at c47.
rawOO = rawOK = dropOK = dropOO = 0
with (HERE / 'scan_OO_ge47.tsv').open() as f:
    f.readline()
    for ln in f:
        ov, i, j, _, _ = ln.rstrip('\n').split('\t')
        if int(ov) == c:
            rawOO += 1
            if int(i) in lit_idx and int(j) in lit_idx:
                dropOO += 1
with (HERE / 'scan_OK_ge47.tsv').open() as f:
    f.readline()
    for ln in f:
        ov, i, k, _ = ln.rstrip('\n').split('\t')
        if int(ov) == c:
            rawOK += 1
            if int(i) in lit_idx and known[int(k)] in known_set:
                dropOK += 1
assert dropOO == 0 and rawOO + rawOK - dropOK == len(R)

lit = [U for U in u_occ if U in known_set]
orbitonly = [U for U in u_occ if U in orbit_set and U not in known_set]
outside = [U for U in u_occ if U not in known_set and U not in orbit_set]

# Compare extracted artifacts.
allA = json.loads((HERE / f'{tag}_all_additional.json').read_text())
assert allA['unique_additional_covers'] == len(u_occ)
assert allA['total_additional_occurrences'] == len(sol_rows)
assert Counter(s['classification'] for _, s, _, _ in sol_rows) == Counter(o['classification'] for o in allA['occurrences'])
outC = json.loads((HERE / f'{tag}_outside_candidates.json').read_text())['candidates']
hex_lines = [x.strip() for x in (HERE / f'{tag}_outside_hex.txt').read_text().splitlines() if x.strip()]
assert len(outC) == len(outside) == len(hex_lines) and len(set(hex_lines)) == len(hex_lines)
assert [x['U_hex'] for x in outC] == hex_lines
assert set(hex_lines) == {f'{U:0100x}' for U in outside}
allA_by_hex = {r['U_hex']: r for r in allA['records']}
assert set(allA_by_hex) == {f'{U:0100x}' for U in u_occ}
assert {r['U_hex'] for r in allA['records'] if r['classification'] == 'orbit39000_nonliteral'} == {f'{U:0100x}' for U in orbitonly}

prof_hist = Counter()
recomputed_profiles = {}
unmatched = []
b_fixed_unique = 0
for x in outC:
    U = int(x['U_hex'], 16)
    assert U not in known_set and U not in orbit_set
    sha = hashlib.sha256(U.to_bytes(50, 'little')).hexdigest()
    assert x['sha256'] == sha
    rec = allA_by_hex[x['U_hex']]
    assert rec['sha256'] == sha and rec['profile'] == x['profile'] and rec['skew_pairs'] == x['skew_pairs']
    prof_re, npairs_re = profile(U)
    # A 100-line load-2 cover has 400 adjacent selected pairs (8 per line / 2),
    # hence 4950 - 400 = 4550 skew (non-adjacent) pairs in the profile histogram.
    assert rec['profile'] == prof_re and rec['skew_pairs'] == npairs_re == 4550
    matches = [nm for nm, pv in expected_profiles.items() if pv == prof_re]
    assert x['profile_matches_known'] == matches, (x['U_hex'], prof_re)
    recomputed_profiles[x['U_hex']] = matches
    if matches:
        prof_hist[matches[0]] += 1
    else:
        prof_hist['UNMATCHED'] += 1
        unmatched.append(x['U_hex'])
    bf = bool(x['b_diag']['b_fixed'])
    b_fixed_unique += int(bf)
    # extraction occurrence list must match raw replay for this mask
    expected_occ = [(a, list(b)) for a, b, cc, _ in u_occ[U]]
    got_occ = [(o['source'], o['pair']) for o in x['occurrences']]
    assert got_occ == expected_occ
    assert rec['b_diag'] == x['b_diag']

# Independent spwalk stdout replay + six-orbit terminal classification.
mem = json.loads((HERE / f'spwalk_membership_{tag}.json').read_text())
sp = {}
for ln in (HERE / f'spwalk_{tag}_5m.stdout').read_text().splitlines():
    if ln.startswith('SPWALK\t'):
        p = ln.split('\t'); sp[int(p[1])] = (int(p[2]), int(p[3]), float(p[4]), [int(q) for q in p[5].split()])
assert len(sp) == len(hex_lines) and set(sp) == set(range(len(hex_lines)))
misses = []
hits = []
orbit_counts = Counter()
profile_orbit_counts = Counter()
source_orbit_counts = Counter()
six_consistent = 0
for ci, h in enumerate(hex_lines):
    hit, mx, ms, term = sp[ci]
    assert mx == 5000000 and ms >= 0
    assert len(term) == len(set(term)) == 100 and all(0 <= l < 400 for l in term)
    assert loads(term) == [2] * 400
    tm = sum(1 << l for l in term)
    assert tm.bit_count() == 100
    thex = f'{tm:0100x}'
    rec = mem['records'][ci]
    assert rec['ci'] == ci and rec['candidate_hex'] == h and rec['hit_step'] == hit
    assert rec['terminal_valid'] and rec['terminal_cleanroom_load2']
    assert rec['terminal_hex'] == thex
    if hit > 0:
        assert thex in known1428
        assert rec['terminal_in_tracked_known1428'] is True and rec['classified_known_orbit'] is True
        hits.append(hit)
        sh = seed_orbit[thex]
        assert rec.get('terminal_orbit') == sh, (ci, thex, rec.get('terminal_orbit'), sh)
        matches = recomputed_profiles[h]
        assert rec['profile_matches_known'] == matches
        consistent = expected_profile[sh] in matches
        assert rec.get('orbit_profile_consistent') is consistent
        if consistent:
            orbit_counts[sh] += 1
            profile_orbit_counts[f'{sh}:{expected_profile[sh]}'] += 1
            src = rec['source']
            source_orbit_counts[f'{sh}:{src}'] += 1
        six_consistent += int(consistent)
    else:
        assert rec['classified_known_orbit'] is False
        assert rec.get('terminal_orbit') is None
        misses.append(dict(ci=ci, candidate_hex=h, hit_step=hit, terminal_hex=thex))
assert mem['counts']['classified_known_orbit'] == len(hits)
assert mem['counts']['misses'] == len(misses)
assert mem['all_hit'] == (len(misses) == 0)
assert mem['hit_step_min'] == (min(hits) if hits else None)
assert mem['hit_step_max'] == (max(hits) if hits else None)
assert mem['hit_step_median'] == (sorted(hits)[len(hits)//2] if hits else None)
assert [x['candidate_hex'] for x in mem['records']] == hex_lines
assert [x['U_hex'] for x in outC] == hex_lines
sc = mem['six_orbit_classification']
expected_orbit_counts = {o: orbit_counts.get(o, 0) for o in ['O1', 'O2', 'O3', 'O4', 'O5', 'O6']}
assert sc['orbit_counts'] == expected_orbit_counts
assert sc['profile_orbit_counts'] == dict(sorted(profile_orbit_counts.items()))
assert sc['source_orbit_counts'] == dict(sorted(source_orbit_counts.items()))
assert sc['all_hits_classified_in_six_orbits'] == (len(misses) == 0 and six_consistent == len(hex_lines))
assert sc['orbit_profile_mismatches'] == 0
assert mem['six_orbit_classification_sha256'] == dict(
    orbit_closure=hashlib.sha256((EXP / 'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_bytes()).hexdigest(),
    union_membership_49191=hashlib.sha256(union_path.read_bytes()).hexdigest(),
    known1428_hex=hashlib.sha256((EXP / 'w37-orbit-flips-round27-20261227/out/known1428_hex.txt').read_bytes()).hexdigest())

dups = {f'{U:0100x}': [(a, list(b), cc, list(X)) for a, b, cc, X in v]
        for U, v in u_occ.items() if len(v) > 1}
result_by_overlap = dict(
    overlap=c, records=len(R), status=dict(status), source_status=source_status,
    rawOO=rawOO, rawOK=rawOK, dropped_OK_both_literal=dropOK, dropped_OO_both_literal=dropOO,
    additional_occurrences=len(sol_rows), unique_additional=len(u_occ),
    literal_occurrences=len(lit), orbit39000_nonliteral_unique=len(orbitonly),
    outside_unique=len(outside), outside_occurrences=len(outside),
    outside_profile_counts=dict(prof_hist), unmatched_profiles=unmatched,
    B_fixed_unique=b_fixed_unique, all_outside_non_B_fixed=(b_fixed_unique == 0),
    spwalk_hits=len(hits), spwalk_misses=len(misses),
    spwalk_miss_records=misses,
    spwalk_hit_step_min=min(hits) if hits else None,
    spwalk_hit_step_median=sorted(hits)[len(hits)//2] if hits else None,
    spwalk_hit_step_max=max(hits) if hits else None,
    terminal_six_orbit_counts=expected_orbit_counts,
    known1428_seed_orbit_counts=dict(known1428_orbit_counts),
    terminal_orbit_profile_source_counts=dict(sorted(source_orbit_counts.items())),
    six_orbit_profile_mismatches=len(hex_lines) - six_consistent,
    duplicates=dups, max_elapsed_s=max(r['elapsed_s'] for r in R))
structural_verified = bool(
    len(outside) == len(outC) == len(mem['records'])
    and len(sol_rows) == sum(len(r['solutions']) for r in R))
res = dict(verified=structural_verified, script='verify_c47.py',
           clean_room_geometry='tracked wplane.build(7)',
           scan_exact_match_tracked_round34=scan_hashes,
           scan_threshold=47,
           by_overlap={tag: result_by_overlap},
           total_solved=len(R), total_additional_occurrences=len(sol_rows),
           total_literal_occurrences=len(lit), total_orbit39000_nonliteral_unique=len(orbitonly),
           total_outside_occurrences=len(outside), total_outside_unique=len(outC),
           total_spwalk_hits=len(hits), total_spwalk_misses=len(misses),
           total_unmatched_profiles=len(unmatched), total_outside_B_fixed=b_fixed_unique,
           all_outside_known_six_orbit_by_positive_spwalk=bool(
               len(misses) == 0 and six_consistent == len(hex_lines)),
           # orbit39000-only extras are already known sampled-orbit members
           # (and here also spwalk/O2-confirmed), so they do not make the
           # outcome unexpected.  Unexpected would be an spwalk miss, unmatched
           # profile, outside B-fixed/asymmetric candidate, or unclassified term.
           known_sampled_orbit39000_only_unique=len(orbitonly),
           orbit39000_only_is_known_not_new_orbit=True,
           clean_expected_outcome=bool(
               len(misses) == 0 and six_consistent == len(hex_lines)
               and len(unmatched) == 0 and b_fixed_unique == 0))
(HERE / 'independent_verification.json').write_text(json.dumps(res, indent=1) + '\n')
print('VERIFIED', res['verified'], 'records', len(R), 'occurrences', len(sol_rows),
      'literal', len(lit), 'orbitonly', len(orbitonly), 'outside', len(outC),
      'unmatched', len(unmatched), 'B_fixed', b_fixed_unique)
print('spwalk hits', len(hits), 'misses', len(misses), 'six-orbit', expected_orbit_counts,
      'profile-source', dict(sorted(source_orbit_counts.items())))
print('clean_expected_outcome', res['clean_expected_outcome'])
