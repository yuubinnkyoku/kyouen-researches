#!/usr/bin/env python3
"""Session s11 1900z: (a') 5th-counterexample search.

Extends the 1840z census (gap8-4th-ce-orbits-1e21-1840z) in three directions:
  1. k=19 column beyond m <= 1e21: Fibonacci indices n = 95..113 (odd, 3 !| n),
     i.e. m = 85*F(n) up to ~1.6e25. The 4 known counterexamples sit at
     n = 31, 41, 71 in this column.
  2. Ten NEW columns: for each of the 10 squarefree seed chains s in
     {5,13,29,53,85,173,229,293,365,445}, the next solution (j+1) of
     (2k)^2 - s a^2 = -1 after the 1840z columns, and ALL its orbit
     classes with m <= CAP2 (1840z stopped at the j listed in
     famA_extend.COLUMNS; the three latest columns s=293/365/445 have
     their first class beyond 1e24, so they contribute 0 classes here).
  3. All 15 existing columns continued from 1e21 to CAP2 = 1e24.

Per-class decision protocol is exactly the 1840z one (famA_extend.decide_class):
  W_ge_2w  <=> not feasible(B, 2w-2, 5)
  W_le_2w  <=> family-A threat box non-empty
  D_le_2wp4 / D_le_2wp2 <=> feasible(rot(B), 2w+4 / 2w+2, 5)
  COUNTEREXAMPLE <=> W_ge & W_le & D_le4 & not D_le2.
The D_le_2wp2 alarm catches gap <= 2 for ANY W <= 2w (w2 grid: W != 2w-2),
so any revised-conjecture violation among the new classes is flagged.

All deterministic (Miller-Rabin bases fixed, Pollard c = 1,2,3,...).
Outputs: outputs/famA-extend2.jsonl (append/resume), outputs/famA-extend2-exact.jsonl.
"""
import sys, json, os, time
from math import isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from famA_extend import (factor, coset_B_big, feasible, unit_of, COLUMNS,
                         PUBLISHED)
from kyouen_lib import min_span

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "famA-extend2.jsonl")
OUTE = os.path.join(HERE, "..", "outputs", "famA-extend2-exact.jsonl")
OLD = os.path.join(HERE, "..", "outputs", "famA-extend.jsonl")

CAP1 = 10 ** 21   # published census bound (1840z)
CAP2 = 10 ** 24   # extension bound for existing columns
MAX_POINTS = 30000
EXACT_MAX_POINTS = 3000
CHECKPOINT_S = 220.0

# 10 new columns: next (j+1) element of each seed chain, verified 4k^2+1 = s a^2.
NEW_COLUMNS = [
    (1970299,     5, 1762289),
    (15174909,   13, 8417525),
    (686105,     29, 254813),
    (12057409,   53, 3312425),
    (108020871,  85, 23433017),
    (2794831741, 173, 424974245),
    (10000424565, 229, 1321693313),
    (30579852059, 293, 3572988065),
    (82699901011, 365, 8657421317),
    (202650098049, 445, 19213071917),
]

# k=19 column classes beyond 1e21: n in 95..113 odd with 3 !| n
K19_NS = [95, 97, 101, 103, 107, 109, 113]


