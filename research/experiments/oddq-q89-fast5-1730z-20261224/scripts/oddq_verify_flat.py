"""oddq_verify_flat: verify_cmat without the point->lines transpose.

The published oddq_norm_model.verify_cmat iterates point_lines[p] for
one representative point per point-orbit (n_po points).  With
build_geometry_fast5 (no point_lines) the same assertion is computed
by a SINGLE PASS over the line_list CSR: for every line, for every
point on it that is one of the rep points, bump the count of its
line-orbit.  Same counts, same assertions:

    cmat[i][j] = #lines of line-orbit j through the rep point of
                 point-orbit i  ==  nmat[i][j].

Cost at q = 89: one pass over L*(q+1) = 64.2M flat entries
(~60-90 s in CPython), no extra memory.

Injection (in the driver, BEFORE importing cprime_data):

    import oddq_norm_model
    import oddq_verify_flat
    oddq_norm_model.verify_cmat = oddq_verify_flat.verify_cmat_flat
    import cprime_data      # binds the flat verifier
"""


def verify_cmat_flat(G, nmat):
    """Single-pass cmat == nmat assertion (no point_lines needed)."""
    q = G['q']; P = G['P']
    point_orbit = G['point_orbit']; line_orbit = G['line_orbit']
    line_list = G['line_list']
    n_po = 2 * (q + 1)
    # one representative point per orbit (same choice as the original:
    # the FIRST point of each orbit in point order)
    reps = {}
    for p in range(P):
        o = point_orbit[p]
        if o not in reps:
            reps[o] = p
    repset = set(reps.values())
    cnt = {p: [0] * n_po for p in repset}
    flat = line_list.flat
    off = line_list.off
    L = len(off) - 1
    for li in range(L):
        lo = line_orbit[li]
        for k in range(off[li], off[li + 1]):
            p = flat[k]
            c = cnt.get(p)
            if c is not None:
                c[lo] += 1
    for i, p in reps.items():
        for j in range(n_po):
            assert cnt[p][j] == nmat[i][j], (i, j, cnt[p][j], nmat[i][j])
    return True
