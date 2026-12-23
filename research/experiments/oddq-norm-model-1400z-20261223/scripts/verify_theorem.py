"""Verify the perfect-square identity for the discriminant product (non-spread lines).

THEOREM being verified computationally (hand proof in notes):
For q odd, isotropic non-spread line L with basis (u,v) normalized so that
m(u,v) = tau*tau_K (achievable by scaling v in GF(q)*), define
  N_u = N(u), N_v = N(v), n = u^{q^2}v + u v^{q^2} in K,
  G = n^{1+q} - 4 N_u N_v^q in K,  t = Tr_{K/GF(q)}(G)/2 in GF(q),
  z = c^{-1}, s = z^{1-q} = c^{q-1} in T_1,  mu = (tau^2)^{q-1},
  uu = s + mu/s,  nu0 = tau^{1+q},
  W = (nu0*tau_K^2*uu + 2t*tau^{2q}/nu0) / tau^{2q}.
Then D_c * D_{c'} = W^2 where c' = tau^2/c, D_c = disc of Q_c|L,
and W^q = -W (W in T_0 or W = 0), so chi(D_c)*chi(D_{c'}) = -1 unless
both are 0 (W = 0 case). This proves |L cap Z_c| + |L cap Z_{c'}| = 2.
"""
import sys
from oddq_norm_model import build_geometry


def run(q):
    G = build_geometry(q, verbose=False)
    M = G['M']; F = M['F']
    fadd = M['fadd']; fsub = M['fsub']; trace_K = M['trace_K']; in_K = M['in_K']
    g2 = M['g2']; tau = M['tau']
    line_list = G['line_list']; line_orbit = G['line_orbit']
    point_list = G['point_list']

    def mul(a, b):
        return F.mul(a, b)

    def div(a, b):
        return mul(a, F.inv(b))

    def powf(a, e):
        return F._pow(a, e)

    def frob1(a):
        return F.frob1[a]

    def frob2(a):
        return F.frob2[a]

    def chi(x):
        x %= q
        if x == 0:
            return 0
        return 1 if pow(x, (q - 1) // 2, q) == 1 else -1

    # tau_K := g2^((q+1)/2) in T_0*
    tauK = powf(g2, (q + 1) // 2)
    assert in_K(tauK)
    assert trace_K(tauK) == 0, "tau_K must be trace-zero"
    # class(tau_K) parity check: tauK^((q^2-1)/2) = -1 iff class odd
    # (not needed for the identity, just sanity)
    # nu0 = tau^{1+q} in K
    nu0 = powf(tau, q + 1)
    assert in_K(nu0)
    tau2 = mul(tau, tau)
    mu = powf(tau2, q - 1)
    tau2q = powf(tau2, q)  # (tau^2)^q = tau^{2q}

    # line reps
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    nspread, nlines = 0, 0
    bad_id, bad_w, bad_mixed, bad_zero = 0, 0, 0, 0
    for j, li in sorted(rep_line.items()):
        p0, p1 = line_list[li][0], line_list[li][1]
        u0, v0 = point_list[p0], point_list[p1]
        m_uv = fsub(mul(frob2(u0), v0), mul(u0, frob2(v0)))
        if m_uv == 0:
            # spread line: parity argument (verified separately); skip here
            nlines += 1
            continue
        nspread += 1
        # normalize: m(u, delta*v) = tau*tauK with delta = tauK/(m/tau) in GF(q)*
        t1 = div(m_uv, tau)
        assert in_K(t1) and trace_K(t1) == 0
        delta = div(tauK, t1)
        assert in_K(delta)
        # delta should be in GF(q)*: check delta^q = delta
        assert frob1(delta) == delta, "delta not in GF(q)*"
        v1 = mul(delta, v0)
        m_norm = fsub(mul(frob2(u0), v1), mul(u0, frob2(v1)))
        # m_norm should equal tau*tauK
        assert m_norm == mul(tau, tauK), "normalization failed"
        u, v = u0, v1
        Nu = powf(u, q * q + 1)
        Nv = powf(v, q * q + 1)
        n_uv = fadd(mul(frob2(u), v), mul(u, frob2(v)))
        # relation n^2 = m^2 + 4 Nu Nv
        m2 = mul(m_norm, m_norm)
        n2 = mul(n_uv, n_uv)
        assert fsub(n2, fadd(m2, mul(mul(Nu, Nv), 4 % q))) == 0
        Gv = fsub(mul(n_uv, powf(n_uv, q)), mul(mul(Nu, frob1(Nv)), 4 % q))
        # G = n^{1+q} - 4 Nu Nv^q ; n^{1+q} = N_{K/GF(q)}(n) in GF(q)
        tpar = div(trace_K(Gv), 2 % q)
        for uu in range(q + 1):
            c = powf(g2, uu)
            cp = div(tau2, c)
            # direct discriminants
            A = trace_K(div(Nu, c)); B = trace_K(div(n_uv, c)); C = trace_K(div(Nv, c))
            Dc = (B * B - 4 * A * C) % q
            Ap = trace_K(div(mul(c, Nu), tau2)); Bp = trace_K(div(mul(c, n_uv), tau2)); Cp = trace_K(div(mul(c, Nv), tau2))
            Dp = (Bp * Bp - 4 * Ap * Cp) % q
            # W from the formula: z = c^{-1}, s = c^{q-1}
            s = powf(c, q - 1)
            uu_var = fadd(s, div(mu, s))
            W = div(fadd(mul(mul(nu0, mul(tauK, tauK)), uu_var),
                         div(mul(mul(2 % q, tpar), tau2q), nu0)), tau2q)
            W2 = mul(W, W)
            # check W^q = -W  (i.e. frob1(W) = -W)
            if fadd(frob1(W), W) != 0:
                bad_w += 1
                print(f"  BAD W^q!=-W: q={q} orbit {j} c-label {uu}")
                continue
            # check D_c * D_c' == W^2 (as elements; both in GF(q) subset of E)
            if W2 != (Dc * Dp) % q:
                bad_id += 1
                print(f"  BAD identity: q={q} orbit {j} c-label {uu}: Dc*Dp={(Dc*Dp)%q} W^2={W2}")
                continue
            # check the conclusion
            if W == 0:
                if not (Dc == 0 and Dp == 0):
                    bad_zero += 1
                    print(f"  BAD zero-case: q={q} orbit {j} c-label {uu}: W=0 but Dc={Dc} Dp={Dp}")
            else:
                if Dc == 0 or Dp == 0:
                    bad_mixed += 1
                    print(f"  BAD mixed: q={q} orbit {j} c-label {uu}: W!=0 but Dc={Dc} Dp={Dp}")
                elif chi(Dc) * chi(Dp) != -1:
                    print(f"  BAD chi: q={q} orbit {j} c-label {uu}")
                    bad_id += 1
    print(f"q={q}: line-orbits={nlines+nspread} non-spread={nspread} "
          f"bad_identity={bad_id} bad_W={bad_w} bad_mixed={bad_mixed} bad_zero={bad_zero}")
    return bad_id + bad_w + bad_mixed + bad_zero


if __name__ == '__main__':
    tot = 0
    for q in [int(x) for x in sys.argv[1:]] or [3, 5, 7]:
        tot += run(q)
    print("ALL PASS" if tot == 0 else f"FAILURES: {tot}")
