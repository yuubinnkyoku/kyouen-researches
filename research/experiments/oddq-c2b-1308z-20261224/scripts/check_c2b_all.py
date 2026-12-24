"""Full C2b verification on census (all 51 rows, all pair types):
   chi(det^a * det^{rho a}) = +1 (crossed) / chN (parallel)
using the stored per-row det values, and the sig field.
Also verify the derivation ingredients per pair:
   - S-SIGN: s_a == s_{rho a}
   - C=0 rows: s == +/-A
"""
import json
import os


def chi(q, a):
    a %= q
    if a == 0:
        return 0
    return 1 if pow(a, (q - 1) // 2, q) == 1 else -1


def main():
    data = json.load(open(os.environ.get('ANCHORINV', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'oddq-anchorinv-1330z-20261224', 'outputs', 'anchor_invariants.json'))))
    nbad = 0
    npair = 0
    for blk in data:
        q = blk['q']
        chN = chi(q, q - 1)
        rows = blk['rows_info']
        seen = set()
        for rid, info in rows.items():
            # S-SIGN per row
            p = str(blk['rho'][str(rid)])
            if info['s'] != rows[p]['s']:
                print(f"S-SIGN FAIL q={q} row {rid}")
                nbad += 1
            if info['C'] == 0 and info['s'] not in (info['A'] % q, (-info['A']) % q):
                print(f"C0 s=+-A FAIL q={q} row {rid}")
                nbad += 1
            key = tuple(sorted((rid, p)))
            if key in seen or rid == p:
                if rid == p:
                    # fixed row: crossed, det^2
                    npair += 1
                    v = chi(q, info['det'] * info['det'])
                    ok = (v == 1)
                    if not ok:
                        print(f"fixed row C2b FAIL q={q} row {rid}: chi(det^2)={v}")
                        nbad += 1
                continue
            seen.add(key)
            npair += 1
            a, b = info, rows[p]
            v = chi(q, a['det'] * b['det'])
            # pair-constant sig check
            if a['sig'] != b['sig']:
                print(f"sig pair-const FAIL q={q} pair {key}")
                nbad += 1
            pred = 1 if a['sig'] == 'swap' else chN
            typ = ('C0' if a['C'] == 0 else 'Cn') + ('C0' if b['C'] == 0 else 'Cn')
            if v != pred:
                print(f"C2b FAIL q={q} pair {key} type={typ} sig={a['sig']}: "
                      f"chi(det*det)={v} pred={pred}")
                nbad += 1
        print(f"q={q}: pairs checked")
    print(f"total pairs={npair} failures={nbad}")
    print("C2b HOLDS ON ALL CENSUS PAIRS" if nbad == 0 else "FAILURES PRESENT")


if __name__ == '__main__':
    main()
