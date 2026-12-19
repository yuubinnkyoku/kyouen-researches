#!/usr/bin/env python3
"""k5run.py — walk driver: discovers the complete W/D piece map for the k=5
model by exact cell verification (Theorem C5 machine proof, step 1).
Port of c4run.py (c4-proof-0312z kit) to the 22-point model (k5core2).

Walk: start at t=1+ with the claim discovered near 1; verify the claim
rightward with k5core2.verify_interval (exact cells); at the first failing
check point, locate the switch (zone root or rational breakpoint), discover
the next claim, certify the boundary, and continue. Checkpoints after every
piece (k5walk-state.json) so the run can resume across process restarts.

Usage: python3 k5run.py [resume] [budget_seconds]
"""
import sys, json, time
from fractions import Fraction as Fr
import k5core2 as C
from poly import (padd, psub, pmul, pneg, cauchy_bound, to_int_poly,
                  isolate_roots, sturm_chain, count_roots, squarefree, pgcd,
                  refine_interval)

STATE = "k5walk-state.json"
LOG = open("k5walk-log.txt", "a", buffering=1)

def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.write(s + "\n")

def pkey(p):
    return C.poly_key(p)

def pl(p):
    return [str(c) for c in p]

def unp(l):
    return [Fr(c) for c in l]

def big_for(w, d):
    atoms = C.atom_polys(w, d)
    Bt = Fr(0)
    for (k, i, j, poly) in atoms:
        if poly:
            Bt = max(Bt, cauchy_bound(to_int_poly([Fr(c) for c in poly])))
    return max(Bt + 2, Fr(60)), Bt

def discover2(m, cell_lo, cell_hi):
    """Claim candidates at m, intersected with a second point in the same
    sign-constant cell. Returns (w, d) polys."""
    W1, D1, wc1, dc1 = C.discover(m)
    m2 = (m + cell_hi) / 2 if cell_hi is not None else m + Fr(1, 10**6)
    if cell_lo is not None and m2 <= cell_lo:
        m2 = (cell_lo + m) / 2
    W2, D2, wc2, dc2 = C.discover(m2)
    wk1 = {pkey(c[3]): c for c in wc1}
    wk2 = {pkey(c[3]): c for c in wc2}
    dk1 = {pkey(c[3]): c for c in dc1}
    dk2 = {pkey(c[3]): c for c in dc2}
    wint = [kk for kk in wk1 if kk in wk2]
    dint = [kk for kk in dk1 if kk in dk2]
    assert wint and dint, ("empty candidate intersection", m, m2)
    if len(wint) > 1 or len(dint) > 1:
        log("  WARNING: ambiguous claim at %s (w=%d d=%d cands)" % (m, len(wint), len(dint)))
    return list(wk1[wint[0]][3]), list(dk1[dint[0]][3])

def load_state():
    try:
        return json.load(open(STATE))
    except Exception:
        return None

def save_state(st):
    json.dump(st, open(STATE, "w"), indent=1)

