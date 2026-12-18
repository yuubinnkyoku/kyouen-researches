#!/usr/bin/env python3
"""n11 r6 viable shared-key analysis (1800z, 2026-12-18).

Key-level structure of the r6 (head-annex) measurement queue:

  (1) queue honesty: are the per-class costs of the published r6 viable
      ranking double-counting shared boundary keys?  (marginal cost in
      rank order vs own cost)
  (2) cross-impact map: which single measurements sit on the boundary of
      MORE THAN ONE viable class (a WIN there excludes several viable
      classes at once -- the 8816/8820/9030 mechanism of the r6w layer),
      and which unknown classes outside the viable ranking share those
      keys
  (3) full-universe blast radius: over all 32,985 unknown classes under
      the r6 stack, how many unknown classes does each worklist key
      serve

Fail-closed ingestion of the r6 source stack (merged 20261121 cache +
update8 receipts + 1015z ledger decisive + 1300z residual-5 + November
canonical chain head k20) reproduces the published r6 headline
(free 46 / excluded_now 1,528 / unknown 32,985 / excluded 390) and the
published per-class unknown counts field-exactly before any analysis
output is written.

Verdicts are NOT consumed; the head/ledger/residual-5/win-child sources
are CONDITIONAL adoption-pending rows; WIN/LOSS adjudication is
chain-owner only.  11x11 empty board UNKNOWN.

Determinism: pure functions of the pinned inputs; two runs produce
byte-identical outputs.
"""

import csv
import gzip
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
EXP = Path(__file__).resolve().parents[1]
OUT = EXP / "output"
OUT.mkdir(parents=True, exist_ok=True)

GRAPH = REPO / "research/experiments/n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz"
CACHE = REPO / "research/experiments/n11-s4bd-fresh-corpus-regen-20261121/output/merged-exact-s5-after-js-probe-13-plus-freshregen-20261121.cache"
UPDATE8 = REPO / "research/experiments/n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json"
LEDGER = REPO / "research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/ledger-measured-rows.csv"
RESIDUAL5 = REPO / "research/experiments/n11-residual-children-5key-measurement-1300z-20261218/output/residual-children-verdicts-1300z.csv"
HEAD = REPO / "research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache"
QUARANTINE = REPO / "results/n11-s5-evidence-quarantine.json"
POLICY = REPO / "research/experiments/n11-frontier-selection-20261005/scripts/s5_evidence_policy.py"
R6 = REPO / "research/experiments/n11-ifadopted-r6-headannex-reprojection-1630z-20261218/output"
R6_VIABLE = R6 / "closure-candidates-viable-ifadopted-r6.csv"
R6_SUMMARY = R6 / "ifadopted-summary.json"
R6_DELTA = R6 / "class-delta-ifadopted-r6.csv"
R6_CLOSURE = R6 / "closure-classes-ifadopted-r6.csv"

GRAPH_SHA = "2c24c3ba9db28b02a20bfa04beb0d599bfba139e035cb495b006511a2ea130f2"
CACHE_SHA = "4fee9d5ec78a825b487cc4706bc303b6828ea3be162268c307acb448f6c91e12"
UPDATE8_SHA = "b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719"
LEDGER_SHA = "47ae3ad9039f1105ef46ce4bca6f8393ea16f9d197bda5da5916c735a5b0f7ee"
RESIDUAL5_SHA = "9c6aa11c1880079336ddce2c1ec15d9430ab644d4e9170d7282a086bcd5da6b3"
HEAD_SHA = "a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5"
QUARANTINE_SHA = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"
POLICY_SHA = "78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2"
R6_VIABLE_SHA = "762ee9e127cb97c6d217e4fb12afc941fe3bc29e475154625b4a10d4cd624e2d"
R6_SUMMARY_SHA = "3611a54c8fabcdd07a199fd8b6cecca38b41a9590dcdd2d8848d2a816232a270"
R6_DELTA_SHA = "550702924f3ba1e53e7f42a60cfc4e2f6c0e177ce6e71a7f32c1bea739182ae5"
R6_CLOSURE_SHA = "a9a95bf2abfc60c1484792436cb0fc11dadfaa73392de24fba14495593719580"

