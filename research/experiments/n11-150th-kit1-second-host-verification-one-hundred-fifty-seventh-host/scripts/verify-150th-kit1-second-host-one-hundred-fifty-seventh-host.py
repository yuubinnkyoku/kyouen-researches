"""Offline second-host verification of the n11 150th host kit 1
(second-host verification of the 148th host kit 6, published at
commit 63976e47 as the create-then-repair pair 5ec13ec2 + 7696dafb;
the 148th kit 6 is itself the second-host verification of the
149th host kit 1, itself the second-host verification of the
147th host kit 2, itself the second-host verification of the
repaired 139th host kit 1,
research/experiments/n11-w3q-spectrum-second-host-one-hundred-
thirty-ninth-host, knowledge items K1716/K1717, payload repair
commit 105e91b0), performed by the 157th host as the second kit
of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 150th host kit 1 closed the 148th kits 6-10 second-host gap
(kits 7-10 by the 149th host kits 11-14) by re-running the
148th kit 6 driver, which re-executes scipy/HiGHS MIP re-solves
through three nested driver generations. This kit re-verifies
the 150th kit 1 itself on a second host:

  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 150th kit 1 mirror: 4 files, its 3-entry manifest all
      matching, README/driver/capture/manifest sha256 pins, all
      4 git blob sha1 pins
  [2] the four input mirrors re-derived against the PIN_*
      constants embedded in the unchanged 150th kit 1 driver
      source: the 148th kit 6 payload (4 files, 3-entry
      manifest, sha256 + git-blob pins), the 149th kit 1
      payload (4 files, 2-entry manifest, sha256 + git-blob
      pins), the repaired 139th kit (33 files, 31-entry
      manifest, manifest pins), the 147th kit 2 payload
      (8 files, 6-entry manifest, manifest/driver/capture pins)
  [3] live unchanged re-execution of the 150th kit 1 driver,
      twice: rc=0 both, byte-identical, and byte-identical with
      the 150th host's published capture (sha256
      49dac98c26f7cbe4fe362d9757ce73d507476d1ebbabbd4b988c4e2fbd663abb),
      22 gate lines ALL PASS. One run internally re-executes
      the unchanged 148th kit 6 driver twice (one live plus the
      5.T1 tamper control), each 148th-driver run re-executing
      the unchanged 149th kit 1 driver twice (live + tamper),
      each 149th-driver live run re-executing the unchanged
      147th kit 2 driver three times, each of those re-executing
      the unchanged 139th driver three times with scipy/HiGHS
      MIP re-solves
  [4] chain facts re-derived: the live output carries the 148th
      kit 6 capture prefix (ece8dee4...) in its gate 3.2 detail;
      the 149th kit 1 published capture (02b0dc29...) and the
      147th kit 2 published capture (7ccf3372...) re-derived from
      the mirrors, with the 139th post-repair capture (18b25a79...)
      transitively pinned inside the byte-identical 147th capture
  [5] negative controls, measured on this host before pinning:
      T1 a tampered 150th kit 1 mirror (README byte appended)
      detected by the same manifest recompute expression the
      driver uses for its gate 0.2 (direct-expression control:
      the live variant would cost a full ~230 s nested-chain
      run, a disclosed design judgment); T2 a tampered 148th
      kit 6 mirror (README byte appended) detected by the same
      manifest + README-pin expressions the driver uses for its
      gates 1.2/1.3 (direct-expression control, same
      disclosure); T2b a tampered 149th kit 1 driver (syntax
      error appended, the same rewrite as the 150th driver's
      own T1) rejected live with rc=1 on exactly gates
      2.1/2.2/3.1/3.2/3.3 (the tampered driver fails at parse,
      so the nested spawns abort in milliseconds); T3
      fail-closed wrong-pin self-checks
  [6] summary and epistemic statement

Usage (scipy/HiGHS needed, via the bundled data-analysis
environment):
  . /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-150th-kit1-second-host-one-hundred-fifty-seventh-host.py \
      <mirror-of-150th-kit1> <mirror-of-148th-kit6> \
      <mirror-of-149th-kit1> <mirror-of-repaired-139th-kit> \
      <mirror-of-147th-kit2-payload>

All five mirrors must be fetched fresh from main (connector
get_file_contents, recursive; keep the directory layout, the
150th kit 1 driver resolves its own kit dir from its own script
path); this driver is offline. One live run of the 150th kit 1
driver takes ~230 s on this host class (python 3.12.14,
scipy 1.16.2, the same class as the 147th/148th/149th/150th
hosts), so this driver takes ~8 minutes (two clean runs plus
one cheap tamper run); run it detached and poll.
"""

