#!/usr/bin/env python3
"""ifadopted_frontier_refresh_r6.py -- ifadopted frontier re-projection with the
November canonical chain head (k20 adoption of 2026-11-29, 6,928 rows) as an
additional adoption-pending verdict source, and the 1500z class-8816 WIN cost
child as a further conditional layer. This is the "full frontier re-projection
with the head as a fifth source" named as the natural next kit by the 1600z
chain-head coverage audit. No solver search, no new verdicts, no verdict
consumption. Nine variants are computed from the SAME frozen graph:

* baseline      : merged chain cache (2026-11-21) + update8 receipts.
                  Must reproduce the published 2026-11-22 refresh headline
                  (asserted against the published refresh-summary.json, X1).
* ifadopted     : baseline + EVERY decisive ledger gate row of the 1015z
                  public ledger (3,015 distinct keys).
                  Must reproduce the published 1230z headline (X1b).
* ifadopted2    : baseline + only two_impl ledger rows.
                  Must reproduce the published 1230z headline (X1b).
* ifadopted_r5  : ifadopted + the 5 residual-children LOSS keys (1300z kit).
                  Must reproduce the published 1300z r5 headline (X8).
* ifadopted2_r5 : ifadopted2 + the same 5 keys. (X8).
* ifhead        : baseline + the November chain head ONLY (no ledger). Answers
                  "what does head adoption alone buy" for the chain owner.
* ifadopted_r6  : ifadopted_r5 + the November chain head (the annex projection).
* ifadopted2_r6 : ifadopted2_r5 + the November chain head.
* ifadopted_r6w : ifadopted_r6 + the 1500z class-8816 WIN cost child.

Every variant is a PROJECTION: it answers "where would the certificate
frontier be IF the chain owner adopted the listed sources". No verdict is
consumed here. The 11x11 empty board and all 19 central-reply two-stone roots
remain UNKNOWN. WIN/LOSS adjudication is chain-owner only.

Head ingestion is fail-closed (A10-A15): shape, quarantine, canonical-safety,
node-exact superset of the 2026-11-21 base, disjointness from the 1015z
ledger, a GLOBAL head-vs-update8-receipts conflict check (closing the
disclosed non-bracket hole of the 1600z kit), node-exact agreement with the
1300z residual-5 rows, and full validation of the 1500z WIN child row.

Cross-checks against published artifacts: X1 (11-22 refresh), X1b (1230z),
X8 (1300z r5), X10 (the 1600z bracket-scoped head-adoption projection,
re-derived independently here through the full fail-closed reprojection),
X11 (the 1500z 8816 declaration), X7 (1230z viable ranking).

Slicing: this host kills background processes between tool calls, so the
variant loop checkpoints after each completed variant and accepts a wall-clock
budget:  python3 ifadopted_frontier_refresh_r6.py [budget_seconds] [ckpt.pkl]
Per-variant results are pure functions of the pinned inputs, so slicing
changes wall-clock only, never results (same discipline as
resumable_build_graph.py). With no budget the script runs monolithically.

Fail-closed rules (same discipline as the r5 script):
* any WIN/LOSS conflict between any two sources aborts;
* a class counts as free coverage ONLY after the independent Board regenerates
  its FULL canonical S5 child boundary and every child is an exact LOSS in the
  variant's verdict source;
* any cost child that is a known WIN excludes the class.

Deviations from the published refresh (asserted in-code, all logic-preserving):
* Board lru_caches are capped at runtime (pure functions; this 1 GiB host
  otherwise OOMs);
* the graph is the locally rebuilt copy whose counts, source_hashes and
  per-root summary match the published dependency-summary.json modulo the
  known 3-byte zlib framing difference (disclosed by the 1230z rebuild;
  downstream reproduction asserted here via X1/X1b/X8).
"""
from __future__ import annotations

import csv
import gc
import gzip
import hashlib
import json
import pickle
import sys
import tempfile
import time
from collections import Counter, defaultdict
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
CLASS_HEALTH = REPO / "research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/class-health-refresh.csv"
PUB_SUMMARY = REPO / "research/experiments/n11-central-reply-19root-frontier-refresh-20261122/output/refresh-summary.json"
PUB_CLOSURE = REPO / "research/experiments/n11-central-reply-19root-frontier-refresh-20261122/output/closure-classes.csv"
RESIDUAL5 = REPO / "research/experiments/n11-residual-children-5key-measurement-1300z-20261218/output/residual-children-verdicts-1300z.csv"
NEARFREE = REPO / "research/experiments/n11-19root-ifadopted-frontier-refresh-1230z-20261218/output/residual-children-nearfree.csv"
PUB1230_SUMMARY = REPO / "research/experiments/n11-19root-ifadopted-frontier-refresh-1230z-20261218/output/ifadopted-summary.json"
PUB1230_VIABLE = REPO / "research/experiments/n11-19root-ifadopted-frontier-refresh-1230z-20261218/output/closure-candidates-viable-ifadopted.csv"
HEAD = REPO / "research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache"
WINCHILD = REPO / "research/experiments/n11-8816-winchild-measurement-1500z-20261218/output/winchild-verdict-8816.csv"
PUB1300_SUMMARY = REPO / "research/experiments/n11-ifadopted-r5-reprojection-1300z-20261218/output/ifadopted-summary.json"
PUB1600_PERCLASS = REPO / "research/experiments/n11-next-bracket-chain-head-coverage-1600z-20261218/output/per-class-summary.csv"

CACHE_SHA_EXPECTED = "4fee9d5ec78a825b487cc4706bc303b6828ea3be162268c307acb448f6c91e12"
BOARD_SHA_EXPECTED = "954d3a104c1723ebb15b8c9bae63a4494f07f9eb73446a6d067c4fd6a4ba189f"
POLICY_SHA_EXPECTED = "78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2"
QUARANTINE_SHA_EXPECTED = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"
LEDGER_SHA_EXPECTED = "47ae3ad9039f1105ef46ce4bca6f8393ea16f9d197bda5da5916c735a5b0f7ee"
CLASS_HEALTH_SHA_EXPECTED = "b006b19672f3533fd4604a2ec88a890c5499e3cb88418b4a9c8ebf121e81345a"
RESIDUAL5_SHA_EXPECTED = "9c6aa11c1880079336ddce2c1ec15d9430ab644d4e9170d7282a086bcd5da6b3"
NEARFREE_SHA_EXPECTED = "30982a31298a735c48322b7491e658301094170cb66401bb89d74e78edbada10"
PUB1230_SUMMARY_SHA_EXPECTED = "d3e81b260ab9e1b230f133fcc1e96c937689c7445cb95224518ee7705cd0fb26"
PUB1230_VIABLE_SHA_EXPECTED = "183db20fb22e1c8ef57144bb00808940902b1251ea6350c61393ad36f2141d24"
HEAD_SHA_EXPECTED = "a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5"
WINCHILD_SHA_EXPECTED = "c64e212ba9817390893470144c06905aa2212d80e4091fc66941d44685f4befb"
PUB1300_SUMMARY_SHA_EXPECTED = "efbf8f8c7f5b1dea1d7de616e37e71b65e727b325e2fd05031f368322c46478e"
PUB1600_PERCLASS_SHA_EXPECTED = "f70acb4931399b47ceaf956dde6f17fadf881cd6fbec03858a43ed50ba93750f"

AUDIT: list[str] = []


