"""
0400z session: extend the C' finite certificates (U1 det(E)!=0, U2 det(F)!=0)
and the shadow-kernel dimension data to q = 41, 43, 47, 53 (and beyond).

Per q, extracts the full cprime data (cprime_data.extract, byte-identical
convention with the 0300z kit), then:
  - det(E) exact (Fraction Gaussian elimination, cprime_gram/cprime_full
    convention), v2(det E), odd part
  - augmented difference GF(2) matrix B(E), dim ker2 B(E), kernel supports
    (cprime_shadow_kernel convention)
  - det(F) exact when q = 1 mod 4 (odd-full case, cprime_full convention)
  - dumps E, T (t_P per pair), t_row, tau, sec, everything needed for the
    offline block-structure analysis

Usage: python3 cprime_extend.py OUT.json q1 [q2 ...]
(one JSON per q in a list; run one process per lane to bound memory.
Existing entries in OUT.json are kept and their q is skipped on restart.)
"""
import sys
import json
import time
import gc

sys.path.insert(0, 'scripts')
from cprime_data import extract
from cprime_gram import build_Efull
from cprime_full import build_F
from cprime_shadow_kernel import gf2_kernel


def det_exact(M):
    from fractions import Fraction
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for c in range(n):
        piv = None
        for i in range(c, n):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            return Fraction(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        pv = A[c][c]
        for i in range(c + 1, n):
            if A[i][c] != 0:
                f = A[i][c] / pv
                for j in range(c, n):
                    A[i][j] -= f * A[c][j]
    return det


def analyze(q):
    t0 = time.time()
    print(f"[{time.strftime('%H:%M:%S')}] q={q}: extracting model data ...",
          flush=True)
    D = extract(q, verbose=True)
    h = D['h']
    E, pairs, u = build_Efull(D)
    detE = det_exact(E)
    num = detE.numerator
    v2 = 0
    dd = num
    while dd % 2 == 0:
        dd //= 2
        v2 += 1
    # B(E) = [ones; rows (a_j + a_1)]  (cprime_shadow_kernel convention)
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = gf2_kernel(B, h)
    supports = sorted(tuple(sorted(pairs[i] for i in range(h) if v[i]))
                      for v in ker if any(v))
    out = dict(D)
    out['detE'] = str(detE)
    out['detE_nonzero'] = detE != 0
    out['v2_detE'] = v2
    out['odd_part_detE'] = str(dd)
    out['dim_ker_B'] = len(ker)
    out['ker_supports'] = [list(s) for s in supports]
    out['v2_equality'] = (v2 == (h - 1) + len(ker))
    out['E'] = E
    if q % 4 == 1:
        F, pairsF, uF, rowsF, secF = build_F(D)
        detF = det_exact(F)
        out['detF'] = str(detF)
        out['detF_nonzero'] = detF != 0
    out['time'] = round(time.time() - t0, 1)
    print(f"[{time.strftime('%H:%M:%S')}] q={q}: h={h} detE={str(detE)[:40]} "
          f"v2={v2} (h-1+kerB={h-1+len(ker)}, eq={v2 == (h-1)+len(ker)}) "
          f"dim_kerB={len(ker)} detF={out.get('detF', '-')[:30]} "
          f"({out['time']}s)", flush=True)
    return out


def main():
    args = sys.argv[1:]
    outp = args[0]
    qs = [int(x) for x in args[1:]]
    # preload existing entries so a restart does not lose earlier q
    res = []
    import os
    if os.path.exists(outp):
        try:
            with open(outp) as f:
                res = json.load(f)
        except Exception:
            res = []
    done = {r.get('q') for r in res}
    for q in qs:
        if q in done:
            print(f"q={q}: already in {outp}, skip", flush=True)
            continue
        r = analyze(q)
        res.append(r)
        with open(outp, 'w') as f:
            json.dump(res, f)
        gc.collect()
    print("DONE", outp, flush=True)


if __name__ == '__main__':
    main()
