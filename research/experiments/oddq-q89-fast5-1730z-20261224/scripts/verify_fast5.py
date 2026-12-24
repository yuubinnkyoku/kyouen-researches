"""verify_fast5: fast5 stack equivalence validation (this session).

  V1  geometry deep-equal vs fast3 at q = 7, 11, 13:
      point_list, line_list (flat+off), point_orbit, line_orbit,
      sig_point, sig_line, P, L.  (fast5 point_lines is None by
      design.)
  V1b exhaustive key recovery: for EVERY line li,
      key2li[line_key(coords of its first two points)] == li.
  V1c census: oddq_census_key.structure (on the fast5 geometry)
      deep-equal vs oddq_census_lowmem.structure (on the fast3
      geometry, which still has point_lines) at q = 7, 11, 13
      (do_B5=True).
  V1d verifier: oddq_verify_flat.verify_cmat_flat agrees with the
      original oddq_norm_model.verify_cmat (on the fast3 geometry)
      at q = 7, 11, 13.
  V2  full pipeline: cprime_data.extract deep-equal vs the published
      cprime_small.json entries at q = 11, 13, 19 (all fields except
      the wall-clock 'time'), with the fast5 bindings installed.

Usage: python3 scripts/verify_fast5.py
"""
import sys, json
sys.path.insert(0, 'scripts')


def deep_eq(a, b):
    """Recursive equality for census outputs (dicts with tuple keys,
    sets, frozensets, lists, scalars)."""
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        if set(a.keys()) != set(b.keys()):
            return False
        return all(deep_eq(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(deep_eq(x, y) for x, y in zip(a, b))
    if isinstance(a, (set, frozenset)):
        if len(a) != len(b):
            return False
        return sorted(map(repr, a)) == sorted(map(repr, b))
    return a == b


def bind_fast5():
    from gf4_lite4 import install_lite4
    install_lite4()
    import oddq_norm_model_fast
    import build_geometry_fast5
    oddq_norm_model_fast.build_geometry_fast = \
        build_geometry_fast5.build_geometry_fast5
    import oddq_census_q19
    import oddq_census_key
    oddq_census_q19.structure = oddq_census_key.structure
    import oddq_norm_model
    import oddq_verify_flat
    oddq_norm_model.verify_cmat = oddq_verify_flat.verify_cmat_flat


def main():
    from build_geometry_fast3 import build_geometry_fast3
    from build_geometry_fast5 import build_geometry_fast5
    from oddq_norm_model import labels_and_nmat
    from oddq_census_lowmem import structure as structure_lowmem
    from oddq_census_key import structure as structure_key
    from oddq_verify_flat import verify_cmat_flat
    from oddq_norm_model import verify_cmat as verify_cmat_orig

    ok = True
    for q in [7, 11, 13]:
        G3 = build_geometry_fast3(q, verbose=False)
        G5 = build_geometry_fast5(q, verbose=False)
        same = all(
            list(G3[k]) == list(G5[k])
            for k in ['point_list', 'point_orbit', 'line_orbit',
                      'sig_point', 'sig_line'])
        same = (same and G3['P'] == G5['P'] and G3['L'] == G5['L']
                and list(G3['line_list'].flat) == list(G5['line_list'].flat)
                and list(G3['line_list'].off) == list(G5['line_list'].off))
        # V1b: exhaustive key recovery over ALL lines
        coords = lambda x: [(x // q ** i) % q for i in range(4)]
        lk = G5['line_key']; k2l = G5['key2li']
        flat = G5['line_list'].flat; off = G5['line_list'].off
        pl = G5['point_list']
        v1b = True
        for li in range(G5['L']):
            p0 = pl[flat[off[li]]]; p1 = pl[flat[off[li] + 1]]
            if k2l[lk(coords(p0), coords(p1))] != li:
                v1b = False
                print(f"V1b FAIL q={q} li={li}")
                break
        # V1c/V1d: lowmem census on the fast3 geometry (has point_lines),
        # key census on the fast5 geometry (has key2li); outputs must
        # be deep-equal since the geometries are identical (V1).
        orb_label, nmat, Klog = labels_and_nmat(G3)
        s_low = structure_lowmem(q, G3, orb_label, nmat, Klog)
        s_key = structure_key(q, G5, orb_label, nmat, Klog)
        v1c = deep_eq(s_low, s_key)
        v1d = verify_cmat_orig(G3, nmat) and verify_cmat_flat(G3, nmat)
        print(f"q={q}: V1 geometry={'OK' if same else 'FAIL'} "
              f"V1b recovery ({G5['L']} lines)={'OK' if v1b else 'FAIL'} "
              f"V1c census={'OK' if v1c else 'FAIL'} "
              f"V1d verifier={'OK' if v1d else 'FAIL'}", flush=True)
        ok = ok and same and v1b and v1c and v1d
        del G3, G5

    # V2: full pipeline deep-compare at q = 11, 13, 19
    bind_fast5()
    import cprime_data
    small = {x['q']: x for x in json.load(open('outputs/cprime_small.json'))}
    for q in [11, 13, 19]:
        D = cprime_data.extract(q, verbose=False)
        ref = small[q]
        dd = {k: v for k, v in D.items() if k != 'time'}
        rr = {k: v for k, v in ref.items() if k != 'time'}
        same = json.dumps(dd, sort_keys=True) == json.dumps(rr, sort_keys=True)
        print(f"q={q}: V2 pipeline={'OK' if same else 'FAIL'}", flush=True)
        ok = ok and same
    print('ALL OK' if ok else 'FAILURES')
    return ok


main()
