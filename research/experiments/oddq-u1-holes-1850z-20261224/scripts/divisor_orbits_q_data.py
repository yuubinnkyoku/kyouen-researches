"""DIVISOR-ORBIT-ZEROSUM full M-sweep from extracted data (1850z:
q-parametric version of the 1730z divisor_orbits_q83_data.py;
first q = 1 mod 6 tests: q=73 ncls=72 proper divisors
{1,2,3,4,6,8,9,12,18,24,36}, q=79 ncls=78 {1,2,3,6,13,26,39}).
(K3204 corroboration at the 1630z shadow-exception prime; the 1630z
run of this test was lost in the sandbox reset).

The published divisor_orbits.py rebuilds the model per prime (fine
for q <= 43, too heavy at q = 83).  Its sweep(data) only needs the
extract dict (q, d, ncls, pairs with P/i2/tP), which is exactly
outputs/cprime_data_q83.json.  This driver imports the UNCHANGED
do0_sanity + sweep from divisor_orbits.py and runs them on the
extraction, then writes outputs/divisor_orbits_q83.json in the same
format as the published per-prime outputs.

Expected (1630z measured, theorem says pass set = proper divisors):
  proper divisors of ncls = 84: {1, 2, 3, 4, 6, 7, 12, 14, 21, 28, 42}
  pass set == that set (converse OK, no exceptions).

Usage: python3 scripts/divisor_orbits_q83_data.py
"""
import sys, json, time

sys.path.insert(0, 'scripts')
from divisor_orbits import do0_sanity, sweep


def main():
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 83
    t0 = time.time()
    with open(f'outputs/cprime_data_q{q}.json') as f:
        data = json.load(f)
    do0_sanity(data)
    res = sweep(data)
    res.update({'q': data['q'], 'd': data['d'], 'h': data['h'],
                'ncls': data['ncls'], 'npairs': len(data['pairs']),
                'data_source': f'cprime_data_q{q}.json (stack4 extraction)',
                'time': round(time.time() - t0, 1)})
    with open(f'outputs/divisor_orbits_q{q}.json', 'w') as f:
        json.dump(res, f, indent=1)
    print(f"q={q}: d={res['d']} h={res['h']} ncls={res['ncls']} "
          f"proper={res['expected_set']} pass={res['pass_set']} "
          f"converse={'OK' if res['converse_ok'] else 'VIOLATED'} "
          f"({res['time']}s)", flush=True)
    bad = [r for r in res['rows'] if r['proper_divisor'] and not r['ok']]
    print('proper divisors failing zero-sum:', [r['M'] for r in bad] or 'NONE')


main()
