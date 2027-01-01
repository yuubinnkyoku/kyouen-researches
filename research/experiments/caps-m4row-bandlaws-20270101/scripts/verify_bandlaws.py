#!/usr/bin/env python3
"""Band-structure law verification for the CAPS cross-divisor t=0 column.

Self-contained: embeds the exact-integer engine (NumL_a / diff, identical to
scripts/engine.py and to the K8455 T17-EXACT kit engine) and recomputes the
whole census k=2..200 from scratch, then checks every law claimed in the
README. Fail-closed: any failed gate exits nonzero without writing a PASS
verdict.

Definitions (row offset j means a = k+j; sign of diff(k,0,a,v)):
  w(k)      = max r with diff(k,0,k+j,1) < 0 for all j in [1,r]
  depth2(k) = max r with diff(k,0,k+j,v) < 0 for all j in [1,r], v in {1,2}
  depth3(k) = max r with the same for v in {1,2,3}

Gates:
  G1  w law:      w(k) = floor(3(k-1)/13) + [k in {9,18}]  on [6,200];
                  w(k) = 1 on [2,5].
  G2  w jump set: jumps of the census equal jumps of the closed-form law
                  (mod-13 residue classes {1,6,10} from k=14, plus the two +1
                  exceptions at 9 and 18, which absorb the formula jumps at
                  10 and 19).
  G3  depth2 law: floor((7k-25)/47) on [11,110]; floor((7k-26)/47) on [111,200]
                  (single phase shift at k=111); depth2(k)=1 on [3,10]; 0 at k=2.
  G4  depth2 onset set on [17,200] matches the mod-47 residue classes
                  {17,24,31,38,44,4,11} pre-shift, {18,24,31,38,44,4,11} post-shift.
  G5  depth3 law: floor((2k-29)/33) on [31,200]; small-k regime
                  depth3(3)=depth3(4)=1, depth3=0 on {2} U [5,30].
  G6  no holes: for k in [2,70] no v=1-negative row beyond the band inside the
                  full 18-row window; for k in [71,200] the 3 rows past the band
                  end are v=1-clean.
  G7  cross-check pins against K8455/K8456 exact values (k=17 x6, k=18 x4,
                  d23(28,1), d27(33,1)) and this kit's boundary pins
                  (k=43/44 wave onset, k=111/112 phase shift, k=196 w and
                  depth3 boundaries, small-k v=3 pins).
  G8  output determinism: canonical JSON md5 printed; two consecutive runs
                  must agree (checked by the caller; the script itself is
                  deterministic - no time, no randomness).

Usage: python3 verify_bandlaws.py   (writes ../output/bandlaws_verification.json)
"""
import json
import hashlib
import os
import sys
from math import comb

# ---------------- embedded exact engine (verbatim from the T17 kit) ---------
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

def diff(k, t0, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v)
               for j in range(k + 1))

def sign(d):
    return -1 if d < 0 else (0 if d == 0 else 1)

# ---------------- census recomputation -------------------------------------
K_MIN, K_MAX = 2, 200
ROW_CAP_SMALL = 18   # full window for k <= 70

def census():
    per_k = {}
    for k in range(K_MIN, K_MAX + 1):
        w = d2 = d3 = 0
        a = k + 1
        if k <= 70:
            rows = {}
            for a in range(k + 1, k + 1 + ROW_CAP_SMALL):
                rows[a - k] = [sign(diff(k, 0, a, v)) for v in (1, 2, 3)]
            j = 1
            while rows[j][0] == -1:
                w += 1
                if rows[j][1] == -1:
                    d2 += 1
                    if rows[j][2] == -1:
                        d3 += 1
                j += 1
            holes = [j for j in range(w + 2, ROW_CAP_SMALL + 1) if rows[j][0] == -1]
        else:
            rows = {}
            while True:
                s = [sign(diff(k, 0, a, v)) for v in (1, 2, 3)]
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
                if sign(diff(k, 0, k + w + extra, 1)) == -1:
                    holes.append(w + extra)
        per_k[k] = {"w": w, "depth2": d2, "depth3": d3, "holes": holes}
    return per_k

