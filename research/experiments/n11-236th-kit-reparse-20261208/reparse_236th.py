#!/usr/bin/env python3
"""Second-host independent re-parse of the 236th host kit
(n11 third-60M battery r1016, class 25835).

Read-only verification from raw evidence only. Does NOT use the
kit's own verify-third60m-236th.py or the battery driver's
assembler; every claim is re-derived from
  (a) the kit files, byte-exact against the kit's published
      MANIFEST-sha256 (11/11 pins), and
  (b) the 156th class-25835 lane raw transcripts on the persistent
      knowledge mount (worklist sha256 re-pinned against the fleet
      worklist pin).

Checks:
  V1  every MANIFEST-sha256 pin matches the assembled kit file
  V2  kit scripts/third_impl.js == the standard fleet third pin
  V3  A/B third transcripts node-identical on all fields except
      wallS (field 9, bookkeeping)
  V4  third verdict derivation: result=1, nodes=30,333,867,
      status clean, within the 60M budget
  V5  gate side from lane raw: 30M 4/4 node-exact WIN(1)
      @25,074,499; 15M 4/4 INDET (cap) -> escalation; r1016.done;
      r1016.third.done indef record; lane third A @30M runlimit:cap
  V6  key/legal/class cross-check vs the pinned probe worklist
      (row 1016: lo=1152921504607928320 hi=33556480 legal=96
      class=25835), worklist file sha256 == fleet pin
  V7  two-implementation agreement summary (gate vs third)

Exit code 0 iff all checks pass. 11x11 empty board remains
UNKNOWN; verdicts are NOT consumed; the row stays adoption-pending
scratch.
"""
import hashlib
import sys
from pathlib import Path

KIT = Path("/home/user/scratch236/kit")
LANE = Path("/home/user/knowledge/kyouen-research/_n11-156th-class25835-lane")
THIRD_PIN = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
WORKLIST_PIN = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"

failures = []