import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

PINS = {
    # 150th host kit 1 (the target, mirrored from main, commit 63976e47)
    "k150_readme_sha256":
        "daa5de611ff71365a9f6cfcacbfd1a871d4832734863683c041349eff7b828e0",
    "k150_readme_blob":
        "1dcda96be049dbac46045bec75eb572f920c6579",
    "k150_manifest_sha256":
        "c87269ba12a42d5b6250889a4d989bc883a97996f86f88d01884b91830d97684",
    "k150_manifest_blob":
        "3ba9712d06039734129202a247bcce6e0405459a",
    "k150_driver_sha256":
        "7564e876469d2d593cecf1dac777620c1e20ce046e05f2b931e6a92537a4561d",
    "k150_driver_blob":
        "f4d51740ecc32a1f753373011bf8abc3d7523f89",
    "k150_capture_sha256":
        "49dac98c26f7cbe4fe362d9757ce73d507476d1ebbabbd4b988c4e2fbd663abb",
    "k150_capture_blob":
        "c080bca6700f3542fa88458b381476d7ad0fef50",
    # chain pins embedded in the unchanged 150th kit 1 driver source
    "k148_6_capture_sha256":
        "ece8dee4baba2ef2bc383eee9e22b266297c025714abf0ed0e60be1d8c2d4281",
    "k149_1_capture_sha256":
        "02b0dc2989644cbcc17ee865951872c76c6044eb08ba695df59b915a2c192639",
    "k147_published_capture_sha256":
        "7ccf3372185ee60c8a2408d83b09a0cc491809e0826b2c97458295de9ee67ae8",
    "k139_post_repair_capture_sha256":
        "18b25a79c8848cd0f544731821290264f4adcbd743ec70eda822a26b81039ce6",
}

K150_DRIVER = ("scripts/verify-148th-kit6-second-host-"
               "one-hundred-fiftieth-host.py")
K149_DRIVER = ("scripts/verify-147th-kit2-second-host-"
               "one-hundred-forty-ninth-host.py")

# measured live on this host before pinning (fail set of the
# syntax-tampered 149th-driver control: the tampered driver fails
# its own parse, so the nested 148th-driver run aborts in
# milliseconds and every layer that depends on it fails closed)
T2B_EXPECTED_FAILS = ["2.1", "2.2", "3.1", "3.2", "3.3"]

