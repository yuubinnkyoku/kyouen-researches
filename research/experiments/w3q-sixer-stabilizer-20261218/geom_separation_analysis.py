#!/usr/bin/env python3
"""Separation analysis of the 36 rational-geometric fingerprints (Q2, 2026-12-22).

Question: which simple statistics of the rational geometry of the 36 smooth
cubic surfaces over F_2 separate the 36 F_2-isomorphism classes, and where do
the residual collisions after (class, aut_order) come from?

Input : output/q2_geometric_fingerprints.json   (36 rows, read only)
Output: output/geom_separation_analysis.json

Run from research/experiments/w3q-sixer-stabilizer-20261218:
    uv run --locked python geom_separation_analysis.py

Deterministic, no network access, and only the output file above is written.
Nothing in the input is modified.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "output" / "q2_geometric_fingerprints.json"
DST = HERE / "output" / "geom_separation_analysis.json"

# Scalar row fields that are not tangent-profile data.  The labels stay in the
# order of the source fields (roughly: points/lines, tritangents, sixers).
BASIC_FIELDS = [
    "n_points",
    "n_lines",
    "n_eckardt",
    "n_tritangents_total",
    "n_tritangents_split",
    "n_tritangents_nonsplit",
    "n_triangles",
    "n_stars",
    "n_sixers",
]

# Keys of the "separation" block already present in the input file, in the
# order in which they appear there.
RECORDED_KEYS = [
    "(n_points,n_lines)",
    "(n_points,n_lines,n_eckardt,n_split,n_nonsplit)",
    "aut_point_action_profile",
    "class_alone",
    "class_and_aut_order",
    "line_incidence_profile",
    "tangent_profile",
    "tangent_profile_plus_class_aut",
]


# ---------------------------------------------------------------------------
# small data-access helpers
# ---------------------------------------------------------------------------
def canonical_profile(row):
    """Canonical multiset: sorted tuple of (nlines, npoints, multiplicity)."""
    return tuple(sorted((int(a), int(b), int(n)) for a, b, n in row["tangent_profile"]))


def type_counts(row):
    """{(nlines, npoints): multiplicity} for the tangent profile of one row."""
    c = Counter()
    for a, b, n in row["tangent_profile"]:
        c[(int(a), int(b))] += int(n)
    return c


def marginal_hist(row, idx):
    """First-coordinate (idx=0, nlines) or second-coordinate (idx=1, npoints)
    marginal histogram of the tangent profile: {value: #points}."""
    c = Counter()
    for a, b, n in row["tangent_profile"]:
        c[int((a, b)[idx])] += int(n)
    return dict(sorted(c.items()))


def jsonable_hist(hist):
    return {str(k): int(v) for k, v in sorted(hist.items())}


def hist_key(row, idx):
    return tuple(sorted(marginal_hist(row, idx).items()))


def profile_key(row):
    return canonical_profile(row)


def aut_action_key(row):
    return json.dumps(row["aut_point_action_profile"], sort_keys=True)


def line_incidence_key(row):
    return json.dumps(row["line_incidence_profile"], sort_keys=True)


def partition_groups(rows, keyfunc):
    """Insertion-ordered {signature: [rep, ...]}."""
    groups = defaultdict(list)
    for row in rows:
        groups[keyfunc(row)].append(row["rep"])
    return groups


def partition_summary(rows, keyfunc):
    groups = partition_groups(rows, keyfunc)
    collisions = [sorted(reps) for reps in groups.values() if len(reps) > 1]
    collisions.sort(key=lambda g: (-len(g), g))
    sizes = [len(reps) for reps in groups.values()]
    return {
        "n_distinct_signatures": len(groups),
        "n_collision_groups": len(collisions),
        "largest_collision_group": max(sizes) if sizes else 0,
        "collision_groups": collisions,
    }


def build_feature_table(rows):
    """Scalar feature table.  Returns (types, npoint_values, nline_values, ftab)."""
    types = sorted({(int(a), int(b)) for row in rows for a, b, _ in row["tangent_profile"]})
    npoint_values = sorted({int(b) for row in rows for _, b, _ in row["tangent_profile"]})
    nline_values = sorted({int(a) for row in rows for a, _, _ in row["tangent_profile"]})

    ftab = {}
    for row in rows:
        tc = type_counts(row)
        nph = marginal_hist(row, 1)
        nlh = marginal_hist(row, 0)
        feat = {}
        for a, b in types:
            feat[f"count_({a},{b})"] = int(tc.get((a, b), 0))
        for name in BASIC_FIELDS:
            feat[name] = int(row[name])
        feat["aut_order"] = int(row["aut_order"])
        for k in npoint_values:
            feat[f"npoints_hist_count_{k}"] = int(nph.get(k, 0))
        for k in nline_values:
            feat[f"nlines_hist_count_{k}"] = int(nlh.get(k, 0))
        feat["class"] = row["class"]
        ftab[row["rep"]] = feat
    return types, npoint_values, nline_values, ftab


def n_distinct(ftab, reps, names):
    return len({tuple(ftab[rep][name] for name in names) for rep in reps})


def find_minimal_separating_sets(ftab, reps, names):
    """Exhaustive subset search over `names`; returns (min_size, all_sets)."""
    names = list(names)
    for k in range(1, len(names) + 1):
        sols = [
            list(combo)
            for combo in combinations(names, k)
            if n_distinct(ftab, reps, combo) == len(reps)
        ]
        if sols:
            return k, sols
    return None, []


# ---------------------------------------------------------------------------
# load
# ---------------------------------------------------------------------------
raw = json.loads(SRC.read_text(encoding="utf-8"))
rows = raw["rows"]
N = len(rows)
by_rep = {row["rep"]: row for row in rows}

types, npoint_values, nline_values, ftab = build_feature_table(rows)
count_names = [f"count_({a},{b})" for a, b in types]
npoint_hist_names = [f"npoints_hist_count_{k}" for k in npoint_values]
nline_hist_names = [f"nlines_hist_count_{k}" for k in nline_values]
marg_names = npoint_hist_names + nline_hist_names
all_geometric_names = count_names + list(BASIC_FIELDS) + ["aut_order"] + marg_names
all_with_class_names = all_geometric_names + ["class"]
reps_all = [row["rep"] for row in rows]


# ---------------------------------------------------------------------------
# 5. tangent-profile completeness / tangent_profile_id bijection
# ---------------------------------------------------------------------------
profiles = [canonical_profile(row) for row in rows]
profile_ids = [row["tangent_profile_id"] for row in rows]
profile_order = sorted(range(N), key=lambda i: profiles[i])
profile_rank = {i: rank + 1 for rank, i in enumerate(profile_order)}
ids_match_rank = all(profile_ids[i] == profile_rank[i] for i in range(N))

tangent_profile_checks = {
    "n_distinct_tangent_profiles": len(set(profiles)),
    "all_36_tangent_profiles_distinct": len(set(profiles)) == N,
    "tangent_profile_id_multiplicities": {str(v): int(c) for v, c in sorted(Counter(profile_ids).items())},
    "tangent_profile_ids_are_bijection_to_1_to_36": sorted(profile_ids) == list(range(1, N + 1)),
    "tangent_profile_id_equals_lexicographic_rank_of_canonical_profile": ids_match_rank,
    "tangent_profile_id_to_rep": {str(pid): rep for pid, rep in sorted(zip(profile_ids, reps_all))},
    "rep_to_tangent_profile_id": {str(rep): int(pid) for rep, pid in sorted(zip(reps_all, profile_ids))},
    "profile_shape": "list of [nlines_in_T_P, npoints_in_T_P, multiplicity], canonical form sorted lexicographically",
    "id_definition_recovered": (
        "id = 1 + rank of the canonical profile tuple sorted lexicographically "
        "(Python tuple order on (nlines, npoints, multiplicity))"
    ),
}

# Consistency of the tangent profile with the other row fields; this
# reproduces the eight "checks" recorded in the input.
profs = [type_counts(row) for row in rows]
recomputed_source_checks = {
    "all_36_orbit_reps_analysed": len(rows) == 36 and len({r["rep"] for r in rows}) == 36,
    "all_36_tangent_profiles_distinct": len(set(profiles)) == 36,
    "all_planes_with_2_rational_lines_are_split_3": all(a != 2 for a, _ in profs[0].keys()) and all(
        all(a != 2 for a, _ in tc.keys()) for tc in profs
    ),
    "eckardt_count_equals_tangent_(3,7)_count": all(
        tc.get((3, 7), 0) == row["n_eckardt"] for tc, row in zip(profs, rows)
    ),
    "incidence_double_count_3_times_lines": all(
        3 * row["n_lines"]
        == sum(int(k) * v for k, v in row["line_incidence_profile"].items())
        for row in rows
    ),
    "split_minus_eckardt_equals_triangle_count": all(
        row["n_tritangents_split"] - row["n_eckardt"] == row["n_triangles"] for row in rows
    ),
    "triangle_count_times_3_equals_tangent_(3,6)_count": all(
        tc.get((3, 6), 0) == 3 * row["n_triangles"] for tc, row in zip(profs, rows)
    ),
    "tritangents_total_minus_split_nonnegative": all(
        row["n_tritangents_total"] - row["n_tritangents_split"] >= 0 for row in rows
    ),
}
recomputed_source_checks["tangent_profile_counts_sum_to_n_points"] = all(
    sum(canonical_profile(row)[i][2] for i in range(len(canonical_profile(row)))) == row["n_points"]
    for row in rows
)
recorded_source_checks = raw.get("checks", {})
source_checks_match = set(recorded_source_checks) <= set(recomputed_source_checks) and all(
    recorded_source_checks[k] == recomputed_source_checks[k] for k in recorded_source_checks
)


# ---------------------------------------------------------------------------
# 1. recompute the separation table recorded in the input
# ---------------------------------------------------------------------------
def make_encoded_partition(name, features, keyfunc, recorded_key=None):
    summary = partition_summary(rows, keyfunc)
    entry = {"features": list(features), **summary}
    if recorded_key is not None:
        rec = raw["separation"][recorded_key]
        rec_groups = {frozenset(g) for g in rec["collisions"]}
        my_groups = {frozenset(g) for g in summary["collision_groups"]}
        entry["recorded_in_input"] = {
            "recorded_n_distinct": rec["n_distinct"],
            "matches_recorded_n_distinct": rec["n_distinct"] == summary["n_distinct_signatures"],
            "matches_recorded_collision_groups": rec_groups == my_groups,
            "recorded_collision_groups_count": len(rec["collisions"]),
        }
    return entry


separation = {}

recorded_specs = [
    (
        "class_alone",
        ["class"],
        lambda r: r["class"],
    ),
    (
        "class_and_aut_order",
        ["class", "aut_order"],
        lambda r: (r["class"], r["aut_order"]),
    ),
    (
        "aut_point_action_profile",
        ["aut_point_action_profile"],
        aut_action_key,
    ),
    (
        "line_incidence_profile",
        ["line_incidence_profile"],
        line_incidence_key,
    ),
    (
        "tangent_profile",
        ["tangent_profile"],
        profile_key,
    ),
    (
        "tangent_profile_plus_class_aut",
        ["tangent_profile", "class", "aut_order"],
        lambda r: (profile_key(r), r["class"], r["aut_order"]),
    ),
    (
        "(n_points,n_lines)",
        ["n_points", "n_lines"],
        lambda r: (r["n_points"], r["n_lines"]),
    ),
    (
        "(n_points,n_lines,n_eckardt,n_split,n_nonsplit)",
        ["n_points", "n_lines", "n_eckardt", "n_tritangents_split", "n_tritangents_nonsplit"],
        lambda r: (
            r["n_points"],
            r["n_lines"],
            r["n_eckardt"],
            r["n_tritangents_split"],
            r["n_tritangents_nonsplit"],
        ),
    ),
]
for name, features, keyfunc in recorded_specs:
    separation[name] = make_encoded_partition(name, features, keyfunc, recorded_key=name)

basic_tuple = tuple(BASIC_FIELDS)
separation_extras = [
    (
        "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit",
        ["class", "aut_order", "n_eckardt", "n_tritangents_split", "n_tritangents_nonsplit"],
        lambda r: (
            r["class"],
            r["aut_order"],
            r["n_eckardt"],
            r["n_tritangents_split"],
            r["n_tritangents_nonsplit"],
        ),
    ),
    (
        "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+aut_point_action_profile",
        ["class", "aut_order", "n_eckardt", "n_tritangents_split", "n_tritangents_nonsplit", "aut_point_action_profile"],
        lambda r: (
            r["class"],
            r["aut_order"],
            r["n_eckardt"],
            r["n_tritangents_split"],
            r["n_tritangents_nonsplit"],
            aut_action_key(r),
        ),
    ),
    (
        "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+line_incidence_profile",
        ["class", "aut_order", "n_eckardt", "n_tritangents_split", "n_tritangents_nonsplit", "line_incidence_profile"],
        lambda r: (
            r["class"],
            r["aut_order"],
            r["n_eckardt"],
            r["n_tritangents_split"],
            r["n_tritangents_nonsplit"],
            line_incidence_key(r),
        ),
    ),
    (
        "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+aut_point_action_profile+line_incidence_profile",
        ["class", "aut_order", "n_eckardt", "n_tritangents_split", "n_tritangents_nonsplit", "aut_point_action_profile", "line_incidence_profile"],
        lambda r: (
            r["class"],
            r["aut_order"],
            r["n_eckardt"],
            r["n_tritangents_split"],
            r["n_tritangents_nonsplit"],
            aut_action_key(r),
            line_incidence_key(r),
        ),
    ),
    (
        "class+aut_order+aut_point_action_profile",
        ["class", "aut_order", "aut_point_action_profile"],
        lambda r: (r["class"], r["aut_order"], aut_action_key(r)),
    ),
    (
        "class+aut_order+line_incidence_profile",
        ["class", "aut_order", "line_incidence_profile"],
        lambda r: (r["class"], r["aut_order"], line_incidence_key(r)),
    ),
    (
        "all_basic_scalar_fields_alone",
        list(BASIC_FIELDS),
        lambda r: tuple(r[f] for f in BASIC_FIELDS),
    ),
    (
        "class+all_basic_scalar_fields",
        ["class"] + list(BASIC_FIELDS),
        lambda r: (r["class"],) + tuple(r[f] for f in BASIC_FIELDS),
    ),
    (
        "class+aut_order+all_basic_scalar_fields",
        ["class", "aut_order"] + list(BASIC_FIELDS),
        lambda r: (r["class"], r["aut_order"]) + tuple(r[f] for f in BASIC_FIELDS),
    ),
    (
        "class+aut_order+all_basic_scalar_fields+aut_point_action_profile",
        ["class", "aut_order"] + list(BASIC_FIELDS) + ["aut_point_action_profile"],
        lambda r: (r["class"], r["aut_order"]) + tuple(r[f] for f in BASIC_FIELDS) + (aut_action_key(r),),
    ),
    (
        "class+aut_order+all_basic_scalar_fields+aut_point_action_profile+line_incidence_profile",
        ["class", "aut_order"] + list(BASIC_FIELDS) + ["aut_point_action_profile", "line_incidence_profile"],
        lambda r: (r["class"], r["aut_order"]) + tuple(r[f] for f in BASIC_FIELDS) + (aut_action_key(r), line_incidence_key(r)),
    ),
    (
        "npoints_marginal_histogram_alone",
        ["npoints_marginal_histogram"],
        lambda r: hist_key(r, 1),
    ),
    (
        "nlines_marginal_histogram_alone",
        ["nlines_marginal_histogram"],
        lambda r: hist_key(r, 0),
    ),
    (
        "npoints_marginal+nlines_marginal_histograms",
        ["npoints_marginal_histogram", "nlines_marginal_histogram"],
        lambda r: (hist_key(r, 1), hist_key(r, 0)),
    ),
    (
        "class+npoints_marginal_histogram",
        ["class", "npoints_marginal_histogram"],
        lambda r: (r["class"], hist_key(r, 1)),
    ),
    (
        "class+nlines_marginal_histogram",
        ["class", "nlines_marginal_histogram"],
        lambda r: (r["class"], hist_key(r, 0)),
    ),
    (
        "aut_order+npoints_marginal_histogram",
        ["aut_order", "npoints_marginal_histogram"],
        lambda r: (r["aut_order"], hist_key(r, 1)),
    ),
    (
        "npoints_marginal_histogram+count_(0,3)",
        ["npoints_marginal_histogram", "count_(0,3)"],
        lambda r: (hist_key(r, 1), type_counts(r).get((0, 3), 0)),
    ),
    (
        "npoints_marginal_histogram+n_lines",
        ["npoints_marginal_histogram", "n_lines"],
        lambda r: (hist_key(r, 1), r["n_lines"]),
    ),
    (
        "npoints_marginal_histogram+n_tritangents_nonsplit",
        ["npoints_marginal_histogram", "n_tritangents_nonsplit"],
        lambda r: (hist_key(r, 1), r["n_tritangents_nonsplit"]),
    ),
    (
        "class+aut_order+npoints_marginal_histogram",
        ["class", "aut_order", "npoints_marginal_histogram"],
        lambda r: (r["class"], r["aut_order"], hist_key(r, 1)),
    ),
    (
        "count_(0,3)_alone",
        ["count_(0,3)"],
        lambda r: type_counts(r).get((0, 3), 0),
    ),
    (
        "class+count_(0,3)",
        ["class", "count_(0,3)"],
        lambda r: (r["class"], type_counts(r).get((0, 3), 0)),
    ),
    (
        "aut_order+count_(0,3)",
        ["aut_order", "count_(0,3)"],
        lambda r: (r["aut_order"], type_counts(r).get((0, 3), 0)),
    ),
    (
        "class+aut_order+count_(0,3)",
        ["class", "aut_order", "count_(0,3)"],
        lambda r: (r["class"], r["aut_order"], type_counts(r).get((0, 3), 0)),
    ),
    (
        "class+aut_order+npoints_hist_count_4",
        ["class", "aut_order", "npoints_hist_count_4"],
        lambda r: (
            r["class"],
            r["aut_order"],
            sum(n for _, b, n in r["tangent_profile"] if int(b) == 4),
        ),
    ),
    (
        "class+aut_order+npoints_hist_count_3",
        ["class", "aut_order", "npoints_hist_count_3"],
        lambda r: (
            r["class"],
            r["aut_order"],
            sum(n for _, b, n in r["tangent_profile"] if int(b) == 3),
        ),
    ),
]
for name, features, keyfunc in separation_extras:
    separation[name] = make_encoded_partition(name, features, keyfunc)

recorded_details = {
    key: separation[key]["recorded_in_input"] for key in RECORDED_KEYS
}
recorded_all_match = all(
    d["matches_recorded_n_distinct"] and d["matches_recorded_collision_groups"]
    for d in recorded_details.values()
)


# ---------------------------------------------------------------------------
# 2./4. residual (class, aut_order) collision groups and what separates them
# ---------------------------------------------------------------------------
residual_map = partition_groups(rows, lambda r: (r["class"], r["aut_order"]))
residual_keys = sorted(
    (key for key, reps in residual_map.items() if len(reps) > 1),
    key=lambda key: (int(key[0][1:]), key[1]),
)
residual_reps = [sorted(residual_map[key]) for key in residual_keys]
residual_labels = [f"{key[0]}/{key[1]}" for key in residual_keys]

INTERPRETATIONS = {
    ("C13", 2): (
        "All 5 points are line-free (nlines histogram {0:5} in both). "
        "68185 = (0,1)^1 (0,2)^1 (0,3)^3; 68189 = (0,1)^1 (0,2)^2 (0,3)^1 (0,4)^1. "
        "68189 trades two (0,3) points for one (0,2) and one (0,4): it has a point with "
        "4 rational points in its tangent plane, 68185 has none. "
        "count_(0,2) 1 vs 2, count_(0,3) 3 vs 1, count_(0,4) 0 vs 1."
    ),
    ("C14", 1): (
        "All 7 points are line-free (nlines histogram {0:7} in both) and there are no rational tritangents. "
        "70193 = (0,2)^3 (0,3)^3 (0,4)^1; 72226 = (0,2)^1 (0,3)^4 (0,4)^2. "
        "72226 trades two (0,2) points for one (0,3) and one (0,4). "
        "count_(0,2) 3 vs 1, count_(0,3) 3 vs 4, count_(0,4) 1 vs 2."
    ),
    ("C15", 1): (
        "Two rational lines, 9 points; both have nlines histogram {0:3, 1:6}. "
        "69936 = (0,3)^1 (0,4)^2 (1,4)^2 (1,5)^4; 73248 = (0,3)^2 (0,4)^1 (1,4)^4 (1,5)^2. "
        "69936 -> 73248 moves two (1,5) points to (1,4) and one (0,4) point to (0,3) "
        "(each moved point loses one rational tangent-plane point; total point incidences 39 -> 36). "
        "count_(1,5) 4 vs 2, count_(1,4) 2 vs 4, count_(0,3) 1 vs 2, count_(0,4) 2 vs 1."
    ),
    ("C20", 1): (
        "One rational line, 7 points; the line-point types agree: (1,4)^3 (1,5)^1 in both. "
        "The difference is on the 3 line-free points: 70192 has (0,2)^1 (0,3)^2, "
        "78091 has (0,3)^1 (0,4)^2. 78091 trades one (0,2) and one (0,3) for two (0,4). "
        "count_(0,2) 1 vs 0, count_(0,3) 2 vs 1, count_(0,4) 0 vs 2 "
        "(total point incidences 25 vs 28)."
    ),
    ("C20", 2): (
        "One rational line, 7 points, Aut order 2; all three have nlines histogram {0:4, 1:3} "
        "and share (1,3)^1. 67928 = (0,2)^1 (0,3)^2 (0,4)^1 (1,3)^1 (1,5)^2; "
        "68105 = (0,2)^1 (0,3)^3 (1,3)^1 (1,4)^2; "
        "68109 = (0,2)^2 (0,3)^1 (0,4)^1 (1,3)^1 (1,4)^2. "
        "count_(0,3) = 2, 3, 1 separates all three with one scalar "
        "(also #points with |X(F2) cap T_P X| = 4: 1, 2, 3). "
        "Pairwise: 67928 -> 68105 is two (1,5) -> (1,4) plus one (0,4) -> (0,3) (the C15 trade); "
        "67928 -> 68109 is two (1,5) -> (1,4) plus one (0,3) -> (0,2); "
        "68105 -> 68109 is two (0,3) -> one (0,2) + one (0,4) (the C13 trade). "
        "The Aut action profile splits 67928 (cycle type 2 1^5) from 68105/68109 (2^2 1^3) "
        "but not 68105 from 68109."
    ),
}

residual_groups = []
for (cl, ao), reps in zip(residual_keys, residual_reps):
    reps_ = reps
    group_rows = [by_rep[rep] for rep in reps_]
    # scalar fields: all basic fields are constant on every residual group
    differing_basic = [
        f for f in BASIC_FIELDS if len({row[f] for row in group_rows}) > 1
    ]
    group_tcs = [type_counts(row) for row in group_rows]
    group_types = sorted(set().union(*[set(tc) for tc in group_tcs]))
    differing_types = {}
    for t in group_types:
        vals = {str(row["rep"]): int(tc.get(t, 0)) for row, tc in zip(group_rows, group_tcs)}
        if len(set(vals.values())) > 1:
            differing_types[f"({t[0]},{t[1]})"] = vals

    pairwise_deltas = []
    for i in range(len(group_rows)):
        for j in range(i + 1, len(group_rows)):
            a, b = group_rows[i], group_rows[j]
            ta, tb = type_counts(a), type_counts(b)
            delta = {
                f"({t[0]},{t[1]})": int(tb.get(t, 0) - ta.get(t, 0))
                for t in group_types
                if tb.get(t, 0) != ta.get(t, 0)
            }
            pairwise_deltas.append({"from": a["rep"], "to": b["rep"], "delta": delta})

    npoint_hists = {str(row["rep"]): jsonable_hist(marginal_hist(row, 1)) for row in group_rows}
    nline_hists = {str(row["rep"]): jsonable_hist(marginal_hist(row, 0)) for row in group_rows}
    npoints_identical = len({json.dumps(v, sort_keys=True) for v in npoint_hists.values()}) == 1
    nlines_identical = len({json.dumps(v, sort_keys=True) for v in nline_hists.values()}) == 1

    aut_identical = len({aut_action_key(row) for row in group_rows}) == 1
    line_inc_identical = len({line_incidence_key(row) for row in group_rows}) == 1

    single_sep = {}
    for name in all_geometric_names:
        vals = {str(rep): ftab[rep][name] for rep in reps_}
        if len(set(vals.values())) == len(reps_):
            single_sep[name] = vals

    profiles_by_rep = {
        str(row["rep"]): {
            "tangent_profile_id": int(row["tangent_profile_id"]),
            "type_counts": {
                f"({t[0]},{t[1]})": int(tc.get(t, 0))
                for t in group_types
                if tc.get(t, 0) != 0
            },
            "nlines_marginal_histogram": nline_hists[str(row["rep"])],
            "npoints_marginal_histogram": npoint_hists[str(row["rep"])],
        }
        for row, tc in zip(group_rows, group_tcs)
    }

    entry = {
        "group": f"{cl}/{ao}",
        "class": cl,
        "aut_order": ao,
        "reps": reps_,
        "n_members": len(reps_),
        "all_basic_scalar_fields_constant_within_group": len(differing_basic) == 0,
        "differing_basic_scalar_fields": differing_basic,
        "aut_point_action_profile_identical": aut_identical,
        "line_incidence_profile_identical": line_inc_identical,
        "tangent_profiles": profiles_by_rep,
        "tangent_types_differing": differing_types,
        "pairwise_deltas": pairwise_deltas,
        "marginals": {
            "nlines_histogram_identical_within_group": nlines_identical,
            "nlines_histogram_separates_group": not nlines_identical,
            "npoints_histogram_identical_within_group": npoints_identical,
            "npoints_histogram_separates_group": not npoints_identical,
        },
        "single_scalars_that_separate_this_group": single_sep,
        "interpretation": INTERPRETATIONS[(cl, ao)],
    }
    if not aut_identical:
        entry["aut_point_action_profile_by_rep"] = {
            str(row["rep"]): row["aut_point_action_profile"] for row in group_rows
        }
    residual_groups.append(entry)


# ---------------------------------------------------------------------------
# 2. marginal histograms: are the two single-coordinate histograms enough?
# ---------------------------------------------------------------------------
def hist_collision_details(idx):
    groups = partition_groups(rows, lambda r: hist_key(r, idx))
    out = []
    for reps in groups.values():
        if len(reps) > 1:
            out.append(
                {
                    "reps": sorted(reps),
                    "shared_histogram": jsonable_hist(marginal_hist(by_rep[reps[0]], idx)),
                }
            )
    out.sort(key=lambda e: (-len(e["reps"]), e["reps"]))
    return out


def marginals_separate_every_residual_group(idx):
    return all(
        len({hist_key(by_rep[rep], idx) for rep in reps}) == len(reps)
        for reps in residual_reps
    )


npoints_collision_details = hist_collision_details(1)
nlines_collision_details = hist_collision_details(0)

marginal_analysis = {
    "nlines_marginal_histogram": {
        "definition": "histogram over P in X(F2) of nlines(T_P) = # F2-lines of X contained in T_P X (first-coordinate marginal of the tangent profile)",
        "n_distinct_histograms": separation["nlines_marginal_histogram_alone"]["n_distinct_signatures"],
        "collision_groups": separation["nlines_marginal_histogram_alone"]["collision_groups"],
        "collision_details": nlines_collision_details,
        "separates_all_36": separation["nlines_marginal_histogram_alone"]["n_distinct_signatures"] == 36,
        "separates_every_residual_class_aut_group": marginals_separate_every_residual_group(0),
        "constant_within_each_residual_group": not any(
            g["marginals"]["nlines_histogram_separates_group"] for g in residual_groups
        ),
        "class_plus_this_histogram_n_distinct": separation["class+nlines_marginal_histogram"]["n_distinct_signatures"],
        "verdict": (
            "Not enough: only 21/36 distinct histograms, and it is identical within every "
            "residual (class,aut_order) group. Class+nlines histogram still only 23/36."
        ),
    },
    "npoints_marginal_histogram": {
        "definition": "histogram over P in X(F2) of npoints(T_P) = # F2-points of X in T_P X (second-coordinate marginal of the tangent profile)",
        "n_distinct_histograms": separation["npoints_marginal_histogram_alone"]["n_distinct_signatures"],
        "collision_groups": separation["npoints_marginal_histogram_alone"]["collision_groups"],
        "collision_details": npoints_collision_details,
        "separates_all_36": separation["npoints_marginal_histogram_alone"]["n_distinct_signatures"] == 36,
        "separates_every_residual_class_aut_group": marginals_separate_every_residual_group(1),
        "constant_within_each_residual_group": not any(
            g["marginals"]["npoints_histogram_separates_group"] for g in residual_groups
        ),
        "verdict": (
            "Almost enough: 35/36 distinct histograms and it separates every residual "
            "(class,aut_order) group. The only collision is 68105 (C20, aut 2) vs 72226 "
            "(C14, aut 1), both with {2:1, 3:4, 4:2}; any of class, aut_order, n_lines, "
            "n_tritangents_nonsplit or count_(0,3) splits that pair."
        ),
    },
    "combined_marginals": {
        "n_distinct": separation["npoints_marginal+nlines_marginal_histograms"]["n_distinct_signatures"],
        "verdict": "The pair (npoints marginal histogram, nlines marginal histogram) is a complete invariant: 36/36.",
    },
    "npoints_histogram_plus_one_scalar": {
        "class": separation["class+npoints_marginal_histogram"]["n_distinct_signatures"],
        "aut_order": separation["aut_order+npoints_marginal_histogram"]["n_distinct_signatures"],
        "n_lines": separation["npoints_marginal_histogram+n_lines"]["n_distinct_signatures"],
        "n_tritangents_nonsplit": separation["npoints_marginal_histogram+n_tritangents_nonsplit"]["n_distinct_signatures"],
        "count_(0,3)": separation["npoints_marginal_histogram+count_(0,3)"]["n_distinct_signatures"],
    },
}


# ---------------------------------------------------------------------------
# 4. a single scalar that separates every residual group
# ---------------------------------------------------------------------------
universal_single_scalars = []
for name in all_geometric_names:
    if name == "aut_order":
        continue
    if all(len({ftab[rep][name] for rep in reps}) == len(reps) for reps in residual_reps):
        universal_single_scalars.append(name)

residual_penetration = {}
for name in count_names + marg_names:
    varies_in, separates = [], []
    for label, reps in zip(residual_labels, residual_reps):
        vals = [ftab[rep][name] for rep in reps]
        if len(set(vals)) > 1:
            varies_in.append(label)
        if len(set(vals)) == len(reps):
            separates.append(label)
    residual_penetration[name] = {"varies_in": varies_in, "separates": separates}

single_scalar_analysis = {
    "question": "Does one scalar split all five residual (class,aut_order) groups?",
    "features_that_separate_all_five_residual_groups": universal_single_scalars,
    "feature_vs_residual_group_matrix": residual_penetration,
    "values_by_group": {
        name: {
            label: {str(rep): int(ftab[rep][name]) for rep in reps}
            for label, reps in zip(residual_labels, residual_reps)
        }
        for name in universal_single_scalars
    },
    "basic_scalar_counts_are_constant_within_each_residual_group": all(
        g["all_basic_scalar_fields_constant_within_group"] for g in residual_groups
    ),
    "note": (
        "Every basic scalar field (n_points, n_lines, n_eckardt, all n_tritangents_* counts, "
        "n_triangles, n_stars, n_sixers) and aut_order is constant within each residual group; "
        "so no function of those scalars can resolve any of the five groups. The residual "
        "differences live only in the joint tangent profile (tangent-type counts / npoints marginal)."
    ),
}


# natural aggregate scalars, for interpretation
def total_point_incidences(row):
    return sum(int(b) * int(n) for _, b, n in row["tangent_profile"])


def total_line_incidences(row):
    return sum(int(a) * int(n) for a, _, n in row["tangent_profile"])


aggregate_analysis = {
    "sum_over_P_of_npoints_in_T_P": {
        "definition": "sum_{P in X(F2)} |X(F2) cap T_P X| = sum of (second coordinate * multiplicity)",
        "n_distinct_values": len({total_point_incidences(row) for row in rows}),
        "values_by_residual_group": {
            label: {str(rep): int(total_point_incidences(by_rep[rep])) for rep in reps}
            for label, reps in zip(residual_labels, residual_reps)
        },
        "note": (
            "Separates C14/1 (19 vs 22), C15/1 (39 vs 36) and C20/1 (25 vs 28), but not "
            "C13/2 (12 = 12) and only partly C20/2 (25, 22, 22)."
        ),
    },
    "sum_over_P_of_nlines_in_T_P": {
        "definition": "sum_{P in X(F2)} #(F2-lines of X in T_P X) = sum of (first coordinate * multiplicity); note a line in T_P need not pass through P, so this is not 3*n_lines (the file's incidence_double_count check uses line_incidence_profile, i.e. lines through P, instead)",
        "n_distinct_values": len({total_line_incidences(row) for row in rows}),
        "values_by_residual_group": {
            label: {str(rep): int(total_line_incidences(by_rep[rep])) for rep in reps}
            for label, reps in zip(residual_labels, residual_reps)
        },
        "note": "Constant within every residual group (as expected from the nlines marginal).",
    },
}


# ---------------------------------------------------------------------------
# 3. do the simple five-tuple and its refinements suffice?
# ---------------------------------------------------------------------------
five_tuple_analysis = {
    "combination": ["class", "aut_order", "n_eckardt", "n_tritangents_split", "n_tritangents_nonsplit"],
    "n_distinct_signatures": separation[
        "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit"
    ]["n_distinct_signatures"],
    "collision_groups": separation[
        "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit"
    ]["collision_groups"],
    "sufficient": False,
    "why": (
        "Same 30 distinct signatures and exactly the same five collision groups as "
        "(class, aut_order) alone: n_eckardt, n_tritangents_split and n_tritangents_nonsplit "
        "are constant within each residual group. In fact all nine basic scalar fields are."
    ),
    "refinements": {
        "plus_aut_point_action_profile": {
            "n_distinct": separation[
                "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+aut_point_action_profile"
            ]["n_distinct_signatures"],
            "collision_groups": separation[
                "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+aut_point_action_profile"
            ]["collision_groups"],
            "note": "Splits 67928 off the C20/2 triple (its involution has cycle type 2 1^5 vs 2^2 1^3); still 31/36 and {68105,68109} remains.",
        },
        "plus_line_incidence_profile": {
            "n_distinct": separation[
                "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+line_incidence_profile"
            ]["n_distinct_signatures"],
            "collision_groups": separation[
                "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+line_incidence_profile"
            ]["collision_groups"],
            "note": "No effect: line_incidence_profile is constant within every residual group (30/36).",
        },
        "plus_both_profiles": {
            "n_distinct": separation[
                "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+aut_point_action_profile+line_incidence_profile"
            ]["n_distinct_signatures"],
            "collision_groups": separation[
                "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+aut_point_action_profile+line_incidence_profile"
            ]["collision_groups"],
            "note": "Same as adding only aut_point_action_profile: 31/36.",
        },
        "plus_all_basic_scalar_fields": {
            "n_distinct": separation["class+aut_order+all_basic_scalar_fields"]["n_distinct_signatures"],
            "note": "Still 30/36; no scalar count in the data refines the residual partition.",
        },
    },
}


# ---------------------------------------------------------------------------
# 2./3. feature-selection search for a small separating set of scalar summaries
# ---------------------------------------------------------------------------
POOL_SPECS = [
    ("type_counts_only", count_names),
    ("basic_counts_only", list(BASIC_FIELDS)),
    ("type_counts_plus_basic_counts", count_names + list(BASIC_FIELDS)),
    ("type_counts_plus_basic_counts_plus_aut_order", count_names + list(BASIC_FIELDS) + ["aut_order"]),
    ("type_counts_plus_marginal_bucket_counts", count_names + marg_names),
    ("marginal_bucket_counts_only", marg_names),
    ("all_geometric_scalars", all_geometric_names),
    ("all_geometric_scalars_plus_class", all_with_class_names),
]

pool_definitions = {}
pool_results = {}
for pool_name, names in POOL_SPECS:
    pool_definitions[pool_name] = {"n_features": len(names), "features": list(names)}
    min_size, sols = find_minimal_separating_sets(ftab, reps_all, names)
    res = {
        "minimal_separating_size": min_size,
        "n_minimal_separating_sets": len(sols),
        "minimal_sets": sols,
    }
    if min_size is None:
        res["all_features_n_distinct"] = n_distinct(ftab, reps_all, names)
        res["note"] = "No subset of this pool separates all 36 orbits."
    pool_results[pool_name] = res


def check_set(features):
    return {
        "features": list(features),
        "n_distinct_signatures": n_distinct(ftab, reps_all, features),
        "separates_all_36": n_distinct(ftab, reps_all, features) == 36,
    }


recommended_sets = {
    "with_class": {
        **check_set(["class", "aut_order", "count_(0,3)"]),
        "minimal_size_in_all_geometric_scalars_plus_class": pool_results[
            "all_geometric_scalars_plus_class"
        ]["minimal_separating_size"],
        "note": (
            f"Smallest possible in the {len(all_with_class_names)}-feature pool: no 1- or "
            f"2-feature set separates 36. All {len(pool_results['all_geometric_scalars_plus_class']['minimal_sets'])} "
            "minimal 3-sets are listed under all_geometric_scalars_plus_class."
        ),
    },
    "without_class": {
        **check_set(["aut_order", "n_points", "n_lines", "count_(0,3)"]),
        "minimal_size_in_all_geometric_scalars": pool_results["all_geometric_scalars"][
            "minimal_separating_size"
        ],
        "note": (
            "Class-free geometric set: |Aut|, #points, #lines and the number of points "
            f"with tangent type (0,3). Minimum is {pool_results['all_geometric_scalars']['minimal_separating_size']} "
            f"over the {len(all_geometric_names)}-feature pool."
        ),
    },
    "without_class_or_aut_order": {
        **check_set(["n_points", "count_(0,3)", "count_(0,4)", "count_(1,3)"]),
        "note": (
            "Unique 4-set among the 18 features 'tangent-type counts + basic counts' "
            "(does not use aut_order)."
        ),
    },
    "marginal_bucket_counts_only": {
        **check_set(
            [
                "npoints_hist_count_3",
                "npoints_hist_count_4",
                "nlines_hist_count_0",
                "nlines_hist_count_1",
            ]
        ),
        "note": "One of the six minimal 4-sets using only marginal-bucket counts.",
    },
}

# Feature definitions for the output.
feature_definitions = {
    "count_(a,b)": "number of rational points P in X(F2) whose tangent type is (a,b): a = #F2-lines of X in T_P X, b = #F2-points of X in T_P X",
    "n_points": "row field n_points = |X(F2)|",
    "n_lines": "row field n_lines = #F2-rational lines on X",
    "n_eckardt": "row field n_eckardt = #Eckardt points = count_(3,7) = n_stars",
    "n_tritangents_total": "row field n_tritangents_total = # rational tritangent planes",
    "n_tritangents_split": "row field n_tritangents_split = # split rational tritangents (stars + triangles) = n_eckardt + n_triangles",
    "n_tritangents_nonsplit": "row field n_tritangents_nonsplit = n_tritangents_total - n_tritangents_split",
    "n_triangles": "row field n_triangles = # triangle tritangents = count_(3,6)/3",
    "n_stars": "row field n_stars = # star tritangents = n_eckardt",
    "n_sixers": "row field n_sixers = # F2-rational sixers",
    "aut_order": "row field aut_order = |Aut_{F2}(X)|",
    "npoints_hist_count_k": "number of P in X(F2) with |X(F2) cap T_P X| = k (bucket of the npoints marginal histogram)",
    "nlines_hist_count_k": "number of P in X(F2) with #(F2-lines of X in T_P X) = k (bucket of the nlines marginal histogram)",
    "class": "row field class: Frobenius class of W(E6) (categorical, not a geometric scalar)",
}

for a, b in types:
    feature_definitions[f"count_({a},{b})"] = (
        f"number of rational points P in X(F2) with tangent type ({a},{b}): "
        f"{a} F2-line(s) of X in T_P X, {b} F2-point(s) of X in T_P X"
    )
for k in npoint_values:
    feature_definitions[f"npoints_hist_count_{k}"] = (
        f"number of P in X(F2) whose tangent plane contains exactly {k} F2-points of X"
    )
for k in nline_values:
    feature_definitions[f"nlines_hist_count_{k}"] = (
        f"number of P in X(F2) whose tangent plane contains exactly {k} F2-lines of X"
    )

feature_search = {
    "method": (
        "Exhaustive subset search over the stated candidate pools (not just greedy). "
        "A subset separates iff all 36 orbit reps get distinct tuples of its values. "
        "Minimality is relative to the candidate pool."
    ),
    "pool_definitions": pool_definitions,
    "results": pool_results,
    "recommended_sets": recommended_sets,
    "key_observations": {
        "no_single_scalar_or_pair_separates_36": (
            f"Even with class included, no 1- or 2-feature subset of the {len(all_with_class_names)}-feature "
            f"pool separates all 36; the minimum is {pool_results['all_geometric_scalars_plus_class']['minimal_separating_size']} "
            "(class, aut_order, count_(0,3) etc.)."
        ),
        "type_counts_only_minimum_is_6": (
            "The 9 tangent-type counts alone need 6 of them: "
            + ", ".join(
                "{" + ", ".join(s) + "}"
                for s in pool_results["type_counts_only"]["minimal_sets"]
            )
            + "."
        ),
        "basic_counts_only_never_separate": (
            "No subset of the nine basic scalar counts separates all 36 orbits "
            f"(even all nine give only {pool_results['basic_counts_only'].get('all_features_n_distinct')} distinct signatures)."
        ),
        "type_counts_plus_basic_has_unique_minimum": (
            "With the nine basic counts added, the unique minimal 4-set is "
            "{n_points, count_(0,3), count_(0,4), count_(1,3)}."
        ),
        "marginal_buckets_only_minimum_is_4": (
            "Four bucket counts of the two marginal histograms suffice, e.g. "
            "{npoints_hist_count_3, npoints_hist_count_4, nlines_hist_count_0, nlines_hist_count_1}."
        ),
    },
}


# ---------------------------------------------------------------------------
# orbit table (derived compact view; source row is the authority)
# ---------------------------------------------------------------------------
orbit_table = []
for row in sorted(rows, key=lambda r: (int(r["class"][1:]), r["aut_order"], r["rep"])):
    tc = type_counts(row)
    orbit_table.append(
        {
            "rep": row["rep"],
            "class": row["class"],
            "aut_order": row["aut_order"],
            "tangent_profile_id": row["tangent_profile_id"],
            "tangent_type_counts": {
                f"({a},{b})": int(tc.get((a, b), 0)) for a, b in types if tc.get((a, b), 0)
            },
            "n_points": row["n_points"],
            "n_lines": row["n_lines"],
            "n_eckardt": row["n_eckardt"],
            "n_tritangents_total": row["n_tritangents_total"],
            "n_tritangents_split": row["n_tritangents_split"],
            "n_tritangents_nonsplit": row["n_tritangents_nonsplit"],
            "n_triangles": row["n_triangles"],
            "n_stars": row["n_stars"],
            "n_sixers": row["n_sixers"],
            "npoints_marginal_histogram": jsonable_hist(marginal_hist(row, 1)),
            "nlines_marginal_histogram": jsonable_hist(marginal_hist(row, 0)),
        }
    )


# ---------------------------------------------------------------------------
# summary / conclusions
# ---------------------------------------------------------------------------
summary_counts = {
    "class_alone": separation["class_alone"]["n_distinct_signatures"],
    "class_and_aut_order": separation["class_and_aut_order"]["n_distinct_signatures"],
    "class_aut_order_n_eckardt_split_nonsplit": separation[
        "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit"
    ]["n_distinct_signatures"],
    "class_aut_order_eckardt_split_nonsplit_plus_aut_action_profile": separation[
        "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+aut_point_action_profile"
    ]["n_distinct_signatures"],
    "class_aut_order_eckardt_split_nonsplit_plus_line_incidence_profile": separation[
        "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+line_incidence_profile"
    ]["n_distinct_signatures"],
    "class_aut_order_eckardt_split_nonsplit_plus_both_profiles": separation[
        "class+aut_order+n_eckardt+n_tritangents_split+n_tritangents_nonsplit+aut_point_action_profile+line_incidence_profile"
    ]["n_distinct_signatures"],
    "n_points_n_lines": separation["(n_points,n_lines)"]["n_distinct_signatures"],
    "n_points_n_lines_eckardt_split_nonsplit": separation[
        "(n_points,n_lines,n_eckardt,n_split,n_nonsplit)"
    ]["n_distinct_signatures"],
    "aut_point_action_profile_alone": separation["aut_point_action_profile"]["n_distinct_signatures"],
    "line_incidence_profile_alone": separation["line_incidence_profile"]["n_distinct_signatures"],
    "tangent_profile_alone": separation["tangent_profile"]["n_distinct_signatures"],
    "tangent_profile_plus_class_aut": separation["tangent_profile_plus_class_aut"]["n_distinct_signatures"],
    "npoints_marginal_histogram_alone": separation["npoints_marginal_histogram_alone"]["n_distinct_signatures"],
    "nlines_marginal_histogram_alone": separation["nlines_marginal_histogram_alone"]["n_distinct_signatures"],
    "npoints_plus_nlines_marginal_histograms": separation[
        "npoints_marginal+nlines_marginal_histograms"
    ]["n_distinct_signatures"],
    "class_plus_npoints_marginal_histogram": separation["class+npoints_marginal_histogram"]["n_distinct_signatures"],
    "npoints_marginal_histogram_plus_aut_order": separation["aut_order+npoints_marginal_histogram"]["n_distinct_signatures"],
    "count_(0,3)_alone": separation["count_(0,3)_alone"]["n_distinct_signatures"],
    "class_plus_count_(0,3)": separation["class+count_(0,3)"]["n_distinct_signatures"],
    "aut_order_plus_count_(0,3)": separation["aut_order+count_(0,3)"]["n_distinct_signatures"],
    "class_aut_order_plus_count_(0,3)": separation["class+aut_order+count_(0,3)"]["n_distinct_signatures"],
    "class_aut_order_plus_npoints_hist_count_4": separation[
        "class+aut_order+npoints_hist_count_4"
    ]["n_distinct_signatures"],
    "basic_scalar_fields_alone": separation["all_basic_scalar_fields_alone"]["n_distinct_signatures"],
    "class_plus_basic_scalar_fields": separation["class+all_basic_scalar_fields"]["n_distinct_signatures"],
    "class_aut_order_plus_basic_scalar_fields": separation[
        "class+aut_order+all_basic_scalar_fields"
    ]["n_distinct_signatures"],
}

conclusions = {
    "recomputed_separation_counts": summary_counts,
    "recorded_table_matches": recorded_all_match,
    "residual_class_aut_collision_groups": [
        {
            "group": g["group"],
            "reps": g["reps"],
            "count_(0,3)_values": {
                str(rep): ftab[rep]["count_(0,3)"] for rep in g["reps"]
            },
            "npoints_hist_count_4_values": {
                str(rep): ftab[rep]["npoints_hist_count_4"] for rep in g["reps"]
            },
            "npoints_marginal_histogram_separates": g["marginals"]["npoints_histogram_separates_group"],
            "nlines_marginal_histogram_separates": g["marginals"]["nlines_histogram_separates_group"],
            "single_scalar_separators": list(g["single_scalars_that_separate_this_group"]),
        }
        for g in residual_groups
    ],
    "answers": {
        "which_coordinate_differs": (
            "All five residual groups have identical nlines marginal histograms, so the "
            "first coordinate never carries the within-group distinction. All five have "
            "distinct npoints marginal histograms within the group, so the second "
            "coordinate (npoints in T_P) always does. The joint tangent types differ "
            "in every group (see tangent_types_differing / pairwise_deltas)."
        ),
        "nlines_histogram_alone": (
            "Not enough (21/36 distinct; constant on every residual group)."
        ),
        "npoints_histogram_alone": (
            "Separates every residual group and gives 35/36 distinct histograms; its only "
            "collision is {68105, 72226} (both {2:1,3:4,4:2}), split by class, aut_order, "
            "n_lines, n_tritangents_nonsplit or count_(0,3)."
        ),
        "five_tuple": (
            "Not enough: 30/36, same five residual collisions as (class,aut_order). "
            "Adding aut_point_action_profile gives 31/36 (splits 67928 out of C20/2); "
            "adding line_incidence_profile gives 30/36 (no effect); both give 31/36."
        ),
        "single_scalars_encoding_residual_variation": (
            "count_(0,3) = #points P with tangent type (0,3) separates all five residual "
            "groups by itself (values per group: C13/2 3 vs 1; C14/1 3 vs 4; C15/1 1 vs 2; "
            "C20/1 2 vs 1; C20/2 2,3,1). The npoints marginal buckets 'number of points "
            "whose tangent plane contains 3 (resp. 4) rational points' also do."
        ),
        "recommended_minimal_set": {
            "with_class": ["class", "aut_order", "count_(0,3)"],
            "class_free": ["aut_order", "n_points", "n_lines", "count_(0,3)"],
            "class_free_no_aut_order": ["n_points", "count_(0,3)", "count_(0,4)", "count_(1,3)"],
            "type_counts_only": pool_results["type_counts_only"]["minimal_sets"][0],
            "marginal_histogram_based": ["class", "npoints_marginal_histogram"],
        },
        "tangent_profile": (
            "36/36 distinct; tangent_profile_id is a bijection to 1..36 and equals the "
            "lexicographic rank of the canonical profile tuple."
        ),
    },
}


# ---------------------------------------------------------------------------
# assemble + sanity checks + write
# ---------------------------------------------------------------------------
out = {
    "analysis": "geom_separation_analysis",
    "generated_by": "geom_separation_analysis.py",
    "input": "output/q2_geometric_fingerprints.json",
    "output": "output/geom_separation_analysis.json",
    "n_orbits": N,
    "feature_definitions": feature_definitions,
    "checks": {
        "n_rows_is_36": N == 36,
        "reps_unique": len({r["rep"] for r in rows}) == N,
        "all_36_tangent_profiles_distinct": tangent_profile_checks["all_36_tangent_profiles_distinct"],
        "tangent_profile_ids_are_bijection_to_1_to_36": tangent_profile_checks[
            "tangent_profile_ids_are_bijection_to_1_to_36"
        ],
        "tangent_profile_id_equals_lexicographic_rank": ids_match_rank,
        "recorded_separation_table_matches_recomputation": recorded_all_match,
        "recorded_source_checks_reproduced": source_checks_match,
    },
    "tangent_profile_checks": tangent_profile_checks,
    "source_checks": {
        "recorded": recorded_source_checks,
        "recomputed": recomputed_source_checks,
        "match": source_checks_match,
        "note": (
            "all_planes_with_2_rational_lines_are_split_3 is hard-coded in the source "
            "generator; here it is recomputed only as the data-level proxy 'no observed "
            "tangent type has first coordinate 2'. incidence_double_count_3_times_lines "
            "is recomputed from line_incidence_profile (lines through P), not from the "
            "tangent profile."
        ),
    },
    "separation": separation,
    "recorded_table_check": {
        "description": "Recomputation of the eight 'separation' entries stored in output/q2_geometric_fingerprints.json.",
        "n_entries": len(RECORDED_KEYS),
        "all_n_distinct_match": all(
            d["matches_recorded_n_distinct"] for d in recorded_details.values()
        ),
        "all_collision_groups_match": all(
            d["matches_recorded_collision_groups"] for d in recorded_details.values()
        ),
        "all_match": recorded_all_match,
        "details": recorded_details,
    },
    "residual_class_aut_collision_groups": residual_groups,
    "marginal_histogram_analysis": marginal_analysis,
    "single_scalar_analysis": single_scalar_analysis,
    "aggregate_scalar_analysis": aggregate_analysis,
    "five_tuple_analysis": five_tuple_analysis,
    "feature_search": feature_search,
    "orbit_table": orbit_table,
    "conclusions": conclusions,
}

# sanity: the claims this file makes about separability must hold
assert out["checks"]["n_rows_is_36"]
assert out["checks"]["reps_unique"]
assert tangent_profile_checks["all_36_tangent_profiles_distinct"]
assert tangent_profile_checks["tangent_profile_ids_are_bijection_to_1_to_36"]
assert recorded_all_match
assert source_checks_match
assert summary_counts["class_alone"] == 18
assert summary_counts["class_and_aut_order"] == 30
assert summary_counts["tangent_profile_alone"] == 36
assert summary_counts["npoints_marginal_histogram_alone"] == 35
assert summary_counts["nlines_marginal_histogram_alone"] == 21
assert summary_counts["class_aut_order_plus_count_(0,3)"] == 36
assert all(check_set(s["features"])["separates_all_36"] for s in recommended_sets.values())
assert [g["group"] for g in residual_groups] == ["C13/2", "C14/1", "C15/1", "C20/1", "C20/2"]
assert residual_reps == [
    [68185, 68189],
    [70193, 72226],
    [69936, 73248],
    [70192, 78091],
    [67928, 68105, 68109],
]

DST.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {DST}")
print("n_distinct: class={} class+aut={} tangent_profile={}".format(
    summary_counts["class_alone"], summary_counts["class_and_aut_order"], summary_counts["tangent_profile_alone"]
))
print("residual groups:", [(g["group"], g["reps"]) for g in residual_groups])
print("universal single scalars:", universal_single_scalars)
print("recommended with class:", recommended_sets["with_class"]["features"])
print("recommended class-free:", recommended_sets["without_class"]["features"])
