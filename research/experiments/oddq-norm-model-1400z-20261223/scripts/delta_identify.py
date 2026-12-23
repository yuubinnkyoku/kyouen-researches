"""Identify the quadric-pairing coset delta = g2^d intrinsically.

The pairing is Q_c -> Q_{c'} with c*c' in delta*GF(q)* (fixed coset of K*).
delta depends on the model constant tau (the symplectic form B_tau).
Candidates: delta in tau^2*GF(q)*, -tau^2*GF(q)*, tau_K^2*GF(q)*, etc.
Also: N_{K/GF(q)}(delta) square or nonsquare?
"""
import sys
from oddq_norm_model import build_geometry, labels_and_nmat, verify_cmat


def run(q):
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    n_po = 2 * (q + 1)
    lab2orb = {lab: o for o, lab in enumerate(orb_label)}

    def qinc(i, j):
        return nmat[lab2orb[i]][j] + nmat[lab2orb[i + q + 1]][j]

    # pairing
    j_of = {}
    for i in range(q + 1):
        cands = [j2 for j2 in range(q + 1) if j2 != i and
                 all(qinc(i, jj) + qinc(j2, jj) == 2 for jj in range(n_po))]
        assert len(cands) == 1
        j_of[i] = cands[0]
    # c-coords via zero-set matching
    F = G['M']['F']; M = G['M']; g2 = M['g2']; tau = M['tau']
    point_list = G['point_list']; point_orbit = G['point_orbit']; P = G['P']
    match = {}
    for u in range(2 * (q + 1)):
        cinv = F._pow(g2, (-u) % (q * q - 1))
        zorbs = set()
        for pi in range(P):
            x = point_list[pi]
            Nx = F._pow(x, q * q + 1)
            if M['trace_K'](F.mul(cinv, Nx)) == 0:
                zorbs.add(point_orbit[pi])
        if len(zorbs) != 2:
            continue
        labs = sorted(orb_label[o] for o in zorbs)
        if labs[1] - labs[0] == q + 1:
            i = labs[0] % (q + 1)
            match.setdefault(i, u)
    assert len(match) == q + 1
    # d and delta
    d = None
    for i in range(q + 1):
        u, up = match[i], match[j_of[i]]
        s = (u + up) % (q + 1)
        if d is None:
            d = s
        else:
            assert s == d, (i, s, d)
    delta = F._pow(g2, d)
    print(f"q={q}: d={d} (mod q+1), delta = g2^{d}")
    # tau^2 in K; check delta/tau^2
    tau2 = F.mul(tau, tau)
    # tau_K: generator of T_0 = {z in K : z^q = -z}: find one
    tauK = None
    for z in range(1, F.n):
        if M['in_K'](z) and F.frob1[z] == (0 - z) % q or False:
            pass
    # T_0 elements: z in K with z + z^q = 0 (digit-0 zero and z^q = -z)
    for z in range(1, F.n):
        if M['in_K'](z):
            zq = F.frob1[z]
            # -z as field element
            negz = 0
            for i2 in range(4):
                negz += (((0 - (z // q**i2)) % q) * q**i2)
            if zq == negz:
                tauK = z
                break
    assert tauK is not None
    # helpers
    def in_GFq_star(x):
        return x != 0 and x < q  # GF(q)* elements are 1..q-1 (digit-0 only)
    def div(a, b):
        return F.mul(a, F.inv(b))
    r1 = div(delta, tau2)
    # -tau^2
    negtau2 = 0
    for i2 in range(4):
        negtau2 += (((0 - (tau2 // q**i2)) % q) * q**i2)
    r2 = div(delta, negtau2)
    tauK2 = F.mul(tauK, tauK)
    r3 = div(delta, tauK2)
    negtauK2 = 0
    for i2 in range(4):
        negtauK2 += (((0 - (tauK2 // q**i2)) % q) * q**i2)
    r4 = div(delta, negtauK2)
    # delta * tau^2 ?
    r5 = F.mul(delta, tau2)
    r6 = F.mul(delta, negtau2)
    print(f"  delta/tau^2 in GF(q)*: {in_GFq_star(r1)}; delta/(-tau^2) in GF(q)*: {in_GFq_star(r2)}")
    print(f"  delta/tauK^2 in GF(q)*: {in_GFq_star(r3)}; delta/(-tauK^2) in GF(q)*: {in_GFq_star(r4)}")
    print(f"  delta*tau^2 in GF(q)*: {in_GFq_star(r5)}; delta*(-tau^2) in GF(q)*: {in_GFq_star(r6)}")
    # norm of delta
    Ndelta = F._pow(delta, q + 1)
    # square in GF(q)*?
    sq = pow(Ndelta, (q - 1) // 2, q) == 1
    print(f"  N_K/GF(q)(delta) = {Ndelta}, square in GF(q)*: {sq}")
    # norm of tau^2 and tauK^2 for comparison
    Ntau2 = F._pow(tau2, q + 1)
    NtauK2 = F._pow(tauK2, q + 1)
    print(f"  N(tau^2) = {Ntau2} (square: {pow(Ntau2,(q-1)//2,q)==1}), N(tauK^2) = {NtauK2} (square: {pow(NtauK2,(q-1)//2,q)==1})")
    # is delta itself in T_0*? (z^q = -z)
    negdelta = 0
    for i2 in range(4):
        negdelta += (((0 - (delta // q**i2)) % q) * q**i2)
    print(f"  delta in T_0*: {F.frob1[delta] == negdelta}; delta in GF(q)*: {in_GFq_star(delta)}")
    # delta^2 in GF(q)*?
    d2 = F.mul(delta, delta)
    print(f"  delta^2 in GF(q)*: {in_GFq_star(d2)}")
    return delta, tau, tauK


if __name__ == '__main__':
    for q in [int(x) for x in sys.argv[1:]] or [3, 5, 7]:
        run(q)
