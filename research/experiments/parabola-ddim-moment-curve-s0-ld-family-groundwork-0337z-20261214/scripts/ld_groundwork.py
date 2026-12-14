#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LD(a,c,s,t) left-drift family groundwork (group B; companion to rs_family.py).

Group B of the 25 no-V 4-block census chains (nov-canon.json "B": 6
chains, 20 members, 18 unique states) is unified into a single
4-parameter family, with constructive reachability, an exact inc
identity, and a window biconditional:

  LD(a,c,s,t)(m) = {-(a+1)} u [-c,-c+s] u [s,s+t] u [4+s+t,4m]
    domain  a > c >= 2, s in {0,1}, t >= 0
    relation (reachability budget, close vanishes exactly)
        s=0:  m = a +   c + 7 + 3t
        s=1:  m = a + 2c + 9 + 3t
    grammar (constructive; every step a legal unit exchange)
        (0,0), (0,1)^a, (1,1), (1,2)^c, (2,2), (2,3),
        [s=1: (2,3)^(c-1), (2,2), (2,3)], [(3,3),(3,4)]^t
    inc identity (exact, norm = sum of squared ordinates on the
    parabola; step inc = 2(y-x)+2 = Delta norm):
        inc = sum(LD) - sum(W(m)),  sum(W(m)) = sum_{k=0}^{4m} k^2 - m^2
    inc closed form on the relation subvariety (derived from the
    identity by Faulhaber sums, verified Fraction-exact):
        s=0:  inc = m^2 + (a+1)^2 + c^2 - 3t^2 - 12t - 14
        s=1:  inc = m^2 + (a+1)^2 + c^2 + (c-1)^2 - 3t^2 - 18t - 29

Sections
  S1  complete (a,c,s,t) scan over the census window m in [3,22] with
      the cap-20 filter: 29 predicted states; bidirectional equality
      with the BFS-reachable LD-shape states (structural solve of
      every reachable 4-block state).
  S2  census B cross-check: 6 chains / 20 members / 18 unique (chains
      3&4 share the m=18 state, chains 1&4 the m=20 state -- census
      chains are lattice lines that intersect); every member
      parameterized, state byte-exact, inc == closed form, census
      canon == grammar template byte-exact; census inc_form cross-
      check (the closed form on a line is a quadratic in m: the two
      fitted published forms match exactly, the four unfitted
      census chains are computed).
  S3  constructive reachability: grammar replay of all 29 predicted
      states; final state byte-exact; path inc == identity == closed
      form == BFS inc (path independence = the norm identity).
  S4  inc identity vs closed form, Fraction-exact, on all 29 states
      and on an extended off-window relation grid (m up to 60, no
      cap): the closed form is an algebraic consequence of the
      identity + relation, independent of reachability.
  S5  lattice structure: type I walk (a,t)->(a-1,t+1) and type II
      walk (c,t)->(c-1,t+1); I sends m -> m+2 always, II sends
      m -> m+2 (s=0) / m+1 (s=1); connected components of the 29
      window states; census chains identified as lattice lines
      (0,1,2,3,5 type I; 4 type II) that INTERSECT (chains 3&4
      share the m=18 state, chains 1&4 the m=20 state); membership
      of the 29 states in the 25 published no-V chains
      (nov-chains.json): visible vs census-invisible.
  S6  concrete-box grammar replay (no cap, no BFS): every domain
      point with a<=40, c<=25, t<=15, m<=250 plus 6 far spots
      (a up to 99): all steps legal, final state byte-exact,
      path inc == closed form == identity.

