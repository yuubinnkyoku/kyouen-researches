#!/usr/bin/env python3
"""check_w123.py - W1-W3 sibling-separation lemmas via complete pi9-profile enumeration.

pi9(X) = (min(r1,6), min(c2,7), min(c3,5), min(c4,5), min(c5,4), min(c6,3),
          min(c7,2), eps8),  eps8 = [exists part >= 8].
Space 7*8*6*6*5*4*3*2 = 161,280 (empty skipped -> 161,279).
Representative X = (1^a, 2^b, 3^c, 4^d, 5^e, 6^f, 7^g, 8^h).

For every realizable profile:
  W1: not (0 in T8 and 1 in T8)          [T8 = b8types of decrement children]
  W2: 0 in T8  => b7t != 1               [b7t = b7type(X\\1), -1 if r1 == 0]
  W3: 1 in T8  => b7t not in {0, 2}
  CS: class census (T8, b7t) -> count; every row must be a class where the
      3-clause law equals the recurrence solution (the 25 OK classes).

Cap-stretch sufficiency (mode "stretch"): variants of sampled profiles with
parts/counts beyond the caps must preserve (T8, b7t) == representative's.
"""
import sys
from functools import lru_cache
sys.path.insert(0, '.')
import law_b6
import law_b8
import verify_b9
from law_b6 import b6type, achildren
from law_b8 import b7type
from verify_b9 import b8type

# monkeypatch caches onto the law modules (pure functions; big speedup)
@lru_cache(maxsize=None)
def _b6(X):
    return law_b6.b6type.__wrapped__(X) if hasattr(law_b6.b6type, '__wrapped__') else law_b6._b6type_raw(X)

law_b6._b6type_raw = law_b6.b6type
law_b8.b6type = _b6
verify_b9.b6type = _b6

@lru_cache(maxsize=None)
def _b7(X):
    return law_b8._b7type_raw(X)

law_b8._b7type_raw = law_b8.b7type
law_b8.b7type = _b7
verify_b9.b7type = _b7

@lru_cache(maxsize=None)
def _b8(X):
    return verify_b9._b8type_raw(X)

verify_b9._b8type_raw = verify_b9.b8type
verify_b9.b8type = _b8

b6type = _b6
b7type = _b7
b8type = _b8


def klass_of(X):
    T8 = frozenset(b8type(Y) for Y in achildren(X))
    r1 = sum(1 for x in X if x == 1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        b7t = b7type(tuple(lst))
    else:
        b7t = -1
    return T8, b7t


def ok_classes():
    """The 25 classes where 3-clause == recurrence (from classes_b9.py output)."""
    OK = set()
    subsets = [[], [0], [1], [2], [0, 1], [0, 2], [1, 2], [0, 1, 2]]
    for T8 in subsets:
        for b in (-1, 0, 1, 2):
            OK.add((frozenset(T8), b))
    return OK


def enum():
    bad = {"W1": 0, "W2": 0, "W3": 0, "CS": 0}
    examples = []
    rows = {}
    real = 0
    for a in range(7):
        for b2 in range(8):
            for c in range(6):
                for d in range(6):
                    for e in range(5):
                        for f in range(4):
                            for g in range(3):
                                for h in (0, 1):
                                    parts = [1]*a + [2]*b2 + [3]*c + [4]*d + [5]*e + [6]*f + [7]*g + ([8] if h else [])
                                    if not parts:
                                        continue
                                    real += 1
                                    X = tuple(sorted(parts, reverse=True))
                                    T8, b7t = klass_of(X)
                                    key = (tuple(sorted(T8)), b7t)
                                    rows[key] = rows.get(key, 0) + 1
                                    if 0 in T8 and 1 in T8:
                                        bad["W1"] += 1
                                        if len(examples) < 10:
                                            examples.append(("W1", X))
                                    if 0 in T8 and b7t == 1:
                                        bad["W2"] += 1
                                        if len(examples) < 10:
                                            examples.append(("W2", X))
                                    if 1 in T8 and b7t in (0, 2):
                                        bad["W3"] += 1
                                        if len(examples) < 10:
                                            examples.append(("W3", X))
                                    # CS: class must be one of the 40; check against
                                    # classes where 3-clause == recurrence:
                                    # mismatched set from classes_b9.py:
                                    MIS = {
                                        ((), -1), ((), 1),
                                        ((0,), 1), ((1,), 0), ((1,), 2),
                                        ((0, 1), -1), ((0, 1), 0), ((0, 1), 1), ((0, 1), 2),
                                        ((0, 2), 1), ((1, 2), 0),
                                        ((0, 1, 2), -1), ((0, 1, 2), 0), ((0, 1, 2), 1), ((0, 1, 2), 2),
                                    }
                                    if key in MIS:
                                        bad["CS"] += 1
                                        if len(examples) < 10:
                                            examples.append(("CS", X))
    print("realizable profiles: %d / 161279" % real)
    print("violations: %s" % bad)
    for ex in examples:
        print("   ", ex)
    print("realizable (T8, b7t) class rows: %d" % len(rows))
    for k in sorted(rows):
        print("   T8=%s b7t=%2d  count=%d" % (list(k[0]), k[1], rows[k]))
    return all(v == 0 for v in bad.values())


def stretch(n=400, seed=12345):
    """Cap-stretch sufficiency: random X with parts/counts beyond caps must
    have (T8, b7t) equal to the pi9-representative's."""
    import random
    rnd = random.Random(seed)
    bad = 0
    tested = 0
    for _ in range(n):
        # random X: counts beyond caps, parts possibly >= 9
        nparts = rnd.randint(1, 14)
        parts = []
        for _ in range(nparts):
            parts.append(rnd.randint(1, 12))
        X = tuple(sorted(parts, reverse=True))
        # pi9 of X
        r1 = sum(1 for x in X if x == 1)
        def cnt(v):
            return sum(1 for x in X if x == v)
        a = min(r1, 6); b2 = min(cnt(2), 7); c = min(cnt(3), 5)
        d = min(cnt(4), 5); e = min(cnt(5), 4); f = min(cnt(6), 3)
        g = min(cnt(7), 2); h = 1 if any(x >= 8 for x in X) else 0
        rep = tuple(sorted([1]*a + [2]*b2 + [3]*c + [4]*d + [5]*e + [6]*f + [7]*g + ([8] if h else []), reverse=True))
        if not rep:
            rep = (1,)
            # X with s>=1 always has r1+... hmm if rep empty then a=0,b2=0,...,h=0
            # meaning X has no parts <=7 and none >=8: impossible. skip guard.
        k1 = klass_of(X)
        k2 = klass_of(rep)
        tested += 1
        if k1 != k2:
            bad += 1
            if bad <= 10:
                print("STRETCH MISMATCH X=%s rep=%s kX=%s kRep=%s" % (X, rep, k1, k2))
    print("cap-stretch: tested=%d mismatches=%d" % (tested, bad))
    return bad == 0


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "enum"
    if mode == "enum":
        sys.exit(0 if enum() else 1)
    elif mode == "stretch":
        sys.exit(0 if stretch() else 1)
    else:
        enum()
        stretch()
