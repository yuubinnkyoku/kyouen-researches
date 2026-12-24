"""Cross-stack double-confirmation record for q=73/79 (U1 holes).

The published q=73/79 extractions (K3205, 1850z fastlane) were produced
with the stack4 minimal stack (fast3 geometry + GF4 singleton + 26-bit
pack).  This session (1915z fastlane) independently re-extracted both
primes with the fast5 stack (point_lines transpose REMOVED, key2li line
recovery, array('i') structures) - a different geometry implementation -
and this script records the comparison:

  - cprime_data_q{q}.json        (this session, fast5)
  - pub1850_cprime_data_q{q}.json (published, stack4)

deep-equal with the wall-clock 'time' field stripped, plus the core
numbers (det E, det C, dim ker B, CR3, factorization) and the post
values (SNF nonunit lists, e2, v2, DIVISOR pass sets) against the
published post JSONs.  The SNF values were computed by snf_local2
(local Smith elimination over Z/p^E) here and by the corank-profile
method in the 1850z kit, so the SNF agreement is also cross-method.

Usage:  python3 scripts/compare_q7379.py
Writes outputs/compare_q7379.json.
"""
import json


def strip_time(o):
    if isinstance(o, dict):
        return {k: ('<TIME>' if k in ('time', 'extract_time_s',
                                      'peak_rss_mb') else strip_time(v))
                for k, v in o.items()}
    if isinstance(o, list):
        return [strip_time(x) for x in o]
    return o


def deep_eq(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        return (set(a) == set(b)
                and all(deep_eq(a[k], b[k]) for k in a))
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(deep_eq(x, y)
                                        for x, y in zip(a, b))
    return type(a) is type(b) and a == b


def main():
    out = {}
    all_ok = True
    for q in (73, 79):
        mine = json.load(open(f'outputs/cprime_data_q{q}.json'))
        pub = json.load(open(f'outputs/pub1850_cprime_data_q{q}.json'))
        rec = {}
        rec['data_deep_equal_time_stripped'] = deep_eq(
            strip_time(mine), strip_time(pub))
        rec['n_pairs'] = len(mine['pairs'])
        rec['n_sec'] = len(mine['sec'])
        cm = json.load(open(f'outputs/cprime_core_q{q}.json'))
        rec['mine'] = {
            'detE': cm['detE'], 'detC': cm['detC'],
            'dim_ker_B': cm['dim_ker_B'],
            'CR3': cm['CR3_dimker_eq_v2detC'],
            'factorization_detC': cm['factorization_detC'],
            'extract_time_s': cm.get('extract_time_s'),
            'peak_rss_mb': cm.get('peak_rss_mb'),
        }
        pm = json.load(open(f'outputs/q{q}_post.json'))
        pp = json.load(open(f'outputs/pub1850_q{q}_post.json'))
        rec['post'] = {
            'detC_match': (pm['detC'] == int(pp['detC'])),
            'snf_C_nonunit_match': (pm['snf_C_nonunit']
                                    == pp['snf_C']['snf_nonunit']),
            'snf_Mp_nonunit_match': (pm['snf_Mp_nonunit']
                                     == pp['snf_Mp']['snf_nonunit']),
            'e2_match': (pm['snf_Mp_e2']
                         == pp['snf_Mp']['e2']),
            'v2_match': pm['v2_detC'] == pp['v2_detC'],
            'CR3_match': pm['CR3'] == pp['CR3'],
            'DIVISOR_pass_match': (
                pm['DIVISOR']['pass_set']
                == json.load(open(
                    f'outputs/pub1850_divisor_orbits_q{q}.json'
                ))['pass_set']),
            'snf_method_note': {
                'this_session': 'snf_local2 (local Smith over Z/p^E)',
                'published': pp['snf_C']['method'],
            },
        }
        rec['all_ok'] = (rec['data_deep_equal_time_stripped']
                         and all(v for v in rec['post'].values()
                                 if isinstance(v, bool)))
        all_ok &= rec['all_ok']
        out[str(q)] = rec
        print(f"q={q}: data deep-equal="
              f"{rec['data_deep_equal_time_stripped']} "
              f"post values all match={all(v for v in rec['post'].values() if isinstance(v, bool))}")
    out['all_ok'] = all_ok
    with open('outputs/compare_q7379.json', 'w') as f:
        json.dump(out, f, indent=1)
    print('ALL OK' if all_ok else 'MISMATCH')


if __name__ == '__main__':
    main()
