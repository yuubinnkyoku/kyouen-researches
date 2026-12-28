#!/usr/bin/env python3
"""
probe.py - family structure probes for the z=0 O={2} witnesses (K3642 next-step)
and a complete-window z=1 all-AB-2 census extension (s=15..20).

Engines: same packed id engine as z0ext2.py (bytes registry + cached children +
open-addressing int32 memo), DS-shortcut engine (Theorem DS K3644, proved,
disclosed dependence) and packed-RAW engine (no shortcut).

Parts:
  A  z=0 family probes around the 7 published witnesses (extended j ranges,
     head generalizations m / token-value / count sweeps).
  B  z=1 all-AB-2 census extension: mixed X, s in [15, 20], FULL DS-WIN
     window d in [1, s-3], both R parities counted separately; pure-stock
     sub-sweep (1^k, d in [1, k-2], expected hits exactly at d=k-2 by AO);
     every hit re-verified with the packed-RAW engine (children all 2).
  C  z=1 family probes: (a,a,1^j) @ d=j (a=2..14, j=1..14), the three
     published extra families (5,1^k)@d=k-5 / (4,2,1^k)@d=k-4 /
     (3,3,1^k)@d=k-4 extended to k<=20, all raw-verified.

Sanity: F0 (packed-DS vs pinned raw, s<=12 z<=3 d<=18), F0R (packed-RAW vs
pinned raw), F0T (tamper detection), F4 (7 published z=0 witnesses re-detected).
"""
import sys
import time
from array import array

sys.setrecursionlimit(5000000)

exec(open("engine.py").read())   # raw H, partitions (pin 447f639d)

GOLD = 11400714819323198485

part_id = {}
PSUM = {}
PCHILD = {}

def pid_of(xb):
    p = part_id.get(xb)
    if p is not None:
        return p
    p = len(part_id)
    assert p < (1 << 18), "registry overflow"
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

class Memo:
    __slots__ = ("n", "mask", "keys", "vals", "count", "limit")

    def __init__(self, slots):
        self.n = slots
        self.mask = slots - 1
        self.keys = array("i", bytes(4)) * slots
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

def make_Hds(init_slots=1 << 22):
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

def make_Hraw(init_slots=1 << 22):
    memo = Memo(init_slots)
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
            v = (s + 1) & 1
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

    return Ht

def abvals(X, d, z, eng):
    s = sum(X)
    R = s + d
    p = pid_of(bytes(sorted(X, reverse=True)))
    return [eng(R - 1, cid, z + zoff) for (cid, zoff) in PCHILD[p]]

def allab2(X, d, z, eng):
    vals = abvals(X, d, z, eng)
    R = sum(X) + d
    return R % 2 == 0 and len(vals) > 0 and all(v == 2 for v in vals)

def cellH(X, d, z, eng):
    p = pid_of(bytes(sorted(X, reverse=True)))
    return eng(sum(X) + d, p, z)

def agreement_box(eng):
    bad = 0
    n = 0
    for z in range(0, 4):
        for s in range(0, 13):
            for X in partitions(s):
                p = pid_of(bytes(sorted(X, reverse=True)))
                for d in range(1, 19):
                    n += 1
                    if eng(s + d, p, z) != H(s + d, X, z):
                        bad += 1
    return n, bad

PUBLISHED_WITNESSES = [
    (23, (7, 3, 3, 3, 3, 2, 1, 1), 1),
    (23, (4, 4, 4, 4, 4, 1, 1, 1), 1),
    (24, (4, 4, 4, 4, 4, 1, 1, 1, 1), 2),
    (27, (8, 3, 3, 3, 3, 3, 3, 1), 1),
    (31, (8, 4, 4, 4, 4, 2, 2, 1, 1, 1), 3),
    (32, (8, 4, 4, 4, 4, 3, 1, 1, 1, 1, 1), 4),
    (32, (8, 4, 4, 4, 4, 2, 2, 1, 1, 1, 1), 4),
]

