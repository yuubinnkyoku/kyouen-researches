#!/usr/bin/env python3
"""extract_next_bracket_r5.py -- key-level measurement worklist for the next
near-free bracket under the ifadopted_r5 projection.

For every still-unknown viable closure class under ifadopted_r5 whose
unknown_now is at most --max-unknown (default 56), enumerate its unknown
cost children as canonical S5 keys, deduplicate across classes, and rank
keys by how many bracket classes they serve (measure highest-coverage
keys first). Fail-closed: every emitted key must be inside the S5 cost
universe, canonical-safe, and absent from the merged cache, update8
receipts, 1015z ledger decisive rows and the 1300z residual-children
verdicts (i.e. genuinely unmeasured in every pinned source).

Read-only planning computation. No verdict is asserted or consumed.
"""
from __future__ import annotations

import csv
import gzip
import json
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
EXP = Path(__file__).resolve().parents[1]
GRAPH = REPO / "research/experiments/n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz"
CACHE = REPO / "research/experiments/n11-s4bd-fresh-corpus-regen-20261121/output/merged-exact-s5-after-js-probe-13-plus-freshregen-20261121.cache"
UPDATE8 = REPO / "research/experiments/n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json"
BOARD_SOURCE = REPO / "research/experiments/n11-independent-exact-audit-20261010/scripts/independent.py"
POLICY = REPO / "research/experiments/n11-frontier-selection-20261005/scripts/s5_evidence_policy.py"
QUARANTINE = REPO / "results/n11-s5-evidence-quarantine.json"
LEDGER = REPO / "research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/ledger-measured-rows.csv"
RESIDUAL5 = REPO / "research/experiments/n11-residual-children-5key-measurement-1300z-20261218/output/residual-children-verdicts-1300z.csv"
VIABLE_R5 = EXP / "output/closure-candidates-viable-ifadopted-r5.csv"

CACHE_SHA_EXPECTED = "4fee9d5ec78a825b487cc4706bc303b6828ea3be162268c307acb448f6c91e12"
BOARD_SHA_EXPECTED = "954d3a104c1723ebb15b8c9bae63a4494f07f9eb73446a6d067c4fd6a4ba189f"
POLICY_SHA_EXPECTED = "78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2"
QUARANTINE_SHA_EXPECTED = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"
LEDGER_SHA_EXPECTED = "47ae3ad9039f1105ef46ce4bca6f8393ea16f9d197bda5da5916c735a5b0f7ee"
RESIDUAL5_SHA_EXPECTED = "9c6aa11c1880079336ddce2c1ec15d9430ab644d4e9170d7282a086bcd5da6b3"
VIABLE_R5_SHA_EXPECTED = "ad4355a07b2190fe34fb7c1ec529885eb591b0c4c5a592916ef490b3d38be05b"

AUDIT: list[str] = []


