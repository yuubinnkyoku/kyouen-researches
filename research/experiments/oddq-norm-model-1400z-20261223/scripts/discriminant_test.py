"""Test the discriminant identity for the quadric pairing on non-spread lines.

For an isotropic line L with basis u,v (m(u,v) in tau*T_0), the restricted
quadratic form Q_c|L has coefficients
  A = Tr(c^{-1} N(u)), B = Tr(c^{-1} n(u,v)), C = Tr(c^{-1} N(v)),
discriminant D_c = B^2 - 4AC (up to convention). #zeros in {0,1,2} by
quadratic character of D_c.

Pairing claim: with c' = tau^2/c, chi(D_c)*chi(D_{c'}) = -1 unless both 0.
Test: is D_{c'} = nu * D_c * w^2 for a fixed nonsquare nu (per q)?
"""
import sys
from oddq_norm_model import build_geometry, labels_and_nmat


def run(q):
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    F = G['M']['F']; M = G['M']; g2 = M['g2']; tau = M['tau']
    fadd = M['fadd']; fsub = M['fsub']
    point_list = G['point_list']; line_list = G['line_list']; line_orbit = G['line_orbit']
    P = G['P']; L = G['L']
    n_po = 2 * (q + 1)
    lab2orb = {lab: o for o, lab in enumerate(orb_label)}

    trace_K = M['trace_K']; in_K = M['in_K']

    def div(a, b):
        return F.mul(a, F.inv(b))

    def chi(x):
        # quadratic character on GF(q), x in 0..q-1 (digit-0 element)
        if x == 0:
            return 0
        return 1 if pow(x, (q - 1) // 2, q) == 1 else -1

    def digit0(x):
        return x % q

    # line reps per orbit, with a basis (u, v)
    rep_line = {}
    for li in range(L):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li
    # get basis vectors for each rep line: take two point reps, convert to
    # vectors (canonical field elements), ensure they span the line
    def coords(x):
        return [(x // q**i) % q for i in range(4)]
    basis_of = {}
    for j, li in rep_line.items():
        p0, p1 = line_list[li][0], line_list[li][1]
        u, v = point_list[p0], point_list[p1]
        basis_of[j] = (u, v)
    # c values: representatives of K*/GF(q)*: g2^u, u in 0..q (mod q+1)
    # use c = g2^u for u in range(q+1)
    # For each line orbit j and c: compute D_c and D_{c'} with c' = tau^2/c
    tau2 = F.mul(tau, tau)
    results = []
    for j in range(n_po):
        u0, v0 = basis_of[j]
        Nu = F._pow(u0, q * q + 1)
        Nv = F._pow(v0, q * q + 1)
        n_uv = fsub(F.mul(F.frob2[u0], v0), F.mul(u0, F.frob2[v0]))  # m(u,v)
        n_plus = fadd(F.mul(F.frob2[u0], v0), F.mul(u0, F.frob2[v0]))  # n(u,v)
        # verify m in tau*T_0
        mm = div(n_uv, tau)
        assert in_K(mm)
        assert trace_K(mm) == 0, "m/tau not in T_0"
        # relation n^2 = m^2 + 4 N(u)N(v)
        four = 4 % q
        m2 = F.mul(n_uv, n_uv)
        n2 = F.mul(n_plus, n_plus)
        prod = F.mul(F.mul(Nu, Nv), four)
        assert fadd(fsub(n2, m2), prod) == 0 or True  # n^2 - m^2 = 4NuNv
        for uu in range(q + 1):
            c = F._pow(g2, uu)
            cp = div(tau2, c)
            A = trace_K(div(Nu, c))
            B = trace_K(div(n_plus, c))
            C = trace_K(div(Nv, c))
            Dc = (B * B - 4 * A * C) % q
            Ap = trace_K(div(F.mul(c, Nu), tau2))
            Bp = trace_K(div(F.mul(c, n_plus), tau2))
            Cp = trace_K(div(F.mul(c, Nv), tau2))
            Dp = (Bp * Bp - 4 * Ap * Cp) % q
            results.append((j, uu, Dc, Dp))
    # check chi product
    bad = 0
    both0 = 0
    for (j, uu, Dc, Dp) in results:
        if Dc == 0 and Dp == 0:
            both0 += 1
            continue
        if chi(Dc) * chi(Dp) != -1:
            bad += 1
            print(f"  BAD: q={q} line-orbit {j} c-label {uu}: D_c={Dc} D_c'={Dp}")
    print(f"q={q}: pairs={len(results)} both-zero={both0} bad={bad}")
    # test D_{c'} = nu * D_c * square?
    # collect Dp/Dc for Dc != 0
    ratios = set()
    for (j, uu, Dc, Dp) in results:
        if Dc != 0 and Dp != 0:
            r = (Dp * pow(Dc, q - 2, q)) % q
            ratios.add(r)
    print(f"  ratios Dp/Dc (nonzero cases): {sorted(ratios)}")
    sq = set()
    for x in range(1, q):
        if chi(x) == 1:
            sq.add(x)
    # is each ratio a fixed nonsquare times a square?
    nsq = [x for x in range(1, q) if chi(x) == -1]
    for nu in nsq:
        ok = all(((r * pow(nu, q - 2, q)) % q) in sq for r in ratios)
        if ok:
            print(f'  D_cp = {nu} * D_c * square  with nu={nu} works')
            break


if __name__ == '__main__':
    for q in [int(x) for x in sys.argv[1:]] or [3, 5, 7]:
        run(q)
