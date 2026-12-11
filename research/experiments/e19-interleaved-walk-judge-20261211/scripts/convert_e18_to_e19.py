#!/usr/bin/env python3
"""convert_e18_to_e19.py — adopt an e18 measure checkpoint as an e19-judge checkpoint (route B).

Usage: convert_e18_to_e19.py <e18 ckpt json> <e19 ckpt json>

Semantics: the e18 measure's walk A state is adopted by the e19 driver, which
judges each closed cycle at resume (free via the short-circuit for events=0
cycles) and continues walking the remaining cycles with interleaved judgment.

VALIDITY WINDOW (checked, hard): the e18 ckpt must have cyclesDone == 1,
cycles[0].events == 0, and either a boundary or an in-flight walkA midCycle:
  - boundary (midCycle == null): cycle#2+ restart from pos 0, losing only the
    steps walked since the boundary (adopt right after a cycle lands);
  - walkA in flight (midCycle != null, cycle#2+ partially walked): the emitted
    ckpt carries walkNext {entryKey, hp, hq, pos, events, matched} so the e19
    driver resumes cycle#2 mid-walk from pos (e18 steps are NOT lost);
  - cyclesDone == 1: the cycle->group mapping is reconstructible. At a
    boundary, ALL assigned groups belong to cycle#1. With an in-flight
    midCycle, cycle#1's groups are assigned minus midCycle.matched (the e18
    driver appends mid-cycle matches to assigned as it walks). For k >= 2 the
    flat assigned union would not record which cycle each group matched in;
  - cycles[0].events == 0: the e18 ckpt records the event COUNT per closed
    cycle but discards the {j, sigma} positions at close, so an eventful closed
    cycle cannot be adopted (its judgment needs the positions). Eventful
    cycles closed BY THE e19 DRIVER ITSELF are fine (it judges them at close).

The emitted e19 ckpt carries midCycle = closedPending {entryKey, lam, events: [],
matched[, walkNext]}: at resume the driver judges cycle#1's classes
(short-circuit) and continues with cycle#2 (from pos 0, or from walkNext.pos
when the e18 walk was in flight). counts/assigned/neitherConstr are zero
(nothing judged yet); cycles = [] (the driver appends the census at each
judgment).
"""
import json
import sys

def main():
    if len(sys.argv) != 3:
        sys.exit("usage: convert_e18_to_e19.py <e18 ckpt json> <e19 ckpt json>")
    with open(sys.argv[1]) as f:
        e18 = json.load(f)
    if e18.get("v") != 2 or e18.get("kind") != "e18-measure":
        sys.exit("not an e18-measure v2 checkpoint")
    if e18.get("complete") is True:
        sys.exit("e18 checkpoint already complete (nothing to adopt; use the census directly)")
    if e18.get("capExceeded") is True:
        sys.exit("e18 checkpoint capExceeded (not resumable)")
    if e18.get("cyclesDone") != 1:
        sys.exit(f"adoption window: cyclesDone must be 1 (cycle#1 closed), got {e18.get('cyclesDone')}")
    cyc = e18["cycles"][0]
    if cyc["events"] != 0:
        sys.exit("adoption window: cycle#1 must be events=0 (the e18 ckpt discards event positions at close)")
    assigned = dict(e18["assigned"])
    mc = e18.get("midCycle")
    walk_next = None
    if mc is not None:
        # walkA in flight (cycle#2+): split assigned into cycle#1 vs midCycle.matched.
        if set(m["key"] for m in mc["matched"]) - set(assigned):
            sys.exit("adoption window: midCycle.matched contains keys not in assigned")
        if any(assigned[m["key"]] != m["pi"] for m in mc["matched"]):
            sys.exit("adoption window: midCycle.matched pi disagrees with assigned")
        walk_next = {"entryKey": mc["entryKey"], "hp": mc["hp"], "hq": mc["hq"],
                     "pos": mc["pos"], "events": mc["events"], "matched": mc["matched"]}
        assigned = {k: pi for k, pi in assigned.items() if k not in set(m["key"] for m in mc["matched"])}
    entries = [k for k, pi in assigned.items() if pi == 0]
    if len(entries) != 1:
        sys.exit(f"expected exactly one entry group (pi=0), got {len(entries)}")
    entry_key = entries[0]
    matched = [{"key": k, "pi": pi} for k, pi in assigned.items() if pi != 0]
    if len(matched) + 1 != cyc["groups"]:
        sys.exit(f"cycle#1 group count {len(matched) + 1} != census groups {cyc['groups']}")
    mid = {"phase": "closedPending", "entryKey": entry_key, "lam": cyc["lam"],
           "events": [], "matched": matched}
    if walk_next is not None:
        mid["walkNext"] = walk_next
    e19 = {
        "v": 1, "kind": "e19-judge", "bkey": e18["bkey"],
        "complete": False, "cyclesDone": 0, "assigned": [],
        "counts": {"prinLive": 0, "unreal": 0, "catMain": 0, "catFlip": 0, "catBoth": 0,
                   "catNeither": 0, "constr": 0, "constrSkip": 0, "maxLam": 0, "maxWin": 0,
                   "deadPrin": 0, "nolockPrin": 0, "j2tPrin": 0, "diffAlg": 0, "diffAlgCls": 0},
        "unresJudged": 0, "neitherConstr": [], "cycles": [],
        "midCycle": mid,
    }
    with open(sys.argv[2], "w") as f:
        json.dump(e19, f)
    if walk_next is not None:
        print(f"adopted: bkey={e19['bkey']} entry={entry_key} lam={cyc['lam']} "
              f"matched={len(matched)} + walkNext entry={walk_next['entryKey']} "
              f"pos={walk_next['pos']} matched={len(walk_next['matched'])} "
              f"(cycle#1 events=0 free judgment; cycle#2 walk resumes mid-flight)")
    else:
        print(f"adopted: bkey={e19['bkey']} entry={entry_key} lam={cyc['lam']} "
              f"matched={len(matched)} (cycle#1 events=0, free short-circuit judgment at resume)")

if __name__ == "__main__":
    main()
