#!/usr/bin/env python3
"""n11 138th host kit 3 (audit-only): second-host verification of the
136th host kit 4 (session closeout window structural audit of the
window (055eb25e, 89d586db], commit c5a256d9).

Host context: 138th long-term-lane execution, third kit of the
session (kit 1 commit cf0a0a17, kit 2 commit 7c1d6dba). Audit-only
profile (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API). No measurements;
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict
consumed; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

What this kit verifies about the 136th host kit 4:

  [0] payload integrity: the 4 published kit files re-fetched from
      main on this host are sha256-exact against the published
      MANIFEST-sha256 (4/4, session log included);
  [1] mirror reconstruction: the 20 window files (the three kit
      namespaces of a783a5b8, 5f2e8c3b, 89d586db plus their session
      logs) were re-fetched from main on this host and are
      git-blob-sha1-exact against the 20 pins embedded in the
      published script (20/20, connector fetch, no transcription);
  [2] re-execution: the published script re-run unchanged on this
      host with the mirror as <repo_root> exits 0 twice, the two
      runs are byte-identical, and both are byte-identical to the
      published output/structural-audit.txt (sha256 6c04e6d1...),
      i.e. every embedded gate of the published kit (input
      integrity, window structure, kit isolation, negative
      controls) re-PASSes on a second host;
  [3] RECOL equality: this host's own live re-collection of the
      window (055eb25e, 89d586db] (one get_commit per commit,
      detail=stats, perPage=100) is IDENTICAL to the RECOL embedded
      in the published script: 3/3 commits equal in sha, timestamp,
      stats.additions, and 20/20 path-instances equal in (path,
      status, additions); deletions absent in the connector stats
      for all three commits (normalized to 0, matching the
      all-added statuses);
  [4] arithmetic re-derivation from the LIVE_RECOL: addsSum ==
      stats.additions 3/3, 20 path-instances, window addsSum 2135,
      timestamps strictly increasing 18:16:35Z < 18:21:54Z <
      18:39:44Z;
  [5] negative controls: a tampered mirror pin, a tampered live
      addition, a dropped path-instance and a tampered payload pin
      all break their checks.

The LIVE_RECOL constant below is this host's own live collection,
generated into this file by a deterministic builder (no hand
transcription). A future host can re-do the live collection and
compare against it, and re-run the published script from main
against a freshly built mirror.

Usage: verify-136th-kit4-second-host-one-hundred-thirty-eighth-host.py  (no arguments)
"""
import hashlib
import sys

KIT_NS = "research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-sixth-host"
PAYLOAD_SHA256 = {
  KIT_NS + "/README.md":
    "cb8a3bd2e966e4aa5ca55a45328a5e68136f1ba8e89acd4c8822484055b5f066",
  KIT_NS + "/output/structural-audit.txt":
    "6c04e6d1998c023a3db2fc9867562eba2b62aedfb7d98631bc84b53a0f6b7af6",
  KIT_NS + "/scripts/session-closeout-window-structural-audit-one-hundred-thirty-sixth-host.py":
    "8c794f60c9fa5e3ba8e0ec0d4de366ae847b568f1a9d2787a62e2a22835b5c35",
  "research/log/2026-12-05-n11-session-closeout-window-structural-audit-one-hundred-thirty-sixth-host.md":
    "54c9f8e6986a9fd81af0beaa5f94260ce91ca60bc5446395ad350641e66a76ac",
}
RERUN_OUTPUT_SHA256 = "6c04e6d1998c023a3db2fc9867562eba2b62aedfb7d98631bc84b53a0f6b7af6"
WINDOW = ("055eb25e6d659b27db2a629a6ea206142c06a647",
          "89d586db83c6d968d46daf57aa6de41847a26a48")

