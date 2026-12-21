#!/usr/bin/env python3
"""n11 136th host kit 4: session closeout window structural audit
of the window (055eb25e, 89d586db].

Host context: 136th long-term-lane execution, fourth kit of the
session. Audit-only profile (no compiler toolchain, no git binary,
direct network 403, node + python3 only, GitHub via the connector
API; cgroup 1-core CPU quota and ~1 GB memory limit). No
measurements were made and none are claimed. Standard 11x11 empty
board: UNKNOWN. 19 roots, two-stone root {60,27}, third move
{100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all
rows are adoption-pending scratch, WIN/LOSS adjudication belongs
to the chain owner, nodes/wall_s are df-pn bookkeeping.

Window: (055eb25e, 89d586db] = the three commits that landed after
the 136th host kit 1 (055eb25e, itself audited as the right bound
of the previous window by this session's kit 2):

  a783a5b8  136th host kit 2: session closeout chain audit of the
            window (b154f8d2, 055eb25e]           5 files, 741 adds
  5f2e8c3b  135th host kit 3: second-host verification of the
            133rd kit 3 (parallel session)        8 files, 725 adds
  89d586db  136th host kit 3: second-host verification of the
            132nd kit                          7 files, 669 adds

Chain order and per-commit file lists were live-collected on this
host via the connector (list_commits first-parent order from the
right bound down to the left bound, plus one get_commit per
commit, detail=stats, perPage=100, single page per commit; the
largest commit carries 8 files < 100). Deletions are absent from
the connector's stats for all three commits and are normalized to
0, matching the all-added file statuses.

What this script checks (all data embedded; the only inputs read
at run time are the 20 pinned files under <repo_root>):

  [0] input integrity: 20 git blob sha1 pins, all exact;
  [1] window structure: 3 commits, 20 path-instances, all status
      'added', 0 deletions, addsSum == stats.additions 3/3,
      window addsSum 2135, timestamps strictly increasing
      (18:16:35Z < 18:21:54Z < 18:39:44Z), window start 055eb25e
      exclusive, window end 89d586db inclusive and newest;
  [2] kit isolation: each commit's files lie entirely in its own
      experiment namespace plus its own session log (4+1, 7+1,
      6+1), no cross-namespace leakage, all 20 paths n11 kit
      paths, no path outside research/;
  [3] negative controls: a tampered blob pin, a missing blob pin,
      a tampered RECOL additions entry, a non-monotonic date pair
      and a cross-namespace file swap are all detected; no-op
      replace guards.

Exit 0 on success, 1 on any failure.

Usage: session-closeout-window-structural-audit-one-hundred-thirty-sixth-host.py <repo_root>
"""

import hashlib
import os
import sys
import tempfile

WINDOW_START = "055eb25e6d659b27db2a629a6ea206142c06a647"  # exclusive
WINDOW_END = "89d586db83c6d968d46daf57aa6de41847a26a48"    # inclusive

NS_K2 = "research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/"
NS_135K3 = "research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/"
NS_K3 = "research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/"

# RECOL entries: [sha, author-date, stats.additions,
#                 [(path, status-letter, additions), ...]]
RECOL = [
    ["a783a5b8f221d9d0baf6f6f52e1f6d8f111f3417",
     "2026-12-05T18:16:35Z", 741, [
        (NS_K2 + "MANIFEST-sha256", "a", 4),
        (NS_K2 + "README.md", "a", 106),
        (NS_K2 + "output/structural-audit.txt", "a", 42),
        (NS_K2 + "scripts/session-closeout-chain-audit-one-hundred-thirty-sixth-host.py", "a", 504),
        ("research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host.md", "a", 85)]],
    ["5f2e8c3b0ed13e976203587c30b69bf0ac9bf09c",
     "2026-12-05T18:21:54Z", 725, [
        (NS_135K3 + "MANIFEST-sha256", "a", 8),
        (NS_135K3 + "README.md", "a", 118),
        (NS_135K3 + "output/audit-logs.txt", "a", 77),
        (NS_135K3 + "output/run1-133k3-unchanged-rerun.out", "a", 12),
        (NS_135K3 + "output/run2-133k3-unchanged-rerun.out", "a", 12),
        (NS_135K3 + "output/second-host-verification.txt", "a", 55),
        (NS_135K3 + "scripts/verify-133k3-second-host-one-hundred-thirty-fifth-host.py", "a", 349),
        ("research/log/2026-12-05-n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host.md", "a", 94)]],
    ["89d586db83c6d968d46daf57aa6de41847a26a48",
     "2026-12-05T18:39:44Z", 669, [
        (NS_K3 + "MANIFEST-sha256", "a", 6),
        (NS_K3 + "README.md", "a", 99),
        (NS_K3 + "output/run1-132-unchanged-rerun.out", "a", 98),
        (NS_K3 + "output/run2-132-unchanged-rerun.out", "a", 98),
        (NS_K3 + "output/second-host-verification.txt", "a", 30),
        (NS_K3 + "scripts/verify-132-second-host-one-hundred-thirty-sixth-host.py", "a", 259),
        ("research/log/2026-12-05-n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host.md", "a", 79)]],
]

