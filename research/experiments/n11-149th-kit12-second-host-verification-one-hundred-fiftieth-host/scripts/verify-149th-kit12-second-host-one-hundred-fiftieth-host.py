"""Second-host verification of the 149th host kit 12 (n11 148th
kit 8 second-host verification, commit 1cfcc3d5), performed by
the 150th host (ninth kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kit 12 re-verified the 148th host kit 8 (commit
ad7dc6f8), itself the second-host verification of the 149th host
kit 3 (commit 0f4e1c30), itself the second-host verification of
the 148th host kit 3 (commit 674a23c2), the merge-aware
structural closeout chain audit of the window (451ff71a,
23801146] (14 commits, 68 path-instances, the first
merge-bearing window in the audit series).

This kit re-verifies the 149th kit 12 itself on a second host:

- Mirror + unchanged re-run: the 149th kit 12 payload (4 files)
  was mirrored from main; its 3-entry MANIFEST-sha256 matched,
  and all 4 git blob sha1s equal the live main tree pins. The
  input mirrors of the kit 12 driver (the 148th kit 8 payload,
  4 files; the 149th kit 3 payload, 5 files; the 148th kit 3
  payload, 5 files) were re-verified against their own manifests
  and live git blob pins.
- Live unchanged re-execution of the 149th kit 12 driver: rc=0
  twice, byte-identical, and byte-identical with the 149th host's
  published capture (sha256
  c7600971a1746cd47d7925850a1b443f8d996105c43038072101dde32750258e),
  ALL GATES PASS (23 gate lines). Each run internally re-executes
  the unchanged 148th kit 8 driver twice (its determinism gates),
  which in turn re-runs the unchanged 149th kit 3 driver twice,
  which re-runs the unchanged 148th kit 3 window audit facts, so
  the underlying cross-run determinism is exercised inside each
  run. The 149th kit 12 capture is thereby reproduced byte-exactly
  by two independent hosts (the 149th host's own run and this
  re-verification), the 148th kit 8 capture (b6b4226f...) by
  three, the 149th kit 3 capture (9808b402...) by four, the 148th
  kit 3 capture by five, making this host a sixth host in the
  148th kit 3 window-audit verification chain.
- Negative controls: T1 tamper propagation (this kit's own
  experiment, distinct from the kit 12 driver's internal T1) - a
  single-character additions tamper (+1 on the first stats
  additions, 1247 -> 1248) in the 148th kit 3 mirror's
  window-audit JSON is rejected by the unchanged kit 12 driver
  with rc=1 on exactly six gates (3.2/3.4/4.1/4.2/4.4/4.5), the
  driver then aborting fail-closed on its own internal-T1
  precondition assert (its negative-control section expects the
  untampered 1247), so its 5.* gates are never printed (20 gate
  lines). T1b: the same additions tamper in the 149th kit 3
  mirror's window-audit JSON is rejected with rc=1 on exactly
  eight gates (2.2/2.4/4.1/4.2/4.4/4.5/5.T1/5.T2, all 23 gate
  lines printed - the driver's own internal T1 and T2 experiments
  then also see the tampered input mirror, so their expected
  internal fail sets no longer match). T2: a tampered kit 12
  mirror (README byte appended) is detected by its own manifest
  check (gate 0.2, rc=1, the only failing gate). T3: fail-closed
  wrong-pin self-checks - each wrong-pin variant fails the same
  check expression that produces the PASS results.

Usage:
    verify-149th-kit12-second-host-one-hundred-fiftieth-host.py \
        <fresh-mirror-of-the-149th-kit-12-payload> \
        <fresh-mirror-of-the-148th-kit-8-payload> \
        <fresh-mirror-of-the-149th-kit-3-payload> \
        <fresh-mirror-of-the-148th-kit-3-payload>
"""

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PIN = {
    # 149th kit 12 payload (sha256 pins from its manifest; git blob
    # pins from the live main tree)
    "k12_manifest_sha256": {
        "README.md":
            "a30e6a0529fa89bf5bd13a4a73db1e0da94d9ea5b75c82df7472a6e10f8fedab",
        "scripts/verify-148th-kit8-second-host-one-hundred-forty-ninth-host.py":
            "951a4f3fdd10891ecd85ae536df2ca2a2ec0fa24acf05d6ae39eff6b0824f15f",
        "output/second-host-verification.txt":
            "c7600971a1746cd47d7925850a1b443f8d996105c43038072101dde32750258e",
    },
    "k12_git_blob": {
        "MANIFEST-sha256":
            "6d743aa277b75b06237018ff1e9ceb331687bd58",
        "README.md":
            "8b40a43f7a64db0de238572efc76e68a86d0a47c",
        "scripts/verify-148th-kit8-second-host-one-hundred-forty-ninth-host.py":
            "d01736e0cd6387d07bdde501ae90d2a95c542b3c",
        "output/second-host-verification.txt":
            "a5281ac7fb1dec36f4dea996d6ad07ebd6442318",
    },
    # 148th kit 8 payload (sha256 pins from its manifest; git blob
    # pins from the live main tree)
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
    # 149th kit 3 payload (sha256 pins from its manifest; git blob
    # pins from the live main tree)
    "k149_manifest_sha256": {
        "README.md":
            "5b9c7a440d391332a9bd0b8a9fdd86d2f7f5fcca5bfccd1bf54d90351479d1cc",
        "scripts/verify-148th-kit3-second-host-one-hundred-forty-ninth-host.py":
            "a881bf80984f6b27e92ee1a894b276ad2a48d01e01e681b2804b1e0dc24d8a6a",
        "output/window-audit-data-149-kit3.json":
            "d1bf75624dab59e481b3a9206803a6d5d02f4de85dffd2038b4ccf8e3fb3bba4",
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
    # 148th kit 3 payload (sha256 pins from its manifest; git blob
    # pins from the live main tree)
    "k148_manifest_sha256": {
        "README.md":
            "8f1b358f3f0843eb7f2ac6fb9eee47ae5787b212f94e89f10ed4f64bc371889f",
        "scripts/closeout-window-structural-audit-3-one-hundred-forty-eighth-host.py":
            "4b4d75d0acfb4276c6a0e01e0e608efbe267e2ec4637eaa61fc582e2e4e3cd67",
        "output/window-audit-data-148-kit3.json":
            "9af29c297ad9bd8e2b578bf332b8873f5690ead3a5076e08a6f7bf879ffe4fde",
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
    "k8_published_capture_sha256":
        "b6b4226fc346511888e9a25321a5cfa443757417135686c4723b1d9c88ad5dc6",
    "k12_published_capture_sha256":
        "c7600971a1746cd47d7925850a1b443f8d996105c43038072101dde32750258e",
}

failures = []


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


def run_driver3(driver, arg1, arg2, arg3):
    r = subprocess.run([sys.executable, str(driver), str(arg1), str(arg2),
                        str(arg3)], capture_output=True, text=True,
                       timeout=900)
    return r.returncode, r.stdout


def fail_names(stdout):
    return sorted(re.findall(r"^\[([0-9A-Za-z.]+)\s[^\]]*\]\sFAIL",
                             stdout, re.M))


def gate_lines(stdout):
    return len(re.findall(r"^\[[0-9A-Za-z.]+", stdout, re.M))


def tamper_additions(json_path):
    t = json_path.read_text()
    m = re.search(r'"additions":\s*(\d+)', t)
    old = int(m.group(1))
    assert old == 1247, old
    json_path.write_text(t[:m.start(1)] + str(old + 1) + t[m.end(1):])


def main():
    if len(sys.argv) != 5:
        print("usage: verify-149th-kit12-second-host-"
              "one-hundred-fiftieth-host.py <mirror-149th-kit12> "
              "<mirror-148th-kit8> <mirror-149th-kit3> "
              "<mirror-148th-kit3>")
        raise SystemExit(2)
    k12 = Path(sys.argv[1]).resolve()
    k8 = Path(sys.argv[2]).resolve()
    k149 = Path(sys.argv[3]).resolve()
    k148 = Path(sys.argv[4]).resolve()
    here = Path(__file__).resolve().parent.parent

    print("n11 150th host kit 9: second-host verification of the 149th")
    print("host kit 12 (n11 148th kit 8 second-host verification, commit")
    print("1cfcc3d5), itself the SH verification of the 148th kit 8")
    print("(ad7dc6f8), itself the SH verification of the 149th kit 3")
    print("(0f4e1c30), itself the SH verification of the 148th kit 3")
    print("(674a23c2), merge-aware closeout window (451ff71a, 23801146]")
    print("structural audit, first merge-bearing window of the series.")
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
               "scripts/verify-149th-kit12-second-host-"
               "one-hundred-fiftieth-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(here / p) == man[p] for p in payload))

    # [1] 149th kit 12 mirror (the verified kit)
    k12_files = ["MANIFEST-sha256", "README.md",
                 "scripts/verify-148th-kit8-second-host-"
                 "one-hundred-forty-ninth-host.py",
                 "output/second-host-verification.txt"]
    check("1.1 149th kit 12 mirror has 4 files",
          all((k12 / f).is_file() for f in k12_files), str(len(k12_files)))
    ok12, man12 = manifest_ok(k12)
    check("1.2 149th kit 12 manifest has 3 entries and matches",
          ok12 and len(man12) == 3, f"{len(man12)} entries")
    check("1.3 149th kit 12 sha256 pins (README/driver/capture)",
          all(man12.get(p) == h
              for p, h in PIN["k12_manifest_sha256"].items()))
    check("1.4 149th kit 12 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k12 / p) == h
              for p, h in PIN["k12_git_blob"].items()))

    # [2] 148th kit 8 mirror (kit 12 driver input 1)
    k8_files = ["MANIFEST-sha256", "README.md",
                "scripts/verify-149th-kit3-second-host-"
                "one-hundred-forty-eighth-host.py",
                "output/second-host-verification.txt"]
    check("2.1 148th kit 8 mirror has 4 files",
          all((k8 / f).is_file() for f in k8_files), str(len(k8_files)))
    ok8, man8 = manifest_ok(k8)
    check("2.2 148th kit 8 manifest has 3 entries and matches",
          ok8 and len(man8) == 3, f"{len(man8)} entries")
    check("2.3 148th kit 8 manifest sha256 pins",
          all(man8.get(p) == h
              for p, h in PIN["k8_manifest_sha256"].items()))
    check("2.4 148th kit 8 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k8 / p) == h
              for p, h in PIN["k8_git_blob"].items()))

    # [3] 149th kit 3 mirror (kit 12 driver input 2)
    k149_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-148th-kit3-second-host-"
                  "one-hundred-forty-ninth-host.py",
                  "output/second-host-verification.txt",
                  "output/window-audit-data-149-kit3.json"]
    check("3.1 149th kit 3 mirror has 5 files",
          all((k149 / f).is_file() for f in k149_files),
          str(len(k149_files)))
    ok149, man149 = manifest_ok(k149)
    check("3.2 149th kit 3 manifest has 3 entries and matches",
          ok149 and len(man149) == 3, f"{len(man149)} entries")
    check("3.3 149th kit 3 manifest sha256 pins",
          all(man149.get(p) == h
              for p, h in PIN["k149_manifest_sha256"].items()))
    check("3.4 149th kit 3 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k149 / p) == h
              for p, h in PIN["k149_git_blob"].items()))

    # [4] 148th kit 3 mirror (kit 12 driver input 3)
    k148_files = ["MANIFEST-sha256", "README.md",
                  "scripts/closeout-window-structural-audit-3-"
                  "one-hundred-forty-eighth-host.py",
                  "output/structural-audit.txt",
                  "output/window-audit-data-148-kit3.json"]
    check("4.1 148th kit 3 mirror has 5 files",
          all((k148 / f).is_file() for f in k148_files),
          str(len(k148_files)))
    ok148, man148 = manifest_ok(k148)
    check("4.2 148th kit 3 manifest has 3 entries and matches",
          ok148 and len(man148) == 3, f"{len(man148)} entries")
    check("4.3 148th kit 3 manifest sha256 pins",
          all(man148.get(p) == h
              for p, h in PIN["k148_manifest_sha256"].items()))
    check("4.4 148th kit 3 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k148 / p) == h
              for p, h in PIN["k148_git_blob"].items()))

    # [5] live unchanged re-execution of the 149th kit 12 driver
    drv12 = k12 / "scripts" / ("verify-148th-kit8-second-host-"
                               "one-hundred-forty-ninth-host.py")
    rc1, out1 = run_driver3(drv12, k8, k149, k148)
    rc2, out2 = run_driver3(drv12, k8, k149, k148)
    check("5.1 unchanged 149th kit 12 driver rc=0 (run 1)",
          rc1 == 0, f"rc={rc1}")
    check("5.2 unchanged 149th kit 12 driver rc=0 (run 2)",
          rc2 == 0, f"rc={rc2}")
    check("5.3 determinism (run 1 == run 2)", out1 == out2)
    check("5.4 live run byte-identical with the 149th host's "
          "published capture",
          sha256f(k12 / "output" / "second-host-verification.txt")
          == PIN["k12_published_capture_sha256"]
          and hashlib.sha256(out1.encode()).hexdigest()
          == PIN["k12_published_capture_sha256"],
          hashlib.sha256(out1.encode()).hexdigest()[:16] + "...")
    gates = len(re.findall(r"^\[[0-9A-Za-z.]+[^\]]*\]\sPASS", out1, re.M))
    check("5.5 live run reports ALL GATES PASS (23 gate lines)",
          gates == 23 and "summary: ALL GATES PASS" in out1,
          f"{gates} gates")
    check("5.6 live run re-pins the 148th kit 8 published capture "
          "sha256 (its gate 4.4)",
          PIN["k8_published_capture_sha256"][:16] in out1)

    # [6] negative controls
    with tempfile.TemporaryDirectory() as td:
        # T1: tamper propagation through the kit 12 driver (its
        # input 3, the 148th kit 3 mirror window-audit JSON)
        t148 = Path(td) / "t148"
        shutil.copytree(k148, t148)
        tamper_additions(t148 / "output" / "window-audit-data-148-kit3.json")
        rcT1, outT1 = run_driver3(drv12, k8, k149, t148)
        fn = fail_names(outT1)
        expect = ["3.2", "3.4", "4.1", "4.2", "4.4", "4.5"]
        check("6.T1 tampered 148th window-audit input mirror rejected "
              "by the unchanged kit 12 driver (rc=1, exactly 6 "
              "gates, then fail-closed abort before its 5.* gates; "
              "20 gate lines)",
              rcT1 == 1 and fn == expect and gate_lines(outT1) == 20
              and "summary: ALL GATES PASS" not in outT1,
              f"rc={rcT1} fails={fn} lines={gate_lines(outT1)}")

        # T1b: the same tamper in the kit 12 driver's input 2 (the
        # 149th kit 3 mirror window-audit JSON)
        t149 = Path(td) / "t149"
        shutil.copytree(k149, t149)
        tamper_additions(t149 / "output" / "window-audit-data-149-kit3.json")
        rcT1b, outT1b = run_driver3(drv12, k8, t149, k148)
        fnb = fail_names(outT1b)
        expectb = ["2.2", "2.4", "4.1", "4.2", "4.4", "4.5",
                   "5.T1", "5.T2"]
        check("6.T1b tampered 149th window-audit input mirror rejected "
              "by the unchanged kit 12 driver (rc=1, exactly 8 "
              "gates incl. its own 5.T1/5.T2; 23 gate lines)",
              rcT1b == 1 and fnb == expectb
              and gate_lines(outT1b) == 23,
              f"rc={rcT1b} fails={fnb} lines={gate_lines(outT1b)}")

        # T2: tampered kit 12 mirror detected by its own manifest
        t12dir = Path(td) / "t12"
        shutil.copytree(k12, t12dir)
        rp = t12dir / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcT2, outT2 = run_driver3(t12dir / "scripts" /
                                  ("verify-148th-kit8-second-host-"
                                   "one-hundred-forty-ninth-host.py"),
                                  k8, k149, k148)
        fn2 = fail_names(outT2)
        check("6.T2 tampered 149th kit 12 mirror detected by its own "
              "manifest check", rcT2 == 1 and fn2 == ["0.2"],
              f"rc={rcT2} fails={fn2}")

    # T3: fail-closed wrong-pin self-checks
    wrong = "0" * 64
    okA = sha256f(k12 / "README.md") == PIN["k12_manifest_sha256"]["README.md"]
    okB = sha256f(k12 / "README.md") == wrong
    okC = git_blob_sha1(k12 / "README.md") == PIN["k12_git_blob"]["README.md"]
    okD = git_blob_sha1(k12 / "README.md") == "0" * 40
    okE = manifest_ok(k12)[0]
    manT = dict(man)
    manT["README.md"] = wrong
    okF = all(sha256f(here / p) == h for p, h in manT.items())
    check("6.T3 fail-closed self-checks (wrong pins rejected)",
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
