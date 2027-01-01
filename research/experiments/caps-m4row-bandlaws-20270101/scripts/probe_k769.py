#!/usr/bin/env python3
"""Discriminative probe for the depth2 THIRD phase transition candidate
k=769 (m=114), the next class-17 onset after the falsified candidates
k=628 (m=94, Addendum 6), k=675 (m=100, Addendum 4) and k=722 (m=107,
Addendum 7). The k=722 probe falsified the K8462 2-point extrapolation;
k=769 is the next point where the current law floor((7k-25)/47)
increments (7*769-25 = 5358 = 47*114) while the pre-111 flipped form
floor((7k-26)/47) does not (5357 = 47*113 + 46).

Discriminator (exact integers, no law assumed):
  depth2(769) == 114  -> NO transition at 769; current law
                        floor((7k-25)/47) = floor(5358/47) = 114 holds.
  depth2(769) == 113  -> THIRD transition at k=769; flipped law
                        floor((7k-26)/47) = floor(5357/47) = 113.
  (depth2(768) = 113 and depth2(770) = 114 under BOTH hypotheses,
   so k=769 is the sole discriminating point.)

Also computed at k in {768, 769, 770} (45..47 k past the continuous
census frontier k=723): w(k) (law: floor(3(k-1)/13); all 177, no jump
measurable - k=768 jumps from w(767)=176 but 767 is uncensused),
depth3(k) (law: floor((2k-30)/33); all 45, no onset in range - next
is 774 = 15 mod 33), and holes (3 rows past band end).

Usage:
  python3 probe_k769.py --build-only A_LO A_HI   # chunked table build
  python3 probe_k769.py                           # census + pins + verdict

Self-contained: embeds the exact-integer engine NumL_a / diff, identical
to scripts/engine.py and census_range.py. Fail-closed: exit nonzero on
any internal inconsistency (table vs direct path, scan overflow).
Deterministic: no time, no randomness in the output.
"""
import json
import hashlib
import os
import pickle
import sys
import time
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
V_RANGE = (1, 2, 3)
K_SET = (768, 769, 770)
T_MAX = 770          # covers k=770
A_LO = 769           # k=768 scans from a=769
A_HI = 770 + 177 + 4 # k=770: w(770)=177 (law) + margin
CACHE = os.path.join(HERE, "probe_k769_tab.pkl")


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


def d2_law_current(k):
    # post-393 refined law (Addendum 3)
    return (7 * k - 25) // 47


def d2_law_flipped(k):
    # hypothetical third transition at k=769 (mirror of the k=111 shift)
    return (7 * k - 26) // 47


def d3_law(k):
    # post-394 refined law (Addendum 3)
    return (2 * k - 30) // 33


def build_only(a_lo, a_hi):
    tab = {}
    if os.path.exists(CACHE):
        with open(CACHE, "rb") as f:
            tab = pickle.load(f)
    for a in range(a_lo, a_hi + 1):
        if all((a, v) in tab for v in V_RANGE):
            continue
        for v in V_RANGE:
            tab[(a, v)] = [NumL_a(a, t, v) for t in range(0, T_MAX + 1)]
        print("built a=%d" % a, flush=True)
    with open(CACHE, "wb") as f:
        pickle.dump(tab, f, protocol=4)
    print("cache keys: %d" % len(tab))


def coefs_for(k):
    return [(-1) ** (k - j) * comb(k, j) for j in range(k + 1)]


def diff_table(tab, k, a, v):
    tv = tab[(a, v)]
    c = coefs_for(k)
    s = 0
    for j in range(k + 1):
        s += c[j] * tv[j]
    return s


def diff_direct(k, a, v):
    c = coefs_for(k)
    s = 0
    for j in range(k + 1):
        s += c[j] * NumL_a(a, j, v)
    return s


def census_k(tab, k):
    w = d2 = d3 = 0
    a = k + 1
    rows = {}
    while True:
        if a > A_HI:
            raise RuntimeError("row overflow k=%d a=%d" % (k, a))
        s = [sign(diff_table(tab, k, a, v)) for v in V_RANGE]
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
        if sign(diff_table(tab, k, k + w + extra, 1)) == -1:
            holes.append(w + extra)
    return {"w": w, "depth2": d2, "depth3": d3, "holes": holes,
            "rows": {str(j): rows[j] for j in sorted(rows)}}


