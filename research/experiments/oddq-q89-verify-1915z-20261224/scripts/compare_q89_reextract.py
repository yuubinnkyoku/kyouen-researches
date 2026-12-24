"""q=89 geometry re-extraction comparison (this session, 1915z fastlane).

The published q=89 extraction (K3206, 1730z fastlane, fast5 stack) is the
single source of every q=89 number.  verify_q89_independent.py re-derives
all claims from the published DATA json with fresh implementations; this
script closes the remaining gap by re-running the geometry pipeline itself
(fast5 stack, same verified tools) and comparing the regenerated data:

  - outputs/cprime_data_q89_reextract.json   (this session, fresh run)
  - outputs/cprime_data_q89.json            (published, byte-exact copy)

deep-equal with the wall-clock 'time' field stripped, plus the core
numbers (dim ker B, det E, det C, CR3) against the published core json.
Combined with verify_q89_independent.py this makes the full chain
geometry -> data -> claims independently confirmed.

Usage:  python3 scripts/compare_q89_reextract.py
Writes outputs/compare_q89_reextract.json.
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
    mine = json.load(open('outputs/cprime_data_q89_reextract.json'))
    pub = json.load(open('outputs/cprime_data_q89.json'))
    rec = {
        'data_deep_equal_time_stripped': deep_eq(
            strip_time(mine), strip_time(pub)),
        'n_pairs': len(mine['pairs']),
        'n_sec': len(mine['sec']),
        'mine_time_s': mine.get('time'),
        'published_time_s': pub.get('time'),
    }
    cm = json.load(open('outputs/cprime_core_q89_reextract.json'))
    cp = json.load(open('outputs/cprime_core_q89.json'))
    rec['core'] = {
        'dim_ker_B_match': cm['dim_ker_B'] == cp['dim_ker_B'],
        'detE_match': cm['detE'] == cp['detE'],
        'detC_match': cm['detC'] == cp['detC'],
        'CR3_match': (cm['CR3_dimker_eq_v2detC']
                      == cp['CR3_dimker_eq_v2detC']),
        'mine': {'dim_ker_B': cm['dim_ker_B'],
                 'detE': cm['detE'], 'detC': cm['detC'],
                 'extract_time_s': cm.get('extract_time_s'),
                 'peak_rss_mb': cm.get('peak_rss_mb')},
    }
    rec['all_ok'] = (rec['data_deep_equal_time_stripped']
                     and all(v for v in rec['core'].values()
                             if isinstance(v, bool)))
    with open('outputs/compare_q89_reextract.json', 'w') as f:
        json.dump(rec, f, indent=1)
    print('ALL OK' if rec['all_ok'] else 'MISMATCH')
    print(json.dumps(rec, indent=1))


if __name__ == '__main__':
    main()
