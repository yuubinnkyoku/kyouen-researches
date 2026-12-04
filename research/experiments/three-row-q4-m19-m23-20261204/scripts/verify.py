#!/usr/bin/env python3
# verify.py — independent from-scratch verifier for 3 x m q=4 maximal safe configurations.
# Rule set (matches the kyouen game fixed-width lane):
#   board: 3 rows x m columns of integer lattice points
#   row capacity: at most 3 stones per row (full row = 3 stones, no move there)
#   safe: no 4 stones concyclic or collinear (lifted 4x4 integer determinant != 0)
#   maximal safe: safe, and every empty cell of a non-full row completes a
#                 circle/line with some 3 stones of the configuration
# Verification is exact integer arithmetic; no floats, no shared code with run_m.js.
import json, sys, itertools, os

def det4(p0, p1, p2, p3):
    # lifted rows: (x, y, x^2 + y^2); coplanarity of lifted points <=> concyclic or collinear
    rows = []
    for (x, y) in (p0, p1, p2, p3):
        rows.append((x, y, x * x + y * y))
    def det3(r0, r1, r2):
        return (r0[0] * (r1[1] * r2[2] - r1[2] * r2[1])
                - r0[1] * (r1[0] * r2[2] - r1[2] * r2[0])
                + r0[2] * (r1[0] * r2[1] - r1[1] * r2[0]))
    return (-det3(rows[1], rows[2], rows[3])
            + det3(rows[0], rows[2], rows[3])
            - det3(rows[0], rows[1], rows[3])
            + det3(rows[0], rows[1], rows[2]))

def verify_witness(m, rows, verbose_name=""):
    """rows: list of 3 lists of x-coordinates (row y = 0,1,2). Returns (ok, reason)."""
    if len(rows) != 3:
        return False, "not 3 rows"
    for r, xs in enumerate(rows):
        if len(set(xs)) != len(xs):
            return False, f"duplicate x in row {r}"
        if len(xs) > 3:
            return False, f"row {r} exceeds capacity 3"
        for x in xs:
            if not (0 <= x < m):
                return False, f"x={x} out of range [0,{m})"
    pts = [(x, r) for r, xs in enumerate(rows) for x in xs]
    s = len(pts)
    if s == 0:
        return False, "empty"
    # safety: all 4-subsets det != 0
    for quad in itertools.combinations(pts, 4):
        if det4(*quad) == 0:
            return False, f"unsafe: concyclic/collinear 4-set {quad}"
    # maximality: every empty cell of a non-full row is covered by some triple
    for r, xs in enumerate(rows):
        if len(xs) == 3:
            continue
        occupied = set(xs)
        for x in range(m):
            if x in occupied:
                continue
            cand = (x, r)
            covered = False
            for trip in itertools.combinations(pts, 3):
                if det4(trip[0], trip[1], trip[2], cand) == 0:
                    covered = True
                    break
            if not covered:
                return False, f"not maximal: cell {cand} uncovered"
    return True, "ok"

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    full_verify_ms = set(range(1, 24))  # verify ALL witnesses for these m
    sample_per_size = 25                # for other m, verify first samples per size
    total_checked = 0
    failures = 0
    for m in range(1, 24):
        path = os.path.join(base, f"out_m{m}.json")
        if not os.path.exists(path):
            print(f"m={m}: MISSING output file, skipped")
            continue
        with open(path) as f:
            d = json.load(f)
        counts = {int(k): v for k, v in d["counts"].items()}
        wit = d.get("witnesses", {})
        n_wit = sum(len(v) for v in wit.values())
        checked_here = 0
        for size_str, ws in wit.items():
            size = int(size_str)
            if m in full_verify_ms:
                sel, note = ws, "ALL"
            else:
                sel, note = ws[:sample_per_size], f"first{len(ws[:sample_per_size])}"
            for w in sel:
                ok, reason = verify_witness(m, w)
                total_checked += 1
                checked_here += 1
                if not ok:
                    failures += 1
                    print(f"FAIL m={m} size={size} witness={w}: {reason}")
        # consistency: witness list either equals the count, or is capped at WCAP=2000
        WCAP = 2000
        for size_str, ws in wit.items():
            size = int(size_str)
            cnt = counts.get(size, 0)
            if len(ws) == cnt:
                continue
            if len(ws) == WCAP and cnt > WCAP:
                print(f"  m={m} size={size}: witness list capped at {WCAP} (count {cnt}) — sampled verification only")
            else:
                failures += 1
                print(f"FAIL m={m} size={size}: witness list len {len(ws)} != count {cnt}")
        print(f"m={m}: counts={ {k: counts[k] for k in sorted(counts) if counts[k] } } witnesses={n_wit} verified={checked_here} ({note if m in full_verify_ms else 'sampled'})")
    print(f"\nTOTAL witnesses verified: {total_checked}, failures: {failures}")
    if failures == 0 and total_checked > 0:
        print("VERIFICATION: ALL PASS")
        return 0
    return 1

if __name__ == "__main__":
    sys.exit(main())