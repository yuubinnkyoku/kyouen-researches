#!/usr/bin/env python3
"""Second-host verification of the 154th host kit 5 (the second-host
verification of the 151st host kit 1, the structural closeout chain audit
of the window (63976e47, 337bffb8] - the audit-10 create-then-repair pair),
performed by the 162nd host.

Audit-only. No game-theoretic measurement is made or claimed.

Chain: 162nd kit (this) -> 154th kit 5 (push 98fa6837) -> 151st kit 1
(the window (63976e47, 337bffb8] structural audit, 2 commits, fully
linear, create-then-repair pair) -> the 150th host kit 2 payload
(audit-10 window audit of (3db2b139, 63976e47]).

This kit re-verifies the 154th kit 5 itself on a second host:

- Mirror + pins: the 154th kit 5 payload (README, MANIFEST-sha256,
  driver, capture) plus its session log, and the 154th driver's own
  inputs (the 151st kit 1 payload mirror: MANIFEST, README, driver,
  structural-audit capture, window-audit data JSON, plus the 151st
  session log) were fetched fresh from main; every file is pinned by
  embedded sha256 and git blob sha1 constants.
- Live unchanged re-execution of the 154th kit 5 driver: rc=0 three
  times, byte-identical, and byte-identical with the 154th host's
  published capture (sha256
  c278db4c24c967f0dddede4c21c5ff952c7aca60cf0f6cb18bd07efc9bf4f3b6),
  19 gate lines, summary ALL GATES PASS. Inside that run the 151st
  kit 1 driver reproduces its own published capture byte-identically
  (e3c32803...), so the 151st kit 1 capture is reproduced by a third
  independent host lineage (151st -> 154th k5 -> this kit).
- Negative controls (each measured on this host before being pinned):
  T1 tampered 154th-kit-5 mirror README; T2 tampered 151st mirror
  README; T2b tampered 151st data JSON; T3 self-consistent 151st
  README+manifest tamper; T4 missing 151st mirror file; T5 usage
  error; plus fail-closed wrong-pin self-checks.

Usage:
  python3 verify-154th-kit5-second-host-one-hundred-sixty-second-host.py \
      <mirror154> <mirror151> <151st-session-log>

Offline; plain python3. The 154th driver spawns the 151st driver several
times per invocation (~0.06 s each); the whole driver runs in seconds.

Standard 11x11 empty board UNKNOWN; no verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner.
"""
import hashlib, shutil, subprocess, sys, tempfile
from pathlib import Path

# All pins below were computed on this host from the fresh main fetch
# (sha256sum / git blob sha1 of the exact fetched bytes); the 8-hex
# prefixes agree with the fetch banners and the 154th kit 5 knowledge
# entry. The capture sha256 also equals the value published in the 154th
# kit 5 README/MANIFEST.
PIN = {
    "k154_sha256": {
        "README.md":
            "937903ef7d2ccec2ff64e394d20a2740a3cbf03cede2046303e092526aa2a07f",
        "MANIFEST-sha256":
            "ed789e589f10c8fcc70126ea2e73b848ed697ce8fa7a2c29ea84b7ff8ed0acd7",
        "scripts/verify-151st-kit1-second-host-one-hundred-fifty-fourth-host.py":
            "1beb32cdcd5e8c79e2a41964eb6bd4690f7ee744195fb4afe8d176d0ded8ef1b",
        "output/second-host-verification.txt":
            "c278db4c24c967f0dddede4c21c5ff952c7aca60cf0f6cb18bd07efc9bf4f3b6",
        "session-log.md":
            "99abcc5220249d54b838e17b40e327d3cb6ddf250ee4825ced38f01597f48df9",
    },
    "k154_blob": {
        "README.md":
            "0f93dd2320a9aad87c033f43fe93ef47984d4203",
        "MANIFEST-sha256":
            "20763802c5229ef7ead1117e09de87ea8a9cdbf2",
        "scripts/verify-151st-kit1-second-host-one-hundred-fifty-fourth-host.py":
            "56657b9ff9252a627eb230ec51e43609681ef4cd",
        "output/second-host-verification.txt":
            "59a8adc5026ae862d5f0aa5d13c9114af2859503",
        "session-log.md":
            "52c8ebf1eeff0df3a5dbcc5d28df37a6ae44d900",
    },
}