Epistemic status: S1 is a finite complete enumeration on the window
[3,22] (cap 20m), machine-verified.  S3/S6 reachability is
constructive: the grammar is a proof TEMPLATE verified on the 29
window states and the S6 concrete box (finite), not yet symbolically
on the full parameter domain -- the rs_family.py-style symbolic box
proof is the declared next step.  The inc identity/closed form (S4)
is exact algebra (identity = norm definition; closed form = the
relation substituted, machine-checked on 1710 grid points + the S6
box).  NOT proved here: the necessity of the relation (that every
reachable LD-shape state satisfies it) beyond the window, and the
exhaustiveness of the LD form among all reachable 4-block states
beyond the window -- the group-B analogue of the rs_family.py Part E
biconditional is the next target.  11x11 empty board: UNKNOWN,
untouched.  check.py/build.py: not run (no repo checkout; fast-lane
convention, disclosed).
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, ".")

from q20_extract import bfs, W_blocks, sym_apply  # noqa: E402

LOG = []
CHECKS = [0]


def log(msg):
    print(msg)
    LOG.append(msg)


def check(cond, msg):
    CHECKS[0] += 1
    if not cond:
        raise AssertionError(msg)


# ----------------------------------------------------------------------
# LD family: form, relation, grammar, inc.
# ----------------------------------------------------------------------

def ld_m(a, c, s, t):
    return a + (1 + s) * c + 7 + 2 * s + 3 * t


def ld_state(a, c, s, t, m):
    """4-block LD state (sorted relative-coordinate blocks)."""
    return ((-(a + 1), -(a + 1)), (-c, -c + s), (s, s + t),
            (4 + s + t, 4 * m))


def ld_valid(a, c, s, t):
    return a > c >= 2 and s in (0, 1) and t >= 0


def grammar(a, c, s, t):
    g = [(0, 0)] + [(0, 1)] * a + [(1, 1)] + [(1, 2)] * c + [(2, 2), (2, 3)]
    if s == 1:
        g += [(2, 3)] * (c - 1) + [(2, 2), (2, 3)]
    g += [(3, 3), (3, 4)] * t
    return g


def sum_sq(lo, hi):
    return sum(Fraction(k * k) for k in range(lo, hi + 1))


def ld_inc_identity(a, c, s, t, m):
    """inc = sum(LD) - sum(W(m)); exact for any LD-shape state."""
    W = sum_sq(0, 4 * m) - m * m
    LD = (Fraction((a + 1) ** 2) + sum_sq(-c, -c + s) + sum_sq(s, s + t)
          + sum_sq(4 + s + t, 4 * m))
    return LD - W


def ld_inc_closed(a, c, s, t, m):
    """Faulhaber-simplified closed form (requires the relation)."""
    if s == 0:
        return (Fraction(m * m) + (a + 1) ** 2 + c * c - 3 * t * t
                - 12 * t - 14)
    return (Fraction(m * m) + (a + 1) ** 2 + c * c + (c - 1) ** 2
            - 3 * t * t - 18 * t - 29)


def solve_ld(st, m):
    """Structural solve of a sorted 4-block state against the LD form.

    Returns (a, c, s, t) or None.  Canonical reading: B1 is the
    deepest singleton, so a > c holds automatically for sorted blocks.
    """
    if len(st) != 4:
        return None
    (b1lo, b1hi), (b2lo, b2hi), (b3lo, b3hi), (b4lo, b4hi) = st
    if b1lo != b1hi or b1lo >= 0:
        return None
    s = b2hi - b2lo
    if s not in (0, 1):
        return None
    c = -b2lo
    if c < 2:
        return None
    if b3lo != s or b3lo < s or b3hi < b3lo:
        return None
    t = b3hi - b3lo
    if b4hi != 4 * m or b4lo != 4 + s + t:
        return None
    a = -b1lo - 1
    if not ld_valid(a, c, s, t):
        return None
    if ld_m(a, c, s, t) != m:
        return None
    return (a, c, s, t)


def replay(m, g):
    """Apply grammar g from W(m); return (state, path inc)."""
    st = W_blocks(m)
    tot = Fraction(0)
    for (i, j) in g:
        inc = 2 * (st[j][1] - st[i][0]) + 2
        st2 = sym_apply(st, i, j)
        if st2 is None:
            return None, None
        tot += inc
        st = st2
    return st, tot


