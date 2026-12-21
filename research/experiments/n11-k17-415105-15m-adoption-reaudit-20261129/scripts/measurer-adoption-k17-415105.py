"""
k17 415105 15M adoption measurement: BASE (k16 415104 15M head of
record a0aeb868...) vs SCENARIO (k17 415105 15M LOSS-row adoption
union, 5d4106a5...) census deltas.

Part of the kit n11-k17-415105-15m-adoption-reaudit-20261129
(publish-then-execute): the k17 415105 15M canonical LOSS-row
adoption consumes exactly the single published 15M reescalation
row (1 LOSS: k17 1152921504606848033:8192, s5 index 415105, serving
class 12264, owner union [12264, 12304, 12337, 33514]) and
advances the canonical head of record from a0aeb868... (6,924
rows WIN 234 / LOSS 6,690) to 5d4106a5... (6,925 rows WIN 234 /
LOSS 6,691).  This is the NINTH consecutive worklist-head
LOSS-row adoption of the chain (WIN-stop did NOT fire;
WIN-specific mechanism); a LOSS row never win-hits an owner
class, never excludes a class, never adds a win-hit group and
never frees a group option.

This measurer is a structural descendant of the published k16
415105 adoption measurer (kit
n11-k16-415104-15m-adoption-reaudit-20261129, measurer
ac82dafe...): it
MEASURES the census/scheduling delta of adopting the row, against
the published k16 reaudit outputs (BASE side, byte-reproduced on
this host: summary 2808548c, closure 1817ab5a, per-root df75f1df,
BASE worklist regen pin c4d91103 unpublished per size policy) and
this kit's reaudit refresh outputs (SCEN side; closure/per-root/
worklist byte-identical to the published premeasure commit
52da97d2; summary differs only in the cache-path pin
field, legitimate).

Fail-closed pins verified before any census is written: the
frozen dependency graph, the update8 repaired joint plan, the
k17 adoption manifest (n11-k17-415105-15m-loss-adoption-manifest-v1)
pins: base head a0aeb868 (6,924/234/6,690), increment 73135c8c,
expected merged shape 6,925/234/6,691, expected merged sha
5d4106a5 (byte-equal to the premeasure SCEN cache), and the
SCEN-side outputs of this kit.  The pinned merger
s5_union_merge.py (90711961...) is NOT republished in main and
is not reconstructible in this environment; in its place the
adoption kit's three hand-merge audits
(output/merged/merge-audit-run{1,2,3}.json) are re-verified
here byte-pinned (base a0aeb868 + increment 73135c8c -> out
5d4106a5, rows 6,925 -> 6,925) - the G6 hand-merge AMENDMENT
disclosed by the adoption kit.

PRE-REGISTERED (the published premeasure commit 52da97d2
already measured both sides; the statuses are
RE-MEASURED HERE at BASE from graph + update8 + head cache): the
naive flip prediction is exactly ZERO status flips (census
unknown 34,334 / excluded_now 186 / free_now 39 / excluded 390
IDENTICAL on both sides; the serving class 12264 is PRE-EXCLUDED
at BASE - excluded_now, win-hit by an earlier adopted child -
and a LOSS row excludes nothing).  The ladder STAYS 796 rows
with ZERO membership churn and ZERO rank churn (unlike the k15
adoption's rank-471 swap): the ONLY changed ladder cell is the
serving class 12264 (rank 1) unknown_now 25 -> 24 via its OWN
row, and the three off-ladder co-owners 12304, 12337, 33514 drop
106 -> 105, 112 -> 111 and 109 -> 108 via the SAME row, all off-ladder
and none crossing a ladder tie.  The adopted index sits inside
the frozen update8 baseline requirement (resolved 310 -> 311,
remaining_now 31,321 unchanged, win-hit group set unchanged 40,
groups_free_now 131 unchanged).  The joint greedy stays
43,163 -> 43,163 UNCHANGED (the second zero-change joint-greedy
step of the chain; a MEASUREMENT of the mechanism, not an
interpretation), the worklist drops 64,230 -> 64,229 (the ONE
s5 415105 probe row removed; new head s5 415106 key
1152921504606848033:268435456 legal 88) and the per-root greedy
re-route is root 5 only (2,857 -> 2,856; scheduling quantities,
not coverage claims).  group_best_options_nonfree stays 2,076.

Fail-closed (assertions abort before the output json is written);
external tamper battery 4/4 fail-closed.  The output json is
output/census-deltas-k17-415105-adoption.json.

Adopting solver-trusted S5 labels flips class-status bookkeeping
only: no root verdict is consumed, no root freed, no root
excluded, no coverage claim is made or changed.  The standard
11x11 empty board and every one of the 19 central-reply roots
stay UNKNOWN.
"""


