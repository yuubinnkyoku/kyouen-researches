"""Second-host verification of the 150th host kit 8 (n11 149th kit 11
second-host verification, commit 75407528), performed by the 154th
host (second kit of its session; the first kit re-verified the 149th
host kit 14).

Audit-only. No game-theoretic measurement is made or claimed.

The 150th host kit 8 verified the 149th host kit 11 (commit 509a8d22,
namespace n11-148th-kit7-second-host-verification-one-hundred-forty-
ninth-host), itself the second-host verification of the 148th host
kit 7 (commit 7918a4fd), itself the second-host verification of the
149th host kit 2 (commit 4055f2a9), itself the second-host
verification of the 148th host kit 2 (commit 23801146), the
structural closeout chain audit of the window (a630ca6c, 451ff71a]
(9 commits, 97 path-instances, addsSum 29830 / delsSum 17).

This kit re-verifies the 150th kit 8 itself on a second host:

- Mirror + pins: the 150th kit 8 payload (4 files) was mirrored from
  main; its 3-entry MANIFEST-sha256 matched (README 2262a4b7...,
  driver 3439486c..., capture 78ffee1a...), and all 4 git blob sha1s
  equal the live main tree pins (MANIFEST 21aa063d..., README
  bf519037..., driver 5fd8ab31..., capture ddb2abff...). The input
  mirrors of the kit 8 driver were re-verified against their own
  manifests, embedded sha256 pins and live git blob pins: the 149th
  kit 11 payload (4 files, 3-entry manifest), the 148th kit 7
  payload (4 files, 3-entry manifest), the 149th kit 2 payload (5
  files, 3-entry manifest; the published capture and the MANIFEST
  itself are disclosed non-entries) and the 148th kit 2 payload (5
  files, 3-entry manifest; same disclosure).
- Live unchanged re-execution of the 150th kit 8 driver: rc=0 twice,
  byte-identical, and byte-identical with the 150th host's published
  capture (sha256
  78ffee1a21785220b58c1b2e1de8f5c86889d444b15f6ae12b6d478a5007b24f),
  ALL GATES PASS (28 gate lines). Each run internally re-executes the
  unchanged 149th kit 11 driver twice, which re-executes the
  unchanged 148th kit 7 driver twice, which re-runs the unchanged
  149th kit 2 driver twice, which re-runs the unchanged 148th kit 2
  driver twice, so the underlying cross-run determinism of the whole
  chain is exercised inside each run (~14 s per run on this host
  class).
- Host counting: the 150th kit 8 capture (78ffee1a...) is now
  reproduced byte-exactly by two independent hosts (the 150th host's
  own run and this re-verification); the 149th kit 11 capture
  (5c9935f8...) by three; the 148th kit 7 capture (42a51e49...) by
  four; the 149th kit 2 capture (64cec2e8...) by five; the 148th kit 2
  capture (78b216ee...) by six, making this host a seventh host in
  the 147th kit 3 window-audit verification chain.
- Negative controls (each measured on this host before being pinned):
  T1a - a tampered 148th kit 7 mirror (README byte appended), an
  input of the kit 8 driver's internal kit 11 driver, is rejected by
  the unchanged kit 8 driver with rc=1 on exactly ten gates
  (2.2/2.4/5.1/5.2/5.4/5.5/5.6/6.T1/6.T1b/6.T2). The tamper breaks
  the mirror's manifest match and git blob pin; the driver's gate
  2.3 still passes because it compares the (untampered) manifest text
  against the embedded pins rather than the live file hashes - an
  honest structural observation; the manifest-match and blob-pin
  gates close the net. Both internal kit 11 driver runs then fail
  rc, so the byte-identity, gate-count and ALL-GATES-PASS gates all
  fail closed, the 148th kit 7 capture re-pin detail is never
  printed, and the driver's own internal T1/T1b/T2 controls, which
  run against the mirrors passed on the command line, are
  contaminated (the same non-isolation already disclosed by the 154th
  host kit 1 for the 149th kit 14 driver). T1b - a tampered 149th
  kit 11 mirror (README byte appended) is rejected with rc=1 on
  exactly nine gates
  (1.2/1.4/5.1/5.2/5.4/5.5/6.T1/6.T1b/6.T3): here the driver's
  internal T2 still passes (its tampered copy of the already-tampered
  mirror fails exactly its own manifest gate) but its internal T3
  wrong-pin self-check reads the tampered mirror and fails. T2 - a
  tampered 150th kit 8 mirror (README byte appended) is detected by
  its own manifest check (gate 0.2, rc=1, exactly that one gate).
  T3 - fail-closed wrong-pin self-checks: each wrong-pin variant
  fails the same check expression that produces the PASS results.

Checks:
  [0] own payload integrity
  [1] 150th kit 8 mirror: file count, manifest, sha256 pins, git
      blob pins
  [2] 149th kit 11 mirror (kit 8 driver input 1): file count,
      manifest, sha256 pins, git blob pins
  [3] 148th kit 7 mirror (kit 8 driver input 2): file count,
      manifest, sha256 pins, git blob pins
  [4] 149th kit 2 mirror (kit 8 driver input 3): file count,
      manifest, sha256 pins, git blob pins
  [5] 148th kit 2 mirror (kit 8 driver input 4): file count,
      manifest, sha256 pins, git blob pins
  [6] live unchanged re-execution of the 150th kit 8 driver: rc=0 x2,
      determinism, byte-identity with the published capture, gate
      count
  [7] chain facts re-derived inside the live runs
  [8] T1a/T1b/T2/T3 negative controls
  [9] summary and epistemic statement

Usage:
  python3 scripts/verify-150th-kit8-second-host-one-hundred-fifty-fourth-host.py \
      <mirror-of-the-150th-kit-8-payload> \
      <mirror-of-the-149th-kit-11-payload> \
      <mirror-of-the-148th-kit-7-payload> \
      <mirror-of-the-149th-kit-2-payload> \
      <mirror-of-the-148th-kit-2-payload>

Offline; plain python3, no scipy needed. One kit-8-driver run takes
~14 s on this host class (it nests three driver generations); the
whole driver including the tamper controls takes a few minutes.

Generated by Mistral Vibe.
"""

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