# ----------------------------------------------------------------------
# S1: complete window scan + bidirectional BFS cross-check.
# ----------------------------------------------------------------------

def part_s1():
    log("[S1] complete (a,c,s,t) scan, window [3,22], cap-20 filter")
    pred = {}                     # (m, state) -> (params, inc)
    for m in range(3, 23):
        for a in range(1, m):
            for c in range(2, a):          # c < a  (domain a > c)
                for s in (0, 1):
                    t = 0
                    while True:
                        mm = ld_m(a, c, s, t)
                        if mm > 22:
                            break
                        if mm == m:
                            inc = ld_inc_closed(a, c, s, t, m)
                            if inc <= 20 * m:
                                st = ld_state(a, c, s, t, m)
                                assert (m, st) not in pred
                                pred[(m, st)] = ((a, c, s, t), inc)
                        t += 1
    log(f"S1: predicted cap-20 LD states in [3,22]: {len(pred)}")
    check(len(pred) == 29, f"S1 predicted {len(pred)} != 29")

    reach = {}                   # (m, state) -> bfs inc
    n_states = n4 = 0
    for m in range(3, 23):
        seen, _parent = bfs(m, 20 * m)
        n_states += len(seen)
        for st in seen:
            if len(st) == 4:
                n4 += 1
                reach[(m, st)] = Fraction(seen[st])
    log(f"S1: BFS reachable states in window: {n_states}; 4-block: {n4}")

    # every reachable LD-shape state is predicted
    solved = {}
    for (m, st), inc in reach.items():
        p = solve_ld(st, m)
        if p is not None:
            solved[(m, st)] = p
    log(f"S1: BFS-reachable LD-shape (structural solve + relation): "
        f"{len(solved)}")
    check(set(solved) == set(pred),
          "S1 bidirectional equality failed: "
          f"reach-only={sorted(set(solved)-set(pred))[:3]} "
          f"pred-only={sorted(set(pred)-set(solved))[:3]}")
    # ... and every predicted state is reachable with matching inc
    for (m, st), (p, inc) in pred.items():
        check(reach[(m, st)] == inc,
              f"S1 inc mismatch at m={m} {p}")
    log("S1: bidirectional equality holds; BFS inc == closed form on all 29")
    # non-LD reachable 4-block states, for the record
    n_nonld = sum(1 for (m, st) in reach if (m, st) not in solved)
    log(f"S1: reachable 4-block states NOT of LD form+relation: {n_nonld}")
    return pred, reach


# ----------------------------------------------------------------------
# S2: census B cross-check.
# ----------------------------------------------------------------------

