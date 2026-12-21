#!/usr/bin/env python3
"""n11 146th host kit 1 (audit-only): second-host verification of the
138th host kit 5 (second-host verification of the 136th host kit 3,
itself the second-host verification of the 132nd kit, the
session-closeout chain audit of the window (a4303bed, 82cd61b6],
38 commits / 808 path-instances, 257 embedded git-blob pins).

Host context: 146th long-term-lane execution, first kit of the
session. Audit-only profile (node + python3 only, no git binary,
GitHub via the connector API). No measurements; machine-verified
arithmetic on published bytes and re-collected connector facts
only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

The 138th host kit 5
(n11-136th-kit3-second-host-verification-one-hundred-thirty-eighth-host)
verified the 136th host kit 3 by payload integrity (6 pins),
mirror reconstruction (5 pins132 + the 132nd script's 257 pins
through its own verify_pins), recorded re-execution, a live
re-collection of the 38-commit window and live pagination facts.
It was the heaviest kit left without second-host coverage. This
kit provides that coverage and adds a stronger layer: the 136th
kit 3 script is re-executed LIVE on this host against a freshly
fetched mirror (the 138th kit recorded this as a constant):

  [0] payload integrity of the 138th kit 5 (4 files incl. its
      session log, sha256 vs its published MANIFEST, live re-hash);
  [1] the 138th verifier re-run unchanged twice: rc=0, runs
      byte-identical, byte-identical to the published
      output/second-host-verification.txt (sha256 2da02889...);
  [2] the 136th kit 3's 6 published files sha256-exact against
      its own MANIFEST and against the PAYLOAD_SHA256 pins
      embedded in the 138th verifier (importlib, no
      transcription); the run1/run2 captures carry the same
      sha256;
  [3] mirror reconstruction: the 132nd kit's 5 published files
      git-blob-sha1-exact against the PINS132 embedded in the
      138th verifier (importlib, live re-hash); the 132nd script,
      loaded as a module from the mirror, embeds 257 unique pins
      and all 257 verify sha1-exact at the repo root through the
      132nd script's own verify_pins (live);
  [4] the 136th kit 3 script re-run unchanged with the mirror as
      <repo_root> exits 0 twice (~2 min per run, each dominated
      by a fresh unchanged re-execution of the 132nd script,
      itself a cascade over the 130th->126th scripts); the runs
      are byte-identical and byte-identical to the published
      output/second-host-verification.txt (sha256 5b558130...),
      i.e. every embedded gate of the published kit re-PASSes on
      a third host and the 132nd script gains fresh
      byte-identical executions on a fourth host;
  [5] this host's own live re-collection of the window (one
      get_commit per commit, detail=stats, perPage=100, ff13e50b
      in 5 pages; shipped raw as output/live-recol-146.json) is
      IDENTICAL to the LIVE_RECOL embedded in the 138th verifier
      (importlib): 38/38 shas in the same chronological order,
      38/38 committer dates, 38/38 stats.additions, deletions
      after absent->0, and 808/808 path-instances equal in
      (path, additions) and in order including the single
      raw-null (bc03e55007, census_m8_s16.part02); author ==
      committer dates for all 38 commits (no author-date
      normalization needed in this window, and the check is
      non-vacuous);
  [6] arithmetic re-derivation from this host's live collection:
      addsSum == stats.additions 38/38, window addsSum 242176,
      delsSum 27 (7b30ae4a:24 + 712228f1:3), 2 commits with real
      deletions, timestamps strictly increasing, first commit
      92db738d, last commit the right bound 82cd61b6;
  [7] pagination facts re-verified live: ff13e50b carries 431
      files / 431 additions in the live collection; this host's
      perPage=30 pagination reproduces the PAGINATION30 embedded
      in the 138th verifier for all five multi-page commits
      (18fda0e7 [30,12], e7f4e4c1 [30,22], e3afa497 [30,0] with
      the empty-second-page quirk, be38d403 [30,30,7], ff13e50b
      [30 x 14, 11]); the perPage=100 pagination of ff13e50b is
      [100, 100, 100, 100, 31];
  [8] negative controls: tampered copies of the 138th verifier
      (a bumped stats.additions 896->897, a dropped
      path-instance, a tampered payload pin, a tampered pins132
      mirror pin, a tampered pagination list, a filled raw-null)
      all exit rc=1;
  [9] epistemic statement.

Usage: python3 verify-138th-kit5-second-host-one-hundred-forty-sixth-host.py <repo_root>
<repo_root> must mirror main's layout of: the 138th kit 5, the
136th kit 3 (6 payload files incl. the run captures), the 132nd
kit (5 files) and the 257 paths pinned by the 132nd script, with
their session logs.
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
        "n11-136th-kit3-second-host-verification-"
        "one-hundred-thirty-eighth-host")
LOG138 = ("research/log/2026-12-05-n11-136th-kit3-second-host-"
          "one-hundred-thirty-eighth-host.md")
SCRIPT138 = ("scripts/verify-136th-kit3-second-host-"
             "one-hundred-thirty-eighth-host.py")

SCRIPT136 = ("scripts/verify-132-second-host-"
             "one-hundred-thirty-sixth-host.py")

PUBLISHED_OUTPUT_138_SHA256 = ("2da02889fa59b44ca99a2ee32a192777feb6"
                               "6d5b4c009e0dcfd4024b673f4f4f")
PUBLISHED_OUTPUT_136_SHA256 = ("5b558130377542fac4e606b9770e7e0828d7"
                               "fc77e527fdfad352621e3ae762b9")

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

    print("n11 146th host kit 1: second-host verification of the 138th")
    print("host kit 5 (second-host of the 136th kit 3, closeout window")
    print("(a4303bed, 82cd61b6]) - live re-collection, fresh mirror and")
    print("live re-execution of the 136th kit 3 verifier")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    pub = load_module(k138 / SCRIPT138, "pub138k5")
    k136 = repo / pub.KIT3_NS

    # [0] payload integrity of the 138th kit 5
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
    check("0.1 138th kit 5 payload sha256-exact against its MANIFEST "
          "(4 files incl. session log)", ok0 and len(man) == 4,
          f"{len(man)} entries")
    check("0.2 published output sha256 pin",
          sha256f(k138 / "output" / "second-host-verification.txt")
          == PUBLISHED_OUTPUT_138_SHA256)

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

    # [2] the 136th kit 3 payload (6 files)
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
    check("2.1 136th kit 3 payload sha256-exact against its own "
          "MANIFEST (6 files incl. session log)", ok2a and len(man136) == 6,
          f"{len(man136)} entries")
    ok2b = all(sha256f(repo / p) == want
               for p, want in pub.PAYLOAD_SHA256.items())
    check("2.2 136th kit 3 payload sha256-exact against the 138th "
          "verifier's PAYLOAD_SHA256 pins (importlib)",
          ok2b and len(pub.PAYLOAD_SHA256) == 6)
    check("2.3 run1 and run2 captures carry the same sha256",
          sha256f(repo / (pub.KIT3_NS
                         + "/output/run1-132-unchanged-rerun.out"))
          == sha256f(repo / (pub.KIT3_NS
                             + "/output/run2-132-unchanged-rerun.out")))

    # [3] mirror reconstruction
    ok3a = all(blobsha(repo / p) == want for p, want in pub.PINS132)
    check("3.1 the 132nd kit's 5 files re-fetched from main are "
          "git-blob-sha1-exact against the PINS132 embedded in the "
          "138th verifier (importlib, live re-hash)",
          ok3a and len(pub.PINS132) == 5)
    s132 = load_module(
        repo / pub.PINS132[0][0], "s132mirror")
    check("3.2 the 132nd script (loaded from the mirror) embeds 257 "
          "unique pins",
          len(s132.PINS) == 257
          and len(set(p for p, _ in s132.PINS)) == 257)
    bad3 = s132.verify_pins(str(repo.resolve()), s132.PINS)
    check("3.3 all 257 pins sha1-exact at the repo root through the "
          "132nd script's own verify_pins (live)", bad3 == 0,
          f"bad={bad3}")

    # [4] live re-execution of the 136th kit 3 verifier
    outs4 = []
    ok4 = True
    for i in (1, 2):
        r = subprocess.run(["python3", SCRIPT136, str(repo.resolve())],
                           cwd=k136, capture_output=True, text=True)
        if r.returncode != 0:
            ok4 = False
        outs4.append(r.stdout)
    pub_out136 = (k136 / "output" / "second-host-verification.txt").read_text()
    check("4.1 136th kit 3 script re-run unchanged with the mirror as "
          "<repo_root> exits 0 twice", ok4)
    check("4.2 the two runs byte-identical", outs4[0] == outs4[1])
    check("4.3 runs byte-identical to the published "
          "output/second-host-verification.txt", outs4[0] == pub_out136)
    check("4.4 published output sha256 pin",
          sha256f(k136 / "output" / "second-host-verification.txt")
          == PUBLISHED_OUTPUT_136_SHA256)

    # [5] live RECOL equality
    lr = json.loads((KIT / "output" / "live-recol-146.json").read_text())
    live = [(c["sha"], c["committer_date"],
             (c["stats"] or {}).get("additions"),
             ((c["stats"] or {}).get("deletions")
              if (c["stats"] or {}).get("deletions") is not None else 0),
             tuple((f["filename"], f["additions"]) for f in c["files"]))
            for c in lr["commits"]]
    publ = [(c[0], c[1], c[2], (c[3] if c[3] is not None else 0),
             tuple((p, a) for p, a in c[4])) for c in pub.LIVE_RECOL]
    ok5 = (len(live) == 38 and live == publ)
    n_live = sum(len(c[4]) for c in live)
    check("5.1 this host's live RECOL equals the 138th verifier's "
          "embedded LIVE_RECOL in every field (importlib; sha, committer "
          "date, stats.additions, deletions after absent->0, 808 "
          "path-instances (path, additions) exact and in order incl. the "
          "raw-null)", ok5, f"{len(live)} commits / {n_live} paths")
    check("5.2 808/808 path-instances in both collections",
          n_live == 808 and sum(len(c[4]) for c in publ) == 808)
    n_ac = sum(1 for c in lr["commits"]
               if c["author_date"] != c["committer_date"])
    check("5.3 author == committer dates for all 38 commits (no "
          "author-date normalization needed; non-vacuous)", n_ac == 0,
          f"{n_ac} diffs")

    # [6] arithmetic re-derivation
    ok6a = all(sum(a for _, a in c[4] if a is not None) == c[2]
               for c in live)
    check("6.1 addsSum == stats.additions 38/38", ok6a)
    check("6.2 raw window addsSum 242176",
          sum(c[2] for c in live) == 242176)
    dels_live = [(c[0][:8], c[3]) for c in live if c[3]]
    check("6.3 raw window delsSum 27 (7b30ae4a:24 + 712228f1:3), 2 "
          "commits with real deletions",
          dels_live == [("7b30ae4a", 24), ("712228f1", 3)]
          and sum(c[3] for c in live) == 27)
    dates = [c[1] for c in live]
    check("6.4 timestamps strictly increasing (chronological), first "
          "commit 92db738d, last commit the right bound 82cd61b6",
          dates == sorted(dates) and len(set(dates)) == 38
          and live[0][0].startswith("92db738d")
          and live[-1][0] == "82cd61b63393e9a3617644d93e6faa147f6be595")

    # [7] pagination facts
    cff = [c for c in live if c[0].startswith("ff13e50b")]
    check("7.1 ff13e50b present once, 431 files, 431 adds",
          len(cff) == 1 and len(cff[0][4]) == 431 and cff[0][2] == 431)
    pag30 = lr["pagination30"]
    expect30 = {"18fda0e7": [30, 12], "e7f4e4c1": [30, 22],
                "e3afa497": [30, 0], "be38d403": [30, 30, 7],
                "ff13e50b": [30] * 14 + [11]}
    ok7a = all(pag30.get(k) == v for k, v in expect30.items()) \
        and all(pub.PAGINATION30.get(k) == v for k, v in expect30.items())
    check("7.2 this host's live perPage=30 pagination reproduces the "
          "PAGINATION30 embedded in the 138th verifier for all five "
          "multi-page commits", ok7a,
          "sums " + str({k: sum(v) for k, v in expect30.items()}))
    check("7.3 live perPage=100 pagination of ff13e50b is "
          "[100, 100, 100, 100, 31]",
          [p["n"] for p in lr["pagination100_ff13e50b"]]
          == [100, 100, 100, 100, 31])

    # [8] negative controls on tampered temp copies of the 138th verifier
    src = (k138 / SCRIPT138).read_text()

    # T1: bump stats.additions 896 -> 897 on 92db738d
    t1 = src.replace("'2026-12-05T12:34:36Z', 896, None,",
                    "'2026-12-05T12:34:36Z', 897, None,")
    check("8.T1a the bump applies", t1 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t1.py"
        tp.write_text(t1)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T1 bumped stats.additions 896->897 makes the 138th "
              "verifier fail (rc=1)", r.returncode == 1,
              f"rc={r.returncode}")

    # T2: drop one path-instance line (unique full line)
    t2 = src.replace(
        "         ('research/experiments/n11-class14103-second-host-"
        "verification-one-hundred-twenty-ninth-host/MANIFEST-sha256',"
        " 17),\n", "")
    check("8.T2a the drop applies exactly once",
          t2 != src and src.count(
              "n11-class14103-second-host-verification-"
              "one-hundred-twenty-ninth-host/MANIFEST-sha256', 17)") == 1)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t2.py"
        tp.write_text(t2)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T2 dropped path-instance makes the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # T3: tamper a payload pin (136th kit 3 README) with zeros
    t3 = src.replace(
        "c3981d1ff020addc985f84b6934c79c6629eed605bff44b4bd6967af623343d0",
        "0" * 64)
    check("8.T3a the pin tamper applies", t3 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t3.py"
        tp.write_text(t3)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T3 tampered payload pin makes the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # T4: tamper the first pins132 mirror pin with zeros
    t4 = src.replace("'6056b367de7c0af55264489382045ea1a49e6f37'",
                    "'" + "0" * 40 + "'")
    check("8.T4a the mirror-pin tamper applies", t4 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t4.py"
        tp.write_text(t4)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T4 tampered pins132 mirror pin makes the 138th "
              "verifier fail (rc=1)", r.returncode == 1,
              f"rc={r.returncode}")

    # T5: tamper the pagination list
    t5 = src.replace("'18fda0e7': [30, 12],",
                     "'18fda0e7': [30, 12, 1],")
    check("8.T5a the pagination tamper applies", t5 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t5.py"
        tp.write_text(t5)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T5 tampered pagination list makes the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # T6: fill the raw-null (part02 None -> 5)
    t6 = src.replace("census_m8_s16.part02', None),",
                     "census_m8_s16.part02', 5),")
    check("8.T6a the raw-null tamper applies", t6 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t6.py"
        tp.write_text(t6)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("8.T6 filled raw-null makes the 138th verifier fail "
              "(rc=1)", r.returncode == 1, f"rc={r.returncode}")

    print()
    print("summary:", "ALL GATES PASS" if not failures
          else f"{len(failures)} FAILURES: {failures}")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes (12643, 13758, 14103, 16513 included) remain")
    print("UNKNOWN at every point of this kit. This kit audits")
    print("session-chain integrity and published arithmetic only; no")
    print("measurement was made and no verdict was consumed. All rows")
    print("are adoption-pending scratch; WIN/LOSS adjudication belongs")
    print("to the chain owner.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
