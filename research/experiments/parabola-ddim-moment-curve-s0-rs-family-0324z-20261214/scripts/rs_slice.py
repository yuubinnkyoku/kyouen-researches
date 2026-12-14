#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RS census-slice accounting (companion verifier to rs_family.py).

Independent re-derivation (fresh code, no import from rs_family.py)
of the census-side claims of the RS(g,w,f) family kit:

  S1  Complete (g,w,f,e) scan over the census window m in [3,22] with
      the cap-20 filter (closed-form inc <= 20m): exactly 50 predicted
      states on 11 chains -- the published census group-A eight plus
      (5,0,1), (1,3,1), (1,4,1).  For the eight, the per-chain ms
      lists equal the published census ms lists (nov-canon.json).
  S2  Membership of the 50 predicted states in the 446 published
      census chains (member states reconstructed from endpoint_forms):
      48 visible, 2 invisible.  The two invisible states are exactly
      the two window members of RS(1,3,1) (@13, @15): that chain lies
      in NO published census chain (parallel to the 6 census-invisible
      V states of K2303).
  S3  The 25 no-V 4-block chains (nov-chains.json): 14 contain RS
      states.  Classification: 8 constant-(g,w,f) chains (group A
      proper), 4 all-RS chains that are STRAIGHT LINES of the RS
      parameter lattice (single direction vector in (g,w,f,e) across
      the chain: idx 10 g-walk, idx 13 (g,e) anti-diagonal, idx 16/23
      w-walks -- the RS analogue of the V-lattice diagonals of
      K2303), and 2 crossing chains with exactly one RS state each
      (idx 11, idx 12).  The remaining 11 contain no RS state.

Epistemic status: computed (finite complete enumeration on the
window [3,22], machine-verified).  The universal claims (reachability,
r = inc) are proved by rs_family.py, not here.  11x11 empty board:
UNKNOWN, untouched.  check.py/build.py: not run (no repo checkout;
fast-lane convention, disclosed).
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, ".")

LOG = []


def log(msg):
    print(msg)
    LOG.append(msg)


# ----------------------------------------------------------------------
# RS state form (relative coords, mirrors the rs_family.py docstring):
#   B1 = {-(g+1)}            (w = 0)
#   B1 = [-(g+1), -g+w-1]    (w >= 1)
#   B2 = [w, w+e+f-1], B3 = [w+e+f+2, 4m-f], B4 = [4m-f+2, 4m+1]
#   e = (m - 2 - g - w(g+2) - f)/2,  e >= e_min = max(1-f, -1)
# inc closed form (Part X of rs_family.py):
#   inc = m^2/2 + (1+7f+g+gw)m + C,
#   C(w=0)  = 3f + g - 3f^2/2 + fg + g^2/2
#   C(w>=1) = C(w=0) + fgw - gw^2 - g^2w^2/2
# ----------------------------------------------------------------------

def inc_closed(g, w, f, m):
    C0 = 3 * f + g - Fraction(3 * f * f, 2) + f * g + Fraction(g * g, 2)
    C = C0 + f * g * w - g * w * w - Fraction(g * g * w * w, 2) if w >= 1 else C0
    return Fraction(m * m, 2) + (1 + 7 * f + g + g * w) * m + C


def rs_state(g, w, f, e, m):
    if w == 0:
        b1 = (-(g + 1), -(g + 1))
    else:
        b1 = (-(g + 1), -g + w - 1)
    b2 = (w, w + e + f - 1)
    b3 = (w + e + f + 2, 4 * m - f)
    b4 = (4 * m - f + 2, 4 * m + 1)
    if b2[1] < b2[0] or b3[1] < b3[0]:
        return None
    return (b1, b2, b3, b4)