def part_s2(pred):
    log("[S2] census B cross-check (nov-canon.json B: 6 chains)")
    canon = json.load(open("nov-canon.json"))["B"]
    check(len(canon) == 6, "S2 census B != 6 chains")
    n_mem = sum(len(c["members"]) for c in canon)
    check(n_mem == 20, f"S2 census B members {n_mem} != 20")
    uniq = {}
    for ci, ch in enumerate(canon):
        for mem in ch["members"]:
            st = tuple(tuple(b) for b in mem["state"])
            uniq.setdefault((mem["m"], st), []).append(ci)
    check(len(uniq) == 18, f"S2 census B unique states {len(uniq)} != 18")
    shared = {k: v for k, v in uniq.items() if len(v) > 1}
    check(len(shared) == 2, f"S2 shared states {len(shared)} != 2")
    log(f"S2: 6 chains / 20 members / 18 unique; shared: "
        f"{[(k[0], v) for k, v in sorted(shared.items())]}")

    for ci, ch in enumerate(canon):
        for mem in ch["members"]:
            m = mem["m"]
            st = tuple(tuple(b) for b in mem["state"])
            p = solve_ld(st, m)
            check(p is not None, f"S2 census member not LD: m={m} {st}")
            a, c, s, t = p
            check(ld_state(a, c, s, t, m) == st,
                  f"S2 byte-exact state fail m={m} {p}")
            inc = ld_inc_closed(a, c, s, t, m)
            check(inc == mem["inc"], f"S2 census inc fail m={m} {p}")
            check((m, st) in pred, f"S2 census state not predicted m={m}")
            gc = grammar(a, c, s, t)
            cc = [tuple(x) for x in mem["canon"]]
            check(gc == cc, f"S2 canon != grammar m={m} {p}:\n {cc}\n {gc}")
    log("S2: all 20 census members parameterized; state byte-exact; "
        "inc == closed form; census canon == grammar template byte-exact")
    # census chains as lattice lines
    for ci, ch in enumerate(canon):
        ps = []
        for mem in ch["members"]:
            st = tuple(tuple(b) for b in mem["state"])
            ps.append(solve_ld(st, mem["m"]))
        a0, c0, s0, t0 = ps[0]
        if all(x[0] + x[3] == a0 + t0 and x[1] == c0 and x[2] == s0
               for x in ps):
            kind = f"type I line (A={a0+t0}, c={c0}, s={s0})"
        elif all(x[0] == a0 and x[2] == s0 for x in ps):
            kind = f"type II line (a={a0}, s={s0})"
        else:
            kind = "NOT A LINE"
        check(kind != "NOT A LINE", f"S2 census chain {ci} not a line: {ps}")
        log(f"S2: census chain {ci} ms={ch['ms']} = {kind}")
    # census inc_form cross-check: the closed form restricted to a
    # census line is a quadratic in m; compare with nov-chains.json
    chains = json.load(open("nov-chains.json"))
    by_members = {}
    for ch2 in chains:
        mems = frozenset((int(m), tuple(tuple(b) for b in st))
                         for m, st in ch2["states"].items())
        by_members[mems] = ch2

    def fit_quad(pts):
        """Exact quadratic through >= 3 points; assert consistency."""
        (m1, y1), (m2, y2), (m3, y3) = pts[0], pts[1], pts[2]
        A = ((y1 - y2) / (m1 - m2) - (y2 - y3) / (m2 - m3)) \
            / (m1 - m3)
        B = (y1 - y2) / (m1 - m2) - A * (m1 + m2)
        C = y1 - A * m1 * m1 - B * m1
        for (mi, yi) in pts[3:]:
            check(A * mi * mi + B * mi + C == yi,
                  f"S2 line fit inconsistent at m={mi}")
        return [C, B, A]

    for ci, ch in enumerate(canon):
        pts = []
        for mem in ch["members"]:
            st = tuple(tuple(b) for b in mem["state"])
            a, c, s, t = solve_ld(st, mem["m"])
            pts.append((mem["m"], ld_inc_closed(a, c, s, t, mem["m"])))
        mems = frozenset((mem["m"],
                          tuple(tuple(b) for b in mem["state"]))
                         for mem in ch["members"])
        ch2 = by_members.get(mems)
        check(ch2 is not None, f"S2 census chain {ci} not in nov-chains")
        form = fit_quad(pts)
        if ch2["inc_form"] is not None:
            pub = [Fraction(x) for x in ch2["inc_form"]]
            check(pub == form, f"S2 inc_form mismatch chain {ci}: "
                               f"{pub} vs {form}")
            log(f"S2: census chain {ci} == nov-chains idx {ch2['idx']}: "
                f"inc_form {form} matches the closed-form line fit")
        else:
            log(f"S2: census chain {ci} == nov-chains idx {ch2['idx']}: "
                f"published unfitted; closed-form line fit = {form}")
    return uniq


# ----------------------------------------------------------------------
# S3: constructive reachability (grammar replay of all 29).
# ----------------------------------------------------------------------

def part_s3(pred, reach):
    log("[S3] grammar replay of all 29 predicted states")
    for (m, st), ((a, c, s, t), inc) in sorted(pred.items()):
        fin, tot = replay(m, grammar(a, c, s, t))
        check(fin == st, f"S3 replay final state fail m={m} {(a,c,s,t)}")
        check(tot == inc, f"S3 replay path inc fail m={m} {(a,c,s,t)}")
        check(reach[(m, st)] == tot,
              f"S3 BFS inc != path inc m={m} {(a,c,s,t)}")
    log("S3: 29/29 final states byte-exact; path inc == closed form "
        "== BFS inc (path independence = norm identity)")


