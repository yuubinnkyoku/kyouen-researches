"""Supplementary: K3173 BRIDGE/XLAM/DISC/CHI for asymmetric rep lines at
q = 41 (the 0600z kit covered q <= 37; the geometry build exceeded the
300 s tool window there). Same checks as verify_bridge.py's per-class
loop, self-contained; q <= 37 is NOT re-run here (already ALL PASS in
outputs/verify_bridge.json of the 0600z kit).

Usage: python3 scripts/verify_asym_bridge.py 41
"""
import sys, json, time
sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure

def chi(q, x):
    x %= q
    if x == 0: return 0
    return 1 if pow(x, (q-1)//2, q) == 1 else -1

def analyze(q):
    t0 = time.time()
    F0 = GF4(q); apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    g2 = M['g2']; tau = M['tau']
    fadd, fsub = M['fadd'], M['fsub']
    tau_K = F._pow(g2, (q+1)//2)
    m2 = F.mul(F.mul(tau, tau), F.mul(tau_K, tau_K))
    ncls = q+1; n_po = 2*(q+1); h = ncls//2
    inv2 = (q+1)//2
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line: rep_line[j] = li
    asym_pairs = st['asym_pairs']

    inv_den = F.inv(fsub(g2, F.frob1[g2]))
    def split(x):
        xq = F.frob1[x]
        bb = F.mul(fsub(x, xq), inv_den)
        aa = fsub(x, F.mul(bb, g2))
        return aa % q, bb % q
    def det2(x, y):
        ax, bx = split(x); ay, by = split(y)
        return (ax*by - bx*ay) % q
    def trK(x):
        t = fadd(x, F.frob1[x])
        assert t < q
        return t

    zeta = F._pow(g2, q-1)
    gcls = [F._pow(g2, c) for c in range(ncls)]
    gopp = [F._pow(g2, (c+h) % ncls) for c in range(ncls)]
    Ng = [F._pow(g, q+1) for g in gopp]
    Dg = [det2(gopp[c], gcls[c]) for c in range(ncls)]
    inv_gopp = [F.inv(g) for g in gopp]
    tP = {}
    for c in range(ncls):
        tP[c] = (trK(F.mul(m2, F._pow(zeta, c))) * inv2) % q

    R = {'BRIDGE': True, 'XLAM': True, 'DISC': True, 'CHI': True, 'TAN': True}
    fails = []
    nrow = 0; nchk = 0; ndegtan = 0
    for (a_, b_) in asym_pairs:
        j = a_
        li = rep_line[j]; lp = line_list[li]
        u0 = point_list[lp[0]]; v0_ = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u0], v0_), F.mul(u0, F.frob2[v0_]))
        s_ = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0_, F.inv(s_))
        Nu = F._pow(u0, q*q+1); Nv = F._pow(v2, q*q+1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        tj = fsub(fsub(F.mul(n, F.frob1[n]), F.mul(2 % q, F.mul(Nu, F.frob1[Nv]))),
                  F.mul(2 % q, F.mul(F.frob1[Nu], Nv))) % q
        nrow += 1
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][j] + nmat[lab2orb[(i+q+1) % n_po]][j] == 1]
        assert len(ones) == 2
        for i in ones:
            if tP[i] != tj:
                R['TAN'] = False; fails.append(('TAN', q, j, i))
        for c in range(ncls):
            nchk += 1
            g = gcls[c]
            al = det2(Nu, g); be = det2(n, g); ga = det2(Nv, g)
            Dc = (be*be - 4*al*ga) % q
            gp = gopp[c]; D2 = Dg[c]; Nc = Ng[c]; gi = inv_gopp[c]
            tA = trK(F.mul(Nu, gi)); tB = trK(F.mul(n, gi)); tC = trK(F.mul(Nv, gi))
            disc = (tB*tB - 4*tA*tC) % q
            if (disc * D2 * D2) % q != (4 * Dc) % q:
                R['XLAM'] = False; fails.append(('XLAM', q, j, c))
            if (disc * Nc) % q != (2 * (tj - tP[c])) % q:
                R['DISC'] = False; fails.append(('DISC', q, j, c))
            if (2 * Nc * Dc) % q != ((tj - tP[c]) * D2 * D2) % q:
                R['BRIDGE'] = False; fails.append(('BRIDGE', q, j, c))
            if chi(q, Dc) != chi(q, 2) * chi(q, Nc) * chi(q, tj - tP[c]):
                R['CHI'] = False; fails.append(('CHI', q, j, c))
        c0 = None
        for c in range(ncls):
            if det2(Nu, gcls[c]) == 0:
                c0 = c; break
        if det2(n, gcls[c0]) == 0:
            ndegtan += 1
    return dict(q=q, nrow=nrow, nchk=nchk, ndegtan=ndegtan, R=R,
                time=round(time.time() - t0, 1), fails=fails[:10])

if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [41]
    out = []
    for q in qs:
        r = analyze(q)
        ok = all(r['R'].values())
        print(f"q={q}: asym rows={r['nrow']} checks={r['nchk']} degtan={r['ndegtan']} "
              f"{'ALL PASS' if ok else 'FAIL'} ({r['time']}s)", flush=True)
        out.append(r)
    with open('outputs/verify_asym_bridge.json', 'w') as f:
        json.dump(out, f, indent=1)