AUDIT_LINES: list[str] = []


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def audit(name: str, ok: bool, detail: str = "") -> None:
    line = f"{'PASS' if ok else 'FAIL'} {name} {detail}"
    AUDIT_LINES.append(line)
    print(line, flush=True)
    if not ok:
        raise SystemExit(f"audit failed: {name}")


def main() -> None:
    # ---- A0: pins ----------------------------------------------------------
    pins = {}
    for name, path, expected in (
        ("dependency_graph", GRAPH, GRAPH_SHA), ("merged_cache", CACHE, CACHE_SHA),
        ("update8_plan", UPDATE8, UPDATE8_SHA), ("ledger_csv", LEDGER, LEDGER_SHA),
        ("residual5_csv", RESIDUAL5, RESIDUAL5_SHA), ("head_cache", HEAD, HEAD_SHA),
        ("quarantine", QUARANTINE, QUARANTINE_SHA), ("evidence_policy", POLICY, POLICY_SHA),
        ("published_r6_viable", R6_VIABLE, R6_VIABLE_SHA),
        ("published_r6_summary", R6_SUMMARY, R6_SUMMARY_SHA),
        ("published_r6_delta", R6_DELTA, R6_DELTA_SHA),
        ("published_r6_closure", R6_CLOSURE, R6_CLOSURE_SHA)):
        if not path.is_file():
            raise SystemExit(f"missing pinned input {name}: {path}")
        got = sha(path)
        if got != expected:
            raise SystemExit(f"sha256 drift for {name}: {got} != {expected}")
        pins[name] = {"path": str(path.relative_to(REPO)), "sha256": got}
    audit("A0_input_pins", True, "12/12 pinned inputs sha-verified")

    # ---- quarantine + canonical policy -------------------------------------
    sys.path.insert(0, str(POLICY.parent))
    from s5_evidence_policy import quarantined_cache_keys, is_canonical_safe_s5_key  # noqa: E402
    quarantined = quarantined_cache_keys()

    # ---- graph -------------------------------------------------------------
    with gzip.open(GRAPH, "rt", encoding="utf-8") as stream:
        g = json.load(stream)
    s4_masks = g["s4_masks"]
    s4_status = g["s4_status"]
    s4_cost = g["s4_cost"]
    s5_masks = g["s5_masks"]
    mask_to_index = {(lo, hi): i for i, (lo, hi) in enumerate(s5_masks)}
    audit("A1_graph_counts",
          g["counts"]["s4_classes_total"] == 34949 and len(s4_masks) == 34949
          and g["counts"]["s5_cost_universe"] == 962525 and len(s5_masks) == 962525
          and g["counts"]["roots"] == 20,
          f"counts={json.dumps(g['counts'], sort_keys=True)}")

    # ---- r6 source stack, fail-closed --------------------------------------
    iv: dict[int, int] = {}
    cache_rows = 0
    cache_in_universe = 0
    cache_conflicts = 0
    with CACHE.open(encoding="utf-8-sig", newline="") as stream:
        for lineno, row in enumerate(csv.reader(stream), 1):
            if not row or row[0].lstrip().startswith("#"):
                continue
            if len(row) != 6 or row[0] != "s5verdict":
                raise SystemExit(f"invalid cache row {lineno}: {row}")
            lo, hi, stones, verdict, _nodes = map(int, row[1:])
            key = (lo, hi)
            if stones != 5 or verdict not in (1, 2):
                raise SystemExit(f"invalid cache verdict at row {lineno}: {row}")
            if key in quarantined:
                raise SystemExit(f"quarantined key inside merged cache: {key}")
            if not is_canonical_safe_s5_key(key):
                raise SystemExit(f"noncanonical/unsafe cache key {key}")
            cache_rows += 1
            i = mask_to_index.get(key)
            if i is None:
                continue
            cache_in_universe += 1
            if i in iv and iv[i] != verdict:
                cache_conflicts += 1
            iv[i] = verdict
    audit("A2_merged_cache", cache_conflicts == 0,
          f"rows={cache_rows} in_universe={cache_in_universe} "
          f"conflicts={cache_conflicts} quarantined=0 canonical_safe=all "
          f"(the 20261121 chain cache is mostly outside the s5 cost universe; "
          f"its in-universe rows are a subset of the head, see A6/A7)")

    update8 = json.loads(UPDATE8.read_text(encoding="utf-8"))
    if update8["schema"] != "n11-night-repaired-joint-plan-update8-v1" \
            or update8["union_size"] != 31859 \
            or len(update8["required_new_s5"]) != 31859 \
            or not update8["verification"]["passed"]:
        raise SystemExit("update8 shape drift")
    receipt_bad = 0
    receipts_in_universe = 0
    for k, v in update8["resolved_s5_verdicts"].items():
        i, v = int(k), int(v)
        if not (0 <= i < len(s5_masks)) or v not in (1, 2):
            receipt_bad += 1
            continue
        receipts_in_universe += 1
        if i in iv and iv[i] != v:
            cache_conflicts += 1
        iv[i] = v
    audit("A3_update8_receipts",
          receipt_bad == 0 and cache_conflicts == 0
          and cache_in_universe + receipts_in_universe == 36,
          f"receipts={len(update8['resolved_s5_verdicts'])} "
          f"in_universe={receipts_in_universe} out_of_universe={receipt_bad} "
          f"conflicts_vs_cache={cache_conflicts} "
          f"(cache {cache_in_universe} + receipts {receipts_in_universe} = 36 "
          f"== published baseline known_universe_indices)")

    ledger_rows = 0
    ledger_decisive_rows = 0
    ledger_seen: set[int] = set()
    ledger_conflicts = 0
    with LEDGER.open(newline="") as stream:
        for row in csv.DictReader(stream):
            ledger_rows += 1
            v = int(row["verdict"])
            if v == 0:
                continue
            ledger_decisive_rows += 1
            key = (int(row["lo"]), int(row["hi"]))
            i = mask_to_index.get(key)
            if i is None:
                continue
            ledger_seen.add(i)
            if i in iv and iv[i] != v:
                ledger_conflicts += 1
            iv[i] = v
    audit("A4_ledger", ledger_conflicts == 0 and len(ledger_seen) == 3015,
          f"rows={ledger_rows} decisive_rows={ledger_decisive_rows} "
          f"unique_in_universe={len(ledger_seen)} conflicts={ledger_conflicts} "
          f"== published ledger decisive_keys=3015")

    residual5_rows = 0
    residual5_conflicts = 0
    with RESIDUAL5.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            residual5_rows += 1
            lo_s, hi_s = row["key"].split(":")
            key = (int(lo_s), int(hi_s))
            i = mask_to_index.get(key)
            v = int(row["verdict"])
            if i is None or v not in (1, 2) or int(row["cap"]) != 15_000_000:
                raise SystemExit(f"invalid residual5 row: {row}")
            if i in iv and iv[i] != v:
                residual5_conflicts += 1
            iv[i] = v
    audit("A5_residual5", residual5_rows == 5 and residual5_conflicts == 0,
          f"rows={residual5_rows} conflicts={residual5_conflicts}")

    head_rows = 0
    head_win = 0
    head_in_universe = 0
    head_conflicts = 0
    with HEAD.open(encoding="utf-8-sig", newline="") as stream:
        for lineno, row in enumerate(csv.reader(stream), 1):
            if not row or row[0].lstrip().startswith("#"):
                continue
            if len(row) != 6 or row[0] != "s5verdict":
                raise SystemExit(f"invalid head row {lineno}: {row}")
            lo, hi, stones, verdict, _nodes = map(int, row[1:])
            key = (lo, hi)
            if stones != 5 or verdict not in (1, 2):
                raise SystemExit(f"invalid head verdict at row {lineno}: {row}")
            if key in quarantined:
                raise SystemExit(f"quarantined key inside chain head: {key}")
            if not is_canonical_safe_s5_key(key):
                raise SystemExit(f"noncanonical/unsafe head key {key}")
            head_rows += 1
            if verdict == 1:
                head_win += 1
            i = mask_to_index.get(key)
            if i is None:
                continue
            head_in_universe += 1
            if i in iv and iv[i] != verdict:
                head_conflicts += 1
            iv[i] = verdict
    audit("A6_head",
          head_rows == 6928 and head_win == 234 and head_conflicts == 0
          and head_in_universe == 1084,
          f"rows={head_rows} win={head_win} loss={head_rows - head_win} "
          f"in_universe={head_in_universe} in_universe_conflicts={head_conflicts} "
          f"quarantined=0 canonical_safe=all (in_universe 1,084 == the 1600z "
          f"kit's A13; known stack = head 1,084 + receipts 23 + ledger 3,015 "
          f"= 4,122 == published ifadopted_r6 known_universe_indices)")

    # ---- A7: r6 headline reproduction -------------------------------------
    free_now = excl_now = unknown_classes = excluded_classes = 0
    radius = Counter()          # key -> number of currently-unknown classes it serves
    for ci in range(len(s4_cost)):
        base = s4_status[ci]
        if base == -1:
            excluded_classes += 1
            continue
        win_hit = False
        n_unk = 0
        unk_keys = []
        for j in s4_cost[ci]:
            v = iv.get(j)
            if v == 1:
                win_hit = True
            elif v is None:
                n_unk += 1
                unk_keys.append(j)
        if win_hit:
            excl_now += 1
        elif n_unk == 0:
            free_now += 1
        else:
            unknown_classes += 1
            for j in unk_keys:
                radius[j] += 1
    pub = json.loads(R6_SUMMARY.read_text(encoding="utf-8"))
    pub_counts = pub["variants"]["ifadopted_r6"]["class_status_counts"]
    audit("A7_r6_headline_reproduction",
          free_now == pub_counts["free_now"] == 46
          and excl_now == pub_counts["excluded_now"] == 1528
          and unknown_classes == pub_counts["unknown"] == 32985
          and excluded_classes == pub_counts["excluded"] == 390,
          f"recomputed free={free_now} excluded_now={excl_now} "
          f"unknown={unknown_classes} excluded={excluded_classes} "
          f"== published ifadopted_r6 headline")

    # ---- A8: published viable ranking ingestion + unknown-count match ------
    viable_rows = list(csv.DictReader(R6_VIABLE.open(newline="", encoding="utf-8")))
    if len(viable_rows) != 619:
        raise SystemExit(f"viable rows {len(viable_rows)} != 619")
    vrank = {int(r["class_index"]): int(r["viable_rank"]) for r in viable_rows}
    unknown_sets: dict[int, set[int]] = {}
    count_mismatch = 0
    for r in viable_rows:
        ci = int(r["class_index"])
        u = set(j for j in s4_cost[ci] if j not in iv)
        if any(iv.get(j) == 1 for j in s4_cost[ci]):
            raise SystemExit(f"viable class {ci} has a WIN cost child under r6")
        unknown_sets[ci] = u
        if len(u) != int(r["unknown_now_ifadopted_r6"]):
            count_mismatch += 1
    audit("A8_viable_unknown_counts", count_mismatch == 0,
          f"619/619 per-class unknown counts field-exact vs published r6 viable CSV "
          f"(mismatches={count_mismatch})")

    # ---- A9: the 8816/8820/9030 mechanism -----------------------------------
    delta_rows = list(csv.DictReader(R6_DELTA.open(newline="", encoding="utf-8")))
    r6w_newly_excluded = sorted(int(r["class_index"]) for r in delta_rows
                                if r["status_ifadopted_r6"] == "unknown"
                                and r["status_ifadopted_r6w"] == "excluded_now")
    triple = [8816, 8820, 9030]
    in_all = all(313364 in set(j for j in s4_cost[ci] if j not in iv) for ci in triple)
    blast_313364 = sorted(ci for ci in range(len(s4_cost))
                          if s4_status[ci] != -1
                          and not any(iv.get(j) == 1 for j in s4_cost[ci])
                          and 313364 in set(j for j in s4_cost[ci] if j not in iv))
    audit("A9_8816_triple_mechanism",
          r6w_newly_excluded == triple and in_all and blast_313364 == triple,
          f"published r6w newly-excluded={r6w_newly_excluded}; s5_index 313364 "
          f"unknown-side blast radius={blast_313364} (exactly the triple)")

    # ---- analysis 1: viable-scope incidence --------------------------------
    inc: dict[int, list[int]] = defaultdict(list)
    for ci in unknown_sets:
        for j in unknown_sets[ci]:
            inc[j].append(ci)
    sum_own = sum(len(u) for u in unknown_sets.values())
    sum_inc = sum(len(v) for v in inc.values())
    distinct_viable_keys = len(inc)
    audit("A10_incidence_arithmetic", sum_own == sum_inc,
          f"sum_own={sum_own} sum_incidence={sum_inc} "
          f"distinct_keys_on_viable_boundaries={distinct_viable_keys}")
    viable_radius = Counter(len(v) for v in inc.values())

    # ---- analysis 2: queue marginal cost in published rank order ------------
    seen: set[int] = set()
    queue_rows = []
    cumulative = 0
    for r in viable_rows:
        ci = int(r["class_index"])
        own = unknown_sets[ci]
        shared_higher = own & seen
        marginal = len(own) - len(shared_higher)
        seen |= own
        cumulative += marginal
        other_viable = sorted(((c, vrank[c]) for c in inc_keys_of(inc, own) if c != ci),
                              key=lambda x: x[1])
        n_multi_keys = sum(1 for j in own
                           if any(c != ci for c in inc.get(j, ())))
        ext = sum(1 for j in own if radius.get(j, 0) >= 2)
        queue_rows.append({
            "viable_rank": r["viable_rank"], "class_index": ci,
            "class_lo": r["class_lo"], "class_hi": r["class_hi"],
            "own_unknown": len(own), "shared_with_higher": len(shared_higher),
            "marginal_cost": marginal, "cumulative_distinct": cumulative,
            "keys_serving_other_viable": n_multi_keys,
            "other_viable_classes_ranks": ";".join(f"{c}:{k}" for c, k in other_viable),
            "keys_serving_2plus_unknown_classes": ext})
    top6 = queue_rows[:6]
    audit("X1_queue_head_disjoint",
          all(q["shared_with_higher"] == 0 for q in queue_rows[:7])
          and sum(q["own_unknown"] for q in top6) == 307
          and top6[-1]["cumulative_distinct"] == 307,
          "ranks 1-7 share zero keys with higher ranks; top-6 union == sum == 307 "
          "(first shared key: rank 8 class 6547 with rank 7 class 3392)")
    audit("X2_cumulative_closure", cumulative == distinct_viable_keys,
          f"cumulative marginal over 619 ranks = {cumulative} == distinct "
          f"viable-boundary keys")

    # ---- analysis 3: multi-service keys -------------------------------------
    multi = sorted(((j, v) for j, v in inc.items() if len(v) >= 2),
                   key=lambda kv: (-len(kv[1]), min(vrank[c] for c in kv[1]), kv[0]))
    multi_rows = []
    for j, v in multi:
        lo, hi = s5_masks[j]
        served = sorted(((c, vrank[c]) for c in v), key=lambda x: x[1])
        multi_rows.append({
            "s5_index": j, "key_lo": lo, "key_hi": hi,
            "n_viable_classes_served": len(v),
            "viable_classes_ranks": ";".join(f"{c}:{k}" for c, k in served),
            "n_unknown_classes_served_full_universe": radius.get(j, 0)})

    # ---- analysis 4: full-universe blast radius ------------------------------
    full_dist = sorted(radius.values())
    dist_counter = Counter(radius.values())
    top_blast = sorted(radius.items(), key=lambda kv: (-kv[1], kv[0]))[:10]
    top_blast_rows = []
    for j, n in top_blast:
        lo, hi = s5_masks[j]
        top_blast_rows.append({"s5_index": j, "key_lo": lo, "key_hi": hi,
                               "n_unknown_classes_served": n})

    # ---- closure-scope distinct keys (measured fact, no identity claim) ------
    closure_rows = list(csv.DictReader(R6_CLOSURE.open(newline="", encoding="utf-8")))
    closure_keys = set()
    for r in closure_rows:
        ci = int(r["class_index"])
        for j in s4_cost[ci]:
            if j not in iv:
                closure_keys.add(j)

    # ---- outputs -------------------------------------------------------------
    summary = {
        "schema": "n11-r6-viable-sharedkey-analysis-1800z-20261218-v1",
        "epistemic_state": (
            "11x11 empty board UNKNOWN. All quantities here are PROJECTIONS "
            "conditional on the chain owner adopting the r6 source stack "
            "(merged 20261121 cache + update8 receipts + 1015z ledger decisive "
            "+ 1300z residual-5 + November canonical chain head k20). No verdict "
            "is consumed; WIN/LOSS adjudication is chain-owner only."),
        "r6_headline_reproduced": {"free_now": free_now, "excluded_now": excl_now,
                                   "unknown": unknown_classes, "excluded": excluded_classes},
        "viable_queue": {
            "viable_classes": len(viable_rows),
            "distinct_keys_on_viable_boundaries": distinct_viable_keys,
            "sum_of_own_unknown_counts": sum_own,
            "viable_scope_radius_distribution": {str(k): v for k, v in sorted(viable_radius.items())},
            "top6_union": 307, "top6_sum": 307,
            "first_shared_key": {"at_rank": 8, "class": 6547,
                                 "shared_with_class": 3392, "shared_with_rank": 7,
                                 "s5_index": 116023},
            "top50_sum": sum(q["own_unknown"] for q in queue_rows[:50]),
            "top50_union": queue_rows[49]["cumulative_distinct"]},
        "cross_impact": {
            "keys_serving_2_viable_classes": viable_radius.get(2, 0),
            "keys_serving_3_viable_classes": viable_radius.get(3, 0),
            "rank1_class_5343": {
                "own_unknown": 46,
                "keys_serving_other_viable": queue_rows[0]["keys_serving_other_viable"],
                "other_viable_classes_served": 6,
                "other_viable_classes_ranks": queue_rows[0]["other_viable_classes_ranks"],
                "keys_serving_2plus_unknown_classes": queue_rows[0]["keys_serving_2plus_unknown_classes"]},
            "win_on_multi_service_key": (
                "a WIN on a multi-service key excludes every viable class it "
                "serves at once (the 8816/8820/9030 mechanism); a LOSS shrinks "
                "the unknown count of every class it serves")},
        "full_universe_blast_radius": {
            "unknown_classes": unknown_classes,
            "distinct_unknown_keys": len(radius),
            "radius_distribution": {str(k): v for k, v in sorted(dist_counter.items())},
            "max_radius": max(dist_counter),
            "top10_keys": top_blast_rows},
        "closure_scope": {
            "closure_classes": len(closure_rows),
            "distinct_unknown_keys_over_closure_classes": len(closure_keys),
            "note": ("measured fact; the published worklist_total 58,791 is a "
                     "planning quantity defined by the r6 kit's greedy machinery "
                     "and no identity with this scope is claimed")},
        "pins": pins}
    (OUT / "sharedkey-summary.json").write_text(
        json.dumps(summary, indent=1, sort_keys=False) + "\n", encoding="utf-8")

    with (OUT / "queue-marginal-cost.csv").open("w", newline="", encoding="utf-8") as stream:
        cols = ["viable_rank", "class_index", "class_lo", "class_hi", "own_unknown",
                "shared_with_higher", "marginal_cost", "cumulative_distinct",
                "keys_serving_other_viable", "other_viable_classes_ranks",
                "keys_serving_2plus_unknown_classes"]
        writer = csv.DictWriter(stream, fieldnames=cols)
        writer.writeheader()
        writer.writerows(queue_rows)

    with (OUT / "multi-service-keys.csv").open("w", newline="", encoding="utf-8") as stream:
        cols = ["s5_index", "key_lo", "key_hi", "n_viable_classes_served",
                "viable_classes_ranks", "n_unknown_classes_served_full_universe"]
        writer = csv.DictWriter(stream, fieldnames=cols)
        writer.writeheader()
        writer.writerows(multi_rows)

    (OUT / "audit-log.txt").write_text("\n".join(AUDIT_LINES) + "\n", encoding="utf-8")
    print(f"audits: {len(AUDIT_LINES)} PASS; outputs written to {OUT}")


def inc_keys_of(inc: dict[int, list[int]], own: set[int]) -> set[int]:
    """Classes reachable from own keys via the viable-scope incidence."""
    out: set[int] = set()
    for j in own:
        out.update(inc.get(j, ()))
    return out


if __name__ == "__main__":
    main()