# ----------------------------------------------------------------------
# S4: inc identity vs closed form, exact arithmetic.
# ----------------------------------------------------------------------

def part_s4(pred):
    log("[S4] inc identity (sum(LD)-sum(W)) vs closed form, Fraction-exact")
    log("S4: s=0: inc = m^2 + (a+1)^2 + c^2 - 3t^2 - 12t - 14")
    log("S4: s=1: inc = m^2 + (a+1)^2 + c^2 + (c-1)^2 - 3t^2 - 18t - 29")
    for (m, st), ((a, c, s, t), inc) in sorted(pred.items()):
        ident = ld_inc_identity(a, c, s, t, m)
        check(ident == inc, f"S4 identity != closed m={m} {(a,c,s,t)}")
    log("S4: identity == closed form on all 29 window states")
    # extended off-window relation grid (reachability NOT used/claimed)
    n = 0
    for a in range(3, 16):
        for c in range(2, a):
            for s in (0, 1):
                for t in range(0, 10):
                    m = ld_m(a, c, s, t)
                    if m > 60:
                        continue
                    check(ld_inc_identity(a, c, s, t, m)
                          == ld_inc_closed(a, c, s, t, m),
                          f"S4 grid mismatch {(a,c,s,t)}")
                    n += 1
    log(f"S4: identity == closed form on extended relation grid: {n} points"
        " (a<16, t<10, m<=60; algebra, no reachability claim)")


# ----------------------------------------------------------------------
# S5: lattice walks, components, published-chain visibility.
# ----------------------------------------------------------------------

def part_s5(pred, uniq):
    log("[S5] lattice structure of the 29 window states")
    states = {k: v[0] for k, v in pred.items()}       # (m, st) -> params

    def key(p, m):
        return (m, ld_state(*p, m))

    walks = {"I": lambda a, c, s, t: (a - 1, c, s, t + 1),
             "II": lambda a, c, s, t: (a, c - 1, s, t + 1)}
    for name, f in walks.items():
        ok = 0
        for (m, _st), p in states.items():
            q = f(*p)
            if ld_valid(*q):
                # I: m -> m+2 always; II: m -> m+2 (s=0), m+1 (s=1)
                dm = 2 if (name == "I" or p[2] == 0) else 1
                check(ld_m(*q) == m + dm, f"S5 {name} m-jump fail {p}")
                ok += 1
        log(f"S5: {name} walk valid for {ok}/29 states "
            f"(m -> m+{'2' if name == 'I' else '2/1'})")

    # connected components over the window states
    adj = {k: set() for k in states}
    for k, p in states.items():
        for name, f in walks.items():
            q = f(*p)
            if ld_valid(*q):
                dm = 2 if (name == "I" or p[2] == 0) else 1
                k2 = key(q, k[0] + dm)
                if k2 in states:
                    adj[k].add(k2)
                    adj[k2].add(k)
    comps = []
    seen = set()
    for k in sorted(states):
        if k in seen:
            continue
        stack, comp = [k], []
        seen.add(k)
        while stack:
            u = stack.pop()
            comp.append(u)
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        comps.append(sorted(comp))
    comps.sort()
    log(f"S5: connected components (I/II walks): {len(comps)} "
        f"sizes {sorted(len(c) for c in comps)}")
    for i, comp in enumerate(comps):
        ms = [k[0] for k in comp]
        log(f"S5: comp {i}: ms={sorted(set(ms))} "
            f"params={sorted(states[k] for k in comp)}")
    # census chains live inside components; the two shared census
    # states prove the lines cross
    for (m, st), cis in sorted(uniq.items()):
        if len(cis) > 1:
            p = solve_ld(st, m)
            log(f"S5: census intersection m={m} params={p} shared by "
                f"chains {cis} (lattice lines cross)")

    # membership of the 29 states in the 25 published no-V chains
    chains = json.load(open("nov-chains.json"))
    check(len(chains) == 25, "S5 nov-chains != 25")
    member = {}
    for ch in chains:
        for m, st in ch["states"].items():
            stt = tuple(tuple(b) for b in st)
            member.setdefault((int(m), stt), []).append(ch["idx"])
    vis, invis = [], []
    census_keys = set(uniq)
    for k in sorted(states):
        if k in member:
            vis.append((k, states[k], member[k]))
        else:
            invis.append((k, states[k]))
    log(f"S5: visible in published no-V chains: {len(vis)}; "
        f"invisible: {len(invis)}")
    n_newvis = sum(1 for k, p, _ in vis if k not in census_keys)
    n_newinv = sum(1 for k in invis if k not in census_keys)
    log(f"S5: of the 11 non-census window states: {n_newvis} visible, "
        f"{n_newinv} invisible")
    for k, p, cis in vis:
        if k not in census_keys:
            log(f"S5: new state m={k[0]} {p} visible in chain idx {cis}")
    for k, p in invis:
        log(f"S5: census-invisible LD state: m={k[0]} {p}")
    # how many of the 25 published chains contain at least one LD state
    withld = sorted({ci for _k, _p, cis in vis for ci in cis})
    log(f"S5: published no-V chains containing LD states: {len(withld)}"
        f" -> {withld}")
    return comps


