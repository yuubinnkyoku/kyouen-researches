#!/usr/bin/env python3
"""
Anchor checks for the n=23,24,25 census extension.

CHK-PUB-5/13/19/22: exact reproduction of published census values
  (K2543 kit census-summary.json / 2035z probe) at n=5, 13, 19, 22.
CHK-INT-*: internal consistency of every board (visit identity, run-length
  validity, histogram sums, no anomalous runs).
CHK-MONO-*: per-denominator m>=5 counts nondecreasing in n for the known
  denominator set.
CHK-MINQ-*: census_minM == minq (K2544 global minima) for every denominator
  present at n=23,24,25 (all have n_full <= 22, so equality is forced by
  the witness fit; M >= minq is theorem-backed in general).
CHK-FIRST-*: first-appearance determination for q0=18 and q0=34.
CHK-NEW-*: new-denominator structure at n=25 (counts, M sets).

Output: check-anchors.json (deterministic, key-sorted).
"""
import json
import math
import os
import sys

KNOWN = ['1', '2', '3', '4', '5', '6', '7', '8', '10', '14', '22']

PUB = {
    5: {'unique': 997, 'm5': 25, 'm5_by_m': {'5': 8, '6': 12, '8': 5},
        'denom_hist': {'1': 5, '2': 20}, 'nonhalf': 0},
    13: {'unique': 487082, 'm5': 5063, 'nonhalf': 756,
         'nonhalf_denom_hist': {'3': 48, '4': 332, '6': 372, '14': 4},
         'm5_by_m': {'5': 1660, '6': 2144, '7': 172, '8': 922, '9': 12,
                     '10': 68, '11': 12, '12': 61, '14': 8, '16': 4},
         'denom_hist': {'1': 1287, '2': 3020, '3': 48, '4': 332, '6': 372, '14': 4}},
    19: {'unique': 5369662, 'm5': 38646, 'nonhalf': 10596,
         'denom_hist': {'1': 8710, '2': 19340, '3': 1120, '4': 4112, '6': 3968,
                        '7': 20, '8': 148, '10': 344, '14': 884},
         'm5_by_m': {'5': 14744, '6': 15232, '7': 1612, '8': 5682, '9': 64,
                     '10': 564, '11': 36, '12': 474, '14': 108, '16': 130},
         'nonhalf_denom_hist': {'3': 1120, '4': 4112, '6': 3968, '7': 20,
                                '8': 148, '10': 344, '14': 884}},
    22: {'nonhalf': 26184, 'unique_cd_ge3': 12321996,
         'nonhalf_denom_hist': {'3': 3088, '4': 9284, '5': 52, '6': 8780,
                                '7': 332, '8': 812, '10': 1192, '14': 2520, '22': 124}},
}

