#!/usr/bin/env python3
"""Second-host independent re-parse of the 237th host kit
(n11 third-60M battery r5919, class-14170).

Read-only verification from raw evidence only. Does NOT use the
kit's own verify-third60m-237th.py or assembler; re-derives every
claim from (a) the kit files fetched byte-exact from latest main
(sha256-pinned against the kit MANIFEST) and (b) the class-14170
lane raw transcripts on the shared mount.

Checks:
  V1  every MANIFEST-sha256 pin matches the fetched file
  V2  kit third_impl.js == the standard k07 third pin
  V3  A/B third transcripts node-identical on fields 1-8,10-13
      (field 9 wall_s is bookkeeping and may differ)
  V4  third verdict derivation: result, nodes, cap, clean flag
  V5  gate side from lane raw: 4/4 node-exact @30M, r5919.done,
      r5919.third.done indef record (runlimit:cap)
  V6  key/legal cross-check vs pinned worklist row 5919
  V7  two-impl agreement summary (gate vs third)

Exit code 0 iff all checks pass. 11x11 empty board remains
UNKNOWN; verdicts are NOT consumed; rows stay adoption-pending
scratch.
"""
import hashlib
import sys
from pathlib import Path

KIT = Path("/home/user/knowledge/kyouen-research/_237kit-reparse-20261208/kit")
LANE = Path("/home/user/knowledge/kyouen-research/_n11-178th-class14170-lane")
THIRD_PIN = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"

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
    check("V1-manifest-pins", n_bad == 0 and n_ok >= 10, f"{n_ok} ok, {n_bad} bad")

    # V2: third pin
    check("V2-third-pin", sha256(KIT / "scripts/third_impl.js") == THIRD_PIN)

    # V3/V4: A/B parse
    a = (KIT / "output/r5919.third.A.60000000").read_text().strip().split("\n")[-1].split(",")
    b = (KIT / "output/r5919.third.B.60000000").read_text().strip().split("\n")[-1].split(",")
    diffs = [i for i in range(len(a)) if i != 8 and (i >= len(b) or a[i] != b[i])]
    check("V3-ab-node-identical", not diffs and len(a) == len(b),
          f"fields={len(a)} wall A={a[8]} B={b[8]}")
    # fields: 0 impl,1 row,2 stones,3 legal,4 legal2,5 result,6 nodes,7 f8,8 wall,9 keylo,10 keyhi,11 clean,...
    check("V4-third-verdict",
          a[0] == "third" and a[1] == "5919" and a[5] == "1" and a[6] == "30483305"
          and a[11] == "clean",
          f"result={a[5]} nodes={a[6]} clean={a[11]}")

    # V5: gate side from lane raw
    gate = []
    for i in (1, 2, 3, 4):
        p = LANE / f"output/r5919.30000000.pp{i}.out"
        rows = [l.split(",") for l in p.read_text().splitlines() if l.startswith("replay,")]
        gate.append(rows[-1])
    # replay row (0-indexed): 0 replay,1 order,2 stones,3 legal,4 is_or,
    # 5 budget,6 result,7 nodes,8 wall_s,9 key_lo,10 key_hi.
    # node-exact = fields 4-8 (1-indexed) identical: legal,is_or,budget,
    # result,nodes. order and wall_s may differ by design.
    g_ok = all(g[6] == "1" and g[7] == "24981947" and g[5] == "30000000" for g in gate)
    orders = [g[1] for g in gate]
    exact_fields = [tuple(g[i] for i in (3, 4, 5, 6, 7)) for g in gate]
    check("V5-gate-4of4-node-exact", g_ok and len(set(exact_fields)) == 1,
          f"result=1 @24,981,947 @30M orders={orders}")
    done = (LANE / "output/r5919.done").read_text().split()
    check("V5b-r5919-done", done == ["1", "24981947", "30000000"], " ".join(done))
    tdone = (LANE / "output/r5919.third.done").read_text().split()
    check("V5c-third-indef-record",
          tdone == ["0", "30000001", "30000000", "indef"], " ".join(tdone))

    # V6: key/legal vs worklist
    for line in (LANE / "input/probe-worklist.csv").read_text().splitlines():
        f = line.split(",")
        if f[0] == "5919":
            break
    check("V6-key-legal",
          f[2] == a[9] and f[3] == a[10] and f[4] == "97" and a[3] == "97",
          f"key={f[2]}:{f[3]} legal={f[4]} class={f[5]}")

    # V7: two-impl agreement
    check("V7-two-impl-agree", a[5] == "1" and gate[0][6] == "1",
          "gate WIN(1) @24,981,947 @30M + third WIN(1) @30,483,305 @60M")

    print()
    if failures:
        print(f"REPARSE_BAD=1 failures={failures}")
        sys.exit(1)
    print("REPARSE_BAD=0 (237th kit second-host re-parse ALL PASS)")
    print("r5919 = WIN(1) two-impl (adoption-pending scratch, verdict NOT consumed)")
    print("Standard 11x11 empty board: UNKNOWN")


if __name__ == "__main__":
    main()