def main():
    args = sys.argv[1:]
    resumed = "resume" in args
    budget = None
    for a in args:
        if a not in ("resume",):
            budget = float(a)
    st = load_state() if resumed else None
    if st is None:
        st = {
            "pieces": [],       # {a, b (None=inf), w, d, fail(w==d)}
            "boundaries": [],   # {type: zone|rat, l, r | point, wA,dA,wB,dB, bpoly}
            "rats": [],         # sorted strings of all rational atom roots seen
            "cursor": "1",      # current piece start
            "claim": None,      # current claim [w, d] as strings
            "done": False,
        }
        m0 = Fr(1001, 1000)
        w, d = discover2(m0, Fr(1), Fr(1002, 1000))
        st["claim"] = [pl(w), pl(d)]
        log("walk start: claim at t=1.001 discovered")
    t0 = time.time()
    nsteps = 0
    while not st["done"]:
        nsteps += 1
        if nsteps > 400:
            log("STEP LIMIT"); break
        if budget is not None and time.time() - t0 > budget:
            log("BUDGET STOP (resume to continue) pieces=%d" % len(st["pieces"]))
            save_state(st)
            return 2
        cur = Fr(st["cursor"])
        w = unp(st["claim"][0]); d = unp(st["claim"][1])
        BIG, Bt = big_for(w, d)
        res, rats, zones = C.verify_interval(cur, BIG, w, d, stop_early=True,
                                             label="w%d" % len(st["pieces"]))
        assert not C.OVERLAPS, ("coverage audit", C.OVERLAPS[:3])
        for r0 in rats:
            if str(r0) not in st["rats"]:
                st["rats"].append(str(r0))
        bad = [i for i, r in enumerate(res) if not r[1]]
        if not bad:
            # claim holds on (cur, inf): final piece
            st["pieces"].append({"a": str(cur), "b": None,
                                 "w": pl(w), "d": pl(d),
                                 "fail": pkey(w) == pkey(d),
                                 "Bt": str(Bt), "BIG": str(BIG)})
            st["done"] = True
            log("piece %d: ( %s , inf ) FINAL  fail=%s  checks=%d" %
                (len(st["pieces"]) - 1, cur, pkey(w) == pkey(d), len(res)))
            save_state(st)
            break
        k = bad[0]
        m_fail, ok, gs, desc, fails, lo, hi = res[k]
        m_prev = res[k - 1][0] if k > 0 else cur
        log("piece %d start %s: first fail at %s (%s) after %s (%d cells ok)"
            % (len(st["pieces"]), cur, m_fail, desc, m_prev, k))
        if desc.startswith("cell"):
            # switch at the left edge of the failing cell = a rational
            # breakpoint (a zone-right edge would have failed at its c2)
            r0 = Fr(lo)
            assert r0 in rats or r0 == cur, ("cell left edge not a known rat", r0)
            if r0 == cur:
                # switch hides at/before the piece start: rediscover and
                # restart the piece from cur
                w2, d2 = discover2(m_fail, lo, hi)
                if pkey(w2) == pkey(w) and pkey(d2) == pkey(d):
                    log("STUCK: rediscovery returned same claim at", m_fail)
                    save_state(st); break
                st["claim"] = [pl(w2), pl(d2)]
                log("  restart piece at %s with rediscovered claim (WARNING: previous zone boundary may be superseded)" % cur)
                save_state(st)
                continue
            assert r0 > cur, ("rational boundary at/before piece start", r0, cur)
            # new claim at the failing point
            w2, d2 = discover2(m_fail, lo, hi)
            assert not (pkey(w2) == pkey(w) and pkey(d2) == pkey(d)), "no claim change at rat"
            # boundary certification: both claims must agree at r0 with brute
            Wb, Db = C.brute_WD(r0)
            okb = (C.ev(w, r0) == Wb == C.ev(w2, r0) and
                   C.ev(d, r0) == Db == C.ev(d2, r0))
            assert okb, ("rational boundary mismatch", r0, Wb, Db)
            st["boundaries"].append({
                "type": "rat", "point": str(r0),
                "wA": pl(w), "dA": pl(d), "wB": pl(w2), "dB": pl(d2),
                "W": str(Wb), "D": str(Db)})
            st["pieces"].append({"a": str(cur), "b": str(r0),
                                 "w": pl(w), "d": pl(d),
                                 "fail": pkey(w) == pkey(d),
                                 "Bt": str(Bt), "BIG": str(BIG)})
            log("  boundary RAT at %s ; piece %d = ( %s , %s ) fail=%s" %
                (r0, len(st["pieces"]) - 1, cur, r0, pkey(w) == pkey(d)))
            st["cursor"] = str(r0)
            st["claim"] = [pl(w2), pl(d2)]
            save_state(st)
            continue
        # zone case
        assert desc.startswith("vcellR"), ("unexpected failing desc", desc)
        zi = int(desc[len("vcellR"):].split("(")[0])
        z = zones[zi]
        # certify: claim-diff polynomials have exactly one root in the zone
        w2, d2 = discover2(m_fail, None, z[1])
        assert not (pkey(w2) == pkey(w) and pkey(d2) == pkey(d)), "no claim change at zone"
        binfo = []
        if pkey(w) != pkey(w2):
            bp = psub(w, w2)
            ch = sturm_chain([Fr(c) for c in squarefree([Fr(c) for c in bp])])
            n = count_roots(ch, z[0], z[1])
            assert n == 1, ("w bpoly roots in zone", n)
            binfo.append(["w", pl(bp)])
        if pkey(d) != pkey(d2):
            bp = psub(d, d2)
            ch = sturm_chain([Fr(c) for c in squarefree([Fr(c) for c in bp])])
            n = count_roots(ch, z[0], z[1])
            assert n == 1, ("d bpoly roots in zone", n)
            binfo.append(["d", pl(bp)])
        assert binfo, "no claim diff at zone boundary"
        # refine the zone for the record
        chz = z[2]
        l, r = refine_interval(chz, z[0], z[1], Fr(1, 10**12))
        st["boundaries"].append({
            "type": "zone", "l": str(l), "r": str(r),
            "wA": pl(w), "dA": pl(d), "wB": pl(w2), "dB": pl(d2),
            "bpoly": binfo, "zpoly": pl(z[3])})
        st["pieces"].append({"a": str(cur), "b": str(l),
                             "w": pl(w), "d": pl(d),
                             "fail": pkey(w) == pkey(d),
                             "Bt": str(Bt), "BIG": str(BIG)})
        log("  boundary ZONE ( %s , %s ) ; piece %d = ( %s , %s ) fail=%s" %
            (float(l), float(r), len(st["pieces"]) - 1, cur, float(l),
             pkey(w) == pkey(d)))
        st["cursor"] = str(r)
        st["claim"] = [pl(w2), pl(d2)]
        save_state(st)
    log("walk finished: pieces=%d boundaries=%d rats=%d elapsed=%.1fs" %
        (len(st["pieces"]), len(st["boundaries"]), len(st["rats"]),
         time.time() - t0))
    save_state(st)

if __name__ == "__main__":
    sys.exit(main() or 0)
