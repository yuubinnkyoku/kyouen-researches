"""Corrected PAR-CHAR check: sig is pair-constant.
sigma = id  <=>  the pair {a, rho(a)} contains a C=0 row with s=+A.
Verify on all 51 census rows + pair-type structure.
"""
import json
import os
from explore_s2 import K, model_constants


def main():
    data = json.load(open(os.environ.get('ANCHORINV', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'oddq-anchorinv-1330z-20261224', 'outputs', 'anchor_invariants.json'))))
    nbad = 0
    pair_types = {}
    for blk in data:
        q = blk['q']
        for rid, info in blk['rows_info'].items():
            A, C, s = info['A'], info['C'], info['s']
            if C == 0:
                typ = 'C0+' if s == A % q else 'C0-'
            else:
                typ = 'Cn'
            pair_types[(q, str(rid))] = typ
    for blk in data:
        q = blk['q']
        for rid, info in blk['rows_info'].items():
            partner = blk['rho'][str(rid)]
            t1 = pair_types[(q, str(rid))]
            t2 = pair_types[(q, str(partner))]
            pred_id = ('C0+' in (t1, t2))
            sig_pred = 'id' if pred_id else 'swap'
            if info['sig'] != sig_pred:
                nbad += 1
                print(f"MISMATCH q={q} row {rid}: sig={info['sig']} "
                      f"pred={sig_pred} types=({t1},{t2})")
        # pair type structure
        pairs = {}
        for rid in blk['rows_info']:
            p = blk['rho'][str(rid)]
            key = tuple(sorted((str(rid), str(p))))
            pairs[key] = (pair_types[(q, str(rid))], pair_types[(q, str(p))])
        combos = {}
        for k, v in pairs.items():
            key = tuple(sorted(v))
            combos[key] = combos.get(key, 0) + 1
        print(f"q={q} pair-type combos: {combos}")
    print("ALL 51 CONSISTENT (pair law)" if nbad == 0 else f"nbad={nbad}")


if __name__ == '__main__':
    main()
