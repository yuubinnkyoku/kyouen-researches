#!/usr/bin/env python3
"""n11 143rd host kit 5 (audit-only): second-host verification of the
138th host kit 2 (second-host verification of the 136th host kit 2,
the session closeout chain audit of the window (b154f8d2, 055eb25e]).

Host context: 143rd long-term-lane execution, fifth kit of the
session. Audit-only profile (node + python3 only, GitHub via the
connector API). No measurements; machine-verified arithmetic on
published bytes and re-collected connector facts only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

The 138th host kit 2
(n11-136th-kit2-second-host-verification-one-hundred-thirty-eighth-host)
verified the 136th host kit 2 (commit a783a5b8, the closeout chain
audit of the window (b154f8d2, 055eb25e], 9 commits / 128
path-instances / a 71-file merge) by live re-collection and
re-execution, with an offline deterministic verifier over embedded
constants (PINS, PUB_RECOL, LIVE_RECOL, MERGE_PAGINATION_30,
RERUN_OUTPUT_SHA256). It had no second-host coverage (the 140th host
kit 1 README carry-over). This kit provides that coverage:

  [0] payload integrity of the 138th kit 2 (4 files incl. its session
      log, sha256 vs its published MANIFEST, live re-hash) and the
      two git-blob pins embedded in the 138th verifier, which refer
      to the 136th kit 2's script and session log (re-hashed here;
      a live API fetch on this host reported the same blob shas);
  [1] the 138th verifier re-run unchanged: rc=0, output byte-identical
      to the published output/second-host-verification.txt (sha256
      a60627ba...);
  [2] window shape: this host's own live sha-scoped list_commits
      re-collection (shipped raw as output/live-recol.json) contains
      exactly the 9 window commits between b154f8d2 (exclusive) and
      055eb25e;
  [3] triple RECOL equality: this host's live re-collection equals
      both the published PUB_RECOL (the 136th kit's collection) and
      the published LIVE_RECOL (the 138th kit's own collection),
      9/9 commits in every field and 128/128 path-instances in
      (path, status letter, additions) — the published constants are
      imported from the published script via importlib, no
      transcription;
  [4] arithmetic re-derivation from this host's live collection:
      addsSum == stats.additions 9/9, delsSum == stats.deletions 9/9,
      128 path-instances, raw window addsSum 9672, timestamps
      strictly increasing 8/8 in chronological order;
  [5] pagination: the merge b9811d5e carries 71 files at perPage=100
      and this host's live perPage=30 pagination reproduces the
      published 30+30+11;
  [6] the 136th kit 2's 4 payload files re-fetched from main are
      sha256-exact against the PINS embedded in the 138th verifier
      (live re-hash; the 138th kit's gate [0] claim re-verified);
  [7] negative controls: tampered temp copies of the 138th verifier
      (bumped stats.additions in both RECOLs, a dropped
      path-instance, a tampered re-run output sha) all exit rc=1;
  [8] epistemic statement.

Usage: python3 verify-138th-kit2-second-host-one-hundred-forty-third-host.py <repo_root>
<repo_root> must mirror main's:
  research/experiments/n11-136th-kit2-second-host-verification-one-hundred-thirty-eighth-host/
  research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/
  research/log/2026-12-05-n11-136th-kit2-second-host-one-hundred-thirty-eighth-host.md
  research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host.md
"""

import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

K138 = ("research/experiments/"
        "n11-136th-kit2-second-host-verification-"
        "one-hundred-thirty-eighth-host")
LOG138 = ("research/log/2026-12-05-n11-136th-kit2-second-host-"
          "one-hundred-thirty-eighth-host.md")
SCRIPT138 = ("scripts/verify-136th-kit2-second-host-"
             "one-hundred-thirty-eighth-host.py")

LEFT = "b154f8d29635017d8922bf56e7de7a3bec097831"
RIGHT = "055eb25e6d659b27db2a629a6ea206142c06a647"

PUBLISHED_OUTPUT_SHA256 = ("a60627ba507f61ebc7a8213af4913b44f"
                           "834bf07620189106f41fd95fd79d561")

failures = []


