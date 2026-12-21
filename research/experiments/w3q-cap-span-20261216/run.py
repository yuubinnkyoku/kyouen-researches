"""Round 121 driver: the Rank Lemma, the span census, and the facet-intersection
histogram that separates the cap complex from the collinearity complex.

Every board is rebuilt from its form, from scratch, and every published number is a
gate, not an input.
"""
import hashlib
from math import comb
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capspan as CS

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(OUT, exist_ok=True)

EXPECTED_SPECTRUM = {
    "doily": [15, 60, 80, 30, 6],
    "GQ(2,4)": [27, 216, 720, 1080, 648, 72],
    "W(3,3)": [40, 540, 3240, 9450, 13824, 10080, 2880],
    "H(3,4)": [45, 720, 5280, 19080, 34200, 29280, 11520, 1800, 200],
}
EXPECTED_MAXCAPS = {"doily": 6, "GQ(2,4)": 72, "W(3,3)": 2880, "H(3,4)": 200}
EXPECTED_LINES = {"doily": 15, "GQ(2,4)": 45, "W(3,3)": 40, "H(3,4)": 27}
PARAMS = {"doily": (2, 2), "GQ(2,4)": (2, 4), "W(3,3)": (3, 3), "H(3,4)": (4, 2)}
SYMPLECTIC_BOARDS = {"doily", "W(3,3)"}

GATES = []


def gate(name, ok, detail=""):
    GATES.append({"name": name, "ok": bool(ok), "detail": detail})
    return ok


def build_boards():
    out = {}
    out["doily"] = CS.build_space(CS.SYMPLECTIC, CS.Prime(2))
    out["W(3,3)"] = CS.build_space(CS.SYMPLECTIC, CS.Prime(3))
    f4 = CS.GF4()
    h = CS.build_space(CS.HERMITIAN, f4)
    out["H(3,4)"] = h
    out["GQ(2,4)"] = CS.dual_board(h, f4)
    return out


def board_lines(board, name):
    """Lines of the board as bitmasks: from the form, else maximal (s+1)-cliques."""
    if board["lines"]:
        return [sum(1 << i for i in L) for L in board["lines"]]
    # dual board: lines are the (s+1)-cliques of the collinearity graph
    s = PARAMS[name][0]
    col = board["collinear"]
    n = len(board["points"])
    out = set()
    for v in range(n):
        cand = col[v] & ~((1 << (v + 1)) - 1)
        stack = [(v, cand, (1 << v))]
        while stack:
            mask, c, _ = stack.pop()
            if bin(mask).count("1") == s + 1:
                out.add(mask)
                continue
            cc = c
            while cc:
                low = cc & -cc
                cc ^= low
                w = low.bit_length() - 1
                stack.append((mask | low, cc & col[w], mask))
    return sorted(out)


def cap_candidates(noncollinear, mask, full):
    cands = full
    m = mask
    while m:
        low = m & -m
        m ^= low
        cands &= noncollinear[low.bit_length() - 1]
    return cands


