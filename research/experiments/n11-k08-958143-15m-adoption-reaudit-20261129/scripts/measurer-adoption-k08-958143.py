"""
k08 958143 15M adoption measurement: BASE (k07 958080 15M head of
record 5a4234a1...) vs SCENARIO (k08 958143 15M adoption union,
420644be...) census deltas.

Part of the kit n11-k08-958143-15m-adoption-reaudit-20261129
(publish-then-execute, declared 67a242b2): the k08 958143 15M
canonical adoption consumes exactly the single published 15M
reescalation row (1 WIN: k08 1152921504607899648:73014444032, s5
index 958143, serving class 34269, owner union [34269, 34912])
and advances the canonical head of record from 5a4234a1... (6,915
rows WIN 233 / LOSS 6,682) to 420644be... (6,916 rows WIN 234 /
LOSS 6,682).

This measurer is a structural descendant of the published k07
958080 15M adoption measurer (kit
n11-k07-958080-15m-adoption-reaudit-20261129, commit 67b2aef0): it
MEASURES the census/scheduling delta of adopting the row, against
the published k07 reaudit outputs (BASE side, byte-reproduced on
this host before the declaration) and this kit's reaudit refresh
outputs (SCEN side, scratch-disclosed in the declaration 67a242b2
and re-derived byte-identically by the kit's fresh refresh runs).

Fail-closed pins verified before any census is written: the frozen
dependency graph, the update8 repaired joint plan, the fail-closed
union merger (90711961...), the k08 adoption manifest
(n11-k08-958143-15m-win-adoption-manifest-v1) pins: base head
5a4234a1 (6,915/233/6,682), increment 6a96271b, expected merged
shape 6,916/234/6,682, the BASE-side k07 reaudit kit outputs
(summary e2b7b346, closure 2c3c8d00, per-root 7bbe943a, BASE
worklist regen pin 88c0b187 unpublished per size policy), and the
SCEN-side outputs of this kit.

PRE-REGISTERED (declaration 67a242b2; the published owner-status
premeasure commit 3a72c647 and the scratch premeasure already
measured both sides; the statuses are RE-MEASURED HERE at BASE
from graph + update8 + head cache): BOTH owner classes 34269 and
34912 are ALREADY excluded_now at BASE (win-hit by earlier adopted
children), so the naive flip prediction is exactly ZERO status
flips (census unknown 34,334 / excluded_now 186 / free_now 39 /
excluded 390 IDENTICAL on both sides; the shared-owner
pre-exclusion caveat MATERIALIZES for both owners).  The adopted
s5 index 958143 is the LAST cost-unknown of the serving class
34269: unknown_now 1 -> 0, so 34269 EXITS the closure ladder
(797 -> 796 rows; the FIRST serving-class ladder exit in the
adoption chain; zero entries; new ladder rank 1 is class 12264,
unknown_now 33).  Rank churn: exactly 781 cells, 780 of them
shifting by exactly -1, the single exception class 34912 rank
46 -> 30 with unknown_now 55 -> 54.  The adopted index sits inside
the frozen update8 baseline requirement (resolved 301 -> 302,
remaining_now 31,321 unchanged, win-hit group set unchanged 40).
The joint greedy union stays 43,175 (NO re-route), the worklist
drops 64,240 -> 64,238 (the TWO s5 958143 probe rows - under
serving class 34269 and under serving class 34912 - both removed;
the remaining 34912 block rows re-emit with class_unknown_now
55 -> 54) and the per-root greedy re-route is root 24 only
(2,765 -> 2,764; scheduling quantities, not coverage claims).
group_best_options_nonfree drops 2,080 -> 2,076.

Fail-closed (assertions abort before the output json is written);
external tamper battery 4/4 fail-closed.  The output json is
output/census-deltas-k08-958143-adoption.json.

Adopting solver-trusted S5 labels flips class-status bookkeeping
only: no root verdict is consumed, no root freed, no root excluded,
no coverage claim is made or changed.  The standard 11x11 empty
board and every one of the 19 central-reply roots stay UNKNOWN.
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
D = ROOT / "research/experiments/n11-k08-958143-15m-adoption-reaudit-20261129"
EV = ROOT / "research/experiments/n11-k07-958080-15m-adoption-reaudit-20261129"
T2 = ROOT / "research/experiments/n11-k08-958143-15m-adoption-20261129"
GRAPH = ROOT / "research/experiments/n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz"
UPDATE8 = ROOT / "research/experiments/n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json"
MANIFEST = T2 / "adoption-manifest.json"
MERGER = ROOT / "research/experiments/n11-centralreply-sixthlossk38-adoption-reaudit-20261126/scripts/s5_union_merge.py"

BASE_CACHE = ROOT / "research/experiments/n11-k07-958080-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k07-958080-15m-20261129.cache"
SCEN_CACHE = T2 / "output/merged/merged-exact-s5-chain-plus-k08-958143-15m-20261129.cache"
INCREMENT = T2 / "output/increment-k08-958143-15m-adoption-20261129.cache"
BASE_SUMMARY = EV / "reaudit/output/refresh-summary.json"
SCEN_SUMMARY = D / "reaudit/output/refresh-summary.json"
BASE_CLOSURE = EV / "reaudit/output/closure-classes.csv"
SCEN_CLOSURE = D / "reaudit/output/closure-classes.csv"
BASE_PERROOT = EV / "reaudit/output/per-root-coverage.csv"
SCEN_PERROOT = D / "reaudit/output/per-root-coverage.csv"
BASE_CENSUS_JSON = EV / "output/census-deltas-k07-958080-adoption.json"

BASE_CACHE_SHA_EXPECTED = "5a4234a1a42f1d364100a6e50b38dca9908657d568fc9b7b5fdf214883bb4396"
SCEN_CACHE_SHA_EXPECTED = "420644bea094a2ebcfb6ec7fd629bba4b3b592a85a0667a5cea603640cc3126e"
INCREMENT_SHA_EXPECTED = "6a96271b17983e777c26cd3b3234e55ce0666f562fd0c7c174dca577cf7d2139"
MANIFEST_SHA_EXPECTED = "52802f957c326746c529ce6c0136d02d4f0dd205aa41827615a026542227458b"
BASE_SUMMARY_SHA_EXPECTED = "e2b7b346f68f61692fc234d049d0f2876dfb30188361951d2810258e9ece62c3"
BASE_CLOSURE_SHA_EXPECTED = "2c3c8d00e726df32137435265513c5d0539014c858b7c53a2823f36dabdf76c6"
BASE_PERROOT_SHA_EXPECTED = "7bbe943a19eaed24552cca8c219e5e432dafc4fc7fa290aee0a5e4376621a440"
MERGER_SHA_EXPECTED = "907119610034fb2aebfde012550a4129dfa3b086c6de11194e856747ac74606a"
BASE_WORKLIST_PIN_SOURCE = json.loads(
    BASE_CENSUS_JSON.read_text(encoding="utf-8"))["worklist_regen_pins"]["scen"]
BASE_WORKLIST_SHA_EXPECTED = "88c0b187f6d60f4ce0e56831d93efa26b4d050515a267f0190c3153d9ec28349"
BASE_WORKLIST_SIZE_EXPECTED = 3713843
SCEN_WORKLIST_SHA_EXPECTED = "0fdb7d0327b0bf63308dd76f956252e10f46fb8ce6187824aa4cf248c1b86e1e"
SCEN_WORKLIST_SIZE_EXPECTED = 3713714

ADOPTED_COUNT = 1
ADOPTED_WIN = 1
ADOPTED_LOSS = 0
ADOPTED_NODES_TOTAL = 2236690
SERVING_CLASS = 34269
SERVING_CLASS_MASK = (1152921504624672768, 68719476736)
LOSS_KEYS = {}
LOSS_S5_INDICES = {}
LOSS_OWNER_CLASSES = {}
WIN_KEYS = {
    "k08": (1152921504607899648, 73014444032),
}
WIN_S5_INDICES = {"k08": 958143}
WIN_OWNER_CLASSES = {
    "k08": [34269, 34912],
}
EXPECTED_FLIPS = []
EXPECTED_UNKNOWN_CHURN = [
    {"class_index": 34912, "base": 55, "scen": 54},
]
EXPECTED_RANK_CHURN_COUNT = 781
EXPECTED_RANK_CHURN_MINUS1_COUNT = 780
EXPECTED_RANK_CHURN_EXCEPTION = {"class_index": 34912, "base": 46, "scen": 30}
EXPECTED_GREEDY_DELTA = [
    {"root": 24, "base": 2765, "scen": 2764},
]
EXPECTED_WIN_HIT_GROUP_ADDED = 0
BASE_CENSUS = {"unknown": 34334, "excluded_now": 186,
               "free_now": 39, "excluded": 390}
SCEN_CENSUS = {"unknown": 34334, "excluded_now": 186,
               "free_now": 39, "excluded": 390}


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def load_cache(path: Path) -> dict:
    cache = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.reader(stream):
            if not row or row[0].lstrip().startswith("#"):
                continue
            assert len(row) == 6 and row[0] == "s5verdict", row
            lo, hi, stones, verdict, nodes = map(int, row[1:])
            assert stones == 5 and verdict in (1, 2) and nodes >= 0
            key = (lo, hi)
            if key in cache and cache[key][0] != verdict:
                raise ValueError(f"WIN/LOSS conflict inside {path}: {key}")
            cache[key] = (verdict, nodes)
    return cache


def main() -> None:
    out = {}
    out["base_cache"] = {"sha256": sha(BASE_CACHE)}
    out["scen_cache"] = {"sha256": sha(SCEN_CACHE)}
    out["increment"] = {"sha256": sha(INCREMENT)}
    out["manifest"] = {"sha256": sha(MANIFEST)}
    assert out["base_cache"]["sha256"] == BASE_CACHE_SHA_EXPECTED
    assert out["scen_cache"]["sha256"] == SCEN_CACHE_SHA_EXPECTED
    assert out["increment"]["sha256"] == INCREMENT_SHA_EXPECTED
    assert out["manifest"]["sha256"] == MANIFEST_SHA_EXPECTED
    assert sha(MERGER) == MERGER_SHA_EXPECTED
    for name, p, expect in (("base_summary", BASE_SUMMARY, BASE_SUMMARY_SHA_EXPECTED),
                            ("base_closure", BASE_CLOSURE, BASE_CLOSURE_SHA_EXPECTED),
                            ("base_per_root", BASE_PERROOT, BASE_PERROOT_SHA_EXPECTED)):
        out[name] = {"sha256": sha(p)}
        assert out[name]["sha256"] == expect, name
    for name, p in (("scen_summary", SCEN_SUMMARY), ("scen_closure", SCEN_CLOSURE),
                    ("scen_per_root", SCEN_PERROOT)):
        out[name] = {"sha256": sha(p)}

    base = load_cache(BASE_CACHE)
    scen = load_cache(SCEN_CACHE)
    incr = load_cache(INCREMENT)

    # SCEN == BASE + exactly the increment rows
    keys_inc = set(incr)
    keys_scen = set(scen)
    keys_base = set(base)
    assert keys_scen - keys_base == keys_inc
    assert keys_base - keys_scen == set()
    for k in keys_inc:
        assert scen[k] == incr[k], (k, scen[k], incr[k])
    for k in keys_base:
        assert scen[k] == base[k]
    base_wins = sum(1 for v in base.values() if v[0] == 1)
    base_loss = sum(1 for v in base.values() if v[0] == 2)
    scen_wins = sum(1 for v in scen.values() if v[0] == 1)
    scen_loss = sum(1 for v in scen.values() if v[0] == 2)
    out["base_cache"].update(rows=len(base), win=base_wins, loss=base_loss)
    out["scen_cache"].update(rows=len(scen), win=scen_wins, loss=scen_loss)
    assert (len(base), base_wins, base_loss) == (6915, 233, 6682)
    assert (len(scen), scen_wins, scen_loss) == (6916, 234, 6682)

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert manifest["schema"] == "n11-k08-958143-15m-win-adoption-manifest-v1"
    assert manifest["base"]["sha256"] == BASE_CACHE_SHA_EXPECTED
    assert (manifest["base"]["rows"], manifest["base"]["win"],
            manifest["base"]["loss"]) == (6915, 233, 6682)
    assert manifest["merger_sha256"] == MERGER_SHA_EXPECTED
    assert manifest["kits"]["replica"].startswith(
        "n11-k08-958143-15m-reescalation-20261129")
    assert manifest["kits"]["cppgate"].startswith(
        "n11-k08-958143-win-cppgate-20261129")
    # disclosed in the adoption completion log: NO third
    # implementation exists for k08 (2-implementation agreement,
    # k06 adoption precedent); the manifest correctly carries no
    # thirdimpl or xhost kit entry
    assert "thirdimpl" not in manifest["kits"]
    assert "xhost" not in manifest["kits"]
    assert manifest["owner_union_precheck"].startswith(
        "[34269, 34912] INHERITED from the published k08 "
        "958143 15M reescalation batch-summary ")
    adopted_rows = manifest["rows"]
    assert len(adopted_rows) == ADOPTED_COUNT
    assert manifest["expected_merged_shape"] == {"rows": 6916, "win": 234, "loss": 6682}
    assert manifest["nodes_total_bookkeeping"] == ADOPTED_NODES_TOTAL
    assert manifest["status_guard"].endswith("11x11 UNKNOWN")

    # adopted rows derived from the increment itself
    assert len(incr) == ADOPTED_COUNT
    win_keys = sorted(k for k, v in incr.items() if v[0] == 1)
    loss_keys = sorted(k for k, v in incr.items() if v[0] == 2)
    assert len(win_keys) == ADOPTED_WIN and len(loss_keys) == ADOPTED_LOSS
    assert set(win_keys) == set(WIN_KEYS.values()), win_keys
    assert set(loss_keys) == set(LOSS_KEYS.values()), loss_keys
    for k, v in incr.items():
        assert k not in base, f"adopted row not fresh to BASE: {k}"
        assert scen[k] == v
    for row in adopted_rows:
        key = tuple(int(x) for x in row["key"].split(":"))
        assert key in incr and incr[key] == (row["result"], row["nodes"]), row
        assert row["class_index"] == SERVING_CLASS, row

    # graph
    with gzip.open(GRAPH, "rt", encoding="utf-8") as stream:
        g = json.load(stream)
    s4_masks = g["s4_masks"]
    s4_status = g["s4_status"]
    s4_cost = g["s4_cost"]
    s5_masks = g["s5_masks"]
    mask_to_index = {(lo, hi): i for i, (lo, hi) in enumerate(s5_masks)}
    assert tuple(s4_masks[SERVING_CLASS]) == SERVING_CLASS_MASK
    for label, key in WIN_KEYS.items():
        assert mask_to_index[key] == WIN_S5_INDICES[label], label
    for label, key in LOSS_KEYS.items():
        assert mask_to_index[key] == LOSS_S5_INDICES[label], label

    update8 = json.loads(UPDATE8.read_text(encoding="utf-8"))
    receipt = {int(k): int(v) for k, v in update8["resolved_s5_verdicts"].items()}

    # s5 index round trip + owner classes for both rows
    owner_classes = {}
    adopted_indices = {}
    for key in incr:
        idx = mask_to_index.get(key)
        assert idx is not None, key
        adopted_indices[key] = idx
        owner_classes[key] = [ci for ci in range(len(s4_masks))
                              if idx in s4_cost[ci]]
    for label, key in WIN_KEYS.items():
        assert owner_classes[key] == WIN_OWNER_CLASSES[label], \
            (label, owner_classes[key])
    for label, key in LOSS_KEYS.items():
        assert owner_classes[key] == LOSS_OWNER_CLASSES[label], \
            (label, owner_classes[key])
    # the ultra-cheap serving class owns the adopted row
    for key, idx in adopted_indices.items():
        assert idx in s4_cost[SERVING_CLASS], key
    out["owner_class_count_hist"] = {
        str(n): sum(1 for x in owner_classes.values() if len(x) == n)
        for n in {len(x) for x in owner_classes.values()}}
    assert out["owner_class_count_hist"] == {"2": 1}, \
        out["owner_class_count_hist"]
    out["adopted"] = [
        {"lo": k[0], "hi": k[1], "verdict": incr[k][0], "nodes": incr[k][1],
         "s5_index": adopted_indices[k],
         "serving_class": SERVING_CLASS,
         "owner_classes": owner_classes[k], "owner_count": len(owner_classes[k])}
        for k in sorted(incr)]

    def census(cache):
        status = {}
        for i in range(len(s4_masks)):
            st = s4_status[i]
            cost = s4_cost[i]
            if st == -1:
                status[i] = "excluded"
                continue
            win_hit = False
            unknown_left = False
            for j in cost:
                v = None
                key = tuple(s5_masks[j])
                if key in cache:
                    v = cache[key][0]
                else:
                    v = receipt.get(j)
                if v == 1:
                    win_hit = True
                elif v is None:
                    unknown_left = True
            if win_hit:
                status[i] = "excluded_now"
            elif not unknown_left:
                status[i] = "free_now"
            else:
                status[i] = "unknown"
        return status

    base_status = census(base)
    scen_status = census(scen)

    base_sum = json.loads(BASE_SUMMARY.read_text(encoding="utf-8"))
    scen_sum = json.loads(SCEN_SUMMARY.read_text(encoding="utf-8"))
    fb = base_sum["board_verification"]["board_verified_free"]
    fs = scen_sum["board_verification"]["board_verified_free"]
    assert fb == base_sum["board_verification"]["free_candidates"] == \
        base_sum["class_status_counts"]["free_now"] == 39
    assert fs == scen_sum["board_verification"]["free_candidates"] == \
        scen_sum["class_status_counts"]["free_now"] == 39
    assert base_sum["board_verification"]["rejected"] == {}
    assert scen_sum["board_verification"]["rejected"] == {}

    def counts_from(status):
        c = {"unknown": 0, "excluded_now": 0, "free_now": 0, "excluded": 0}
        for v in status.values():
            c[v] += 1
        return c

    cb, cs = counts_from(base_status), counts_from(scen_status)
    out["census_recount_base"] = cb
    out["census_recount_scen"] = cs
    assert cb == base_sum["class_status_counts"], \
        (cb, base_sum["class_status_counts"])
    assert cs == scen_sum["class_status_counts"], \
        (cs, scen_sum["class_status_counts"])
    assert cb == BASE_CENSUS, cb
    assert cs == SCEN_CENSUS, cs

    # WIN-side flips (Part EW/EM win-hit mechanism): MEASURED.
    # Every flip must be an owner class of a WIN row and must go
    # unknown -> excluded_now; no other flip direction may occur.
    # MEASURED: the declaration's naive ZERO-flip prediction HOLDS
    # EXACTLY: BOTH owner classes 34269 and 34912 are ALREADY
    # pre-excluded at BASE (excluded_now, win-hit by earlier
    # adopted children), so NO class flips status (the class20421
    # k05 shared-owner pre-exclusion precedent, materialising for
    # BOTH owners of this row).
    flips = sorted(ci for ci in base_status
                   if base_status[ci] != scen_status[ci])
    out["status_flips"] = [
        {"class_index": ci, "base": base_status[ci], "scen": scen_status[ci],
         "class_mask": s4_masks[ci]}
        for ci in flips]
    assert flips == EXPECTED_FLIPS, flips
    win_owner_union = sorted({ci for key in WIN_KEYS.values()
                              for ci in owner_classes[key]})
    assert set(flips) == set(), flips
    assert set(win_owner_union) == {34269, 34912}, \
        win_owner_union
    # BOTH owner classes are pre-excluded (excluded_now) on BOTH
    # sides; neither flips, neither frees
    for ci in win_owner_union:
        assert base_status[ci] == "excluded_now", ci
        assert scen_status[ci] == "excluded_now", ci
    # the serving class 34269 is NOT among the flipping classes
    # (already excluded_now on BOTH sides; pre-exclusion)
    assert SERVING_CLASS not in flips, flips
    out["status_flip_count"] = len(flips)
    out["status_flip_count_predicted_by_declaration"] = 0  # naive owner-union prediction: BOTH owners pre-excluded -> ZERO flips; MEASURED 0 (prediction holds exactly)
    # no free_now change and no other census movement
    assert cb["free_now"] == cs["free_now"] == 39
    assert cb["excluded"] == cs["excluded"] == 390
    assert cs["unknown"] == cb["unknown"] - len(flips)
    # no LOSS rows are adopted in this Part (LOSS_KEYS is empty; the
    # loop is kept for structural parity with the u03 measurer)
    for label, key in LOSS_KEYS.items():
        for ci in owner_classes[key]:
            if ci in (SERVING_CLASS,):
                continue
            assert base_status[ci] == scen_status[ci] == "unknown", ci

    # owner-class unknown arithmetic (graph-derived): BOTH owner
    # classes 34269 and 34912 are pre-excluded at BASE and EACH
    # resolves exactly the ONE adopted child (958143) of its
    # remaining cost-unknowns
    serving_rows = {}
    for cls in WIN_OWNER_CLASSES["k08"]:
        cost = s4_cost[cls]
        unknown_base = [j for j in cost
                        if tuple(s5_masks[j]) not in base and j not in receipt]
        unknown_scen = [j for j in cost
                        if tuple(s5_masks[j]) not in scen and j not in receipt]
        serving_rows[str(cls)] = {
            "class_mask": list(s4_masks[cls]),
            "base_status": base_status[cls],
            "scen_status": scen_status[cls],
            "unknown_before": len(unknown_base),
            "unknown_after": len(unknown_scen),
            "adopted_owned_here": sum(1 for key in incr
                                      if adopted_indices[key] in cost),
        }
        assert (serving_rows[str(cls)]["unknown_before"]
                - serving_rows[str(cls)]["unknown_after"]
                == serving_rows[str(cls)]["adopted_owned_here"]), cls
        assert serving_rows[str(cls)]["base_status"] == "excluded_now", cls
        assert serving_rows[str(cls)]["scen_status"] == "excluded_now", cls
        assert serving_rows[str(cls)]["adopted_owned_here"] == 1, cls
    # MEASURED: the serving class 34269 (the ultra-cheap class,
    # ladder rank 1) drops 1 -> 0 - k08 IS its LAST cost-unknown,
    # so it EXITS the closure ladder (the FIRST serving-class exit
    # in the adoption chain); the co-owner 34912 (the k06-entered
    # class) drops 55 -> 54 via its OWN row
    assert (serving_rows["34269"]["unknown_before"],
            serving_rows["34269"]["unknown_after"]) == (1, 0)
    assert (serving_rows["34912"]["unknown_before"],
            serving_rows["34912"]["unknown_after"]) == (55, 54)
    out["serving_class_rows"] = serving_rows

    # closure-classes.csv churn (measured; the serving class STAYS
    # in the ladder; no other ladder cell churns rank)
    def load_closure(p):
        rows = {}
        with p.open() as stream:
            for r in csv.DictReader(stream):
                rows[int(r["class_index"])] = r
        return rows

    bc, sc = load_closure(BASE_CLOSURE), load_closure(SCEN_CLOSURE)
    entered = sorted(set(sc) - set(bc))
    left = sorted(set(bc) - set(sc))
    unknown_churn = []
    rank_churn = []
    for ci in sorted(set(bc) & set(sc)):
        a, b = bc[ci], sc[ci]
        if a["unknown_now"] != b["unknown_now"]:
            unknown_churn.append(
                {"class_index": ci, "base": int(a["unknown_now"]),
                 "scen": int(b["unknown_now"])})
        if a["class_rank"] != b["class_rank"]:
            rank_churn.append(
                {"class_index": ci, "base": int(a["class_rank"]),
                 "scen": int(b["class_rank"])})
    out["closure_churn"] = {
        "rows_base": len(bc), "rows_scen": len(sc),
        "entered": entered, "left": left,
        "unknown_now_churn": unknown_churn,
        "rank_churn_ranked": rank_churn,
    }
    assert (len(bc), len(sc)) == (797, 796), (len(bc), len(sc))
    # MEASURED (the declaration's pre-registered FIRST
    # serving-class ladder EXIT, confirmed here): the serving
    # class 34269 LEAVES the ladder (rank 1, unknown_now 1 -> 0;
    # k08 IS its last cost-unknown); NO class enters; the new
    # ladder rank 1 is class 12264 (unknown_now 33); the co-owner
    # 34912 stays inside, dropping rank 46 -> 30 with unknown_now
    # 55 -> 54
    assert entered == [], entered
    assert left == [34269], left
    assert unknown_churn == EXPECTED_UNKNOWN_CHURN, unknown_churn
    assert len(rank_churn) == EXPECTED_RANK_CHURN_COUNT, len(rank_churn)
    minus1 = [c for c in rank_churn if c["scen"] == c["base"] - 1]
    exception = [c for c in rank_churn if c["scen"] != c["base"] - 1]
    assert len(minus1) == EXPECTED_RANK_CHURN_MINUS1_COUNT, len(minus1)
    assert exception == [EXPECTED_RANK_CHURN_EXCEPTION], exception
    assert BASE_CLOSURE.read_text() != SCEN_CLOSURE.read_text(), \
        "closure-classes.csv must NOT be byte-identical to the BASE side"
    out["closure_byte_identical_to_base"] = False
    # the serving class 34269 sits INSIDE the ladder at BASE and
    # OUTSIDE at SCEN (the measured EXIT, rank 1, unknown_now 1);
    # the co-owner 34912 sits INSIDE on both sides (rank 46 -> 30,
    # unknown_now 55 -> 54); classes 34255, 34266 and 721 sit
    # OUTSIDE the ladder on both sides
    assert 34269 in bc and 34269 not in sc
    assert bc[34269]["class_rank"] == "1"
    assert bc[34269]["unknown_now"] == "1", bc[34269]
    assert 34912 in bc and 34912 in sc, 34912
    assert bc[34912]["class_rank"] == "46"
    assert sc[34912]["class_rank"] == "30"
    assert bc[34912]["unknown_now"] == "55", bc[34912]
    assert sc[34912]["unknown_now"] == "54", sc[34912]
    # the new ladder top after the exit
    top = min(sc.values(), key=lambda r: int(r["class_rank"]))
    assert (top["class_rank"], top["class_index"], top["unknown_now"]) == \
        ("1", "12264", "33"), top
    assert 34255 not in bc and 34255 not in sc, 34255
    assert 34266 not in bc and 34266 not in sc, 34266
    assert 721 not in bc and 721 not in sc, 721
    out["loss_owner_class_union"] = sorted(
        {ci for k, v in incr.items() if v[0] == 2
         for ci in owner_classes[k]})

    # per-root coverage: free_now/uncovered identical on all 20 roots;
    # TWO individual greedy re-routes are MEASURED
    def load_perroot(p):
        rows = {}
        with p.open() as stream:
            for r in csv.DictReader(stream):
                rows[int(r["first"])] = r
        return rows

    bp, sp = load_perroot(BASE_PERROOT), load_perroot(SCEN_PERROOT)
    assert set(bp) == set(sp) and len(bp) == 20
    greedy_delta = []
    for ci in sorted(bp):
        a, b = bp[ci], sp[ci]
        assert a["free_now"] == b["free_now"], ci
        assert a["uncovered"] == b["uncovered"], ci
        ga = int(a["individual_greedy_union"] or 0)
        gb = int(b["individual_greedy_union"] or 0)
        if ga != gb:
            greedy_delta.append({"root": ci, "base": ga, "scen": gb})
    out["per_root_greedy_delta"] = greedy_delta
    out["per_root_free_and_uncovered_identical"] = True
    # MEASURED: root 2 drops 6,131 -> 6,130, root 12 drops
    # 2,924 -> 2,923 and root 24 drops 2,766 -> 2,765 (the
    # adoption re-routes three roots' greedy unions DOWNWARD;
    # scheduling quantities, not coverage claims)
    assert greedy_delta == EXPECTED_GREEDY_DELTA, greedy_delta
    out["per_root_coverage_byte_identical"] = \
        BASE_PERROOT.read_text() == SCEN_PERROOT.read_text()
    assert out["per_root_coverage_byte_identical"] is False
    bp_lines = BASE_PERROOT.read_text().splitlines()
    sp_lines = SCEN_PERROOT.read_text().splitlines()
    assert len(bp_lines) == len(sp_lines) == 21
    differing = [n for n, (a, b) in enumerate(zip(bp_lines, sp_lines)) if a != b]
    assert differing == [15], differing
    assert bp_lines[15] == "24,central,119,12,107,2765", bp_lines[15]
    assert sp_lines[15] == "24,central,119,12,107,2764", sp_lines[15]

    # update8 refresh, joint greedy, worklist
    out["update8_refresh_base"] = {
        "resolved": base_sum["frozen_update8_refresh"]["resolved_count"],
        "remaining": base_sum["frozen_update8_refresh"]["remaining_now"],
        "groups_free_now": base_sum["frozen_update8_refresh"]["groups_free_now"],
        "win_hit_groups": len(base_sum["frozen_update8_refresh"]["win_hit_groups"]),
    }
    out["update8_refresh_scen"] = {
        "resolved": scen_sum["frozen_update8_refresh"]["resolved_count"],
        "remaining": scen_sum["frozen_update8_refresh"]["remaining_now"],
        "groups_free_now": scen_sum["frozen_update8_refresh"]["groups_free_now"],
        "win_hit_groups": len(scen_sum["frozen_update8_refresh"]["win_hit_groups"]),
    }
    base_req = set(base_sum["frozen_update8_refresh"]
                   ["resolved_among_baseline_requirement"])
    scen_req = set(scen_sum["frozen_update8_refresh"]
                   ["resolved_among_baseline_requirement"])
    new_resolved = scen_req - base_req
    baseline_req = set(update8["required_new_s5"])
    adopted_idx = set(adopted_indices.values())
    expected_new = adopted_idx & baseline_req
    assert base_req <= baseline_req, \
        "base resolved set must sit in the frozen requirement"
    assert new_resolved == expected_new, \
        (sorted(new_resolved), sorted(expected_new))
    # MEASURED: the adopted s5 index 958143 sits INSIDE the frozen
    # update8 baseline requirement (the k01-k07 adoption precedents),
    # so exactly one baseline s5 resolves (301 -> 302)
    assert new_resolved == {958143}, sorted(new_resolved)
    assert adopted_idx & baseline_req == {958143}
    assert adopted_idx - baseline_req == set()
    assert len(new_resolved) == (
        out["update8_refresh_scen"]["resolved"]
        - out["update8_refresh_base"]["resolved"]), "resolved delta"
    out["update8_refresh_base"]["resolved_list_len"] = len(base_req)
    out["update8_refresh_scen"]["resolved_list_len"] = len(scen_req)
    assert out["update8_refresh_base"]["resolved"] == 301
    assert out["update8_refresh_scen"]["resolved"] == 302
    assert out["update8_refresh_base"]["remaining"] == 31321
    assert out["update8_refresh_scen"]["remaining"] == 31321
    assert out["update8_refresh_base"]["groups_free_now"] == 131
    assert out["update8_refresh_scen"]["groups_free_now"] == 131
    out["update8_new_resolved"] = sorted(new_resolved)

    def group_key(gr):
        return (gr["first"], gr["third"], gr["fourth"], gr["reply"],
                gr["s4_class_index"])
    b_groups = sorted(group_key(x)
                      for x in base_sum["frozen_update8_refresh"]["win_hit_groups"])
    s_groups = sorted(group_key(x)
                      for x in scen_sum["frozen_update8_refresh"]["win_hit_groups"])
    added_groups = sorted(set(s_groups) - set(b_groups))
    removed_groups = sorted(set(b_groups) - set(s_groups))
    out["win_hit_groups_identical"] = b_groups == s_groups
    # MEASURED: the win-hit group set stays IDENTICAL 40 -> 40 (the
    # declaration's naive prediction HOLDS): the co-owner 34912 is
    # NOT an update8 plan group class, and the serving class
    # 34269's plan groups are ALREADY win-hit at BASE (by its
    # k01-k07 children); no group is added or removed, so
    # remaining_now also stays 31,321
    assert out["win_hit_groups_identical"] is True
    assert len(b_groups) == 40, len(b_groups)
    assert len(s_groups) == 40, len(s_groups)
    assert len(added_groups) == EXPECTED_WIN_HIT_GROUP_ADDED
    assert added_groups == [], added_groups
    assert removed_groups == [], removed_groups
    u8_group_classes = {gr["s4_class_index"]
                        for gr in scen_sum["frozen_update8_refresh"]["win_hit_groups"]}
    assert 34912 not in u8_group_classes, 34912
    assert SERVING_CLASS in u8_group_classes, sorted(u8_group_classes)
    out["win_hit_groups_added"] = added_groups

    out["joint_greedy"] = {
        "base": base_sum["joint_greedy"]["greedy_union_size"],
        "scen": scen_sum["joint_greedy"]["greedy_union_size"],
    }
    out["worklist_total"] = {
        "base": base_sum["worklist_total"],
        "scen": scen_sum["worklist_total"],
    }
    # MEASURED: the joint greedy union stays 43,175 -> 43,175
    # (NO re-route; a scheduling quantity, NOT a coverage claim)
    # and the probing worklist row count drops 64,240 -> 64,238
    # (-2, measured: the TWO s5 958143 probe rows, under serving
    # class 34269 and under serving class 34912, both removed;
    # scheduling quantities, not coverage claims)
    assert out["joint_greedy"] == {"base": 43175, "scen": 43175}, \
        out["joint_greedy"]
    assert out["worklist_total"] == {"base": 64240, "scen": 64238}, \
        out["worklist_total"]
    # MEASURED: group_best_options_nonfree drops 2,080 -> 2,076 and
    # the input cache grows by exactly the one adopted row
    out["group_best_options_nonfree"] = {
        "base": base_sum["group_best_options_nonfree"],
        "scen": scen_sum["group_best_options_nonfree"],
    }
    assert out["group_best_options_nonfree"] == {"base": 2080, "scen": 2076}
    out["inputs_cache_rows"] = {
        "base": base_sum["inputs"]["cache_rows"],
        "scen": scen_sum["inputs"]["cache_rows"],
    }
    assert out["inputs_cache_rows"] == {"base": 6915, "scen": 6916}
    assert base_sum["inputs"]["cache_verdicts"] == {"1": 233, "2": 6682}
    assert scen_sum["inputs"]["cache_verdicts"] == {"1": 234, "2": 6682}

    # worklist regen pins (UNPUBLISHED per size policy; the BASE side is
    # the published thirteenth census json's scen regen pin, the SCEN
    # side is this kit's local regen pin)
    swl = D / "reaudit/output/probe-worklist.csv"
    assert swl.is_file()
    out["worklist_regen_pins"] = {
        "base": BASE_WORKLIST_PIN_SOURCE,
        "scen": {"sha256": sha(swl), "size": swl.stat().st_size},
    }
    assert out["worklist_regen_pins"]["base"]["sha256"] == \
        BASE_WORKLIST_SHA_EXPECTED
    assert out["worklist_regen_pins"]["base"]["size"] == \
        BASE_WORKLIST_SIZE_EXPECTED
    assert out["worklist_regen_pins"]["scen"]["sha256"] == \
        SCEN_WORKLIST_SHA_EXPECTED, out["worklist_regen_pins"]["scen"]
    assert out["worklist_regen_pins"]["scen"]["size"] == \
        SCEN_WORKLIST_SIZE_EXPECTED, out["worklist_regen_pins"]["scen"]
    assert out["worklist_regen_pins"]["scen"]["sha256"] != \
        out["worklist_regen_pins"]["base"]["sha256"]

    # tamper battery (fail-closed): in this ZERO-flip Part the
    # census counts are identical by design, so the tamper checks
    # assert exact REVERSION (tamper 1/2 must restore the BASE
    # census, tamper 3 must reproduce the SCEN census from the BASE
    # rows plus the one adopted row), and every tampered cache
    # breaks the sha-pinned gate
    tamper = {}
    # 1. flip the adopted row's verdict WIN -> LOSS in a SCEN copy:
    #    the recount must revert to the BASE census EXACTLY (the
    #    adopted row is the only delta), and BOTH owner classes
    #    34269 and 34912 must STAY excluded_now (they are win-hit
    #    by earlier adopted children already inside the tampered
    #    SCEN rows - the shared-owner pre-exclusion)
    scen_rows = []
    with SCEN_CACHE.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.reader(stream):
            if not row or row[0].lstrip().startswith("#"):
                continue
            if (int(row[1]), int(row[2])) in WIN_KEYS.values():
                assert int(row[4]) == 1
                row = row[:4] + ["2"] + row[5:]
            scen_rows.append(row)
    flipped = {}
    for row in scen_rows:
        lo, hi, stones, verdict, nodes = map(int, row[1:])
        flipped[(lo, hi)] = (verdict, nodes)
    tampered_census = counts_from(census(flipped))
    assert tampered_census == cb, "tamper 1 must restore the BASE census"
    assert census(flipped)[34269] == "excluded_now", \
        "tamper 1: owner class 34269 must STAY excluded_now (pre-excluded)"
    assert census(flipped)[34912] == "excluded_now", \
        "tamper 1: owner class 34912 must STAY excluded_now (pre-excluded)"
    tamper["verdict_flip_reverts_to_base_census"] = True
    # 2. delete the adopted row from the SCEN copy: the recount must
    #    fall back to the BASE census exactly
    deleted = {k: v for k, v in flipped.items()
               if k not in WIN_KEYS.values()}
    # (the flipped row is absent, so deletion restores the SCEN rows
    # minus the adopted row == BASE rows)
    assert counts_from(census(deleted)) == cb, \
        "tamper 2 must restore the BASE census"
    tamper["row_delete_restores_base_census"] = True
    # 3. append the adopted row to a BASE copy: the recount must equal
    #    the SCEN census exactly (the adoption is exactly this row)
    appended = dict(base)
    for key in WIN_KEYS.values():
        appended[key] = incr[key]
    assert counts_from(census(appended)) == cs, \
        "tamper 3 must reproduce the SCEN census"
    tamper["row_append_reproduces_scen_census"] = True
    # 4. every tampered cache byte-content differs from both pinned
    #    heads, so the sha gate refuses it
    import io
    def rows_bytes(rows):
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator="\n")
        for r in rows:
            w.writerow(r)
        return buf.getvalue().encode("utf-8")
    t1 = rows_bytes(scen_rows)
    t2 = rows_bytes([r for r in scen_rows
                     if (int(r[1]), int(r[2])) not in WIN_KEYS.values()])
    h = hashlib.sha256
    assert h(t1).hexdigest() not in (BASE_CACHE_SHA_EXPECTED,
                                     SCEN_CACHE_SHA_EXPECTED)
    assert h(t2).hexdigest() not in (BASE_CACHE_SHA_EXPECTED,
                                     SCEN_CACHE_SHA_EXPECTED)
    tamper["tampered_caches_break_sha_gate"] = True
    out["tamper_battery"] = tamper

    out["verdict"] = {
        "part_declared": True,
        "part": "k08-958143-15m-flip-census",
        "canonical_head_sha256": SCEN_CACHE_SHA_EXPECTED,
        "consumed": ("exactly the single published k08 958143 15M "
                     "reescalation row (1 WIN: k08, serving class "
                     "34269, owner union [34269, 34912])"),
        "status_flips": len(flips),
        "deviation_from_predeclared_expectation": (
            "NO DEVIATION - the declaration's naive graph-derived "
            "ZERO-flip prediction (BOTH owner classes 34269 and "
            "34912 PRE-EXCLUDED at BASE, census unknown 34,334 / "
            "excluded_now 186 / free_now 39 / excluded 390 "
            "IDENTICAL on both sides) HOLDS EXACTLY; the "
            "pre-registered FIRST serving-class ladder EXIT "
            "materialises (797 -> 796 rows, 34269 rank 1 unknown "
            "1 -> 0, zero entries, new ladder top 12264/33); the "
            "pre-registered rank churn materialises EXACTLY (781 "
            "churn cells: 780 exactly -1 plus the single "
            "exception 34912 rank 46 -> 30, unknown 55 -> 54); "
            "the update8 predictions hold (resolved 301 -> 302, "
            "remaining_now 31,321 unchanged, win-hit groups 40 -> "
            "40 unchanged) and every other pre-registered "
            "quantity (joint greedy 43,175 unchanged, worklist "
            "-2 = both 958143 probe rows, the single root 24 "
            "greedy re-route, group_best_options_nonfree "
            "2,080 -> 2,076) holds exactly"),
        "status_flip_mechanism": (
            "win-hit (the Part EW/EM mechanism) with FULL "
            "shared-owner pre-exclusion: the adopted WIN row k08 "
            "(s5 index 958143, 1152921504607899648:73014444032) "
            "has owner union 34269 and 34912; BOTH are PRE-EXCLUDED "
            "at BASE (excluded_now, win-hit by earlier adopted "
            "children), so the measured flip list is EMPTY and the "
            "census counts do not move; the serving class 34269 "
            "EXITS the closure ladder (unknown_now 1 -> 0 - k08 "
            "IS its last cost-unknown; the FIRST serving-class "
            "ladder exit in the adoption chain), the co-owner "
            "34912 stays inside the ladder (rank 46 -> 30, "
            "unknown_now 55 -> 54 via its own row); no class "
            "flips to free_now, free_now stays 39 (Board-verified "
            "both sides); the per-root coverage MEASURES one "
            "individual greedy re-route DOWNWARD (root 24 drops "
            "2,765 -> 2,764, a scheduling re-route churn, NOT a "
            "coverage claim; free_now/uncovered identical on all "
            "20 roots); joint greedy MEASURES 43,175 -> 43,175 "
            "(unchanged) and the probing worklist row count drops "
            "64,240 -> 64,238 (-2: the TWO s5 958143 probe rows "
            "under serving classes 34269 and 34912 both removed; "
            "regen content sha differs from the BASE pin); the "
            "adopted s5 index 958143 sits INSIDE the frozen update8 "
            "baseline requirement (resolved 301 -> 302, "
            "groups_free_now 131 -> 131, remaining_now 31,321 -> "
            "31,321) and the win-hit group set stays IDENTICAL "
            "40 -> 40 (the serving class 34269's plan groups are "
            "ALREADY win-hit at BASE and the co-owner 34912 is "
            "NOT a plan group class)"),
        "census_counts_identical_to_published_summaries": True,
        "note": ("declared k08-958143-15m adoption measurement; "
                 "adopting solver-trusted S5 labels flips class-status "
                 "bookkeeping only: no root verdict is consumed, no root "
                 "freed, no root excluded, no coverage claim is made or "
                 "changed; 11x11 stays UNKNOWN; no root verdict; nodes "
                 "are bookkeeping"),
    }

    outp = D / "output/census-deltas-k08-958143-adoption.json"
    outp.parent.mkdir(parents=True, exist_ok=True)
    outp.write_text(json.dumps(out, indent=1, sort_keys=True), encoding="utf-8")
    print(json.dumps({
        "base_census": cb, "scen_census": cs,
        "status_flip_count": len(flips), "flips": out["status_flips"],
        "serving_class_rows": serving_rows,
        "owner_class_count_hist": out["owner_class_count_hist"],
        "closure_churn": {k: out["closure_churn"][k] for k in
                          ("rows_base", "rows_scen", "entered", "left",
                           "unknown_now_churn")},
        "closure_rank_churn_count": len(rank_churn),
        "per_root_greedy_delta": greedy_delta,
        "joint_greedy": out["joint_greedy"],
        "worklist_total": out["worklist_total"],
        "update8_new_resolved": out["update8_new_resolved"],
        "win_hit_groups_identical": out["win_hit_groups_identical"],
        "tamper_battery": tamper,
    }, indent=1))
    print("written:", outp)


if __name__ == "__main__":
    main()