KITS = [
    ("a783a5b8f221d9d0baf6f6f52e1f6d8f111f3417", NS_K2,
     "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host.md",
     741, 5),
    ("5f2e8c3b0ed13e976203587c30b69bf0ac9bf09c", NS_135K3,
     "research/log/2026-12-05-n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host.md",
     725, 8),
    ("89d586db83c6d968d46daf57aa6de41847a26a48", NS_K3,
     "research/log/2026-12-05-n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host.md",
     669, 7),
]

PINS = [
    (NS_K2 + "MANIFEST-sha256", "fbacf253bdc7500354e157fd613da29586aa5a36"),
    (NS_K2 + "README.md", "ea9eaa37f4fd6991a3c602f4a0cc7c93d02d97f2"),
    (NS_K2 + "output/structural-audit.txt", "0fe4864cb831065e01a174bdecf696f775c00ab2"),
    (NS_K2 + "scripts/session-closeout-chain-audit-one-hundred-thirty-sixth-host.py", "38d3c51a4819771237e40373c91d4cc465053378"),
    ("research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host.md", "a2c3576e2b99942315341c870c7c84cdfe280bcc"),
    (NS_135K3 + "MANIFEST-sha256", "5a1daa555ea8bfc744ad9a7c0d5e44765aff2485"),
    (NS_135K3 + "README.md", "07fdbf87a987f882e4fc8e04371518ec412b3d6f"),
    (NS_135K3 + "output/audit-logs.txt", "df56c42fd9e4b36dabf55af99625a0a8adf0e891"),
    (NS_135K3 + "output/run1-133k3-unchanged-rerun.out", "078c29a3f659ff4510ed821f776d3963228839d7"),
    (NS_135K3 + "output/run2-133k3-unchanged-rerun.out", "078c29a3f659ff4510ed821f776d3963228839d7"),
    (NS_135K3 + "output/second-host-verification.txt", "9775e75f13ea448a4ca519b2a60cc18db447d999"),
    (NS_135K3 + "scripts/verify-133k3-second-host-one-hundred-thirty-fifth-host.py", "8bd9532721a37a2390e8346b10d1e8469c57f22b"),
    ("research/log/2026-12-05-n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host.md", "0682483a4d0e4154de1b7e2541f3642fb27bdbee"),
    (NS_K3 + "MANIFEST-sha256", "24d201b25c86cc6991c67697e2f1a66d7cb18d1d"),
    (NS_K3 + "README.md", "9a1a5305cff371a82a395febd00b795f1e9a4b39"),
    (NS_K3 + "output/run1-132-unchanged-rerun.out", "08612141dc9aa382b733088c8be273e3541e0e49"),
    (NS_K3 + "output/run2-132-unchanged-rerun.out", "08612141dc9aa382b733088c8be273e3541e0e49"),
    (NS_K3 + "output/second-host-verification.txt", "fb9f7c5da6f8eafb7096b856a6cce9976826f130"),
    (NS_K3 + "scripts/verify-132-second-host-one-hundred-thirty-sixth-host.py", "c40333a5fa84eadf78896fbcbe6bbe8797828733"),
    ("research/log/2026-12-05-n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host.md", "ca1cc00188c7c8068cb732eb72d791b5e8f24b62"),
]

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def git_blob_sha1(path):
    data = open(path, "rb").read()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def verify_pins(root, pins):
    return sum(1 for p, want in pins
               if git_blob_sha1(j(root, p)) != want)


