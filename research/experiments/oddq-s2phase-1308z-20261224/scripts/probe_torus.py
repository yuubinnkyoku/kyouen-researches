"""Torus-phase probe: for normalized decks (W = mu^2 = M), the master
identity t^2 - 4 Dg^2 s^2 = N(M) implies
    u := (t + 2*Dg*s)/M  in K has norm 1, i.e. u in Tor = <theta>, theta = g2^{q-1}.
So each row carries an integer invariant k = dlog_theta(u) in Z/(q+1).
Probe: does k correlate with the row's tangent pair tau / classes / rho?
"""
import json
from explore_s2 import K, model_constants


def kpow(kk, x, e):
    r = (1, 0)
    b = x
    while e:
        if e & 1:
            r = kk.mul(r, b)
        b = kk.mul(b, b)
        e >>= 1
    return r


def torus_dlog(kk, u, theta):
    q = kk.q
    cur = (1, 0)
    for k in range(q + 1):
        if cur == u:
            return k
        cur = kk.mul(cur, theta)
    return None


def main():
    data = json.load(open('/home/user/work/anchor_invariants.json'))
    for blk in data:
        q = blk['q']
        Tg, eta, M0, M1 = model_constants(q)
        kk = K(q, Tg, eta)
        M = (M0, M1)
        Dg = ((-Tg) % q, 2)
        theta = kpow(kk, (0, 1), q - 1)
        # sanity: theta has order q+1
        assert torus_dlog(kk, (1, 0), theta) == 0
        assert kpow(kk, theta, q + 1) == (1, 0)
        print(f"q={q} (Tg={Tg}, eta={eta}, M=({M0},{M1})):")
        for rid, info in blk['rows_info'].items():
            t, s = info['t'], info['s']
            x = kk.add((t % q, 0), kk.smul(2 * s % q, Dg))
            u = kk.mul(x, kk.inv(M))
            assert kk.norm(u) == 1, f"norm(u) != 1 for q={q} row {rid}"
            k = torus_dlog(kk, u, theta)
            print(f"  row {rid}: t={t} s={s} tau={info['tau']} tang={info['tang']} "
                  f"clsY={info['clsY']} rho={blk['rho'].get(rid)} -> k={k}")
        # rho-parity check: k_row + k_{rho(row)} vs q+1 etc.
        ks = {}
        for rid, info in blk['rows_info'].items():
            t, s = info['t'], info['s']
            x = kk.add((t % q, 0), kk.smul(2 * s % q, Dg))
            u = kk.mul(x, kk.inv(M))
            ks[int(rid)] = torus_dlog(kk, u, theta)
        n1 = q + 1
        print("  sums k(a)+k(rho(a)) mod (q+1):",
              {a: (ks[a] + ks.get(blk['rho'][str(a)], None)) % n1
               if ks.get(blk['rho'][str(a)]) is not None else None
               for a in ks})
        print("  2*tau vs k:", {a: (2 * blk['rows_info'][str(a)]['tau'] % n1, ks[a]) for a in ks})


if __name__ == '__main__':
    main()
