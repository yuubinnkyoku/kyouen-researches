#!/usr/bin/env python3
# build_table.py — merge scanA/scanB into the odd-band [101,199] minM table.
# Combines with K2603 sqmin-table bounds and known first values.
# Usage: python3 build_table.py --scanA .. --scanB .. --sqmin sqmin-table.json \
#          --first first-known.json --json out.json
import json, sys

def main():
    ai = sys.argv.index
    st = {}
    meta = []
    for flag in ('--scanA', '--scanB'):
        sc = json.load(open(sys.argv[ai(flag) + 1]))
        meta.append(sc)
        for q, s in sc['st'].items():
            assert q not in st
            st[q] = s
    sqmin = json.load(open(sys.argv[ai('--sqmin') + 1]))
    first = json.load(open(sys.argv[ai('--first') + 1]))
    outp = sys.argv[ai('--json') + 1]
    rows = []
    for q in range(101, 200, 2):
        s = st[str(q)]
        sq = sqmin.get(str(q), {})
        f = first.get(str(q))
        best = s['best']
        scanBound = best['ncut5'] if best else None
        sqBound = sq.get('sqMin')
        ub = min([x for x in (scanBound, sqBound) if x is not None], default=None)
        rows.append({
            'q0': q, 'minM': s['minM'], 'nPrimGe5': s['nPrimGe5'],
            'bestNcut5': scanBound, 'bestM': best['M'] if best else None,
            'bestSpan': best['span'] if best else None,
            'bestResidue': best['residue'] if best else None,
            'sqMin': sqBound, 'firstKnown': f,
            'firstUpperBound': ub,
            'minMStatus': ('determined' if s['minM'] is not None else 'gt-scan-bound'),
        })
    out = {'scanMeta': [{'mlo': m['mlo'], 'mhi': m['mhi'], 'visitedF': m['visitedF'],
                        'visitedProc': m['visitedProc'], 'secs': m['secs']} for m in meta],
           'rows': rows}
    with open(outp, 'w') as fh:
        json.dump(out, fh, indent=1); fh.write('\n')
    # console table
    print(f"{'q0':>4} {'minM':>12} {'nPrimGe5':>9} {'bestNcut5':>9} {'bestM':>12} {'span':>5} {'sqMin':>5} {'first':>6} {'UB':>5}")
    for r in rows:
        print(f"{r['q0']:>4} {str(r['minM']):>12} {r['nPrimGe5']:>9} {str(r['bestNcut5']):>9} {str(r['bestM']):>12} {str(r['bestSpan']):>5} {str(r['sqMin']):>5} {str(r['firstKnown']):>6} {str(r['firstUpperBound']):>5}")

if __name__ == '__main__':
    main()
