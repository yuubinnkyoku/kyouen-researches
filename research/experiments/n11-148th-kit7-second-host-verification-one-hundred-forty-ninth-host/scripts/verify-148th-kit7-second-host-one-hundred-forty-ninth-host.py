"""Second-host verification of the 148th host kit 7 (n11 149th kit 2
second-host verification, commit 7918a4fd), performed by the 149th host
(eleventh kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

The 148th host kit 7 re-verified the 149th host kit 2 (commit 4055f2a9),
itself the second-host verification of the 148th host kit 2 (commit
23801146), itself the second-host verification of the 147th host kit 3,
the structural closeout chain audit of the window (a630ca6c, 451ff71a]
(9 commits, 97 path-instances, addsSum 29830 / delsSum 17).

This kit re-verifies the 148th kit 7 itself on a second host:

- Mirror + unchanged re-run: the 148th kit 7 payload (4 files) was
  mirrored from main at the current head 37154dc8; its 3-entry
  MANIFEST-sha256 matched, and all 4 git blob sha1s equal the live
  main tree pins. The input mirrors (the 149th kit 2 payload, 5 files,
  3-entry manifest; the 148th kit 2 payload, 5 files, 3-entry
  manifest) were re-verified against their own manifests and pins.
- Live unchanged re-execution of the 148th kit 7 driver: rc=0 twice,
  byte-identical, and byte-identical with the 148th host's published
  capture (sha256
  42a51e4966ee002fead96004695aee0af7d9926c6f797e41013628da01293549),
  ALL GATES PASS (25 gate lines). Each run internally re-executes the
  unchanged 149th kit 2 driver twice (its determinism gate 3.1/3.2),
  which in turn re-runs the unchanged 148th kit 2 driver twice, which
  re-verifies the 147th kit 3 window facts, so the underlying
  cross-run determinism is exercised inside each run. The 148th kit 7
  capture is thereby reproduced byte-exactly by two independent hosts
  (the 148th host's own run and this re-verification), and the 149th
  kit 2 capture (64cec2e8...) by three (149th, 148th kit 7, this
  kit), making this host a fifth host in the 147th kit 3 window-audit
  verification chain (147th, 148th kit 2, 149th kit 2, 148th kit 7,
  and now this re-verification).
- Negative controls: T1 tamper propagation (this kit's own
  experiment, distinct from the 148th kit 7 driver's internal T1) - a
  single-character additions tamper (+1 on the first stats additions,
  1013 -> 1014) in the 148th kit 2 mirror's live-recol JSON is
  rejected by the unchanged 148th kit 7 driver with rc=1 on exactly
  seven gates (2.1/2.5/3.1/3.2/3.4/3.5/4.1): the tamper breaks the
  mirror's manifest check (2.1) and git blob pin (2.5), the internal
  unchanged 149th kit 2 driver runs then fail (3.1/3.2), so the
  byte-identity with the published 149th capture (3.4), the internal
  gate count (3.5) and the transitive re-pin (4.1) all fail closed;
  the two failing internal runs stay deterministic (3.3 PASS) and the
  driver's own internal tamper/self-check experiments (5.T1/6.T2/6.T3),
  which use fresh temporary copies, are unaffected. T2 - a tampered
  148th kit 7 mirror (README byte appended) is detected by its own
  manifest check (gate 0.2, rc=1). T3 - fail-closed wrong-pin
  self-checks: each wrong-pin variant fails the same check expression
  that produces the PASS results.

Checks:
  [0] own payload integrity
  [1] 148th kit 7 mirror: file count, manifest, sha256 pins, git blob
      pins
  [2] 149th kit 2 mirror (driver input 1): file count, manifest, git
      blob pins
  [3] 148th kit 2 mirror (driver input 2): file count, manifest, git
      blob pins
  [4] live unchanged re-execution of the 148th kit 7 driver: rc=0 x2,
      determinism, byte-identity with the published capture, gate
      count, transitive re-pin of the 149th kit 2 capture
  [5] T1/T2/T3 negative controls
  [6] summary and epistemic statement

Usage:
  python3 scripts/verify-148th-kit7-second-host-one-hundred-forty-ninth-host.py \
      <mirror-of-the-148th-kit-7-payload> \
      <mirror-of-the-149th-kit-2-payload> \
      <mirror-of-the-148th-kit-2-payload>

Offline; plain python3, no scipy needed.
"""

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

