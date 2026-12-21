"""Independent |Hom(S,{+-1})| = |A[2]| for A = S/S' on the Sylow subgroups."""
import importlib.util
import itertools
import json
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


def closure(gens, n):
    ident = C.identity(n)
    seen = {ident}
    stack = [ident]
    while stack:
        x = stack.pop()
        for g in gens:
            y = mul(x, g)
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen


def derived(elements, gens, n):
    ident = C.identity(n)
    inv = C.inverse
    comms = {mul(mul(a, b), mul(inv(a), inv(b))) for a, b in itertools.product(gens, repeat=2)}
    comms.discard(ident)
    S = sorted(comms)
    for _ in range(6):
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
    raise RuntimeError("no stabilisation")


def count(elements, gens, n):
    HP = derived(elements, gens, n)
    two = sum(1 for h in elements if mul(h, h) in HP)
    assert two % len(HP) == 0
    return two // len(HP), len(HP)


def main():
    out = []
    for name in T.BOARDS:
        g = C.board_group(name)
        el, n = g["elements"], g["n"]
        for p in (2, 3, 5):
            if len(el) % p:
                continue
            s = T.D.T.sylow_subgroup(el, n, p)
            sub = sorted(s["elements"])
            sg = C.generators_for(sub, n)
            mine = count(sub, sg, n)
            code = len(T.characters(sub, sg, n))
            print("%-8s Sylow%d |S|=%-4d |S'|=%-4d code=%-3d deriv=%-3d %s"
                  % (name, p, len(sub), mine[1], code, mine[0],
                     "OK" if code == mine[0] else "MISMATCH"))
            sys.stdout.flush()


main()