failures = []

PIN = {
    # 150th kit 8 payload (sha256 pins from its manifest; git blob
    # pins from the live main tree)
    "k8_manifest_sha256": {
        "README.md":
            "2262a4b76a3ec01c7512fb186fdddc73a6060dfa7a0933a1da4045bc26abeccb",
        "scripts/verify-149th-kit11-second-host-one-hundred-fiftieth-host.py":
            "3439486c3e5f9fc084dc00d2185383557d79dcc267f91effda3c7553bf4a8da2",
        "output/second-host-verification.txt":
            "78ffee1a21785220b58c1b2e1de8f5c86889d444b15f6ae12b6d478a5007b24f",
    },
    "k8_git_blob": {
        "MANIFEST-sha256": "21aa063db6b5aff69bf712b4d43e88c6f80c3653",
        "README.md": "bf519037be98076ad43333329da5a2c727643113",
        "scripts/verify-149th-kit11-second-host-one-hundred-fiftieth-host.py":
            "5fd8ab3145575aecbdbc244ee13e57d534a2601c",
        "output/second-host-verification.txt":
            "ddb2abffb291e833a69107fba9260105da14c0e4",
    },
    # 149th kit 11 payload (kit 8 driver input 1)
    "k11_manifest_sha256": {
        "README.md":
            "55ea4e303397337c6a71f235014f458d93182c51d7d1cd0efd4885183cb8ad40",
        "scripts/verify-148th-kit7-second-host-one-hundred-forty-ninth-host.py":
            "1e921d969efdcdaf43e63f07ccc73956643cb0d862881efb6c3e9181296e5188",
        "output/second-host-verification.txt":
            "5c9935f852b8a0da064e2a933a0f74fa6b8c622ca4d5e5eb8f0f2037fd0b71f9",
    },
    "k11_git_blob": {
        "MANIFEST-sha256": "48c7e12a3ed913bae7017e70d92a9bb6da967e12",
        "README.md": "513aab4fd84959fa23dd464506dc3a749b2053b3",
        "scripts/verify-148th-kit7-second-host-one-hundred-forty-ninth-host.py":
            "2265eefcad81f9acd93af9205a6802ed0df87eab",
        "output/second-host-verification.txt":
            "1e384d836bcfaa6ebfc9220c8fe0124c8840368d",
    },
    # 148th kit 7 payload (kit 8 driver input 2)
    "k7_manifest_sha256": {
        "README.md":
            "c548231f17109eb0946de474b361db361e644823b1910ad9dd28b226aae3f380",
        "scripts/verify-149th-kit2-second-host-one-hundred-forty-eighth-host.py":
            "fddfc93155905d14f00970a0a9daa7833f1dd08d2cdac2cd43036a8c533211f1",
        "output/second-host-verification.txt":
            "42a51e4966ee002fead96004695aee0af7d9926c6f797e41013628da01293549",
    },
    "k7_git_blob": {
        "MANIFEST-sha256": "52d8030ab147273c0fa7ac7ee15cbc88fe8e7a56",
        "README.md": "ad2b0a8c4e21f1c3b64781d9eac85bf54a907340",
        "scripts/verify-149th-kit2-second-host-one-hundred-forty-eighth-host.py":
            "f4de32d30334bd45bc2d951422e18348c6714fa9",
        "output/second-host-verification.txt":
            "03ee7dbc526094790985cbaf9c5268ad0791ecbb",
    },
    # 149th kit 2 payload (kit 8 driver input 3)
    "k149_manifest_sha256": {
        "README.md":
            "ee61c9aa31de6cfca3b3833e7f0f18bca252eba9318d8f14620d5ffdcf873500",
        "scripts/verify-148th-kit2-second-host-one-hundred-forty-ninth-host.py":
            "b81c7fba51fd69ae65c663ce9ebc67139749c75a0dff8e08a3a399505a82c852",
        "output/live-recol-149-kit2.json":
            "de8357ceb19c39af4d2630544680ddce5926ec64ac8e1cfd54f1083661406718",
    },
    "k149_extra_sha256": {
        "MANIFEST-sha256":
            "555d6e48b4259742dbd540cc100073700d83379a4cc0277ce60bee9d5ce149bd",
        "output/second-host-verification.txt":
            "64cec2e88c6afc4d2be116e450dc0d807f11e6955cf3cd94484f7072b9a1b15f",
    },
    "k149_git_blob": {
        "MANIFEST-sha256": "3520e94859dff1c38ce18876adb87901c7537c7d",
        "README.md": "c6725748a607263dd40c47ccecffcf60fda5dcb2",
        "scripts/verify-148th-kit2-second-host-one-hundred-forty-ninth-host.py":
            "084603eddf77bda2f20879637b12d77e75801cb3",
        "output/second-host-verification.txt":
            "b5595f559f08761aebe910710c95b1f461d559d2",
        "output/live-recol-149-kit2.json":
            "35d7ca660b657d2569c46f7223e4df0e15cfa527",
    },
    # 148th kit 2 payload (kit 8 driver input 4)
    "k148_manifest_sha256": {
        "README.md":
            "bbac458c4801e51c2644868fadb483cacbfb9ef35e499263b0d08c15cfcf1392",
        "scripts/verify-147th-kit3-second-host-one-hundred-forty-eighth-host.py":
            "a5d96879dddf536b04be4b6d7315cdbdc530cfdb535f1a4577b43997ee6a7dfb",
        "output/live-recol-148-kit2.json":
            "e0d8945dc5f76f528bb9b2aeef7346e7bf5f76b8e22840f2b63aa2be9159c947",
    },
    "k148_extra_sha256": {
        "MANIFEST-sha256":
            "3c0a62954e9d0800e34a475978ca85175028f3b69decef556b99c1e0f3327f08",
        "output/second-host-verification.txt":
            "78b216ee355df8c1175e74cd198a8cf1dc2f3df2ee2fb0722a8990dcdf4333e7",
    },
    "k148_git_blob": {
        "MANIFEST-sha256": "737fd0cbd6b9b3302af6e74569ad8a962365fda0",
        "README.md": "127724ac3f0244127f49ff5ce3b7c70fff969012",
        "scripts/verify-147th-kit3-second-host-one-hundred-forty-eighth-host.py":
            "409eb79ba7058080153bff51226641a0c6f91fe0",
        "output/second-host-verification.txt":
            "cca22d24c0d9db849b524f5e0ca39293dcb71a81",
        "output/live-recol-148-kit2.json":
            "eccd5cd13397db032c7f56dd1d8508eb61641544",
    },
    # published captures re-pinned through the chain
    "k11_published_capture_sha256":
        "5c9935f852b8a0da064e2a933a0f74fa6b8c622ca4d5e5eb8f0f2037fd0b71f9",
    "k7_published_capture_sha256":
        "42a51e4966ee002fead96004695aee0af7d9926c6f797e41013628da01293549",
}