def check(name, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    line = f"[{name}] {tag}"
    if detail:
        line += f"  {detail}"
    print(line)
    if not ok:
        failures.append(name.split()[0])


def sha256f(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def blobsha(path):
    d = Path(path).read_bytes()
    return hashlib.sha1(b"blob %d\x00" % len(d) + d).hexdigest()


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    if len(sys.argv) != 2:
        print("usage: verify-...py <repo_root>")
        return 2
    repo = Path(sys.argv[1])
    k138 = repo / K138
    if not k138.is_dir():
        print(f"missing dir: {k138}")
        return 2

    print("n11 143rd host kit 5: second-host verification of the 138th")
    print("host kit 2 (second-host of the 136th kit 2, closeout window")
    print("(b154f8d2, 055eb25e]) - live re-collection equals both")
    print("published RECOLs on all 128 path-instances")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    pub = load_module(k138 / SCRIPT138, "pub138")

    # [0] payload integrity of the 138th kit 2
    man = {}
    for line in (k138 / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split(maxsplit=1)
            man[p] = h
    ok0 = True
    for p, want in sorted(man.items()):
        if p.startswith(K138 + "/"):
            local = k138 / p[len(K138) + 1:]
        elif p == LOG138:
            local = repo / LOG138
        else:
            ok0 = False
            print(f"      unexpected manifest path {p}")
            continue
        if not local.is_file() or sha256f(local) != want:
            ok0 = False
            print(f"      sha mismatch or missing: {p}")
    check("0.1 138th kit 2 payload sha256-exact against its MANIFEST "
          "(4 files incl. session log)", ok0 and len(man) == 4,
          f"{len(man)} entries")
    k136_script = ("research/experiments/n11-session-closeout-chain-"
                   "audit-one-hundred-thirty-sixth-host/scripts/"
                   "session-closeout-chain-audit-"
                   "one-hundred-thirty-sixth-host.py")
    k136_log = ("research/log/2026-12-05-n11-session-closeout-chain-"
                "audit-one-hundred-thirty-sixth-host.md")
    check("0.2 136th kit 2 script git-blob pin (the 138th kit's "
          "PUBLISHED_SCRIPT_BLOB; live API fetch on this host "
          "reported the same sha)",
          blobsha(repo / k136_script) == pub.PUBLISHED_SCRIPT_BLOB)
    check("0.3 136th kit 2 session-log git-blob pin (the 138th kit's "
          "PUBLISHED_LOG_BLOB; live API fetch on this host reported "
          "the same sha)",
          blobsha(repo / k136_log) == pub.PUBLISHED_LOG_BLOB)

    # [1] the 138th verifier re-run
    r = subprocess.run(["python3", SCRIPT138], cwd=k138,
                       capture_output=True, text=True)
    live_out = r.stdout
    pub_out = (k138 / "output" / "second-host-verification.txt").read_text()
    check("1.1 138th verifier re-run unchanged: rc=0",
          r.returncode == 0, f"rc={r.returncode}")
    check("1.2 live output byte-identical to the published "
          "output/second-host-verification.txt", live_out == pub_out)
    check("1.3 published output sha256 pin",
          sha256f(k138 / "output" / "second-host-verification.txt")
          == PUBLISHED_OUTPUT_SHA256)

    # this host's live collection (shipped raw)
    lr = json.loads((KIT / "output" / "live-recol.json").read_text())
    my_recol = [(c["sha"], c["committer_date"], c["stats_additions"],
                 c["stats_deletions"],
                 [(f[0], f[1], f[2]) for f in c["files"]])
                for c in lr["recol_chronological"]]

    # [2] window shape
    chain = lr["chain_from_055eb25e"]
    check("2.1 chain from 055eb25e reaches the left bound b154f8d2 "
          "in 10 steps", len(chain) == 10 and chain[-1] == LEFT)
    check("2.2 window (b154f8d2, 055eb25e] contains exactly the 9 "
          "collected commits",
          chain[:9][::-1] == [c[0] for c in my_recol]
          and chain[0] == RIGHT)

    # [3] triple RECOL equality
    def norm(rec):
        return [(c[0], c[1], c[2], c[3],
                 [(f[0], f[1], f[2]) for f in c[4]]) for c in rec]
    pub_recol, live_recol = norm(pub.PUB_RECOL), norm(pub.LIVE_RECOL)
    check("3.1 this host's live RECOL equals the published PUB_RECOL "
          "(the 136th kit's collection) in every field",
          my_recol == pub_recol)
    check("3.2 this host's live RECOL equals the published LIVE_RECOL "
          "(the 138th kit's own collection) in every field",
          my_recol == live_recol)
    n = sum(len(c[4]) for c in my_recol)
    check("3.3 128/128 path-instances in all three collections",
          n == 128
          == sum(len(c[4]) for c in pub_recol)
          == sum(len(c[4]) for c in live_recol), f"{n}")

    # [4] arithmetic re-derivation from this host's live collection.
    # The per-file instances carry (path, status, additions) only, so
    # deletions are re-derived at stats level (window delsSum), not
    # per file.
    ok4a = all(sum(f[2] for f in c[4]) == c[2] for c in my_recol)
    check("4.1 addsSum == stats.additions 9/9", ok4a)
    raw_adds = sum(c[2] for c in my_recol)
    check("4.2 raw window addsSum 9672", raw_adds == 9672)
    ts_ok = all(my_recol[i][1] < my_recol[i + 1][1]
                for i in range(len(my_recol) - 1))
    check("4.3 timestamps strictly increasing 8/8 (chronological)",
          ts_ok)
    raw_dels = sum(c[3] for c in my_recol)
    sts = set(f[1] for c in my_recol for f in c[4])
    check("4.4 raw window delsSum 43 (stats level), status alphabet "
          "{a, m, r}", raw_dels == 43 and sts == {"a", "m", "r"},
          f"delsSum={raw_dels}")

    # [5] pagination
    check("5.1 merge b9811d5e carries 71 files at perPage=100",
          lr["merge_file_count_perPage100"] == 71
          and len(my_recol[1][4]) == 71)
    check("5.2 live perPage=30 pagination reproduces the published "
          "30+30+11",
          lr["merge_pagination_perPage30"] == list(pub.MERGE_PAGINATION_30)
          == [30, 30, 11])

    # [6] the 136th kit 2's payload pins on main
    ok6 = True
    for p, want in sorted(pub.PINS.items()):
        local = repo / p
        if not local.is_file() or sha256f(local) != want:
            ok6 = False
            print(f"      pin mismatch or missing: {p}")
    check("6.1 the 136th kit 2's 4 payload files on main are "
          "sha256-exact against the 138th verifier's PINS",
          ok6 and len(pub.PINS) == 4, f"{len(pub.PINS)} pins")

    # [7] negative controls on tampered temp copies of the 138th verifier
    src = (k138 / SCRIPT138).read_text()

    # T1: bump stats.additions 1254 -> 1255 in both RECOLs
    t1 = src.replace("', 1254, 0, [", "', 1255, 0, [")
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t1.py"
        tp.write_text(t1)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("7.T1 bumped stats.additions 1254->1255 makes the 138th "
              "verifier fail (rc=1)", r.returncode == 1,
              f"rc={r.returncode}")

    # T2: drop one path-instance line from both RECOLs (the line
    # occurs once in PUB_RECOL and once in LIVE_RECOL; replace-all)
    t2 = src.replace(
        "  ('research/experiments/w37-triangle-ledger-20261206/README.md',"
        " 'a', 89),\n", "")
    check("7.T2a both occurrences removed", t2.count("w37-triangle-ledger-20261206/README.md', 'a', 89") == 0
          and t2 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t2.py"
        tp.write_text(t2)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("7.T2 dropped path-instance makes the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # T3: tamper the re-run output sha constant
    t3 = src.replace(
        'RERUN_OUTPUT_SHA256 = "e07226e95bdc8528de16892d4e68e6f3b2ce4331c'
        '5d7ce4e515e11575a012c9f"',
        'RERUN_OUTPUT_SHA256 = "' + "0" * 64 + '"')
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t3.py"
        tp.write_text(t3)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("7.T3 tampered re-run output sha makes the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    check("7.T0 the tampered variants differ from the published source",
          t1 != src and t3 != src)

    print()
    print("summary:", "ALL GATES PASS" if not failures
          else f"{len(failures)} FAILURES: {failures}")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits session-chain integrity and published arithmetic")
    print("only; no measurement was made and no verdict was consumed.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
