#!/usr/bin/env python3
# merge_scans.py — merge multiple scan4q.json outputs (base [1,4e8] + slabs)
# into a single scan-format JSON for loophole_check.py and archiving.
# minM: min over non-null; nPrimGe5: sum; best: the entry with smallest ncut5
# (ties: smallest M). visitedF: max (all scans enumerate m <= their mhi).
# Usage: python3 merge_scans.py --inputs a.json b.json [...] --json out.json
import json, sys

def main():
    ai = sys.argv.index
    files = sys.argv[ai('--inputs') + 1: sys.argv.index('--json')]
    outp = sys.argv[ai('--json') + 1]
    st = {}
    meta = []
    visitedF = 0
    for f in files:
        sc = json.load(open(f))
        meta.append({'file': f, 'mlo': sc['mlo'], 'mhi': sc['mhi'],
                     'visitedF': sc['visitedF'], 'visitedProc': sc['visitedProc'],
                     'secs': sc['secs'], 'targets': sc['targets']})
        visitedF = max(visitedF, sc['visitedF'])
        for q, s in sc['st'].items():
            e = st.setdefault(q, {'minM': None, 'best': None, 'nPrimGe5': 0})
            if s['minM'] is not None:
                if e['minM'] is None or s['minM'] < e['minM']:
                    e['minM'] = s['minM']
            e['nPrimGe5'] += s['nPrimGe5']
            b = s['best']
            if b is not None and (e['best'] is None or b['ncut5'] < e['best']['ncut5']
                                  or (b['ncut5'] == e['best']['ncut5'] and b['M'] < e['best']['M'])):
                e['best'] = b
    out = {'merged': True, 'inputs': meta, 'visitedF': visitedF, 'st': st}
    with open(outp, 'w') as fh:
        json.dump(out, fh, indent=1); fh.write('\n')
    for q in sorted(st, key=int):
        e = st[q]
        print(f"{q:>4} minM={e['minM']} nPrimGe5={e['nPrimGe5']} "
              f"bestNcut5={e['best']['ncut5'] if e['best'] else None} "
              f"bestM={e['best']['M'] if e['best'] else None}")

if __name__ == '__main__':
    main()
