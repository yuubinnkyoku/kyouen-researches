#!/usr/bin/env python3
"""
z0fast.py - memory-lean full-window z=0 all-AB-2 census for large s (32..34).

The tuple-keyed lru_cache engine (z0marginal.py Hds) dies at s=32 on the 3 GB
host (exit 137, ~5M states). This engine keeps the SAME algorithm (raw
recursion + Theorem DS K3644 shortcut, disclosed DS-dependence) but:
- partitions are bytes (sorted descending, parts are 1-byte ints),
- the memo is a plain dict keyed by a single int
  (int.from_bytes(xb) << 13) | (R << 6) | z   [R < 2^7, z < 2^6],
  injective on this domain (no zero parts, so from_bytes is unique).

Checks:
- F0: agreement with the raw pinned engine (engine.py, git-blob 447f639d),
  exhaustive s <= 12, z <= 3, d <= 18 (19,584 cells) - 0 mismatches required.
- F1: z=0 all-AB-2 census, mixed X, s in [SLO,SHI], d in [1, s-4], both parities.
- F2: re-verification of every F1 hit with the RAW engine (no shortcut), including
  the cell value (must be 0, i.e. the hit is a P-position with O={2}).

Usage: python3 z0fast.py SLO SHI
"""
import sys
import time

sys.setrecursionlimit(5000000)

exec(open("engine.py").read())   # raw H, partitions (pin 447f639d)

memo = {}

def Hb(R, xb, z):
    key = (int.from_bytes(xb, "big") << 13) | (R << 6) | z
    v = memo.get(key)
    if v is not None:
        return v
    if R == 0:
        memo[key] = 0
        return 0
    s = sum(xb)
    d = R - s
    if d >= max(1, s + z - 2):
        memo[key] = s % 2
        return s % 2
    opts = set()
    prev = -1
    n = len(xb)
    for i in range(n):
        x = xb[i]
        if x == prev:
            continue
        prev = x
        if x >= 2:
            Y = bytes(sorted(xb[:i] + bytes([x - 1]) + xb[i + 1:], reverse=True))
            opts.add(Hb(R - 1, Y, z))
        else:
            Y = bytes(sorted(xb[:i] + xb[i + 1:], reverse=True))
            opts.add(Hb(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ Hb(R - 1, xb, z - 1))
    g = 0
    while g in opts:
        g += 1
    memo[key] = g
    return g


def abvals_b(X, d, z):
    """Values of all A/B children of (s+d, X, z) under Hb (X is a tuple)."""
    s = sum(X)
    R = s + d
    vals = []
    seen = set()
    for x in sorted(set(X), reverse=True):
        if x >= 2:
            i = X.index(x)
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
            vals.append(Hb(R - 1, bytes(sorted(Y, reverse=True)), z))
        else:
            i = X.index(x)
            Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
            vals.append(Hb(R - 1, bytes(sorted(Y, reverse=True)), z + 1))
    return vals


def main(slo, shi):
    t0 = time.time()
    print("z0fast.py census s in [%d, %d] (bytes engine, DS-shortcut, dict-int memo)" % (slo, shi))
    bad = 0
    n = 0
    for z in range(0, 4):
        for s in range(0, 13):
            for X in partitions(s):
                xb = bytes(sorted(X, reverse=True))
                for d in range(1, 19):
                    n += 1
                    if Hb(s + d, xb, z) != H(s + d, X, z):
                        bad += 1
    print("F0 Hb vs raw H agreement: %d cells (s<=12, z<=3, d<=18), mismatches: %d" % (n, bad))
    if bad:
        print("F0 FAIL - aborting")
        return 1

    cells = 0
    hits = []
    for s in range(slo, shi + 1):
        ts = time.time()
        s_cells = 0
        for X in partitions(s):
            if not any(x >= 2 for x in X):
                continue
            for d in range(1, s - 3):
                R = s + d
                s_cells += 1
                vals = abvals_b(X, d, 0)
                if vals and all(v == 2 for v in vals):
                    hits.append((s, X, d, R))
                    print("F1 ALL-AB-2 HIT: s=%d X=%s d=%d R=%d (%s)" % (s, X, d, R, "even" if R % 2 == 0 else "odd"))
        cells += s_cells
        print("  s=%d done %.1fs (memo %d)" % (s, time.time() - ts, len(memo)))
    print("F1 mixed-X full-window census s in [%d,%d]: %d cells, hits: %d" % (slo, shi, cells, len(hits)))

    ok = 0
    for (s, X, d, R) in hits:
        vals = []
        seen = set()
        for i, x in enumerate(X):
            if x in seen:
                continue
            seen.add(x)
            if x >= 2:
                Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
                vals.append(H(R - 1, Y, 0))
            else:
                Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
                vals.append(H(R - 1, Y, 1))
        raw_all = bool(vals) and all(v == 2 for v in vals)
        cell = H(R, X, 0)
        print("F2 raw re-verify: s=%d X=%s d=%d R=%d all-AB-2=%s cellH=%d" % (s, X, d, R, raw_all, cell))
        ok += 1 if raw_all and cell == 0 else 0
    print("F2 raw re-verification: %d/%d hits confirmed (cell value must be 0)" % (ok, len(hits)))
    print("z0fast [%d,%d] verdict: %s (%.1fs, memo %d)" % (slo, shi, "PASS" if bad == 0 and ok == len(hits) else "FAIL", time.time() - t0, len(memo)))
    return 0 if (bad == 0 and ok == len(hits)) else 1


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), int(sys.argv[2])))
