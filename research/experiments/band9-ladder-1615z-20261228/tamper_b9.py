#!/usr/bin/env python3
"""tamper_b9.py - mutation tests: each tampered law_b9 variant must FAIL the
census (bad > 0) at s<=14. Validates that the census is sensitive to every
clause of the law."""
import sys
sys.path.insert(0, '.')
from engine import H, partitions
from law_b6 import b6type, achildren
from law_b7 import law_b7
from law_b8 import b7type, law_b8
import law_b9


def b8type(X):
    T7 = set(b7type(Y) for Y in achildren(X))
    a0 = 0 in T7; a1 = 1 in T7; a2 = 2 in T7
    r1 = sum(1 for x in X if x == 1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        b = b6type(tuple(lst))
    else:
        b = None
    if not a0 and not a2 and (r1 == 0 or b == 1):
        return 0
    if not a1 and (a0 or (r1 >= 1 and b == 0)) and (r1 == 0 or b != 1):
        return 1
    return 2


def klass(X):
    T8 = frozenset(b8type(Y) for Y in achildren(X))
    r1 = sum(1 for x in X if x == 1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        b7t = b7type(tuple(lst))
    else:
        b7t = -1
    return T8, b7t


def _mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


def make_law(name):
    def law(R, X):
        r1 = sum(1 for x in X if x == 1)
        if R <= 4:
            return [1, 0, 1, 0][R - 1]
        if R == 5:
            if name == "edge5-const0":
                return 0
            return 1
        if R == 6:
            if name == "edge6-noallones":
                return 0
            if all(x == 1 for x in X):
                return 1
            return 0
        if R == 7:
            if name == "edge7-wrongR":
                opts = set(law_b8(7, Y) for Y in achildren(X))
            else:
                opts = set(law_b8(6, Y) for Y in achildren(X))
            if r1 >= 1:
                lst = list(X); lst.remove(1)
                opts.add(law_b7(6, tuple(lst)))
            return _mex(opts)
        if R == 8:
            opts = set(law_b8(7, Y) for Y in achildren(X))
            if r1 >= 1:
                lst = list(X); lst.remove(1)
                opts.add(law_b7(7, tuple(lst)))
            return _mex(opts)
        T8, b7t = klass(X)
        c0 = 1 in T8 and 2 not in T8
        if name == "c0-naive-b":
            c0 = 1 in T8 and b7t != 2
        if name == "c0-drop1":
            c0 = 2 not in T8
        if c0:
            return 0
        c1 = 1 not in T8 and b7t != 1
        if name == "c1-nob":
            c1 = 1 not in T8
        if name == "c1-b0only":
            c1 = 1 not in T8 and b7t == 0
        if c1:
            return 1
        if name == "c2-const2":
            return 2
        return 2 * (R % 2)
    return law


def run(name, smax=14):
    law = make_law(name)
    bad = 0
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(1, s + 1):
                if H(R, X, R - 9) != law(R, X):
                    bad += 1
    return bad


def main():
    tampers = ["edge5-const0", "edge6-noallones", "edge7-wrongR",
               "c0-naive-b", "c0-drop1", "c1-nob", "c1-b0only", "c2-const2"]
    all_detected = True
    for name in tampers:
        bad = run(name)
        status = "DETECTED" if bad > 0 else "NOT DETECTED (!)"
        if bad == 0:
            all_detected = False
        print("tamper %-16s bad=%d  %s" % (name, bad, status))
    # sanity: the true law must pass
    bad = run("true")
    print("true law              bad=%d  %s" % (bad, "PASS" if bad == 0 else "FAIL(!)"))
    print("TAMPER: %s" % ("ALL DETECTED" if all_detected and bad == 0 else "PROBLEM"))
    return all_detected and bad == 0


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
