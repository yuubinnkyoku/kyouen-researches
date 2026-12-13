#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q24: cap 24m extension of the box census (addendum 8 candidate).

Extends the addendum-6 census (cap 20m, 7 classes, 206 witnesses ==
S20) to cap = 24m. Questions:

  (Q1) coverage: is every reachable inc value at cap 24m the value of
       a c<=24 box witness (of some column class)?
  (Q2) overhang: is every valid box witness STATE reachable at large
       m (exact state-level membership test in the BFS seen-set)?
  (Q3) class completeness at c <= 24 (re-derived, see below): the
       column framework admits NINE classes with valid witnesses:
       the seven cap-20m classes plus
         H+L+L+L+R (c = 2*sum+6(e+g) <= 24 with min sum 9 forces
           sum=9, e=0, g=1 -> single witness, form 24m-54), and
         H+R+R   (two R columns are valid when H is present:
           b = -(e1+e2+g1+g2), c = 6*S with S = sum(e+g) >= 4
           -> S=4 forced -> single witness
           (e=(0,1), g=(1,2), b=-4), form 24m-12).
       Excluded by proof: pure-L classes (sum preservation forces
       sum(a+f) = 0, impossible), L^k R with k>=2 or >=2 R columns
       without H (c = 8*sum >= 32), H+H (add-stone collision at m),
       H+R^3 (c >= 54), L^k H R^2 with k>=1 (c >= 26),
       H+L^4 / L^4 H (min sum 16 -> c >= 32).
       General class algebra (nL L-columns, nH in {0,1}, nR
       R-columns): sum preservation gives nH*b = sum_L(a+f) -
       sum_R(e+g) = P - S, and c = 2(nH*b + 4S) = 2(nH*P + (4-nH)*S)
       ... with nH=1: c = 2(P+3S); nH=0: P = S and c = 8S.

Boxes for c <= 24 (K2290 lemma-3 analog at cap 24m; lemmas 1, 2, 4
are cap-free and carry over verbatim, lemma 3 is re-derived):
  H+L          c=2b           <= 24 -> b <= 12
  H+R          c=-6b          <= 24 -> b in {-1..-4}
  L+R          c=8(a+f)       <= 24 -> a+f <= 3
  H+L+R        c=2(4g+4e+b)   <= 24 -> b in [-4..8], a+f <= 9
  H+L+L        c=2b           <= 24 -> sum <= 12
  H+L+L+R      c=2*sum+6(e+g) <= 24 -> sum+3(e+g) <= 12
  H+L+L+L      c=2b           <= 24 -> sum <= 12
  H+L+L+L+R    c=2*sum+6(e+g) <= 24 -> sum=9, e=0, g=1 (single)
  H+R+R        c=6*S          <= 24 -> S=4 (single)
Enumerated boxes are generous supersets; the c<=24 (and c==24 ->
d<=0) form filter is applied after construction, and validity is
checked at m=1000 (m-independent for m>=26 by K2290 lemma 4, box
params <= 12).

Parity note (proved, cap-free): every column witness has even c
(slope-multiset preservation) and even d (sum preservation forces
d = sum f^2 - sum a^2 ... with parity d == sum of signed params ==
0 mod 2 in each class), so no witness is parity-obstructed; the
overhang question is genuinely open.

