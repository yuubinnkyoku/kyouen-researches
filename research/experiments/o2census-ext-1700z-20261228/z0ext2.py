#!/usr/bin/env python3
"""
z0ext2.py - fast memory-lean full-window z=0 all-AB-2 census extension (s >= 35).

Same algorithm, semantics, checks and disclosed DS-dependence as the published
z0fast.py (K3642 correction 3): raw recursion + Theorem DS (K3644, proved)
shortcut, full DS-WIN mixed window d in [1, s-4], both R parities.
Speed/memory redesign for the 3 GB / 120s-slice host:
- multisets are bytes (sorted descending), registered lazily in a global
  bytes->id registry; per-id cached: sum and the A/B child list as
  (child_id, z_offset) pairs, so the recursion hot loop is pure integer work
  (no bytes construction / sorting per state),
- memo: custom open-addressing table (array('q') keys + bytearray values,
  multiplicative Fibonacci hashing, linear probing),
  key = (id << 13) | (R << 6) | z  (id < 2^18 asserted, R < 2^7, z < 2^6), injective, int32;
  R = 0 states are never memoized so stored keys are never 0 (empty marker).
- supports d-chunked execution: `z0ext2.py census S LO HI` sweeps only
  d in [LO, HI] for each s in [S..]; the memo is NOT persisted between
  processes, so a chunk recomputes the d' < LO layers it needs (disclosed).

Checks per process:
- F0  packed-DS engine vs the raw pinned engine (engine.py, git-blob 447f639d),
      exhaustive s <= 12, z <= 3, d <= 18 (19,584 cells), 0 mismatches.
- F0R packed-RAW engine (same packing, NO DS shortcut) vs the raw pinned
      engine, same box, 0 mismatches.
- F0T tamper ((s+1) mod 2 shortcut) must be detected on the same box.
- F4  the 7 published census witnesses (s=23..32) re-detected, raw cell = 0.
- F1  census chunk: mixed X (some token >= 2), s in [SLO,SHI], d in [DLO,DHI]
      clipped to [1, s-4]; hits printed with parity.
- M2  pure-stock window X=(1^k), d in [1, k-3] (within the chunk's s range):
      expected 0 (Theorem AO).
- M3  boundary overshoot d in {s-3, s-2} (within the chunk's s range):
      expected 0 (DS-WIN / DS-NO2).
- F2  every F1 hit re-verified with the packed-RAW engine (no shortcut):
      all A/B children == 2 AND cell value == 0.

Usage:
  python3 z0ext2.py full SLO SHI DLO DHI   # sanity + census chunk + M2/M3 + F2
"""
import sys
import time
from array import array

sys.setrecursionlimit(5000000)

exec(open("engine.py").read())   # raw H, partitions (pin 447f639d)

GOLD = 11400714819323198485

# ---------------- registry with cached children ----------------
part_id = {}     # bytes -> id
PSUM = {}        # id -> sum
PCHILD = {}      # id -> tuple of (child_id, z_offset); z_offset 0 (x>=2) / +1 (x==1)

def pid_of(xb):
    p = part_id.get(xb)
    if p is not None:
        return p
    p = len(part_id)
    assert p < (1 << 18), "registry overflow: key no longer fits int32"
    part_id[xb] = p
    PSUM[p] = sum(xb)
    ch = []
    prev = -1
    for i in range(len(xb)):
        x = xb[i]
        if x == prev:
            continue
        prev = x
        if x >= 2:
            Y = bytes(sorted(xb[:i] + bytes([x - 1]) + xb[i + 1:], reverse=True))
            ch.append((pid_of(Y), 0))
        else:
            Y = bytes(sorted(xb[:i] + xb[i + 1:], reverse=True))
            ch.append((pid_of(Y), 1))
    PCHILD[p] = tuple(ch)
    return p

