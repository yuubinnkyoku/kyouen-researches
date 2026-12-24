"""Mixed-pair C2b sign law check on census:
   chi(A_{C0}) * chi(s_{Cn}) = chN (=chi(-1)) if crossed, = 1 if parallel.
Also: what is the relation between the two rows' (A,B,C,s,t) in each pair?
"""
import json
import os
import os


def chi(q, a):
    a %= q
    if a == 0:
        return 0
    return 1 if pow(a, (q - 1) // 2, q) == 1 else -1


def main():
    data = json.load(open(os.environ.get('ANCHORINV', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'oddq-anchorinv-1330z-20261224', 'outputs', 'anchor_invariants.json'))))
    for blk in data:
        q = blk['q']
        chN = chi(q, q - 1)
        rows = blk['rows_info']
        seen = set()
        for rid, info in rows.items():
            p = str(blk['rho'][str(rid)])
            key = tuple(sorted((rid, p)))
            if key in seen:
                continue
            seen.add(key)
            a, b = rows[rid], rows[p]
            # identify the C=0 member
            if a['C'] == 0 and b['C'] != 0:
                c0, cn = a, b
            elif b['C'] == 0 and a['C'] != 0:
                c0, cn = b, a
            else:
                continue  # not mixed
            lhs = chi(q, c0['A']) * chi(q, cn['s'])
            sig = c0['sig']
            pred = chN if sig == 'swap' else 1
            ok = 'OK' if lhs == pred else 'FAIL'
            print(f"q={q} pair {key}: sig={sig} chi(A_C0)={chi(q, c0['A'])} "
                  f"chi(s_Cn)={chi(q, cn['s'])} lhs={lhs} pred={pred} {ok}")
            # extra: A and s of both rows, C values, t values
            print(f"   C0 row: A={c0['A']} s={c0['s']} t={c0['t']} B={c0['B']}")
            print(f"   Cn row: A={cn['A']} s={cn['s']} t={cn['t']} B={cn['B']} C={cn['C']}")


if __name__ == '__main__':
    main()