Epistemic status: computed (finite census + BFS membership at
sample m; no universal claim about the cap-24m threshold).
"""
import json
import sys
from itertools import combinations

sys.path.insert(0, ".")
from q20_extract import bfs

CAP_C = 24
M_CHECK = 1000
MS = [58, 100, 111, 150, 200, 400, 800]
PURE_L_MAX = 8  # probe bound for the unbounded pure-L family


def L_(a):
    return (0, a)


def H_(b):
    return (1, -b)


def R_(e):
    return (4, -e)


def addL(f):
    return (0, -f)


def addH():
    return (1, 0)


def addR(g):
    return (4, g)


def form_of(rem, add):
    m2 = sum(a * a for a, _ in add) - sum(a * a for a, _ in rem)
    assert m2 == 0, (rem, add)
    c = 2 * (sum(a * b for a, b in add) - sum(a * b for a, b in rem))
    d = sum(b * b for _, b in add) - sum(b * b for _, b in rem)
    return c, d


def valid_at(rem, add, m):
    remc = [a * m + b for a, b in rem]
    addc = [a * m + b for a, b in add]
    if len(set(remc)) != len(remc) or len(set(addc)) != len(addc):
        return False
    if set(remc) & set(addc):
        return False
    W = set(range(0, m)) | set(range(m + 1, 4 * m + 1))
    if not all(x in W for x in remc):
        return False
    if any(x in W for x in addc):
        return False
    return sum(remc) == sum(addc)


def blocks_of(stones):
    ss = sorted(stones)
    out = []
    for x in ss:
        if out and x == out[-1][1] + 1:
            out[-1][1] = x
        else:
            out.append([x, x])
    return tuple((s, e) for s, e in out)


def state_blocks(rem, add, m):
    W = set(range(0, m)) | set(range(m + 1, 4 * m + 1))
    S = (W - {a * m + b for a, b in rem}) | {a * m + b for a, b in add}
    return blocks_of(S)


def gen_hl():
    for a in range(0, 12):
        for f in range(1, 13):
            b = a + f
            yield "H+L", (a, b, f), [L_(a), H_(b)], [addL(f), addH()]


def gen_hr():
    for b in range(-4, 0):
        for e in range(0, 4):
            g = -b - e
            if g >= 1:
                yield "H+R", (b, e, g), [H_(b), R_(e)], [addH(), addR(g)]


def gen_lr():
    for a in range(0, 4):
        for f in range(1, 4):
            for e in range(0, a + f):
                g = a + f - e
                yield "L+R", (a, e, f, g), [L_(a), R_(e)], [addL(f), addR(g)]


def gen_hlr():
    for a in range(0, 9):
        for f in range(1, 10):
            for b in range(-4, 9):
                if b == 0:
                    continue
                for e in range(0, 4):
                    g = a + f - b - e
                    if 1 <= g <= 4:
                        yield ("H+L+R", (a, b, e, f, g),
                               [L_(a), H_(b), R_(e)],
                               [addL(f), addH(), addR(g)])


def gen_hll():
    for a1, a2 in combinations(range(0, 12), 2):
        for f1, f2 in combinations(range(1, 13), 2):
            b = a1 + a2 + f1 + f2
            yield ("H+L+L", ((a1, a2), b, (f1, f2)),
                   [L_(a1), L_(a2), H_(b)],
                   [addL(f1), addL(f2), addH()])


def gen_hllr():
    for a1, a2 in combinations(range(0, 10), 2):
        for f1, f2 in combinations(range(1, 10), 2):
            for e in range(0, 4):
                for g in range(1, 4):
                    b = a1 + a2 + f1 + f2 - e - g
                    if b == 0:
                        continue
                    yield ("H+L+L+R", ((a1, a2), b, e, (f1, f2), g),
                           [L_(a1), L_(a2), H_(b), R_(e)],
                           [addL(f1), addL(f2), addH(), addR(g)])


def gen_hlll():
    for aa in combinations(range(0, 12), 3):
        for ff in combinations(range(1, 12), 3):
            b = sum(aa) + sum(ff)
            yield ("H+L+L+L", (aa, b, ff),
                   [L_(x) for x in aa] + [H_(b)],
                   [addL(x) for x in ff] + [addH()])


def gen_hlllr():
    for aa in combinations(range(0, 7), 3):
        for ff in combinations(range(1, 7), 3):
            for e in range(0, 2):
                for g in range(1, 3):
                    b = sum(aa) + sum(ff) - e - g
                    if b == 0:
                        continue
                    yield ("H+L+L+L+R", (aa, b, e, ff, g),
                           [L_(x) for x in aa] + [H_(b), R_(e)],
                           [addL(x) for x in ff] + [addH(), addR(g)])


def gen_hrr():
    # H+R+R: b = -(e1+e2+g1+g2), c = 6*S; generous box, c-filter
    # keeps only S=4 (e=(0,1), g=(1,2), b=-4)
    for e1, e2 in combinations(range(0, 4), 2):
        for g1, g2 in combinations(range(1, 5), 2):
            b = -(e1 + e2 + g1 + g2)
            yield ("H+R+R", (b, (e1, e2), (g1, g2)),
                   [H_(b), R_(e1), R_(e2)],
                   [addH(), addR(g1), addR(g2)])


def gen_pureL():
    for k in (2, 3, 4):
        for aa in combinations(range(0, PURE_L_MAX + 1), k):
            for ff in combinations(range(1, PURE_L_MAX + 1), k):
                if sum(aa) == sum(ff):
                    yield (f"Lx{k}", (aa, ff),
                           [L_(x) for x in aa],
                           [addL(x) for x in ff])


def main():
    # ---- S1: enumerate box witnesses ----
    framework = []   # 8 classes with c in [2..24]
    probe = []       # pure-L c==0 probe witnesses
    dropped_c = 0
    dropped_val = 0
    gens = [gen_hl, gen_hr, gen_lr, gen_hlr, gen_hll, gen_hllr,
            gen_hlll, gen_hlllr, gen_hrr]
    for gen in gens:
        for cls, key, rem, add in gen():
            c, d = form_of(rem, add)
            if not (2 <= c <= 24):
                dropped_c += 1
                continue
            if c == 24 and d > 0:
                dropped_c += 1
                continue
            if not valid_at(rem, add, M_CHECK):
                dropped_val += 1
                continue
            framework.append((cls, key, rem, add, (c, d)))
    for cls, key, rem, add in gen_pureL():
        c, d = form_of(rem, add)
        assert c == 0
        if not valid_at(rem, add, M_CHECK):
            dropped_val += 1
            continue
        probe.append((cls, key, rem, add, (c, d)))

    by_cls = {}
    for w in framework:
        by_cls.setdefault(w[0], []).append(w)
    print("== S1 box witnesses (c in [2..24], valid at m=%d)" % M_CHECK)
    for cls in sorted(by_cls):
        ws = by_cls[cls]
        forms = sorted({w[4] for w in ws})
        cdist = {}
        for w in ws:
            cdist[w[4][0]] = cdist.get(w[4][0], 0) + 1
        print(f"   {cls:12s}: {len(ws):4d} witnesses, "
              f"{len(forms):3d} forms, c-dist {sorted(cdist.items())}")
    V24 = sorted({w[4] for w in framework})
    print(f"   TOTAL framework witnesses {len(framework)}, "
          f"distinct forms {len(V24)}")
    print(f"   dropped by c-filter {dropped_c}, by validity "
          f"{dropped_val}")
    odd = [f for f in V24 if f[1] % 2 or f[0] % 2]
    print(f"   odd c or d forms: {odd} (expect none, parity note)")
    probe_forms = sorted({w[4] for w in probe})
    # proved: pure-L is EMPTY (sum preservation forces sum(a+f)=0);
    # the enumeration above is a machine check of that lemma
    assert len(probe) == 0 and not probe_forms, "pure-L lemma violated"
    print(f"   pure-L probe: {len(probe)} witnesses (machine check "
          f"of the emptiness lemma: sum(a+f)=0 impossible) OK")

    # ---- S1b: S20 containment sanity ----
    with open("q20_patterns.json") as f:
        pats = json.load(f)
    S20_forms = {tuple(p["inc"]) for p in pats} - {(0, 0)}
    assert len(S20_forms) == 159, len(S20_forms)
    missing = S20_forms - set(V24)
    print(f"== S1b: S20 159 forms subset of V24: "
          f"{'OK' if not missing else 'MISSING ' + str(sorted(missing))}")
    new_forms = sorted(set(V24) - S20_forms)
    print(f"   new forms vs cap-20m census: {len(new_forms)}")
    for c, d in new_forms:
        print(f"      {c}m{d:+d}")

    # ---- S2: BFS ground truth at sample m ----
    print("== S2 BFS at cap 24m")
    data = {}
    for m in MS:
        seen, _ = bfs(m, 24 * m)
        data[m] = seen
        print(f"   m={m}: {len(seen)} states, "
              f"{len(set(seen.values()))} values")

    # ---- S3: value-level coverage + witness state reachability ----
    print("== S3 coverage (values) and witness reachability (states)")
    results = {}
    for m in MS:
        seen = data[m]
        vals = set(seen.values())
        vat = {0} | {c * m + d for (c, d) in V24 if c * m + d <= 24 * m}
        unexplained = sorted(vals - vat)
        unreachable_vals = sorted(v - 0 for v in (vat - vals))
        # witness state membership
        reach = {}
        for w in framework:
            sb = state_blocks(w[2], w[3], m)
            assert valid_at(w[2], w[3], m), (w, m)
            reach[w[1]] = sb in seen
        nreach = sum(reach.values())
        reach_data[m] = reach
        # per-class
        percls = {}
        for w in framework:
            e = percls.setdefault(w[0], [0, 0])
            e[1] += 1
            if reach[w[1]]:
                e[0] += 1
        # probe reachability
        probe_reach = []
        for w in probe:
            sb = state_blocks(w[2], w[3], m)
            if valid_at(w[2], w[3], m) and sb in seen:
                probe_reach.append((w[0], w[4]))
        results[m] = {
            "nstates": len(seen), "nvals": len(vals),
            "unexplained": unexplained,
            "unreachable_vals": unreachable_vals,
            "witness_reach": nreach, "witness_total": len(framework),
            "percls": {k: tuple(v) for k, v in percls.items()},
            "probe_reach": probe_reach,
        }
        print(f"   m={m}: states {len(seen)}, vals {len(vals)}, "
              f"unexplained {len(unexplained)}, "
              f"witness-states reachable {nreach}/{len(framework)}")
        if unexplained:
            print(f"      UNEXPLAINED values: {unexplained[:20]}")
        if unreachable_vals:
            print(f"      unreachable witness values: "
                  f"{unreachable_vals[:20]}")
        unreachable_cls = {k: v for k, v in percls.items() if v[0] < v[1]}
        if unreachable_cls:
            print(f"      classes with unreachable witnesses: "
                  f"{unreachable_cls}")
        if probe_reach:
            print(f"      pure-L probe REACHABLE: {probe_reach[:10]}")

    # ---- S4: form-level classification across m ----
    print("== S4 form classification across sample m")
    never_val = []
    always_val = []
    for (c, d) in V24:
        vreach = [((c * m + d) in set(data[m].values())) for m in MS]
        wreach = [any(reach_data[m][w[1]]
                      for w in framework if w[4] == (c, d))
                  for m in MS]
        if not any(vreach):
            never_val.append((c, d))
        if all(vreach):
            always_val.append((c, d))
        if not all(vreach) and any(vreach):
            print(f"   form {c}m{d:+d}: value-reachability "
                  f"{list(zip(MS, vreach))}")
        if any(vreach) and not all(wreach):
            # value reachable but some witness state unreachable
            for w in framework:
                if w[4] == (c, d):
                    wr = [reach_data[m][w[1]] for m in MS]
                    if not all(x or not y for x, y in zip(wr, vreach)):
                        print(f"   form {c}m{d:+d} witness {w[0]} "
                              f"{w[1]}: state-reach {wr} vs value "
                              f"{vreach}")
    print(f"   forms never value-reachable in sample: {never_val}")
    print(f"   forms value-reachable at ALL sample m: "
          f"{len(always_val)}")
    return_results = {"classes": {k: len(v) for k, v in by_cls.items()},
                      "V24": [list(f) for f in V24],
                      "new_forms": [list(f) for f in new_forms],
                      "per_m": {str(m): {
                          "nstates": results[m]["nstates"],
                          "unexplained": results[m]["unexplained"],
                          "unreachable_vals":
                              results[m]["unreachable_vals"],
                          "percls": results[m]["percls"],
                          "probe_reach":
                              [list(x) for x in
                               results[m]["probe_reach"]],
                      } for m in MS}}
    with open("q24_census.json", "w") as f:
        json.dump(return_results, f, indent=1, sort_keys=True)
    print("written q24_census.json")
    print("Q24 CENSUS DONE")
    return 0


# reach_data[m][key] = witness-state membership at m (filled in S3)
reach_data = {}


if __name__ == "__main__":
    sys.exit(main())
