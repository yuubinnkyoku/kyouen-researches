#!/usr/bin/env python3
# check_anchors.py — compare scan4q.js outputs against published anchor values.
# Usage: python3 check_anchors.py --scanA outA.json --scanB outB.json \
#          --anchors anchors-published.json --json check.json
import json, sys

def main():
    ai = sys.argv.index
    scans = []
    for flag in ('--scanA', '--scanB'):
        try:
            scans.append(json.load(open(sys.argv[ai(flag) + 1])))
        except ValueError:
            pass
    anchors = json.load(open(sys.argv[ai('--anchors') + 1]))
    outp = sys.argv[ai('--json') + 1]
    st = {}
    meta = []
    for sc in scans:
        meta.append({'visitedF': sc['visitedF'], 'visitedProc': sc['visitedProc'],
                     'mlo': sc['mlo'], 'mhi': sc['mhi'], 'secs': sc['secs']})
        for q, s in sc['st'].items():
            assert q not in st, 'target overlap: ' + q
            st[q] = s
    results = {}
    nfail = 0
    for q, a in anchors.items():
        s = st.get(q)
        if s is None:
            results[q] = {'status': 'MISSING'}; nfail += 1; continue
        checks = {
            'minM': (s['minM'], a['minM'], s['minM'] == a['minM']),
            'bestNcut5': (s['best']['ncut5'] if s['best'] else None, a['bestNcut5'],
                          (s['best']['ncut5'] if s['best'] else None) == a['bestNcut5']),
        }
        if 'bestM' in a:
            checks['bestM'] = (s['best']['M'] if s['best'] else None, a['bestM'],
                               (s['best']['M'] if s['best'] else None) == a['bestM'])
        if 'nPrimGe5' in a:
            checks['nPrimGe5'] = (s['nPrimGe5'], a['nPrimGe5'], s['nPrimGe5'] == a['nPrimGe5'])
        ok = all(c[2] for c in checks.values())
        if not ok: nfail += 1
        results[q] = {'status': 'OK' if ok else 'FAIL', 'checks': checks, 'src': a['src']}
    # cross-walk consistency: visitedF must be identical across processes
    vf = set(m['visitedF'] for m in meta)
    vp = set(m['visitedProc'] for m in meta)
    out = {'meta': meta, 'visitedF_consistent': len(vf) == 1, 'visitedProc_consistent': len(vp) == 1,
           'nAnchors': len(anchors), 'nFail': nfail, 'anchors': results}
    with open(outp, 'w') as fh:
        json.dump(out, fh, indent=1); fh.write('\n')
    print(json.dumps({'nAnchors': len(anchors), 'nFail': nfail,
                      'visitedF_consistent': len(vf) == 1}))
    for q, r in sorted(results.items(), key=lambda kv: int(kv[0])):
        print(q, r['status'], {k: (v[0], v[1]) for k, v in r.get('checks', {}).items()})

if __name__ == '__main__':
    main()