def check(name, cond, detail=""):
    status = "PASS" if cond else "FAIL"
    print(f"{name}: {status} {detail}")
    if not cond:
        failures.append(name)


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    # V1: MANIFEST pins
    n_ok = 0
    n_bad = 0
    for line in (KIT / "MANIFEST-sha256").read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        sha, _, path = line.partition("  ")
        f = KIT / path
        if not f.exists():
            n_bad += 1
            print(f"  MISSING {path}")
            continue
        if sha256(f) == sha:
            n_ok += 1
        else:
            n_bad += 1
            print(f"  MISMATCH {path}")
    check("V1-manifest-pins", n_bad == 0 and n_ok == 11, f"{n_ok} ok, {n_bad} bad")

    # V2: third pin
    check("V2-third-pin", sha256(KIT / "scripts/third_impl.js") == THIRD_PIN)

    # V3/V4: A/B parse
    a = (KIT / "output/r1016.third.A.60000000").read_text().strip().split("\n")[-1].split(",")
    b = (KIT / "output/r1016.third.B.60000000").read_text().strip().split("\n")[-1].split(",")
    diffs = [i for i in range(len(a)) if i != 8 and (i >= len(b) or a[i] != b[i])]
    check("V3-ab-node-identical", not diffs and len(a) == len(b) == 15,
          f"fields={len(a)} wall A={a[8]} B={b[8]}")
    # fields: 0 impl,1 row,2 stones,3 legal,4 legal2,5 result,6 nodes,7 nodes2,
    #         8 wall_s,9 lo,10 hi,11 status,12-14 stats
    check("V4-third-verdict",
          a[0] == "third" and a[1] == "1016" and a[2] == "5"
          and a[5] == "1" and a[6] == "30333867" and a[11] == "clean"
          and int(a[6]) < 60_000_000,
          f"result={a[5]} nodes={a[6]} status={a[11]} (within 60M budget)")

    # V5: gate side from lane raw
    gate = []
    for i in (1, 2, 3, 4):
        p = LANE / f"output/r1016.30000000.pp{i}.out"
        rows = [l.split(",") for l in p.read_text().splitlines() if l.startswith("replay,")]
        gate.append(rows[-1])
    # replay row (0-indexed): 0 replay,1 order,2 stones,3 legal,4 is_or,
    # 5 budget,6 result,7 nodes,8 wall_s,9 key_lo,10 key_hi.
    # node-exact = legal,is_or,budget,result,nodes identical across passes.
    g_ok = all(g[6] == "1" and g[7] == "25074499" and g[5] == "30000000" for g in gate)
    orders = [g[1] for g in gate]
    exact_fields = [tuple(g[i] for i in (3, 4, 5, 6, 7)) for g in gate]
    check("V5-gate-4of4-node-exact", g_ok and len(set(exact_fields)) == 1,
          f"result=1 @25,074,499 @30M orders={orders}")

    # 15M escalation record
    gate15 = []
    for i in (1, 2, 3, 4):
        p = LANE / f"output/r1016.15000000.pp{i}.out"
        rows = [l.split(",") for l in p.read_text().splitlines() if l.startswith("replay,")]
        gate15.append(rows[-1])
    g15_ok = all(g[6] == "0" and g[7] == "15000000" and g[5] == "15000000" for g in gate15)
    check("V5b-15m-indef-escalation", g15_ok,
          "15M 4/4 INDET at cap -> 30M escalation (lane protocol)")

    done = (LANE / "output/r1016.done").read_text().split()
    check("V5c-r1016-done", done == ["1", "25074499", "30000000"], " ".join(done))
    tdone = (LANE / "output/r1016.third.done").read_text().split()
    check("V5d-third-indef-record", tdone == ["0", "30000001", "30000000", "indef"],
          " ".join(tdone))
    # lane third A @30M runlimit record
    ta = (LANE / "output/r1016.third.A.30000000").read_text().strip().split("\n")[-1].split(",")
    check("V5e-lane-third-30m-runlimit",
          ta[5] == "0" and ta[6] == "30000001" and ta[11] == "runlimit:cap",
          f"result={ta[5]} nodes={ta[6]} status={ta[11]} (budget insufficiency, "
          "the documented r989/r1814/r2026 pattern)")

    # V6: key/legal vs pinned worklist
    wl = LANE / "input/probe-worklist.csv"
    check("V6a-worklist-pin", sha256(wl) == WORKLIST_PIN)
    f = None
    for line in wl.read_text().splitlines():
        fields = line.split(",")
        if fields[0] == "1016":
            f = fields
            break
    check("V6b-key-legal",
          f is not None and f[2] == a[9] and f[3] == a[10] and f[4] == "96"
          and a[3] == "96" and f[5] == "25835",
          f"key={f[2]}:{f[3]} legal={f[4]} class={f[5]}")

    # V7: two-impl agreement
    check("V7-two-impl-agree", a[5] == "1" and gate[0][6] == "1",
          "gate WIN(1) @25,074,499 @30M + third WIN(1) @30,333,867 @60M")

    # pin the lane-side raw evidence used above (for the record)
    print()
    print("lane raw evidence sha256 (this snapshot):")
    for rel in ["output/r1016.30000000.pp1.out", "output/r1016.30000000.pp2.out",
                "output/r1016.30000000.pp3.out", "output/r1016.30000000.pp4.out",
                "output/r1016.15000000.pp1.out", "output/r1016.15000000.pp2.out",
                "output/r1016.15000000.pp3.out", "output/r1016.15000000.pp4.out",
                "output/r1016.done", "output/r1016.third.done",
                "output/r1016.third.A.30000000"]:
        print(f"  {sha256(LANE / rel)}  {rel}")

    print()
    if failures:
        print(f"REPARSE_BAD=1 failures={failures}")
        sys.exit(1)
    print("REPARSE_BAD=0 (236th kit second-host re-parse ALL PASS)")
    print("r1016 = WIN(1) two-impl (adoption-pending scratch, verdict NOT consumed)")
    print("Standard 11x11 empty board: UNKNOWN")


if __name__ == "__main__":
    main()