# ---------------- memo ----------------
class Memo:
    __slots__ = ("n", "mask", "keys", "vals", "count", "limit")

    def __init__(self, slots):
        self.n = slots
        self.mask = slots - 1
        self.keys = array("i", bytes(4)) * slots   # zero-filled int32, no big temp
        self.vals = bytearray(slots)
        self.count = 0
        self.limit = (slots * 3) // 5

    def grow(self):
        old_keys = self.keys
        old_vals = self.vals
        slots = self.n * 2
        self.n = slots
        self.mask = slots - 1
        self.keys = array("i", bytes(4)) * slots
        self.vals = bytearray(slots)
        self.limit = (slots * 3) // 5
        self.count = 0
        m = self.mask
        keys = self.keys
        vals = self.vals
        cnt = 0
        for j in range(len(old_keys)):
            k = old_keys[j]
            if k:
                i = (k * GOLD) & m
                while keys[i]:
                    i = (i + 1) & m
                keys[i] = k
                vals[i] = old_vals[j]
                cnt += 1
        self.count = cnt

# ---------------- engines (memo ops inlined) ----------------
def make_Hds(init_slots=1 << 23):
    memo = Memo(init_slots)
    keys = memo.keys
    vals = memo.vals
    mask = memo.mask
    psum = PSUM
    pchild = PCHILD

    def Hds(R, pid_, z):
        nonlocal keys, vals, mask
        if R == 0:
            return 0
        k = (pid_ << 13) | (R << 6) | z
        i = (k * GOLD) & mask
        while True:
            kk = keys[i]
            if kk == k:
                return vals[i]
            if kk == 0:
                break
            i = (i + 1) & mask
        s = psum[pid_]
        d = R - s
        if d >= 1 and d >= s + z - 2:
            v = s & 1
        else:
            Rm1 = R - 1
            opts = set()
            for (cid, zoff) in pchild[pid_]:
                opts.add(Hds(Rm1, cid, z + zoff))
            if z:
                opts.add(1 ^ Hds(Rm1, pid_, z - 1))
            g = 0
            while g in opts:
                g += 1
            v = g
        if memo.count >= memo.limit:
            memo.grow()
            keys = memo.keys
            vals = memo.vals
            mask = memo.mask
        i = (k * GOLD) & mask
        while True:
            kk = keys[i]
            if kk == 0:
                keys[i] = k
                vals[i] = v
                memo.count += 1
                return v
            if kk == k:
                vals[i] = v
                return v
            i = (i + 1) & mask

    return Hds, memo

def make_Hraw():
    memo = Memo(1 << 22)
    keys = memo.keys
    vals = memo.vals
    mask = memo.mask
    pchild = PCHILD

    def Hraw(R, pid_, z):
        nonlocal keys, vals, mask
        if R == 0:
            return 0
        k = (pid_ << 13) | (R << 6) | z
        i = (k * GOLD) & mask
        while True:
            kk = keys[i]
            if kk == k:
                return vals[i]
            if kk == 0:
                break
            i = (i + 1) & mask
        Rm1 = R - 1
        opts = set()
        for (cid, zoff) in pchild[pid_]:
            opts.add(Hraw(Rm1, cid, z + zoff))
        if z:
            opts.add(1 ^ Hraw(Rm1, pid_, z - 1))
        g = 0
        while g in opts:
            g += 1
        v = g
        if memo.count >= memo.limit:
            memo.grow()
            keys = memo.keys
            vals = memo.vals
            mask = memo.mask
        i = (k * GOLD) & mask
        while True:
            kk = keys[i]
            if kk == 0:
                keys[i] = k
                vals[i] = v
                memo.count += 1
                return v
            if kk == k:
                vals[i] = v
                return v
            i = (i + 1) & mask

    return Hraw, memo

