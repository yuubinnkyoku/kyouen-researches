#!/usr/bin/env python3
"""n11 143rd host kit 7 (audit-only): second-host verification of the
138th host kit 4 (second-host verification of the 136th host kit 1,
itself the second-host verification of the 134th kit 3, the
structural re-collection audit of the closeout window
(82cd61b6, b154f8d2], 17 commits / 243 path-instances).

Host context: 143rd long-term-lane execution, seventh kit of the
session. Audit-only profile (node + python3 only, GitHub via the
connector API). No measurements; machine-verified arithmetic on
published bytes and re-collected connector facts only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

The 138th host kit 4
(n11-136th-kit1-second-host-verification-one-hundred-thirty-eighth-host)
verified the 136th host kit 1 (n11-134th-kit3-second-host-
verification-one-hundred-thirty-sixth-host) by payload integrity
(7 pins), mirror reconstruction (5 git-blob pins + 3 output pins),
recorded re-execution, and a live re-collection with author-date
normalization for 4 web-UI commits. It had no second-host coverage.
This kit provides that coverage and adds a stronger layer: the
136th kit 1 script is re-executed LIVE on this host against a
freshly fetched mirror (the 138th kit recorded this as a
constant):

  [0] payload integrity of the 138th kit 4 (4 files incl. its
      session log, sha256 vs its published MANIFEST, live re-hash);
  [1] the 138th verifier re-run unchanged twice: rc=0, runs
      byte-identical, byte-identical to the published
      output/second-host-verification.txt (sha256 5e08b270...);
  [2] the 136th kit 1's 7 published files sha256-exact against its
      own MANIFEST and against the PAYLOAD_SHA256 pins embedded in
      the 138th verifier (importlib, no transcription); the run1
      and run2 captures carry the same sha256;
  [3] the 5 mirror pins (the 134th kit 3's files) git-blob-sha1-
      exact and the 3 MIRROR_OUTPUT_SHA256 pins sha256-exact (live
      re-hash); 8 unique mirror paths, none inside the window;
  [4] the 136th kit 1 script re-run unchanged with the mirror as
      <repo_root> exits 0 twice; runs byte-identical and
      byte-identical to the published
      output/second-host-verification.txt (sha256 42a5581d...),
      i.e. every embedded gate of the published kit (input
      integrity, re-execution recount, live re-collection,
      prose-vs-data, negative controls) re-PASSes on a third host;
  [5] this host's own live re-collection of the window (one
      get_commit per commit, detail=stats, perPage=100; shipped
      raw as output/live-recol.json) is IDENTICAL to the LIVE_RECOL
      embedded in the 138th verifier (importlib): 17/17 commits
      equal in sha, date (author dates for the 4 web-UI commits,
      committer dates otherwise), stats.additions, deletions after
      absent->0, and 243/243 path-instances equal in (path,
      status, additions) and in order;
  [6] arithmetic re-derivation from this host's live collection:
      addsSum == stats.additions 17/17, window addsSum 20854,
      delsSum 24, 5 commits with real deletions, timestamps
      strictly increasing, first commit b5cc5020, last commit the
      right bound b154f8d2;
  [7] pagination fact re-verified live: commit 986c35fa carries
      64 files and 2026 additions, and this host's perPage=30
      pagination reproduces the published 30+30+4;
  [8] negative controls: tampered copies of the 138th verifier
      (bumped stats.additions 30->31, a dropped path-instance, a
      tampered payload pin, a tampered mirror pin, swapped author
      dates, a tampered pagination constant) all exit rc=1;
  [9] epistemic statement.

Usage: python3 verify-138th-kit4-second-host-one-hundred-forty-third-host.py <repo_root>
<repo_root> must mirror main's layout of: the 138th kit 4, the
136th kit 1 (7 payload files incl. the run captures and the
RECOL2 json), and the 134th kit 3 (5 files) with their session
logs.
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
        "n11-136th-kit1-second-host-verification-"
        "one-hundred-thirty-eighth-host")
LOG138 = ("research/log/2026-12-05-n11-136th-kit1-second-host-"
          "one-hundred-thirty-eighth-host.md")
SCRIPT138 = ("scripts/verify-136th-kit1-second-host-"
             "one-hundred-thirty-eighth-host.py")

SCRIPT136 = ("scripts/verify-134k3-second-host-"
             "one-hundred-thirty-sixth-host.py")

PUBLISHED_OUTPUT_138_SHA256 = ("5e08b270882064c499145b43579a5cc5"
                               "fe50490b14cdb1999b176dc0e3af7037")
PUBLISHED_OUTPUT_136_SHA256 = ("42a5581da5204de08b834cd10d44ad4ba"
                               "23c6d3056630232d410d991dc6c91f9")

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

    print("n11 143rd host kit 7: second-host verification of the 138th")
    print("host kit 4 (second-host of the 136th kit 1, closeout window")
    print("(82cd61b6, b154f8d2]) - live re-collection with author-date")
    print("normalization, fresh mirror and live re-execution of the")
    print("136th kit 1 verifier")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    pub = load_module(k138 / SCRIPT138, "pub138k4")
    k136 = repo / pub.KIT1_NS

    # [0] payload integrity of the 138th kit 4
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
    check("0.1 138th kit 4 payload sha256-exact against its MANIFEST "
          "(4 files incl. session log)", ok0 and len(man) == 4,
          f"{len(man)} entries")

    # [1] the 138th verifier re-run unchanged
    outs = []
    ok1 = True
    for i in (1, 2):
        r = subprocess.run(["python3", SCRIPT138], cwd=k138,
                           capture_output=True, text=True)
        if r.returncode != 0:
            ok1 = False
        outs.append(r.stdout)
    pub_out = (k138 / "output" / "second-host-verification.txt").read_text()
    check("1.1 138th verifier re-run unchanged twice: rc=0 both", ok1)
    check("1.2 the two runs byte-identical", outs[0] == outs[1])
    check("1.3 runs byte-identical to the published "
          "output/second-host-verification.txt", outs[0] == pub_out)
    check("1.4 published output sha256 pin",
          sha256f(k138 / "output" / "second-host-verification.txt")
          == PUBLISHED_OUTPUT_138_SHA256)

    # [2] the 136th kit 1 payload (7 files)
    man136 = {}
    for line in (k136 / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split(maxsplit=1)
            man136[p] = h
    ok2a = True
    for p, want in sorted(man136.items()):
        local = repo / p
        if not local.is_file() or sha256f(local) != want:
            ok2a = False
            print(f"      sha mismatch or missing: {p}")
    check("2.1 136th kit 1 payload sha256-exact against its own "
          "MANIFEST (7 files incl. session log)",
          ok2a and len(man136) == 7, f"{len(man136)} entries")
    ok2b = True
    for p, want in sorted(pub.PAYLOAD_SHA256.items()):
        local = repo / p
        if not local.is_file() or sha256f(local) != want:
            ok2b = False
            print(f"      payload pin mismatch or missing: {p}")
    check("2.2 136th kit 1 payload sha256-exact against the 138th "
          "verifier's PAYLOAD_SHA256 pins (importlib)",
          ok2b and len(pub.PAYLOAD_SHA256) == 7,
          f"{len(pub.PAYLOAD_SHA256)} pins")
    check("2.3 run1 and run2 captures carry the same sha256",
          pub.PAYLOAD_SHA256[pub.KIT1_NS
                             + "/output/run1-134k3-unchanged-rerun.out"]
          == pub.PAYLOAD_SHA256[pub.KIT1_NS
                                + "/output/run2-134k3-unchanged-rerun.out"])

    # [3] the 5 mirror pins + 3 output pins
    ok3a = True
    for p, want in pub.MIRROR_PINS:
        local = repo / p
        if not local.is_file() or blobsha(local) != want:
            ok3a = False
            print(f"      mirror pin mismatch or missing: {p}")
    check("3.1 the 134th kit 3's 5 files re-fetched from main are "
          "git-blob-sha1-exact", ok3a and len(pub.MIRROR_PINS) == 5,
          f"{len(pub.MIRROR_PINS)} pins")
    ok3b = all(sha256f(repo / p) == v for p, v in pub.MIRROR_OUTPUT_SHA256.items())
    check("3.2 the 3 run-time inputs sha256-exact against the "
          "MIRROR_OUTPUT_SHA256 pins", ok3b
          and len(pub.MIRROR_OUTPUT_SHA256) == 3)
    mirror_all = set(p for p, _ in pub.MIRROR_PINS) | set(pub.MIRROR_OUTPUT_SHA256)
    recol_paths = set(f[0] for c in pub.LIVE_RECOL for f in c[4])
    check("3.3 8 unique mirror paths, none inside the window "
          "LIVE_RECOL", len(mirror_all) == 8
          and not (mirror_all & recol_paths))

    # [4] the 136th kit 1 script re-run live with the mirror
    outs4 = []
    ok4 = True
    for i in (1, 2):
        r = subprocess.run(["python3", SCRIPT136, str(repo.resolve())],
                           cwd=k136, capture_output=True, text=True)
        if r.returncode != 0:
            ok4 = False
        outs4.append(r.stdout)
    pub_out136 = (k136 / "output" / "second-host-verification.txt").read_text()
    check("4.1 136th kit 1 script re-run unchanged with the mirror "
          "as <repo_root> twice: rc=0 both", ok4)
    check("4.2 the two runs byte-identical", outs4[0] == outs4[1])
    check("4.3 runs byte-identical to the published "
          "output/second-host-verification.txt", outs4[0] == pub_out136)
    check("4.4 published output sha256 pin",
          sha256f(k136 / "output" / "second-host-verification.txt")
          == PUBLISHED_OUTPUT_136_SHA256 == pub.RERUN_OUTPUT_SHA256)

    # [5] live RECOL equality
    lr = json.loads((KIT / "output" / "live-recol.json").read_text())
    my_recol = []
    for c in lr["commits"]:
        date = (c["authorDate"] if c["sha"][:8] in pub.AUTHOR_DATES
                else c["committerDate"])
        dels = c["deletions"] if c.get("deletions") is not None else 0
        my_recol.append((c["sha"], date, c["additions"], dels,
                         [(f[0], f[1], f[2]) for f in c["files"]]))
    pub_recol = [(c[0], c[1], c[2], c[3],
                  [(f[0], f[1], f[2]) for f in c[4]])
                 for c in pub.LIVE_RECOL]
    check("5.1 this host's live RECOL equals the 138th verifier's "
          "embedded LIVE_RECOL in every field (importlib; author "
          "dates for the 4 web-UI commits)",
          my_recol == pub_recol)
    n = sum(len(c[4]) for c in my_recol)
    check("5.2 243/243 path-instances in both collections", n == 243,
          f"{n}")
    n_auth = sum(1 for c in lr["commits"] if c["sha"][:8] in pub.AUTHOR_DATES)
    check("5.3 author-date normalization non-vacuous: exactly 4 "
          "commits with author != committer dates",
          n_auth == 4
          and all(c["authorDate"] != c["committerDate"]
                  for c in lr["commits"]
                  if c["sha"][:8] in pub.AUTHOR_DATES))

    # [6] arithmetic re-derivation from this host's live collection
    ok6a = all(sum(f[2] for f in c[4]) == c[2] for c in my_recol)
    check("6.1 addsSum == stats.additions 17/17", ok6a)
    check("6.2 raw window addsSum 20854",
          sum(c[2] for c in my_recol) == 20854)
    check("6.3 raw window delsSum 24, 5 commits with real deletions",
          sum(c[3] for c in my_recol) == 24
          and sum(1 for c in my_recol if c[3] > 0) == 5)
    dates = [c[1] for c in my_recol]
    check("6.4 timestamps strictly increasing (chronological), "
          "first b5cc5020, last the right bound",
          dates == sorted(dates) and len(set(dates)) == 17
          and my_recol[0][0].startswith("b5cc5020")
          and my_recol[-1][0] == pub.WINDOW_RIGHT)

    # [7] pagination fact
    c986 = [c for c in my_recol if c[0].startswith("986c35fa")]
    check("7.1 commit 986c35fa present once, 64 files, 2026 adds",
          len(c986) == 1 and len(c986[0][4]) == 64
          and c986[0][2] == 2026)
    check("7.2 this host's live perPage=30 pagination reproduces "
          "the published 30+30+4",
          lr["pagination_986_perPage30"] == list(pub.PAGINATION_986)
          == [30, 30, 4])

    # [8] negative controls on tampered temp copies of the 138th verifier
    src = (k138 / SCRIPT138).read_text()

    # T1: bump stats.additions 30 -> 31 in the first LIVE_RECOL commit
    t1 = src.replace("'2026-12-05T14:26:44Z', 30, 9,",
                    "'2026-12-05T14:26:44Z', 31, 9,")
    check("8.T1a the bump applies", t1 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t1.py"
        tp.write_text(t1)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T1 bumped stats.additions 30->31 makes the 138th "
              "verifier fail (rc=1)", r.returncode == 1,
              f"rc={r.returncode}")

    # T2: drop one path-instance line (unique full line)
    t2 = src.replace(
        "         ('research/experiments/four-row-q7-allfull-count-"
        "20261205/README.md', 'modified', 7),\n", "")
    check("8.T2a the drop applies exactly once",
          t2 != src and src.count(
              "four-row-q7-allfull-count-20261205/README.md', "
              "'modified', 7)") == 1)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t2.py"
        tp.write_text(t2)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T2 dropped path-instance makes the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # T3: tamper a payload pin (136th kit 1 README) with zeros
    t3 = src.replace(
        "38cee95a80ad8b15fe283a257b7a8f341293205f2ce1735071656c74c"
        "13a4c27", "0" * 64)
    check("8.T3a the pin tamper applies", t3 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t3.py"
        tp.write_text(t3)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T3 tampered payload pin makes the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # T4: tamper the first mirror pin with zeros
    t4 = src.replace("'3e9cb67b40724d524164acc62ce8140da2ff065a'",
                    "'" + "0" * 40 + "'")
    check("8.T4a the mirror-pin tamper applies", t4 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t4.py"
        tp.write_text(t4)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T4 tampered mirror pin makes the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # T5: swap two author dates
    t5 = src.replace(
        "    '702973f1': '2026-12-05T14:53:40Z',\n"
        "    'fb21a8a3': '2026-12-05T15:44:05Z',",
        "    '702973f1': '2026-12-05T15:44:05Z',\n"
        "    'fb21a8a3': '2026-12-05T14:53:40Z',")
    check("8.T5a the author-date swap applies", t5 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t5.py"
        tp.write_text(t5)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T5 swapped author dates make the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # T6: tamper the pagination constant
    t6 = src.replace("PAGINATION_986 = [30, 30, 4]",
                     "PAGINATION_986 = [30, 30, 5]")
    check("8.T6a the pagination tamper applies", t6 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t6.py"
        tp.write_text(t6)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T6 tampered pagination constant makes the 138th "
              "verifier fail (rc=1)", r.returncode == 1,
              f"rc={r.returncode}")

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
