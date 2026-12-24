"""Check GF4Lite equivalence against the original GF4 (0630z kit).

C1  element-wise table equality: log, alog, frob1, frob2 identical to
    the original GF4 for q in a small list (boxed-int lists vs arrays
    compared value by value).
C2  arithmetic equality: mul/inv/_pow (patched) agree with the original
    on a deterministic random sample.
C3  full-pipeline equality: cprime_data.extract(q) run with the lite
    class installed produces a JSON-identical extraction dict (deep
    compare) for q in a small list.

Run: python3 scripts/check_gf4lite.py [q1 q2 ...]
"""
import sys, json, random

sys.path.insert(0, 'scripts')
import oddq_norm_model as ONM
from oddq_norm_model import GF4 as GF4Base
import gf4_lite
from gf4_lite import GF4Lite


def check_tables(q):
    Fh = GF4Base(q)
    Fl = GF4Lite(q)
    ok = True
    for name in ('log', 'alog', 'frob1', 'frob2'):
        th = getattr(Fh, name)
        tl = getattr(Fl, name)
        if len(th) != len(tl):
            return False, (name, 'length')
        for i in range(len(th)):
            if th[i] != tl[i]:
                return False, (name, i, th[i], tl[i])
    return True, None


def check_arith(q, nsample=200):
    rnd = random.Random(1234 + q)
    Fh = GF4Base(q)
    Fl = GF4Lite(q)
    # patch _pow on the lite class only via the census patch mechanism:
    # apply_patch validates and sets GF4._pow where GF4 is the census
    # module global; here we just test the log-based formula directly.
    n1 = Fh.n - 1
    for _ in range(nsample):
        a = rnd.randrange(1, Fh.n)
        b = rnd.randrange(1, Fh.n)
        if Fh.mul(a, b) != Fl.mul(a, b):
            return False, ('mul', a, b)
        if Fh.inv(a) != Fl.inv(a):
            return False, ('inv', a)
        e = rnd.randrange(0, 4 * Fh.n)
        if Fh._pow_slow(a, e) != Fl._pow(a, e):
            return False, ('pow', a, e)
    return True, None


def _strip_time(d):
    d = dict(d)
    d.pop('time', None)
    return d


def check_pipeline(q):
    """extract(q) with the original class vs with the lite class."""
    # original run
    sys.modules.pop('cprime_data', None)
    sys.modules.pop('oddq_census_q19', None)
    import cprime_data
    d1 = cprime_data.extract(q, verbose=False)
    j1 = json.dumps(_strip_time(d1), sort_keys=True)
    # lite run: reinstall modules with lite installed
    sys.modules.pop('cprime_data', None)
    sys.modules.pop('oddq_census_q19', None)
    ONM.GF4 = GF4Lite
    import cprime_data as cd2
    import oddq_census_q19
    ONM.GF4 = GF4Base  # restore for any later original use
    d2 = cd2.extract(q, verbose=False)
    j2 = json.dumps(_strip_time(d2), sort_keys=True)
    return j1 == j2, None if j1 == j2 else ('pipeline', q, len(j1), len(j2))


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13]
    allok = True
    for q in qs:
        c1, e1 = check_tables(q)
        c2, e2 = check_arith(q)
        print(f"q={q}: C1 tables={'PASS' if c1 else 'FAIL'} "
              f"C2 arith={'PASS' if c2 else 'FAIL'}", flush=True)
        if not c1: print("  ", e1)
        if not c2: print("  ", e2)
        allok = allok and c1 and c2
    for q in qs[:3]:
        c3, e3 = check_pipeline(q)
        print(f"q={q}: C3 pipeline={'PASS' if c3 else 'FAIL'}", flush=True)
        if not c3: print("  ", e3)
        allok = allok and c3
    print("ALL PASS" if allok else "FAIL", flush=True)
    sys.exit(0 if allok else 1)