def make_Htamper():
    memo = {}
    psum = PSUM
    pchild = PCHILD

    def Ht(R, pid_, z):
        if R == 0:
            return 0
        kk = (R, pid_, z)
        v = memo.get(kk)
        if v is not None:
            return v
        s = psum[pid_]
        d = R - s
        if d >= 1 and d >= s + z - 2:
            v = (s + 1) & 1   # TAMPERED shortcut
        else:
            Rm1 = R - 1
            opts = set()
            for (cid, zoff) in pchild[pid_]:
                opts.add(Ht(Rm1, cid, z + zoff))
            if z:
                opts.add(1 ^ Ht(Rm1, pid_, z - 1))
            g = 0
            while g in opts:
                g += 1
            v = g
        memo[kk] = v
        return v

    return Ht, memo

# ---------------- detectors ----------------
def abvals_packed(X, d, z, eng):
    """Values of all A/B children of (s+d, X, z) under a packed engine (X tuple)."""
    s = sum(X)
    R = s + d
    p = pid_of(bytes(sorted(X, reverse=True)))
    return [eng(R - 1, cid, z + zoff) for (cid, zoff) in PCHILD[p]]

def allab2_packed(X, d, z, eng):
    vals = abvals_packed(X, d, z, eng)
    R = sum(X) + d
    return R % 2 == 0 and len(vals) > 0 and all(v == 2 for v in vals)

# ---------------- checks ----------------
def agreement_box(eng):
    bad = 0
    n = 0
    first = None
    for z in range(0, 4):
        for s in range(0, 13):
            for X in partitions(s):
                p = pid_of(bytes(sorted(X, reverse=True)))
                for d in range(1, 19):
                    n += 1
                    a = eng(s + d, p, z)
                    b = H(s + d, X, z)
                    if a != b:
                        bad += 1
                        if first is None:
                            first = (X, z, d, a, b)
    return n, bad, first

PUBLISHED_WITNESSES = [
    (23, (7, 3, 3, 3, 3, 2, 1, 1), 1),
    (23, (4, 4, 4, 4, 4, 1, 1, 1), 1),
    (24, (4, 4, 4, 4, 4, 1, 1, 1, 1), 2),
    (27, (8, 3, 3, 3, 3, 3, 3, 1), 1),
    (31, (8, 4, 4, 4, 4, 2, 2, 1, 1, 1), 3),
    (32, (8, 4, 4, 4, 4, 3, 1, 1, 1, 1, 1), 4),
    (32, (8, 4, 4, 4, 4, 2, 2, 1, 1, 1, 1), 4),
]

