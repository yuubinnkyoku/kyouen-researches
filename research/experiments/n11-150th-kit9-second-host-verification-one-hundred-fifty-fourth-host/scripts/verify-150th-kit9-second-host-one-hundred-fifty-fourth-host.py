"""Second-host verification of the 150th host kit 9 (n11 149th kit 12
second-host verification, commit 0cdbb9a8), performed by the 154th
host (third kit of its session; kit 1 re-verified the 149th host kit
14, kit 2 the 150th host kit 8).

Audit-only. No game-theoretic measurement is made or claimed.

The 150th host kit 9 verified the 149th host kit 12 (commit
1cfcc3d5, namespace n11-148th-kit8-second-host-verification-one-
hundred-forty-ninth-host), itself the second-host verification of
the 148th host kit 8 (commit ad7dc6f8), itself the second-host
verification of the 149th host kit 3 (commit 0f4e1c30), itself the
second-host verification of the 148th host kit 3 (commit 674a23c2),
the merge-aware structural closeout chain audit of the window
(451ff71a, 23801146] (14 commits, 68 path-instances, the first
merge-bearing window in the audit series).

This kit re-verifies the 150th kit 9 itself on a second host:

- Mirror + pins: the 150th kit 9 payload (4 files) was mirrored from
  main; its 3-entry MANIFEST-sha256 matched (README 07c196ac...,
  driver 4875c2dd..., capture 0137d0b4...), and all 4 git blob sha1s
  equal the live main tree pins (MANIFEST 6c816b53..., README
  17aab6aa..., driver 0191e197..., capture a39686ae...). The input
  mirrors of the kit 9 driver were re-verified against their own
  manifests, embedded sha256 pins and live git blob pins: the 149th
  kit 12 payload (4 files, 3-entry manifest), the 148th kit 8
  payload (4 files, 3-entry manifest), the 149th kit 3 payload (5
  files, 3-entry manifest; the published capture and the MANIFEST
  itself are disclosed non-entries) and the 148th kit 3 window-audit
  payload (5 files, 3-entry manifest; the structural-audit capture
  and the MANIFEST itself are disclosed non-entries).
- Live unchanged re-execution of the 150th kit 9 driver: rc=0 twice,
  byte-identical, and byte-identical with the 150th host's published
  capture (sha256
  0137d0b4b8659536a4be63ee15af1d6d11eb04a1ce9ea14303c74971bf21d3fb),
  ALL GATES PASS (28 gate lines). Each run internally re-executes the
  unchanged 149th kit 12 driver twice, which re-executes the
  unchanged 148th kit 8 driver twice, which re-runs the unchanged
  149th kit 3 driver twice, which re-verifies the unchanged 148th
  kit 3 window-audit facts, so the underlying cross-run determinism
  of the whole chain is exercised inside each run (~14 s per run on
  this host class).
- Host counting: the 150th kit 9 capture (0137d0b4...) is now
  reproduced byte-exactly by two independent hosts (the 150th host's
  own run and this re-verification); the 149th kit 12 capture
  (c7600971...) by three; the 148th kit 8 capture (b6b4226f...) by
  four; the 149th kit 3 capture (8835e39b...) by five; the 148th kit 3
  window-audit capture (fd9c8166...) by six, making this host a
  seventh host in the 148th kit 3 window-audit verification chain.
- Negative controls (each measured on this host before being pinned):
  T1a - a tampered 148th kit 8 mirror (README byte appended), an
  input of the kit 9 driver's internal kit 12 driver, is rejected by
  the unchanged kit 9 driver with rc=1 on exactly ten gates
  (2.2/2.4/5.1/5.2/5.4/5.5/5.6/6.T1/6.T1b/6.T2). The tamper breaks
  the mirror's manifest match and git blob pin; the driver's gate
  2.3 still passes because it compares the (untampered) manifest text
  against the embedded pins rather than the live file hashes - an
  honest structural observation; the manifest-match and blob-pin
  gates close the net. Both internal kit 12 driver runs then fail
  rc, so the byte-identity, gate-count and ALL-GATES-PASS gates all
  fail closed, the 148th kit 8 capture re-pin detail is never
  printed, and the driver's own internal T1/T1b/T2 controls, which
  run against the mirrors passed on the command line, are
  contaminated (the same non-isolation already disclosed by the
  154th host kits 1-2). T1b - a tampered 149th kit 12 mirror (README
  byte appended) is rejected with rc=1 on exactly nine gates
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
  [1] 150th kit 9 mirror: file count, manifest, sha256 pins, git
      blob pins
  [2] 149th kit 12 mirror (kit 9 driver input 1): file count,
      manifest, sha256 pins, git blob pins
  [3] 148th kit 8 mirror (kit 9 driver input 2): file count,
      manifest, sha256 pins, git blob pins
  [4] 149th kit 3 mirror (kit 9 driver input 3): file count,
      manifest, sha256 pins, git blob pins
  [5] 148th kit 3 mirror (kit 9 driver input 4): file count,
      manifest, sha256 pins, git blob pins
  [6] live unchanged re-execution of the 150th kit 9 driver: rc=0 x2,
      determinism, byte-identity with the published capture, gate
      count
  [7] chain facts re-derived inside the live runs
  [8] T1a/T1b/T2/T3 negative controls
  [9] summary and epistemic statement

Usage:
  python3 scripts/verify-150th-kit9-second-host-one-hundred-fifty-fourth-host.py \
      <mirror-of-the-150th-kit-9-payload> \
      <mirror-of-the-149th-kit-12-payload> \
      <mirror-of-the-148th-kit-8-payload> \
      <mirror-of-the-149th-kit-3-payload> \
      <mirror-of-the-148th-kit-3-payload>

Offline; plain python3, no scipy needed. One kit-9-driver run takes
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
    # 150th kit 9 payload (sha256 pins from its manifest; git blob
    # pins from the live main tree)
    "k9_manifest_sha256": {
        "README.md":
            "07c196ac2e8889f04db5dcca99164dc68487a5da452c2758bed89d5afab213f2",
        "scripts/verify-149th-kit12-second-host-one-hundred-fiftieth-host.py":
            "4875c2dd6ef60daceb7e5c353f4c99ce3de1c71b39c4e94f8af45f993119d6f3",
        "output/second-host-verification.txt":
            "0137d0b4b8659536a4be63ee15af1d6d11eb04a1ce9ea14303c74971bf21d3fb",
    },
    "k9_git_blob": {
        "MANIFEST-sha256": "6c816b5376653de5622998c5632273d1cfe9918a",
        "README.md": "17aab6aacd4fbf284bb4948ce82f487cd347e7aa",
        "scripts/verify-149th-kit12-second-host-one-hundred-fiftieth-host.py":
            "0191e197dfcda844c78403bc99889e824f2b22c0",
        "output/second-host-verification.txt":
            "a39686aead6c3212176b15b5a9bdeee4f3178cb9",
    },
    # 149th kit 12 payload (kit 9 driver input 1)
    "k12_manifest_sha256": {
        "README.md":
            "a30e6a0529fa89bf5bd13a4a73db1e0da94d9ea5b75c82df7472a6e10f8fedab",
        "scripts/verify-148th-kit8-second-host-one-hundred-forty-ninth-host.py":
            "951a4f3fdd10891ecd85ae536df2ca2a2ec0fa24acf05d6ae39eff6b0824f15f",
        "output/second-host-verification.txt":
            "c7600971a1746cd47d7925850a1b443f8d996105c43038072101dde32750258e",
    },
    "k12_git_blob": {
        "MANIFEST-sha256": "6d743aa277b75b06237018ff1e9ceb331687bd58",
        "README.md": "8b40a43f7a64db0de238572efc76e68a86d0a47c",
        "scripts/verify-148th-kit8-second-host-one-hundred-forty-ninth-host.py":
            "d01736e0cd6387d07bdde501ae90d2a95c542b3c",
        "output/second-host-verification.txt":
            "a5281ac7fb1dec36f4dea996d6ad07ebd6442318",
    },
    # 148th kit 8 payload (kit 9 driver input 2)
    "k8_manifest_sha256": {
        "README.md":
            "4a48db81f17ad9c566b5f2a160c962521ec81fe97ba41e3daeaa52e6fe3014bd",
        "scripts/verify-149th-kit3-second-host-one-hundred-forty-eighth-host.py":
            "4a236064d10b941f4e5f49bde68f101a53a2ba56eb435d80a655b6531287fff9",
        "output/second-host-verification.txt":
            "b6b4226fc346511888e9a25321a5cfa443757417135686c4723b1d9c88ad5dc6",
    },
    "k8_git_blob": {
        "MANIFEST-sha256": "cb0e8468ca2fa68824bd982cc9f4cbd116d9a8a2",
        "README.md": "b6489ccf00dbf314f1f0b50b3a525cd82e8fd5be",
        "scripts/verify-149th-kit3-second-host-one-hundred-forty-eighth-host.py":
            "a854e58c76e66b7eb54c882899e7df0e47a058f9",
        "output/second-host-verification.txt":
            "25433c7c8137ab2c62d0e00552d9b445a3cd8464",
    },
    # 149th kit 3 payload (kit 9 driver input 3)
    "k149_manifest_sha256": {
        "README.md":
            "5b9c7a440d391332a9bd0b8a9fdd86d2f7f5fcca5bfccd1bf54d90351479d1cc",
        "scripts/verify-148th-kit3-second-host-one-hundred-forty-ninth-host.py":
            "a881bf80984f6b27e92ee1a894b276ad2a48d01e01e681b2804b1e0dc24d8a6a",
        "output/window-audit-data-149-kit3.json":
            "d1bf75624dab59e481b3a9206803a6d5d02f4de85dffd2038b4ccf8e3fb3bba4",
    },
    "k149_extra_sha256": {
        "MANIFEST-sha256":
            "06e97abef2bde234a5e249d03af3081fa93057bca53bd0361aa01532760c1fe0",
        "output/second-host-verification.txt":
            "9808b402e8e9ce63efadc2b703d91f1ba6d4e0597f8420d050ed063c556de929",
    },
    "k149_git_blob": {
        "MANIFEST-sha256": "2b42e46a3668fe93d051acbb76005e02a02218f2",
        "README.md": "3ed14aea50cdf06a8de4e474c671a26475eaa3da",
        "scripts/verify-148th-kit3-second-host-one-hundred-forty-ninth-host.py":
            "14ba0c473e934d70b10e313af6f6ec8f7b24e6ad",
        "output/second-host-verification.txt":
            "8835e39b03ebd9b9190ba8df194d0e817d57d1cc",
        "output/window-audit-data-149-kit3.json":
            "6ad3c29d13165daddee6de2c9870f7d8f944570e",
    },
    # 148th kit 3 window-audit payload (kit 9 driver input 4)
    "k148_manifest_sha256": {
        "README.md":
            "8f1b358f3f0843eb7f2ac6fb9eee47ae5787b212f94e89f10ed4f64bc371889f",
        "scripts/closeout-window-structural-audit-3-one-hundred-forty-eighth-host.py":
            "4b4d75d0acfb4276c6a0e01e0e608efbe267e2ec4637eaa61fc582e2e4e3cd67",
        "output/window-audit-data-148-kit3.json":
            "9af29c297ad9bd8e2b578bf332b8873f5690ead3a5076e08a6f7bf879ffe4fde",
    },
    "k148_extra_sha256": {
        "MANIFEST-sha256":
            "2b91a9a4af4d072ca387b8fe7236ba66ab7209490329d1ba2676d9aa3e4d2146",
        "output/structural-audit.txt":
            "868beb2d79edf71270fee2c59cbe3e1ab366253f55ca0515843de80ad8795539",
    },
    "k148_git_blob": {
        "MANIFEST-sha256": "098184bbda098ecfc417c544c737197945cb667e",
        "README.md": "56974d352cceba517a421190a7d40df0fa78426c",
        "scripts/closeout-window-structural-audit-3-one-hundred-forty-eighth-host.py":
            "92b891549cd0855c164ee31e82f9137dfdb743ec",
        "output/structural-audit.txt":
            "fd9c816658b4644d40886d47658a7b8b11989928",
        "output/window-audit-data-148-kit3.json":
            "77eddf7886b47e4939d292d761a3ca5ce0227d54",
    },
    # published captures re-pinned through the chain
    "k12_published_capture_sha256":
        "c7600971a1746cd47d7925850a1b443f8d996105c43038072101dde32750258e",
    "k8_published_capture_sha256":
        "b6b4226fc346511888e9a25321a5cfa443757417135686c4723b1d9c88ad5dc6",
}

K9_DRIVER = ("scripts/verify-149th-kit12-second-host-"
             "one-hundred-fiftieth-host.py")
K148_DATA = "output/window-audit-data-148-kit3.json"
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
        print("usage: verify-150th-kit9-second-host-"
              "one-hundred-fifty-fourth-host.py <mirror-150th-kit9> "
              "<mirror-149th-kit12> <mirror-148th-kit8> "
              "<mirror-149th-kit3> <mirror-148th-kit3>")
        raise SystemExit(2)
    k9 = Path(sys.argv[1]).resolve()
    k12 = Path(sys.argv[2]).resolve()
    k8 = Path(sys.argv[3]).resolve()
    k149 = Path(sys.argv[4]).resolve()
    k148 = Path(sys.argv[5]).resolve()
    here = Path(__file__).resolve().parent.parent

    print("n11 154th host kit 3: second-host verification of the 150th")
    print("host kit 9 (n11 149th kit 12 second-host verification,")
    print("commit 0cdbb9a8), itself the SH verification of the 149th")
    print("kit 12 (1cfcc3d5), itself the SH verification of the 148th")
    print("kit 8 (ad7dc6f8), itself the SH verification of the 149th")
    print("kit 3 (0f4e1c30), itself the SH verification of the 148th")
    print("kit 3 (674a23c2), merge-aware closeout window (451ff71a,")
    print("23801146] structural audit, first merge-bearing window.")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = manifest_rel(here)
    payload = ["README.md",
               "scripts/verify-150th-kit9-second-host-"
               "one-hundred-fifty-fourth-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(here / p) == h for p, h in man.items()))

    # [1] 150th kit 9 mirror
    k9_files = ["MANIFEST-sha256", "README.md", K9_DRIVER,
                "output/second-host-verification.txt"]
    check("1.1 150th kit 9 mirror has 4 files",
          all((k9 / f).is_file() for f in k9_files), str(len(k9_files)))
    man9 = manifest_rel(k9)
    check("1.2 150th kit 9 manifest has 3 entries and matches",
          len(man9) == 3
          and all(sha256f(k9 / p) == h for p, h in man9.items()),
          f"{len(man9)} entries")
    check("1.3 150th kit 9 sha256 pins (README/driver/capture)",
          all(sha256f(k9 / p) == h
              for p, h in PIN["k9_manifest_sha256"].items()))
    check("1.4 150th kit 9 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k9 / p) == h
              for p, h in PIN["k9_git_blob"].items()))

    # [2] 149th kit 12 mirror (kit 9 driver input 1)
    k12_files = ["MANIFEST-sha256", "README.md",
                 "scripts/verify-148th-kit8-second-host-"
                 "one-hundred-forty-ninth-host.py",
                 "output/second-host-verification.txt"]
    check("2.1 149th kit 12 mirror has 4 files",
          all((k12 / f).is_file() for f in k12_files), str(len(k12_files)))
    man12 = manifest_rel(k12)
    check("2.2 149th kit 12 manifest has 3 entries and matches",
          len(man12) == 3
          and all(sha256f(k12 / p) == h for p, h in man12.items()),
          f"{len(man12)} entries")
    check("2.3 149th kit 12 sha256 pins (README/driver/capture)",
          all(sha256f(k12 / p) == h
              for p, h in PIN["k12_manifest_sha256"].items()))
    check("2.4 149th kit 12 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k12 / p) == h
              for p, h in PIN["k12_git_blob"].items()))

    # [3] 148th kit 8 mirror (kit 9 driver input 2)
    k8_files = ["MANIFEST-sha256", "README.md",
                "scripts/verify-149th-kit3-second-host-"
                "one-hundred-forty-eighth-host.py",
                "output/second-host-verification.txt"]
    check("3.1 148th kit 8 mirror has 4 files",
          all((k8 / f).is_file() for f in k8_files), str(len(k8_files)))
    man8 = manifest_rel(k8)
    check("3.2 148th kit 8 manifest has 3 entries and matches",
          len(man8) == 3
          and all(sha256f(k8 / p) == h for p, h in man8.items()),
          f"{len(man8)} entries")
    check("3.3 148th kit 8 sha256 pins (README/driver/capture)",
          all(sha256f(k8 / p) == h
              for p, h in PIN["k8_manifest_sha256"].items()))
    check("3.4 148th kit 8 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k8 / p) == h
              for p, h in PIN["k8_git_blob"].items()))

    # [4] 149th kit 3 mirror (kit 9 driver input 3)
    k149_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-148th-kit3-second-host-"
                  "one-hundred-forty-ninth-host.py",
                  "output/second-host-verification.txt",
                  "output/window-audit-data-149-kit3.json"]
    check("4.1 149th kit 3 mirror has 5 files",
          all((k149 / f).is_file() for f in k149_files),
          str(len(k149_files)))
    man149 = manifest_rel(k149)
    check("4.2 149th kit 3 manifest has 3 entries and matches",
          len(man149) == 3
          and all(sha256f(k149 / p) == h for p, h in man149.items()),
          f"{len(man149)} entries")
    check("4.3 149th kit 3 sha256 pins (README/driver/window-data + "
          "MANIFEST/capture non-entries)",
          all(sha256f(k149 / p) == h
              for p, h in PIN["k149_manifest_sha256"].items())
          and all(sha256f(k149 / p) == h
                  for p, h in PIN["k149_extra_sha256"].items()))
    check("4.4 149th kit 3 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k149 / p) == h
              for p, h in PIN["k149_git_blob"].items()))

    # [5] 148th kit 3 window-audit mirror (kit 9 driver input 4)
    k148_files = ["MANIFEST-sha256", "README.md",
                  "scripts/closeout-window-structural-audit-3-"
                  "one-hundred-forty-eighth-host.py",
                  "output/structural-audit.txt",
                  "output/window-audit-data-148-kit3.json"]
    check("5.1 148th kit 3 mirror has 5 files",
          all((k148 / f).is_file() for f in k148_files),
          str(len(k148_files)))
    man148 = manifest_rel(k148)
    check("5.2 148th kit 3 manifest has 3 entries and matches",
          len(man148) == 3
          and all(sha256f(k148 / p) == h for p, h in man148.items()),
          f"{len(man148)} entries")
    check("5.3 148th kit 3 sha256 pins (README/driver/window-data + "
          "MANIFEST/capture non-entries)",
          all(sha256f(k148 / p) == h
              for p, h in PIN["k148_manifest_sha256"].items())
          and all(sha256f(k148 / p) == h
                  for p, h in PIN["k148_extra_sha256"].items()))
    check("5.4 148th kit 3 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k148 / p) == h
              for p, h in PIN["k148_git_blob"].items()))

    # [6] live unchanged re-execution of the 150th kit 9 driver
    drv9 = k9 / K9_DRIVER
    rc1, out1 = run_driver4(drv9, k12, k8, k149, k148)
    rc2, out2 = run_driver4(drv9, k12, k8, k149, k148)
    check("6.1 unchanged 150th kit 9 driver rc=0 (run 1)", rc1 == 0,
          f"rc={rc1}")
    check("6.2 unchanged 150th kit 9 driver rc=0 (run 2)", rc2 == 0,
          f"rc={rc2}")
    check("6.3 determinism (run 1 == run 2)", out1 == out2)
    shipped = (k9 / "output" /
               "second-host-verification.txt").read_text()
    check("6.4 live run byte-identical with the 150th host's published "
          "capture", out1 == shipped,
          hashlib.sha256(out1.encode()).hexdigest()[:16] + "...")
    gates = gate_count(out1)
    check("6.5 live run reports ALL GATES PASS (28 gate lines)",
          gates == 28 and "ALL GATES PASS" in out1, f"{gates} gates")

    # [7] chain facts re-derived inside the live runs
    check("7.1 live run re-pins the 149th kit 12 published capture "
          "sha256 (its gate 5.4 detail)",
          PIN["k12_published_capture_sha256"][:16] in out1)
    check("7.2 148th kit 8 mirror capture sha256 equals the pin whose "
          "presence the live run's gate 5.6 checked",
          sha256f(k8 / "output" / "second-host-verification.txt")
          == PIN["k8_published_capture_sha256"]
          and "[5.6 " in out1 and "] PASS" in
          [l for l in out1.splitlines() if l.startswith("[5.6 ")][0])
    t = (k148 / K148_DATA).read_text()
    m = re.search(r'"additions":\s*(\d+)', t)
    check("7.3 148th kit 3 window-audit data first additions == 1247 "
          "(the kit 9 driver's internal T1 precondition)",
          m is not None and int(m.group(1)) == 1247,
          "additions=" + (m.group(1) if m else "none"))

    # [8] negative controls
    with tempfile.TemporaryDirectory() as td:
        # T1a: tampered 148th kit 8 mirror (README byte appended)
        t8dir = Path(td) / "t8"
        shutil.copytree(k8, t8dir)
        rp = t8dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcTa, outTa = run_driver4(drv9, k12, t8dir, k149, k148)
        fna = fail_names(outTa)
        check("8.T1a tampered 148th kit 8 mirror rejected by the "
              "unchanged 150th kit 9 driver (rc=1, exactly 10 gates: "
              "manifest, git-blob pin, internal live runs, "
              "byte-identity, gate count, ALL-GATES-PASS, kit 8 "
              "capture re-pin, all three internal-control "
              "contaminations)",
              rcTa == 1 and fna == T1A_FAILS
              and gate_lines(outTa) == 28,
              f"rc={rcTa} fails={fna} lines={gate_lines(outTa)}")

        # T1b: tampered 149th kit 12 mirror (README byte appended)
        t12dir = Path(td) / "t12"
        shutil.copytree(k12, t12dir)
        rp = t12dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcTb, outTb = run_driver4(drv9, t12dir, k8, k149, k148)
        fnb = fail_names(outTb)
        check("8.T1b tampered 149th kit 12 mirror rejected by the "
              "unchanged 150th kit 9 driver (rc=1, exactly 9 gates: "
              "manifest, git-blob pin, internal live runs, "
              "byte-identity, gate count, ALL-GATES-PASS, internal "
              "T1/T1b contamination, internal T3 wrong-pin "
              "self-check reads the tampered mirror)",
              rcTb == 1 and fnb == T1B_FAILS
              and gate_lines(outTb) == 28,
              f"rc={rcTb} fails={fnb} lines={gate_lines(outTb)}")

        # T2: tampered 150th kit 9 mirror detected by its own manifest
        t9dir = Path(td) / "t9"
        shutil.copytree(k9, t9dir)
        rp = t9dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcT2, outT2 = run_driver4(t9dir / K9_DRIVER, k12, k8, k149, k148)
        fn2 = fail_names(outT2)
        check("8.T2 tampered 150th kit 9 mirror detected by its own "
              "manifest check", rcT2 == 1 and fn2 == ["0.2"],
              f"rc={rcT2} fails={fn2}")

    # T3: fail-closed wrong-pin self-checks
    wrong = "0" * 64
    okA = sha256f(k9 / "README.md") == PIN["k9_manifest_sha256"]["README.md"]
    okB = sha256f(k9 / "README.md") == wrong
    okC = git_blob_sha1(k9 / "README.md") == PIN["k9_git_blob"]["README.md"]
    okD = git_blob_sha1(k9 / "README.md") == "0" * 40
    okE = all(sha256f(k8 / p) == h for p, h in man8.items())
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
