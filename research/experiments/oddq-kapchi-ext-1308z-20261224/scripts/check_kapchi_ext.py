"""Verification checks for the K3191 kit (1308z fastlane).

1. N-ANCHOR-GEN: chi(N(y)) = (-1)^{cls(y)} for y in {Nu, Nv, n}
   (per row) and y = W (per q frame). [proved identity; checked
   numerically here]
2. C0-KAP: on C=0 rows, chi(kapS1) = chi(A)*chi(kapNu)
   (Y1 = A*Nu by construction). [proved; checked]
3. CLSW-ODD: cls(W) is odd for every q -- the class-level form of
   the known chi(N(mu^2)) = -1 (mu^2 = W is a K-nonsquare,
   K3187/K3188). [known theorem; checked at class level]
4. N-ANCHOR for the anchors: chi(kapS1^2 * eta^{c1}) = (-1)^{c1}
   and same for Y2. [proved identity; checked]

Usage: python3 check_kapchi_ext.py kap_ext_q5-23.json
"""
import json
import sys


def chi(q, a):
    a %= q
    return 0 if a == 0 else (1 if pow(a, (q - 1) // 2, q) == 1 else -1)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else 'kap_ext_q5-23.json'
    data = json.load(open(src))
    fails = {'N-ANCHOR-GEN': 0, 'C0-KAP': 0, 'CLSW-ODD': 0, 'N-ANCHOR-Y': 0}
    n = nC0 = 0
    for blk in data:
        q = blk['q']
        eta = blk['frame']['eta'] % q
        if blk['frame']['clsW'] % 2 != 1:
            fails['CLSW-ODD'] += 1
        if chi(q, blk['frame']['NW']) != (-1) ** blk['frame']['clsW']:
            fails['N-ANCHOR-GEN'] += 1
        for a, v in blk['rows_info'].items():
            n += 1
            # N-ANCHOR-GEN on row elements
            for nn, cc in ((v['NNu'], v['clsNu']), (v['NNv'], v['clsNv']),
                           (v['Nn'], v['clsN'])):
                if chi(q, nn) != (-1) ** cc:
                    fails['N-ANCHOR-GEN'] += 1
            # N-ANCHOR on anchors: N(Y_i) = kapS_i^2 * eta^{c_i}
            c1, c2 = v['clsY']
            if chi(q, v['kapS1'] ** 2 * pow(eta, c1, q) % q) != (-1) ** c1:
                fails['N-ANCHOR-Y'] += 1
            if chi(q, v['kapS2'] ** 2 * pow(eta, c2, q) % q) != (-1) ** c2:
                fails['N-ANCHOR-Y'] += 1
            # C0-KAP
            if v['C'] == 0:
                nC0 += 1
                if chi(q, v['kapS1']) != chi(q, v['A']) * chi(q, v['kapNu']):
                    fails['C0-KAP'] += 1
    print(f'rows: {n} (C=0: {nC0})')
    print('fails:', fails)
    print('ALL PASS' if all(x == 0 for x in fails.values()) else 'FAILURES PRESENT')


if __name__ == '__main__':
    main()