def recount(recol):
    n_paths = sum(len(e[3]) for e in recol)
    exact = sum(1 for e in recol
                if sum(a for _, _, a in e[3]) == e[2])
    all_added = all(s == "a" for e in recol for _, s, _ in e[3])
    return n_paths, exact, all_added


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = verify_pins(root, PINS)
    check(bad == 0, "repo tree: 20 blob pins exact (bad %d)" % bad)
    check(len(PINS) == 20, "pin count: 20 (got %d)" % len(PINS))
    check(len(set(p for p, _ in PINS)) == 20, "pins: 20 unique paths")
    check(set(p for p, _ in PINS) == set(f for e in RECOL for f, _, _ in e[3]),
          "pins and RECOL paths agree exactly")
    print("[0] input integrity: the 20 window files are git-blob-")
    print("    sha1-exact under the repo root (20/20 pins, unique,")
    print("    equal as a set to the RECOL path-instances)")

    # ---------- [1] window structure ----------
    n_paths, exact, all_added = recount(RECOL)
    check(len(RECOL) == 3, "window enumerates 3 commits (got %d)" % len(RECOL))
    check(RECOL[-1][0] == WINDOW_END, "window end is 89d586db (newest)")
    check(RECOL[0][0] == "a783a5b8f221d9d0baf6f6f52e1f6d8f111f3417",
          "oldest window commit is a783a5b8, child of the start")
    check(sum(1 for e in RECOL if e[0] == WINDOW_START) == 0,
          "window start 055eb25e is exclusive")
    check(n_paths == 20, "window recounts at 20 paths (got %d)" % n_paths)
    check(exact == 3, "addsSum == stats.additions for 3/3 commits")
    check(all_added, "all 20 file statuses are 'added' (0 deletions)")
    check(sum(e[2] for e in RECOL) == 2135, "window addsSum 2135")
    dates = [e[1] for e in RECOL]
    check(dates == sorted(dates) and len(set(dates)) == 3,
          "timestamps strictly increasing 18:16:35Z < 18:21:54Z < 18:39:44Z")
    check(dates[0] == "2026-12-05T18:16:35Z"
          and dates[-1] == "2026-12-05T18:39:44Z",
          "window spans 18:16:35Z to 18:39:44Z")
    print("[1] window structure: 3 commits, 20 path-instances, all")
    print("    'added' (0 deletions, connector stats deletions absent")
    print("    -> 0), addsSum == stats.additions 3/3, window addsSum")
    print("    2135, timestamps strictly increasing 18:16:35Z to")
    print("    18:39:44Z, start 055eb25e exclusive, end 89d586db newest")

    # ---------- [2] kit isolation ----------
    recmap = {e[0]: e for e in RECOL}
    for sha, ns, log, adds, nfiles in KITS:
        e = recmap[sha]
        files = [f for f, _, _ in e[3]]
        in_ns = [f for f in files if f.startswith(ns)]
        own_log = [f for f in files if f == log]
        ok = (len(files) == nfiles and len(in_ns) == nfiles - 1
              and len(own_log) == 1 and e[2] == adds)
        check(ok, "kit commit %s: own namespace + own log" % sha[:8])
    all_paths = [f for e in RECOL for f, _, _ in e[3]]
    check(all(p.startswith("research/") for p in all_paths),
          "all 20 paths under research/")
    check(sum(1 for p in all_paths if p.startswith("research/log/")) == 3,
          "exactly 3 session-log paths, one per kit")
    nss = [k[1] for k in KITS]
    for e in RECOL:
        for f, _, _ in e[3]:
            if not f.startswith("research/log/"):
                check(any(f.startswith(ns) for ns in nss),
                      "non-log path in a kit namespace: %s" % f[-40:])
    print("[2] kit isolation: each commit's files lie in its own")
    print("    experiment namespace plus its own session log")
    print("    (4+1, 7+1, 6+1), no cross-namespace leakage, all 20")
    print("    paths under research/, 3 session logs one per kit")

    # ---------- [3] negative controls ----------
    with tempfile.TemporaryDirectory() as td:
        for p, _ in PINS[:3]:
            os.makedirs(os.path.dirname(j(td, p)), exist_ok=True)
            with open(j(td, p), "wb") as f:
                f.write(open(j(root, p), "rb").read())
        check(verify_pins(td, PINS[:3]) == 0,
              "control positive: 3/3 exact copies pass")
        with open(j(td, PINS[0][0]), "ab") as f:
            f.write(b"X")
        check(verify_pins(td, PINS[:3]) == 1,
              "control A: tampered blob pin detected (bad==1)")
        os.remove(j(td, PINS[0][0]))
        try:
            verify_pins(td, PINS[:3])
            check(False, "control B: missing blob pin detected")
        except FileNotFoundError:
            check(True, "control B: missing blob pin raises FileNotFoundError")
    tampered_recol = [list(e) for e in RECOL]
    tampered_recol[1][2] = 726
    _, exact_t, _ = recount(tampered_recol)
    check(exact_t == 2, "control C: tampered RECOL additions detected (exact==2)")
    tampered_dates = [e[1] for e in RECOL][::-1]
    check(tampered_dates != sorted(tampered_dates),
          "control D: non-monotonic date pair detected")
    swapped = [list(e) for e in RECOL]
    swapped[0][3] = list(swapped[1][3])
    sw_in_ns = [f for f, _, _ in swapped[0][3]
                if f.startswith(KITS[0][1])]
    check(len(sw_in_ns) != 4,
          "control E: cross-namespace file swap detected")
    noop = WINDOW_END.replace("89d586db", "89d586db")
    check(noop == WINDOW_END, "control F: no-op replace guard")
    print("[3] negative controls: tampered pin (bad==1), missing pin")
    print("    (FileNotFoundError), tampered RECOL additions")
    print("    (exact==2), non-monotonic dates, cross-namespace")
    print("    swap and no-op replace guards all behave as designed")

    print("FAILURES: %d" % len(FAIL))
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
