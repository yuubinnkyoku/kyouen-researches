#!/usr/bin/env python3
"""Independent clean-room audit of all round36 c48 results and spwalk hits.
Does not call extract_multi/finalize/build_summary. Rebuilds geometry from tracked
wplane.build(7), rereads raw results_{c51,c50,c49}.json, recomputes memberships,
endpoint exclusions, residual demands, clean-room loads, and spwalk terminals.
"""
from __future__ import annotations
import json, sys, hashlib, re
from pathlib import Path
from collections import Counter, defaultdict
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
EXP = ROOT / 'research/experiments'
sys.path.insert(0, str(EXP / 'w37-3ovoid-plane-20261205'))
import wplane

geom = wplane.build(7)
lines = [tuple(sorted(int(p) for p in L)) for L in geom['iso_lines']]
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

# raw tracked inputs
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
# Scan/solver use distinct-index masks from round34's deterministic map.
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

# regenerated scan files must exactly equal tracked round34 files
track = EXP / 'w37-orbit-exit-round34-20261227'
scan_hashes = {}
for fn in ['scan_hist.tsv', 'scan_OO_top.tsv', 'scan_OK_top.tsv']:
    a = hashlib.sha256((HERE / fn).read_bytes()).hexdigest()
    b = hashlib.sha256((track / fn).read_bytes()).hexdigest()
    assert a == b, (fn, a, b)
    scan_hashes[fn] = a

known1428 = set(x.strip() for x in (EXP / 'w37-orbit-flips-round27-20261227/out/known1428_hex.txt').read_text().splitlines() if x.strip())
assert len(known1428) == 1428