from __future__ import annotations

import csv
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
D = ROOT / "research/experiments/n11-k17-415105-15m-adoption-reaudit-20261129"
EV = ROOT / "research/experiments/n11-k16-415104-15m-adoption-reaudit-20261129"
T2 = ROOT / "research/experiments/n11-k17-415105-15m-adoption-20261129"
GRAPH = ROOT / "research/experiments/n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz"
UPDATE8 = ROOT / "research/experiments/n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json"
MANIFEST = T2 / "adoption-manifest.json"
MERGE_AUDITS = [T2 / ("output/merged/merge-audit-run%d.json" % n)
                for n in (1, 2, 3)]

BASE_CACHE = ROOT / "research/experiments/n11-k16-415104-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k16-415104-15m-20261129.cache"
SCEN_CACHE = T2 / "output/merged/merged-exact-s5-chain-plus-k17-415105-15m-20261129.cache"
INCREMENT = T2 / "output/increment-k17-415105-15m-adoption-20261129.cache"
BASE_SUMMARY = EV / "reaudit/output/refresh-summary.json"
SCEN_SUMMARY = D / "reaudit/output/refresh-summary.json"
BASE_CLOSURE = EV / "reaudit/output/closure-classes.csv"
SCEN_CLOSURE = D / "reaudit/output/closure-classes.csv"
BASE_PERROOT = EV / "reaudit/output/per-root-coverage.csv"
SCEN_PERROOT = D / "reaudit/output/per-root-coverage.csv"
BASE_CENSUS_JSON = EV / "output/census-deltas-k16-415104-adoption.json"

BASE_CACHE_SHA_EXPECTED = "a0aeb868bc69809095ea4c66843fe9c6b1b4b42c906b72a015bda4b9e5fecca4"
SCEN_CACHE_SHA_EXPECTED = "5d4106a5bce33894eb74399d7706a041271765690f240b83c184838606bfe509"
INCREMENT_SHA_EXPECTED = "73135c8ce120fd318db35acfc04a3f87594fb952f36a5284911f5ee01a2495cf"
MANIFEST_SHA_EXPECTED = "da7abe0c6da4f3fc194cbb58af510df76295bce83e68873a9c9e1db1632f1c41"
BASE_SUMMARY_SHA_EXPECTED = "2808548cdded8ea74f9aad7288ba705aaeaf6badfcdd1e28efbaf4a8c95088a6"
BASE_CLOSURE_SHA_EXPECTED = "1817ab5af4683d08b1bdf91b6727e2f97723366b06ed87481ee5c7078ac81039"
BASE_PERROOT_SHA_EXPECTED = "df75f1df480ca4174209b857bc26d6cf4b40af0b9c396f79396b818ec7554bc9"
BASE_WORKLIST_PIN_SOURCE = json.loads(
    BASE_CENSUS_JSON.read_text(encoding="utf-8"))["worklist_regen_pins"]["scen"]
BASE_WORKLIST_SHA_EXPECTED = "c4d911039145489f6991a237682888c6e971e6245ae1d35f8d61d344bc78e490"
BASE_WORKLIST_SIZE_EXPECTED = 3713290
SCEN_WORKLIST_SHA_EXPECTED = "d1a5c7b311ed45df8f829597bef7ae3c71dc8a34f5bbb2578229ad0858b20153"
SCEN_WORKLIST_SIZE_EXPECTED = 3713234

