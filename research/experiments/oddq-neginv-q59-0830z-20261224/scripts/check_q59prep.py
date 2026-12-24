"""Equivalence checks for the q=59 low-memory stack (0830z fastlane).

C1  GF4Lite2 table equality: log, alog, frob1, frob2 element-wise
    identical to GF4Lite (itself verified against GF4 by the 0630z
    check_gf4lite.py) for q in a small list; mul/inv agree on a
    deterministic sample.
C3  build_geometry_fast2 deep-equals build_geometry_fast on all data
    keys (point/line structures, orbits, sigma actions) at q = 7, 11.
C4  oddq_census_lowmem.structure deep-equals the original
    oddq_census_q19.structure (same G, nmat, Klog) at q = 7, 11, 13.
C2  full-pipeline equality: cprime_data.extract(q) JSON (time stripped)
    is identical between the original stack and the low-memory stack,
    run in SEPARATE PROCESSES, for q = 11, 13, 19.

Run all:      python3 scripts/check_q59prep.py
Pipeline run: python3 scripts/check_q59prep.py pipeline orig|lowmem Q OUT
"""
import sys, json, random

sys.path.insert(0, 'scripts')


def check_tables(q):
    from oddq_norm_model import GF4 as GF4Base
    from gf4_lite import GF4Lite
    from gf4_lite2 import GF4Lite2
    Fl = GF4Lite(q)
    F2 = GF4Lite2(q)
    for name in ('log', 'alog', 'frob1', 'frob2'):
        tl = getattr(Fl, name)
        t2 = getattr(F2, name)
        if len(tl) != len(t2):
            return False, (name, 'length')
        for i in range(len(tl)):
            if tl[i] != t2[i]:
                return False, (name, i, tl[i], t2[i])
    rnd = random.Random(777 + q)
    for _ in range(200):
        a = rnd.randrange(1, F2.n)
        b = rnd.randrange(1, F2.n)
        if Fl.mul(a, b) != F2.mul(a, b):
            return False, ('mul', a, b)
        if Fl.inv(a) != F2.inv(a):
            return False, ('inv', a)
    return True, None


def check_geometry(q):
    import oddq_norm_model_fast as OF
    import build_geometry_fast2 as NF
    G1 = OF.build_geometry_fast(q, verbose=False)
    G2 = NF.build_geometry_fast2(q, verbose=False)
    keys = [k for k in G1 if k != 'M']
    for k in keys:
        if G1[k] != G2[k]:
            return False, ('geometry', q, k)
    return True, None


def check_structure(q):
    import oddq_norm_model_fast as OF
    import oddq_census_q19 as OC
    import oddq_census_lowmem as OL
    from oddq_norm_model import labels_and_nmat, verify_cmat
    G = OF.build_geometry_fast(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    r1 = OC.structure(q, G, orb_label, nmat, Klog, do_B5=False,
                      verbose=False)
    r2 = OL.structure(q, G, orb_label, nmat, Klog, do_B5=False,
                      verbose=False)
    if r1 == r2:
        return True, None
    for k in r1:
        if r1[k] != r2.get(k):
            return False, ('structure', q, k)
    return False, ('structure', q, '?')


def run_pipeline(mode, q, out):
    sys.path.insert(0, 'scripts')
    if mode == 'lowmem':
        import oddq_norm_model as ONM
        from gf4_lite2 import install_lite2
        install_lite2()
        import oddq_norm_model_fast
        import build_geometry_fast2
        oddq_norm_model_fast.build_geometry_fast = \
            build_geometry_fast2.build_geometry_fast2
        import oddq_census_q19
        import oddq_census_lowmem
        oddq_census_q19.structure = oddq_census_lowmem.structure
    import cprime_data
    D = cprime_data.extract(q, verbose=False)
    D.pop('time', None)
    with open(out, 'w') as f:
        json.dump(D, f, sort_keys=True)


def main():
    args = sys.argv[1:]
    if args and args[0] == 'pipeline':
        run_pipeline(args[1], int(args[2]), args[3])
        return
    allok = True
    for q in (5, 7, 11, 13):
        ok, e = check_tables(q)
        print(f"C1 q={q}: tables={'PASS' if ok else 'FAIL'} {e or ''}",
              flush=True)
        allok = allok and ok
    for q in (7, 11):
        ok, e = check_geometry(q)
        print(f"C3 q={q}: geometry={'PASS' if ok else 'FAIL'} {e or ''}",
              flush=True)
        allok = allok and ok
    for q in (7, 11, 13):
        ok, e = check_structure(q)
        print(f"C4 q={q}: structure={'PASS' if ok else 'FAIL'} {e or ''}",
              flush=True)
        allok = allok and ok
    # C2 in separate processes
    import subprocess, os, tempfile
    for q in (11, 13, 19):
        f1 = f'outputs/_c2_orig_q{q}.json'
        f2 = f'outputs/_c2_low_q{q}.json'
        for mode, fn in (('orig', f1), ('lowmem', f2)):
            r = subprocess.run(
                [sys.executable, __file__, 'pipeline', mode, str(q), fn],
                capture_output=True, text=True)
            if r.returncode != 0:
                print(f"C2 q={q} {mode}: subprocess FAILED\n{r.stderr[-500:]}",
                      flush=True)
                allok = False
        try:
            d1 = json.load(open(f1))
            d2 = json.load(open(f2))
            same = d1 == d2
        except Exception as ex:
            same = False
            print(f"C2 q={q}: load error {ex!r}", flush=True)
        print(f"C2 q={q}: pipeline={'PASS' if same else 'FAIL'}", flush=True)
        allok = allok and same
        os.remove(f1); os.remove(f2)
    print("ALL PASS" if allok else "FAIL", flush=True)
    sys.exit(0 if allok else 1)


if __name__ == '__main__':
    main()
