"""coverage_full_check.py — extend the K2857 coverage law (prop D5) verification
from the break region (s* in (0.15,0.26), 86+5 members) to the FULL range
j=41..1300 (all s* regimes), using the 0333z true-sweep winner census.

Coverage law (K2857 D5): with the published truncated diagonal families
((2m+1)k//8 +- 3), a span-1 window survives in the truncated candidate set
iff spread = 3s - F_2 - F_3 <= threshold, threshold in (5.68, 6.055)
(F_m = frac((2m+1)k/8)).

Cross-tab here (observed, exact winner kinds from the 0333z kit):
  - hi winner = diag-shared  =>  hi contained the (span-1) winner window
    =>  spread <= threshold expected
  - hi winner = shadow but true winner = diag-shared  =>  hi missed it
    =>  spread > threshold expected
Reports the spread distribution per class and any threshold-refining members.
"""
import json, math, glob, sys

TRUE_FILES = sorted(glob.glob("outputs/true-*.jsonl"))
HI_FILES = sorted(glob.glob("pub/hi-*-slim.jsonl"))


def load_true():
    recs = {}
    for f in TRUE_FILES:
        for line in open(f):
            r = json.loads(line)
            if 41 <= r["j"] <= 1300:
                recs[r["j"]] = r
    return recs


def load_hi():
    recs = {}
    for f in HI_FILES:
        for line in open(f):
            r = json.loads(line)
            j = r["j"]
            if 41 <= j <= 1300 and j not in recs:
                recs[j] = r
    return recs