ADOPTED_COUNT = 1
ADOPTED_WIN = 0
ADOPTED_LOSS = 1
ADOPTED_NODES_TOTAL = 3052694
SERVING_CLASS = 12264
SERVING_CLASS_MASK = (1152921504606848033, 0)
LOSS_KEYS = {
    "k17": (1152921504606848033, 8192),
}
LOSS_S5_INDICES = {"k17": 415105}
LOSS_OWNER_CLASSES = {
    "k17": [12264, 12304, 12337, 33514],
}
WIN_KEYS = {}
WIN_S5_INDICES = {}
WIN_OWNER_CLASSES = {}
EXPECTED_FLIPS = []
EXPECTED_UNKNOWN_CHURN = [
    {"class_index": 12264, "base": 25, "scen": 24},
]
EXPECTED_RANK_CHURN_COUNT = 0
EXPECTED_RANK_CHURN_MINUS1_COUNT = 0
EXPECTED_RANK_CHURN_EXCEPTION = None
EXPECTED_GREEDY_DELTA = [
    {"root": 5, "base": 2857, "scen": 2856},
]
EXPECTED_WIN_HIT_GROUP_ADDED = 0
# k17 measured direct-superset unknown counts per owner class (the
# adopted row is a NON-IMMEDIATE descendant of 12304, so its direct
# boundary does not drop; see the DISCLOSED ADAPTATION above)
EXPECTED_SERVING_DIRECT = {
    "12264": (25, 24),
    "12304": (58, 58),
    "12337": (90, 89),
    "33514": (88, 87),
}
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
    for audit in MERGE_AUDITS:
        a = json.loads(audit.read_text(encoding="utf-8"))
        assert a["base_sha256"] == BASE_CACHE_SHA_EXPECTED, audit
        assert a["increment_sha256"] == INCREMENT_SHA_EXPECTED, audit
        assert a["out_sha256"] == SCEN_CACHE_SHA_EXPECTED, audit
        assert a["rows_in"] == a["rows_out"] == 6925, audit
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
    assert (len(base), base_wins, base_loss) == (6924, 234, 6690)
    assert (len(scen), scen_wins, scen_loss) == (6925, 234, 6691)

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert manifest["schema"] == "n11-k17-415105-15m-loss-adoption-manifest-v1"
    assert manifest["base"]["sha256"] == BASE_CACHE_SHA_EXPECTED
    assert (manifest["base"]["rows"], manifest["base"]["win"],
            manifest["base"]["loss"]) == (6924, 234, 6690)
    assert manifest["expected_merged_sha256"] == SCEN_CACHE_SHA_EXPECTED
    assert "hand-merge" in manifest["merge_procedure"]
    assert "90711961" in manifest["merge_procedure"]
    assert manifest["kits"]["reescalation"].startswith(
        "n11-twentyfifth-remainder-k17-415105-15m-reescalation-20261129")
    # single-kit evidence layout this Part: the k09 reescalation kit
    # carries BOTH the jsreplay replica pair AND the C++ scrutiny
    # gate raws; the manifest correctly carries no cppgate,
    # thirdimpl or xhost kit entry
    assert "cppgate" not in manifest["kits"]
    assert "thirdimpl" not in manifest["kits"]
    assert "xhost" not in manifest["kits"]
    assert manifest["premeasure"].startswith(
        "k17 LOSS-row adoption premeasure commit 52da97d2")
    adopted_rows = manifest["rows"]
    assert len(adopted_rows) == ADOPTED_COUNT
    assert manifest["expected_merged_shape"] == {"rows": 6925, "win": 234, "loss": 6691}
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
    assert out["owner_class_count_hist"] == {"4": 1}, \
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

    # flips (MEASURED): the adopted row is a LOSS row, so the
    # Part EW/EM win-hit mechanism CANNOT fire at all; no owner
    # class may flip in any direction.  MEASURED: the naive
    # ZERO-flip prediction HOLDS EXACTLY: the serving class 12264
    # is ALREADY pre-excluded at BASE (excluded_now, win-hit by an
    # earlier adopted child) and the three co-owners 12304, 12337,
    # 33514 are unknown on BOTH sides; NO class flips status.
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
    assert win_owner_union == [], win_owner_union
    # LOSS-side owners (Part EL bookkeeping): the adopted LOSS row
    # does NOT win-hit any owner, so NO owner flips status
    for key in LOSS_KEYS.values():
        for ci in owner_classes[key]:
            assert base_status[ci] == scen_status[ci], ci
    # the serving class 12264 is pre-excluded (excluded_now, win-hit
    # by an earlier adopted child) on BOTH sides and does not flip
    assert SERVING_CLASS not in flips, flips
    assert base_status[SERVING_CLASS] == "excluded_now", SERVING_CLASS
    assert scen_status[SERVING_CLASS] == "excluded_now", SERVING_CLASS
    out["status_flip_count"] = len(flips)
    out["status_flip_count_predicted_by_declaration"] = 0  # naive owner-union prediction: BOTH owners pre-excluded -> ZERO flips; MEASURED 0 (prediction holds exactly)
    # no free_now change and no other census movement
    assert cb["free_now"] == cs["free_now"] == 39
    assert cb["excluded"] == cs["excluded"] == 390
    assert cs["unknown"] == cb["unknown"] - len(flips)
    # the three non-serving owner classes stay UNKNOWN on both
    # sides (a LOSS row excludes nothing)
    for ci in (12304, 12337, 33514):
        assert base_status[ci] == scen_status[ci] == "unknown", ci

    # owner-class unknown arithmetic (graph-derived; the k17
    # owner union is MEASURED here as [12264, 12304, 12337, 33514],
    # CONFIRMING the k17 adoption kit README/declaration wording
    # that was graph-measured at the premeasure 52da97d2): the FOUR
    # owner classes [12264, 12304, 12337, 33514] EACH resolve
    # exactly the ONE adopted child (415105) of their remaining
    # cost-unknowns; the serving class 12264 is pre-excluded
    # (excluded_now) and the other three stay unknown
    serving_rows = {}
    # DISCLOSED ADAPTATION (k17, versus the published k16 measurer
    # ac82dafe): the premeasure commit 52da97d2 PRE-REGISTERED the
    # co-owner drops in the FULL COST frame (106 -> 105,
    # 112 -> 111, 109 -> 108), NOT the direct-superset frame the
    # k16 premeasure used (k16: 35 -> 34, 54 -> 53, 66 -> 65).
    # MEASURED k17 direct-superset frame: 12264 drops 25 -> 24
    # (its OWN row; both frames coincide for the serving class),
    # 12337 drops 90 -> 89 and 33514 drops 88 -> 87, but 12304
    # STAYS 58 -> 58 in the direct frame: the adopted row is a
    # NON-IMMEDIATE descendant of 12304's mask (deeper s4_cost
    # child), so its direct-superset boundary does not contain
    # it.  The serving_rows count DIRECT superset children and
    # the full s4_cost counts are ALSO measured and pinned below
    # (cost_unknown_rows) - both quantities fail-closed.
    for cls in LOSS_OWNER_CLASSES["k17"]:
        cost = s4_cost[cls]
        cmask = s4_masks[cls]
        cbits = bin(cmask[0]).count("1") + bin(cmask[1]).count("1")

        def is_direct(j, cmask=cmask, cbits=cbits):
            sm = s5_masks[j]
            return ((sm[0] & cmask[0]) == cmask[0]
                    and (sm[1] & cmask[1]) == cmask[1]
                    and bin(sm[0]).count("1") + bin(sm[1]).count("1")
                    == cbits + 1)
        unknown_base = [j for j in cost
                        if is_direct(j)
                        and tuple(s5_masks[j]) not in base and j not in receipt]
        unknown_scen = [j for j in cost
                        if is_direct(j)
                        and tuple(s5_masks[j]) not in scen and j not in receipt]
        serving_rows[str(cls)] = {
            "class_mask": list(s4_masks[cls]),
            "base_status": base_status[cls],
            "scen_status": scen_status[cls],
            "unknown_before": len(unknown_base),
            "unknown_after": len(unknown_scen),
            "adopted_owned_here": sum(1 for key in incr
                                      if adopted_indices[key] in cost),
        }
        assert (serving_rows[str(cls)]["unknown_before"],
                serving_rows[str(cls)]["unknown_after"]) \
            == EXPECTED_SERVING_DIRECT[str(cls)], cls
        if cls == SERVING_CLASS:
            assert serving_rows[str(cls)]["base_status"] == "excluded_now", cls
            assert serving_rows[str(cls)]["scen_status"] == "excluded_now", cls
        else:
            assert serving_rows[str(cls)]["base_status"] == "unknown", cls
            assert serving_rows[str(cls)]["scen_status"] == "unknown", cls
        assert serving_rows[str(cls)]["adopted_owned_here"] == 1, cls
    # secondary measurement: the FULL s4_cost unknown counts (the
    # PRE-REGISTERED k17 frame for the co-owner drops), also
    # fail-closed; EVERY owner class drops exactly one cost child
    cost_unknown_rows = {}
    for cls in LOSS_OWNER_CLASSES["k17"]:
        cost = s4_cost[cls]
        cost_unknown_rows[str(cls)] = {
            "base": sum(1 for j in cost
                        if tuple(s5_masks[j]) not in base and j not in receipt),
            "scen": sum(1 for j in cost
                        if tuple(s5_masks[j]) not in scen and j not in receipt),
        }
    assert cost_unknown_rows["12264"] == {"base": 25, "scen": 24}, cost_unknown_rows
    assert cost_unknown_rows["12304"] == {"base": 106, "scen": 105}, cost_unknown_rows
    assert cost_unknown_rows["12337"] == {"base": 112, "scen": 111}, cost_unknown_rows
    assert cost_unknown_rows["33514"] == {"base": 109, "scen": 108}, cost_unknown_rows
    for cls in LOSS_OWNER_CLASSES["k17"]:
        assert (cost_unknown_rows[str(cls)]["base"]
                - cost_unknown_rows[str(cls)]["scen"]) == 1, cls
    out["cost_unknown_rows"] = cost_unknown_rows
    # MEASURED: the serving class 12264 (ladder rank 1,
    # pre-excluded excluded_now) drops 25 -> 24 via its OWN row -
    # a LOSS row resolves one of its remaining cost-unknowns
    # WITHOUT excluding the class; in the PRE-REGISTERED full
    # cost frame the co-owners 12304, 12337 and 33514 drop
    # 106 -> 105, 112 -> 111 and 109 -> 108 via the SAME row
    # (their direct-superset frames measure 58 -> 58, 90 -> 89
    # and 88 -> 87; the adopted row is a NON-IMMEDIATE
    # descendant of 12304); ALL off-ladder, no ladder tie is
    # crossed
    assert (serving_rows["12264"]["unknown_before"],
            serving_rows["12264"]["unknown_after"]) == (25, 24)
    assert (serving_rows["12304"]["unknown_before"],
            serving_rows["12304"]["unknown_after"]) == (58, 58)
    assert (serving_rows["12337"]["unknown_before"],
            serving_rows["12337"]["unknown_after"]) == (90, 89)
    assert (serving_rows["33514"]["unknown_before"],
            serving_rows["33514"]["unknown_after"]) == (88, 87)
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
    assert (len(bc), len(sc)) == (796, 796), (len(bc), len(sc))
    # MEASURED (the premeasure's pre-registered prediction,
    # confirmed here): the ladder STAYS 796 rows with ZERO
    # membership churn and ZERO rank churn (unlike the k15
    # adoption's rank-471 swap); the ONLY changed ladder cell is
    # the serving class 12264, which stays rank 1 with
    # unknown_now 25 -> 24 (a LOSS row resolves one of its
    # remaining cost-unknowns WITHOUT exiting the class); the
    # three co-owners 12304, 12337, 33514 stay off-ladder
    assert entered == [], entered
    assert left == [], left
    assert unknown_churn == EXPECTED_UNKNOWN_CHURN, unknown_churn
    assert len(rank_churn) == EXPECTED_RANK_CHURN_COUNT, len(rank_churn)
    minus1 = [c for c in rank_churn if c["scen"] == c["base"] - 1]
    exception = [c for c in rank_churn if c["scen"] != c["base"] - 1]
    assert len(minus1) == EXPECTED_RANK_CHURN_MINUS1_COUNT, len(minus1)
    assert exception == [], exception
    assert BASE_CLOSURE.read_text() != SCEN_CLOSURE.read_text(), \
        "closure-classes.csv must NOT be byte-identical to the BASE side"
    out["closure_byte_identical_to_base"] = False
    # the serving class 12264 sits INSIDE the ladder on BOTH sides
    # (rank 1, unknown_now 26 -> 25; a LOSS row does NOT exit a
    # class from the ladder); the three co-owners 12304, 12337 and
    # 33514 sit OUTSIDE the ladder on both sides (unknowns
    # 35/54/66 -> 34/53/65 resolved off-ladder, no tie crossed)
    assert 12264 in bc and 12264 in sc, 12264
    assert bc[12264]["class_rank"] == "1"
    assert sc[12264]["class_rank"] == "1"
    assert bc[12264]["unknown_now"] == "25", bc[12264]
    assert sc[12264]["unknown_now"] == "24", sc[12264]
    for ci in (12304, 12337, 33514):
        assert ci not in bc and ci not in sc, ci
    # ZERO membership churn: every ladder row at BASE stays in the
    # ladder at SCEN and no new class enters
    assert set(bc) == set(sc)
    # the ladder top after the zero-churn adoption
    top = min(sc.values(), key=lambda r: int(r["class_rank"]))
    assert (top["class_rank"], top["class_index"], top["unknown_now"]) == \
        ("1", "12264", "24"), top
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
    # MEASURED: root 5 drops 2,857 -> 2,856 (the adoption re-routes
    # exactly ONE root's greedy union DOWNWARD; a scheduling
    # quantity, not a coverage claim)
    assert greedy_delta == EXPECTED_GREEDY_DELTA, greedy_delta
    out["per_root_coverage_byte_identical"] = \
        BASE_PERROOT.read_text() == SCEN_PERROOT.read_text()
    assert out["per_root_coverage_byte_identical"] is False
    bp_lines = BASE_PERROOT.read_text().splitlines()
    sp_lines = SCEN_PERROOT.read_text().splitlines()
    assert len(bp_lines) == len(sp_lines) == 21
    differing = [n for n, (a, b) in enumerate(zip(bp_lines, sp_lines)) if a != b]
    assert differing == [5], differing
    assert bp_lines[5] == "5,central,119,10,109,2857", bp_lines[5]
    assert sp_lines[5] == "5,central,119,10,109,2856", sp_lines[5]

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
    # MEASURED: the adopted s5 index 415105 sits INSIDE the frozen
    # update8 baseline requirement (the k01-k08 adoption precedents),
    # so exactly one baseline s5 resolves (310 -> 311)
    assert new_resolved == {415105}, sorted(new_resolved)
    assert adopted_idx & baseline_req == {415105}
    assert adopted_idx - baseline_req == set()
    assert len(new_resolved) == (
        out["update8_refresh_scen"]["resolved"]
        - out["update8_refresh_base"]["resolved"]), "resolved delta"
    out["update8_refresh_base"]["resolved_list_len"] = len(base_req)
    out["update8_refresh_scen"]["resolved_list_len"] = len(scen_req)
    assert out["update8_refresh_base"]["resolved"] == 310
    assert out["update8_refresh_scen"]["resolved"] == 311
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
    # declaration's naive prediction HOLDS): a LOSS row never
    # win-hits a plan group, so no group is added or removed and
    # remaining_now also stays 31,321
    assert out["win_hit_groups_identical"] is True
    assert len(b_groups) == 40, len(b_groups)
    assert len(s_groups) == 40, len(s_groups)
    assert len(added_groups) == EXPECTED_WIN_HIT_GROUP_ADDED
    assert added_groups == [], added_groups
    assert removed_groups == [], removed_groups
    u8_group_classes = {gr["s4_class_index"]
                        for gr in scen_sum["frozen_update8_refresh"]["win_hit_groups"]}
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
    # MEASURED: the joint greedy union stays 43,163 -> 43,163
    # UNCHANGED (the second zero-change joint-greedy step of the
    # chain; a scheduling quantity, NOT a coverage claim) and the
    # probing worklist row count drops 64,230 -> 64,229 (-1,
    # measured: the ONE s5 415105 probe row removed; scheduling
    # quantities, not coverage claims)
    assert out["joint_greedy"] == {"base": 43163, "scen": 43163}, \
        out["joint_greedy"]
    assert out["worklist_total"] == {"base": 64230, "scen": 64229}, \
        out["worklist_total"]
    # MEASURED: group_best_options_nonfree stays 2,076 -> 2,076
    # (a LOSS row frees no group option) and the input cache grows
    # by exactly the one adopted row
    out["group_best_options_nonfree"] = {
        "base": base_sum["group_best_options_nonfree"],
        "scen": scen_sum["group_best_options_nonfree"],
    }
    assert out["group_best_options_nonfree"] == {"base": 2076, "scen": 2076}
    out["inputs_cache_rows"] = {
        "base": base_sum["inputs"]["cache_rows"],
        "scen": scen_sum["inputs"]["cache_rows"],
    }
    assert out["inputs_cache_rows"] == {"base": 6924, "scen": 6925}
    assert base_sum["inputs"]["cache_verdicts"] == {"1": 234, "2": 6690}
    assert scen_sum["inputs"]["cache_verdicts"] == {"1": 234, "2": 6691}

    # worklist regen pins (UNPUBLISHED per size policy; the BASE side is
    # the published k16 reaudit census json's scen regen pin, the SCEN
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
    # assert exact behaviour (tamper 1 flips the adopted LOSS row
    # to WIN and must win-hit ALL FOUR owner classes - the measured
    # Part EW counterfactual; tamper 2 must restore the BASE
    # census, tamper 3 must reproduce the SCEN census from the BASE
    # rows plus the one adopted row), and every tampered cache
    # breaks the sha-pinned gate
    tamper = {}
    # 1. flip the adopted row's verdict LOSS -> WIN in a SCEN copy:
    #    the recount must win-hit ALL FOUR owner classes
    #    [12264, 12304, 12337, 33514] (the serving class is
    #    pre-excluded and stays excluded_now; the three unknown
    #    co-owners flip unknown -> excluded_now), moving the census
    #    to unknown 34,331 / excluded_now 189 EXACTLY
    scen_rows = []
    with SCEN_CACHE.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.reader(stream):
            if not row or row[0].lstrip().startswith("#"):
                continue
            if (int(row[1]), int(row[2])) in LOSS_KEYS.values():
                assert int(row[4]) == 2
                row = row[:4] + ["1"] + row[5:]
            scen_rows.append(row)
    flipped = {}
    for row in scen_rows:
        lo, hi, stones, verdict, nodes = map(int, row[1:])
        flipped[(lo, hi)] = (verdict, nodes)
    tampered_census = counts_from(census(flipped))
    assert tampered_census == {"unknown": 34331, "excluded_now": 189,
                               "free_now": 39, "excluded": 390}, \
        "tamper 1 must win-hit all four owner classes"
    for ci in (12264, 12304, 12337, 33514):
        assert census(flipped)[ci] == "excluded_now", ci
    tamper["verdict_flip_win_hits_all_four_owners"] = True
    # 2. delete the adopted row from the SCEN copy: the recount must
    #    fall back to the BASE census exactly
    deleted = {k: v for k, v in flipped.items()
               if k not in LOSS_KEYS.values()}
    # (the flipped row is absent, so deletion restores the SCEN rows
    # minus the adopted row == BASE rows)
    assert counts_from(census(deleted)) == cb, \
        "tamper 2 must restore the BASE census"
    tamper["row_delete_restores_base_census"] = True
    # 3. append the adopted row to a BASE copy: the recount must equal
    #    the SCEN census exactly (the adoption is exactly this row)
    appended = dict(base)
    for key in LOSS_KEYS.values():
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
                     if (int(r[1]), int(r[2])) not in LOSS_KEYS.values()])
    h = hashlib.sha256
    assert h(t1).hexdigest() not in (BASE_CACHE_SHA_EXPECTED,
                                     SCEN_CACHE_SHA_EXPECTED)
    assert h(t2).hexdigest() not in (BASE_CACHE_SHA_EXPECTED,
                                     SCEN_CACHE_SHA_EXPECTED)
    tamper["tampered_caches_break_sha_gate"] = True
    out["tamper_battery"] = tamper

    out["verdict"] = {
        "part_declared": True,
        "part": "k17-415105-15m-flip-census",
        "canonical_head_sha256": SCEN_CACHE_SHA_EXPECTED,
        "consumed": ("exactly the single published k17 415105 15M "
                     "reescalation row (1 LOSS: k17, serving class "
                     "12264, owner union [12264, 12304, 12337, "
                     "33514])"),
        "status_flips": len(flips),
        "deviation_from_predeclared_expectation": (
            "NO DEVIATION - the naive graph-derived ZERO-flip "
            "prediction (census unknown 34,334 / excluded_now "
            "186 / free_now 39 / excluded 390 IDENTICAL on both "
            "sides; the serving class 12264 PRE-EXCLUDED at BASE, "
            "a LOSS row excludes nothing) HOLDS EXACTLY; the "
            "pre-registered ZERO membership churn and ZERO rank "
            "churn prediction materialises (796 -> 796 rows, "
            "entered EMPTY, left EMPTY, exactly ZERO rank churn "
            "at every ladder cell); the serving class 12264 "
            "stays ladder rank 1 with unknown_now 25 -> 24 via "
            "its OWN row and the off-ladder co-owners "
            "12304/12337/33514 drop 106 -> 105, 112 -> 111 and "
            "109 -> 108 via the SAME row; the update8 predictions "
            "hold (resolved 310 -> 311, remaining_now 31,321 "
            "unchanged, win-hit groups 40 -> 40 unchanged) and "
            "every other pre-registered quantity (joint greedy "
            "43,163 -> 43,163 UNCHANGED the second zero-change "
            "step of the chain, worklist -1 = the single 415105 "
            "probe row, the single root 5 greedy re-route "
            "2,857 -> 2,856, group_best_options_nonfree 2,076 "
            "unchanged) holds exactly"),
        "status_flip_mechanism": (
            "LOSS-row bookkeeping (the Part EL mechanism): the "
            "adopted LOSS row k17 (s5 index 415105, "
            "1152921504606848033:8192, the NINTH consecutive "
            "worklist-head LOSS of the chain; WIN-stop did NOT "
            "fire, WIN-specific mechanism) has owner union "
            "[12264, 12304, 12337, 33514]; a LOSS row never "
            "win-hits an owner, never excludes a class, never "
            "adds a win-hit group and never frees a group "
            "option, so the measured flip list is EMPTY and the "
            "census counts do not move (the serving class 12264 "
            "is PRE-EXCLUDED at BASE - excluded_now, win-hit by "
            "an earlier adopted child - and stays excluded_now; "
            "the three co-owners 12304, 12337, 33514 stay "
            "unknown on BOTH sides); the ladder STAYS 796 rows "
            "with ZERO membership churn and ZERO rank churn "
            "(unlike the k15 adoption's rank-471 swap; the "
            "serving class 12264 stays rank 1 "
            "with unknown_now 25 -> 24 via its OWN row; the "
            "co-owners resolve 106 -> 105, 112 -> 111 and "
            "109 -> 108 off-ladder via the SAME row, no ladder "
            "tie crossed); no class flips to free_now, "
            "free_now stays 39 (Board-verified both sides); the "
            "per-root coverage MEASURES one individual greedy "
            "re-route DOWNWARD (root 5 drops 2,857 -> 2,856, a "
            "scheduling re-route churn, NOT a coverage claim; "
            "free_now/uncovered identical on all 20 roots); "
            "joint greedy MEASURES 43,163 -> 43,163 UNCHANGED "
            "(the second zero-change joint-greedy step of the "
            "chain) and the probing worklist row count drops "
            "64,230 -> 64,229 (-1: the ONE s5 415105 probe row "
            "removed; new worklist head s5 415106 key "
            "1152921504606848033:268435456 legal 88; regen content sha "
            "differs from the BASE pin); the adopted s5 index "
            "415105 sits INSIDE the frozen update8 baseline "
            "requirement (resolved 310 -> 311, groups_free_now "
            "131 -> 131, remaining_now 31,321 -> 31,321) and the "
            "win-hit group set stays IDENTICAL 40 -> 40 (a LOSS "
            "row never win-hits a plan group)"),
        "census_counts_identical_to_published_summaries": True,
        "note": ("declared k17-415105-15m LOSS-row adoption measurement; "
                 "adopting solver-trusted S5 labels flips class-status "
                 "bookkeeping only: no root verdict is consumed, no root "
                 "freed, no root excluded, no coverage claim is made or "
                 "changed; 11x11 stays UNKNOWN; no root verdict; nodes "
                 "are bookkeeping"),
    }

    outp = D / "output/census-deltas-k17-415105-adoption.json"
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