def sha(path: Path) -> str:
    import hashlib
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def audit(name: str, ok: bool, detail: str = "") -> None:
    AUDIT.append(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
    if not ok:
        raise AssertionError(f"audit failure: {name} {detail}")


def main() -> None:
    max_unknown = int(sys.argv[1]) if len(sys.argv) > 1 else 56
    for name, path, expected in (("merged_cache", CACHE, CACHE_SHA_EXPECTED),
                                 ("board_source", BOARD_SOURCE, BOARD_SHA_EXPECTED),
                                 ("evidence_policy", POLICY, POLICY_SHA_EXPECTED),
                                 ("quarantine", QUARANTINE, QUARANTINE_SHA_EXPECTED),
                                 ("ledger_csv", LEDGER, LEDGER_SHA_EXPECTED),
                                 ("residual5_csv", RESIDUAL5, RESIDUAL5_SHA_EXPECTED),
                                 ("viable_r5_csv", VIABLE_R5, VIABLE_R5_SHA_EXPECTED)):
        got = sha(path)
        if got != expected:
            raise ValueError(f"{name} sha256 drift: {got}")
    audit("A0_input_pins", True, "7/7 pinned inputs sha-verified")

    sys.path.insert(0, str(BOARD_SOURCE.parent))
    sys.path.insert(0, str(POLICY.parent))
    import independent  # noqa: E402
    from independent import Board  # noqa: E402
    from s5_evidence_policy import quarantined_cache_keys, is_canonical_safe_s5_key  # noqa: E402

    for name, cap in (("canonical", 100_000), ("legal", 100_000),
                      ("children", 4_000), ("completion", 100_000)):
        raw = getattr(Board, name).__wrapped__
        setattr(Board, name, lru_cache(maxsize=cap)(raw))
    board = Board(11)
    quarantined = quarantined_cache_keys()

    with gzip.open(GRAPH, "rt", encoding="utf-8") as stream:
        g = json.load(stream)
    s4_masks = g["s4_masks"]
    s4_status = g["s4_status"]
    s4_cost = g["s4_cost"]
    s5_masks = g["s5_masks"]
    mask_to_index = {(lo, hi): i for i, (lo, hi) in enumerate(s5_masks)}
    audit("A1_graph_counts", g["counts"]["s4_classes_total"] == 34949
          and g["counts"]["s5_cost_universe"] == 962525, "graph counts ok")

    cache = {}
    with CACHE.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.reader(stream):
            if not row or row[0].lstrip().startswith("#"):
                continue
            lo, hi, stones, verdict, nodes = map(int, row[1:])
            cache[(lo, hi)] = (verdict, nodes)
    audit("A2_merged_cache", len(cache) == 5857, f"{len(cache)} rows")

    update8 = json.loads(UPDATE8.read_text(encoding="utf-8"))
    receipt_verdicts = {int(k): int(v) for k, v in update8["resolved_s5_verdicts"].items()}

    ledger_decisive = {}
    with LEDGER.open(newline="") as stream:
        for row in csv.DictReader(stream):
            v = int(row["verdict"])
            if v != 0:
                ledger_decisive[(int(row["lo"]), int(row["hi"]))] = v

    residual5 = {}
    with RESIDUAL5.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            lo_s, hi_s = row["key"].split(":")
            residual5[(int(lo_s), int(hi_s))] = int(row["verdict"])

    # ifadopted_r5 verdict source, key-level
    known = {key: v for key, (v, _n) in cache.items()}
    for i, v in receipt_verdicts.items():
        lo, hi = s5_masks[i]
        known[(lo, hi)] = v
    known.update(ledger_decisive)
    known.update(residual5)

    # bracket classes from the published viable-r5 ranking
    bracket = []
    with VIABLE_R5.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if int(row["unknown_now_ifadopted_r5"]) <= max_unknown:
                bracket.append((int(row["class_index"]), int(row["viable_rank"]),
                                int(row["unknown_now_ifadopted_r5"])))
    audit("A3_bracket_classes", len(bracket) > 0,
          f"max_unknown={max_unknown} classes={len(bracket)} "
          f"unknown_range={min(b[2] for b in bracket)}-{max(b[2] for b in bracket)}")

    # enumerate unknown cost children per bracket class, fail-closed
    key_classes: dict[tuple[int, int], set] = defaultdict(set)
    key_index: dict[tuple[int, int], int] = {}
    per_class_counts = {}
    for ci, _rank, unknown_claim in bracket:
        lo, hi = s4_masks[ci]
        unknown = []
        for j in s4_cost[ci]:
            lo5, hi5 = s5_masks[j]
            key = (lo5, hi5)
            if key in known:
                continue
            unknown.append(key)
            key_classes[key].add(ci)
            key_index[key] = j
        if len(unknown) != unknown_claim:
            raise ValueError(f"class {ci}: unknown {len(unknown)} != viable-r5 claim {unknown_claim}")
        per_class_counts[ci] = len(unknown)
    audit("A4_unknown_counts_match_viable_r5", True,
          f"{len(bracket)} classes re-derived from graph+sources, counts equal")

    # fail-closed: every key genuinely unmeasured, canonical, in-universe, not quarantined
    bad_known = 0
    bad_canon = 0
    bad_universe = 0
    bad_quar = 0
    for key in key_classes:
        if key in known:
            bad_known += 1
        if not is_canonical_safe_s5_key(key):
            bad_canon += 1
        if key not in mask_to_index or mask_to_index[key] != key_index[key]:
            bad_universe += 1
        if key in quarantined:
            bad_quar += 1
    audit("A5_keys_unmeasured_canonical", bad_known == 0 and bad_canon == 0
          and bad_universe == 0 and bad_quar == 0,
          f"keys={len(key_classes)} known={bad_known} noncanonical={bad_canon} "
          f"universe_mismatch={bad_universe} quarantined={bad_quar}")

    # board-verify each key is a legal S5 child of every class it serves
    child_miss = 0
    class_children: dict[int, set] = {}
    for key, classes in key_classes.items():
        for ci in classes:
            if ci not in class_children:
                clo, chi_ = s4_masks[ci]
                class_children[ci] = {(c & ((1 << 64) - 1), c >> 64)
                                       for c in board.children(clo | (chi_ << 64))}
            if key not in class_children[ci]:
                child_miss += 1
    audit("A6_board_child_attribution", child_miss == 0,
          f"key-class pairs checked={sum(len(v) for v in key_classes.values())} misses={child_miss}")

    # legal move counts for measurement planning
    key_legal = {}
    for key in key_classes:
        key_legal[key] = len(board.points(board.legal(key[0] | (key[1] << 64))))

    ranked = sorted(key_classes.items(),
                    key=lambda kv: (-len(kv[1]), kv[0][0], kv[0][1]))

    OUT = EXP / "output"
    out_csv = OUT / f"next-bracket-children-r5-u{max_unknown}.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["priority", "s5_index", "key", "legal", "serves_count",
                    "serves_classes", "serves_unknown_counts"])
        for prio, (key, classes) in enumerate(ranked, 1):
            w.writerow([prio, key_index[key], f"{key[0]}:{key[1]}",
                        key_legal[key], len(classes),
                        " ".join(str(c) for c in sorted(classes)),
                        " ".join(str(per_class_counts[c]) for c in sorted(classes))])

    summary = {
        "schema": "n11-ifadopted-r5-next-bracket-children-v1",
        "max_unknown": max_unknown,
        "bracket_classes": len(bracket),
        "bracket_class_indices": [b[0] for b in bracket],
        "distinct_unknown_children": len(key_classes),
        "sum_class_unknowns": sum(per_class_counts.values()),
        "coverage_histogram": {
            str(k): sum(1 for v in key_classes.values() if len(v) == k)
            for k in sorted({len(v) for v in key_classes.values()}, reverse=True)},
        "epistemic_state": (
            "11x11 empty board UNKNOWN. Planning only: these are the S5 keys "
            "whose exact verdicts would shrink the ifadopted_r5 projection's "
            "next near-free bracket. No verdict asserted or consumed."),
    }
    (OUT / f"next-bracket-summary-r5-u{max_unknown}.json").write_text(
        json.dumps(summary, indent=1, sort_keys=True), encoding="utf-8")
    (OUT / "audit-log-next-bracket.txt").write_text(
        "\n".join(AUDIT) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