def solve_rs(st, m):
    """Unique structural solve of a 4-block state against the RS form."""
    if len(st) != 4:
        return None
    (b1lo, b1hi), (b2lo, b2hi), (b3lo, b3hi), (b4lo, b4hi) = st
    if b4hi != 4 * m + 1:
        return None
    f = 4 * m + 2 - b4lo
    if f < 1:
        return None
    if b3hi != 4 * m - f:
        return None
    w = b2lo
    if w < 0:
        return None
    e = (b2hi - b2lo + 1) - f
    if e < max(1 - f, -1):
        return None
    if w == 0:
        if b1lo != b1hi:
            return None
        g = -b1lo - 1
    else:
        if b1hi - b1lo != w:
            return None
        g = -b1hi + w - 1
        if b1lo != -(g + 1):
            return None
    if g < 1:
        return None
    num = m - 2 - g - w * (g + 2) - f
    if num % 2 != 0:
        return None
    if num // 2 != e:
        return None
    if w == 0 and e == -1 and f < 2:
        return None
    if b3lo != w + e + f + 2:
        return None
    return (g, w, f, e)


def rs_states_at(m):
    """All RS states at m (complete: e >= e_min bounds g, w, f)."""
    out = []
    for g in range(1, m):
        for w in range(0, m):
            for f in range(1, m + 2):
                num = m - 2 - g - w * (g + 2) - f
                if num % 2:
                    continue
                e = num // 2
                if e < max(1 - f, -1):
                    continue
                if w == 0 and e == -1 and f < 2:
                    continue
                st = rs_state(g, w, f, e, m)
                if st is not None:
                    out.append(((g, w, f, e), st))
    return out


# ----------------------------------------------------------------------
# S1: complete cap-20 scan of the census window.
# ----------------------------------------------------------------------