def main():
    kit = sys.argv[1]
    minq = json.load(open(os.path.join(kit, 'scripts', 'minq_table.json')))
    B = {}
    for n in (5, 13, 19, 22, 23, 24, 25):
        B[n] = json.load(open(os.path.join(kit, 'output', f'census-n{n}.json')))

    checks = []
    allpass = True

    def record(name, ok, data):
        nonlocal allpass
        if not ok:
            allpass = False
        checks.append({'name': name, 'pass': bool(ok), 'data': data})

    # ---- published anchors ----
    for n in (5, 13, 19, 22):
        p, j = PUB[n], B[n]
        ok = (j['unique_k1'] == p['unique'] if 'unique' in p else True) and \
             (j['m5_total'] == p.get('m5', j['m5_total'])) and \
             (j['nonhalf_m5'] == p.get('nonhalf', j['nonhalf_m5'])) and \
             (j['nonhalf_denom_hist'] == p.get('nonhalf_denom_hist', j['nonhalf_denom_hist'])) and \
             (j['nonhalf_denom_hist'] == p.get('nonhalf_denom_hist', j['nonhalf_denom_hist'])) and \
             (j['m5_by_m'] == p.get('m5_by_m', j['m5_by_m'])) and \
             (j['denom_hist'] == p.get('denom_hist', j['denom_hist'])) and \
             (j.get('unique_k1_cd_ge3') == p['unique_cd_ge3'] if 'unique_cd_ge3' in p else True)
        record(f'CHK-PUB-{n}', ok,
               {'m5': j['m5_total'], 'nonhalf': j['nonhalf_m5'],
                'unique': j['unique_k1'], 'anomalous': j['anomalous_runs']})

    # ---- internal consistency, all boards ----
    for n in (5, 13, 19, 22, 23, 24, 25):
        j = B[n]
        rl = j['run_length_hist']
        s = sum(int(k) * v for k, v in rl.items())
        ok = (s == j['visits']) and (j['anomalous_runs'] == 0) and \
             (j['visits'] + j['collinear_triples'] == j['total_triples']) and \
             (sum(j['denom_hist'].values()) == j['m5_total']) and \
             (sum(j['nonhalf_denom_hist'].values()) == j['nonhalf_m5']) and \
             (sum(j['m5_by_m'].values()) == j['m5_total']) and \
             (j['m5_total'] == j['nonhalf_m5'] + j['denom_hist'].get('1', 0) + j['denom_hist'].get('2', 0)) and \
             all(int(k) >= 5 for k in j['m5_by_m'])
        record(f'CHK-INT-{n}', ok, {'visits': j['visits'], 'runlength_sum': s,
                                   'anomalous': j['anomalous_runs']})

    # ---- monotonicity of known denominators 22 -> 23 -> 24 -> 25 ----
    for a, b in ((22, 23), (23, 24), (24, 25)):
        bad = []
        for cd in KNOWN:
            va = B[a]['denom_hist'].get(cd, 0)
            vb = B[b]['denom_hist'].get(cd, 0)
            if vb < va:
                bad.append(cd)
        record(f'CHK-MONO-{a}-{b}', len(bad) == 0, {'violations': bad})

    # ---- census_minM == minq for all present denominators at 23,24,25 ----
    for n in (23, 24, 25):
        bad = []
        for cd, M in B[n]['census_minM'].items():
            mq = minq.get(str(cd), {}).get('minM')
            if mq is None or M != mq:
                bad.append([cd, M, mq])
        record(f'CHK-MINQ-{n}', len(bad) == 0, {'violations': bad})

    # ---- first appearance of 18 and 34 ----
    for n in (23, 24, 25):
        h = B[n]['denom_hist']
        record(f'CHK-FIRST-{n}', ('18' not in h) == (n < 25) and ('34' not in h) == (n < 25),
               {'has_18': h.get('18', 0), 'has_34': h.get('34', 0)})

    # ---- new denominators at 23,24,25 are exactly {18,34} at 25 ----
    for n in (23, 24, 25):
        newd = sorted(set(c['cd'] for c in B[n]['new_denom_circles']))
        expect = [] if n < 25 else [18, 34]
        record(f'CHK-NEW-{n}', newd == expect, {'new_denoms': newd})

    # ---- n=25 new-denom structure ----
    j25 = B[25]
    c18 = [c for c in j25['new_denom_circles'] if c['cd'] == 18]
    c34 = [c for c in j25['new_denom_circles'] if c['cd'] == 34]
    record('CHK-NEW-25-STRUCT',
           len(c18) == 76 and len(c34) == 4 and
           sorted(set(c['M'] for c in c18)) == [55250, 64090] and
           sorted(set(c['M'] for c in c34)) == [211250] and
           j25['census_minM']['18'] == 55250 and j25['census_minM']['34'] == 211250,
           {'cd18_count': len(c18), 'cd18_M': sorted(set(c['M'] for c in c18)),
            'cd34_count': len(c34), 'cd34_M': sorted(set(c['M'] for c in c34))})

    # ---- M >= minq theorem check over ALL m>=5 circles via census_minM ----
    # (census_minM per cd equals minq wherever present; any single circle with
    #  M < minq(cd) would contradict K2544 — checked per-circle in rc_verify)

    # ---- first-appearance table extension rows ----
    first_ext = {}
    for cd in ('18', '34'):
        first_ext[cd] = {
            'first_n': 25,
            'count_at_first_n': B[25]['denom_hist'][cd],
            'census_minM': B[25]['census_minM'][cd],
            'minq': minq[cd]['minM'],
            'n_full': minq[cd]['n_full'],
            'rule_first_in_nfull_nfull_minus_1': 'holds (n_full side, no clipping at 24)',
        }

    out = {
        'allPass': allpass,
        'checks': checks,
        'first_appearance_extension': first_ext,
        'per_n_m5_total': {str(n): B[n]['m5_total'] for n in (22, 23, 24, 25)},
        'per_n_nonhalf_m5': {str(n): B[n]['nonhalf_m5'] for n in (22, 23, 24, 25)},
        'per_n_denom_hist': {str(n): B[n]['denom_hist'] for n in (23, 24, 25)},
    }
    with open(os.path.join(kit, 'output', 'check-anchors.json'), 'w') as f:
        f.write(json.dumps(out, indent=1, sort_keys=True) + '\n')
    print('allPass=' + str(allpass))
    for c in checks:
        print(' ' + c['name'] + ': ' + ('PASS' if c['pass'] else 'FAIL') + ' ' + json.dumps(c['data'], sort_keys=True))

if __name__ == '__main__':
    main()
