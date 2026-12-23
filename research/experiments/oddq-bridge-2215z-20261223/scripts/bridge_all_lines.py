import sys
sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure

def chi(q, x):
    x %= q
    if x == 0: return 0
    return 1 if pow(x, (q-1)//2, q) == 1 else -1

for q in [5,7,11,13,17]:
    F0 = GF4(q); apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    tau = M['tau']; g2 = M['g2']
    fadd, fsub, trace_K = M['fadd'], M['fsub'], M['trace_K']
    tau_K = F._pow(g2, (q+1)//2)
    kappa = F.mul(tau_K, tau_K)
    m2 = F.mul(F.mul(tau, tau), kappa)
    Nm2 = F.mul(m2, F.frob(m2))
    D = fsub(g2, F.frob(g2)); D2 = F.mul(D, D)
    inv2 = (q+1)//2
    line_list = G['line_list']; line_orbit = G['line_orbit']
    point_list = G['point_list']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line: rep_line[j] = li

    def comp(x):
        dg = D
        dg_inv = F.inv(dg)
        xm = fsub(x, F.frob(x))
        b = F.mul(xm, dg_inv)
        a = fsub(x, F.mul(b, g2))
        return a, b

    n_ok = 0; n_tot = 0; n_skip = 0
    for j, li in rep_line.items():
        lp = line_list[li]
        u = point_list[lp[0]]; v = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        if m == 0:
            n_skip += 1
            continue
        s = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v, F.inv(s))
        Nu = F._pow(u, q*q+1); Nv = F._pow(v2, q*q+1)
        nn = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        a1, a2 = comp(Nu); n1, n2 = comp(nn); v1, v2c = comp(Nv)
        A = (a2*v1 - a1*v2c) % q
        B = (n2*v1 - n1*v2c) % q
        C = (n2*a1 - n1*a2) % q
        Lam = (A*A + B*C) % q
        Gk = fsub(F.mul(nn, F.frob(nn)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        t = (trace_K(Gk) * inv2) % q
        lhs = (t*t - Nm2) % q
        rhs = (4 * D2 * Lam) % q
        n_tot += 1
        if lhs == rhs: n_ok += 1
    print(f"q={q}: bridge holds on {n_ok}/{n_tot} non-spread rep lines ({n_skip} spread skipped)")