def part_s1():
    log("[S1] complete (g,w,f,e) scan, window [3,22], cap-20 filter")
    pred = []            # (m, params, state, inc)
    for m in range(3, 23):
        for (g, w, f, e), st in rs_states_at(m):
            inc = inc_closed(g, w, f, m)
            if inc <= 20 * m:
                pred.append((m, (g, w, f, e), st, inc))
    log(f"S1: predicted cap-20 RS states in [3,22]: {len(pred)}")
    assert len(pred) == 50, len(pred)

    chains = {}
    for m, (g, w, f, e), st, inc in pred:
        chains.setdefault((g, w, f), []).append(m)
    log(f"S1: visible RS chains: {len(chains)} -> {sorted(chains)}")
    assert len(chains) == 11
    expected = {(1, 0, 1), (1, 0, 2), (1, 1, 1), (1, 2, 1), (1, 3, 1),
                (1, 4, 1), (2, 0, 1), (2, 1, 1), (3, 0, 1), (4, 0, 1),
                (5, 0, 1)}
    assert set(chains) == expected, set(chains) ^ expected

    canon = json.load(open("nov-canon.json"))["A"]
    census_ms = {(c["members"][0]["state"],): None for c in []}  # placeholder
    by_state = {}
    for c in canon:
        for mem in c["members"]:
            by_state[tuple(tuple(b) for b in mem["state"])] = c["ms"]
    n_match = 0
    for (g, w, f), ms in sorted(chains.items()):
        # census eight = chains whose ms list appears in nov-canon A
        st0 = rs_state(g, w, f, (ms[0] - 2 - g - w * (g + 2) - f) // 2, ms[0])
        if st0 in by_state:
            assert by_state[st0] == ms, ((g, w, f), ms, by_state[st0])
            n_match += 1
            log(f"S1: chain {(g,w,f)} ms {ms} == census group-A ms")
    assert n_match == 8, n_match
    log("S1: all 8 census group-A chains rediscovered with identical ms lists")
    return pred


# ----------------------------------------------------------------------
# S2: membership of the predicted states in the 446 published chains.
# ----------------------------------------------------------------------

def part_s2(pred):
    log("[S2] membership of the 50 predicted states in the 446 published chains")
    dch = json.load(open("oneoff-structure.json"))["chains"]
    assert len(dch) == 446, len(dch)
    member = {}
    for ci, c in enumerate(dch):
        ep = [(Fraction(x[0]), Fraction(x[1])) for x in c["endpoint_forms"]]
        for m in c["ms"]:
            st = tuple(tuple(int(e[0] * m + e[1]) for e in
                             ep[2 * b:2 * b + 2]) for b in range(c["blocks"]))
            member.setdefault((m, st), []).append(ci)
    invis = []
    for m, (g, w, f, e), st, inc in pred:
        if (m, st) not in member:
            invis.append((m, (g, w, f, e)))
    log(f"S2: visible in published chains: {50 - len(invis)}; "
        f"invisible (in NO published chain): {len(invis)} -> {invis}")
    assert invis == [(13, (1, 3, 1, 0)), (15, (1, 3, 1, 1))], invis
    log("S2: the only census-invisible RS states are the two window "
        "members of RS(1,3,1); the chain lies in no published census chain")
    # shared states: RS states lying in more than one published chain
    shared = 0
    for m, (g, w, f, e), st, inc in pred:
        k = (m, st)
        if k in member and len(member[k]) > 1:
            shared += 1
            log(f"S2: RS{(g,w,f,e)}@{m} lies in {len(member[k])} published "
                f"chains (schema grouping, not a partition)")
    log(f"S2: {shared} predicted RS states lie in more than one published chain")
    return member


# ----------------------------------------------------------------------
# S3: RS content of the 25 no-V 4-block chains.
# ----------------------------------------------------------------------

def part_s3():
    log("[S3] RS content of the 25 no-V 4-block chains")
    nov = json.load(open("nov-chains.json"))
    assert len(nov) == 25, len(nov)
    const_chains = []
    diag_chains = []
    cross_chains = []
    empty_chains = []
    for ch in nov:
        hits = []
        for ms, st in ch["states"].items():
            r = solve_rs([tuple(b) for b in st], int(ms))
            if r is not None:
                hits.append((int(ms), r))
        if not hits:
            empty_chains.append(ch["idx"])
            continue
        params = [p for _, p in hits]
        if len(set(p[:3] for p in params)) == 1 and len(hits) == len(ch["states"]):
            const_chains.append((ch["idx"], params[0][:3], len(hits)))
        elif len(hits) == len(ch["states"]):
            # all-RS varying parameters: straight line of the RS lattice?
            vecs = set()
            for i in range(1, len(hits)):
                (m0, p0), (m1, p1) = hits[i - 1], hits[i]
                dm = m1 - m0
                vec = tuple((p1[j] - p0[j]) for j in range(4)) + (dm,)
                vecs.add(vec)
            assert len(vecs) == 1, (ch["idx"], hits, vecs)
            diag_chains.append((ch["idx"], len(hits), sorted(vecs)[0]))
        else:
            cross_chains.append((ch["idx"], len(hits), len(ch["states"])))
    log(f"S3: constant-(g,w,f) chains (group A proper): {len(const_chains)}")
    for idx, p, n in sorted(const_chains):
        log(f"S3: idx {idx}: all {n} members RS{(p)} (constant)")
    assert len(const_chains) == 8
    got_gwf = sorted(p for _, p, _ in const_chains)
    assert got_gwf == [(1, 0, 1), (1, 0, 2), (1, 1, 1), (1, 2, 1),
                       (2, 0, 1), (2, 1, 1), (3, 0, 1), (4, 0, 1)], got_gwf
    log(f"S3: all-RS diagonal chains (single direction vector): {len(diag_chains)}")
    for idx, n, vec in sorted(diag_chains):
        log(f"S3: idx {idx}: {n} members, direction (dg,dw,df,de;dm)={vec}")
    assert len(diag_chains) == 4
    assert sorted(i for i, _, _ in diag_chains) == [10, 13, 16, 23]
    log(f"S3: crossing chains (exactly one RS member): {len(cross_chains)}")
    for idx, nh, nmem in sorted(cross_chains):
        log(f"S3: idx {idx}: {nh} RS state of {nmem} members")
    assert len(cross_chains) == 2
    assert sorted(i for i, _, _ in cross_chains) == [11, 12]
    log(f"S3: chains with no RS state: {len(empty_chains)} -> {sorted(empty_chains)}")
    assert len(empty_chains) == 11
    assert len(const_chains) + len(diag_chains) + len(cross_chains) == 14
    log("S3: 14 of the 25 no-V chains contain RS states "
        "(8 constant + 4 diagonals + 2 crossing)")


def main():
    pred = part_s1()
    part_s2(pred)
    part_s3()
    with open("rs-slice-log.json", "w") as fh:
        json.dump({"checks": len(LOG), "log": LOG}, fh, indent=1,
                  sort_keys=True)
        fh.write("\n")
    print(f"RS_SLICE_OK  checks={len(LOG)}")


if __name__ == "__main__":
    main()