K8_DRIVER = ("scripts/verify-149th-kit11-second-host-"
             "one-hundred-fiftieth-host.py")
K148_RECOL = "output/live-recol-148-kit2.json"
T1A_FAILS = ["2.2", "2.4", "5.1", "5.2", "5.4", "5.5", "5.6",
             "6.T1", "6.T1b", "6.T2"]
T1B_FAILS = ["1.2", "1.4", "5.1", "5.2", "5.4", "5.5",
             "6.T1", "6.T1b", "6.T3"]


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git_blob_sha1(p):
    data = Path(p).read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0"
                        + data).hexdigest()


def check(name, ok, detail=""):
    line = "[" + name + "] " + ("PASS" if ok else "FAIL")
    if detail:
        line += "  " + detail
    print(line)
    if not ok:
        failures.append(name)


def manifest_rel(base):
    entries = {}
    for line in (Path(base) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            entries[p.strip()] = h.strip()
    return entries


def gate_count(stdout):
    return sum(1 for l in stdout.splitlines()
               if l.startswith("[") and "] PASS" in l)


def gate_lines(stdout):
    return sum(1 for l in stdout.splitlines()
               if l.startswith("["))


def fail_names(stdout):
    return sorted(l[1:].split()[0] for l in stdout.splitlines()
                  if l.startswith("[") and "] FAIL" in l)


def run_driver4(driver, k11, k7, k149, k148):
    r = subprocess.run([sys.executable, str(driver),
                        str(k11), str(k7), str(k149), str(k148)],
                       capture_output=True, text=True, timeout=900)
    return r.returncode, r.stdout


def main():
    if len(sys.argv) != 6:
        print("usage: verify-150th-kit8-second-host-"
              "one-hundred-fifty-fourth-host.py <mirror-150th-kit8> "
              "<mirror-149th-kit11> <mirror-148th-kit7> "
              "<mirror-149th-kit2> <mirror-148th-kit2>")
        raise SystemExit(2)
    k8 = Path(sys.argv[1]).resolve()
    k11 = Path(sys.argv[2]).resolve()
    k7 = Path(sys.argv[3]).resolve()
    k149 = Path(sys.argv[4]).resolve()
    k148 = Path(sys.argv[5]).resolve()
    here = Path(__file__).resolve().parent.parent

    print("n11 154th host kit 2: second-host verification of the 150th")
    print("host kit 8 (n11 149th kit 11 second-host verification,")
    print("commit 75407528), itself the SH verification of the 149th")
    print("kit 11 (509a8d22), itself the SH verification of the 148th")
    print("kit 7 (7918a4fd), itself the SH verification of the 149th")
    print("kit 2 (4055f2a9), itself the SH verification of the 148th")
    print("kit 2 (23801146), the (a630ca6c, 451ff71a] closeout window")
    print("structural audit (9 commits / 97 path-instances).")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = manifest_rel(here)
    payload = ["README.md",
               "scripts/verify-150th-kit8-second-host-"
               "one-hundred-fifty-fourth-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(here / p) == h for p, h in man.items()))

    # [1] 150th kit 8 mirror
    k8_files = ["MANIFEST-sha256", "README.md", K8_DRIVER,
                "output/second-host-verification.txt"]
    check("1.1 150th kit 8 mirror has 4 files",
          all((k8 / f).is_file() for f in k8_files), str(len(k8_files)))
    man8 = manifest_rel(k8)
    check("1.2 150th kit 8 manifest has 3 entries and matches",
          len(man8) == 3
          and all(sha256f(k8 / p) == h for p, h in man8.items()),
          f"{len(man8)} entries")
    check("1.3 150th kit 8 sha256 pins (README/driver/capture)",
          all(sha256f(k8 / p) == h
              for p, h in PIN["k8_manifest_sha256"].items()))
    check("1.4 150th kit 8 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k8 / p) == h
              for p, h in PIN["k8_git_blob"].items()))

    # [2] 149th kit 11 mirror (kit 8 driver input 1)
    k11_files = ["MANIFEST-sha256", "README.md",
                 "scripts/verify-148th-kit7-second-host-"
                 "one-hundred-forty-ninth-host.py",
                 "output/second-host-verification.txt"]
    check("2.1 149th kit 11 mirror has 4 files",
          all((k11 / f).is_file() for f in k11_files), str(len(k11_files)))
    man11 = manifest_rel(k11)
    check("2.2 149th kit 11 manifest has 3 entries and matches",
          len(man11) == 3
          and all(sha256f(k11 / p) == h for p, h in man11.items()),
          f"{len(man11)} entries")
    check("2.3 149th kit 11 sha256 pins (README/driver/capture)",
          all(sha256f(k11 / p) == h
              for p, h in PIN["k11_manifest_sha256"].items()))
    check("2.4 149th kit 11 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k11 / p) == h
              for p, h in PIN["k11_git_blob"].items()))

    # [3] 148th kit 7 mirror (kit 8 driver input 2)
    k7_files = ["MANIFEST-sha256", "README.md",
                "scripts/verify-149th-kit2-second-host-"
                "one-hundred-forty-eighth-host.py",
                "output/second-host-verification.txt"]
    check("3.1 148th kit 7 mirror has 4 files",
          all((k7 / f).is_file() for f in k7_files), str(len(k7_files)))
    man7 = manifest_rel(k7)
    check("3.2 148th kit 7 manifest has 3 entries and matches",
          len(man7) == 3
          and all(sha256f(k7 / p) == h for p, h in man7.items()),
          f"{len(man7)} entries")
    check("3.3 148th kit 7 sha256 pins (README/driver/capture)",
          all(sha256f(k7 / p) == h
              for p, h in PIN["k7_manifest_sha256"].items()))
    check("3.4 148th kit 7 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k7 / p) == h
              for p, h in PIN["k7_git_blob"].items()))

    # [4] 149th kit 2 mirror (kit 8 driver input 3)
    k149_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-148th-kit2-second-host-"
                  "one-hundred-forty-ninth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-149-kit2.json"]
    check("4.1 149th kit 2 mirror has 5 files",
          all((k149 / f).is_file() for f in k149_files),
          str(len(k149_files)))
    man149 = manifest_rel(k149)
    check("4.2 149th kit 2 manifest has 3 entries and matches",
          len(man149) == 3
          and all(sha256f(k149 / p) == h for p, h in man149.items()),
          f"{len(man149)} entries")
    check("4.3 149th kit 2 sha256 pins (README/driver/recol + "
          "MANIFEST/capture non-entries)",
          all(sha256f(k149 / p) == h
              for p, h in PIN["k149_manifest_sha256"].items())
          and all(sha256f(k149 / p) == h
                  for p, h in PIN["k149_extra_sha256"].items()))
    check("4.4 149th kit 2 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k149 / p) == h
              for p, h in PIN["k149_git_blob"].items()))

    # [5] 148th kit 2 mirror (kit 8 driver input 4)
    k148_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-147th-kit3-second-host-"
                  "one-hundred-forty-eighth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-148-kit2.json"]
    check("5.1 148th kit 2 mirror has 5 files",
          all((k148 / f).is_file() for f in k148_files),
          str(len(k148_files)))
    man148 = manifest_rel(k148)
    check("5.2 148th kit 2 manifest has 3 entries and matches",
          len(man148) == 3
          and all(sha256f(k148 / p) == h for p, h in man148.items()),
          f"{len(man148)} entries")
    check("5.3 148th kit 2 sha256 pins (README/driver/recol + "
          "MANIFEST/capture non-entries)",
          all(sha256f(k148 / p) == h
              for p, h in PIN["k148_manifest_sha256"].items())
          and all(sha256f(k148 / p) == h
                  for p, h in PIN["k148_extra_sha256"].items()))
    check("5.4 148th kit 2 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k148 / p) == h
              for p, h in PIN["k148_git_blob"].items()))

    # [6] live unchanged re-execution of the 150th kit 8 driver
    drv8 = k8 / K8_DRIVER
    rc1, out1 = run_driver4(drv8, k11, k7, k149, k148)
    rc2, out2 = run_driver4(drv8, k11, k7, k149, k148)
    check("6.1 unchanged 150th kit 8 driver rc=0 (run 1)", rc1 == 0,
          f"rc={rc1}")
    check("6.2 unchanged 150th kit 8 driver rc=0 (run 2)", rc2 == 0,
          f"rc={rc2}")
    check("6.3 determinism (run 1 == run 2)", out1 == out2)
    shipped = (k8 / "output" /
               "second-host-verification.txt").read_text()
    check("6.4 live run byte-identical with the 150th host's published "
          "capture", out1 == shipped,
          hashlib.sha256(out1.encode()).hexdigest()[:16] + "...")
    gates = gate_count(out1)
    check("6.5 live run reports ALL GATES PASS (28 gate lines)",
          gates == 28 and "ALL GATES PASS" in out1, f"{gates} gates")

    # [7] chain facts re-derived inside the live runs
    check("7.1 live run re-pins the 149th kit 11 published capture "
          "sha256 (its gate 5.4 detail)",
          PIN["k11_published_capture_sha256"][:16] in out1)
    check("7.2 148th kit 7 mirror capture sha256 equals the pin whose "
          "presence the live run's gate 5.6 checked",
          sha256f(k7 / "output" / "second-host-verification.txt")
          == PIN["k7_published_capture_sha256"]
          and "[5.6 " in out1 and "] PASS" in
          [l for l in out1.splitlines() if l.startswith("[5.6 ")][0])
    t = (k148 / K148_RECOL).read_text()
    m = re.search(r'"additions":\s*(\d+)', t)
    check("7.3 148th kit 2 live-recol first additions == 1013 (the kit "
          "8 driver's internal T1 precondition)",
          m is not None and int(m.group(1)) == 1013,
          "additions=" + (m.group(1) if m else "none"))

    # [8] negative controls
    with tempfile.TemporaryDirectory() as td:
        # T1a: tampered 148th kit 7 mirror (README byte appended)
        t7dir = Path(td) / "t7"
        shutil.copytree(k7, t7dir)
        rp = t7dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcTa, outTa = run_driver4(drv8, k11, t7dir, k149, k148)
        fna = fail_names(outTa)
        check("8.T1a tampered 148th kit 7 mirror rejected by the "
              "unchanged 150th kit 8 driver (rc=1, exactly 10 gates: "
              "manifest, git-blob pin, internal live runs, "
              "byte-identity, gate count, ALL-GATES-PASS, kit 7 "
              "capture re-pin, all three internal-control "
              "contaminations)",
              rcTa == 1 and fna == T1A_FAILS
              and gate_lines(outTa) == 28,
              f"rc={rcTa} fails={fna} lines={gate_lines(outTa)}")

        # T1b: tampered 149th kit 11 mirror (README byte appended)
        t11dir = Path(td) / "t11"
        shutil.copytree(k11, t11dir)
        rp = t11dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcTb, outTb = run_driver4(drv8, t11dir, k7, k149, k148)
        fnb = fail_names(outTb)
        check("8.T1b tampered 149th kit 11 mirror rejected by the "
              "unchanged 150th kit 8 driver (rc=1, exactly 9 gates: "
              "manifest, git-blob pin, internal live runs, "
              "byte-identity, gate count, ALL-GATES-PASS, internal "
              "T1/T1b contamination, internal T3 wrong-pin "
              "self-check reads the tampered mirror)",
              rcTb == 1 and fnb == T1B_FAILS
              and gate_lines(outTb) == 28,
              f"rc={rcTb} fails={fnb} lines={gate_lines(outTb)}")

        # T2: tampered 150th kit 8 mirror detected by its own manifest
        t8dir = Path(td) / "t8"
        shutil.copytree(k8, t8dir)
        rp = t8dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcT2, outT2 = run_driver4(t8dir / K8_DRIVER, k11, k7, k149, k148)
        fn2 = fail_names(outT2)
        check("8.T2 tampered 150th kit 8 mirror detected by its own "
              "manifest check", rcT2 == 1 and fn2 == ["0.2"],
              f"rc={rcT2} fails={fn2}")

    # T3: fail-closed wrong-pin self-checks
    wrong = "0" * 64
    okA = sha256f(k8 / "README.md") == PIN["k8_manifest_sha256"]["README.md"]
    okB = sha256f(k8 / "README.md") == wrong
    okC = git_blob_sha1(k8 / "README.md") == PIN["k8_git_blob"]["README.md"]
    okD = git_blob_sha1(k8 / "README.md") == "0" * 40
    okE = all(sha256f(k7 / p) == h for p, h in man7.items())
    manT = dict(man)
    manT["README.md"] = wrong
    okF = all(sha256f(here / p) == h for p, h in manT.items())
    check("8.T3 fail-closed self-checks (wrong pins rejected)",
          okA and not okB and okC and not okD and okE and not okF)

    print()
    if failures:
        print(f"summary: FAILURES: {len(failures)} ({', '.join(failures)})")
        raise SystemExit(1)
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a repository closeout-chain")
    print("structural audit and its layers of second-host verification;")
    print("it performs no game-theoretic measurement and makes no claim")
    print("about any verdict.")


if __name__ == "__main__":
    main()
