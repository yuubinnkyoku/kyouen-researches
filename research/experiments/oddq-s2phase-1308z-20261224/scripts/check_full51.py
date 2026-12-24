"""End-to-end census check (51 rows, q=5..23), definitive version.

For every census row a (data: anchor_invariants.json from the 1330z kit):
  (a) phase law: k(a) = dlog_theta((t+2*Dg*s)/mu^2) equals the class of the
      x_+-paired published anchor, per the pairing table:
        C != 0            -> x+ pairs Y2, x- pairs Y1
        C = 0, s = -A     -> x+ pairs Y2 (= A*(lam^2*Nu-4*Nv)), x- pairs Y1 (= A*Nu)
        C = 0, s = +A     -> x+ pairs Y1, x- pairs Y2
  (b) pair law (PAR-CHAR): sig(a) = id  <=>  exactly one member of the
      rho-pair {a, rho(a)} is a C=0 row with s = +A; else swap.
"""
import json
import os
from explore_s2 import K, model_constants
from probe_torus import kpow, torus_dlog


def main():
    path = os.environ.get(
        'ANCHORINV',
        os.path.join(os.path.dirname(os.path.abspath(__file__)), '..',
                     'oddq-anchorinv-1330z-20261224', 'outputs',
                     'anchor_invariants.json'))
    data = json.load(open(path))
    nbad = 0
    for blk in data:
        q = blk['q']
        Tg, eta, M0, M1 = model_constants(q)
        kk = K(q, Tg, eta)
        M = (M0, M1)
        Dg = ((-Tg) % q, 2)
        theta = kpow(kk, (0, 1), q - 1)
        types = {}
        for rid, info in blk['rows_info'].items():
            A, C, s = info['A'], info['C'], info['s']
            types[rid] = ('C0+' if (C == 0 and s == A % q)
                          else ('C0-' if C == 0 else 'Cn'))
        for rid, info in blk['rows_info'].items():
            A, C, s, t = info['A'], info['C'], info['s'], info['t']
            x = kk.add((t % q, 0), kk.smul(2 * s % q, Dg))
            u = kk.mul(x, kk.inv(M))
            k = torus_dlog(kk, u, theta)
            clsY = info['clsY']
            if C != 0:
                pred_k = clsY[1]
            elif s == (-A) % q:
                pred_k = clsY[1]
            else:
                assert s == A % q
                pred_k = clsY[0]
            partner = str(blk['rho'][str(rid)])
            pred_id = 'C0+' in (types[rid], types[partner])
            sig_pred = 'id' if pred_id else 'swap'
            if k != pred_k or info['sig'] != sig_pred:
                nbad += 1
                print(f"MISMATCH q={q} row {rid}: k={k} pred_k={pred_k} "
                      f"sig={info['sig']} pred_sig={sig_pred} "
                      f"types=({types[rid]},{types[partner]})")
        print(f"q={q}: rows checked")
    print("ALL 51 CONSISTENT (phase law + PAR-CHAR)" if nbad == 0
          else f"nbad={nbad}")


if __name__ == '__main__':
    main()