def fib_lucas(n):
    """(F(n), L(n)) via fast doubling."""
    def fd(n):
        if n == 0:
            return (0, 1)
        f, g = fd(n // 2)
        c = f * (2 * g - f)
        d = f * f + g * g
        return (c, d) if n % 2 == 0 else (d, c + d)
    F, F1 = fd(n)
    return F, 2 * F1 - F


def decide_class2(m, k, w, e, s, a, full=False):
    """1840z decide_class, JSON-safe (big ints as strings), exact on alarm."""
    f = factor(m)
    B = coset_B_big(m, f)
    nB = len(B)
    rec = {"m": str(m), "k": k, "w": str(w), "e": str(e), "n": nB}
    if nB < 5:
        rec["status"] = "tiny"
        return rec
    if nB > MAX_POINTS:
        rec["status"] = "skipped_too_many_points"
        return rec
    c = 2 + 2 * k * w
    H = w - 4 * k
    b = w + 4 * k
    sx = 2 * k * w - 2
    assert c * c + H * H == m * m and sx * sx + b * b == m * m
    assert c % 4 == 0 and sx % 4 == 0
    two_w = 2 * w
    w_ge = not feasible(B, two_w - 2, 5)
    others = [Q for Q in B if not (Q[0] in (c, sx) and abs(Q[1]) in (H, b))]
    box = [Q for Q in others if sx <= Q[0] <= sx + two_w and -b <= Q[1] <= H]
    w_le = len(box) > 0
    rec["W_ge_2w"] = w_ge
    rec["W_le_2w"] = w_le
    rot = [(x - y, x + y) for (x, y) in B]
    d_le4 = feasible(rot, two_w + 4, 5)
    d_le2 = feasible(rot, two_w + 2, 5)
    rec["D_le_2wp4"] = d_le4
    rec["D_le_2wp2"] = d_le2
    ce = w_ge and w_le and d_le4 and not d_le2
    rec["COUNTEREXAMPLE"] = ce
    rec["status"] = "decided"
    if ce or full or d_le2:
        if nB <= EXACT_MAX_POINTS:
            W = min_span(B, 5)
            D = min_span(rot, 5)
            rec["W"] = str(W)
            rec["D"] = str(D)
            rec["gap"] = D - W
        else:
            rec["exact_skipped_big"] = True
        if ce:
            rec["threat_box"] = [[str(q[0]), str(q[1])] for q in box[:4]]
    return rec


def span_exact(pts, hi):
    """Exact min-5-span of pts via integer binary search on the feasible
    predicate (monotone). Cross-checked against kyouen_lib.min_span.
    hi must satisfy feasible(pts, hi, 5) (an upper bound with a witness)."""
    lo = 0
    # ensure hi is feasible; if not, no 5 points at all
    if not feasible(pts, hi, 5):
        return None
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(pts, mid, 5):
            hi = mid
        else:
            lo = mid + 1
    return lo


def decide_class2_bigexact(rec, m, k, w):
    """Fill exact W/D for a decided class with big |B| via binary search."""
    f = factor(m)
    B = coset_B_big(m, f)
    rot = [(x - y, x + y) for (x, y) in B]
    two_w = 2 * w
    W = span_exact(B, two_w - 2)          # feasible for lt-side classes
    if W is None:
        W = span_exact(B, two_w + 4)      # ge-side with W <= 2w+4
    if W is None:
        W = span_exact(B, 8 * m)          # last resort
    D = span_exact(rot, two_w + 2) if rec.get("D_le_2wp2") else None
    if D is None:
        D = span_exact(rot, two_w + 4) if rec.get("D_le_2wp4") else None
    if D is None:
        D = span_exact(rot, 8 * m)       # last resort
    rec["W"] = str(W)
    rec["D"] = str(D)
    rec["gap"] = D - W
    rec["exact_method"] = "binsearch"
    return rec


def orbit_classes(k, s, a, lo, hi):
    """Yield (m, w, e) on the (w0,1) seed orbit with lo < m <= hi, w > 4k, odd-odd."""
    t, u = unit_of(s)
    w0 = isqrt(s - 4)
    assert w0 * w0 == s - 4
    w, e = w0, 1
    while True:
        w, e = (t * w + s * u * e) // 2, (u * w + t * e) // 2
        if w % 2 == 1 and e % 2 == 1 and w > 4 * k:
            m = a * s * e
            if m > hi:
                return
            if m > lo:
                yield (m, w, e)
        elif a * s * e > hi and w > 4 * k:
            return


def load_done(paths):
    d = set()
    for p in paths:
        if p and os.path.exists(p):
            for line in open(p):
                try:
                    d.add(str(json.loads(line)["m"]))
                except Exception:
                    pass
    return d


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    t0 = time.time()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    done = load_done([OUT, OLD])
    out = open(OUT, "a")
    stop = [False]

    def emit(rec, tag):
        out.write(json.dumps(rec) + "\n")
        out.flush()
        ms = rec["m"]
        print(f"[{tag}] m={ms[:24]}{'..' if len(ms)>24 else ''} k={rec.get('k')} "
              f"n={rec.get('n')} ce={rec.get('COUNTEREXAMPLE')} "
              f"Wside={'ge' if rec.get('W_ge_2w') else 'lt'}{'+le' if rec.get('W_le_2w') else ''} "
              f"alarmD2={rec.get('D_le_2wp2')} st={rec.get('status')} "
              f"el={time.time()-t0:.0f}s", flush=True)
        if rec.get("COUNTEREXAMPLE"):
            print("*** NEW COUNTEREXAMPLE ***", ms, rec.get("k"), flush=True)
        if time.time() - t0 > CHECKPOINT_S:
            stop[0] = True

    if mode in ("all", "k19"):
        for n in K19_NS:
            if stop[0]:
                print("checkpoint stop (k19)", flush=True)
                return
            F, L = fib_lucas(n)
            m = 85 * F
            if str(m) in done:
                continue
            rec = decide_class2(m, 19, L, F, 5, 17)
            rec["fib_n"] = n
            emit(rec, f"k19-n{n}")
        print("k19 column done", flush=True)

    if mode in ("all", "newcols"):
        for (k, s, a) in NEW_COLUMNS:
            assert 4 * k * k + 1 == s * a * a, (k, s, a)
            cnt = 0
            for (m, w, e) in orbit_classes(k, s, a, 0, CAP2):
                if stop[0]:
                    print("checkpoint stop (newcols)", flush=True)
                    return
                if str(m) in done:
                    continue
                rec = decide_class2(m, k, w, e, s, a)
                emit(rec, f"nc-k{k}")
                cnt += 1
            print(f"new column k={k} s={s}: {cnt} classes", flush=True)

    if mode in ("all", "beyond"):
        for (k, s, a) in COLUMNS:
            cnt = 0
            for (m, w, e) in orbit_classes(k, s, a, CAP1, CAP2):
                if stop[0]:
                    print("checkpoint stop (beyond)", flush=True)
                    return
                if str(m) in done:
                    continue
                rec = decide_class2(m, k, w, e, s, a)
                emit(rec, f"by-k{k}")
                cnt += 1
            print(f"beyond column k={k}: {cnt} classes", flush=True)

    if mode == "xcheck":
        # span_exact (integer binary search) vs kyouen_lib.min_span on the
        # published 1840z exact census: independent algorithm cross-check.
        OLDE = os.path.join(HERE, "..", "outputs", "famA-extend-exact.jsonl")
        cols = {kk: (ss, aa) for (kk, ss, aa) in COLUMNS}
        bad = 0
        n = 0
        for line in open(OLDE):
            r = json.loads(line)
            if n >= 40:
                break
            if r.get("status") != "decided" or "W" not in r:
                continue
            s, a = cols[r["k"]]
            f = factor(r["m"])
            B = coset_B_big(r["m"], f)
            rot = [(x - y, x + y) for (x, y) in B]
            Wb = span_exact(B, r["W"] + 8)
            Db = span_exact(rot, r["D"] + 8)
            ok = (Wb == r["W"]) and (Db == r["D"])
            n += 1
            if not ok:
                bad += 1
                print("XCHECK MISMATCH", r["m"], "pub", r["W"], r["D"],
                      "bin", Wb, Db)
            else:
                print(f"xcheck ok m={r['m']} W={Wb} D={Db}", flush=True)
        print(f"xcheck done: {n} checked, {bad} mismatches")
        return

    if mode == "bigexact":
        # exact W/D via binary search for decided classes with 810 < nB
        donee = load_done([OUTE])
        cols = {kk: (ss, aa) for (kk, ss, aa) in list(COLUMNS) + NEW_COLUMNS}
        exe = open(OUTE, "a")
        for line in open(OUT):
            if time.time() - t0 > CHECKPOINT_S:
                print("checkpoint stop (bigexact)", flush=True)
                return
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("status") != "decided":
                continue
            if "W" in r or str(r["m"]) in donee:
                continue
            if r.get("n", 0) <= 810:
                continue
            if not r.get("D_le_2wp2"):
                continue  # non-alarm big classes: gap >= 4 from decisions
            rec = dict(r)
            rec = decide_class2_bigexact(rec, int(r["m"]), r["k"], int(r["w"]))
            exe.write(json.dumps(rec) + "\n")
            exe.flush()
            print(f"[bigexact] m={rec['m'][:24]} k={rec['k']} W={rec.get('W')} "
                  f"D={rec.get('D')} gap={rec.get('gap')} el={time.time()-t0:.0f}s",
                  flush=True)
        print("bigexact pass done", flush=True)
        return

    if mode == "bigexact2":
        # addendum-2: exact W/D for ALL remaining decided classes with big |B|
        # (including non-alarm ge-side classes whose gap is NOT determined by
        # decisions alone -- the 26 open-only-via-FamilyV classes).
        donee = load_done([OUTE])
        exe = open(OUTE, "a")
        for line in open(OUT):
            if time.time() - t0 > CHECKPOINT_S:
                print("checkpoint stop (bigexact2)", flush=True)
                return
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("status") != "decided":
                continue
            if "W" in r or str(r["m"]) in donee:
                continue
            if r.get("n", 0) <= 810:
                continue
            rec = dict(r)
            rec = decide_class2_bigexact(rec, int(r["m"]), r["k"], int(r["w"]))
            exe.write(json.dumps(rec) + "\n")
            exe.flush()
            print(f"[bigexact2] m={rec['m'][:24]} k={rec['k']} W={rec.get('W')} "
                  f"D={rec.get('D')} gap={rec.get('gap')} el={time.time()-t0:.0f}s",
                  flush=True)
        print("bigexact2 pass done", flush=True)
        return

    if mode in ("all", "exact"):
        donee = load_done([OUTE])
        cols = {kk: (ss, aa) for (kk, ss, aa) in list(COLUMNS) + NEW_COLUMNS}
        exe = open(OUTE, "a")
        for line in open(OUT):
            if stop[0]:
                print("checkpoint stop (exact)", flush=True)
                return
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("status") not in ("decided",):
                continue
            if "W" in r or str(r["m"]) in donee:
                continue
            if r.get("n", 0) > 810:
                continue
            s, a = cols[r["k"]]
            rec = decide_class2(int(r["m"]), r["k"], int(r["w"]), int(r["e"]),
                                s, a, full=True)
            exe.write(json.dumps(rec) + "\n")
            exe.flush()
            print(f"[exact] m={rec['m'][:24]} k={rec['k']} W={rec.get('W')} "
                  f"D={rec.get('D')} gap={rec.get('gap')} el={time.time()-t0:.0f}s",
                  flush=True)
        print("exact pass done", flush=True)

    print("MODE DONE", mode, "total elapsed", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
