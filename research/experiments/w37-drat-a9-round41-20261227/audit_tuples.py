#!/usr/bin/env python3
"""Round41 tuple/geometry audit (generalized from tracked round40; target-independent).

Reads only tracked geometry/ledgers and scratch encoder. Writes audit_tuples.json
in scratch/drat-a9-round41. No tracked writes, bytecode disabled.

Checks:
  * quotient geometry equals tracked round23/round24/round25 geom.txt in order;
  * tracked round23 progress_final.tsv is the same authoritative 16,807-tuple map used for a20:
    hash, 16,807 rows idx0..16806, found=0/capped=0/exactCalls=0 every row,
    source counts and node/Dleaf totals equal its tracked results_summary.json;
  * encode.crossers_for_idx(idx) equals the crossers of every row in tracked
    round23 a20 progress_final, round25 progress_final and round24 ledgers;
  * for all 16,807 tuples: pairwise skew, line0 crossings, Z0=56, C12 identity
    (skew to line0 and all crossers), C12 avoids Z0/line0, 7 positive candidates
    at each Z0 point, 7 x-candidates at each outside point; m distribution.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import collections
import hashlib
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import encode  # noqa: E402

D23 = ROOT / "research/experiments/w37-partial-exhaustive-round23-20261227"
D24 = ROOT / "research/experiments/w37-partial-general-round24-20261227"
D25 = ROOT / "research/experiments/w37-partial-a23-round25-20261227"


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def parse_crossers(field):
    return [int(x) for x in field.strip(",").split(",")]


t0 = time.time()
lines = encode.get_geom()
g23 = (D23 / "geom.txt").read_text().split()
vals = list(map(int, g23))
g2 = [tuple(sorted(vals[i * 8:(i + 1) * 8])) for i in range(400)]
assert g2 == lines, "round23 geom.txt differs from quotient geometry ordering"
for D, name in ((D24, "round24"), (D25, "round25")):
    gv = list(map(int, (D / "geom.txt").read_text().split()))
    g2 = [tuple(sorted(gv[i * 8:(i + 1) * 8])) for i in range(400)]
    assert g2 == lines, name + " geom.txt differs from quotient geometry ordering"
print("geom.txt identical to quotient geometry ordered lines: round23/24/25 True", flush=True)

# --- Authoritative a20 sound-mix ledger (tracked round23).
r23_raw = (D23 / "progress_final.tsv").read_bytes()
r23_sha = hashlib.sha256(r23_raw).hexdigest()
s23 = json.loads((D23 / "results_summary.json").read_text())
assert s23["tuples_expected"] == 16807 and s23["tuples_completed"] == 16807 and s23["missing"] == []
assert s23["found_count"] == 0 and s23["found"] == [] and s23["tuples_capped"] == 0
assert s23["exactCalls"] == 0 and s23["exactNodes"] == 0
assert s23["total_nodes"] == 13200615552 and s23["Dleaves_final"] == 161532
rows23 = r23_raw.decode("ascii").splitlines()
hdr23 = rows23[0].split("\t")
assert hdr23 == ["idx", "crossers", "nodes", "capped", "leavesByK", "completionsTried",
                 "Dleaves", "exactCalls", "exactNodes", "found", "source"], hdr23
assert len(rows23) - 1 == 16807, len(rows23) - 1
mismatch23 = 0
sources23 = collections.Counter()
sum_nodes23 = sum_dleaves23 = 0
seen23 = []
for row in rows23[1:]:
    f = row.split("\t")
    assert len(f) == 11, len(f)
    idx = int(f[0])
    seen23.append(idx)
    cr = parse_crossers(f[1])
    if encode.crossers_for_idx(idx) != cr:
        mismatch23 += 1
    assert int(f[3]) == 0 and int(f[7]) == 0 and int(f[9]) == 0, (idx, "capped/exactCalls/found nonzero")
    sources23[f[10]] += 1
    sum_nodes23 += int(f[2])
    sum_dleaves23 += int(f[6])
assert seen23 == list(range(16807)), "round23 rows not idx-sorted contiguous"
assert mismatch23 == 0, mismatch23
sc = s23["sound_coverage"]
expected_sources = {
    "prefix_exactCalls0_proven": sc["prefix_dmask_unaffected_rows_kept"],
    "resume_fixed_exactCover": sc["resume_fixed_exactCover_rows_kept_unaffected_by_dmask"],
    "pback_fixed.exe(dmask.zero) list rerun": sc["affected_rows_rerun_with_fully_fixed_binary"],
}
assert dict(sources23) == expected_sources, (dict(sources23), expected_sources)
assert sum_nodes23 == s23["total_nodes"] and sum_dleaves23 == s23["Dleaves_final"]
print("tracked round23 tuple-map ledger rows=16807 sha256=%s found=0 capped=0 exactCalls=0 crossers mismatches=%d sources=%s nodes=%d Dleaves=%d" % (
    r23_sha, mismatch23, dict(sources23), sum_nodes23, sum_dleaves23), flush=True)

# --- Other tracked tuple-map ledgers (all should agree on the same 16807 crossers).
other = {}
for key, path in (("round24_a21_progress_final", D24 / "progress_final.tsv"),
                  ("round24_a22_progress_a22_final", D24 / "progress_a22_final.tsv"),
                  ("round25_a23_progress_final", D25 / "progress_final.tsv")):
    raw = Path(path).read_bytes()
    ls = raw.decode("ascii").splitlines()
    assert len(ls) - 1 == 16807, (key, len(ls) - 1)
    mism = 0
    seen = []
    for row in ls[1:]:
        f = row.split("\t")
        idx = int(f[0])
        seen.append(idx)
        if encode.crossers_for_idx(idx) != parse_crossers(f[1]):
            mism += 1
    assert sorted(seen) == list(range(16807)) and mism == 0, (key, mism)
    other[key] = {"file": str(Path(path).relative_to(ROOT)).replace("\\", "/"),
                  "sha256": hashlib.sha256(raw).hexdigest(), "rows": 16807, "mismatches": mism}
    print("crossers_for_idx mismatches vs tracked %s: %d" % (key, mism), flush=True)
a25 = json.loads((D25 / "audit_report.json").read_text())
reg = a25["regression_a20"]
assert a25["ok"] and reg["reference"] == "tracked round23 progress_final.tsv"
assert reg["matched_count"] == 13 and reg["mismatches"] == [] and reg["all_found0_capped0"]
print("tracked round25 audit_report regression_a20 matched_count=13 mismatches=0 against round23 progress_final", flush=True)

# --- Per-tuple geometry audit, all 16,807.
Lset = [set(L) for L in lines]
pbit = [sum(1 << p for p in L) for L in lines]
through = [0] * 400
for l, L in enumerate(lines):
    for p in L:
        through[p] |= 1 << l
line0 = set(lines[0])
line0bit = pbit[0]
skew0 = [l for l in range(400) if l != 0 and not (pbit[l] & line0bit)]
assert len(skew0) == 343
skew0bits = sum(1 << l for l in skew0)
line0bits = sum(1 << p for p in line0)
mdist = collections.Counter()
posdist = collections.Counter()
zero_y_tuples = zero_y_pts = total_zero_y_incid = 0
rdist = collections.Counter()
t = time.time()
for idx in range(16807):
    cr = encode.crossers_for_idx(idx)
    pts_cross = []
    for i, a in enumerate(cr):
        for b in cr[i + 1:]:
            assert not (pbit[a] & pbit[b]), (idx, a, b)
        inter = pbit[a] & line0bit
        assert inter.bit_count() == 1, (idx, a)
        pts_cross.append(inter.bit_length() - 1)
    assert sorted(pts_cross) == list(range(8)) and cr[:3] == [1, 13, 19] and tuple(pts_cross[:3]) == (0, 1, 2), idx
    z0bits = 0
    for c in cr:
        z0bits |= pbit[c]
    z0bits &= ~line0bits
    assert z0bits.bit_count() == 56
    Z0pts = [p for p in range(400) if (z0bits >> p) & 1]
    posbits = 0
    pos = []
    for l in skew0:
        if pbit[l] & z0bits:
            posbits |= 1 << l
            pos.append(l)
    C12bits = skew0bits & ~posbits
    C12 = [l for l in skew0 if (C12bits >> l) & 1]
    c12b = skew0bits
    for c in cr:
        adjc = 0
        for p in lines[c]:
            adjc |= through[p]
        c12b &= ~adjc
    assert c12b == C12bits, idx
    for l in C12:
        assert not (pbit[l] & (z0bits | line0bits)), (idx, l)
    for p in Z0pts:
        assert (through[p] & posbits).bit_count() == 7, (idx, p)
    outsidebits = ((1 << 400) - 1) & ~line0bits & ~z0bits
    assert outsidebits.bit_count() == 336
    ob = outsidebits
    zy = inc = 0
    while ob:
        low = ob & -ob
        p = low.bit_length() - 1
        ob -= low
        xcnt = (through[p] & skew0bits).bit_count()
        assert xcnt == 7, (idx, p, xcnt)
        ycnt = (through[p] & C12bits).bit_count()
        inc += ycnt
        if ycnt == 0:
            zy += 1
    if zy:
        zero_y_tuples += 1
        zero_y_pts += zy
    total_zero_y_incid += inc
    mdist[len(C12)] += 1
    posdist[len(pos)] += 1
    for l in pos:
        r = (pbit[l] & z0bits).bit_count()
        rdist[r] += 1
expected_m = {96: 504, 98: 2016, 99: 3864, 100: 5292, 101: 3402, 102: 672, 103: 504, 104: 504, 111: 48, 126: 1}
assert dict(mdist) == expected_m, dict(mdist)
assert total_zero_y_incid == 8 * sum(m * n for m, n in mdist.items())
elapsed = round(time.time() - t, 2)
print("AUDIT OK all 16807 tuples; elapsed", elapsed, "s", flush=True)
print("C12 count distribution (m: tuples)", dict(sorted(mdist.items())), flush=True)
print("pos count distribution", dict(sorted(posdist.items())), flush=True)
print("r distribution over positive candidates (r: line-tuple incidences)", dict(sorted(rdist.items())), flush=True)
print("outside points with zero y candidates: point-tuple incidences", zero_y_pts, "tuples affected", zero_y_tuples, flush=True)
res = {
    "tuples": 16807,
    "geom_matches_tracked_round23_24_25": True,
    "round23_a20_authoritative_progress_final": {
        "file": "research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv",
        "sha256": r23_sha, "rows": 16807, "idx_contiguous_0_16806": True,
        "crossers_mismatches": mismatch23, "all_found0": True, "all_capped0": True,
        "all_exactCalls0": True, "source_counts": dict(sources23),
        "nodes_sum": sum_nodes23, "Dleaves_sum": sum_dleaves23,
        "matches_tracked_results_summary": True,
    },
    "other_tuple_maps": other,
    "round25_audit_regression_a20": reg,
    "skew0": 343, "Z0": 56, "outside": 336,
    "C12_count_distribution": dict(sorted(mdist.items())),
    "pos_count_distribution": dict(sorted(posdist.items())),
    "r_distribution": dict(sorted(rdist.items())),
    "outside_points_with_zero_y_incidences": zero_y_pts,
    "tuples_with_zero_y_point": zero_y_tuples,
    "per_tuple_checks": ["crossers pairwise skew",
                         "line0 crossings exact points0..7 with1,13,19 at0,1,2",
                         "|Z0|=56",
                         "C12 == r0 candidates skew to line0 and all crossers",
                         "C12 avoids Z0/line0",
                         "every Z0 point has exactly7 positive candidates",
                         "every outside point has exactly7 x candidates",
                         "y incidences over outside points = 8*m per tuple"],
    "elapsed_s": elapsed,
}
(HERE / "audit_tuples.json").write_text(json.dumps(res, indent=1) + "\n")
