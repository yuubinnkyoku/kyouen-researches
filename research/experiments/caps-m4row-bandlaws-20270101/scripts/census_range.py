#!/usr/bin/env python3
"""Generic discriminative census extension for the bandlaws kit.

Usage:
  python3 census_range.py K_LO K_HI [--cache PATH] [--build-only A_LO A_HI]
      [--prev-k K --prev-w W --prev-d2 D2 --prev-d3 D3]

Self-contained (embeds the exact-integer engine NumL_a / diff, identical to
scripts/engine.py and the K8455 T17-EXACT kit engine). For each k in
[K_LO, K_HI], adaptive per-k census with the exact semantics of
census_extend3.py / verify_bandlaws.py (k>70 branch): scan rows a=k+1..
while diff(k,0,a,1) < 0, then check the 3 rows past the band end are
v=1-clean (holes).

Checks (fail-closed, exit nonzero on any failure):
  C1  w(k)      = floor(3(k-1)/13)          for all k in range
  C2  depth2(k) = piecewise refined law (Addendum 3):
      (7k-25)//47 on [11,110], (7k-26)//47 on [111,392],
      (7k-25)//47 on [393,inf)  - the k=111 phase shift REVERSES at k=393
  C3  depth3(k) = piecewise refined law (Addendum 3):
      (2k-29)//33 on [31,393], (2k-30)//33 on [394,inf)
  C4  holes = []                             for all k in range
  C5  w jump set == k ≡ {1,6,10} (mod 13)    (seeded at --prev-k endpoints)
  C6  depth2 onset set == classes {17,24,31,38,44,4,11} (mod 47)
      pre-111 and post-393, {18,...} on [111,392]
  C7  depth3 onset set == classes {15,31} (mod 33) up to 393,
      {15,32} from 394
  C8  overlap: recomputed (--prev-k) census equals the given published
      endpoints (--prev-w, --prev-d2, --prev-d3), holes=[]
  C9  old depth2 law (7k-26)//47 diverges from the census EXACTLY at
      k >= 393 with k ≡ 17 (mod 47)  [the Addendum 3 discovery]
  C10 old depth3 law (2k-29)//33 diverges from the census EXACTLY at
      k >= 394 with k ≡ 31 (mod 33)  [the Addendum 3 discovery]

The shared NumL table (a in [K_LO+1, K_HI+wmax+4], v in {1,2,3},
t in [0,K_HI]) is built in memory; with --cache PATH it is loaded from and
saved back to a pickle so the build can be chunked across processes
(--build-only A_LO A_HI builds only a sub-range of a and exits; the
memoized values are pure exact-integer function values, so chunking cannot
change any result). Deterministic: no time, no randomness in the output.
"""
import json
import hashlib
import os
import pickle
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
V_RANGE = (1, 2, 3)


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def sign(d):
    return -1 if d < 0 else (0 if d == 0 else 1)


def w_law(k):
    return (3 * (k - 1)) // 13 + (1 if k in (9, 18) else 0)


def d2_law(k):
    # refined piecewise law (Addendum 3): pre-111 and post-393 share (7k-25)//47;
    # the k=111 phase shift REVERSES at k=393 (observed [11,110] + [393,500])
    if k == 2:
        return 0
    if 3 <= k <= 10:
        return 1
    if 11 <= k <= 110 or k >= 393:
        return (7 * k - 25) // 47
    return (7 * k - 26) // 47


def d3_law(k):
    # refined piecewise law (Addendum 3): first phase shift at k=394
    # (observed [31,393] old, [394,500] new)
    if k in (3, 4):
        return 1
    if k == 2 or 5 <= k <= 30:
        return 0
    if k <= 393:
        return (2 * k - 29) // 33
    return (2 * k - 30) // 33


def old_d2_law(k):
    # pre-Addendum-3 law (K8458 + Addenda 1-2, valid on [111,392])
    if k == 2:
        return 0
    if 3 <= k <= 10:
        return 1
    if 11 <= k <= 110:
        return (7 * k - 25) // 47
    return (7 * k - 26) // 47


