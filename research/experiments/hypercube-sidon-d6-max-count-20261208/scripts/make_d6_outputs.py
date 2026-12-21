#!/usr/bin/env python3
"""Build publication outputs for the d=6 maximum-Sidon-set census.

Reads the per-sub-job JSONs in output/d6_count (all 1953 (w,p,r) signatures),
writes:
  - output/d6_subjob_summary.jsonl      compact one-line-per-job summary
    (split into parts under 64 KiB: d6_subjob_summary_1of2.jsonl etc.)
  - output/d6_aggregate.json            N0, TOTAL, per-(w,p), checks
  - output/fixcheck_summary.json       r<p-fix full-split recalibration
"""
import json
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D6 = os.path.join(BASE, 'output', 'd6_count')
OUT = os.path.join(BASE, 'output')

D, TARGET = 6, 15


def main():
    queue = []
    for line in open(os.path.join(D6, 'queue.txt')):
        a, b, c = map(int, line.split())
        queue.append((a, b, c))

    rows = []
    verify_fail = 0
    for (w, p, r) in queue:
        f = os.path.join(D6, f'j_w{w}_p{p}_r{r}.json')
        j = json.load(open(f))
        assert (j['w'], j['p'], j['r']) == (w, p, r), f
        verify_fail += j['verifyFail']
        rows.append({'w': w, 'p': p, 'r': r, 'count': j['count'],
                     'nodes': j['nodes'], 'elapsed_s': j['elapsed_s']})

    n0 = sum(e['count'] for e in rows)
    total = (2 ** D) * n0 // TARGET
    per_wp = {}
    for e in rows:
        per_wp.setdefault((e['w'], e['p']), 0)
        per_wp[(e['w'], e['p'])] += e['count']

    agg = {
        'd': D, 'target': TARGET, 'subjobs': len(rows),
        'N0_0containing': n0,
        'N0_mod_target': n0 % TARGET,
        'TOTAL': total,
        'identity': 'TOTAL = 2^d * N0 / target',
        'identity_check': total * TARGET == (2 ** D) * n0,
        'verifyFail_total': verify_fail,
        'nodes_total': sum(e['nodes'] for e in rows),
        'elapsed_s_total': round(sum(e['elapsed_s'] for e in rows), 1),
        'per_wp': [{'w': w, 'p': p, 'count': c} for (w, p), c in sorted(per_wp.items())],
    }

    with open(os.path.join(OUT, 'd6_aggregate.json'), 'w') as f:
        json.dump(agg, f, indent=1)

    # compact JSONL, chunked under 64 KiB
    lines = [json.dumps(e, separators=(',', ':')) for e in rows]
    chunk, chunks, cur = 40000, [], []
    for ln in lines:
        cur.append(ln)
        if sum(len(x) + 1 for x in cur) > chunk:
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    n = len(chunks)
    for i, ch in enumerate(chunks, 1):
        with open(os.path.join(OUT, f'd6_subjob_summary_{i}of{n}.jsonl'), 'w') as f:
            f.write('\n'.join(ch) + '\n')

    # fixcheck summary (r<p validation fix recalibration)
    fx = {}
    for name, exp in [('d4', 105), ('d5', 72)]:
        entry = {}
        for lang in ['js', 'py']:
            js = [json.loads(l) for l in open(os.path.join(BASE, 'output', 'fixcheck', f'result_{name}_{lang}.txt')) if l.strip()]
            entry[lang] = {'jobs': len(js), 'sum': sum(e['count'] for e in js),
                          'verifyFail': sum(e.get('verifyFail', 0) for e in js)}
        entry['per_job_js_eq_py'] = all(
            a['count'] == b['count'] for a, b in
            zip([json.loads(l) for l in open(os.path.join(BASE, 'output', 'fixcheck', f'result_{name}_js.txt')) if l.strip()],
                [json.loads(l) for l in open(os.path.join(BASE, 'output', 'fixcheck', f'result_{name}_py.txt')) if l.strip()]))
        entry['published_N0'] = exp
        entry['match'] = entry['js']['sum'] == exp and entry['py']['sum'] == exp and entry['per_job_js_eq_py']
        fx[f'full_split_{name}'] = entry
    with open(os.path.join(OUT, 'fixcheck_summary.json'), 'w') as f:
        json.dump(fx, f, indent=1)

    print(json.dumps({'N0': n0, 'TOTAL': total, 'N0_mod_15': n0 % TARGET,
                      'verifyFail': verify_fail, 'subjobs': len(rows),
                      'jsonl_parts': n, 'fixcheck': {k: v['match'] for k, v in fx.items()}}))


if __name__ == '__main__':
    main()