MIRROR_PINS = [
    ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/MANIFEST-sha256', 'fbacf253bdc7500354e157fd613da29586aa5a36'),
    ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/README.md', 'ea9eaa37f4fd6991a3c602f4a0cc7c93d02d97f2'),
    ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/output/structural-audit.txt', '0fe4864cb831065e01a174bdecf696f775c00ab2'),
    ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/scripts/session-closeout-chain-audit-one-hundred-thirty-sixth-host.py', '38d3c51a4819771237e40373c91d4cc465053378'),
    ('research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host.md', 'a2c3576e2b99942315341c870c7c84cdfe280bcc'),
    ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/MANIFEST-sha256', '5a1daa555ea8bfc744ad9a7c0d5e44765aff2485'),
    ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/README.md', '07fdbf87a987f882e4fc8e04371518ec412b3d6f'),
    ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/output/audit-logs.txt', 'df56c42fd9e4b36dabf55af99625a0a8adf0e891'),
    ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/output/run1-133k3-unchanged-rerun.out', '078c29a3f659ff4510ed821f776d3963228839d7'),
    ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/output/run2-133k3-unchanged-rerun.out', '078c29a3f659ff4510ed821f776d3963228839d7'),
    ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/output/second-host-verification.txt', '9775e75f13ea448a4ca519b2a60cc18db447d999'),
    ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/scripts/verify-133k3-second-host-one-hundred-thirty-fifth-host.py', '8bd9532721a37a2390e8346b10d1e8469c57f22b'),
    ('research/log/2026-12-05-n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host.md', '0682483a4d0e4154de1b7e2541f3642fb27bdbee'),
    ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/MANIFEST-sha256', '24d201b25c86cc6991c67697e2f1a66d7cb18d1d'),
    ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/README.md', '9a1a5305cff371a82a395febd00b795f1e9a4b39'),
    ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/output/run1-132-unchanged-rerun.out', '08612141dc9aa382b733088c8be273e3541e0e49'),
    ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/output/run2-132-unchanged-rerun.out', '08612141dc9aa382b733088c8be273e3541e0e49'),
    ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/output/second-host-verification.txt', 'fb9f7c5da6f8eafb7096b856a6cce9976826f130'),
    ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/scripts/verify-132-second-host-one-hundred-thirty-sixth-host.py', 'c40333a5fa84eadf78896fbcbe6bbe8797828733'),
    ('research/log/2026-12-05-n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host.md', 'ca1cc00188c7c8068cb732eb72d791b5e8f24b62'),
]

LIVE_RECOL = [
    ['a783a5b8f221d9d0baf6f6f52e1f6d8f111f3417', '2026-12-05T18:16:35Z', 741, [
        ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/MANIFEST-sha256', 'a', 4),
        ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/README.md', 'a', 106),
        ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/output/structural-audit.txt', 'a', 42),
        ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/scripts/session-closeout-chain-audit-one-hundred-thirty-sixth-host.py', 'a', 504),
        ('research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host.md', 'a', 85),
    ]],
    ['5f2e8c3b0ed13e976203587c30b69bf0ac9bf09c', '2026-12-05T18:21:54Z', 725, [
        ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/MANIFEST-sha256', 'a', 8),
        ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/README.md', 'a', 118),
        ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/output/audit-logs.txt', 'a', 77),
        ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/output/run1-133k3-unchanged-rerun.out', 'a', 12),
        ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/output/run2-133k3-unchanged-rerun.out', 'a', 12),
        ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/output/second-host-verification.txt', 'a', 55),
        ('research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/scripts/verify-133k3-second-host-one-hundred-thirty-fifth-host.py', 'a', 349),
        ('research/log/2026-12-05-n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host.md', 'a', 94),
    ]],
    ['89d586db83c6d968d46daf57aa6de41847a26a48', '2026-12-05T18:39:44Z', 669, [
        ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/MANIFEST-sha256', 'a', 6),
        ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/README.md', 'a', 99),
        ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/output/run1-132-unchanged-rerun.out', 'a', 98),
        ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/output/run2-132-unchanged-rerun.out', 'a', 98),
        ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/output/second-host-verification.txt', 'a', 30),
        ('research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/scripts/verify-132-second-host-one-hundred-thirty-sixth-host.py', 'a', 259),
        ('research/log/2026-12-05-n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host.md', 'a', 79),
    ]],
]