def old_d3_law(k):
    # pre-Addendum-3 law (K8458 + Addenda 1-2, valid on [31,393])
    if k in (3, 4):
        return 1
    if k == 2 or 5 <= k <= 30:
        return 0
    return (2 * k - 29) // 33


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        print(__doc__)
        sys.exit(2)
    k_lo, k_hi = int(args[0]), int(args[1])
    cache = None
    build_only = None
    prev = {"k": None, "w": None, "depth2": None, "depth3": None}
    i = 2
    while i < len(args):
        if args[i] == "--cache":
            cache = args[i + 1]; i += 2
        elif args[i] == "--build-only":
            build_only = (int(args[i + 1]), int(args[i + 2])); i += 3
        elif args[i] == "--prev-k":
            prev["k"] = int(args[i + 1]); i += 2
        elif args[i] == "--prev-w":
            prev["w"] = int(args[i + 1]); i += 2
        elif args[i] == "--prev-d2":
            prev["depth2"] = int(args[i + 1]); i += 2
        elif args[i] == "--prev-d3":
            prev["depth3"] = int(args[i + 1]); i += 2
        else:
            print("unknown arg", args[i]); sys.exit(2)

    t_max = k_hi
    a_lo = k_lo + 1
    a_hi = k_hi + w_law(k_hi) + 8   # band end + 3 hole rows + margin

    tab = {}
    if cache and os.path.exists(cache):
        with open(cache, "rb") as f:
            tab = pickle.load(f)

    if build_only:
        b_lo, b_hi = build_only
        for a in range(b_lo, b_hi + 1):
            if all((a, v) in tab for v in V_RANGE):
                continue
            for v in V_RANGE:
                tab[(a, v)] = [NumL_a(a, t, v) for t in range(0, t_max + 1)]
            print("built a=%d" % a, flush=True)
        if cache:
            with open(cache, "wb") as f:
                pickle.dump(tab, f, protocol=4)
        print("cache keys: %d" % len(tab))
        return

    # ensure coverage
    missing = [(a, v) for a in range(a_lo, a_hi + 1) for v in V_RANGE
               if (a, v) not in tab]
    if missing:
        if not cache:
            # self-contained one-shot build
            for a in range(a_lo, a_hi + 1):
                for v in V_RANGE:
                    tab[(a, v)] = [NumL_a(a, t, v) for t in range(0, t_max + 1)]
        else:
            print("ERROR: cache missing %d keys (run --build-only first)"
                  % len(missing))
            sys.exit(3)

    # fresh row for the overlap check (a = prev_k + 1) if below a_lo
    if prev["k"] is not None and prev["k"] + 1 < a_lo:
        for v in V_RANGE:
            tab[(prev["k"] + 1, v)] = [NumL_a(prev["k"] + 1, t, v)
                                       for t in range(0, prev["k"] + 1)]

    def census_k(k):
        coefs = [(-1) ** (k - j) * comb(k, j) for j in range(k + 1)]

        def diff(a, v):
            tv = tab[(a, v)]
            s = 0
            for j in range(k + 1):
                s += coefs[j] * tv[j]
            return s

        w = d2 = d3 = 0
        a = k + 1
        rows = {}
        while True:
            if a > a_hi:
                raise RuntimeError("row overflow k=%d a=%d" % (k, a))
            s = [sign(diff(a, v)) for v in V_RANGE]
            rows[a - k] = s
            if s[0] == -1:
                w += 1
                if s[1] == -1:
                    d2 += 1
                    if s[2] == -1:
                        d3 += 1
            else:
                break
            a += 1
        holes = []
        for extra in (1, 2, 3):
            if sign(diff(k + w + extra, 1)) == -1:
                holes.append(w + extra)
        return {"w": w, "depth2": d2, "depth3": d3, "holes": holes,
                "rows": {str(j): rows[j] for j in sorted(rows)}}

    per_k = {}
    for k in range(k_lo, k_hi + 1):
        per_k[k] = census_k(k)
        print("k=%d w=%d d2=%d d3=%d holes=%s"
              % (k, per_k[k]["w"], per_k[k]["depth2"], per_k[k]["depth3"],
                 per_k[k]["holes"]), flush=True)

    # ---- checks ----
    failures = []
    checks = 0

    def check(name, cond, detail=""):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append((name, detail))

    for k in range(k_lo, k_hi + 1):
        check("C1-w", per_k[k]["w"] == w_law(k),
              "k=%d w=%d expect=%d" % (k, per_k[k]["w"], w_law(k)))
        check("C2-d2", per_k[k]["depth2"] == d2_law(k),
              "k=%d d2=%d expect=%d" % (k, per_k[k]["depth2"], d2_law(k)))
        check("C3-d3", per_k[k]["depth3"] == d3_law(k),
              "k=%d d3=%d expect=%d" % (k, per_k[k]["depth3"], d3_law(k)))
        check("C4-holes", per_k[k]["holes"] == [],
              "k=%d holes=%s" % (k, per_k[k]["holes"]))

    if prev["k"] is not None:
        prevk = {prev["k"]: {"w": prev["w"], "depth2": prev["depth2"],
                             "depth3": prev["depth3"]}}
        pk = prev["k"]
    else:
        prevk = {}
        pk = None
    jumps = [k for k in range(k_lo, k_hi + 1)
             if per_k[k]["w"] > (prevk[k - 1] if k - 1 in prevk else per_k[k - 1])["w"]]
    pred_jumps = [k for k in range(k_lo, k_hi + 1) if w_law(k) > w_law(k - 1)]
    check("C5-jumps", jumps == pred_jumps,
          "jumps=%s pred=%s" % (jumps, pred_jumps))

    on2 = [k for k in range(k_lo, k_hi + 1)
           if per_k[k]["depth2"] > (prevk[k - 1] if k - 1 in prevk else per_k[k - 1])["depth2"]]
    def d2_onset_classes(k):
        # piecewise: class 17 pre-111 and post-393, class 18 on [111,392]
        if 11 <= k <= 110 or k >= 393:
            return k % 47 in (17, 24, 31, 38, 44, 4, 11)
        return k % 47 in (18, 24, 31, 38, 44, 4, 11)
    pred_on2 = [k for k in range(k_lo, k_hi + 1) if d2_onset_classes(k)]
    check("C6-d2onsets", on2 == pred_on2, "on2=%s pred=%s" % (on2, pred_on2))

    on3 = [k for k in range(k_lo, k_hi + 1)
           if per_k[k]["depth3"] > (prevk[k - 1] if k - 1 in prevk else per_k[k - 1])["depth3"]]
    def d3_onset_classes(k):
        # piecewise: class 31 up to 393, class 32 from 394
        if k <= 393:
            return k % 33 in (15, 31)
        return k % 33 in (15, 32)
    pred_on3 = [k for k in range(k_lo, k_hi + 1) if d3_onset_classes(k)]
    check("C7-d3onsets", on3 == pred_on3, "on3=%s pred=%s" % (on3, pred_on3))

    # C9/C10: certify the OLD-law divergence set (the Addendum 3 discovery)
    div2 = [k for k in range(k_lo, k_hi + 1)
            if per_k[k]["depth2"] != old_d2_law(k)]
    exp2 = [k for k in range(k_lo, k_hi + 1)
            if k >= 393 and k % 47 == 17]
    check("C9-oldd2-divergence", div2 == exp2,
          "div2=%s exp=%s" % (div2, exp2))
    div3 = [k for k in range(k_lo, k_hi + 1)
            if per_k[k]["depth3"] != old_d3_law(k)]
    exp3 = [k for k in range(k_lo, k_hi + 1)
            if k >= 394 and k % 33 == 31]
    check("C10-oldd3-divergence", div3 == exp3,
          "div3=%s exp=%s" % (div3, exp3))

    overlap = None
    if pk is not None:
        o = census_k(pk)
        overlap = {"w": o["w"], "depth2": o["depth2"], "depth3": o["depth3"],
                   "holes": o["holes"]}
        check("C8-overlap",
              (o["w"], o["depth2"], o["depth3"], o["holes"]) ==
              (prev["w"], prev["depth2"], prev["depth3"], []),
              "k=%d w=%d d2=%d d3=%d holes=%s"
              % (pk, o["w"], o["depth2"], o["depth3"], o["holes"]))

    out = {
        "meta": {
            "kit": "caps-m4row-bandlaws-20270101",
            "tool": "census_range.py",
            "k_range": [k_lo, k_hi],
            "engine": "NumL_a/diff exact integers (identical to kit engine.py)",
            "semantics": "census_extend3.py adaptive scan, holes = 3 rows past band end",
            "laws": {
                "w": "floor(3(k-1)/13) + [k in {9,18}]",
                "depth2": "piecewise (Addendum 3): (7k-25)/47 on [11,110], (7k-26)/47 on [111,392], (7k-25)/47 on [393,inf) - the k=111 phase shift REVERSES at k=393",
                "depth3": "piecewise (Addendum 3): (2k-29)/33 on [31,393], (2k-30)/33 on [394,inf)",
            },
            "prev_seed": {"k": pk, "w": prev["w"], "depth2": prev["depth2"],
                          "depth3": prev["depth3"]} if pk is not None else None,
            "overlap_check": overlap,
        },
        "verdict": "PASS" if not failures else "FAIL",
        "checks": checks,
        "failures": [{"gate": g, "detail": d} for g, d in failures],
        "derived": {
            "w_jumps": jumps,
            "w_jumps_predicted": pred_jumps,
            "depth2_onsets": on2,
            "depth2_onsets_predicted": pred_on2,
            "depth3_onsets": on3,
            "depth3_onsets_predicted": pred_on3,
            "old_d2_law_divergences": div2,
            "old_d3_law_divergences": div3,
            "endpoints": {
                "w_%d" % k_hi: per_k[k_hi]["w"],
                "depth2_%d" % k_hi: per_k[k_hi]["depth2"],
                "depth3_%d" % k_hi: per_k[k_hi]["depth3"],
            },
        },
        "k": {str(k): per_k[k] for k in range(k_lo, k_hi + 1)},
    }
    blob = json.dumps(out, sort_keys=True, separators=(",", ":"))
    md5 = hashlib.md5(blob.encode()).hexdigest()
    out["meta"]["canonical_md5"] = md5
    dest = os.path.join(HERE, "..", "output",
                        "band_census_k%d_%d.json" % (k_lo, k_hi))
    with open(dest, "w") as f:
        f.write(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print("verdict:", out["verdict"])
    print("checks:", checks, "failures:", len(failures))
    for g, d in failures[:20]:
        print("FAIL:", g, d)
    print("canonical md5:", md5)
    print("w jumps:", jumps)
    print("d2 onsets:", on2)
    print("d3 onsets:", on3)
    if overlap:
        print("overlap k=%d:" % pk, overlap)
    sys.exit(0 if not failures else 1)


if __name__ == "__main__":
    main()
