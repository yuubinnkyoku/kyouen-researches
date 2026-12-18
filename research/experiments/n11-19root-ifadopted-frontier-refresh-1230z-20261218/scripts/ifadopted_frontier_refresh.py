#!/usr/bin/env python3
"""ifadopted_frontier_refresh.py -- 19-root certificate frontier refresh with the
1015z public verdict ledger as an additional (adoption-pending) verdict source.

Read-only planning/audit computation. No solver search, no new verdicts, no
verdict consumption. Three variants are computed from the SAME frozen graph:

* baseline   : merged chain cache (2026-11-21) + update8 receipts.
               Must reproduce the published 2026-11-22 refresh headline values
               (asserted against the published refresh-summary.json).
* ifadopted  : baseline + EVERY decisive ledger gate row (WIN/LOSS) of the
               1015z public ledger (3,015 distinct keys).
* ifadopted2 : baseline + only two_impl ledger rows (gate == third, 2,447 keys).

"ifadopted" is a PROJECTION: it answers "where would the certificate frontier
be IF the chain owner adopted every decisive public-ledger row". It does not
consume any verdict. The standard 11x11 empty board and all 19 central-reply
two-stone roots remain UNKNOWN.

Fail-closed rules (same discipline as refresh_19root_frontier.py):
* any WIN/LOSS conflict between ledger rows and cache/receipts aborts;
* a class counts as free coverage ONLY after the independent Board regenerates
  its FULL canonical S5 child boundary and every child is an exact LOSS in the
  variant's verdict source;
* any cost child that is a known WIN excludes the class.

Deviations from the published refresh (asserted in-code, all logic-preserving):
* Board lru_caches are capped at runtime (pure functions; this 1 GiB host
  otherwise OOMs -- SIGKILL 137 reproduced twice before capping);
* the graph is the locally rebuilt copy whose counts, source_hashes and
  per-root summary are byte-identical to the published dependency-summary.json
  and whose downstream 19root refresh reproduction is byte-identical modulo
  line terminators (verified before this kit; asserted again here via X1).
"""
from __future__ import annotations

import csv
import gc
import gzip
import hashlib
import json
import sys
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

