"""DIVISOR-ORBIT sweep on PUBLISHED extraction data (no re-extract).

Loads the byte-exact published cprime_data_q{q}.json (0630z kit for
q=47/53) and runs the same do0_sanity + sweep as the 1630z
divisor_orbits.py, extending the K3204 extraction-data verification
(1850z addendum covered 59,67,71,73,79,83; 1630z light sweep covered
q=3..43) to the last two extracted primes q=47, 53.
"""
import sys, json, time
sys.path.insert(0, 'scripts')
from divisor_orbits import do0_sanity, sweep

out = []
for q in [47, 53]:
    t0 = time.time()
    data = json.load(open(f'data/cprime_data_q{q}.json'))
    assert data['q'] == q
    do0_sanity(data)
    res = sweep(data)
    res.update({'q': q, 'd': data['d'], 'h': data['h'],
                'ncls': data['ncls'], 'npairs': len(data['pairs']),
                'time': round(time.time() - t0, 1)})
    with open(f'outputs/divisor_orbits_q{q}.json', 'w') as f:
        json.dump(res, f, indent=1)
    print(f"q={q}: d={res['d']} h={res['h']} ncls={res['ncls']} "
          f"proper={res['expected_set']} pass={res['pass_set']} "
          f"converse={'OK' if res['converse_ok'] else 'VIOLATED'} "
          f"({res['time']}s)", flush=True)
    out.append({'q': q, 'd': res['d'], 'h': res['h'], 'ncls': res['ncls'],
                'proper': res['expected_set'], 'pass': res['pass_set'],
                'converse_ok': res['converse_ok'], 'time': res['time']})
with open('outputs/divisor_orbits_q47_q53_summary.json', 'w') as f:
    json.dump(out, f, indent=1)
print('ALL DONE')