K154_DRIVER = ("scripts/verify-151st-kit1-second-host-"
               "one-hundred-fifty-fourth-host.py")

failures = []

def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def git_blob_sha1(p):
    data = Path(p).read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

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

def gate_lines(stdout):
    return sum(1 for l in stdout.splitlines() if l.startswith("["))

def fail_names(stdout):
    return sorted(l[1:].split()[0] for l in stdout.splitlines()
                  if l.startswith("[") and "] FAIL" in l)

def run_154(driver, mirror151, log151):
    r = subprocess.run([sys.executable, str(driver),
                        str(mirror151), str(log151)],
                       capture_output=True, text=True, timeout=300)
    return r.returncode, r.stdout

def main():
    if len(sys.argv) != 4:
        print("usage: verify-154th-kit5-second-host-one-hundred-sixty-second-host.py "
              "<mirror154> <mirror151> <151st-session-log>")
        raise SystemExit(2)
    m154 = Path(sys.argv[1]).resolve()
    m151 = Path(sys.argv[2]).resolve()
    log151 = Path(sys.argv[3]).resolve()

    print("n11 162nd host: second-host verification of the 154th host")
    print("kit 5 (the second-host verification of the 151st host kit 1,")
    print("structural closeout chain audit of the window (63976e47,")
    print("337bffb8] - audit-10 create-then-repair pair). Audit-only; no")
    print("measurement; standard 11x11 empty board UNKNOWN; all rows")
    print("adoption-pending; verdict not consumed.")
    print()

    # [0] 154th kit 5 mirror intake
    layout154 = ["README.md", "MANIFEST-sha256", K154_DRIVER,
                 "output/second-host-verification.txt", "session-log.md"]
    check("0.1 mirror154 layout (5 files)",
          all((m154 / f).is_file() for f in layout154),
          str(sum(1 for f in layout154 if (m154 / f).is_file())) + "/5")
    man = manifest_rel(m154)
    check("0.2 mirror154 MANIFEST recompute (3 entries)",
          len(man) == 3 and all(sha256f(m154 / p) == h for p, h in man.items()),
          f"{len(man)} entries")
    pin154_ok = (sha256f(m154 / "output/second-host-verification.txt")
                 == PIN["k154_sha256"]["output/second-host-verification.txt"])
    check("0.3 embedded sha256 pin of the published capture "
          "(c278db4c...)", pin154_ok,
          sha256f(m154 / "output/second-host-verification.txt")[:16] + "...")
    blob_ok = all(git_blob_sha1(m154 / f) == h
                  for f, h in PIN["k154_blob"].items())
    check("0.4 embedded git blob sha1 pins of the mirror154 files "
          "(fetch-banner provenance)", blob_ok)

    # [1] 151st kit 1 mirror intake (the 154th driver's inputs,
    # independently re-pinned here from the fresh fetch)
    layout151 = ["MANIFEST-sha256", "README.md",
                 "scripts/closeout-window-structural-audit-11-one-hundred-fifty-first-host.py",
                 "output/structural-audit.txt",
                 "output/window-audit-data-151-kit1.json"]
    check("1.1 mirror151 layout (5 files)",
          all((m151 / f).is_file() for f in layout151),
          str(sum(1 for f in layout151 if (m151 / f).is_file())) + "/5")
    pin151_ok = (sha256f(m151 / "README.md") == "f5e1a1886bf996c132204fa5c6590acceeb13a9e9373dd3cb1bf14f17aac8418"
                 and sha256f(m151 / "scripts/closeout-window-structural-audit-11-one-hundred-fifty-first-host.py")
                     == "2377a4450f5f87f1701034f2a2a9c69fccd3fca7f0d0b7743b9bb0fb8590996c"
                 and sha256f(m151 / "output/window-audit-data-151-kit1.json")
                     == "bc3c05c8ea594dd650b9b5455c2dcdacc47e54b6f4c13a4bb569a625e2ad39e8"
                 and sha256f(m151 / "output/structural-audit.txt")
                     == "e3c3280352833d7a96a437cfa899e46213996633b253651ff846be0ea40fad88")
    check("1.2 embedded sha256 pins of the 151st payload (README/driver/"
          "data/capture)", pin151_ok)
    blob151_ok = (git_blob_sha1(m151 / "MANIFEST-sha256") == "4fe14b95fd6f9ac9a963e11885909ab0213af08e"
                  and git_blob_sha1(m151 / "README.md") == "598259e254042e721c29629a1a4b95d0469d80f8"
                  and git_blob_sha1(m151 / "scripts/closeout-window-structural-audit-11-one-hundred-fifty-first-host.py")
                      == "8e0456dca0e56b95042b5d6a486f6b4529132f88"
                  and git_blob_sha1(m151 / "output/structural-audit.txt") == "9c38ef24b135aaf56c6c19dbe3a20c70a691f1f3"
                  and git_blob_sha1(m151 / "output/window-audit-data-151-kit1.json") == "bb85d7b1d0da5e3b85b9e0fe72f4838a447ce3b6")
    check("1.3 embedded git blob sha1 pins of the 151st payload (5 files)",
          blob151_ok)
    check("1.4 151st session log sha256 pin",
          log151.is_file()
          and sha256f(log151) == "c051f26eaf0f73d2002b7cff82c592d9025cfd57bb98dd8b12dae0e5f731d2e3")

    # [2] live unchanged re-execution of the 154th kit 5 driver
    drv = m154 / K154_DRIVER
    rc1, out1 = run_154(drv, m151, log151)
    rc2, out2 = run_154(drv, m151, log151)
    rc3, out3 = run_154(drv, m151, log151)
    check("2.1 unchanged 154th kit 5 driver rc=0 (3 runs)",
          rc1 == 0 and rc2 == 0 and rc3 == 0,
          f"rc={rc1},{rc2},{rc3}")
    check("2.2 determinism (3 runs byte-identical)",
          out1 == out2 == out3)
    shipped = (m154 / "output" / "second-host-verification.txt").read_text()
    check("2.3 live run byte-identical with the 154th host's published "
          "capture", out1 == shipped,
          hashlib.sha256(out1.encode()).hexdigest()[:16] + "...")
    gl = gate_lines(out1)
    check("2.4 live run reports 19 gate lines and ALL GATES PASS",
          gl == 19 and "summary: ALL GATES PASS" in out1, f"{gl} gate lines")

    # [3] chain fact: the 151st kit 1 capture reproduced by a third
    # host lineage inside this run
    check("3.1 chain fact: the run's gate 3.4 detail carries the 151st "
          "capture sha prefix e3c3280352833d7a (151st kit 1 capture now "
          "reproduced by 3 independent host lineages)",
          "e3c3280352833d7a" in out1)

    # [4] negative controls (measured live, then pinned)
    with tempfile.TemporaryDirectory() as td:
        # T1: tampered mirror154 README -> the 154th driver's own
        # manifest check fails
        t1 = Path(td) / "t1"
        shutil.copytree(m154, t1)
        rp = t1 / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcT1, outT1 = run_154(t1 / K154_DRIVER, m151, log151)
        fn1 = fail_names(outT1)
        check("4.T1 tampered mirror154 README detected by the 154th "
              "driver's own manifest check (rc=1, exactly {0.2})",
              rcT1 == 1 and fn1 == ["0.2"], f"rc={rcT1} fails={fn1}")

        # T2: tampered mirror151 README (1 byte appended)
        t2 = Path(td) / "t2"
        shutil.copytree(m151, t2)
        rp = t2 / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        rcT2, outT2 = run_154(drv, t2, log151)
        fn2 = fail_names(outT2)
        check("4.T2 tampered mirror151 README rejected by the 154th "
              "driver's mirror-pin gates (rc=1, exactly "
              "{1.2,1.3,1.4,3.1,3.2,3.4,3.5,5.T2b,5.T3})",
              rcT2 == 1 and fn2 == ["1.2", "1.3", "1.4", "3.1", "3.2",
                                    "3.4", "3.5", "5.T2b", "5.T3"],
              f"rc={rcT2} fails={fn2}")

        # T2b: tampered mirror151 data JSON (adds_sum +1)
        t3 = Path(td) / "t3"
        shutil.copytree(m151, t3)
        dp = t3 / "output" / "window-audit-data-151-kit1.json"
        dt = dp.read_text()
        assert '"adds_sum": 3710' in dt
        dp.write_text(dt.replace('"adds_sum": 3710', '"adds_sum": 3711', 1))
        rcT2b, outT2b = run_154(drv, t3, log151)
        fn2b = fail_names(outT2b)
        check("4.T2b tampered mirror151 data JSON rejected (rc=1, exactly "
              "{1.2,1.3,1.4,3.1,3.2,3.4,3.5,4.2,5.T1})",
              rcT2b == 1 and fn2b == ["1.2", "1.3", "1.4", "3.1", "3.2",
                                      "3.4", "3.5", "4.2", "5.T1"],
              f"rc={rcT2b} fails={fn2b}")

        # T3: self-consistent tamper (mirror151 README changed AND its
        # MANIFEST entry re-pinned to the tampered file)
        t4 = Path(td) / "t4"
        shutil.copytree(m151, t4)
        rp = t4 / "README.md"
        rp.write_bytes(rp.read_bytes() + b"x")
        mp = t4 / "MANIFEST-sha256"
        mt = mp.read_text().replace(
            manifest_rel(m151).get("README.md", ""), sha256f(rp), 1)
        mp.write_text(mt)
        rcT3, outT3 = run_154(drv, t4, log151)
        fn3 = fail_names(outT3)
        check("4.T3 self-consistent mirror151 README+manifest tamper "
              "still rejected (rc=1, exactly {1.3,1.4,5.T3})",
              rcT3 == 1 and fn3 == ["1.3", "1.4", "5.T3"],
              f"rc={rcT3} fails={fn3}")

        # T4: missing mirror151 file
        t5 = Path(td) / "t5"
        shutil.copytree(m151, t5)
        (t5 / "output" / "structural-audit.txt").unlink()
        rcT4, outT4 = run_154(drv, t5, log151)
        fn4 = fail_names(outT4)
        check("4.T4 missing mirror151 capture file rejected (rc=1, "
              "fail-closed, no crash, exactly {1.1})",
              rcT4 == 1 and fn4 == ["1.1"], f"rc={rcT4} fails={fn4}")

    # T5: usage error
    r = subprocess.run([sys.executable, str(drv)], capture_output=True, text=True)
    check("4.T5 usage error (no arguments) -> rc=2", r.returncode == 2,
          f"rc={r.returncode}")

    # [5] fail-closed wrong-pin self-checks
    wrong = "0" * 64
    okA = sha256f(m154 / "output/second-host-verification.txt") == \
        PIN["k154_sha256"]["output/second-host-verification.txt"]
    okB = sha256f(m154 / "output/second-host-verification.txt") == wrong
    okC = sha256f(m151 / "README.md") == "f5e1a1886bf996c132204fa5c6590acceeb13a9e9373dd3cb1bf14f17aac8418"
    okD = sha256f(m151 / "README.md") == wrong
    okE = sha256f(log151) == "c051f26eaf0f73d2002b7cff82c592d9025cfd57bb98dd8b12dae0e5f731d2e3"
    okF = sha256f(log151) == wrong
    check("5.1 fail-closed wrong-pin self-checks (wrong pins rejected)",
          okA and not okB and okC and not okD and okE and not okF)

    print()
    if failures:
        print(f"summary: FAILURES: {len(failures)} ({', '.join(failures)})")
        raise SystemExit(1)
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of repository closeout-chain")
    print("structural audits; it performs no game-theoretic measurement")
    print("and makes no claim about any verdict.")


if __name__ == "__main__":
    main()
