"""xcheck_suite.py - the memoized-law49 battery path must produce IDENTICAL
results to the published (unpatched) closure49.closure_check.

Runs both paths over a 71k-comp sample of the k=12 and k=13 sweep styles
(near-max multisets for several M, balanced families, random fuzz) and
compares (ok, bad, ymax) triples elementwise.
"""
import itertools, random, sys, time
import closure49
from closure49 import closure_check
import law49

_pristine_law49 = closure49.law49

_memo = {}
def memo_law49(X):
    v = _memo.get(X)
    if v is None:
        v = _pristine_law49(X)
        _memo[X] = v
    return v

def patched_check(X):
    closure49.law49 = memo_law49
    try:
        return closure_check(X)
    finally:
        closure49.law49 = _pristine_law49

def pristine_check(X):
    return closure_check(X)

def multisets(n, vals):
    return itertools.combinations_with_replacement(sorted(vals, reverse=True), n)

sample = []
for k in (12, 13):
    alpha = tuple(range(1, k - 4))
    for M in (8, 15, 25):
        vals = sorted(set((M - 1, M)) | set(alpha), reverse=True)
        for i, r in enumerate(multisets(k, vals)):
            if max(r) < M - 1:
                continue
            sample.append(r)
            if i > 8000:
                break
    for a in (1, 4, 9):
        b = k - a
        rests = list(multisets(b, alpha)) if b > 0 else [()]
        for r in rests[:1500]:
            for M in (2, 9, 40):
                if a > 1 and M == 1:
                    continue
                sample.append(tuple(sorted((M,) * a + r, reverse=True)))
random.seed(7)
for _ in range(4000):
    k = random.choice([12, 13])
    sample.append(tuple(sorted([random.randint(1, 60) for _ in range(k)], reverse=True)))

print(f"sample: {len(sample)} comps", flush=True)
t0 = time.time()
bad = 0
for i, X in enumerate(sample):
    a = patched_check(X)
    b = pristine_check(X)
    if a != b:
        bad += 1
        if bad <= 5:
            print("MISMATCH", X, a, b)
    if (i + 1) % 10000 == 0:
        print(f"  {i+1}/{len(sample)} mismatches {bad} ({time.time()-t0:.0f}s)", flush=True)
print(f"xcheck suite paths: {len(sample)} comps, {bad} mismatches, time {time.time()-t0:.1f}s", flush=True)
