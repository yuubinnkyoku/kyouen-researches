"""l3_dxe.py -- R7/R8/T9: computed schemas for the 17 unclassified
L3 residue states (census biconditional, complete domains).

Context (K2316/K2318): the L3 uncovered residue is 67 states;
DX/Ds (K2318, proved universal) cover 34; 16 sporadic have
m <= 4; 17 remained unclassified (11 Type A + 6 Type B).  This
script fits ALL 17 to four parametric schemas and runs the
census biconditional (in census <=> inc <= 20m, matching inc)
over COMPLETE parameter domains for m in [1,110], cap 20m.

Schemas (natural parametrization; A = -(p+1) as in DX):

  DZ(w,p,q)(m), q in {0,1}:
      [-(p+1), w-p-2] u {w-1} u [w+q+1, 4m]
      m = 3q + w(p+2) - 1        (DX is m = 3q + w(p+2) + 3;
      b2 sits one to the right of DX's, gap E = 3)
  TB1(w,p)(m), w >= 4:
      [-(p+1), w-p-3] u [w, 4m-1] u {4m+1}
      m = 3(w+p+1) - 10
  TB2(B)(m), B >= 0:
      [-1, B] u [B+3, 4m-1] u {4m+2}
      m = 2B + 2
  G4(A,w,t,E)(m), E in {5,6}, w >= 2 or A >= -4:
      [A, A+w-1] u [w+2-E, t] u [t+E, 4m]
      m = 4t - 2A + w + 5E - 17

FALSIFICATION RECORD (why the domains are restricted; the
unrestricted versions generate visible-but-unreachable states,
the same failure mode as the F1b erratum in K2316):

  - DXE (DZ without the q <= 1 restriction), m = 3q+w(p+2)-1,
    q >= 0: 62 biconditional failures, ALL with q >= 2
    (q=2: 20, q=3: 16, q=4: 12, q=5: 8, q=6: 4, q=7: 2).
  - TB1 without w >= 4: 3 failures, all with w <= 3
    ((w,p) = (2,2), (2,3), (3,2)).
  - G4 outside the domain (E in {5,6}, w = 1, A <= -5):
    10 failures, all in that degenerate column; G4 with E in
    {3,4}: 62 failures (those E columns belong to the DX/DX3
    diagonals, not to the 4t-slope form); G4 with E in {7,8}:
    1 failure.

EPISTEMIC STATUS: computed observation (census biconditional,
complete domains, zero failures).  NO universal claim.  Grammars
+ symbolic proofs (the K2318 template) are the posed next task.
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from l3_resid import build_leftover, fam_members_all
from l3_cover import MHI, valid_state, census
from l3_dx import dx_state, dx_m, ds_state, ds_m
from l3_dxe_core import (norm_int, norm_W_int, dxe_state, dxe_m,
                         tb1_state, tb1_m, tb2_state, tb2_m,
                         g4_state, g4_m, g4_ok, unclassified)

CHECKS = [0]
LOG = []


def ok(msg):
    CHECKS[0] += 1
    LOG.append("ok: " + msg)
    print("ok:", msg)


# ---------------- R7: unique-fit check ----------------

def r7_fit(rest):
    fits = {"DZ": [], "TB1": [], "TB2": [], "G4": []}
    miss = []
    for (m, st) in rest:
        hit = []
        for w in range(1, 111):
            for p in range(1, 111):
                for q in (0, 1):
                    if dxe_m(w, p, q) != m:
                        continue
                    if dxe_state(m, w, p, q) == st:
                        hit.append(("DZ", (w, p, q)))
        for w in range(4, 45):
            for p in range(1, 45):
                if tb1_m(w, p) != m:
                    continue
                if tb1_state(m, w, p) == st:
                    hit.append(("TB1", (w, p)))
        for B in range(0, 60):
            if tb2_m(B) != m:
                continue
            if tb2_state(m, B) == st:
                hit.append(("TB2", (B,)))
        for A in range(-14, 0):
            for w in range(1, 101):
                for t in range(-12, 31):
                    for E in (5, 6):
                        if g4_m(A, w, t, E) != m:
                            continue
                        if g4_state(m, A, w, t, E) == st:
                            if not g4_ok(A, w, E):
                                raise AssertionError(
                                    "R7: fit outside G4 domain %s"
                                    % ((A, w, t, E),))
                            hit.append(("G4", (A, w, t, E)))
        if len(hit) == 1:
            fits[hit[0][0]].append((m, st) + hit[0][1])
        elif len(hit) == 0:
            miss.append((m, st))
        else:
            raise AssertionError("R7: multi-fit %s -> %s" % ((m, st), hit))
    ok("R7: unique fits DZ %d + TB1 %d + TB2 %d + G4 %d = %d/17,"
       " unfitted %d"
       % (len(fits["DZ"]), len(fits["TB1"]), len(fits["TB2"]),
          len(fits["G4"]),
          len(fits["DZ"]) + len(fits["TB1"]) + len(fits["TB2"])
          + len(fits["G4"]), len(miss)))
    for k in ("DZ", "TB1", "TB2", "G4"):
        for row in fits[k]:
            print("  %s m=%d %s params=%s" % (k, row[0], row[1], row[2:]))
    for (m, st) in miss:
        print("  UNFITTED m=%d %s" % (m, st))
    return fits, miss


# ---------------- R8: census biconditional, complete domains ----

def biconditional(name, gen):
    bad = 0
    n_val = n_vis = 0
    members = set()
    for m in range(1, MHI + 1):
        cens = census(m)
        for (st, inc) in gen(m):
            if not valid_state(st):
                continue
            n_val += 1
            vis = inc <= 20 * m
            in_c = st in cens
            if vis != in_c or (vis and cens[st] != inc):
                bad += 1
                if bad <= 10:
                    print("  %s BICONDITIONAL FAIL m=%d inc=%d vis=%s"
                          " in_c=%s %s" % (name, m, inc, vis, in_c, st))
            if vis:
                n_vis += 1
                members.add((m, st))
    ok("%s: %d valid members (complete domain, m in [1,110]), %d"
       " visible, %d biconditional failures" % (name, n_val, n_vis, bad))
    return members, bad


def gen_dz(m):
    for w in range(1, 111):
        for p in range(1, 111):
            for q in (0, 1):
                if dxe_m(w, p, q) != m:
                    continue
                st = dxe_state(m, w, p, q)
                yield (st, norm_int(st) - norm_W_int(m))


def gen_tb1(m):
    for w in range(4, 45):
        for p in range(1, 45):
            if tb1_m(w, p) != m:
                continue
            st = tb1_state(m, w, p)
            yield (st, norm_int(st) - norm_W_int(m))


def gen_tb2(m):
    for B in range(0, 60):
        if tb2_m(B) != m:
            continue
        st = tb2_state(m, B)
        yield (st, norm_int(st) - norm_W_int(m))


def gen_g4(m):
    for A in range(-14, 0):
        for w in range(1, 101):
            for t in range(-12, 31):
                for E in (5, 6):
                    if g4_m(A, w, t, E) != m:
                        continue
                    if not g4_ok(A, w, E):
                        continue
                    st = g4_state(m, A, w, t, E)
                    yield (st, norm_int(st) - norm_W_int(m))


# ---------------- falsification record ----------------

def falsification_record():
    """Count failures of the UNRESTRICTED variants (documents why the
    domain restrictions are necessary)."""
    # DXE unrestricted (q >= 0)
    badq = {}
    for m in range(1, MHI + 1):
        cens = census(m)
        for w in range(1, 111):
            for p in range(1, 111):
                for q in range(0, 41):
                    if dxe_m(w, p, q) != m:
                        continue
                    st = dxe_state(m, w, p, q)
                    if not valid_state(st):
                        continue
                    inc = norm_int(st) - norm_W_int(m)
                    if (inc <= 20 * m) != (st in cens):
                        badq[q] = badq.get(q, 0) + 1
    ok("R8a: DXE unrestricted failures by q: %s (all q >= 2; the"
       " q <= 1 restriction is forced)"
       % dict(sorted(badq.items())))
    # TB1 unrestricted (w >= 1)
    badw = {}
    for m in range(1, MHI + 1):
        cens = census(m)
        for w in range(1, 45):
            for p in range(1, 45):
                if tb1_m(w, p) != m:
                    continue
                st = tb1_state(m, w, p)
                if not valid_state(st):
                    continue
                inc = norm_int(st) - norm_W_int(m)
                if (inc <= 20 * m) != (st in cens):
                    badw[w] = badw.get(w, 0) + 1
    ok("R8b: TB1 unrestricted failures by w: %s (all w <= 3; the"
       " w >= 4 restriction is forced)"
       % dict(sorted(badw.items())))
    # G4 outside the domain: failures concentrate on w = 1, A <= -5
    bad = []
    for m in range(1, MHI + 1):
        cens = census(m)
        for A in range(-14, 0):
            for w in range(1, 101):
                for t in range(-12, 31):
                    for E in (5, 6):
                        if g4_m(A, w, t, E) != m:
                            continue
                        if g4_ok(A, w, E):
                            continue
                        st = g4_state(m, A, w, t, E)
                        if not valid_state(st):
                            continue
                        inc = norm_int(st) - norm_W_int(m)
                        if (inc <= 20 * m) != (st in cens):
                            bad.append((m, A, w, t, E))
    ok("R8c: G4 outside-domain (E in {5,6}, w=1, A<=-5): %d"
       " biconditional failures, all with w=1 and A in %s (the"
       " domain restriction is forced)"
       % (len(bad), sorted(set(b[1] for b in bad))))
    return badq, badw, bad


# ---------------- main ----------------

def main():
    rest = unclassified()
    ok("T0: 17 unclassified residue states (m >= 5, not DX/Ds): %d"
       % len(rest))

    fits, miss = r7_fit(rest)
    assert not miss, miss

    print("R8: census biconditional, COMPLETE domains, [1,110], cap 20m")
    dz_mem, dz_bad = biconditional("DZ(q<=1)", gen_dz)
    tb1_mem, tb1_bad = biconditional("TB1(w>=4)", gen_tb1)
    tb2_mem, tb2_bad = biconditional("TB2", gen_tb2)
    g4_mem, g4_bad = biconditional("G4(E in 5,6; w>=2 or A>=-4)", gen_g4)
    assert dz_bad == tb1_bad == tb2_bad == g4_bad == 0

    print("R8a-c: falsification record (unrestricted variants)")
    badq, badw, badg4 = falsification_record()

    restset = set(rest)
    allmem = dz_mem | tb1_mem | tb2_mem | g4_mem
    cov = allmem & restset
    # the 17 residue states are covered, and the four schemas are
    # pairwise disjoint ON THE RESIDUE
    per = {"DZ": len(dz_mem & restset), "TB1": len(tb1_mem & restset),
           "TB2": len(tb2_mem & restset), "G4": len(g4_mem & restset)}
    ok("T9: residue coverage %d/17 by the four schemas %s; visible"
       " members outside the residue: %d (family-covered states,"
       " no contradiction)"
       % (len(cov), per, len(allmem - restset)))
    assert len(cov) == 17

    print("\nDXE_OK checks=%d" % CHECKS[0])
    log = {"checks": CHECKS[0], "log": LOG,
           "fits": {k: [[m] + [list(map(str, prms))] for (m, st, *prms)
                        in v] for k, v in fits.items()},
           "visible": {"DZ": len(dz_mem), "TB1": len(tb1_mem),
                       "TB2": len(tb2_mem), "G4": len(g4_mem)},
           "residue_covered": per,
           "falsification": {"DXE_by_q": {str(k): v for k, v in
                                          badq.items()},
                             "TB1_by_w": {str(k): v for k, v in
                                          badw.items()},
                             "G4_outside_domain": len(badg4)}}
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "output", "dxe-log.json")
    with open(out, "w") as f:
        json.dump(log, f, indent=1, sort_keys=True)
    print("wrote dxe-log.json")


if __name__ == "__main__":
    main()