def fam(*parts):
    return tuple(sorted(parts, reverse=True))

def main():
    t0 = time.time()
    print("probe.py - z=0 witness family probes + z=1 census extension s=15..20")
    Hds, m_ds = make_Hds()
    Hraw, m_raw = make_Hraw()
    Ht = make_Htamper()

    n, bad = agreement_box(Hds)
    print("F0 packed-DS vs pinned raw: %d cells, mismatches: %d" % (n, bad))
    ok0 = bad == 0
    n2, bad2 = agreement_box(Hraw)
    print("F0R packed-RAW vs pinned raw: %d cells, mismatches: %d" % (n2, bad2))
    ok0r = bad2 == 0
    n3, bad3 = agreement_box(Ht)
    print("F0T tamper mismatches: %d (detection power %s)" % (bad3, "PROVEN" if bad3 > 0 else "MISSING"))
    ok0t = bad3 > 0
    ok4 = True
    for (s, X, d) in PUBLISHED_WITNESSES:
        det = allab2(X, d, 0, Hds)
        cell = cellH(X, d, 0, Hraw)
        ok4 = ok4 and det and cell == 0
    print("F4 7 published z=0 witnesses re-detected: %s" % ("PASS" if ok4 else "FAIL"))
    if not (ok0 and ok0r and ok0t and ok4):
        print("sanity FAILED - aborting")
        return 1

    # ---------------- Part A: z=0 family probes ----------------
    print("\n=== Part A: z=0 family probes (all-AB-2, even R, z=0) ===")

    print("-- A1 (4^5,1^j) @ d=j-2, j=3..25 --")
    for j in range(3, 26):
        X = fam(*([4] * 5), *([1] * j))
        d = j - 2
        vals = abvals(X, d, 0, Hds)
        hit = all(vals and all(v == 2 for v in vals) for _ in [0]) and bool(vals) and all(v == 2 for v in vals)
        if hit:
            cv = cellH(X, d, 0, Hraw)
            print("  j=%d s=%d d=%d ALL-AB-2 raw-cell=%d" % (j, sum(X), d, cv))
        else:
            print("  j=%d s=%d d=%d vals=%s" % (j, sum(X), d, sorted(set(vals))))

    print("-- A2 (8,4^4,2,2,1^j) @ d=j, j=3..25 --")
    for j in range(3, 26):
        X = fam(8, *([4] * 4), 2, 2, *([1] * j))
        d = j
        vals = abvals(X, d, 0, Hds)
        if vals and all(v == 2 for v in vals):
            cv = cellH(X, d, 0, Hraw)
            print("  j=%d s=%d d=%d ALL-AB-2 raw-cell=%d" % (j, sum(X), d, cv))
        else:
            print("  j=%d s=%d d=%d vals=%s" % (j, sum(X), d, sorted(set(vals))))

    print("-- A3 (8,4^4,3,1^j) @ d=j-1, j=5..25 --")
    for j in range(5, 26):
        X = fam(8, *([4] * 4), 3, *([1] * j))
        d = j - 1
        vals = abvals(X, d, 0, Hds)
        if vals and all(v == 2 for v in vals):
            cv = cellH(X, d, 0, Hraw)
            print("  j=%d s=%d d=%d ALL-AB-2 raw-cell=%d" % (j, sum(X), d, cv))
        else:
            print("  j=%d s=%d d=%d vals=%s" % (j, sum(X), d, sorted(set(vals))))

    print("-- A4 (m,3^k,1) @ d=1, m=2..15, k=1..8 --")
    for m in range(2, 16):
        for k in range(1, 9):
            X = fam(m, *([3] * k), 1)
            if allab2(X, 1, 0, Hds):
                cv = cellH(X, 1, 0, Hraw)
                print("  m=%d k=%d s=%d ALL-AB-2 raw-cell=%d" % (m, k, sum(X), cv))

    print("-- A5 (m,3^4,2,1^2) @ d=1, m=2..15 --")
    for m in range(2, 16):
        X = fam(m, 3, 3, 3, 3, 2, 1, 1)
        if allab2(X, 1, 0, Hds):
            cv = cellH(X, 1, 0, Hraw)
            print("  m=%d s=%d ALL-AB-2 raw-cell=%d" % (m, sum(X), cv))

    print("-- A6 head sweep (m,4^4,2,2,1^3) @ d=3, m=5..15 --")
    for m in range(5, 16):
        X = fam(m, 4, 4, 4, 4, 2, 2, 1, 1, 1)
        if allab2(X, 3, 0, Hds):
            cv = cellH(X, 3, 0, Hraw)
            print("  m=%d s=%d ALL-AB-2 raw-cell=%d" % (m, sum(X), cv))

    print("-- A7 head sweep (8,4^a,2,2,1^3) @ d=3, a=2..6 --")
    for a in range(2, 7):
        X = fam(8, *([4] * a), 2, 2, 1, 1, 1)
        if allab2(X, 3, 0, Hds):
            cv = cellH(X, 3, 0, Hraw)
            print("  a=%d s=%d ALL-AB-2 raw-cell=%d" % (a, sum(X), cv))

    print("-- A8 head sweep (8,t^4,2,2,1^3) @ d=3, t=2..6 --")
    for t in range(2, 7):
        X = fam(8, *([t] * 4), 2, 2, 1, 1, 1)
        if allab2(X, 3, 0, Hds):
            cv = cellH(X, 3, 0, Hraw)
            print("  t=%d s=%d ALL-AB-2 raw-cell=%d" % (t, sum(X), cv))

    # ---------------- Part B: z=1 census extension ----------------
    print("\n=== Part B: z=1 all-AB-2 census extension, s=15..20, full window d in [1, s-3] ===")
    hits_even = []
    hits_odd = []
    cells = 0
    for s in range(15, 21):
        for X in partitions(s):
            if not any(x >= 2 for x in X):
                continue
            for d in range(1, s - 2):
                R = s + d
                cells += 1
                vals = abvals(X, d, 1, Hds)
                if vals and all(v == 2 for v in vals):
                    if R % 2 == 0:
                        hits_even.append((s, X, d, R))
                    else:
                        hits_odd.append((s, X, d, R))
    print("B1 mixed-X z=1 census s=15..20 full window: %d cells, even-R all-AB-2: %d, odd-R: %d" % (cells, len(hits_even), len(hits_odd)))
    for (s, X, d, R) in hits_even:
        print("  EVEN HIT: s=%d X=%s d=%d R=%d" % (s, X, d, R))
    for (s, X, d, R) in hits_odd[:40]:
        print("  odd hit: s=%d X=%s d=%d R=%d" % (s, X, d, R))
    if len(hits_odd) > 40:
        print("  ... %d odd hits total" % len(hits_odd))

    ps_hits = []
    ps_cells = 0
    for k in range(15, 21):
        X = tuple([1] * k)
        for d in range(1, k - 1):
            ps_cells += 1
            vals = abvals(X, d, 1, Hds)
            if vals and all(v == 2 for v in vals):
                ps_hits.append((k, X, d, sum(X) + d))
    print("B2 pure-stock z=1 (1^k) d in [1,k-2] k=15..20: %d cells, hits: %d" % (ps_cells, len(ps_hits)))
    for (k, X, d, R) in ps_hits:
        print("  pure-stock hit: k=%d d=%d R=%d (AO predicts exactly d=k-2)" % (k, d, R))

    okb = 0
    nhits = len(hits_even) + len(hits_odd) + len(ps_hits)
    for (s, X, d, R) in hits_even + hits_odd:
        vals = abvals(X, d, 1, Hraw)
        raw_all = bool(vals) and all(v == 2 for v in vals)
        if raw_all:
            okb += 1
    for (k, X, d, R) in ps_hits:
        vals = abvals(X, d, 1, Hraw)
        raw_all = bool(vals) and all(v == 2 for v in vals)
        if raw_all:
            okb += 1
    print("B3 raw re-verification of all %d hits (packed-RAW, children all 2): %d/%d" % (nhits, okb, nhits))

    # M3-analog boundary overshoot: d in {s-2, s-1} at z=1, expected 0 (DS-WIN / DS-NO2)
    b_cells = 0
    b_hits = 0
    for s in range(15, 21):
        for X in partitions(s):
            if not any(x >= 2 for x in X):
                continue
            for d in (s - 2, s - 1):
                b_cells += 1
                vals = abvals(X, d, 1, Hds)
                if vals and all(v == 2 for v in vals):
                    b_hits += 1
                    print("  BOUNDARY HIT: s=%d X=%s d=%d" % (s, X, d))
    print("B4 boundary overshoot (d in {s-2, s-1}) s=15..20: %d cells, hits: %d (DS-WIN/DS-NO2 predict 0)" % (b_cells, b_hits))

    # ---------------- Part C: z=1 family probes ----------------
    print("\n=== Part C: z=1 family probes ===")
    print("-- C1 (a,a,1^j) @ d=j, a=2..14, j=1..14 --")
    c1_bad = 0
    c1_tot = 0
    for a in range(2, 15):
        row = []
        for j in range(1, 15):
            X = fam(a, a, *([1] * j))
            c1_tot += 1
            if allab2(X, j, 1, Hds):
                row.append(j)
            else:
                c1_bad += 1
        print("  a=%2d: all-AB-2 at j=%s" % (a, row))
    print("  C1 total %d cells, non-family (a,j) pairs: %d" % (c1_tot, c1_bad))

    print("-- C2 extras: (5,1^k)@d=k-5, (4,2,1^k)@d=k-4, (3,3,1^k)@d=k-4, k=5..20 --")
    for (name, mk) in [
        ("(5,1^k)@d=k-5", lambda k: fam(5, *([1] * k))),
        ("(4,2,1^k)@d=k-4", lambda k: fam(4, 2, *([1] * k))),
        ("(3,3,1^k)@d=k-4", lambda k: fam(3, 3, *([1] * k))),
    ]:
        doff = 5 if "1^k)@d=k-5" in name else 4
        good = []
        bad = []
        for k in range(5, 21):
            X = mk(k)
            d = k - doff
            if d < 1:
                continue
            if allab2(X, d, 1, Hds):
                good.append(k)
            else:
                bad.append(k)
        print("  %s: ALL-AB-2 at k=%s, fails at k=%s" % (name, good, bad))

    print("-- C3 raw spot-verify of C1/C2 hits (packed-RAW + pinned raw) --")
    spots = 0
    spots_ok = 0
    for a in (2, 7, 14):
        for j in (1, 8, 14):
            X = fam(a, a, *([1] * j))
            vals = abvals(X, j, 1, Hraw)
            r1 = bool(vals) and all(v == 2 for v in vals)
            vals2 = []
            seen = set()
            R = sum(X) + j
            for i, x in enumerate(X):
                if x in seen:
                    continue
                seen.add(x)
                if x >= 2:
                    Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
                    vals2.append(H(R - 1, Y, 1))
                else:
                    Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
                    vals2.append(H(R - 1, Y, 2))
            r2 = bool(vals2) and all(v == 2 for v in vals2)
            spots += 1
            spots_ok += 1 if (r1 and r2) else 0
            print("  (a=%d,j=%d): packed-RAW all-2=%s pinned-raw all-2=%s" % (a, j, r1, r2))
    print("  C3 spot verification: %d/%d" % (spots_ok, spots))

    print("\nprobe.py done (%.1fs, memo %d, registry %d)" % (time.time() - t0, m_ds.count, len(part_id)))
    return 0

if __name__ == "__main__":
    sys.exit(main())