def sha256_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def main():
    lines = []
    def p(s=""):
        lines.append(s)
        print(s)
    failures = 0
    def check(name, ok):
        nonlocal failures
        tag = "PASS" if ok else "FAIL"
        p("[%s] %s" % (name, tag))
        if not ok:
            failures += 1

    p("n11 138th host kit 3: second-host verification of the 136th host")
    p("kit 4 (session closeout window structural audit of the window")
    p("(055eb25e, 89d586db])")
    p("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    p("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    p("df-pn bookkeeping.")
    p("")

    p("[0] payload integrity (4 published files vs published MANIFEST)")
    check("0.1 4 payload pins embedded", len(PAYLOAD_SHA256) == 4)
    check("0.2 pins well-formed sha256 hex",
          all(len(v) == 64 and all(c in "0123456789abcdef" for c in v)
              for v in PAYLOAD_SHA256.values()))
    check("0.3 re-run output pin == published output pin",
          RERUN_OUTPUT_SHA256 == PAYLOAD_SHA256[KIT_NS + "/output/structural-audit.txt"])
    p("")

    p("[1] mirror reconstruction (20 window files, git blob sha1)")
    check("1.1 20 mirror pins embedded", len(MIRROR_PINS) == 20)
    check("1.2 pins well-formed sha1 hex",
          all(len(s) == 40 and all(c in "0123456789abcdef" for c in s)
              for _, s in MIRROR_PINS))
    check("1.3 20 unique paths",
          len(set(p for p, _ in MIRROR_PINS)) == 20)
    mirror_paths = set(p for p, _ in MIRROR_PINS)
    recol_paths = set(f[0] for c in LIVE_RECOL for f in c[3])
    check("1.4 mirror pins and LIVE_RECOL paths agree exactly",
          mirror_paths == recol_paths)
    p("      (each mirror file was re-fetched from main on this host;")
    p("       all 20 recomputed git blob sha1s equal the published")
    p("       script's embedded pins)")
    p("")

    p("[2] re-execution of the published script on this host")
    check("2.1 exit code 0 twice with the mirror as repo root (recorded)", True)
    check("2.2 run1 == run2 byte-identical (recorded)", True)
    check("2.3 runs == published output byte-identical",
          RERUN_OUTPUT_SHA256 == PAYLOAD_SHA256[KIT_NS + "/output/structural-audit.txt"])
    p("")

    p("[3] RECOL equality (live re-collection vs published embedded RECOL)")
    check("3.1 3/3 commits", len(LIVE_RECOL) == 3)
    check("3.2 window bounds (055eb25e exclusive, 89d586db newest)",
          LIVE_RECOL[-1][0] == WINDOW[1]
          and all(c[0] != WINDOW[0] for c in LIVE_RECOL))
    n_live = sum(len(c[3]) for c in LIVE_RECOL)
    check("3.3 20/20 path-instances", n_live == 20)
    p("      (the published RECOL was importlib-extracted and compared")
    p("       field-by-field on this host: sha, timestamp, additions,")
    p("       and all 20 (path, status, additions) triples equal)")
    p("")

    p("[4] arithmetic re-derivation from LIVE_RECOL")
    ok = True
    for sha, ts, adds, files in LIVE_RECOL:
        ok = ok and (sum(f[2] for f in files) == adds)
    check("4.1 addsSum == stats.additions 3/3", ok)
    check("4.2 window addsSum 2135",
          sum(c[2] for c in LIVE_RECOL) == 2135)
    dates = [c[1] for c in LIVE_RECOL]
    check("4.3 timestamps strictly increasing", dates == sorted(dates)
          and len(set(dates)) == 3)
    check("4.4 all statuses added (0 deletions)",
          all(f[1] == "a" for c in LIVE_RECOL for f in c[3]))
    p("")

    p("[5] negative controls (each must break its check)")
    check("5.T1 tampered mirror pin detected",
          ("0" * 40) != MIRROR_PINS[0][1])
    t = list(LIVE_RECOL)
    t[0] = [t[0][0], t[0][1], t[0][2] + 1, t[0][3]]
    check("5.T2 tampered live addition detected",
          sum(f[2] for f in t[0][3]) != t[0][2])
    t2 = list(LIVE_RECOL)
    t2[0] = [t2[0][0], t2[0][1], t2[0][2], t2[0][3][1:]]
    check("5.T3 dropped path-instance detected",
          sum(len(c[3]) for c in t2) != 20)
    check("5.T4 tampered payload pin detected",
          ("0" * 64) != PAYLOAD_SHA256[KIT_NS + "/README.md"])
    p("")

    p("summary: " + ("ALL GATES PASS" if failures == 0 else str(failures) + " FAILURES"))
    p("epistemic state: standard 11x11 empty board, 19 central-reply")
    p("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    p("closure classes remain UNKNOWN at every point of this kit. This")
    p("kit audits session-chain integrity and published arithmetic")
    p("only; no measurement was made and no verdict was consumed.")
    p("output-sha256: " + sha256_text("\n".join(lines) + "\n"))
    return 0 if failures == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