failures = []

PIN = {
    # 148th kit 7 payload (sha256 pins from its manifest; git blob pins
    # from the live main tree at 37154dc8)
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
    # 149th kit 2 payload (git blob pins from the live main tree)
    "k149_manifest_sha256": {
        "README.md":
            "ee61c9aa31de6cfca3b3833e7f0f18bca252eba9318d8f14620d5ffdcf873500",
        "scripts/verify-148th-kit2-second-host-one-hundred-forty-ninth-host.py":
            "b81c7fba51fd69ae65c663ce9ebc67139749c75a0dff8e08a3a399505a82c852",
        "output/live-recol-149-kit2.json":
            "de8357ceb19c39af4d2630544680ddce5926ec64ac8e1cfd54f1083661406718",
    },
    "k149_git_blob": {
        "MANIFEST-sha256": "3520e94859dff1c38ce18876adb87901c7537c7d",
        "README.md": "c6725748a607263dd40c47ccecffcf60fda5dcb2",
        "scripts/verify-148th-kit2-second-host-one-hundred-forty-ninth-host.py": "084603eddf77bda2f20879637b12d77e75801cb3",
        "output/second-host-verification.txt": "b5595f559f08761aebe910710c95b1f461d559d2",
        "output/live-recol-149-kit2.json": "35d7ca660b657d2569c46f7223e4df0e15cfa527",
    },
    # 148th kit 2 payload (git blob pins from the live main tree)
    "k148_manifest_sha256": {
        "README.md":
            "bbac458c4801e51c2644868fadb483cacbfb9ef35e499263b0d08c15cfcf1392",
        "scripts/verify-147th-kit3-second-host-one-hundred-forty-eighth-host.py":
            "a5d96879dddf536b04be4b6d7315cdbdc530cfdb535f1a4577b43997ee6a7dfb",
        "output/live-recol-148-kit2.json":
            "e0d8945dc5f76f528bb9b2aeef7346e7bf5f76b8e22840f2b63aa2be9159c947",
    },
    "k148_git_blob": {
        "MANIFEST-sha256": "737fd0cbd6b9b3302af6e74569ad8a962365fda0",
        "README.md": "127724ac3f0244127f49ff5ce3b7c70fff969012",
        "scripts/verify-147th-kit3-second-host-one-hundred-forty-eighth-host.py": "409eb79ba7058080153bff51226641a0c6f91fe0",
        "output/second-host-verification.txt": "cca22d24c0d9db849b524f5e0ca39293dcb71a81",
        "output/live-recol-148-kit2.json": "eccd5cd13397db032c7f56dd1d8508eb61641544",
    },
    "k149_published_capture_sha256":
        "64cec2e88c6afc4d2be116e450dc0d807f11e6955cf3cd94484f7072b9a1b15f",
}

# full git blob sha1s for the input mirrors (collected live)
GIT_BLOB_FULL = {
    "k149": {
        "MANIFEST-sha256": "3520e94859dff1c38ce18876adb87901c7537c7d",
        "README.md": "c6725748a607263dd40c47ccecffcf60fda5dcb2",
        "scripts/verify-148th-kit2-second-host-one-hundred-forty-ninth-host.py": "084603eddf77bda2f20879637b12d77e75801cb3",
        "output/second-host-verification.txt": "b5595f559f08761aebe910710c95b1f461d559d2",
        "output/live-recol-149-kit2.json": "35d7ca660b657d2569c46f7223e4df0e15cfa527",
    },
    "k148": {
        "MANIFEST-sha256": "737fd0cbd6b9b3302af6e74569ad8a962365fda0",
        "README.md": "127724ac3f0244127f49ff5ce3b7c70fff969012",
        "scripts/verify-147th-kit3-second-host-one-hundred-forty-eighth-host.py": "409eb79ba7058080153bff51226641a0c6f91fe0",
        "output/second-host-verification.txt": "cca22d24c0d9db849b524f5e0ca39293dcb71a81",
        "output/live-recol-148-kit2.json": "eccd5cd13397db032c7f56dd1d8508eb61641544",
    },
}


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


