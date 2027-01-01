#!/usr/bin/env python3
"""xcheck_vs_published.py - third-party object cross-check for K8478.

Compares every mathematical object of the independent xcheck rebuild
(caps-m4row-t26exact-xcheck-20270101, scripts/verify_t26exact.py in
this directory) against the published K8478 kit
(research/experiments/caps-m4row-t26exact-20270101/scripts/
verify_t26exact.py, commit 7822c867, blob
4f86ea087af0d6804aa019c885728590b86768c000862a1ce3b410822251ddd4).

Both scripts are imported as modules (their main() is __main__-guarded,
so importing only loads the tables and the engine).  The comparison is
value-exact with a single normalization: trailing zero coefficients
are trimmed on both sides (the published generator trims, the xcheck
generator pads; a coefficient list and its zero-padded form denote the
same polynomial).

Checked objects:
  Q26C, C26, C26_TAY28, EXC2626, P, S, E84, S_TAY84, E_TAY84,
  B26_COEFF, D26_a and D26_a_SHIFTc for a = 27..83 (57 slices),
  plus function-level agreement of band26, d26, W26, Q26 on grids
  (the two engines are different code paths for the same map).

Usage:
  python3 xcheck_vs_published.py <published_verify_t26exact.py> \
      [output/object_xcheck.json]
Exit 0 iff every object and every function probe matches.
"""
import importlib.util
import json
import sys


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def trim(row):
    r = list(row)
    while r and r[-1] == 0:
        r.pop()
    return r


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    pub_path = sys.argv[1]
    out_path = sys.argv[2] if len(sys.argv) > 2 else None

    here = load("xcheck_mod", __file__.rsplit("/", 1)[0]
                + "/verify_t26exact.py")
    pub = load("pub_mod", pub_path)

    checks = 0
    failures = []

    def eq(label, mine, theirs):
        nonlocal checks
        checks += 1
        if trim(list(mine)) != trim(list(theirs)):
            failures.append(label)

    # 1. named tables
    for name in ("Q26C", "C26", "C26_TAY28", "EXC2626", "P", "S",
                 "E84", "S_TAY84", "E_TAY84", "B26_COEFF"):
        m, t = getattr(here, name), getattr(pub, name)
        if isinstance(m[0], list):
            for i in range(len(m)):
                eq("%s[%d]" % (name, i), m[i], t[i])
        else:
            eq(name, m, t)

    # 2. slices a = 27..83; each side has exactly one SHIFTc table per
    #    slice, so the shift constant is recovered by probing
    #    SHIFT1/SHIFT2/SHIFT3 on both sides and requiring agreement.
    slice_results = []
    for a in range(27, 84):
        cands_here = [c for c in (1, 2, 3)
                      if hasattr(here, "D26_%d_SHIFT%d" % (a, c))]
        cands_pub = [c for c in (1, 2, 3)
                      if hasattr(pub, "D26_%d_SHIFT%d" % (a, c))]
        checks += 1
        if len(cands_here) != 1 or cands_here != cands_pub:
            failures.append("shift-arity a=%d here=%s pub=%s"
                            % (a, cands_here, cands_pub))
            continue
        c = cands_here[0]
        eq("D26_%d" % a, getattr(here, "D26_%d" % a),
           getattr(pub, "D26_%d" % a))
        eq("D26_%d_SHIFT%d" % (a, c),
           getattr(here, "D26_%d_SHIFT%d" % (a, c)),
           getattr(pub, "D26_%d_SHIFT%d" % (a, c)))
        slice_results.append((a, c))

    # 3. function-level probes (independent engines, same map)
    for a in range(27, 120):
        checks += 1
        if here.band26(a) != pub.band26(a):
            failures.append("band26(%d)" % a)
    for a in range(27, 90):
        for v in range(0, min(a + 2, 60)):
            checks += 1
            if here.d26(a, v) != pub.d26(a, v):
                failures.append("d26(%d,%d)" % (a, v))
    for a in range(27, 60):
        for v in range(0, 12):
            checks += 1
            if here.W26(a, v) != pub.W26(a, v):
                failures.append("W26(%d,%d)" % (a, v))
            if here.Q26(a, v) != pub.Q26(a, v):
                failures.append("Q26(%d,%d)" % (a, v))

    report = {
        "xcheck_kit": "caps-m4row-t26exact-xcheck-20270101",
        "published_kit": "caps-m4row-t26exact-20270101",
        "published_k": "K8478",
        "objects_compared": 10 + 2 * 57,
        "slices": [{"a": a, "shift": c} for a, c in slice_results],
        "function_probes": checks - (10 + 2 * 57),
        "total_checks": checks,
        "failures": failures[:20],
        "all_match": not failures,
        "normalization": "trailing-zero trim on both sides",
    }
    if out_path:
        with open(out_path, "w") as f:
            json.dump(report, f, sort_keys=True, indent=1)
    print(json.dumps({k: report[k] for k in report if k != "slices"},
                     sort_keys=True, indent=1))
    sys.exit(0 if not failures else 1)


if __name__ == "__main__":
    main()
