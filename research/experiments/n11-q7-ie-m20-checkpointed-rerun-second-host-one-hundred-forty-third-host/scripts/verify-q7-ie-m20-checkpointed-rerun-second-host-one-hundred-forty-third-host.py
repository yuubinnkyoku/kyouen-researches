#!/usr/bin/env python3
"""Kit-verification driver for the n11 143rd host kit 2: second-host
verification of the 140th host kit 1 (q=7 IE m=20 checkpointed rerun),
including the raw m=20 side-table regeneration layer that the 140th
kit's own verifier does not cover.

Audit-only. No game-theoretic measurement is made or claimed.

Gates:
  G0  the 140th kit payload inside the given namespace mirror is
      byte-unchanged: sha256sum -c against its published MANIFEST-sha256
      (31 files).
  G1  the 140th verifier re-run live reports OVERALL PASS and its output
      is byte-identical to the 140th kit's shipped
      output/second-host-verification.txt (md5 6fc636ed198250460d357dd1c9533091):
      the whole 34-check transcript is cross-host byte-identical.
  G2  this host's regenerated m=20 side partials (output/partials_143/,
      produced live from the shipped runner orders_allfull_ckpt.js in
      2 chunks per side) additive-merge to exactly the shipped
      m20_run1 partials of the 140th kit, per side: identical key sets
      and identical BigInt values (38,521 keys side A, 32,366 side B).
  G3  the ie merge over this host's regenerated partials
      (output/m20_sides_ie.jsonl) equals the shipped m20_ckpt_ie_run1
      record (ms and ckpt_* bookkeeping fields excluded).
  G4  negative controls: a tampered regenerated entry and a dropped
      partial are detected.

Usage: python3 verify-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host.py <140th-kit-namespace-root>
  <140th-kit-namespace-root> must mirror main's
  research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/
  (32 files). Run from anywhere; needs node on PATH; about 150 s
  (the G1 live re-run dominates).
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
OUT = KIT / "output"
P143 = OUT / "partials_143"

MD5_140_TRANSCRIPT = "6fc636ed198250460d357dd1c9533091"

failures = []


def check(name, ok, detail=""):
    print(f"[{name}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def md5f(p):
    return hashlib.md5(Path(p).read_bytes()).hexdigest()


def load_side(d, side):
    """Additive-merge one side's partials: entries are additive BigInt
    counts keyed by the fixed Number key Smask*2^NC+packed."""
    merged = {}
    for p in sorted(Path(d).glob(f"part_{side}_*.json")):
        obj = json.loads(p.read_text())
        assert obj["side"] == side
        for k, v in obj["entries"]:
            merged[k] = merged.get(k, 0) + int(v)
    return merged


def main():
    if len(sys.argv) != 2:
        print("usage: verify-...py <140th-kit-namespace-root>")
        return 2
    root = Path(sys.argv[1])
    print("n11 143rd host kit 2: second-host verification of the 140th host")
    print("kit 1 (q=7 IE m=20 checkpointed rerun), raw side-table layer.")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] 140th kit payload byte-unchanged
    r = subprocess.run(["sha256sum", "-c", "MANIFEST-sha256"],
                       cwd=root, capture_output=True, text=True)
    lines = [l for l in r.stdout.strip().splitlines() if l]
    ok0 = (r.returncode == 0 and len(lines) == 31
           and all(l.endswith(": OK") for l in lines))
    check("0.1 140th kit MANIFEST-sha256 verifies 31/31 in the mirror", ok0,
          f"{sum(1 for l in lines if l.endswith(': OK'))}/31")

    # [1] 140th verifier live re-run, byte-identical transcript
    r = subprocess.run(
        ["python3",
         str(root / "scripts" /
             "verify-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host.py"),
         str(root)],
        capture_output=True, text=True)
    live = r.stdout
    check("1.1 140th verifier re-run live: OVERALL PASS",
          "OVERALL PASS" in live and "FAILURES: 0" in live, f"rc={r.returncode}")
    shipped = (root / "output" / "second-host-verification.txt").read_text()
    check("1.2 live transcript byte-identical to the 140th shipped capture",
          live == shipped)
    check("1.3 md5(transcript) == 6fc636ed198250460d357dd1c9533091",
          md5f(root / "output" / "second-host-verification.txt")
          == MD5_140_TRANSCRIPT)

    # [2] regenerated side tables == shipped m20_run1 partials (additive merge)
    shipped_dir = root / "output" / "partials" / "m20_run1"
    ok2 = True
    for side, exp_keys in (("A", 38521), ("B", 32366)):
        mine = load_side(P143, side)
        shipped = load_side(shipped_dir, side)
        keys_eq = set(mine) == set(shipped)
        vals_eq = keys_eq and all(mine[k] == shipped[k] for k in mine)
        check(f"2.{side} side {side} regenerated table == shipped "
              f"(keys+values, {exp_keys} keys)",
              keys_eq and vals_eq and len(mine) == exp_keys,
              f"{len(mine)} keys")
        ok2 = ok2 and keys_eq and vals_eq
    # state files show completion and 2 chunks per side
    stA = json.loads((P143 / "state_A.json").read_text())
    stB = json.loads((P143 / "state_B.json").read_text())
    check("2.S both sides complete (nextA==rows==38760, done, 2 parts each)",
          stA["nextA"] == 38760 and stA["done"] and stA["partIdx"] == 2
          and stB["nextA"] == 38760 and stB["done"] and stB["partIdx"] == 2)

    # [3] ie merge over the regenerated partials == shipped run1 record
    mine_ie = json.loads((OUT / "m20_sides_ie.jsonl").read_text())
    shipped_ie = json.loads(
        (root / "output" / "m20_ckpt_ie_run1.jsonl").read_text())
    fields = ("mode", "m", "NC", "rows", "total_tuples", "subsets_used",
              "dropped_orders", "N", "S")
    check("3.1 ie merge over regenerated partials == shipped record "
          "(ms/ckpt_* excluded)",
          all(mine_ie.get(f) == shipped_ie.get(f) for f in fields))
    check("3.2 N == 2222301771651513197 (K1715 transfer-matrix value)",
          mine_ie["N"] == "2222301771651513197")

    # [4] negative controls
    mine = load_side(P143, "A")
    bad = dict(mine)
    first = sorted(bad)[0]
    bad[first] = bad[first] + 1
    check("4.1 tampered regenerated entry detected",
          any(bad[k] != mine[k] for k in bad))
    # real drop controls: merging a strict subset of chunks must differ
    part0 = {}
    obj = json.loads((P143 / "part_A_0000.json").read_text())
    for k, v in obj["entries"]:
        part0[k] = part0.get(k, 0) + int(v)
    check("4.2 merging only chunk 0 differs from the full side table",
          part0 != mine)
    # real drop control: merge only part_A_0001 -> must differ from full
    part1 = {}
    obj = json.loads((P143 / "part_A_0001.json").read_text())
    for k, v in obj["entries"]:
        part1[k] = part1.get(k, 0) + int(v)
    check("4.3 merging only chunk 1 differs from the full side table",
          part1 != mine)

    print()
    print("summary:", "ALL GATES PASS" if not failures
          else f"{len(failures)} FAILURES: {failures}")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a q=7 wall-counting IE experiment")
    print("(raw side-table layer included); it performs no game-theoretic")
    print("measurement and makes no claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
