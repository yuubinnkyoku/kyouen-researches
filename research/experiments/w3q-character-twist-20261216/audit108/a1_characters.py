"""Independent count of Hom(H, {+-1}):  |Hom(A, Z/2)| = |A[2]| for A = H/H'.

H' is computed as the normal closure of the commutators of a generating set
(normal-closure iteration + subgroup BFS).  The count is
|{h : h^2 in H'}| / |H'|, which is |A[2]| with A = H/H' -- no Cayley BFS, no
echelon reduction, no orthogonality test.
"""
import importlib.util
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "tw", os.path.join(os.path.dirname(HERE), "twist.py"))
T = importlib.util.module_from_spec(spec)
sys.modules["tw"] = T
spec.loader.exec_module(T)
C = T.C82


def mul(a, b):
    return C.compose(a, b)


def inv(a):
    return C.inverse(a)


def closure(gens, n):
    identity = C.identity(n)
    seen = {identity}
    stack = [identity]
    while stack:
        x = stack.pop()
        for g in gens:
            y = mul(x, g)
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen


def derived_subgroup(elements, gens, n):
    ident = C.identity(n)
    comms = {mul(mul(a, b), mul(inv(a), inv(b))) for a, b in itertools.product(gens, repeat=2)}
    comms.discard(ident)
    S = sorted(comms)
    for _round in range(8):
        P = closure(S, n)
        extra = []
        for g in elements:
            gi = inv(g)
            for s in S:
                c = mul(mul(g, s), gi)
                if c not in P:
                    extra.append(c)
        if not extra:
            return P
        S = sorted(set(S) | set(extra))
    raise RuntimeError("normal closure did not stabilise")


def char_count_by_derived(elements, gens, n):
    HP = derived_subgroup(elements, gens, n)
    two = sum(1 for h in elements if mul(h, h) in HP)
    assert two % len(HP) == 0, (two, len(HP))
    return two // len(HP), len(HP)


def verify(tables, elements, n):
    ident = C.identity(n)
    if any(set(t) != set(elements) for t in tables):
        return "table not defined on the whole group"
    for t in tables:
        if t[ident] != 1:
            return "eps(1) != 1"
    sample = elements[:: max(1, len(elements) // 60)]
    for t in tables:
        for a in sample:
            for b in elements:
                if t[mul(a, b)] != t[a] * t[b]:
                    return "not multiplicative at %r %r" % (a, b)
    kernels = {frozenset(k for k, v in t.items() if v == 1) for t in tables}
    if len(kernels) != len(tables):
        return "duplicate kernels"
    return None


def rows():
    for name in T.BOARDS:
        group = C.board_group(name)
        elements, n = group["elements"], group["n"]
        gens = C.generators_for(elements, n)
        yield name, list(elements), n, gens, "G", len(elements)
    for name in T.BOARDS:
        group = C.board_group(name)
        elements, n = group["elements"], group["n"]
        for p in (2, 3, 5):
            if len(elements) % p:
                continue
            found = T.D.T.sylow_subgroup(elements, n, p)
            sub = sorted(found["elements"])
            yield name, sub, n, C.generators_for(sub, n), "Sylow%d" % p, len(sub)


def main():
    only = sys.argv[1:]
    print("%-8s %-8s %6s %6s %6s %6s  %s" % ("board", "grp", "|H|", "|H'|", "code", "deriv", "verdict"))
    sys.stdout.flush()
    bad = 0
    for name, elements, n, gens, label, order in rows():
        if only and not any(o in (name + "/" + label) for o in only):
            continue
        tables = T.characters(elements, gens, n)
        count, h1 = char_count_by_derived(elements, gens, n)
        problem = verify(tables, elements, n)
        ok = (len(tables) == count) and problem is None
        bad += 0 if ok else 1
        print("%-8s %-8s %6d %6d %6d %6d  %s %s" % (name, label, order, h1, len(tables), count,
                                                    "OK" if ok else "MISMATCH", problem or ""))
        sys.stdout.flush()
    print("mismatches:", bad)


main()