def manifest_ok(base):
    man = {}
    for line in (Path(base) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    ok = all(sha256f(Path(base) / p) == h for p, h in man.items())
    return ok, man


def run_driver(driver, arg1, arg2):
    r = subprocess.run([sys.executable, str(driver), str(arg1), str(arg2)],
                       capture_output=True, text=True, timeout=600)
    return r.returncode, r.stdout


def fail_names(stdout):
    return sorted(re.findall(r"^\[([0-9A-Za-z.]+)\s[^\]]*\]\sFAIL",
                             stdout, re.M))


def main():
    if len(sys.argv) != 4:
        print("usage: verify-148th-kit7-second-host-"
              "one-hundred-forty-ninth-host.py <mirror-148th-kit7> "
              "<mirror-149th-kit2> <mirror-148th-kit2>")
        raise SystemExit(2)
    k7 = Path(sys.argv[1]).resolve()
    k149 = Path(sys.argv[2]).resolve()
    k148 = Path(sys.argv[3]).resolve()
    here = Path(__file__).resolve().parent.parent

    print("n11 149th host kit 11: second-host verification of the 148th")
    print("host kit 7 (n11 149th kit 2 second-host verification, commit")
    print("7918a4fd), itself the SH verification of the 149th kit 2")
    print("(4055f2a9), itself the SH verification of the 148th kit 2")
    print("(23801146), itself the SH verification of the 147th kit 3")
    print("closeout window (a630ca6c, 451ff71a] structural audit.")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = {}
    for line in (here / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    payload = ["README.md",
               "scripts/verify-148th-kit7-second-host-"
               "one-hundred-forty-ninth-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(here / p) == man[p] for p in payload))

    # [1] 148th kit 7 mirror
    k7_files = ["MANIFEST-sha256", "README.md",
                "scripts/verify-149th-kit2-second-host-"
                "one-hundred-forty-eighth-host.py",
                "output/second-host-verification.txt"]
    check("1.1 148th kit 7 mirror has 4 files",
          all((k7 / f).is_file() for f in k7_files), str(len(k7_files)))
    ok7, man7 = manifest_ok(k7)
    check("1.2 148th kit 7 manifest has 3 entries and matches",
          ok7 and len(man7) == 3, f"{len(man7)} entries")
    check("1.3 148th kit 7 sha256 pins (README/driver/capture)",
          all(sha256f(k7 / p) == h
              for p, h in PIN["k7_manifest_sha256"].items()))
    check("1.4 148th kit 7 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k7 / p) == h
              for p, h in PIN["k7_git_blob"].items()))

    # [2] 149th kit 2 mirror (driver input 1)
    k149_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-148th-kit2-second-host-"
                  "one-hundred-forty-ninth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-149-kit2.json"]
    check("2.1 149th kit 2 mirror has 5 files",
          all((k149 / f).is_file() for f in k149_files), str(len(k149_files)))
    ok149, man149 = manifest_ok(k149)
    check("2.2 149th kit 2 manifest has 3 entries and matches",
          ok149 and len(man149) == 3, f"{len(man149)} entries")
    check("2.3 149th kit 2 manifest sha256 pins",
          all(man149.get(p) == h
              for p, h in PIN["k149_manifest_sha256"].items()))
    check("2.4 149th kit 2 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k149 / p) == h
              for p, h in GIT_BLOB_FULL["k149"].items()))

    # [3] 148th kit 2 mirror (driver input 2)
    k148_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-147th-kit3-second-host-"
                  "one-hundred-forty-eighth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-148-kit2.json"]
    check("3.1 148th kit 2 mirror has 5 files",
          all((k148 / f).is_file() for f in k148_files), str(len(k148_files)))
    ok148, man148 = manifest_ok(k148)
    check("3.2 148th kit 2 manifest has 3 entries and matches",
          ok148 and len(man148) == 3, f"{len(man148)} entries")
    check("3.3 148th kit 2 manifest sha256 pins",
          all(man148.get(p) == h
              for p, h in PIN["k148_manifest_sha256"].items()))
    check("3.4 148th kit 2 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k148 / p) == h
              for p, h in GIT_BLOB_FULL["k148"].items()))

    # [4] live unchanged re-execution of the 148th kit 7 driver
    drv7 = k7 / "scripts" / ("verify-149th-kit2-second-host-"
                             "one-hundred-forty-eighth-host.py")
    rc1, out1 = run_driver(drv7, k149, k148)
    rc2, out2 = run_driver(drv7, k149, k148)
    check("4.1 unchanged 148th kit 7 driver rc=0 (run 1)", rc1 == 0,
          f"rc={rc1}")
    check("4.2 unchanged 148th kit 7 driver rc=0 (run 2)", rc2 == 0,
          f"rc={rc2}")
    check("4.3 determinism (run 1 == run 2)", out1 == out2)
    shipped = (k7 / "output" / "second-host-verification.txt").read_text()
    check("4.4 live run byte-identical with the 148th host's published "
          "capture", out1 == shipped,
          hashlib.sha256(out1.encode()).hexdigest()[:16] + "...")
    gates = len(re.findall(r"^\[[0-9A-Za-z.]+[^\]]*\]\sPASS", out1, re.M))
    check("4.5 live run reports ALL GATES PASS (25 gate lines)",
          gates == 25 and "ALL GATES PASS" in out1, f"{gates} gates")
    check("4.6 live run re-pins the 149th kit 2 published capture sha256 "
          "(its gate 3.4)",
          PIN["k149_published_capture_sha256"][:16] in out1)

    # [5] negative controls
    with tempfile.TemporaryDirectory() as td:
        # T1: tamper propagation through the 148th kit 7 driver
        tdir = Path(td) / "t148"
        shutil.copytree(k148, tdir)
        jf = tdir / "output" / "live-recol-148-kit2.json"
        d = json.loads(jf.read_text())
        assert d["commits"][0]["stats"]["additions"] == 1013
        d["commits"][0]["stats"]["additions"] = 1014
        jf.write_text(json.dumps(d, indent=1, ensure_ascii=False))
        rcT1, outT1 = run_driver(drv7, k149, tdir)
        fn = fail_names(outT1)
        expect = ["2.1", "2.5", "3.1", "3.2", "3.4", "3.5", "4.1"]
        check("5.T1 tampered 148th live-recol rejected by the unchanged "
              "148th kit 7 driver (rc=1, exactly 7 gates: manifest, "
              "git-blob-pin, internal live runs, byte-identity, gate "
              "count, re-pin)",
              rcT1 == 1 and fn == expect, f"rc={rcT1} fails={fn}")

        # T2: tampered 148th kit 7 mirror detected by its own manifest
        t7dir = Path(td) / "t7"
        shutil.copytree(k7, t7dir)
        rp = t7dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcT2, outT2 = run_driver(t7dir / "scripts" /
                                 ("verify-149th-kit2-second-host-"
                                  "one-hundred-forty-eighth-host.py"),
                                 k149, k148)
        fn2 = fail_names(outT2)
        check("5.T2 tampered 148th kit 7 mirror detected by its own "
              "manifest check", rcT2 == 1 and "0.2" in fn2,
              f"rc={rcT2} fails={fn2}")

    # T3: fail-closed wrong-pin self-checks
    wrong = "0" * 64
    okA = sha256f(k7 / "README.md") == PIN["k7_manifest_sha256"]["README.md"]
    okB = sha256f(k7 / "README.md") == wrong
    okC = git_blob_sha1(k7 / "README.md") == PIN["k7_git_blob"]["README.md"]
    okD = git_blob_sha1(k7 / "README.md") == "0" * 40
    okE = manifest_ok(k7)[0]
    tpath = here / "MANIFEST-sha256"
    manT = dict(man)
    manT["README.md"] = wrong
    okF = all(sha256f(here / p) == h for p, h in manT.items())
    check("5.T3 fail-closed self-checks (wrong pins rejected)",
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
