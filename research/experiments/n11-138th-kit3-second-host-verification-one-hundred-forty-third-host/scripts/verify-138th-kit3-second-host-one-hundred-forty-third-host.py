#!/usr/bin/env python3
"""n11 143rd host kit 6 (audit-only): second-host verification of the
138th host kit 3 (second-host verification of the 136th host kit 4,
the session closeout window structural audit of the window
(055eb25e, 89d586db], commit c5a256d9).

Host context: 143rd long-term-lane execution, sixth kit of the
session. Audit-only profile (node + python3 only, GitHub via the
connector API). No measurements; machine-verified arithmetic on
published bytes and re-collected connector facts only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

The 138th host kit 3
(n11-136th-kit4-second-host-verification-one-hundred-thirty-eighth-host)
verified the 136th host kit 4 (the closeout window structural audit
of (055eb25e, 89d586db], 3 commits / 20 path-instances) by mirror
reconstruction (20 git-blob pins), re-execution (recorded), and live
re-collection. It had no second-host coverage. This kit provides that
coverage and adds a stronger layer: the 136th kit 4 script is
re-executed LIVE on this host against a freshly fetched 20-file
mirror (the 138th kit recorded this as a constant; here it is
re-done):

  [0] payload integrity of the 138th kit 3 (4 files incl. its
      session log, sha256 vs its published MANIFEST, live re-hash);
  [1] the 138th verifier re-run unchanged twice: rc=0, runs
      byte-identical, byte-identical to the published
      output/second-host-verification.txt (sha256 c0cc096c...);
  [2] the 136th kit 4's payload sha256-exact against its own
      MANIFEST and against the PAYLOAD_SHA256 pins embedded in the
      138th verifier (importlib, no transcription);
  [3] the 20 mirror pins (three kit namespaces + session logs of
      the window) re-fetched from main on this host are
      git-blob-sha1-exact (live re-hash);
  [4] the 136th kit 4 script re-run unchanged with the mirror as
      <repo_root> exits 0 twice; runs byte-identical and
      byte-identical to the published output/structural-audit.txt
      (sha256 6c04e6d1...), i.e. every embedded gate of the
      published window audit re-PASSes on a third host;
  [5] this host's own live re-collection of the window (one
      get_commit per commit, detail=stats, perPage=100; shipped raw
      as output/live-recol.json) is IDENTICAL to the LIVE_RECOL
      embedded in the 138th verifier (importlib): 3/3 commits in
      sha, timestamp, stats.additions, and 20/20 path-instances in
      (path, status, additions);
  [6] arithmetic re-derivation from this host's live collection:
      addsSum == stats.additions 3/3, window addsSum 2135,
      timestamps strictly increasing 18:16:35Z < 18:21:54Z <
      18:39:44Z, all statuses added, deletions 0/absent 3/3;
  [7] negative controls: tampered copies of the 138th verifier
      (bumped stats.additions 741->742, a dropped path-instance, a
      tampered payload pin, a tampered mirror pin) all exit rc=1;
  [8] epistemic statement.

Usage: python3 verify-138th-kit3-second-host-one-hundred-forty-third-host.py <repo_root>
<repo_root> must mirror main's layout of: the 138th kit 3, the 136th
kit 4, and the 20 window files (three kit namespaces plus their
session logs).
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
        "n11-136th-kit4-second-host-verification-"
        "one-hundred-thirty-eighth-host")
LOG138 = ("research/log/2026-12-05-n11-136th-kit4-second-host-"
          "one-hundred-thirty-eighth-host.md")
SCRIPT138 = ("scripts/verify-136th-kit4-second-host-"
             "one-hundred-thirty-eighth-host.py")

K136 = ("research/experiments/"
        "n11-session-closeout-window-structural-audit-"
        "one-hundred-thirty-sixth-host")
SCRIPT136 = ("scripts/session-closeout-window-structural-audit-"
             "one-hundred-thirty-sixth-host.py")

PUBLISHED_OUTPUT_138_SHA256 = ("c0cc096c889fdbfe681ca2b1871071b3"
                               "3f5b88a98fcdcc98cf5f9b00bc6c349d")
PUBLISHED_OUTPUT_136_SHA256 = ("6c04e6d1998c023a3db2fc9867562eba"
                               "2b62aedfb7d98631bc84b53a0f6b7af6")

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

    print("n11 143rd host kit 6: second-host verification of the 138th")
    print("host kit 3 (second-host of the 136th kit 4, closeout window")
    print("(055eb25e, 89d586db]) - live re-collection, fresh 20-file")
    print("mirror and live re-execution of the 136th window audit")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    pub = load_module(k138 / SCRIPT138, "pub138k3")

    # [0] payload integrity of the 138th kit 3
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
    check("0.1 138th kit 3 payload sha256-exact against its MANIFEST "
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

    # [2] the 136th kit 4 payload
    k136 = repo / K136
    man136 = {}
    for line in (k136 / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split(maxsplit=1)
            man136[p] = h
    ok2a = True
    for p, want in sorted(man136.items()):
        if p.startswith(K136 + "/"):
            local = k136 / p[len(K136) + 1:]
        elif p.startswith("research/log/"):
            local = repo / p
        else:
            ok2a = False
            print(f"      unexpected manifest path {p}")
            continue
        if not local.is_file() or sha256f(local) != want:
            ok2a = False
            print(f"      sha mismatch or missing: {p}")
    check("2.1 136th kit 4 payload sha256-exact against its own "
          "MANIFEST (4 files incl. session log)",
          ok2a and len(man136) == 4, f"{len(man136)} entries")
    ok2b = True
    for p, want in sorted(pub.PAYLOAD_SHA256.items()):
        local = repo / p
        if not local.is_file() or sha256f(local) != want:
            ok2b = False
            print(f"      payload pin mismatch or missing: {p}")
    check("2.2 136th kit 4 payload sha256-exact against the 138th "
          "verifier's PAYLOAD_SHA256 pins (importlib)",
          ok2b and len(pub.PAYLOAD_SHA256) == 4,
          f"{len(pub.PAYLOAD_SHA256)} pins")

    # [3] the 20 mirror pins
    ok3 = True
    for p, want in pub.MIRROR_PINS:
        local = repo / p
        if not local.is_file() or blobsha(local) != want:
            ok3 = False
            print(f"      mirror pin mismatch or missing: {p}")
    check("3.1 the 20 window files (three kit namespaces + session "
          "logs) re-fetched from main are git-blob-sha1-exact",
          ok3 and len(pub.MIRROR_PINS) == 20,
          f"{len(pub.MIRROR_PINS)} pins")

    # [4] the 136th kit 4 script re-run live with the mirror
    outs4 = []
    ok4 = True
    for i in (1, 2):
        r = subprocess.run(["python3", SCRIPT136, str(repo.resolve())],
                           cwd=k136, capture_output=True, text=True)
        if r.returncode != 0:
            ok4 = False
        outs4.append(r.stdout)
    pub_out136 = (k136 / "output" / "structural-audit.txt").read_text()
    check("4.1 136th kit 4 script re-run unchanged with the mirror "
          "as <repo_root> twice: rc=0 both", ok4)
    check("4.2 the two runs byte-identical", outs4[0] == outs4[1])
    check("4.3 runs byte-identical to the published "
          "output/structural-audit.txt", outs4[0] == pub_out136)
    check("4.4 published output sha256 pin",
          sha256f(k136 / "output" / "structural-audit.txt")
          == PUBLISHED_OUTPUT_136_SHA256
          == pub.RERUN_OUTPUT_SHA256)

    # [5] live RECOL equality
    lr = json.loads((KIT / "output" / "live-recol.json").read_text())
    my_recol = [(c["sha"], c["date"], c["additions"],
                 [(f[0], f[1], f[2]) for f in c["files"]])
                for c in lr["commits"]]
    pub_recol = [(c[0], c[1], c[2],
                  [(f[0], f[1], f[2]) for f in c[3]])
                 for c in pub.LIVE_RECOL]
    check("5.1 this host's live RECOL equals the 138th verifier's "
          "embedded LIVE_RECOL in every field (importlib)",
          my_recol == pub_recol)
    n = sum(len(c[3]) for c in my_recol)
    check("5.2 20/20 path-instances in both collections", n == 20,
          f"{n}")

    # [6] arithmetic re-derivation from this host's live collection
    ok6a = all(sum(f[2] for f in c[3]) == c[2] for c in my_recol)
    check("6.1 addsSum == stats.additions 3/3", ok6a)
    raw_adds = sum(c[2] for c in my_recol)
    check("6.2 raw window addsSum 2135", raw_adds == 2135)
    ts_ok = all(my_recol[i][1] < my_recol[i + 1][1]
                for i in range(len(my_recol) - 1))
    check("6.3 timestamps strictly increasing 18:16:35Z < 18:21:54Z "
          "< 18:39:44Z", ts_ok
          and my_recol[0][1] == "2026-12-05T18:16:35Z"
          and my_recol[-1][1] == "2026-12-05T18:39:44Z")
    dels = [c.get("deletions") for c in lr["commits"]]
    check("6.4 all statuses added, deletions 0/absent 3/3",
          all(f[1] == "a" for c in my_recol for f in c[3])
          and all(d in (0, None) for d in dels))

    # [7] negative controls on tampered temp copies of the 138th verifier
    src = (k138 / SCRIPT138).read_text()

    # T1: bump stats.additions 741 -> 742
    t1 = src.replace("'2026-12-05T18:16:35Z', 741, [",
                    "'2026-12-05T18:16:35Z', 742, [")
    check("7.T1a the bump applies", t1 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t1.py"
        tp.write_text(t1)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("7.T1 bumped stats.additions 741->742 makes the 138th "
              "verifier fail (rc=1)", r.returncode == 1,
              f"rc={r.returncode}")

    # T2: drop one path-instance line (unique full line)
    t2 = src.replace(
        "        ('research/experiments/n11-session-closeout-chain-"
        "audit-one-hundred-thirty-sixth-host/MANIFEST-sha256', 'a', 4),\n",
        "")
    check("7.T2a the drop applies exactly once",
          t2 != src and src.count(
              "n11-session-closeout-chain-audit-one-hundred-thirty-"
              "sixth-host/MANIFEST-sha256', 'a', 4)") == 1)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t2.py"
        tp.write_text(t2)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("7.T2 dropped path-instance makes the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # T3: tamper a payload pin (README) with zeros
    t3 = src.replace(
        "cb8a3bd2e966e4aa5ca55a45328a5e68136f1ba8e89acd4c88224840"
        "55b5f066", "0" * 64)
    check("7.T3a the pin tamper applies", t3 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t3.py"
        tp.write_text(t3)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("7.T3 tampered payload pin makes the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # T4: tamper the first mirror pin with zeros
    t4 = src.replace("'fbacf253bdc7500354e157fd613da29586aa5a36'",
                    "'" + "0" * 40 + "'")
    check("7.T4a the mirror-pin tamper applies", t4 != src)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t4.py"
        tp.write_text(t4)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("7.T4 tampered mirror pin makes the 138th verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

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
