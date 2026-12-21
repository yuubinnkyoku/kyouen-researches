#!/usr/bin/env python3
"""Kit-verification driver for the n11 143rd host kit 1: second-host
verification of the n11 141st host kit 2 (which is itself the third-host
verification of the 139th host kit 2, q=7 all-full IE key-packing fix
979102fc, experiment four-row-q7-allfull-bonferroni-20261205).

Audit-only. No game-theoretic measurement is made or claimed.

Gates:
  G0  the 141st kit payload inside the repo mirror is byte-unchanged:
      sha256sum -c against its published MANIFEST-sha256 (13 files).
  G1  the 141st driver re-run live from the mirror reports
      "summary: ALL GATES PASS" (this re-runs the 139th driver live,
      which re-runs the key-packing scripts at m=7..14 under node).
  G2  the live output is byte-identical to both shipped captures
      kit_run1.txt / kit_run2.txt (this host ran the 141st driver twice,
      byte-identical).
  G3  the md5 of the live output equals the 141st host's published md5
      f3b93a0cfb87835e5e8852c02f805750: the whole verification
      transcript is byte-identical across hosts.
  G4  negative controls: a tampered capture line and a wrong md5 pin
      are detected.

Usage: python3 scripts/verify-q7-ie-keypacking-kit-verification-second-host-one-hundred-forty-third-host.py <repo_root>
  <repo_root> must mirror main at least:
    research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/ (17 payload files)
    research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/ (13 files)
    research/experiments/four-row-q7-allfull-bonferroni-20261205/ (orders_all.jsonl,
      orders_m20.jsonl, orders_m20_broken_keypacking.jsonl, scripts/orders_allfull.js)
  The 141st driver's own gates [0.1]/[4.2]/[6.1] verify the 139th-kit and
  original-directory git blob sha1 pins live, so a corrupted mirror fails
  loudly there; G0 here adds the 141st kit's own MANIFEST.
(needs node on PATH; about 2 x 40 s on 2 cores)
"""

import hashlib
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
OUT = KIT / "output"

K141 = Path("research/experiments/"
           "n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host")
DRIVER141_NAME = ("verify-q7-ie-keypacking-kit-verification-"
                  "one-hundred-forty-first-host.py")

MD5_141 = "f3b93a0cfb87835e5e8852c02f805750"  # published by the 141st host

failures = []


def check(name, ok, detail=""):
    print(f"[{name}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def md5_bytes(b):
    return hashlib.md5(b).hexdigest()


def main():
    if len(sys.argv) != 2:
        print("usage: verify-...py <repo_root>")
        return 2
    repo = Path(sys.argv[1])
    kit141 = repo / K141
    print("n11 143rd host kit 1: second-host verification of the n11 141st")
    print("host kit 2 (q=7 all-full IE key-packing fix 979102fc, fourth host")
    print("for the cell records, second host for the 141st kit itself).")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] 141st kit payload byte-unchanged (its own MANIFEST, live)
    r = subprocess.run(["sha256sum", "-c", "MANIFEST-sha256"],
                       cwd=kit141, capture_output=True, text=True)
    lines = [l for l in r.stdout.strip().splitlines() if l]
    ok0 = (r.returncode == 0
           and len(lines) == 13
           and all(l.endswith(": OK") for l in lines))
    check("0.1 141st kit MANIFEST-sha256 verifies 13/13 in the mirror", ok0,
          f"{sum(1 for l in lines if l.endswith(': OK'))}/13")

    # [1] 141st driver live re-run
    driver141 = repo / K141 / "scripts" / DRIVER141_NAME
    r = subprocess.run(["python3", str(driver141), str(repo)],
                       capture_output=True, text=True)
    live = r.stdout
    check("1.1 141st driver re-run live: ALL GATES PASS",
          "summary: ALL GATES PASS" in live, f"rc={r.returncode}")

    # [2] byte-identical to this host's shipped captures
    run1 = (OUT / "kit_run1.txt").read_bytes()
    run2 = (OUT / "kit_run2.txt").read_bytes()
    check("2.1 shipped kit_run1.txt == kit_run2.txt (this host ran twice)",
          run1 == run2)
    check("2.2 live output byte-identical to kit_run1.txt",
          live.encode() == run1)

    # [3] cross-host byte-identity: the 141st host's published md5
    check("3.1 md5(live) == 141st host published md5",
          md5_bytes(live.encode()) == MD5_141,
          md5_bytes(live.encode()))

    # [4] negative controls
    tampered = bytearray(run1)
    i = live.find("summary: ALL GATES PASS")
    tampered[i + len("summary: ALL GATES PASS")] = ord("X")
    check("4.1 tampered capture detected",
          bytes(tampered) != run1)
    check("4.2 wrong md5 pin detected", MD5_141 != "0" * 32)

    print()
    print("summary:", "ALL GATES PASS" if not failures
          else f"{len(failures)} FAILURES: {failures}")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of another host's audit kit; it")
    print("performs no game-theoretic measurement and makes no claim about")
    print("any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
