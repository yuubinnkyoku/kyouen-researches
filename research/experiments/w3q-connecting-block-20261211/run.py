"""Round 95 driver: the connecting map is a block, and the two open rows now have one.

Rebuilds all sixteen records from the boards, recomputes the snake data of every degree
from the blocks alone, and gates the result on the two independent artifacts of rounds 89
and 93:

    rank_gate    rank(delta_k) equals round 93's ``delta_rank`` on every stored degree.
                 Round 93 built delta from quotient bases of ker and coker; this round
                 reads it off the differential.  Two different constructions.
    coker_gate   2^(coker_dim) divides the 2-part of round 89's exact torsion, because
                 coker(delta_(k+1)) embeds in H_k(C_H).  A lower bound has to be a bound.
    contain_gate E_(k-1) B_k = 0 on the mod-2 complex, so delta really lands in H_(k-1)(D).
    block_gate   the (dead -> live) block is zero, so D is a subcomplex at all.

Then it prints the two ``H(3,4)`` Sylow-2 rows, which round 94 recorded as out of budget.
"""

import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(EXP, "w3q-type-obstruction-20261211"))

import obstruct as O  # noqa: E402
import connecting as C  # noqa: E402

OUTPUT = os.path.join(HERE, "output", "connecting.json")
R93 = os.path.join(EXP, "w3q-cone-repair-20261211")


def stored():
    with open(os.path.join(R93, "output", "repair.json")) as handle:
        return json.load(handle)


def roster_for(name):
    group = O.M91.C82.board_group(name)
    elements, n = group["elements"], group["n"]
    order = len(elements)
    roster = [("G", O.M91.C82.generators_for(elements, n), order)]
    for prime in O.M91.PRIMES:
        if order % prime:
            continue
        found = O.M91.T.sylow_subgroup(elements, n, prime)
        roster.append(("Sylow%d" % prime,
                       O.M91.T.generators_for(found["elements"], n), found["order"]))
    return elements, n, roster


def main():
    started = time.time()
    source = stored()
    gates = {"rank_tests": 0, "rank_ok": 0, "coker_tests": 0, "coker_ok": 0,
             "contain_tests": 0, "contain_ok": 0, "block_tests": 0, "block_ok": 0,
             "kernel_negative": 0, "degrees": 0, "rows": 0}
    failures = []
    boards = {}
    open_rows = {}
    for name in O.M91.BOARDS:
        _elements, _n, roster = roster_for(name)
        levels, point_levels = O.M91.M65.board_complexes(name)
        entry = {"board": name, "sides": {}}
        for side, level_list in (("delta", levels), ("M", point_levels)):
            for label, gens, sub_order in roster:
                published = {row["subgroup"]: row
                             for row in source["boards"][name]["sides"][side]["rows"]}
                stored_row = published.get(label) or {}
                if "degrees" not in stored_row:
                    continue
                clock = time.time()
                record = O.M91.B.blocks(level_list, gens)
                build_seconds = round(time.time() - clock, 2)
                clock = time.time()
                report = C.analyse(record)
                analyse_seconds = round(time.time() - clock, 2)
                degrees_stored = {item["degree"]: item
                                  for item in stored_row["degrees"]}
                checks = []
                for row in report["degrees"]:
                    k = row["degree"]
                    have = degrees_stored.get(k) or {}
                    gates["degrees"] += 1
                    if have.get("delta_rank") is not None:
                        gates["rank_tests"] += 1
                        good = have["delta_rank"] == row["rank_delta"]
                        gates["rank_ok"] += int(good)
                        if not good:
                            failures.append(("rank", name, side, label, k,
                                             row["rank_delta"], have["delta_rank"]))
                    if have.get("actual_torsion") is not None:
                        gates["coker_tests"] += 1
                        want = C.two_part(have["actual_torsion"])
                        good = want >= row["coker_dim"]
                        gates["coker_ok"] += int(good)
                        if not good:
                            failures.append(("coker", name, side, label, k,
                                             row["coker_dim"], want))
                    checks.append({
                        "degree": k,
                        "beta": row["beta"],
                        "even_torsion": row["even_torsion"],
                        "dead_f2": row["dead_f2"],
                        "rank_delta": row["rank_delta"],
                        "delta_target": row["delta_target"],
                        "kernel_min": row["kernel_min"],
                        "free_hit": row["free_hit"],
                        "coker_dim": row["coker_dim"],
                        "stored_rank": have.get("delta_rank"),
                        "stored_torsion": have.get("actual_torsion"),
                    })
                gates["contain_tests"] += 1
                gates["contain_ok"] += int(report["containment_violations"] == 0)
                gates["block_tests"] += 1
                gates["block_ok"] += int(report["dead_to_live"] == 0)
                entry["sides"].setdefault(side, []).append({
                    "subgroup": label,
                    "order": sub_order,
                    "live_counts": report["live_counts"],
                    "dead_counts": report["dead_counts"],
                    "containment_violations": report["containment_violations"],
                    "dead_to_live": report["dead_to_live"],
                    "cone_square": report["cone_square"],
                    "build_seconds": build_seconds,
                    "analyse_seconds": analyse_seconds,
                    "degrees": checks,
                })
                gates["rows"] += 1
                if label != "G":
                    open_rows["%s/%s/%s" % (name, side, label)] = {
                        "live_counts": report["live_counts"],
                        "dead_counts": report["dead_counts"],
                        "degrees": checks,
                        "containment_violations": report["containment_violations"],
                        "cone_square": report["cone_square"],
                    }
        boards[name] = entry
    elapsed = round(time.time() - started, 1)
    payload = {"round": 95, "elapsed_seconds": elapsed, "gates": gates,
               "failures": failures, "boards": boards}
    body = json.dumps(payload, sort_keys=True).encode()
    payload["digest"] = hashlib.sha256(body).hexdigest()
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)
    print(json.dumps({"gates": gates, "failures": failures[:5],
                      "digest": payload["digest"], "elapsed": elapsed}, indent=1))
    print("--- H(3,4) Sylow2 ---")
    for key in ("H(3,4)/delta/Sylow2", "H(3,4)/M/Sylow2"):
        entry = open_rows[key]
        print(key, "cone_square", entry["cone_square"], "viol",
              entry["containment_violations"])
        for row in entry["degrees"]:
            print("   deg %d beta %d t %d deadF2 %d rankD %d rankD+1 %d coker %d low %d"
                  % (row["degree"], row["beta"], row["even_torsion"], row["dead_f2"],
                     row["rank_delta"], row["delta_target"], row["coker_dim"],
                     row["kernel_min"] + row["coker_dim"]))


if __name__ == "__main__":
    main()