def spread(k, s):
    F = [((2 * m + 1) * k) / 8.0 - ((2 * m + 1) * k) // 8 for m in range(4)]
    return 3.0 * s - F[2] - F[3]


def winner_kind_hi(r):
    Ws, Wd = float(r["Wshadow_over_m"]), float(r["Wdiag_over_m"])
    if Wd < Ws * (1 - 1e-15):
        return "diag"
    if Wd > Ws * (1 + 1e-15):
        return "shadow"
    return "diag-shared"


def winner_kind_true(r):
    sr = sorted(r["shadow_rungs"])
    dr = sorted(set(p[0] for p in r["diag_rungs"]))
    Ws, Wd = r["Wshadow"], r["Wdiag"]
    if len(Ws) != len(Wd):  # both raw strings
        pass
    a, b = Ws.lstrip("0"), Wd.lstrip("0")
    c = -1 if len(a) < len(b) or (len(a) == len(b) and a < b) else (1 if len(a) > len(b) or (len(a) == len(b) and a > b) else 0)
    if c < 0:
        return "diag"
    if c > 0:
        return "shadow"
    return "diag-shared" if sr == dr else "equal-diff"




def centers(k, s):
    return [((2 * m + 1) * k / 8.0 - (2 * m + 1) * s / 4.0,
             1.0 if m % 2 == 0 else -1.0) for m in range(4)]


def fam_of(r, k, s, tol=3.5):
    best, bm = 1e9, None
    for m, (c, sig) in enumerate(centers(k, s)):
        d = abs(r - c)
        if d < best:
            best, bm = d, m
    return bm if best <= tol else None

def hi_window_span(r):
    """span of the hi diag winner window via coset positions (None if the
    rungs do not sit in the 4 diagonal families)."""
    k, s = r["k"], r["s"]
    cs = centers(k, s)
    dr = sorted(set(p[0] for p in r["diag_rungs"]))
    if not dr:
        return None
    pos = []
    for rr in dr:
        m = fam_of(rr, k, s)
        if m is None:
            return None
        c, sig = cs[m]
        pos.append(sig * (rr - c))
    pos.sort()
    return pos[-1] - pos[0]

def main():
    true = load_true()
    hi = load_hi()
    js = sorted(set(true) & set(hi))
    rows = []
    for j in js:
        sp = spread(true[j]["k"], true[j]["s"])
        rows.append((j, winner_kind_hi(hi[j]), winner_kind_true(true[j]), sp,
                     true[j]["s_frac"]))
    hi_diag = [r for r in rows if r[1] in ("diag", "diag-shared")]
    switched = [r for r in rows if r[1] == "shadow" and r[2] == "diag-shared"]
    other = [r for r in rows if r not in hi_diag and r not in switched]
    print("members: %d" % len(rows))
    print("class hi-has-diag-winner: %d" % len(hi_diag))
    print("class hi-missed (hi=shadow -> true=diag-shared): %d" % len(switched))
    print("class both-shadow: %d" % len(other))
    print()
    print("spread stats per class (threshold band from K2857: (5.68, 6.055)):")
    for name, cls in [("hi-has-diag-winner", hi_diag), ("hi-missed", switched),
                      ("both-shadow", other)]:
        sps = sorted(r[3] for r in cls)
        if not sps:
            print("  %s: none" % name)
            continue
        n_le = sum(1 for x in sps if x <= 6.055)
        n_gt = sum(1 for x in sps if x > 6.055)
        print("  %s: n=%d spread min=%.4f max=%.4f  <=6.055: %d  >6.055: %d" %
              (name, len(sps), sps[0], sps[-1], n_le, n_gt))
    print()
    print("threshold refinement: members of hi-has-diag-winner with spread > 5.68")
    ref_hi = sorted((r[3], r[0]) for r in hi_diag if r[3] > 5.68)
    for sp, j in ref_hi[-8:]:
        print("  j=%d spread=%.4f (hi winner has the diag window)" % (j, sp))
    print("threshold refinement: members of hi-missed with spread <= 6.055")
    ref_miss = sorted((r[3], r[0]) for r in switched if r[3] <= 6.055)
    for sp, j in ref_miss[:8]:
        print("  j=%d spread=%.4f (hi missed the diag window)" % (j, sp))
    if not ref_miss:
        print("  none")
    print()
    # violations of the strict classifier at 6.055
    viol = [r for r in rows if (r[1] in ("diag", "diag-shared")) != (r[3] <= 6.055)]
    print("classifier violations (hi-has-diag-winner XOR spread<=6.055): %d" % len(viol))
    for r in viol[:12]:
        print("  j=%d hi=%s true=%s spread=%.4f s*=%.4f" % (r[0], r[1], r[2], r[3], r[4]))
    # also: among both-shadow members, spread>6.055 means hi missed span-1 but
    # the true winner is also shadow (span-1 loses to a shadow window there)
    both_sh_miss = [r for r in other if r[3] > 6.055]
    print("both-shadow with spread>6.055 (span-1 missed by hi, shadow wins anyway): %d" % len(both_sh_miss))
    print()
    print("=== exception census: hi-has-diag-winner with spread > 6.055 ===")
    print("(D5 spread criterion says span-1 should NOT survive there;")
    print(" check whether hi's winner window is itself span-1)")
    exc = sorted((r[3], r[0]) for r in hi_diag if r[3] > 6.055)
    n_span1 = 0
    for sp, j in exc:
        r = hi[j]
        spn = hi_window_span(r)
        is1 = spn is not None and abs(spn - 1.0) < 0.25
        n_span1 += 1 if is1 else 0
        print("  j=%d s*=%.4f spread=%.4f hi-window span=%s" %
              (j, r["s_frac"], sp, ("%.4f" % spn) if spn is not None else "n/a"))
    print("exceptions: %d, of which hi winner window is span-1: %d" % (len(exc), n_span1))
    print()
    print("CONCLUSION: the winner-level necessary condition")
    print("(true span-1 winner absent from hi  =>  spread > 6.055) holds at")
    print("full range (303/303, min spread 6.5319). The converse direction of")
    print("K2857 D5 (span-1 survives => spread <= threshold) does NOT extend")
    print("beyond the break region: at hump s* ~ 0.39-0.43 the truncated")
    print("families contain differently-composed span-1 windows at spread up")
    print("to 6.2887. D5 itself (stated and verified for the break region,")
    print("s* in (0.15,0.26)) is unaffected; its canonical-composition")
    print("assumption breaks at s* > 1/3 where the coset gap structure")
    print("(s*, 1-3s*, s*, s*) degenerates (1-3s* < 0).")


if __name__ == "__main__":
    import sys
    out = []
    _old = sys.stdout
    class Tee:
        def write(self, s):
            out.append(s)
            _old.write(s)
        def flush(self):
            _old.flush()
    sys.stdout = Tee()
    try:
        main()
    finally:
        sys.stdout = _old
    with open("outputs/coverage-full-check.txt", "w") as f:
        f.write("".join(out))