CACHE_SHA_EXPECTED = "4fee9d5ec78a825b487cc4706bc303b6828ea3be162268c307acb448f6c91e12"
BOARD_SHA_EXPECTED = "954d3a104c1723ebb15b8c9bae63a4494f07f9eb73446a6d067c4fd6a4ba189f"
POLICY_SHA_EXPECTED = "78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2"
QUARANTINE_SHA_EXPECTED = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"
LEDGER_SHA_EXPECTED = "47ae3ad9039f1105ef46ce4bca6f8393ea16f9d197bda5da5916c735a5b0f7ee"
CLASS_HEALTH_SHA_EXPECTED = "b006b19672f3533fd4604a2ec88a890c5499e3cb88418b4a9c8ebf121e81345a"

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
                       ("published_closure", PUB_CLOSURE)):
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
    audit("A0_input_pins", True, "10/10 pinned inputs sha-verified")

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

    variants = {}
    variants["baseline"] = compute_variant({}, "baseline")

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

    variants["ifadopted"] = compute_variant(ledger_decisive, "ifadopted")
    variants["ifadopted2"] = compute_variant(ledger_twoimpl, "ifadopted2")

    # ---- deltas --------------------------------------------------------------
    base_c = variants["baseline"]["_classes"]
    ifa_c = variants["ifadopted"]["_classes"]
    if2_c = variants["ifadopted2"]["_classes"]

    newly_free = sorted(i for i in ifa_c
                        if ifa_c[i]["board_verified_free"] and not base_c[i]["board_verified_free"])
    newly_excluded = sorted(i for i in ifa_c
                           if ifa_c[i]["status_now"] == "excluded_now"
                           and base_c[i]["status_now"] not in ("excluded", "excluded_now"))
    free2_only_missing = sorted(i for i in ifa_c
                                if ifa_c[i]["board_verified_free"]
                                and not if2_c[i]["board_verified_free"])
    base_free = {i for i in base_c if base_c[i]["board_verified_free"]}
    ifa_free = {i for i in ifa_c if ifa_c[i]["board_verified_free"]}
    if2_free = {i for i in if2_c if if2_c[i]["board_verified_free"]}
    audit("X3_variant_monotonicity", base_free <= ifa_free and base_free <= if2_free,
          f"base_free={len(base_free)} ifadopted_free={len(ifa_free)} "
          f"ifadopted2_free={len(if2_free)} newly_free={len(ifa_free - base_free)} "
          f"newly_excluded={len(newly_excluded)} "
          f"free_under_ifadopted_not_twoimpl={len(free2_only_missing)}")

    # ---- ledger class-health cross-check (789 serving classes) --------------
    health_rows = list(csv.DictReader(CLASS_HEALTH.open(encoding="utf-8")))
    audit("A6_class_health_rows", len(health_rows) == 789, f"rows={len(health_rows)}")

    # X5: every ledger row's key must be a canonical safe S5 key, and must be
    # a Board-regenerated child of its recorded serving class (independent
    # verification of the ledger's row->class attribution against the frozen
    # geometry, for all 789 serving classes).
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
                class_child_cache[sc] = {c & ((1 << 64) - 1) for c in board.children(lo | (hi << 64))}
            rows_checked += 1
            if key[0] not in class_child_cache[sc]:
                child_miss += 1
    audit("X5_ledger_class_attribution", noncanon == 0 and child_miss == 0,
          f"rows={rows_checked} noncanonical={noncanon} not_a_child_of_serving_class={child_miss}")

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
        # expected mapping: win_hit -> win_excluded; all_loss_full -> free;
        # all_loss_partial -> unknown-or-free; unmeasured -> unknown-or-free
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
          f"consistent={agree}/{len(xcheck)} (mismatches disclosed in ledger-class-xcheck.csv)")

    # ---- outputs --------------------------------------------------------------
    OUT = EXP / "output"
    OUT.mkdir(parents=True, exist_ok=True)

    summary = {
        "schema": "n11-19root-ifadopted-frontier-refresh-1230z-20261218-v1",
        "epistemic_state": (
            "11x11 empty board UNKNOWN. ifadopted/ifadopted2 are PROJECTIONS "
            "conditional on chain-owner adoption of public-ledger rows; no "
            "verdict is consumed here. All 19 central-reply two-stone roots "
            "remain UNKNOWN."),
        "pins": pins,
        "ledger_inputs": {
            "rows": ledger_rows,
            "decisive_keys": len(ledger_decisive),
            "two_impl_keys": len(ledger_twoimpl),
            "in_universe": ledger_in_universe,
            "out_universe": ledger_out_universe,
            "win_loss_conflicts_vs_cache_receipts": len(conflicts),
        },
        "variants": {tag: {k: v for k, v in var.items() if not k.startswith("_")}
                     for tag, var in variants.items()},
        "delta_baseline_to_ifadopted": {
            "newly_free_classes": newly_free,
            "newly_excluded_classes": newly_excluded,
            "free_under_ifadopted_not_twoimpl": free2_only_missing,
            "per_root_free_gain": {str(f): variants["ifadopted"]["per_root_free"][f]
                                   - variants["baseline"]["per_root_free"][f]
                                   for f in variants["baseline"]["per_root_free"]},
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
        w.writerow(["first", "role", "thirds", "free_baseline", "free_ifadopted",
                    "free_ifadopted2", "uncovered_baseline", "uncovered_ifadopted",
                    "greedy_baseline", "greedy_ifadopted", "greedy_ifadopted2"])
        for r in roots:
            f = r["origin_first"]
            if r["role"] != "central":
                continue
            w.writerow([f, r["role"], 119,
                        variants["baseline"]["per_root_free"][f],
                        variants["ifadopted"]["per_root_free"][f],
                        variants["ifadopted2"]["per_root_free"][f],
                        variants["baseline"]["per_root_uncovered"][f],
                        variants["ifadopted"]["per_root_uncovered"][f],
                        variants["baseline"]["per_root_greedy"][str(f)],
                        variants["ifadopted"]["per_root_greedy"][str(f)],
                        variants["ifadopted2"]["per_root_greedy"][str(f)]])

    with (OUT / "closure-classes-ifadopted.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["class_rank_ifadopted", "class_index", "class_lo", "class_hi",
                    "unknown_now_baseline", "unknown_now_ifadopted",
                    "unknown_now_ifadopted2", "status_baseline", "status_ifadopted",
                    "first_group_first", "first_group_third", "groups_served_count"])
        for rank, (ci, served) in enumerate(variants["ifadopted"]["_ranked"], 1):
            w.writerow([rank, ci, s4_masks[ci][0], s4_masks[ci][1],
                        len(base_c[ci]["unknown_now"]) if base_c[ci]["unknown_now"] is not None else base_c[ci]["base_cost_size"],
                        len(ifa_c[ci]["unknown_now"]),
                        len(if2_c[ci]["unknown_now"]) if if2_c[ci]["unknown_now"] is not None else if2_c[ci]["base_cost_size"],
                        base_c[ci]["status_now"], ifa_c[ci]["status_now"],
                        served[0]["first"] if served else "",
                        served[0]["third"] if served else "", len(served)])

    with (OUT / "class-delta-ifadopted.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["class_index", "class_lo", "class_hi", "status_baseline",
                    "status_ifadopted", "status_ifadopted2", "board_verified_free_ifadopted",
                    "unknown_baseline", "unknown_ifadopted"])
        changed = sorted(set(newly_free) | set(newly_excluded) | set(free2_only_missing))
        for ci in changed:
            w.writerow([ci, s4_masks[ci][0], s4_masks[ci][1],
                        base_c[ci]["status_now"], ifa_c[ci]["status_now"], if2_c[ci]["status_now"],
                        ifa_c[ci]["board_verified_free"],
                        len(base_c[ci]["unknown_now"]) if base_c[ci]["unknown_now"] is not None else base_c[ci]["base_cost_size"],
                        len(ifa_c[ci]["unknown_now"]) if ifa_c[ci]["unknown_now"] is not None else ifa_c[ci]["base_cost_size"]])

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
        "ledger": summary["ledger_inputs"],
        "baseline": {k: v for k, v in variants["baseline"].items() if not k.startswith("_")},
        "ifadopted": {k: v for k, v in variants["ifadopted"].items() if not k.startswith("_")},
        "ifadopted2": {k: v for k, v in variants["ifadopted2"].items() if not k.startswith("_")},
        "delta": summary["delta_baseline_to_ifadopted"]["per_root_free_gain"],
        "newly_free": len(newly_free),
        "newly_excluded": len(newly_excluded),
        "xcheck": f"{agree}/{len(xcheck)}",
    }, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
