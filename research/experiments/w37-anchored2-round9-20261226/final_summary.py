#!/usr/bin/env python3
"""Final aggregate of the anchored a24 2-cover manifold exploration."""
from __future__ import annotations
import glob
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402


def main():
    geo = common.Geo()
    out = HERE / "out"
    batches = []
    all_recs = []
    for path in sorted(out.glob("random_trials*.jsonl")):
        recs = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
        ok = [r for r in recs if r.get("status") in ("OPTIMAL", "FEASIBLE")]
        masks = set()
        for r in ok:
            masks.add(r["maskD"])
            masks.add(r["maskTwin"])
        b = dict(file=path.name, n=len(recs), statuses=dict(Counter(r["status"] for r in recs)),
                 feasible=len(ok), unique_covers=len(masks),
                 labels_D=dict(Counter(r["labelD"] for r in ok)),
                 labels_twin=dict(Counter(r["labelTwin"] for r in ok)),
                 trial_min=min(r["trial"] for r in recs), trial_max=max(r["trial"] for r in recs))
        batches.append(b)
        all_recs.extend(ok)
    # enum pilot
    enum = json.loads((out / "enum_R_25s.json").read_text())
    enum_recs = enum["records"]
    for r in enum_recs:
        all_recs.append(dict(r, trial="enum_R_25s", target="R", status=enum["status"], sign="enum",
                             time_limit=enum["time_limit"]))
    ours = set()
    prof = {}
    for r in all_recs:
        for key in ("maskD", "maskTwin"):
            h = r[key]
            if h not in ours:
                ours.add(h)
                m = int(h, 16)
                S = [li for li in range(400) if (m >> li) & 1]
                prof[h] = geo.profile(S)
    # verify every unique cover independently
    bad = []
    for h in ours:
        S = [li for li in range(400) if (int(h, 16) >> li) & 1]
        if not geo.verify(S)["ok"]:
            bad.append(h)
    by_label = Counter(prof[h]["profile_label"] for h in ours)
    Rset = {h for h in ours if geo.anchor_ok([li for li in range(400) if (int(h, 16) >> li) & 1], "R")}
    Aset = {h for h in ours if geo.anchor_ok([li for li in range(400) if (int(h, 16) >> li) & 1], "A")}
    assert not (Rset & Aset) and len(Rset | Aset) == len(ours)
    # twin map over ours
    twin_of = {}
    for r in all_recs:
        twin_of[r["maskD"]] = r["maskTwin"]
        twin_of[r["maskTwin"]] = r["maskD"]
    closed = all(twin_of.get(h) in ours for h in ours)
    twin_profile_same = all(prof[h]["profile_label"] == prof[twin_of[h]]["profile_label"] for h in ours) if closed else None
    pairs = len(ours) // 2 if closed else None
    # overlap histogram for ours
    ovs = {}
    for h in ours:
        S = [li for li in range(400) if (int(h, 16) >> li) & 1]
        ovs[h] = geo.overlap_y0(S)
    label_ov = {}
    for lbl in ("H_A", "Y0_type", "H_B", "NEW_profile"):
        xs = [ovs[h] for h in ours if prof[h]["profile_label"] == lbl]
        if xs:
            label_ov[lbl] = dict(n=len(xs), ov_hist={str(k): v for k, v in sorted(Counter(xs).items())},
                                 min=min(xs), max=max(xs))
    adj_all_zero = all(prof[h]["adjacent_common_neighbor_hist"] == {"0": 400} for h in ours)
    nonadj_sum_ok = all(sum(prof[h]["compact"].values()) == 4550 for h in ours)
    # direct known1428 membership
    P = json.loads((out / "pseudo1428_masks.json").read_text())
    K = set(P["mask_hex"])
    # orbit scan final
    meta = json.loads((out / "orbit_candidates_meta.json").read_text())
    rows = [tuple(map(int, l.split())) for l in (out / "orbit_scan_hits_final.txt").read_text().splitlines() if l.strip()]
    assert len(rows) == meta["n"]
    kprof = []
    for h in P["mask_hex"]:
        S = [li for li in range(400) if (int(h, 16) >> li) & 1]
        kprof.append(geo.profile(S)["profile_label"])
    hits = {c: (it, k) for c, it, k in rows}
    orbit = dict(candidates=meta["n"], hits=sum(1 for it, k in hits.values() if it >= 0),
                 misses=[c for c, (it, k) in hits.items() if it < 0], max_iter=1500000,
                 candidate_profile_to_hit_known_profile={},
                 hit_iterations_by_profile={}, distinct_known_indices=len({k for it, k in hits.values() if it >= 0}))
    mat = Counter()
    iter_by = defaultdict(list)
    for m in meta["candidates"]:
        it, k = hits[m["idx"]]
        if it >= 0:
            mat[(m["label"], kprof[k])] += 1
            iter_by[m["label"]].append(it)
    orbit["candidate_profile_to_hit_known_profile"] = {f"{a}->{b}": v for (a, b), v in sorted(mat.items())}
    for lbl, xs in iter_by.items():
        orbit["hit_iterations_by_profile"][lbl] = dict(n=len(xs), min=min(xs), median=statistics.median(xs), max=max(xs))
    orbit["candidate_labels"] = dict(Counter(m["label"] for m in meta["candidates"]))
    coupled = json.loads((out / "coupled_check.json").read_text())
    summary = dict(
        our_trials=dict(
            random_trial_records=sum(b["n"] for b in batches),
            statuses=dict(sum((Counter(b["statuses"]) for b in batches), Counter())),
            feasible_trial_records=len(all_recs) - len(enum_recs),
            enum_R_25s=dict(status=enum["status"], wall=enum["wall"], n_solutions=enum["n_solutions"]),
            batches=batches,
        ),
        our_unique_anchored_covers=dict(total=len(ours), bad_verification=bad,
            anchored_R=len(Rset), anchored_A=len(Aset),
            profiles=dict(by_label),
            twin_closed=closed, twin_profile_preserved=twin_profile_same, twin_pairs=pairs,
            adjacent_common_neighbor_hist_all_zero_400=adj_all_zero,
            nonadjacent_pair_counts_all_4550=nonadj_sum_ok,
            overlapY0_by_profile=label_ov),
        combined_with_root_witnesses=dict(n_R=sum(1 for m in meta["candidates"] if m["anchored_R"]),
            n_A=sum(1 for m in meta["candidates"] if m["anchored_A"]),
            total=meta["n"], profiles=dict(Counter(m["label"] for m in meta["candidates"])), orbit=orbit),
        direct_membership_ours_in_known1428=len(ours & K),
        known1428_profile_counts=P["profile_label_counts"],
        coupled_opposite_anchored=coupled["coupled"],
        forced_neutral_lines=coupled["forced_neutral_lines"],
    )
    (out / "final_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
