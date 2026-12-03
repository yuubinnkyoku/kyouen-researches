#!/usr/bin/env python3
"""Direct-recursion spot checks for the W_24 s-parameter game.

For a selection of safe positions (all sizes, several constructions) the
Grundy value is computed from scratch by a memoised recursive mex over the
literal rule "S is safe iff |S intersect B| <= s for every octad B".
The values are compared with

  * the independently written C engine (verify_w24.exe, probe mode), and
  * the PROBE lines stored in the original evidence files
    ../../design-kyouen-witt-20261125/output/grundy_w24_s{1..7}.txt.

Run:  python spotcheck.py
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(
    HERE, "..", "..", "design-kyouen-witt-20261125", "output"))
BOARD = os.path.join(OUT, "board_w24.txt")
EXE = os.path.join(HERE, "verify_w24.exe")

N = 24
FULL = (1 << N) - 1


def load_blocks():
    with open(BOARD) as f:
        n, b = map(int, f.readline().split())
        assert n == N and b == 759
        blocks = []
        for line in f:
            vals = list(map(int, line.split()))
            assert vals[0] == 8 and len(vals) == 9
            m = 0
            for p in vals[1:]:
                assert 0 <= p < N and not (m >> p) & 1
                m |= 1 << p
            blocks.append(m)
    return blocks


def is_safe(mask, s, blocks):
    return all((mask & bm).bit_count() <= s for bm in blocks)


def grundy(mask, s, blocks, memo):
    """Grundy value by direct recursive mex (literal game definition)."""
    if mask in memo:
        return memo[mask]
    # p is illegal iff some octad already contains s points of mask and p
    illegal = 0
    for bm in blocks:
        if (mask & bm).bit_count() >= s:
            illegal |= bm
    legal = FULL & ~mask & ~illegal
    vals = set()
    m = legal
    while m:
        low = m & -m
        p = low.bit_length() - 1
        m &= m - 1
        vals.add(grundy(mask | low, s, blocks, memo))
    g = 0
    while g in vals:
        g += 1
    memo[mask] = g
    return g


def find_dodecad(blocks):
    """Symmetric difference of two octads meeting in 2 points (a dodecad)."""
    for i in range(len(blocks)):
        a = blocks[i]
        for j in range(i + 1, len(blocks)):
            b = blocks[j]
            if (a & b).bit_count() == 2:
                d = a ^ b
                assert d.bit_count() == 12
                return d
    raise RuntimeError("no octad pair with intersection 2")


def mask_of(points):
    m = 0
    for p in points:
        m |= 1 << p
    return m


def first_k_submask(mask, k):
    pts = [p for p in range(N) if (mask >> p) & 1][:k]
    return mask_of(pts)


def build_probes(blocks, dodecad):
    """Return {s: [mask, ...]} with only safe masks."""
    dpts = sorted(p for p in range(N) if (dodecad >> p) & 1)
    outside = [p for p in range(N) if not (dodecad >> p) & 1]

    # a 6-subset of the dodecad that is not contained in an octad (s=5 safe)
    six_safe = None
    for comb in __import__("itertools").combinations(dpts, 6):
        m = mask_of(comb)
        if is_safe(m, 5, blocks):
            six_safe = m
            break
    assert six_safe is not None

    prefix = lambda k: (1 << k) - 1  # points 0..k-1

    probes = {
        1: [0, prefix(1)],
        2: [0, prefix(1), prefix(2)],
        3: [0, prefix(1), prefix(2), prefix(3),
            mask_of([0, 5, 10])],
        4: [0, prefix(1), prefix(2), prefix(3), prefix(4),
            mask_of([1, 4, 9, 15])],
        5: [0, prefix(1), prefix(2), prefix(3), prefix(5),
            first_k_submask(dodecad, 5), six_safe],
        6: [0, prefix(1), prefix(2), prefix(3), prefix(6),
            first_k_submask(dodecad, 6), first_k_submask(dodecad, 8),
            first_k_submask(dodecad, 10), dodecad],
        7: [0, prefix(1), prefix(2), prefix(3), prefix(6), prefix(7),
            first_k_submask(dodecad, 8), first_k_submask(dodecad, 9),
            first_k_submask(dodecad, 10), first_k_submask(dodecad, 11),
            dodecad, dodecad | (1 << outside[0])],
    }
    out = {}
    for s, masks in probes.items():
        keep = []
        for m in masks:
            if m in keep:
                continue
            if is_safe(m, s, blocks):
                keep.append(m)
            else:
                print("  (skipping unsafe probe s=%d mask=%d)" % (s, m))
        out[s] = keep
    return out, six_safe


def parse_stored_probes(path):
    d = {}
    with open(path) as f:
        for line in f:
            t = line.split()
            if t and t[0] == "PROBE":
                d["masks 1,3,7"] = [int(x) for x in t[1:]]
            elif t and t[0] == "PROBE_CHILDREN":
                d.setdefault("children", {})[int(t[1])] = int(t[2])
    return d


def main():
    blocks = load_blocks()
    dodecad = find_dodecad(blocks)
    probes, six_safe = build_probes(blocks, dodecad)
    print("dodecad = {%s}" % ",".join(
        str(p) for p in range(N) if (dodecad >> p) & 1))
    print("s=5 safe 6-subset = {%s}" % ",".join(
        str(p) for p in range(N) if (six_safe >> p) & 1))
    print()

    fails = 0
    total = 0
    for s in sorted(probes):
        masks = probes[s]
        # ---- direct recursive values ----
        memo = {}
        py = {}
        for m in masks:
            py[m] = grundy(m, s, blocks, memo)

        # ---- C engine probe run ----
        pfile = os.path.join(HERE, "probes_s%d.txt" % s)
        with open(pfile, "w") as f:
            f.write("%d\n" % len(masks))
            for m in masks:
                f.write("%d\n" % m)
        proc = subprocess.run([EXE, BOARD, str(s), pfile],
                              capture_output=True, text=True)
        if proc.returncode != 0:
            print("FAIL s=%d: C probe run failed: %s" % (s, proc.stderr.strip()))
            fails += 1
            continue
        cv = {}
        for line in proc.stdout.splitlines():
            t = line.split()
            if t and t[0] == "PROBE":
                cv[int(t[1])] = int(t[2])

        # ---- stored engine PROBE line ----
        stored = parse_stored_probes(
            os.path.join(OUT, "grundy_w24_s%d.txt" % s))
        sp = stored.get("masks 1,3,7", [])

        print("s=%d  (%d probes, recursion memo size %d)" %
              (s, len(masks), len(memo)))
        for m in masks:
            size = m.bit_count()
            ok_c = (cv.get(m) == py[m])
            total += 1
            if not ok_c:
                fails += 1
            extra = ""
            if size in (0, 1, 2, 3):
                idx = {1: 0, 3: 1, 7: 2}.get(m)
                if idx is not None and idx < len(sp) and sp[idx] != -1:
                    ok_s = (sp[idx] == py[m])
                    extra = "  claimed=%d %s" % (
                        sp[idx], "OK" if ok_s else "MISMATCH")
                    if not ok_s:
                        fails += 1
            print("   mask=%-8d size=%2d py=%d c=%s%s" %
                  (m, size, py[m], cv.get(m), extra))
        # special: the engine's PROBE_CHILDREN line for mask 7 (s=3)
        if s == 3:
            kids = {}
            ill = 0
            for bm in blocks:
                if (7 & bm).bit_count() >= s:
                    ill |= bm
            legal = FULL & ~7 & ~ill
            m = legal
            nkids = 0
            while m:
                low = m & -m
                m &= m - 1
                g = grundy(7 | low, s, blocks, memo)
                kids[g] = kids.get(g, 0) + 1
                nkids += 1
            got = stored.get("children", {}).get(0)
            ok = (nkids == 21 and got == 21 and set(kids) == {0})
            print("   mask=7 children: %d moves, values %s; "
                  "claimed PROBE_CHILDREN 0 21 %s" %
                  (nkids, kids, "OK" if ok else "MISMATCH"))
            if not ok:
                fails += 1
        print()

    print("probes checked: %d, failures: %d" % (total, fails))
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