def main(slo, shi, dlo, dhi, init_slots=1 << 23):
    t0 = time.time()
    print("z0ext2.py census s in [%d, %d], d in [%d, %d] (packed id engine, DS-shortcut, open-addressing memo)" % (slo, shi, dlo, dhi))

    Hds, m_ds = make_Hds(init_slots)
    Hraw, m_raw = make_Hraw()
    Ht, _ = make_Htamper()

    n, bad, first = agreement_box(Hds)
    print("F0 packed-DS vs pinned raw: %d cells (s<=12, z<=3, d<=18), mismatches: %d" % (n, bad))
    if first:
        print("F0 first mismatch: X=%s z=%d d=%d packed=%d raw=%d" % first)
    ok0 = (bad == 0)

    n2, bad2, _ = agreement_box(Hraw)
    print("F0R packed-RAW vs pinned raw: %d cells, mismatches: %d" % (n2, bad2))
    ok0r = (bad2 == 0)

    n3, bad3, _ = agreement_box(Ht)
    print("F0T tamper ((s+1) mod 2 shortcut) mismatches on the same box: %d (detection power %s)" % (bad3, "PROVEN" if bad3 > 0 else "MISSING"))
    ok0t = (bad3 > 0)

    ok4 = True
    for (s, X, d) in PUBLISHED_WITNESSES:
        det = allab2_packed(X, d, 0, Hds)
        cell = Hraw(s + d, pid_of(bytes(sorted(X, reverse=True))), 0)
        ok = det and cell == 0
        ok4 = ok4 and ok
        print("F4 published witness s=%d X=%s d=%d: packed-DS all-AB-2=%s packed-RAW cell=%d -> %s" % (s, X, d, det, cell, "OK" if ok else "FAIL"))
    print("F0 %s / F0R %s / F0T %s / F4 %s" % ("PASS" if ok0 else "FAIL", "PASS" if ok0r else "FAIL", "PASS" if ok0t else "FAIL", "PASS" if ok4 else "FAIL"))
    if not (ok0 and ok0r and ok0t and ok4):
        print("sanity FAILED - aborting")
        return 1

    cells = 0
    hits = []
    for s in range(slo, shi + 1):
        ts = time.time()
        s_cells = 0
        lo = max(dlo, 1)
        hi = min(dhi, s - 4)
        for X in partitions(s):
            if not any(x >= 2 for x in X):
                continue
            for d in range(lo, hi + 1):
                R = s + d
                s_cells += 1
                vals = abvals_packed(X, d, 0, Hds)
                if vals and all(v == 2 for v in vals):
                    hits.append((s, X, d, R))
                    print("F1 ALL-AB-2 HIT: s=%d X=%s d=%d R=%d (%s)" % (s, X, d, R, "even" if R % 2 == 0 else "odd"))
        cells += s_cells
        print("  s=%d done %.1fs (memo %d / %d slots, registry %d)" % (s, time.time() - ts, m_ds.count, m_ds.n, len(part_id)))
    print("F1 mixed-X census chunk s in [%d,%d] d in [%d,%d]: %d cells, hits: %d" % (slo, shi, dlo, dhi, cells, len(hits)))

    m2_cells = 0
    m2_hits = 0
    for k in range(slo, shi + 1):
        X = tuple([1] * k)
        for d in range(1, k - 2):
            m2_cells += 1
            vals = abvals_packed(X, d, 0, Hds)
            if vals and all(v == 2 for v in vals):
                m2_hits += 1
                print("M2 PURE-STOCK HIT: k=%d d=%d" % (k, d))
    print("M2 pure-stock window (1^k, d in [1,k-3]) s in [%d,%d]: %d cells, hits: %d (AO predicts 0)" % (slo, shi, m2_cells, m2_hits))

    m3_cells = 0
    m3_hits = 0
    for s in range(slo, shi + 1):
        for X in partitions(s):
            if not any(x >= 2 for x in X):
                continue
            for d in (s - 3, s - 2):
                m3_cells += 1
                vals = abvals_packed(X, d, 0, Hds)
                if vals and all(v == 2 for v in vals):
                    m3_hits += 1
                    print("M3 BOUNDARY HIT: s=%d X=%s d=%d" % (s, X, d))
    print("M3 boundary overshoot (d in {s-3, s-2}) s in [%d,%d]: %d cells, hits: %d (DS-WIN/DS-NO2 predict 0)" % (slo, shi, m3_cells, m3_hits))

    ok = 0
    for (s, X, d, R) in hits:
        vals = abvals_packed(X, d, 0, Hraw)
        raw_all = bool(vals) and all(v == 2 for v in vals)
        cell = Hraw(R, pid_of(bytes(sorted(X, reverse=True))), 0)
        print("F2 raw re-verify: s=%d X=%s d=%d R=%d all-AB-2=%s cellH=%d" % (s, X, d, R, raw_all, cell))
        ok += 1 if (raw_all and cell == 0) else 0
    print("F2 packed-RAW re-verification: %d/%d hits confirmed (cell value must be 0)" % (ok, len(hits)))

    verdict = "PASS" if (ok0 and ok0r and ok0t and ok4 and m2_hits == 0 and m3_hits == 0 and ok == len(hits)) else "FAIL"
    print("z0ext2 [%d,%d]x[%d,%d] verdict: %s (%.1fs, memo %d, registry %d)" % (slo, shi, dlo, dhi, verdict, time.time() - t0, m_ds.count, len(part_id)))
    return 0 if verdict == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else (1 << 23)))
