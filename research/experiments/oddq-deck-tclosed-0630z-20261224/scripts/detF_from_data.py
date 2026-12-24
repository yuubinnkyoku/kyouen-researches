"""Compute det(F) for q = 1 mod 4 from a saved cprime_data JSON
(no re-extraction needed; E/F are small h x h exact matrices).

Usage: python3 scripts/detF_from_data.py outputs/cprime_data_q53.json
"""
import sys, json
sys.path.insert(0, 'scripts')
from cprime_full import build_F

def det_exact(M):
    from fractions import Fraction
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for c in range(n):
        piv = None
        for i in range(c, n):
            if A[i][c] != 0:
                piv = i; break
        if piv is None:
            return Fraction(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]; det = -det
        det *= A[c][c]
        pv = A[c][c]
        for i in range(c + 1, n):
            if A[i][c] != 0:
                f = A[i][c] / pv
                for j in range(c, n):
                    A[i][j] -= f * A[c][j]
    return det

def main():
    path = sys.argv[1]
    D = json.load(open(path))
    q = D['q']
    assert q % 4 == 1, 'q must be 1 mod 4 for F'
    F, _pairs, _u, _rows, _sec = build_F(D)
    dF = det_exact(F)
    print('q=%d: det F = %s (nonzero: %s)' % (q, dF, dF != 0))
    out = {'q': q, 'h': D['h'], 'detF': str(dF), 'detF_nonzero': dF != 0}
    with open('outputs/detF_q%d.json' % q, 'w') as f:
        json.dump(out, f, indent=1)

if __name__ == '__main__':
    main()