failures = []


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def blobsha(p):
    data = Path(p).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def manifest_of(d):
    man = {}
    for line in (Path(d) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    return man


def kit_payloads(d):
    out = {}
    for p in sorted(Path(d).rglob("*")):
        if p.is_file() and p.name != "MANIFEST-sha256":
            out[str(p.relative_to(d))] = sha256f(p)
    return out


def gate_ids_of(text):
    return sorted(l.split("]")[0][1:].split()[0]
                  for l in text.splitlines()
                  if l.startswith("[") and "] FAIL" in l)


def check(name, ok, detail=""):
    global failures
    line = "[" + name + "] " + ("PASS" if ok else "FAIL")
    if detail:
        line += "  " + detail
    print(line)
    if not ok:
        failures.append(name)


def main():
    if len(sys.argv) != 6:
        print("usage: verify-150th-kit1-second-host-"
              "one-hundred-fifty-seventh-host.py <mirror-of-150th-kit1>"
              " <mirror-of-148th-kit6> <mirror-of-149th-kit1>"
              " <mirror-of-repaired-139th-kit>"
              " <mirror-of-147th-kit2-payload>")
        return 2
    m150 = Path(sys.argv[1]).resolve()
    m148 = Path(sys.argv[2]).resolve()
    m149 = Path(sys.argv[3]).resolve()
    m139 = Path(sys.argv[4]).resolve()
    m147 = Path(sys.argv[5]).resolve()
    print("n11 157th host kit 2: second-host verification of the 150th")
    print("host kit 1 (second-host verification of the 148th host kit 6,")
    print("the create-then-repair pair 5ec13ec2 + 7696dafb, itself the")
    print("second-host verification of the 149th host kit 1, itself the")
    print("second-host verification of the 147th host kit 2, 139th kit 1")
    print("w3q-both-sides-spectrum-20261206 K1716/K1717, after the repair")
    print("commit 105e91b0; published at commit 63976e47)")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] this kit's own payload integrity
    man0 = manifest_of(KIT)
    actual0 = kit_payloads(KIT)
    check("0.1 own manifest covers exactly the payload files",
          set(man0) == set(actual0), f"{len(man0)} entries")
    check("0.2 own manifest sha256 all match",
          all(man0.get(p) == h for p, h in actual0.items()))

    # [1] the 150th kit 1 mirror
    files150 = [p for p in sorted(m150.rglob("*")) if p.is_file()]
    check("1.1 150th kit 1 mirror has 4 files", len(files150) == 4,
          f"{len(files150)}")
    man150 = manifest_of(m150)
    check("1.2 150th kit 1 manifest has 3 entries and all match",
          len(man150) == 3
          and all(sha256f(m150 / p) == h for p, h in man150.items()),
          f"{len(man150)} entries")
    check("1.3 150th kit 1 README sha256 pin",
          sha256f(m150 / "README.md") == PINS["k150_readme_sha256"])
    check("1.4 150th kit 1 driver sha256 pin",
          sha256f(m150 / K150_DRIVER) == PINS["k150_driver_sha256"])
    cap = m150 / "output" / "second-host-verification.txt"
    check("1.5 150th kit 1 published capture present and pinned",
          cap.is_file()
          and sha256f(cap) == PINS["k150_capture_sha256"])
    check("1.6 150th kit 1 manifest sha256 + git blob sha1 pins",
          sha256f(m150 / "MANIFEST-sha256") == PINS["k150_manifest_sha256"]
          and blobsha(m150 / "MANIFEST-sha256")
          == PINS["k150_manifest_blob"])
    blobs150 = {"README.md": PINS["k150_readme_blob"],
                K150_DRIVER: PINS["k150_driver_blob"],
                "output/second-host-verification.txt":
                    PINS["k150_capture_blob"]}
    badb = [p for p, b in blobs150.items() if blobsha(m150 / p) != b]
    check("1.7 all 4 mirror git blob sha1 pins", not badb, str(badb))

    # [2] the four input mirrors, re-derived against the PIN_*
    #     constants embedded in the unchanged 150th driver source
    src = (m150 / K150_DRIVER).read_text()
    check("2.1 the 150th driver source pins the 148th kit 6 and 149th "
          "kit 1 capture sha256 constants",
          PINS["k148_6_capture_sha256"] in src
          and PINS["k149_1_capture_sha256"] in src)
    man148 = manifest_of(m148)
    nfiles148 = len([p for p in sorted(m148.rglob("*")) if p.is_file()])
    check("2.2 148th kit 6 mirror: 4 files, 3-entry manifest, sha256 "
          "equal to the 150th driver's embedded pins",
          nfiles148 == 4 and len(man148) == 3
          and all(sha256f(m148 / p) == h for p, h in man148.items())
          and sha256f(m148 / "README.md")
          == "00a1240dee0bd54d44787fd3048518da074787980a57effe57f9ad085f4dc6db"
          and sha256f(m148 / "MANIFEST-sha256")
          == "520e18f426c9ccc7ef5797b599ffccb7a1a05b003c8936d728b0356f10de6623"
          and sha256f(m148 / "scripts/verify-149th-kit1-second-host-"
                          "one-hundred-forty-eighth-host.py")
          == "5fe2dcef208dc2a5292e7c1d23fb605a8818b3a31d35f6c09fd4510a217aca01"
          and sha256f(m148 / "output" / "second-host-verification.txt")
          == PINS["k148_6_capture_sha256"],
          f"{nfiles148} files, {len(man148)} entries")
    man149 = manifest_of(m149)
    nfiles149 = len([p for p in sorted(m149.rglob("*")) if p.is_file()])
    check("2.3 149th kit 1 mirror: 4 files, 2-entry manifest, sha256 "
          "equal to the 150th driver's embedded pins",
          nfiles149 == 4 and len(man149) == 2
          and all(sha256f(m149 / p) == h for p, h in man149.items())
          and sha256f(m149 / "README.md")
          == "e7b068399a0098a4e34e1e128062425b1be2b500bff7fe338847d97b0ee147a2"
          and sha256f(m149 / "MANIFEST-sha256")
          == "01af5e07f31b5e0942ec6397b1a77df35ec143ee2227a3c3eba8117c20c77256"
          and sha256f(m149 / K149_DRIVER)
          == "38f8891a3cbf01e21a2fab1ab3290c1f0d93d0d376f1e8a1c6db4ed7f80491a4"
          and sha256f(m149 / "output" / "second-host-verification.txt")
          == PINS["k149_1_capture_sha256"],
          f"{nfiles149} files, {len(man149)} entries")
    man139 = manifest_of(m139)
    nfiles139 = len([p for p in sorted(m139.rglob("*")) if p.is_file()])
    check("2.4 139th kit mirror: 33 files, 31-entry manifest, manifest "
          "sha256 + git blob sha1 pins",
          nfiles139 == 33 and len(man139) == 31
          and all((m139 / p).is_file() and sha256f(m139 / p) == h
                  for p, h in man139.items())
          and sha256f(m139 / "MANIFEST-sha256")
          == "af37ee00d26c0835ecd6f1f31c1af0cfd0fdb00b5a14c517f501cca9003b5631"
          and blobsha(m139 / "MANIFEST-sha256")
          == "9241f77c482c508aec0f5c2443bcee54b6866096",
          f"{nfiles139} files, {len(man139)} entries")
    man147 = manifest_of(m147)
    nfiles147 = len([p for p in sorted(m147.rglob("*")) if p.is_file()])
    check("2.5 147th kit 2 payload: 8 files, 6-entry manifest, "
          "manifest/driver/capture pins",
          nfiles147 == 8 and len(man147) == 6
          and all((m147 / p).is_file() and sha256f(m147 / p) == h
                  for p, h in man147.items())
          and sha256f(m147 / "MANIFEST-sha256")
          == "ef6e45f8b5a7a068d947aee5c69b2334c6d85daa5c5c16f04b8cb039e7dbe4df"
          and sha256f(m147 / "scripts/verify-139th-kit1-second-host-"
                          "one-hundred-forty-seventh-host.py")
          == "edde362ce9247c8f2e07a1518cba9d605dd211bc6956797d5c3bd26bc7567075"
          and sha256f(m147 / "output" / "second-host-verification.txt")
          == PINS["k147_published_capture_sha256"],
          f"{nfiles147} files, {len(man147)} entries")

    # [3] live unchanged re-execution of the 150th kit 1 driver, twice
    runs = []
    for i in (1, 2):
        r = subprocess.run(
            [sys.executable, str(m150 / K150_DRIVER),
             str(m148), str(m149), str(m139), str(m147)],
            capture_output=True, text=True)
        runs.append(r)
        check(f"3.{i} unchanged 150th kit 1 driver rc=0 (run {i})",
              r.returncode == 0, f"rc={r.returncode}")
    check("3.3 determinism (run 1 == run 2)",
          runs[0].stdout == runs[1].stdout)
    check("3.4 live run byte-identical with the 150th host's published "
          "capture",
          runs[0].stdout == cap.read_text(),
          PINS["k150_capture_sha256"][:16] + "...")
    ngates = sum(1 for l in runs[0].stdout.splitlines()
                 if l.startswith("[") and "] PASS" in l)
    check("3.5 live run reports ALL GATES PASS (22 gate lines)",
          "summary: ALL GATES PASS" in runs[0].stdout and ngates == 22,
          f"{ngates} gates")

    # [4] chain facts re-derived
    live = runs[0].stdout
    check("4.1 live output carries the 148th kit 6 capture prefix "
          "(its gate 3.2 detail)",
          PINS["k148_6_capture_sha256"][:16] in live)
    check("4.2 the 149th kit 1 and 147th kit 2 published captures "
          "re-derived from the mirrors (the 139th post-repair capture "
          "18b25a79... stays transitively pinned inside the "
          "byte-identical 147th capture)",
          sha256f(m149 / "output" / "second-host-verification.txt")
          == PINS["k149_1_capture_sha256"]
          and sha256f(m147 / "output" / "second-host-verification.txt")
          == PINS["k147_published_capture_sha256"])

    # [5] negative controls (fail sets measured live on this host first)
    # T1: a tampered 150th kit 1 mirror README is detected by the same
    #     manifest recompute expression the driver uses for gate 0.2
    #     (direct-expression control, disclosed: the live variant
    #     would cost a full ~230 s nested-chain run)
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m150"
        shutil.copytree(m150, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        bad = [p for p, h in manifest_of(tam).items()
               if sha256f(tam / p) != h]
        check("5.T1 tampered 150th kit 1 mirror detected by the "
              "manifest recompute expression (gate 0.2 layer)",
              bool(bad) and "README.md" in bad, str(bad))
    # T2: a tampered 148th kit 6 mirror README is detected by the same
    #     manifest + README-pin expressions the driver uses for its
    #     gates 1.2/1.3 (direct-expression control, same disclosure)
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m148"
        shutil.copytree(m148, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        bad = [p for p, h in manifest_of(tam).items()
               if sha256f(tam / p) != h]
        pinok = (sha256f(tam / "README.md")
                 == "00a1240dee0bd54d44787fd3048518da074787980a57effe57f9ad085f4dc6db")
        check("5.T2 tampered 148th kit 6 mirror detected by the "
              "manifest recompute and README-pin expressions "
              "(gates 1.2/1.3 layer)",
              bool(bad) and "README.md" in bad and not pinok, str(bad))
    # T2b: a tampered 149th kit 1 driver (syntax error appended, the
    #      same rewrite as the 150th driver's own T1) must be rejected
    #      by the unchanged 150th driver live, failing closed across
    #      the mirror-pin, subprocess-rc, byte-identity and gate-count
    #      layers (the nested spawns abort at parse in milliseconds)
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m149"
        shutil.copytree(m149, tam)
        f = tam / K149_DRIVER
        f.write_text(f.read_text() + "\nthis is ( a syntax error\n")
        r = subprocess.run(
            [sys.executable, str(m150 / K150_DRIVER),
             str(m148), str(tam), str(m139), str(m147)],
            capture_output=True, text=True)
        fails = gate_ids_of(r.stdout)
        check("5.T2b tampered 149th kit 1 driver rejected live "
              "(rc=1, exactly gates 2.1/2.2/3.1/3.2/3.3)",
              r.returncode == 1 and fails == T2B_EXPECTED_FAILS,
              f"rc={r.returncode} fails={fails}")
    # T3: fail-closed self-checks - each wrong-pin variant must fail
    #     the same check expression that produces the PASS results above
    t3ok = (sha256f(m150 / "README.md") != "0" * 64
            and blobsha(m150 / "README.md") != "0" * 40
            and sha256f(cap) != "0" * 64
            and blobsha(m139 / "MANIFEST-sha256") != "f" * 40
            and sha256f(m147 / "output" / "second-host-verification.txt")
            != "0" * 64)
    check("5.T3 fail-closed self-checks (wrong pins rejected)", t3ok)

    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                         else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a W(3,q) incidence-counting and")
    print("ILP-feasibility experiment, the payload repair of its publishing")
    print("kit, and the nested second-host verifications of that repair;")
    print("it performs no game-theoretic measurement and makes no claim")
    print("about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