def main():
    args = sys.argv[1:]
    if args and args[0] == "--build-only":
        build_only(int(args[1]), int(args[2]))
        return

    if not os.path.exists(CACHE):
        print("ERROR: no cache; run --build-only first", file=sys.stderr)
        sys.exit(3)
    with open(CACHE, "rb") as f:
        tab = pickle.load(f)
        try:
            os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
        except (AttributeError, OSError):
            pass
    missing = [(a, v) for a in range(A_LO, A_HI + 1) for v in V_RANGE
               if (a, v) not in tab]
    if missing:
        print("ERROR: cache missing %d keys" % len(missing), file=sys.stderr)
        sys.exit(3)

    per_k = {}
    for k in K_SET:
        per_k[k] = census_k(tab, k)
        print("k=%d w=%d d2=%d d3=%d holes=%s"
              % (k, per_k[k]["w"], per_k[k]["depth2"], per_k[k]["depth3"],
                 per_k[k]["holes"]), flush=True)

    # ---- pins: direct (non-table) path, exact integer equality ----
    pins = []
    pin_fail = []

    def pin(k, a, v, expect_sign):
        dt = diff_table(tab, k, a, v)
        dd = diff_direct(k, a, v)
        ok_val = dt == dd
        ok_sign = sign(dd) == expect_sign
        pins.append({"k": k, "a": a, "v": v,
                     "table": str(dt), "direct": str(dd),
                     "value_match": ok_val, "sign": sign(dd),
                     "expect_sign": expect_sign})
        if not (ok_val and ok_sign):
            pin_fail.append("k=%d a=%d v=%d" % (k, a, v))

    for k in K_SET:
        r = per_k[k]
        # band end (w boundary): rows k+w (neg) and k+w+1 (non-neg)
        pin(k, k + r["w"], 1, -1)
        pin(k, k + r["w"] + 1, 1, 1 if r["w"] + 1 not in r["holes"] else -1)
        # depth2 boundary: rows k+d2 (v=2 neg) and k+d2+1 (v=2 non-neg)
        pin(k, k + r["depth2"], 2, -1)
        pin(k, k + r["depth2"] + 1, 2, 1)
        # depth3 boundary: rows k+d3 (v=3 neg) and k+d3+1 (v=3 non-neg)
        pin(k, k + r["depth3"], 3, -1)
        pin(k, k + r["depth3"] + 1, 3, 1)

    # ---- checks ----
    failures = []
    checks = 0

    def check(name, cond, detail=""):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append((name, detail))

    for k in K_SET:
        r = per_k[k]
        check("P1-w-law", r["w"] == w_law(k),
              "k=%d w=%d expect=%d" % (k, r["w"], w_law(k)))
        check("P4-holes", r["holes"] == [], "k=%d holes=%s" % (k, r["holes"]))
        check("P3-d3-law", r["depth3"] == d3_law(k),
              "k=%d d3=%d expect=%d" % (k, r["depth3"], d3_law(k)))
    # depth2: the discriminator itself (do NOT check against a single law)
    d2_769 = per_k[769]["depth2"]
    check("P2a-d2-768", per_k[768]["depth2"] == 113,
          "k=768 d2=%d expect 113 (both hypotheses)" % per_k[768]["depth2"])
    check("P2b-d2-770", per_k[770]["depth2"] == 114,
          "k=770 d2=%d expect 114 (both hypotheses)" % per_k[770]["depth2"])
    check("P2c-d2-769-binary", d2_769 in (113, 114),
          "k=769 d2=%d not in {113,114}" % d2_769)
    # depth3: no onset in range (all three equal, 45 by law)
    check("P5-d3-constant", per_k[768]["depth3"] == per_k[769]["depth3"]
          and per_k[769]["depth3"] == per_k[770]["depth3"],
          "d3 sequence %d,%d,%d" % (per_k[768]["depth3"],
                                    per_k[769]["depth3"],
                                    per_k[770]["depth3"]))
    check("P6-pins", not pin_fail, "pin failures: %s" % pin_fail)
    # table/direct exact integer equality for every pinned row
    check("P7-pin-values", all(p["value_match"] for p in pins),
          "table vs direct value mismatch")

    verdict_transition = (d2_769 == 113)
    hypothesis = ("THIRD TRANSITION AT k=769: depth2(769)=113 matches the "
                  "flipped law floor((7k-26)/47); onset class 17 -> 18 "
                  "(mod 47) again; next candidates 816, 863."
                  if verdict_transition else
                  "NO TRANSITION AT k=769: depth2(769)=114 matches the "
                  "current law floor((7k-25)/47); the third transition, "
                  "if any, fires elsewhere (next class-17 onsets 816, "
                  "863, 910). Fourth consecutive falsification after "
                  "628, 675, 722.")

    out = {
        "meta": {
            "kit": "caps-m4row-bandlaws-20270101",
            "tool": "probe_k769.py",
            "purpose": "discriminate the depth2 third-transition candidate k=769 (m=114), the next class-17 onset after the falsified 628/675/722",
            "k_set": list(K_SET),
            "engine": "NumL_a/diff exact integers (identical to kit engine.py)",
            "semantics": "census_extend3.py adaptive scan, holes = 3 rows past band end",
            "hypotheses": {
                "no_transition": "depth2(769) = floor((7*769-25)/47) = 114",
                "third_transition": "depth2(769) = floor((7*769-26)/47) = 113",
                "context": "depth2(768)=113 and depth2(770)=114 under both",
            },
        },
        "verdict": "PASS" if not failures else "FAIL",
        "checks": checks,
        "failures": [{"gate": g, "detail": d} for g, d in failures],
        "derived": {
            "census": {str(k): {"w": per_k[k]["w"], "depth2": per_k[k]["depth2"],
                                "depth3": per_k[k]["depth3"],
                                "holes": per_k[k]["holes"]} for k in K_SET},
            "d2_769": d2_769,
            "verdict_transition_at_769": verdict_transition,
            "hypothesis": hypothesis,
            "laws_far_extrapolation": {
                "w": {str(k): {"observed": per_k[k]["w"], "law": w_law(k)}
                       for k in K_SET},
                "depth3": {str(k): {"observed": per_k[k]["depth3"],
                                    "law": d3_law(k)} for k in K_SET},
                "depth2": {str(k): {"observed": per_k[k]["depth2"],
                                    "law_current": d2_law_current(k),
                                    "law_flipped": d2_law_flipped(k)}
                           for k in K_SET},
            },
            "pins": pins,
        },
    }
    canon = json.dumps(out, sort_keys=True, separators=(",", ":"))
    out["canonical_md5"] = hashlib.md5(canon.encode()).hexdigest()

    out_path = os.path.join(HERE, "probe_k769.json")
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("verdict:", out["verdict"], "checks:", checks,
          "failures:", len(failures))
    print("d2(769) =", d2_769)
    print("TRANSITION AT 769:", verdict_transition)
    for g, d in failures:
        print("FAIL", g, d)
    print("canonical md5:", out["canonical_md5"])
    print("wrote", out_path)


if __name__ == "__main__":
    main()