def fibre_check(b, name, caps):
    """Caps spanning a 3-space with 1-dimensional radical, against the naive count.

    The 3-spaces with 1-dimensional radical are the tangent hyperplanes U = p^perp
    (K1643 定理 A(1)); note U = L^perp for a LINE L is the line itself, because a
    totally isotropic 2-space is its own perp.  Cutting U into fibres over
    PG(U/rad U) = PG(1,q) suggests C(q+1,k) q^k caps per hyperplane, but a fibre pick
    need not contain the radical, so its span can be a 2-dimensional complement.
    """
    f = b["field"]
    kind = b["kind"]
    pts = b["points"]
    n = len(pts)
    q = PARAMS[name][0]
    full = (1 << n) - 1
    spans = {}
    for size in caps:
        if size < 2:
            continue
        for m in caps[size]:
            key = CS.rref(f, [pts[i] for i in range(n) if m >> i & 1])
            spans.setdefault(key, {}).setdefault(size, 0)
            spans[key][size] += 1
    actual = {}
    checked = 0
    for p in range(n):
        v = pts[p]
        U = full
        for j in range(n):
            if CS.bilinear(kind, f, v, pts[j]) != 0:
                U &= ~(1 << j)
        if bin(U).count("1") != (q * q + q + 1):
            continue
        checked += 1
        key = CS.rref(f, [pts[i] for i in range(n) if U >> i & 1])
        for k, v in spans.get(key, {}).items():
            actual[k] = actual.get(k, 0) + v
    naive = {k: comb(q + 1, k) * q ** k for k in range(2, q + 2)}
    return {
        "three_spaces_checked": checked,
        "naive_per_three_space": {str(k): v for k, v in naive.items()},
        "actual_total": {str(k): v for k, v in sorted(actual.items())},
        "actual_per_three_space": {str(k): v // checked for k, v in sorted(actual.items())},
        "naive_total": {str(k): v * checked for k, v in naive.items()},
    }


def main():
    t0 = time.time()
    boards = build_boards()
    report = {"artifact": {}, "boards": {}, "gates": GATES, "lemma": {}, "census": {}}

    for name in ["doily", "GQ(2,4)", "W(3,3)", "H(3,4)"]:
        b = boards[name]
        n = len(b["points"])
        full = (1 << n) - 1
        kind = b["kind"]
        f = b["field"]
        caps = CS.enumerate_caps(b["noncollinear"], n)
        spec = [len(caps.get(k, [])) for k in range(1, len(EXPECTED_SPECTRUM[name]) + 1)]
        gate("%s/spectrum" % name, spec == EXPECTED_SPECTRUM[name], str(spec))
        lines = board_lines(b, name)
        gate("%s/line_count" % name, len(lines) == EXPECTED_LINES[name], str(len(lines)))
        total = sum(spec)
        exp_total = sum(EXPECTED_SPECTRUM[name])
        gate("%s/face_total" % name, total == exp_total, "%d" % total)

        # --- maximal caps
        maxcaps = []
        for size in sorted(caps, reverse=True):
            for m in caps[size]:
                if cap_candidates(b["noncollinear"], m, full) == 0:
                    maxcaps.append(m)
        gate(
            "%s/maximum_cap_count" % name,
            len(caps[max(caps)]) == EXPECTED_MAXCAPS[name],
            "%d" % len(caps[max(caps)]),
        )

        # --- Rank Lemma: rank G_S = dim span - dim rad, for every cap
        bad_rank = 0
        corollary_violations = []
        census = {}
        q = PARAMS[name][0]
        has_form = kind != "dual"
        if has_form:
            for size in sorted(caps):
                if size == 0:
                    continue
                for m in caps[size]:
                    gr = CS.gram_rank(f, b["points"], m, kind)
                    dim_u, dim_rad, r = CS.span_data(f, b["points"], m, kind)
                    if gr != r:
                        bad_rank += 1
                    key = "%dx%d" % (dim_u, dim_u - dim_rad)
                    census.setdefault(key, {}).setdefault(size, 0)
                    census[key][size] += 1
                    if name in SYMPLECTIC_BOARDS and size >= q + 2 and dim_u != 4:
                        corollary_violations.append((size, dim_u))
            report["census"][name] = census
            gate("%s/rank_lemma" % name, bad_rank == 0, "violations=%d" % bad_rank)
            gate("%s/gram_rank_even_or_odd_note" % name, True, "see census")
        if name in SYMPLECTIC_BOARDS:
            gate("%s/full_span_corollary" % name, not corollary_violations, "violations=%d" % len(corollary_violations))

        # --- facet intersections
        hist_caps = CS.hist_pairs(maxcaps, n)
        hist_lines = CS.hist_pairs(lines, n)
        deep = sum(v for k, v in hist_caps.items() if k >= 2)
        gate("%s/lines_meet_at_most_one_point" % name, set(hist_lines) <= {0, 1}, str(sorted(hist_lines)))
        # --- external gates: round 119 (K2502) already published these numbers.
        # They are gates here precisely because this round rebuilds the boards from
        # the forms instead of reusing that engine.
        K2502_MAXCAPS = {"doily": 26, "GQ(2,4)": 288, "W(3,3)": 2970, "H(3,4)": 4736}
        K2502_DEFECT = {"doily": 2, "GQ(2,4)": 4, "W(3,3)": 6, "H(3,4)": 6}
        K2502_DEEP = {"doily": 60, "GQ(2,4)": 11520, "W(3,3)": 1438560, "H(3,4)": 3247440}
        gate("%s/K2502_maxcaps" % name, len(maxcaps) == K2502_MAXCAPS[name], str(len(maxcaps)))
        gate("%s/K2502_defect" % name, max(hist_caps) == K2502_DEFECT[name], str(max(hist_caps)))
        gate("%s/K2502_deep" % name, deep == K2502_DEEP[name], str(deep))
        gate("%s/K2502_linear" % name, set(hist_lines) <= {0, 1}, str(sorted(hist_lines)))

        # --- the fibre trap: how many caps actually have span exactly a 3-space?
        if name in SYMPLECTIC_BOARDS:
            report.setdefault("fibre", {})[name] = fibre_check(b, name, caps)

        report["boards"][name] = {
            "points": n,
            "lines": len(lines),
            "params": PARAMS[name],
            "kind": kind,
            "spectrum": spec,
            "total_faces": total,
            "maximal_caps": len(maxcaps),
            "maximum_caps": len(caps[max(caps)]),
            "maximal_cap_size": max(caps),
            "facet_intersection_caps": {str(k): v for k, v in sorted(hist_caps.items())},
            "facet_intersection_lines": {str(k): v for k, v in sorted(hist_lines.items())},
            "facet_pairs_caps": len(maxcaps) * (len(maxcaps) - 1) // 2,
            "facet_pairs_lines": len(lines) * (len(lines) - 1) // 2,
            "cap_pairs_meeting_in_two_or_more": deep,
        }
        print(name, json.dumps(report["boards"][name], sort_keys=True), flush=True)

    ok = all(g["ok"] for g in GATES)
    report["ok"] = ok
    report["seconds"] = round(time.time() - t0, 2)
    # digest over everything except the volatile fields, so a rerun reproduces it
    stable = {k: v for k, v in report.items() if k not in ("seconds", "artifact")}
    report["artifact"]["sha256"] = hashlib.sha256(
        json.dumps(stable, sort_keys=True).encode()
    ).hexdigest()
    with open(os.path.join(OUT, "capspan.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("gates", len(GATES), "failed", sum(1 for g in GATES if not g["ok"]), flush=True)
    for g in GATES:
        if not g["ok"]:
            print("FAIL", g["name"], g["detail"], flush=True)
    print("OK" if ok else "NOT OK", report["seconds"], flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