# ---------------- gates ------------------------------------------------------
def main():
    per_k = census()
    failures = []
    checks = 0

    def check(name, cond, detail=""):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append((name, detail))

    # G1 w law
    for k in range(K_MIN, K_MAX + 1):
        if 2 <= k <= 5:
            check("G1-small", per_k[k]["w"] == 1, "k=%d w=%d" % (k, per_k[k]["w"]))
        else:
            expect = (3 * (k - 1)) // 13 + (1 if k in (9, 18) else 0)
            check("G1", per_k[k]["w"] == expect,
                  "k=%d w=%d expect=%d" % (k, per_k[k]["w"], expect))

    # G2 w jump set: jumps of the census equal jumps of the closed-form law
    # (mod-13 residue classes {1,6,10} from k=14, plus the two +1 exceptions
    # at 9 and 18, which absorb the formula jumps at 10 and 19).
    def w_law(k):
        if 2 <= k <= 5:
            return 1
        return (3 * (k - 1)) // 13 + (1 if k in (9, 18) else 0)
    jumps = [k for k in range(K_MIN + 1, K_MAX + 1) if per_k[k]["w"] > per_k[k - 1]["w"]]
    pred = [k for k in range(K_MIN + 1, K_MAX + 1) if w_law(k) > w_law(k - 1)]
    check("G2", jumps == pred, "jumps=%s pred=%s" % (jumps, pred))

    # G3 depth2 law
    for k in range(K_MIN, K_MAX + 1):
        if k == 2:
            expect = 0
        elif 3 <= k <= 10:
            expect = 1
        elif 11 <= k <= 110:
            expect = (7 * k - 25) // 47
        else:
            expect = (7 * k - 26) // 47
        check("G3", per_k[k]["depth2"] == expect,
              "k=%d d2=%d expect=%d" % (k, per_k[k]["depth2"], expect))

    # G4 depth2 onset set
    on2 = [k for k in range(17, K_MAX + 1) if per_k[k]["depth2"] > per_k[k - 1]["depth2"]]
    pre = {k for k in range(17, 111) if k % 47 in (17, 24, 31, 38, 44, 4, 11)}
    post = {k for k in range(111, K_MAX + 1) if k % 47 in (18, 24, 31, 38, 44, 4, 11)}
    check("G4", on2 == sorted(pre | post), "on2=%s" % on2)

    # G5 depth3 law
    for k in range(K_MIN, K_MAX + 1):
        if k in (3, 4):
            expect = 1
        elif k == 2 or 5 <= k <= 30:
            expect = 0
        else:
            expect = (2 * k - 29) // 33
        check("G5", per_k[k]["depth3"] == expect,
              "k=%d d3=%d expect=%d" % (k, per_k[k]["depth3"], expect))

    # G6 no holes
    for k in range(K_MIN, K_MAX + 1):
        check("G6", per_k[k]["holes"] == [], "k=%d holes=%s" % (k, per_k[k]["holes"]))

    # G7 pins
    pins = [
        (17, 18, 1, -67841902168418746368000),
        (17, 18, 2, -37210599001745649672192000),
        (17, 19, 1, -2348501308278665379840000),
        (17, 19, 2, -255190634416747329011712000),
        (17, 20, 1, -41800464857986089615360000),
        (17, 21, 1, 291907528030707127418880000),
        (18, 19, 1, -3123924351481752698880000),
        (18, 20, 2, -57972437978722801874436096000),
        (18, 22, 1, -3751170889395244766330880000),
        (18, 22, 2, 3757427911788067441929517793280000),
        (23, 28, 1, -816174030675885199449135399095500800000),
        (27, 33, 1, -776798316398030860995546795275597119488000000000),
        (3, 4, 3, -3672),
        (5, 6, 3, 224640),
    ]
    sign_pins = [
        (43, 49, 2, +1), (44, 50, 2, -1),
        (111, 127, 2, +1), (112, 128, 2, -1), (112, 127, 2, -1),
        (196, 241, 1, -1), (196, 242, 1, +1),
        (196, 207, 3, -1), (196, 208, 3, +1),
    ]
    for (k, a, v, want) in pins:
        got = diff(k, 0, a, v)
        check("G7-pin", got == want, "d%d(%d,%d)=%d want=%d" % (k, a, v, got, want))
    for (k, a, v, want) in sign_pins:
        got = sign(diff(k, 0, a, v))
        check("G7-sign", got == want, "sign d%d(%d,%d)=%d want=%d" % (k, a, v, got, want))

    # assemble output
    out = {
        "meta": {
            "kit": "caps-m4row-bandlaws-20270101",
            "k_range": [K_MIN, K_MAX],
            "engine": "embedded NumL_a/diff (exact integers), identical to K8455 kit",
            "gates": ["G1 w-law", "G2 w-jump-set", "G3 depth2-law",
                      "G4 depth2-onset-set", "G5 depth3-law", "G6 no-holes",
                      "G7 pins x23", "G8 determinism (canonical md5)"],
        },
        "verdict": "PASS" if not failures else "FAIL",
        "checks": checks,
        "failures": [{"gate": g, "detail": d} for g, d in failures],
        "derived": {
            "w_jumps": jumps,
            "depth2_onsets": on2,
            "depth3_onsets": [k for k in range(31, K_MAX + 1)
                              if per_k[k]["depth3"] > per_k[k - 1]["depth3"]],
            "w_law_exceptions": [9, 18],
            "depth2_phase_shift_at": 111,
        },
        "k": {str(k): per_k[k] for k in range(K_MIN, K_MAX + 1)},
    }
    blob = json.dumps(out, sort_keys=True, separators=(",", ":"))
    md5 = hashlib.md5(blob.encode()).hexdigest()
    out["meta"]["canonical_md5"] = md5
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "output", "bandlaws_verification.json")
    with open(dest, "w") as f:
        f.write(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print("verdict:", out["verdict"])
    print("checks:", checks, " failures:", len(failures))
    for g, d in failures[:20]:
        print("FAIL:", g, d)
    print("canonical md5:", md5)
    sys.exit(0 if not failures else 1)

if __name__ == "__main__":
    main()
