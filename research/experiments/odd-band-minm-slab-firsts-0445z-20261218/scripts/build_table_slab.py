#!/usr/bin/env python3
# build_table_slab.py — merge part1 scans ([1,4e8]) with slab scans ((4e8,1e9])
# into the odd-band [101,199] minM table (part3).
# Usage: python3 build_table_slab.py --base scanA.json scanB.json \
#          --slab slabT1.json slabT2.json --sqmin sqmin-table.json \
#          --first first-0445z.json --json out.json
import json, sys

def main():
    ai = sys.argv.index
    base_files = sys.argv[ai('--base') + 1: sys.argv.index('--slab')]
    slab_files = sys.argv[ai('--slab') + 1: sys.argv.index('--sqmin')]
    sqmin = json.load(open(sys.argv[ai('--sqmin') + 1]))
    first = json.load(open(sys.argv[ai('--first') + 1]))
    outp = sys.argv[ai('--json') + 1]

    st = {}
    meta = []
    for f in base_files + slab_files:
        sc = json.load(open(f))
        meta.append({'file': f, 'mlo': sc['mlo'], 'mhi': sc['mhi'],
                     'visitedF': sc['visitedF'], 'visitedProc': sc['visitedProc'],
                     'secs': sc['secs'], 'targets': len(sc['st'])})
        for q, s in sc['st'].items():
            if q not in st:
                st[q] = {'minM': None, 'best': None, 'nPrimGe5': 0, 'sources': []}
            e = st[q]
            e['sources'].append(f)
            if s['minM'] is not None:
                if e['minM'] is None or s['minM'] < e['minM']:
                    e['minM'] = s['minM']
            e['nPrimGe5'] += s['nPrimGe5']
            b = s['best']
            if b is not None and (e['best'] is None or b['ncut5'] < e['best']['ncut5']
                                  or (b['ncut5'] == e['best']['ncut5'] and b['M'] < e['best']['M'])):
                e['best'] = b

    rows = []
    for q in range(101, 200, 2):
        e = st.get(str(q))
        if e is None:
            rows.append({'q0': q, 'minM': None, 'minMStatus': 'not-scanned'})
            continue
        sq = sqmin.get(str(q), {})
        f = first.get(str(q))
        best = e['best']
        scanBound = best['ncut5'] if best else None
        sqBound = sq.get('sqMin')
        ub = min([x for x in (scanBound, sqBound) if x is not None], default=None)
        status = 'determined' if e['minM'] is not None else 'gt-1e9'
        rows.append({
            'q0': q, 'minM': e['minM'], 'minMStatus': status,
            'nPrimGe5': e['nPrimGe5'],
            'bestNcut5': scanBound, 'bestM': best['M'] if best else None,
            'bestSpan': best['span'] if best else None,
            'bestResidue': best['residue'] if best else None,
            'sqMin': sqBound, 'firstKnown': f,
            'firstUpperBound': ub,
            'sources': e['sources'],
        })
    out = {'scanMeta': meta, 'rows': rows}
    with open(outp, 'w') as fh:
        json.dump(out, fh, indent=1); fh.write('\n')
    print(f"{'q0':>4} {'minM':>12} {'status':>10} {'nPrim':>6} {'bestNcut5':>9} {'bestM':>12} {'first':>6}")
    for r in rows:
        print(f"{r['q0']:>4} {str(r['minM']):>12} {r['minMStatus']:>10} {str(r['nPrimGe5']):>6} "
              f"{str(r.get('bestNcut5')):>9} {str(r.get('bestM')):>12} {str(r.get('firstKnown')):>6}")

if __name__ == '__main__':
    main()