# ----------------------------------------------------------------------
# S6: concrete-box replay (no cap, no BFS; pure grammar + sym_apply).
# ----------------------------------------------------------------------

def part_s6():
    log("[S6] concrete-box grammar replay (finite, no reachability BFS)")
    n = 0
    for a in range(3, 41):
        for c in range(2, min(a, 26)):
            for s in (0, 1):
                for t in range(0, 16):
                    m = ld_m(a, c, s, t)
                    if m > 250:
                        continue
                    fin, tot = replay(m, grammar(a, c, s, t))
                    check(fin == ld_state(a, c, s, t, m),
                          f"S6 box replay fail {(a,c,s,t)}")
                    check(tot == ld_inc_closed(a, c, s, t, m),
                          f"S6 box inc fail {(a,c,s,t)}")
                    check(tot == ld_inc_identity(a, c, s, t, m),
                          f"S6 box identity fail {(a,c,s,t)}")
                    n += 1
    log(f"S6: box replay a<=40, c<=25, t<=15, m<=250: {n} states, "
        "all legal, final byte-exact, path inc == closed == identity")
    spots = [(60, 30, 0, 40), (80, 41, 1, 33), (50, 49, 0, 60),
             (99, 50, 1, 50), (40, 39, 0, 90), (70, 69, 1, 12)]
    for (a, c, s, t) in spots:
        m = ld_m(a, c, s, t)
        fin, tot = replay(m, grammar(a, c, s, t))
        check(fin == ld_state(a, c, s, t, m), f"S6 spot fail {(a,c,s,t)}")
        check(tot == ld_inc_closed(a, c, s, t, m), f"S6 spot inc {(a,c,s,t)}")
        log(f"S6: far spot {(a, c, s, t)} m={m} OK")
    log("S6: 6 far spots OK (a up to 99, m up to "
        f"{max(ld_m(*p) for p in spots)})")


def main():
    log("LD_GROUNDWORK preamble: group B unification, window [3,22], "
        "cap-20, q20_extract.bfs byte-exact (published)")
    pred, reach = part_s1()
    uniq = part_s2(pred)
    part_s3(pred, reach)
    part_s4(pred)
    part_s5(pred, uniq)
    part_s6()
    log(f"LD_GROUNDWORK_OK checks={CHECKS[0]}")
    out = {"checks": CHECKS[0], "log": LOG}
    with open("ld-groundwork-log.json", "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
