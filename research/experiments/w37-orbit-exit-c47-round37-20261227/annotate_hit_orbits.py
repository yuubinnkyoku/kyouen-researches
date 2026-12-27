#!/usr/bin/env python3
"""Annotate positive spwalk hits with the known six-orbit PSp classification.

Round37 add-on to tracked round35 finalize_spwalk_multi.py.  It reads only
tracked inputs:
  * the closure order (orbit_closure.json), whose first 10080 masks are the
    literal_known10080 rows 0..10079 of round36's full-orbit census;
  * round36 tracked union_membership_49191.tsv, columns O1..O6;
  * tracked known1428_hex.txt (the spwalk seed list).
A positive constructive spwalk hit ends at a literal known1428 seed and hence
proves membership in the PSp orbit containing that terminal seed.  The orbit
label is looked up from the tracked six-orbit census, not guessed from the
coarse skew-profile (H_A occurs in O4/O6, Y0_type in O1/O2, H_B in O3/O5).
"""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parents[2]
EXP = ROOT / 'research/experiments'
FULL = EXP / 'w37-full-known-orbit-round36-20261227'

ap = argparse.ArgumentParser()
ap.add_argument('--tag', default='c47')
ap.add_argument('--outdir', default=str(Path(__file__).resolve().parent))
args = ap.parse_args()
outdir = Path(args.outdir)

closure_path = EXP / 'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json'
union_path = FULL / 'out/union_membership_49191.tsv'
known1428_path = EXP / 'w37-orbit-flips-round27-20261227/out/known1428_hex.txt'
closure = json.loads(closure_path.read_text())['mask_hex']
assert len(closure) == 10080
union_lines = union_path.read_text().splitlines()
hdr = union_lines[0].split('\t')
o_cols = ['O1_Y0', 'O2_literal_row1', 'O3_literal_row7', 'O4_K3550_row0', 'O5_literal_row34', 'O6_literal_row12']
assert hdr[2:8] == o_cols and hdr[8] == 'union'
short = {'O1_Y0': 'O1', 'O2_literal_row1': 'O2', 'O3_literal_row7': 'O3',
         'O4_K3550_row0': 'O4', 'O5_literal_row34': 'O5', 'O6_literal_row12': 'O6'}
expected_profile = {'O1': 'Y0_type', 'O2': 'Y0_type', 'O3': 'H_B',
                    'O4': 'H_A', 'O5': 'H_B', 'O6': 'H_A'}
seed_orbit = {}
for row in range(10080):
    c = union_lines[row + 1].split('\t')
    assert int(c[0]) == row and c[1] == 'literal_known10080' and c[8] == '1'
    bits = [int(x) for x in c[2:8]]
    assert sum(bits) == 1
    full_name = o_cols[bits.index(1)]
    seed_orbit[closure[row]] = dict(short=short[full_name], column=full_name,
                                    census_orbit=short[full_name] + '_' + full_name.split('_', 1)[1],
                                    row=row)
known1428 = [x.strip() for x in known1428_path.read_text().splitlines() if x.strip()]
assert len(known1428) == len(set(known1428)) == 1428 and all(h in seed_orbit for h in known1428)

mem_path = outdir / f'spwalk_membership_{args.tag}.json'
mem = json.loads(mem_path.read_text())
assert mem['tag'] == args.tag and len(mem['records']) == mem['counts']['covers']
orbit_counts = Counter()
profile_orbit_counts = Counter()
source_orbit_counts = Counter()
mismatches = []
for rec in mem['records']:
    info = seed_orbit.get(rec.get('terminal_hex'))
    rec['terminal_orbit'] = info['short'] if info else None
    rec['terminal_orbit_column'] = info['column'] if info else None
    rec['terminal_seed_row_in_literal'] = info['row'] if info else None
    rec['orbit_profile_expected'] = expected_profile.get(rec['terminal_orbit'])
    rec['orbit_profile_consistent'] = bool(
        rec['classified_known_orbit'] and rec['terminal_orbit'] is not None
        and rec['orbit_profile_expected'] in rec.get('profile_matches_known', []))
    if rec['terminal_orbit'] is not None and rec['orbit_profile_consistent']:
        orbit_counts[rec['terminal_orbit']] += 1
        profile_orbit_counts[(rec['terminal_orbit'], rec['orbit_profile_expected'])] += 1
        source_orbit_counts[(rec['terminal_orbit'], rec['source'])] += 1
    elif rec['classified_known_orbit']:
        mismatches.append(rec)

mem['six_orbit_classification'] = dict(
    source='tracked round36 full-known-orbit census union_membership_49191.tsv rows 0..10079',
    rule='positive spwalk hit terminal is a literal known1428 member; candidate is in the PSp orbit of that terminal seed',
    orbit_counts={o: orbit_counts.get(o, 0) for o in ['O1', 'O2', 'O3', 'O4', 'O5', 'O6']},
    profile_orbit_counts={f'{o}:{p}': n for (o, p), n in sorted(profile_orbit_counts.items())},
    source_orbit_counts={f'{o}:{s}': n for (o, s), n in sorted(source_orbit_counts.items())},
    all_hits_classified_in_six_orbits=bool(len(mismatches) == 0 and len(mem['records']) == sum(orbit_counts.values())),
    orbit_profile_mismatches=len(mismatches),
)
mem['six_orbit_classification_sha256'] = dict(
    orbit_closure=hashlib.sha256(closure_path.read_bytes()).hexdigest(),
    union_membership_49191=hashlib.sha256(union_path.read_bytes()).hexdigest(),
    known1428_hex=hashlib.sha256(known1428_path.read_bytes()).hexdigest(),
)
mem_path.write_text(json.dumps(mem, indent=1) + '\n')
print('six-orbit counts', mem['six_orbit_classification']['orbit_counts'])
print('profile-orbit counts', mem['six_orbit_classification']['profile_orbit_counts'])
print('source-orbit counts', mem['six_orbit_classification']['source_orbit_counts'])
print('all hits classified', mem['six_orbit_classification']['all_hits_classified_in_six_orbits'],
      'mismatches', len(mismatches))