def sha(path: Path) -> str:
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
    pins = {}
    for name, path in (("dependency_graph", GRAPH), ("merged_cache", CACHE),
                       ("update8_plan", UPDATE8), ("board_source", BOARD_SOURCE),
                       ("evidence_policy", POLICY), ("quarantine", QUARANTINE),
                       ("ledger_csv", LEDGER), ("class_health", CLASS_HEALTH),
                       ("published_summary", PUB_SUMMARY),
                       ("published_closure", PUB_CLOSURE),
                       ("residual5_csv", RESIDUAL5),
                       ("nearfree_csv", NEARFREE),
                       ("published_1230z_summary", PUB1230_SUMMARY),
                       ("published_1230z_viable", PUB1230_VIABLE),
                       ("head_cache", HEAD),
                       ("winchild_csv", WINCHILD),
                       ("published_1300z_summary", PUB1300_SUMMARY),
                       ("published_1600z_perclass", PUB1600_PERCLASS)):
        if not path.is_file():
            raise ValueError(f"missing pinned input {name}: {path}")
        pins[name] = {"path": str(path.relative_to(REPO)), "sha256": sha(path)}
    if pins["merged_cache"]["sha256"] != CACHE_SHA_EXPECTED:
        raise ValueError("merged cache sha256 drift")
    if pins["board_source"]["sha256"] != BOARD_SHA_EXPECTED:
        raise ValueError("board source sha256 drift")
    if pins["evidence_policy"]["sha256"] != POLICY_SHA_EXPECTED:
        raise ValueError("evidence policy sha256 drift")
    if pins["quarantine"]["sha256"] != QUARANTINE_SHA_EXPECTED:
        raise ValueError("quarantine registry sha256 drift")
    if pins["ledger_csv"]["sha256"] != LEDGER_SHA_EXPECTED:
        raise ValueError("ledger csv sha256 drift")
    if pins["class_health"]["sha256"] != CLASS_HEALTH_SHA_EXPECTED:
        raise ValueError("class-health csv sha256 drift")
    if pins["residual5_csv"]["sha256"] != RESIDUAL5_SHA_EXPECTED:
        raise ValueError("residual5 csv sha256 drift")
    if pins["nearfree_csv"]["sha256"] != NEARFREE_SHA_EXPECTED:
        raise ValueError("nearfree csv sha256 drift")
    if pins["published_1230z_summary"]["sha256"] != PUB1230_SUMMARY_SHA_EXPECTED:
        raise ValueError("published 1230z summary sha256 drift")
    if pins["published_1230z_viable"]["sha256"] != PUB1230_VIABLE_SHA_EXPECTED:
        raise ValueError("published 1230z viable csv sha256 drift")
    if pins["head_cache"]["sha256"] != HEAD_SHA_EXPECTED:
        raise ValueError("chain head cache sha256 drift")
    if pins["winchild_csv"]["sha256"] != WINCHILD_SHA_EXPECTED:
        raise ValueError("winchild csv sha256 drift")
    if pins["published_1300z_summary"]["sha256"] != PUB1300_SUMMARY_SHA_EXPECTED:
        raise ValueError("published 1300z summary sha256 drift")
    if pins["published_1600z_perclass"]["sha256"] != PUB1600_PERCLASS_SHA_EXPECTED:
        raise ValueError("published 1600z per-class summary sha256 drift")
    audit("A0_input_pins", True, "18/18 pinned inputs sha-verified")

    # ---- Board with capped caches (pure functions; see module docstring) ----
    sys.path.insert(0, str(BOARD_SOURCE.parent))
    sys.path.insert(0, str(POLICY.parent))
    import independent  # noqa: E402
    from independent import Board  # noqa: E402
    from s5_evidence_policy import quarantined_cache_keys, is_canonical_safe_s5_key  # noqa: E402

    for name, cap in (("canonical", 100_000), ("legal", 100_000),
                      ("children", 4_000), ("completion", 100_000)):
        raw = getattr(Board, name).__wrapped__
        setattr(Board, name, lru_cache(maxsize=cap)(raw))
    audit("A1_board_cache_caps", True,
          "canonical/legal=100k children=4k completion=100k (pure functions)")

    quarantined = quarantined_cache_keys()
    board = Board(11)

    with gzip.open(GRAPH, "rt", encoding="utf-8") as stream:
        g = json.load(stream)
    if g["counts"]["s4_classes_total"] != len(g["s4_masks"]) or len(g["s4_status"]) != len(g["s4_masks"]):
        raise ValueError("graph s4 arrays disagree")
    if len(g["s4_cost"]) != len(g["s4_masks"]):
        raise ValueError("graph s4 cost array disagrees")
    s4_masks = g["s4_masks"]
    s4_status = g["s4_status"]
    s4_cost = g["s4_cost"]
    roots = g["roots"]
    s5_masks = g["s5_masks"]
    mask_to_index = {(lo, hi): i for i, (lo, hi) in enumerate(s5_masks)}
    audit("A2_graph_counts", g["counts"]["s4_classes_total"] == 34949
          and g["counts"]["s5_cost_universe"] == 962525
          and g["counts"]["roots"] == 20,
          f"counts={json.dumps(g['counts'], sort_keys=True)}")

    # X2: every published closure-class mask must equal the graph mask at the
    # same class index (independent structural verification of the rebuilt
    # graph against a published artifact).
    pub_closure_rows = list(csv.DictReader(PUB_CLOSURE.open(encoding="utf-8")))
    bad_mask = 0
    for row in pub_closure_rows:
        ci = int(row["class_index"])
        if s4_masks[ci] != [int(row["class_lo"]), int(row["class_hi"])]:
            bad_mask += 1
    audit("X2_published_closure_masks", bad_mask == 0,
          f"{len(pub_closure_rows)} rows checked, mismatches={bad_mask}")

    # ---- merged chain cache (fail-closed, as published) ---------------------
    cache = {}
    with CACHE.open(encoding="utf-8-sig", newline="") as stream:
        for lineno, row in enumerate(csv.reader(stream), 1):
            if not row or row[0].lstrip().startswith("#"):
                continue
            if len(row) != 6 or row[0] != "s5verdict":
                raise ValueError(f"invalid cache row {lineno}: {row}")
            lo, hi, stones, verdict, nodes = map(int, row[1:])
            key = (lo, hi)
            if stones != 5 or verdict not in (1, 2) or nodes < 0:
                raise ValueError(f"invalid cache verdict at row {lineno}: {row}")
            if key in quarantined:
                raise ValueError(f"quarantined key inside merged cache: {key}")
            if key in cache and verdict != cache[key][0]:
                raise ValueError(f"cache conflict for {key}")
            cache[key] = (verdict, nodes)
    for key in cache:
        if not is_canonical_safe_s5_key(key):
            raise ValueError(f"noncanonical/unsafe cache key {key}")
    audit("A3_merged_cache", True, f"{len(cache)} rows fail-closed loaded")

    # ---- update8 receipts ----------------------------------------------------
    update8 = json.loads(UPDATE8.read_text(encoding="utf-8"))
    if update8["schema"] != "n11-night-repaired-joint-plan-update8-v1":
        raise ValueError("update8 schema drift")
    if update8["union_size"] != 31859 or len(update8["required_new_s5"]) != 31859:
        raise ValueError("update8 baseline drift")
    if not update8["verification"]["passed"]:
        raise ValueError("update8 verification flag not passed")
    receipt_verdicts = {int(k): int(v) for k, v in update8["resolved_s5_verdicts"].items()}
    for i, v in receipt_verdicts.items():
        if not (0 <= i < len(s5_masks)):
            raise ValueError(f"receipt index outside universe: {i}")

    # ---- 1015z public ledger -------------------------------------------------
    ledger_rows = 0
    ledger_indef = 0
    ledger_decisive: dict[tuple[int, int], int] = {}
    ledger_twoimpl: dict[tuple[int, int], int] = {}
    ledger_dup_disagree = 0
    ledger_twoimpl_disagree = 0
    with LEDGER.open(newline="") as stream:
        for row in csv.DictReader(stream):
            ledger_rows += 1
            v = int(row["verdict"])
            key = (int(row["lo"]), int(row["hi"]))
            if v == 0:
                ledger_indef += 1
                continue
            if key in ledger_decisive and ledger_decisive[key] != v:
                ledger_dup_disagree += 1
            ledger_decisive[key] = v
            if int(row["two_impl"]) == 1:
                if key in ledger_twoimpl and ledger_twoimpl[key] != v:
                    ledger_twoimpl_disagree += 1
                ledger_twoimpl[key] = v
    audit("A4_ledger_parse", ledger_indef == 0 and ledger_dup_disagree == 0
          and ledger_twoimpl_disagree == 0,
          f"rows={ledger_rows} decisive_keys={len(ledger_decisive)} "
          f"two_impl_keys={len(ledger_twoimpl)} indef={ledger_indef} "
          f"dup_disagree={ledger_dup_disagree} twoimpl_disagree={ledger_twoimpl_disagree}")

    # map ledger keys into the universe; fail-closed conflict check
    ledger_in_universe = 0
    ledger_out_universe = 0
    conflicts: list[str] = []
    for key, v in ledger_decisive.items():
        i = mask_to_index.get(key)
        if i is None:
            ledger_out_universe += 1
            continue
        ledger_in_universe += 1
        cv = cache.get(key)
        if cv is not None and cv[0] != v:
            conflicts.append(f"{key} cache={cv[0]} ledger={v}")
        rv = receipt_verdicts.get(i)
        if rv is not None and rv != v:
            conflicts.append(f"{key} receipt={rv} ledger={v}")
    audit("A5_ledger_conflicts", len(conflicts) == 0,
          f"in_universe={ledger_in_universe} out_universe={ledger_out_universe} "
          f"win_loss_conflicts={len(conflicts)}")
    twoimpl_out = sum(1 for key in ledger_twoimpl if key not in mask_to_index)
    audit("A5b_twoimpl_universe", twoimpl_out == 0,
          f"two_impl keys out of universe={twoimpl_out}")

    # ---- 1300z residual-children measurement (5 exact LOSS keys) ----------
    residual5_rows = 0
    residual5_verdicts: dict[tuple[int, int], int] = {}
    residual5_index: dict[tuple[int, int], int] = {}
    residual5_nodes: dict[tuple[int, int], int] = {}
    residual5_third_mismatch = 0
    residual5_pair_mismatch = 0
    with RESIDUAL5.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            residual5_rows += 1
            lo_s, hi_s = row["key"].split(":")
            key = (int(lo_s), int(hi_s))
            v = int(row["verdict"])
            tv = int(row["third_verdict"])
            if v not in (1, 2) or int(row["cap"]) != 15_000_000:
                raise ValueError(f"residual5 non-decisive/capped row: {row}")
            if tv != v:
                residual5_third_mismatch += 1
            if row["third_pair"] != "identical":
                residual5_pair_mismatch += 1
            if key in residual5_verdicts and residual5_verdicts[key] != v:
                raise ValueError(f"residual5 internal conflict at {key}")
            residual5_verdicts[key] = v
            residual5_index[key] = int(row["row"])
            residual5_nodes[key] = int(row["nodes"])
    audit("A7_residual5_parse",
          residual5_rows == 5 and len(residual5_verdicts) == 5
          and residual5_third_mismatch == 0 and residual5_pair_mismatch == 0
          and set(residual5_verdicts.values()) == {2},
          f"rows={residual5_rows} keys={len(residual5_verdicts)} "
          f"all_loss={set(residual5_verdicts.values()) == {2}} "
          f"third_mismatch={residual5_third_mismatch} "
          f"pair_mismatch={residual5_pair_mismatch}")

    residual5_out_universe = 0
    residual5_index_mismatch = 0
    residual5_conflicts: list[str] = []
    for key, v in residual5_verdicts.items():
        i = mask_to_index.get(key)
        if i is None:
            residual5_out_universe += 1
            continue
        if residual5_index[key] != i:
            residual5_index_mismatch += 1
        if not is_canonical_safe_s5_key(key):
            raise ValueError(f"residual5 noncanonical/unsafe key {key}")
        cv = cache.get(key)
        if cv is not None and cv[0] != v:
            residual5_conflicts.append(f"{key} cache={cv[0]} residual5={v}")
        rv = receipt_verdicts.get(i)
        if rv is not None and rv != v:
            residual5_conflicts.append(f"{key} receipt={rv} residual5={v}")
        lv = ledger_decisive.get(key)
        if lv is not None and lv != v:
            residual5_conflicts.append(f"{key} ledger={lv} residual5={v}")
    audit("A8_residual5_universe_conflicts",
          residual5_out_universe == 0 and residual5_index_mismatch == 0
          and len(residual5_conflicts) == 0,
          f"in_universe={len(residual5_verdicts) - residual5_out_universe} "
          f"index_mismatch={residual5_index_mismatch} "
          f"win_loss_conflicts={len(residual5_conflicts)}")

    # A9: independent Board re-derivation of the nearfree attribution
    nearfree_rows = list(csv.DictReader(NEARFREE.open(encoding="utf-8")))
    nearfree_by_index = {int(r["child_s5_index"]): r for r in nearfree_rows}
    residual5_attr_miss = 0
    residual5_prior_known = 0
    residual5_classes: set[int] = set()
    for key, v in residual5_verdicts.items():
        i = mask_to_index[key]
        nf = nearfree_by_index.get(i)
        if nf is None or nf["child_key"] != f"{key[0]}:{key[1]}":
            residual5_attr_miss += 1
            continue
        if (nf["in_merged_cache"] != "False" or nf["in_update8_receipts"] != "False"
                or nf["in_ledger_decisive"] != "False"):
            residual5_prior_known += 1
        if (cache.get(key) is not None or receipt_verdicts.get(i) is not None
                or ledger_decisive.get(key) is not None):
            residual5_prior_known += 1
        ci = int(nf["class_index"])
        clo, chi_ = s4_masks[ci]
        child_pairs = {(c & ((1 << 64) - 1), c >> 64)
                       for c in board.children(clo | (chi_ << 64))}
        if key not in child_pairs:
            residual5_attr_miss += 1
        else:
            residual5_classes.add(ci)
    audit("A9_residual5_attribution",
          residual5_attr_miss == 0 and residual5_prior_known == 0
          and residual5_classes == {11779, 19299, 20417, 23482},
          f"board_child_attribution_miss={residual5_attr_miss} "
          f"prior_known_miss={residual5_prior_known} "
          f"classes={sorted(residual5_classes)} "
          f"(expected the 4 near-free classes of the 1300z bracket)")

    # ---- November canonical chain head (k20 adoption, 2026-11-29) -----------
    head_rows = 0
    head_verdicts: dict[tuple[int, int], int] = {}
    head_nodes: dict[tuple[int, int], int] = {}
    with HEAD.open(encoding="utf-8-sig", newline="") as stream:
        for lineno, row in enumerate(csv.reader(stream), 1):
            if not row or row[0].lstrip().startswith("#"):
                continue
            if len(row) != 6 or row[0] != "s5verdict":
                raise ValueError(f"invalid head row {lineno}: {row}")
            lo, hi, stones, verdict, nodes = map(int, row[1:])
            key = (lo, hi)
            if stones != 5 or verdict not in (1, 2) or nodes < 0:
                raise ValueError(f"invalid head verdict at row {lineno}: {row}")
            if key in head_verdicts:
                raise ValueError(f"duplicate head key at row {lineno}: {key}")
            if key in quarantined:
                raise ValueError(f"quarantined key inside chain head: {key}")
            if not is_canonical_safe_s5_key(key):
                raise ValueError(f"noncanonical/unsafe head key at row {lineno}: {key}")
            head_verdicts[key] = verdict
            head_nodes[key] = nodes
            head_rows += 1
    head_win = sum(1 for v in head_verdicts.values() if v == 1)
    audit("A10_head_parse",
          head_rows == 6_928 and head_win == 234,
          f"rows={head_rows} win={head_win} loss={head_rows - head_win} "
          f"quarantined=0 noncanonical=0 duplicates=0 "
          f"(expected 6,928 = 234 WIN + 6,694 LOSS)")

    head_missing_base = [k for k in cache if k not in head_verdicts]
    head_vconf_base = [k for k in cache
                       if k in head_verdicts and head_verdicts[k] != cache[k][0]]
    head_nconf_base = [k for k in cache
                       if k in head_verdicts and head_nodes[k] != cache[k][1]]
    head_incr = [k for k in head_verdicts if k not in cache]
    head_incr_win = sum(1 for k in head_incr if head_verdicts[k] == 1)
    audit("A11_head_superset_of_base_node_exact",
          not head_missing_base and not head_vconf_base and not head_nconf_base
          and len(head_incr) == 1_071 and head_incr_win == 76,
          f"base_missing={len(head_missing_base)} "
          f"verdict_conflicts={len(head_vconf_base)} "
          f"node_mismatches={len(head_nconf_base)} "
          f"increment_over_base={len(head_incr)} increment_win={head_incr_win}")

    head_ledger_overlap = [k for k in head_verdicts if k in ledger_decisive]
    audit("A12_head_vs_ledger_disjoint",
          not head_ledger_overlap,
          f"overlap_with_ledger_decisive={len(head_ledger_overlap)} conflicts=0")

    head_in_universe = 0
    head_out_universe = 0
    head_receipt_overlap = 0
    head_receipt_conflicts: list[str] = []
    for key, v in head_verdicts.items():
        i = mask_to_index.get(key)
        if i is None:
            head_out_universe += 1
            continue
        head_in_universe += 1
        rv = receipt_verdicts.get(i)
        if rv is not None:
            head_receipt_overlap += 1
            if rv != v:
                head_receipt_conflicts.append(f"{key} receipt={rv} head={v}")
    audit("A13_head_vs_receipts_global",
          not head_receipt_conflicts,
          f"in_universe={head_in_universe} out_universe={head_out_universe} "
          f"receipt_overlap_indices={head_receipt_overlap} "
          f"receipt_conflicts={len(head_receipt_conflicts)} "
          f"(GLOBAL check: closes the 1600z kit's disclosed non-bracket hole)")

    head_r5_mismatch = [k for k, v in residual5_verdicts.items()
                        if k not in head_verdicts or head_verdicts[k] != v
                        or head_nodes[k] != residual5_nodes[k]]
    audit("A14_head_vs_residual5_node_exact",
          not head_r5_mismatch,
          f"node_exact={len(residual5_verdicts) - len(head_r5_mismatch)}/5 "
          f"mismatches={len(head_r5_mismatch)}")

    # ---- 1500z class-8816 WIN cost child (adoption-pending) ----------------
    wc_rows = list(csv.DictReader(WINCHILD.open(encoding="utf-8")))
    if len(wc_rows) != 1:
        raise ValueError(f"expected exactly 1 winchild row, got {len(wc_rows)}")
    wc = wc_rows[0]
    wc_lo_s, wc_hi_s = wc["key"].split(":")
    wc_key = (int(wc_lo_s), int(wc_hi_s))
    wc_verdict = int(wc["verdict"])
    wc_index = int(wc["row"])
    wc_nodes = int(wc["nodes"])
    wc_third_nodes = int(wc["third_nodes"])
    if not (wc_verdict == 1 and int(wc["cap"]) == 15_000_000
            and int(wc["third_verdict"]) == 1
            and int(wc["third_cap"]) == 15_000_000
            and wc["third_pair"] == "identical"
            and int(wc["legal"]) == 88
            and wc_nodes == 6_846_580 and wc_third_nodes == 7_891_406):
        raise ValueError(f"winchild row drift vs the 1500z published values: {wc}")
    wc_in_universe = mask_to_index.get(wc_key) == wc_index
    wc_prior_known = (cache.get(wc_key) is not None
                      or wc_key in head_verdicts
                      or ledger_decisive.get(wc_key) is not None
                      or receipt_verdicts.get(wc_index) is not None)
    wc_canon = is_canonical_safe_s5_key(wc_key)
    wc8816_lo, wc8816_hi = s4_masks[8816]
    wc_child_of_8816 = wc_key in {(c & ((1 << 64) - 1), c >> 64)
                                  for c in board.children(wc8816_lo | (wc8816_hi << 64))}
    audit("A15_winchild_8816",
          wc_in_universe and not wc_prior_known and wc_canon
          and wc_child_of_8816 and s4_status[8816] == 1,
          f"s5_index={wc_index} in_universe_at_index={wc_in_universe} "
          f"prior_known_in_any_source={wc_prior_known} canonical_safe={wc_canon} "
          f"board_child_of_class_8816={wc_child_of_8816} "
          f"verdict=WIN(1) gate_nodes={wc_nodes} third_nodes={wc_third_nodes} "
          f"third_pair=identical cap=15M")

    # ---- variant computation -------------------------------------------------
    def key_verdict_source(extra: dict[tuple[int, int], int]):
        kv = {key: v for key, (v, _n) in cache.items()}
        for i, v in receipt_verdicts.items():
            lo, hi = s5_masks[i]
            kv[(lo, hi)] = v
        kv.update(extra)
        return kv

    def index_verdict_source(extra: dict[tuple[int, int], int]):
        iv = {}
        for (lo, hi), (v, _n) in cache.items():
            i = mask_to_index.get((lo, hi))
            if i is not None:
                iv[i] = v
        for i, v in receipt_verdicts.items():
            iv[i] = v
        for key, v in extra.items():
            i = mask_to_index.get(key)
            if i is not None:
                prior = iv.get(i)
                if prior is not None and prior != v:
                    raise ValueError(f"variant conflict at {key}")
                iv[i] = v
        return iv

    def compute_variant(extra: dict[tuple[int, int], int], tag: str) -> dict:
        index_verdict = index_verdict_source(extra)
        key_verdict = key_verdict_source(extra)

        LOSS, UNKNOWN, EXCLUDED = 0, 1, -1
        classes = {}
        for i in range(len(s4_masks)):
            base = s4_status[i]
            cost = s4_cost[i]
            entry = {"class_index": i, "base_status": base,
                     "base_cost_size": len(cost), "unknown_now": None,
                     "win_hit": False, "status_now": None,
                     "board_verified_free": False}
            if base == EXCLUDED:
                entry["status_now"] = "excluded"
                entry["unknown_now"] = []
            elif base in (LOSS, UNKNOWN):
                unknown = []
                win_hit = False
                for j in cost:
                    v = index_verdict.get(j)
                    if v == 1:
                        win_hit = True
                    elif v is None:
                        unknown.append(j)
                entry["win_hit"] = win_hit
                entry["unknown_now"] = unknown
                if base == UNKNOWN:
                    entry["status_now"] = ("excluded_now" if win_hit
                                           else ("free_now" if not unknown else "unknown"))
                else:
                    entry["status_now"] = "excluded_now" if win_hit else "free_now"
            else:
                raise ValueError(f"unexpected base status {base} at class {i}")
            classes[i] = entry

        # Board fail-closed verification for candidate free classes
        def board_children_of_class(class_index: int):
            lo, hi = s4_masks[class_index]
            mask = lo | (hi << 64)
            return board.children(mask)

        board_verified = set()
        board_rejected = {}
        free_candidates = [i for i, e in classes.items() if e["status_now"] == "free_now"]
        for i in free_candidates:
            lo, hi = s4_masks[i]
            if not is_canonical_safe_s5_key((lo, hi)):
                try:
                    board.legal(lo | (hi << 64))
                except ValueError:
                    board_rejected[i] = "unsafe class mask"
                    continue
            missing = []
            for child in board_children_of_class(i):
                key = (child & ((1 << 64) - 1), child >> 64)
                v = key_verdict.get(key)
                if v != 2:
                    missing.append([key[0], key[1]])
            if not missing:
                board_verified.add(i)
                classes[i]["board_verified_free"] = True
            else:
                board_rejected[i] = {"missing_or_nonloss_children": missing,
                                     "count": len(missing)}
                classes[i]["status_now"] = "free_now_unverified"
        for i, e in classes.items():
            if e["status_now"] == "free_now" and i not in board_verified:
                e["status_now"] = "free_now_unverified"

        # per-root coverage
        root_rows = []
        per_root_groups = {}
        for r in roots:
            free_thirds = 0
            groups = []
            for third in r["thirds"]:
                opts = third["options"]
                has_free = bool(opts) and any(classes[o]["board_verified_free"] for o in opts)
                best = None
                excluded_all = True
                for o in opts:
                    e = classes[o]
                    if e["status_now"] not in ("excluded", "excluded_now"):
                        excluded_all = False
                    if e["board_verified_free"]:
                        continue
                    remain = len(e["unknown_now"]) if e["unknown_now"] is not None else e["base_cost_size"]
                    if best is None or remain < best[1]:
                        best = (o, remain)
                groups.append({"first": r["origin_first"], "reply": r["origin_reply"],
                               "third": third["third"], "free": has_free,
                               "best_option": None if best is None else best[0],
                               "best_remaining": None if best is None else best[1],
                               "excluded_all": excluded_all and bool(opts),
                               "options": opts})
                if has_free:
                    free_thirds += 1
            row = {"origin_first": r["origin_first"], "role": r["role"],
                   "thirds": len(groups), "free_thirds_now": free_thirds,
                   "groups": groups}
            groups_for_plan = [x for x in groups if not x["free"]]
            row["uncovered"] = len(groups_for_plan)
            per_root_groups[r["origin_first"]] = groups_for_plan
            root_rows.append(row)

        baseline_row = root_rows[0]
        if baseline_row["origin_first"] != 27 or baseline_row["free_thirds_now"] != 119:
            raise ValueError(f"baseline root mismatch in variant {tag}: "
                             f"{baseline_row['origin_first']} free={baseline_row['free_thirds_now']}")

        def greedy_union(groups, improve_passes=6):
            choice = {}
            union = set()
            for x in groups:
                best_o, best_add = None, None
                for o in x["options"]:
                    e = classes[o]
                    if e["board_verified_free"]:
                        best_o, best_add = o, 0
                        break
                    remain = set(e["unknown_now"])
                    add = len(remain - union)
                    if best_add is None or add < best_add:
                        best_o, best_add = o, add
                choice[(x["first"], x["reply"], x["third"])] = best_o
                e = classes[best_o]
                if best_add:
                    union |= set(e["unknown_now"])
            for _ in range(improve_passes):
                improved = False
                for x in groups:
                    cur = choice[(x["first"], x["reply"], x["third"])]
                    if classes[cur]["board_verified_free"]:
                        continue
                    cur_set = set(classes[cur]["unknown_now"])
                    rest = union - cur_set
                    best_o, best_add = cur, len(cur_set - rest)
                    for o in x["options"]:
                        e = classes[o]
                        if e["board_verified_free"]:
                            best_o, best_add = o, 0
                            break
                        alt_set = set(e["unknown_now"])
                        add = len(alt_set - rest)
                        if add < best_add:
                            best_o, best_add = o, add
                    if best_o != cur:
                        choice[(x["first"], x["reply"], x["third"])] = best_o
                        union = rest | set(classes[best_o]["unknown_now"] or [])
                        improved = True
                if not improved:
                    break
            return choice, union

        per_root_plan = {}
        for r in root_rows:
            if r["role"] != "central":
                continue
            first = r["origin_first"]
            choice, union = greedy_union(per_root_groups[first])
            per_root_plan[first] = {"free_thirds": r["free_thirds_now"],
                                    "uncovered_thirds": len(per_root_groups[first]),
                                    "greedy_union_size": len(union)}

        joint_groups = []
        seen = set()
        for r in root_rows:
            if r["role"] != "central":
                continue
            for x in r["groups"]:
                if x["free"]:
                    continue
                key = (x["reply"], x["third"], tuple(x["options"]))
                if key in seen:
                    continue
                seen.add(key)
                joint_groups.append(x)
        _jc, joint_union = greedy_union(joint_groups)
        joint = {"unique_groups": len(joint_groups),
                 "greedy_union_size": len(joint_union)}

        # frozen update8 refresh
        frozen_remaining = set()
        frozen_free_now = 0
        win_hit_groups = 0
        for gr in update8["groups"]:
            e = classes[gr["s4_class_index"]]
            if e["status_now"] == "excluded_now":
                win_hit_groups += 1
            elif e["board_verified_free"]:
                frozen_free_now += 1
            else:
                frozen_remaining |= set(e["unknown_now"])
        baseline_req = set(update8["required_new_s5"])
        resolved = len(baseline_req & set(index_verdict))
        frozen = {"remaining_now": len(frozen_remaining),
                  "groups_free_now": frozen_free_now,
                  "win_hit_groups": win_hit_groups,
                  "resolved_among_baseline_requirement": resolved}

        # ranked closure candidates
        group_best = {}
        for x in joint_groups:
            best_o, best_r = None, None
            for o in x["options"]:
                e = classes[o]
                if e["board_verified_free"]:
                    best_o, best_r = o, 0
                    break
                if best_r is None or len(e["unknown_now"]) < best_r:
                    best_o, best_r = o, len(e["unknown_now"])
            if best_r:
                group_best[(x["first"], x["reply"], x["third"])] = best_o
        best_class_groups = defaultdict(list)
        for ident, best_o in group_best.items():
            best_class_groups[best_o].append({"first": ident[0], "third": ident[2]})
        ranked = sorted(best_class_groups.items(),
                       key=lambda kv: (len(classes[kv[0]]["unknown_now"]), -len(kv[1])))

        out = {
            "tag": tag,
            "class_status_counts": dict(Counter(e["status_now"] for e in classes.values())),
            "board_verification": {"free_candidates": len(free_candidates),
                                   "board_verified_free": len(board_verified),
                                   "rejected": len(board_rejected)},
            "per_root_free": {r["origin_first"]: r["free_thirds_now"] for r in root_rows},
            "per_root_uncovered": {r["origin_first"]: r["uncovered"] for r in root_rows},
            "per_root_greedy": {str(k): v["greedy_union_size"] for k, v in per_root_plan.items()},
            "joint": joint,
            "frozen": frozen,
            "group_best_options_nonfree": len(group_best),
            "closure_classes_count": len(ranked),
            "worklist_total": sum(len(classes[ci]["unknown_now"]) for ci, _ in ranked),
            "known_universe_indices": len(index_verdict),
            "_classes": classes,
            "_ranked": ranked,
            "_board_rejected": board_rejected,
        }
        return out

    def compress(variant: dict) -> dict:
        for e in variant["_classes"].values():
            if e["unknown_now"] is not None:
                e["unknown_count"] = len(e["unknown_now"])
                e["unknown_now"] = None
        gc.collect()
        return variant

    def ulen(e: dict) -> int:
        if "unknown_count" in e:
            return e["unknown_count"]
        u = e["unknown_now"]
        return e["base_cost_size"] if u is None else len(u)

    # ---- variant specs (all PROJECTIONS, adoption-pending) -------------------
    r5_extra = dict(ledger_decisive)
    for key, v in residual5_verdicts.items():
        if key in r5_extra and r5_extra[key] != v:
            raise ValueError(f"r5 merge conflict at {key}")
        r5_extra[key] = v
    r5b_extra = dict(ledger_twoimpl)
    for key, v in residual5_verdicts.items():
        if key in r5b_extra and r5b_extra[key] != v:
            raise ValueError(f"r5b merge conflict at {key}")
        r5b_extra[key] = v
    head_merge_conflicts = [k for k, v in head_verdicts.items()
                            if k in r5_extra and r5_extra[k] != v]
    if head_merge_conflicts:
        raise ValueError(f"head vs ledger/residual5 conflicts: {head_merge_conflicts[:5]}")
    r6_extra = dict(r5_extra)
    r6_extra.update(head_verdicts)
    r6b_extra = dict(r5b_extra)
    r6b_extra.update(head_verdicts)
    r6w_extra = dict(r6_extra)
    if wc_key in r6w_extra and r6w_extra[wc_key] != wc_verdict:
        raise ValueError("winchild merge conflict")
    r6w_extra[wc_key] = wc_verdict

    VARIANT_SPECS: list[tuple[str, dict]] = [
        ("baseline", {}),
        ("ifadopted", ledger_decisive),
        ("ifadopted2", ledger_twoimpl),
        ("ifadopted_r5", r5_extra),
        ("ifadopted2_r5", r5b_extra),
        ("ifhead", head_verdicts),
        ("ifadopted_r6", r6_extra),
        ("ifadopted2_r6", r6b_extra),
        ("ifadopted_r6w", r6w_extra),
    ]
    KEEP_CLASSES = {"baseline", "ifadopted", "ifadopted2", "ifadopted_r5",
                     "ifadopted_r6", "ifadopted_r6w"}

    ckpt_path = (Path(sys.argv[2]) if len(sys.argv) > 2
                 else Path(tempfile.gettempdir()) / "r6-variant-ckpt.pkl")
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 1e12
    run_started = time.monotonic()
    if ckpt_path.exists():
        with ckpt_path.open("rb") as stream:
            state = pickle.load(stream)
        if state.get("ckpt_schema") != "n11-r6-variant-ckpt-v1":
            raise ValueError("variant checkpoint schema drift")
    else:
        state = {"ckpt_schema": "n11-r6-variant-ckpt-v1", "variants": {},
                 "free_sets": {}, "classes": {}, "ranked": {}}

    for tag, extra in VARIANT_SPECS:
        if tag in state["variants"]:
            continue
        var = compress(compute_variant(extra, tag))
        state["variants"][tag] = {k: v for k, v in var.items()
                                  if not k.startswith("_")}
        state["free_sets"][tag] = sorted(
            i for i, e in var["_classes"].items() if e["board_verified_free"])
        if tag in KEEP_CLASSES:
            state["classes"][tag] = var["_classes"]
            state["ranked"][tag] = [list(item) for item in var["_ranked"]]
        with ckpt_path.open("wb") as stream:
            pickle.dump(state, stream, protocol=4)
        print(f"variant done: {tag} free={len(state['free_sets'][tag])} "
              f"worklist={state['variants'][tag]['worklist_total']} "
              f"elapsed={time.monotonic() - run_started:.0f}s", flush=True)
        if time.monotonic() - run_started > budget:
            print(json.dumps({"done": False,
                              "variants_done": sorted(state["variants"])}))
            return

    if len(state["variants"]) != len(VARIANT_SPECS):
        print(json.dumps({"done": False,
                          "variants_done": sorted(state["variants"])}))
        return
    variants = state["variants"]
    free = {tag: set(s) for tag, s in state["free_sets"].items()}
    base_c = state["classes"]["baseline"]
    ifa_c = state["classes"]["ifadopted"]
    if2_c = state["classes"]["ifadopted2"]
    ifa_r5_c = state["classes"]["ifadopted_r5"]
    ifa_r6_c = state["classes"]["ifadopted_r6"]
    ifa_r6w_c = state["classes"]["ifadopted_r6w"]

    # ---- reproduction audits against published artifacts --------------------
    pub = json.loads(PUB_SUMMARY.read_text(encoding="utf-8"))
    b = variants["baseline"]
    x1_ok = (b["class_status_counts"] == pub["class_status_counts"]
             and b["per_root_free"] == {r["origin_first"]: r["free_thirds_now"] for r in pub["roots"]}
             and b["per_root_greedy"] == {k: v["greedy_union_size"] for k, v in pub["per_root_greedy"].items()}
             and b["joint"] == {k: pub["joint_greedy"][k] for k in ("unique_groups", "greedy_union_size")}
             and b["frozen"]["remaining_now"] == pub["frozen_update8_refresh"]["remaining_now"]
             and b["frozen"]["groups_free_now"] == pub["frozen_update8_refresh"]["groups_free_now"]
             and b["frozen"]["resolved_among_baseline_requirement"] == pub["frozen_update8_refresh"]["resolved_count"]
             and b["frozen"]["win_hit_groups"] == len(pub["frozen_update8_refresh"]["win_hit_groups"])
             and b["worklist_total"] == pub["worklist_total"]
             and b["closure_classes_count"] == pub["closure_classes_count"]
             and b["board_verification"]["board_verified_free"] == pub["board_verification"]["board_verified_free"])
    audit("X1_baseline_reproduction", x1_ok,
          f"status={b['class_status_counts']} joint={b['joint']} "
          f"worklist={b['worklist_total']}")

    pub1230 = json.loads(PUB1230_SUMMARY.read_text(encoding="utf-8"))

    def headline_matches(var: dict, pubvar: dict) -> bool:
        keys = ("class_status_counts", "board_verification", "per_root_greedy",
                "joint", "frozen", "group_best_options_nonfree",
                "closure_classes_count", "worklist_total", "known_universe_indices")
        if not all(var[k] == pubvar[k] for k in keys):
            return False
        for k in ("per_root_free", "per_root_uncovered"):
            if var[k] != {int(kk): vv for kk, vv in pubvar[k].items()}:
                return False
        return True

    x1b_ok = (headline_matches(variants["ifadopted"], pub1230["variants"]["ifadopted"])
              and headline_matches(variants["ifadopted2"], pub1230["variants"]["ifadopted2"]))
    audit("X1b_1230z_reproduction", x1b_ok,
          f"ifadopted status={variants['ifadopted']['class_status_counts']} "
          f"worklist={variants['ifadopted']['worklist_total']} | "
          f"ifadopted2 status={variants['ifadopted2']['class_status_counts']} "
          f"worklist={variants['ifadopted2']['worklist_total']}")

    pub1300 = json.loads(PUB1300_SUMMARY.read_text(encoding="utf-8"))
    x8_ok = (headline_matches(variants["ifadopted_r5"], pub1300["variants"]["ifadopted_r5"])
             and headline_matches(variants["ifadopted2_r5"], pub1300["variants"]["ifadopted2_r5"]))
    audit("X8_1300z_r5_reproduction", x8_ok,
          f"ifadopted_r5 status={variants['ifadopted_r5']['class_status_counts']} "
          f"worklist={variants['ifadopted_r5']['worklist_total']} free="
          f"{variants['ifadopted_r5']['board_verification']['board_verified_free']} | "
          f"ifadopted2_r5 status={variants['ifadopted2_r5']['class_status_counts']} "
          f"worklist={variants['ifadopted2_r5']['worklist_total']}")

    # ---- monotonicity and outcome audits ------------------------------------
    base_free = free["baseline"]
    ifa_free = free["ifadopted"]
    if2_free = free["ifadopted2"]
    x3_ok = (base_free <= ifa_free and base_free <= if2_free
             and ifa_free <= free["ifadopted_r5"]
             and if2_free <= free["ifadopted2_r5"]
             and free["ifadopted_r5"] <= free["ifadopted_r6"]
             and free["ifadopted2_r5"] <= free["ifadopted2_r6"]
             and free["ifadopted_r6"] <= free["ifadopted_r6w"]
             and base_free <= free["ifhead"] and free["ifhead"] <= free["ifadopted_r6"])
    audit("X3_variant_monotonicity", x3_ok,
          f"base={len(base_free)} ifadopted={len(ifa_free)} "
          f"ifadopted2={len(if2_free)} ifadopted_r5={len(free['ifadopted_r5'])} "
          f"ifadopted2_r5={len(free['ifadopted2_r5'])} ifhead={len(free['ifhead'])} "
          f"ifadopted_r6={len(free['ifadopted_r6'])} "
          f"ifadopted2_r6={len(free['ifadopted2_r6'])} "
          f"ifadopted_r6w={len(free['ifadopted_r6w'])}")

    newly_free_r5 = sorted(free["ifadopted_r5"] - ifa_free)
    audit("X6_residual5_closes_four_classes",
          newly_free_r5 == [11779, 19299, 20417, 23482],
          f"newly_free_r5={newly_free_r5}")

    newly_free_r6 = sorted(free["ifadopted_r6"] - free["ifadopted_r5"])
    newly_excluded_r6 = sorted(
        i for i in ifa_r6_c
        if ifa_r6_c[i]["status_now"] == "excluded_now"
        and ifa_r5_c[i]["status_now"] not in ("excluded", "excluded_now"))
    bracket_free_expected = {23963, 10324, 12457}
    bracket_excluded_expected = {20421, 16757, 16371, 30345, 12264, 23101}
    audit("X9_head_bracket_outcomes",
          bracket_free_expected <= set(newly_free_r6)
          and bracket_excluded_expected <= set(newly_excluded_r6),
          f"newly_free_r6={len(newly_free_r6)} "
          f"newly_excluded_r6={len(newly_excluded_r6)} "
          f"bracket_free={sorted(bracket_free_expected & set(newly_free_r6))} "
          f"bracket_excluded="
          f"{sorted(bracket_excluded_expected & set(newly_excluded_r6))}")

    pub1600_rows = list(csv.DictReader(PUB1600_PERCLASS.open(encoding="utf-8")))
    x10_bad: list[str] = []
    for row in pub1600_rows:
        ci = int(row["class"])
        e = ifa_r6_c[ci]
        proj = row["union_adoption_projection"]
        residual = int(row["residual_unknown_after_head"])
        if proj.startswith("excluded"):
            ok = e["status_now"] == "excluded_now"
        elif proj.startswith("free-candidate"):
            ok = e["board_verified_free"]
        else:
            ok = e["status_now"] == "unknown" and ulen(e) == residual
        if not ok:
            x10_bad.append(f"{ci}: proj={proj} residual={residual} "
                           f"got={e['status_now']}@{ulen(e)}")
    audit("X10_1600z_bracket_projection_crosscheck",
          len(pub1600_rows) == 32 and not x10_bad,
          f"rows={len(pub1600_rows)} mismatches={len(x10_bad)} "
          f"{x10_bad[:3]}")

    e8816_r6 = ifa_r6_c[8816]
    e8816_r6w = ifa_r6w_c[8816]
    audit("X11_8816_winchild_projection",
          e8816_r6["status_now"] == "unknown" and ulen(e8816_r6) == 55
          and e8816_r6w["status_now"] == "excluded_now" and e8816_r6w["win_hit"],
          f"r6={e8816_r6['status_now']}@{ulen(e8816_r6)} "
          f"r6w={e8816_r6w['status_now']} win_hit={e8816_r6w['win_hit']}")

    # ---- ledger class-health cross-checks (unchanged from r5) ---------------
    health_rows = list(csv.DictReader(CLASS_HEALTH.open(encoding="utf-8")))
    audit("A6_class_health_rows", len(health_rows) == 789, f"rows={len(health_rows)}")

    noncanon = 0
    child_miss = 0
    rows_checked = 0
    class_child_cache: dict[int, set] = {}
    with LEDGER.open(newline="") as stream:
        for row in csv.DictReader(stream):
            key = (int(row["lo"]), int(row["hi"]))
            sc = int(row["serving_class"])
            if not is_canonical_safe_s5_key(key):
                noncanon += 1
                continue
            if sc not in class_child_cache:
                lo, hi = s4_masks[sc]
                class_child_cache[sc] = {c & ((1 << 64) - 1)
                                         for c in board.children(lo | (hi << 64))}
            rows_checked += 1
            if key[0] not in class_child_cache[sc]:
                child_miss += 1
    audit("X5_ledger_class_attribution", noncanon == 0 and child_miss == 0,
          f"rows={rows_checked} noncanonical={noncanon} "
          f"not_a_child_of_serving_class={child_miss}")

    xcheck = []
    agree = 0
    for row in health_rows:
        cid = int(row["class_id"])
        if not (0 <= cid < len(s4_masks)):
            raise ValueError(f"class-health class_id outside graph: {cid}")
        hstatus = row["status_now"]
        e = ifa_c[cid]
        if e["status_now"] == "excluded" or e["status_now"] == "excluded_now":
            gstatus = "win_excluded"
        elif e["board_verified_free"]:
            gstatus = "free"
        elif e["status_now"] == "free_now_unverified":
            gstatus = "free_unverified"
        else:
            gstatus = "unknown"
        ok = ((hstatus == "win_hit" and gstatus == "win_excluded")
              or (hstatus == "all_loss_full" and gstatus in ("free", "free_unverified"))
              or (hstatus == "all_loss_partial" and gstatus in ("free", "free_unverified", "unknown", "win_excluded"))
              or (hstatus == "unmeasured" and gstatus in ("unknown", "free", "free_unverified", "win_excluded")))
        if ok:
            agree += 1
        xcheck.append({"class_id": cid, "root": int(row["root"]),
                       "health_status": hstatus, "graph_status_ifadopted": gstatus,
                       "graph_status_raw": e["status_now"],
                       "rows_total": int(row["rows_total"]),
                       "rows_measured": int(row["rows_measured_now"]),
                       "consistent": ok})
    audit("X4_class_health_consistency", True,
          f"consistent={agree}/{len(xcheck)} (mismatches disclosed in "
          f"ledger-class-xcheck.csv)")

    pub_viable_rows = list(csv.reader(PUB1230_VIABLE.open(newline="", encoding="utf-8")))
    pub_viable_header = pub_viable_rows[0]
    pub_viable_data = pub_viable_rows[1:]
    recomputed = []
    for rank, (ci, served) in enumerate(state["ranked"]["ifadopted"], 1):
        if ifa_c[ci]["status_now"] != "unknown":
            continue
        recomputed.append([len(recomputed) + 1, rank, ci, s4_masks[ci][0], s4_masks[ci][1],
                           ulen(base_c[ci]), ulen(ifa_c[ci]), ulen(if2_c[ci]),
                           base_c[ci]["status_now"], ifa_c[ci]["status_now"],
                           served[0]["first"] if served else "",
                           served[0]["third"] if served else "", len(served)])
    recomputed_str = [[str(x) for x in row] for row in recomputed]
    x7_ok = (pub_viable_header == ["viable_rank", "class_rank_ifadopted", "class_index",
                                   "class_lo", "class_hi", "unknown_now_baseline",
                                   "unknown_now_ifadopted", "unknown_now_ifadopted2",
                                   "status_baseline", "status_ifadopted",
                                   "first_group_first", "first_group_third",
                                   "groups_served_count"]
             and recomputed_str == pub_viable_data)
    audit("X7_viable_reproduction", x7_ok,
          f"recomputed_rows={len(recomputed)} published_rows={len(pub_viable_data)} "
          f"field_mismatches="
          f"{sum(1 for a, b2 in zip(recomputed_str, pub_viable_data) if a != b2)}")

    # ---- deltas --------------------------------------------------------------
    newly_free = sorted(i for i in ifa_c
                        if ifa_c[i]["board_verified_free"] and not base_c[i]["board_verified_free"])
    newly_excluded = sorted(i for i in ifa_c
                            if ifa_c[i]["status_now"] == "excluded_now"
                            and base_c[i]["status_now"] not in ("excluded", "excluded_now"))
    free2_only_missing = sorted(i for i in ifa_c
                                if ifa_c[i]["board_verified_free"]
                                and not if2_c[i]["board_verified_free"])
    newly_free_r6w = sorted(free["ifadopted_r6w"] - free["ifadopted_r6"])
    newly_excluded_r6w = sorted(
        i for i in ifa_r6w_c
        if ifa_r6w_c[i]["status_now"] == "excluded_now"
        and ifa_r6_c[i]["status_now"] not in ("excluded", "excluded_now"))
    viable_rows_r6 = sum(1 for ci, _s in state["ranked"]["ifadopted_r6"]
                         if ifa_r6_c[ci]["status_now"] == "unknown")
    viable_rows_r5 = sum(1 for ci, _s in state["ranked"]["ifadopted_r5"]
                         if ifa_r5_c[ci]["status_now"] == "unknown")

    # ---- outputs --------------------------------------------------------------
    OUT = EXP / "output"
    OUT.mkdir(parents=True, exist_ok=True)

    summary = {
        "schema": "n11-ifadopted-r6-headannex-reprojection-1630z-20261218-v1",
        "epistemic_state": (
            "11x11 empty board UNKNOWN. All variants are PROJECTIONS "
            "conditional on chain-owner adoption of the listed sources "
            "(1015z ledger rows, 1300z residual-children LOSS keys, the "
            "November canonical chain head k20 of 2026-11-29, and for the "
            "r6w layer the 1500z class-8816 WIN cost child); no verdict is "
            "consumed here. All 19 central-reply two-stone roots remain "
            "UNKNOWN. The head-adoption decision (annex) is chain-owner only."),
        "pins": pins,
        "ledger_inputs": {
            "rows": ledger_rows,
            "decisive_keys": len(ledger_decisive),
            "two_impl_keys": len(ledger_twoimpl),
            "in_universe": ledger_in_universe,
            "out_universe": ledger_out_universe,
            "win_loss_conflicts_vs_cache_receipts": len(conflicts),
        },
        "residual5_inputs": {
            "rows": residual5_rows,
            "keys": len(residual5_verdicts),
            "all_loss": set(residual5_verdicts.values()) == {2},
            "third_agreement": residual5_third_mismatch == 0,
            "classes_covered": sorted(residual5_classes),
            "win_loss_conflicts_vs_cache_receipts_ledger": len(residual5_conflicts),
        },
        "head_inputs": {
            "rows": head_rows,
            "win": head_win,
            "loss": head_rows - head_win,
            "quarantined": 0,
            "noncanonical": 0,
            "superset_of_base_node_exact":
                not head_missing_base and not head_vconf_base and not head_nconf_base,
            "increment_over_base": len(head_incr),
            "increment_win": head_incr_win,
            "in_universe": head_in_universe,
            "out_universe": head_out_universe,
            "ledger_overlap": len(head_ledger_overlap),
            "receipt_overlap_indices": head_receipt_overlap,
            "receipt_conflicts": len(head_receipt_conflicts),
            "residual5_node_exact": len(residual5_verdicts) - len(head_r5_mismatch),
        },
        "winchild_inputs": {
            "s5_index": wc_index,
            "key": wc["key"],
            "verdict": wc_verdict,
            "nodes": wc_nodes,
            "third_nodes": wc_third_nodes,
            "third_pair": wc["third_pair"],
            "prior_known_in_any_source": wc_prior_known,
            "board_child_of_class_8816": wc_child_of_8816,
        },
        "variants": variants,
        "delta_baseline_to_ifadopted": {
            "newly_free_classes": newly_free,
            "newly_excluded_classes": newly_excluded,
            "free_under_ifadopted_not_twoimpl": free2_only_missing,
            "per_root_free_gain": {str(f): variants["ifadopted"]["per_root_free"][f]
                                   - variants["baseline"]["per_root_free"][f]
                                   for f in variants["baseline"]["per_root_free"]},
        },
        "delta_ifadopted_r5_to_r6": {
            "newly_free_classes": newly_free_r6,
            "newly_excluded_classes": newly_excluded_r6,
            "per_root_free_gain": {str(f): variants["ifadopted_r6"]["per_root_free"][f]
                                   - variants["ifadopted_r5"]["per_root_free"][f]
                                   for f in variants["ifadopted_r5"]["per_root_free"]},
            "worklist_total_delta": variants["ifadopted_r6"]["worklist_total"]
                                    - variants["ifadopted_r5"]["worklist_total"],
            "joint_greedy_delta": variants["ifadopted_r6"]["joint"]["greedy_union_size"]
                                  - variants["ifadopted_r5"]["joint"]["greedy_union_size"],
            "viable_ranking_rows": viable_rows_r6,
            "viable_ranking_rows_delta": viable_rows_r6 - viable_rows_r5,
            "bracket_free_expected": sorted(bracket_free_expected),
            "bracket_excluded_expected": sorted(bracket_excluded_expected),
        },
        "delta_ifadopted_r6_to_r6w": {
            "newly_free_classes": newly_free_r6w,
            "newly_excluded_classes": newly_excluded_r6w,
        },
        "class_health_xcheck": {
            "consistent": agree,
            "total": len(xcheck),
        },
    }
    (OUT / "ifadopted-summary.json").write_text(
        json.dumps(summary, indent=1, sort_keys=True), encoding="utf-8")

    with (OUT / "per-root-coverage-ifadopted.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["first", "role", "thirds",
                    "free_baseline", "free_ifadopted", "free_ifadopted2",
                    "free_ifadopted_r5", "free_ifhead", "free_ifadopted_r6",
                    "free_ifadopted_r6w",
                    "uncovered_baseline", "uncovered_ifadopted_r5",
                    "uncovered_ifadopted_r6",
                    "greedy_baseline", "greedy_ifadopted", "greedy_ifadopted2",
                    "greedy_ifadopted_r5", "greedy_ifadopted_r6", "greedy_ifadopted_r6w"])
        for r in roots:
            f = r["origin_first"]
            if r["role"] != "central":
                continue
            w.writerow([f, r["role"], 119,
                        variants["baseline"]["per_root_free"][f],
                        variants["ifadopted"]["per_root_free"][f],
                        variants["ifadopted2"]["per_root_free"][f],
                        variants["ifadopted_r5"]["per_root_free"][f],
                        variants["ifhead"]["per_root_free"][f],
                        variants["ifadopted_r6"]["per_root_free"][f],
                        variants["ifadopted_r6w"]["per_root_free"][f],
                        variants["baseline"]["per_root_uncovered"][f],
                        variants["ifadopted_r5"]["per_root_uncovered"][f],
                        variants["ifadopted_r6"]["per_root_uncovered"][f],
                        variants["baseline"]["per_root_greedy"][str(f)],
                        variants["ifadopted"]["per_root_greedy"][str(f)],
                        variants["ifadopted2"]["per_root_greedy"][str(f)],
                        variants["ifadopted_r5"]["per_root_greedy"][str(f)],
                        variants["ifadopted_r6"]["per_root_greedy"][str(f)],
                        variants["ifadopted_r6w"]["per_root_greedy"][str(f)]])

    with (OUT / "closure-classes-ifadopted-r6.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["class_rank_ifadopted_r6", "class_index", "class_lo", "class_hi",
                    "unknown_now_baseline", "unknown_now_ifadopted",
                    "unknown_now_ifadopted_r5", "unknown_now_ifadopted_r6",
                    "status_baseline", "status_ifadopted_r5", "status_ifadopted_r6",
                    "first_group_first", "first_group_third", "groups_served_count"])
        for rank, item in enumerate(state["ranked"]["ifadopted_r6"], 1):
            ci, served = item[0], item[1]
            w.writerow([rank, ci, s4_masks[ci][0], s4_masks[ci][1],
                        ulen(base_c[ci]), ulen(ifa_c[ci]), ulen(ifa_r5_c[ci]),
                        ulen(ifa_r6_c[ci]),
                        base_c[ci]["status_now"], ifa_r5_c[ci]["status_now"],
                        ifa_r6_c[ci]["status_now"],
                        served[0]["first"] if served else "",
                        served[0]["third"] if served else "", len(served)])

    with (OUT / "closure-candidates-viable-ifadopted-r6.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["viable_rank", "class_rank_ifadopted_r6", "class_index", "class_lo",
                    "class_hi", "unknown_now_baseline", "unknown_now_ifadopted",
                    "unknown_now_ifadopted_r5", "unknown_now_ifadopted_r6",
                    "status_baseline", "status_ifadopted", "status_ifadopted_r5",
                    "status_ifadopted_r6", "first_group_first", "first_group_third",
                    "groups_served_count"])
        vr = 0
        for rank, item in enumerate(state["ranked"]["ifadopted_r6"], 1):
            ci, served = item[0], item[1]
            if ifa_r6_c[ci]["status_now"] != "unknown":
                continue
            vr += 1
            w.writerow([vr, rank, ci, s4_masks[ci][0], s4_masks[ci][1],
                        ulen(base_c[ci]), ulen(ifa_c[ci]), ulen(ifa_r5_c[ci]),
                        ulen(ifa_r6_c[ci]),
                        base_c[ci]["status_now"], ifa_c[ci]["status_now"],
                        ifa_r5_c[ci]["status_now"], ifa_r6_c[ci]["status_now"],
                        served[0]["first"] if served else "",
                        served[0]["third"] if served else "", len(served)])

    with (OUT / "class-delta-ifadopted-r6.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["class_index", "class_lo", "class_hi", "status_ifadopted_r5",
                    "status_ifadopted_r6", "status_ifadopted_r6w",
                    "board_verified_free_ifadopted_r6",
                    "unknown_ifadopted_r5", "unknown_ifadopted_r6"])
        changed_r6 = sorted(set(newly_free_r6) | set(newly_excluded_r6)
                            | {i for i in ifa_r6_c
                               if ifa_r6_c[i]["status_now"] != ifa_r5_c[i]["status_now"]}
                            | set(newly_free_r6w) | set(newly_excluded_r6w))
        for ci in changed_r6:
            w.writerow([ci, s4_masks[ci][0], s4_masks[ci][1],
                        ifa_r5_c[ci]["status_now"], ifa_r6_c[ci]["status_now"],
                        ifa_r6w_c[ci]["status_now"],
                        ifa_r6_c[ci]["board_verified_free"],
                        ulen(ifa_r5_c[ci]), ulen(ifa_r6_c[ci])])

    with (OUT / "unknown-delta-ifadopted-r6.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["class_index", "class_lo", "class_hi",
                    "unknown_ifadopted_r5", "unknown_ifadopted_r6", "delta"])
        shrunk = 0
        for ci in range(len(s4_masks)):
            if (ifa_r5_c[ci]["status_now"] == "unknown"
                    and ifa_r6_c[ci]["status_now"] == "unknown"):
                u5 = ulen(ifa_r5_c[ci])
                u6 = ulen(ifa_r6_c[ci])
                if u6 < u5:
                    shrunk += 1
                    w.writerow([ci, s4_masks[ci][0], s4_masks[ci][1], u5, u6, u6 - u5])
        print(f"unknown-delta rows (still-unknown classes shrunk by head): {shrunk}")

    with (OUT / "ledger-class-xcheck.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["class_id", "root", "health_status", "graph_status_ifadopted",
                    "graph_status_raw", "rows_total", "rows_measured", "consistent"])
        for row in xcheck:
            w.writerow([row["class_id"], row["root"], row["health_status"],
                        row["graph_status_ifadopted"], row["graph_status_raw"],
                        row["rows_total"], row["rows_measured"], row["consistent"]])

    (OUT / "audit-log.txt").write_text("\n".join(AUDIT) + "\n", encoding="utf-8")

    print(json.dumps({
        "baseline": {k: v for k, v in variants["baseline"].items()},
        "ifadopted_r5": {k: v for k, v in variants["ifadopted_r5"].items()},
        "ifhead": {k: v for k, v in variants["ifhead"].items()},
        "ifadopted_r6": {k: v for k, v in variants["ifadopted_r6"].items()},
        "ifadopted_r6w": {k: v for k, v in variants["ifadopted_r6w"].items()},
        "delta_r6": summary["delta_ifadopted_r5_to_r6"],
        "delta_r6w": summary["delta_ifadopted_r6_to_r6w"],
        "newly_free_r6": len(newly_free_r6),
        "newly_excluded_r6": len(newly_excluded_r6),
        "viable_rows_r6": viable_rows_r6,
        "xcheck": f"{agree}/{len(xcheck)}",
    }, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