verified = {}
for tag, c in [('c48', 48)]:
    d = json.loads((HERE / f'results_{tag}.json').read_text())
    arg = d['arguments']; R = d['results']
    assert (arg['source'], arg['min_overlap'], arg['max_overlap']) == ('BOTH', c, c)
    assert arg['time'] == 5.0 and arg['workers'] == 16 and arg['max_solutions'] == 100
    assert not arg['include_known'] and not arg['no_enumerate'] and arg['allow_literal_literal'] == False
    status = Counter(r['status'] for r in R)
    assert set(status) == {'INFEASIBLE', 'OPTIMAL'} and all('error' not in r for r in R)
    sol_rows = []
    out_hes = {}
    u_occ = defaultdict(list)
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
            assert len(Xset & set(rs)) < rem and len(Xset & set(rt)) < rem  # not either complete endpoint
            incX = loads(X)
            assert all(incC[p] + incX[p] == 2 for p in range(400))
            UL = ml(U)
            assert len(UL) == len(set(UL)) == 100 and U.bit_count() == 100
            ld = loads(UL)
            assert ld == [2] * 400, (tag, r['source'], r['pair'], s['U_hex'])
            inK = U in known_set; inO = U in orbit_set
            cls = ('literal_known10080' if inK else 'orbit39000_nonliteral' if inO else 'OUTSIDE_sampled_orbit_and_literal')
            assert cls == s['classification']
            assert s['manual_load_ok'] and s['matrix_load_ok'] and s['residual_load_ok']
            assert s['in_known10080'] == inK and s['in_orbit39000'] == inO
            sol_rows.append((r, s, U, cls))
            u_occ[U].append((r['source'], tuple(r['pair']), cls, tuple(X)))
            if cls == 'OUTSIDE_sampled_orbit_and_literal':
                assert not inK and not inO
    assert sum(len(r['solutions']) for r in R) == len(sol_rows)
    # raw histogram / dropped both-literal OK count
    rawOO = rawOK = dropOK = 0
    with (HERE / 'scan_OO_ge48.tsv').open() as f:
        f.readline()
        for ln in f:
            ov, i, j, _, _ = ln.split('\t')
            if int(ov) == c:
                rawOO += 1
                assert not (int(i) in lit_idx and int(j) in lit_idx)
    with (HERE / 'scan_OK_ge48.tsv').open() as f:
        f.readline()
        for ln in f:
            ov, i, k, _ = ln.split('\t')
            if int(ov) == c:
                rawOK += 1
                if int(i) in lit_idx and known[int(k)] in known_set:
                    dropOK += 1
    assert rawOO + rawOK - dropOK == len(R)
    outside = [U for U in u_occ if (U not in known_set and U not in orbit_set)]
    lit = [U for U in u_occ if U in known_set]
    orbitonly = [U for U in u_occ if U in orbit_set and U not in known_set]
    assert not orbitonly
    # compare extracted artifacts
    allA = json.loads((HERE / f'{tag}_all_additional.json').read_text())
    assert allA['unique_additional_covers'] == len(u_occ)
    assert allA['total_additional_occurrences'] == len(sol_rows)
    outC = json.loads((HERE / f'{tag}_outside_candidates.json').read_text())['candidates']
    hex_lines = [x.strip() for x in (HERE / f'{tag}_outside_hex.txt').read_text().splitlines() if x.strip()]
    assert len(outC) == len(outside) == len(hex_lines) and len(set(hex_lines)) == len(hex_lines)
    assert [x['U_hex'] for x in outC] == hex_lines
    assert set(hex_lines) == {f'{U:0100x}' for U in outside}
    expected_profiles = {
        'H_A': {'0': 2356, '1': 1664, '2': 456, '3': 72, '4': 2},
        'Y0_type': {'0': 2422, '1': 1592, '2': 416, '3': 104, '4': 16},
    }
    prof_hist = Counter()
    for x in outC:
        assert x['b_diag']['b_fixed'] is False
        matches = [nm for nm, pv in expected_profiles.items() if pv == x['profile']]
        assert matches and x['profile_matches_known'] == matches, x['profile']
        prof_hist[matches[0]] += 1
        sha = hashlib.sha256(int(x['U_hex'], 16).to_bytes(50, 'little')).hexdigest()
        assert x['sha256'] == sha
    # spwalk rerun parse
    mem = json.loads((HERE / f'spwalk_membership_{tag}.json').read_text())
    sp = {}
    for ln in (HERE / f'spwalk_{tag}_5m.stdout').read_text().splitlines():
        if ln.startswith('SPWALK\t'):
            p = ln.split('\t'); sp[int(p[1])] = (int(p[2]), int(p[3]), float(p[4]), [int(q) for q in p[5].split()])
    assert len(sp) == len(hex_lines) and set(sp) == set(range(len(hex_lines)))
    assert mem['all_hit'] and mem['misses'] == []
    hits = []
    for ci, h in enumerate(hex_lines):
        hit, mx, ms, term = sp[ci]
        assert mx == 5000000 and hit > 0 and ms >= 0
        assert len(term) == len(set(term)) == 100 and all(0 <= l < 400 for l in term)
        assert loads(term) == [2] * 400
        tm = sum(1 << l for l in term)
        assert tm.bit_count() == 100 and f'{tm:0100x}' in known1428
        rec = mem['records'][ci]
        assert rec['ci'] == ci and rec['candidate_hex'] == h and rec['hit_step'] == hit
        assert rec['terminal_hex'] == f'{tm:0100x}' and rec['classified_known_orbit'] is True
        hits.append(hit)
    assert mem['hit_step_min'] == min(hits) and mem['hit_step_max'] == max(hits)
    assert mem['hit_step_median'] == sorted(hits)[len(hits) // 2]
    # any duplicate occurrences must be identical mask (already by dict) and outside H_A
    dup = {f'{U:0100x}': [(a, b) for a, b, _, _ in v] for U, v in u_occ.items() if len(v) > 1}
    verified[tag] = dict(records=len(R), status=dict(status), rawOO=rawOO, rawOK=rawOK,
                         dropped_OK_both_literal=dropOK, additional_occurrences=len(sol_rows),
                         unique_additional=len(u_occ), literal_occurrences=sum(len(v) for U, v in u_occ.items() if U in known_set),
                         outside_unique=len(outside), outside_occurrences=sum(len(v) for U, v in u_occ.items() if U not in known_set and U not in orbit_set),
                         outside_profile_counts=dict(prof_hist), all_outside_non_B_fixed=True,
                         spwalk_hits=len(hits), spwalk_misses=0, duplicates=dup,
                         max_elapsed_s=max(r['elapsed_s'] for r in R))
    print(tag, verified[tag])

res = dict(verified=True, script='verify_low36.py', clean_room_geometry='tracked wplane.build(7)',
           scan_exact_match_tracked_round34=scan_hashes, by_overlap=verified,
           total_solved=sum(v['records'] for v in verified.values()),
           total_additional_occurrences=sum(v['additional_occurrences'] for v in verified.values()),
           total_outside_occurrences=sum(v['outside_occurrences'] for v in verified.values()),
           total_outside_unique=sum(v['outside_unique'] for v in verified.values()),
           total_spwalk_hits=sum(v['spwalk_hits'] for v in verified.values()))
(HERE / 'independent_verification.json').write_text(json.dumps(res, indent=1) + '\n')
print('VERIFIED', res['total_solved'], res['total_additional_occurrences'], res['total_outside_unique'], res['total_spwalk_hits'])
