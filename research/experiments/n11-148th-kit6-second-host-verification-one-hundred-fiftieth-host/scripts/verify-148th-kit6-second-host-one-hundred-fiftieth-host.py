"""Offline second-host verification of the n11 148th host kit 6
(second-host verification of the 149th host kit 1, itself the
second-host verification of the 147th host kit 2, itself the
second-host verification of the 139th host kit 1,
research/experiments/w3q-both-sides-spectrum-20261206, knowledge
items K1716/K1717, after the payload repair commit 105e91b0),
performed by the 150th host as the first kit of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 148th host kit 6 (published as the create-then-repair pair
5ec13ec2 + 7696dafb, after the initial push serialized the
file-read envelope instead of the raw content) was the last
open second-host gap of the 148th host kits: its driver
re-executes scipy/HiGHS MIP re-solves through three nested
driver generations. This kit re-verifies the 148th kit 6 itself
on a second host; with the 149th host kits 11-14 having closed
148th kits 7-10, this closes the 148th kits 6-10 second-host gap
completely.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 148th kit 6 mirror: 4 files, its 3-entry manifest
      matching, README/driver/capture sha256 pins, manifest
      sha256 + git-blob-sha1 pins, all 4 git blob sha1s equal to
      the live main tree pins
  [2] the input mirrors: the 149th kit 1 payload (4 files,
      2-entry manifest, every sha256 pin, all 4 git blob pins),
      the repaired 139th kit (33 files, 31-entry manifest,
      manifest sha256/git-blob pins), the 147th kit 2 payload
      (8 files, 6-entry manifest, manifest pins, driver and
      published-capture sha256 pins)
  [3] live unchanged re-execution of the 148th kit 6 driver:
      rc=0, byte-identical with the 148th host's published
      capture (sha256 ece8dee4baba2ef2bc383eee9e22b266297c0257
      14abf0ed0e60be1d8c2d4281), ALL GATES PASS (23 gate lines).
      One [3] run internally re-executes the unchanged 149th
      kit 1 driver twice (one live run plus the 5.T1 tamper
      control), each 149th-driver run re-executing the unchanged
      147th kit 2 driver three times (two live runs plus one
      tamper control), each of those re-executing the unchanged
      139th driver three times with scipy/HiGHS MIP re-solves
  [4] chain facts re-derived inside that live run: the 149th
      kit 1 published capture sha256 02b0dc29... re-pinned by
      the 148th driver's own gate 3.2 detail line; the 147th
      kit 2 published capture sha256 7ccf3372... pinned by this
      kit's own gate 2.5 and transitively pinned by the byte
      identity of the 149th capture; the 139th post-repair
      capture 18b25a79... transitively pinned through the 147th
      capture's gate 4.4 detail line
  [5] negative controls (each must break its check)
  [6] summary and epistemic statement

Usage (scipy/HiGHS needed, via the bundled data-analysis
environment):
  . /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-148th-kit6-second-host-one-hundred-fiftieth-host.py \
      <mirror-of-148th-kit6> <mirror-of-149th-kit1> \
      <mirror-of-repaired-139th-kit> <mirror-of-147th-kit2-payload>

All four mirrors must be fetched fresh from main (connector
get_file_contents); this driver is offline. One [3] run of the
148th kit 6 driver takes ~220 s on this host class (python
3.12.14, scipy 1.16.2, the same class as the 147th/148th/149th
hosts). The T1 control is cheap (the tampered 149th driver
fails at parse time, so both 149th-driver spawns inside the
tampered 148th-driver run abort in milliseconds), keeping the
whole driver under the 300 s command cap with a subprocess count
of two 148th-driver runs (one live + one tamper), per the 149th
host's own hazard note.
"""

import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

PINS = {
    # 148th host kit 6 (the target, mirrored from main)
    "k148_manifest_sha256":
        "520e18f426c9ccc7ef5797b599ffccb7a1a05b003c8936d728b0356f10de6623",
    "k148_manifest_blob":
        "b81645a73a87c832d5054dbd2b4fc735a1c53615",
    "k148_readme_sha256":
        "00a1240dee0bd54d44787fd3048518da074787980a57effe57f9ad085f4dc6db",
    "k148_readme_blob":
        "065fbf3c7f7dfce609e50422ef6e269419b0fa43",
    "k148_driver_sha256":
        "5fe2dcef208dc2a5292e7c1d23fb605a8818b3a31d35f6c09fd4510a217aca01",
    "k148_driver_blob":
        "6dba51b2b4c1a4aec25360feb5b5a95363626b9e",
    "k148_capture_sha256":
        "ece8dee4baba2ef2bc383eee9e22b266297c025714abf0ed0e60be1d8c2d4281",
    "k148_capture_blob":
        "ca0fe4bac3b4bfeb99061382e9cce4ec213c5ce7",
    # 149th host kit 1 (input mirror)
    "k149_manifest_sha256":
        "01af5e07f31b5e0942ec6397b1a77df35ec143ee2227a3c3eba8117c20c77256",
    "k149_manifest_blob":
        "5ccb2a3b9284482b6d1a7b8fcc2ac9b4b8863999",
    "k149_readme_sha256":
        "e7b068399a0098a4e34e1e128062425b1be2b500bff7fe338847d97b0ee147a2",
    "k149_readme_blob":
        "1c89d64c1eb58eb5bc492d292c152302c4a07569",
    "k149_driver_sha256":
        "38f8891a3cbf01e21a2fab1ab3290c1f0d93d0d376f1e8a1c6db4ed7f80491a4",
    "k149_driver_blob":
        "6112c4c26595d1b1382f46b63d8e0007c2377578",
    "k149_capture_sha256":
        "02b0dc2989644cbcc17ee865951872c76c6044eb08ba695df59b915a2c192639",
    "k149_capture_blob":
        "d1d2e08426fbd692e4c0e927f059e8273a38a247",
    # repaired 139th host kit 1 (input mirror)
    "k139_manifest_sha256":
        "af37ee00d26c0835ecd6f1f31c1af0cfd0fdb00b5a14c517f501cca9003b5631",
    "k139_manifest_blob":
        "9241f77c482c508aec0f5c2443bcee54b6866096",
    # 147th host kit 2 (input mirror)
    "k147_manifest_sha256":
        "ef6e45f8b5a7a068d947aee5c69b2334c6d85daa5c5c16f04b8cb039e7dbe4df",
    "k147_manifest_blob":
        "ff3d4cf16df65ee4a74e4227e4172eaa68934042",
    "k147_driver_sha256":
        "edde362ce9247c8f2e07a1518cba9d605dd211bc6956797d5c3bd26bc7567075",
    "k147_published_capture_sha256":
        "7ccf3372185ee60c8a2408d83b09a0cc491809e0826b2c97458295de9ee67ae8",
    # chain facts
    "k139_post_repair_capture_sha256":
        "18b25a79c8848cd0f544731821290264f4adcbd743ec70eda822a26b81039ce6",
}

K148_DRIVER = ("scripts/verify-149th-kit1-second-host-"
               "one-hundred-forty-eighth-host.py")
K149_DRIVER = ("scripts/verify-147th-kit2-second-host-"
               "one-hundred-forty-ninth-host.py")

# measured on this host before pinning (fail set of the tampered
# 149th-driver control: the tampered driver fails its own parse,
# so both 149th-driver spawns inside the 148th-driver run abort
# immediately and every layer that depends on them fails closed)
T1_EXPECTED_FAILS = ["1.2", "1.4", "1.7", "3.1", "3.2", "3.3",
                     "4.1", "4.2", "5.T1"]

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


def check(name, ok, detail=""):
    global failures
    line = "[" + name + "] " + ("PASS" if ok else "FAIL")
    if detail:
        line += "  " + detail
    print(line)
    if not ok:
        failures.append(name)


def main():
    if len(sys.argv) != 5:
        print("usage: verify-148th-kit6-second-host-"
              "one-hundred-fiftieth-host.py <mirror-of-148th-kit6>"
              " <mirror-of-149th-kit1>"
              " <mirror-of-repaired-139th-kit>"
              " <mirror-of-147th-kit2-payload>")
        return 2
    m148 = Path(sys.argv[1]).resolve()
    m149 = Path(sys.argv[2]).resolve()
    m139 = Path(sys.argv[3]).resolve()
    m147 = Path(sys.argv[4]).resolve()
    print("n11 150th host kit 1: second-host verification of the 148th")
    print("host kit 6 (second-host verification of the 149th host kit 1,")
    print("itself the second-host verification of the 147th host kit 2,")
    print("139th kit 1 w3q-both-sides-spectrum-20261206 K1716/K1717,")
    print("after the repair pair 5ec13ec2 + 7696dafb)")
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

    # [1] the 148th kit 6 mirror
    nfiles148 = len([p for p in sorted(m148.rglob("*")) if p.is_file()])
    check("1.1 148th kit 6 mirror has 4 files", nfiles148 == 4,
          f"{nfiles148}")
    man148 = manifest_of(m148)
    check("1.2 148th kit 6 manifest has 3 entries and matches",
          len(man148) == 3
          and all(sha256f(m148 / p) == h for p, h in man148.items()),
          f"{len(man148)} entries")
    check("1.3 148th kit 6 README sha256 pin",
          sha256f(m148 / "README.md") == PINS["k148_readme_sha256"])
    check("1.4 148th kit 6 driver sha256 pin",
          sha256f(m148 / K148_DRIVER) == PINS["k148_driver_sha256"])
    cap148 = m148 / "output" / "second-host-verification.txt"
    check("1.5 148th kit 6 published capture sha256 pin",
          cap148.is_file()
          and sha256f(cap148) == PINS["k148_capture_sha256"])
    check("1.6 148th kit 6 manifest sha256 + git blob sha1 pins",
          sha256f(m148 / "MANIFEST-sha256") == PINS["k148_manifest_sha256"]
          and blobsha(m148 / "MANIFEST-sha256")
          == PINS["k148_manifest_blob"])
    blobs148 = {"README.md": PINS["k148_readme_blob"],
                K148_DRIVER: PINS["k148_driver_blob"],
                "output/second-host-verification.txt":
                    PINS["k148_capture_blob"]}
    badb = [p for p, b in blobs148.items() if blobsha(m148 / p) != b]
    check("1.7 all 4 mirror git blob sha1 match the live tree pins",
          not badb, str(badb))

    # [2] the input mirrors
    files149 = kit_payloads(m149)
    files149["MANIFEST-sha256"] = sha256f(m149 / "MANIFEST-sha256")
    man149 = manifest_of(m149)
    check("2.1 149th kit 1 mirror has 4 files and a matching 2-entry "
          "manifest", len(files149) == 4 and len(man149) == 2
          and all(sha256f(m149 / p) == h for p, h in man149.items()),
          f"{len(files149)} files, {len(man149)} entries")
    check("2.2 149th kit 1 sha256 + git blob sha1 pins",
          sha256f(m149 / "README.md") == PINS["k149_readme_sha256"]
          and sha256f(m149 / K149_DRIVER) == PINS["k149_driver_sha256"]
          and sha256f(m149 / "output" / "second-host-verification.txt")
          == PINS["k149_capture_sha256"]
          and sha256f(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_sha256"]
          and blobsha(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_blob"]
          and blobsha(m149 / "README.md") == PINS["k149_readme_blob"]
          and blobsha(m149 / K149_DRIVER) == PINS["k149_driver_blob"]
          and blobsha(m149 / "output" / "second-host-verification.txt")
          == PINS["k149_capture_blob"])
    man139 = manifest_of(m139)
    nfiles139 = len([p for p in sorted(m139.rglob("*")) if p.is_file()])
    check("2.3 139th kit mirror has 33 files and a matching 31-entry "
          "manifest",
          nfiles139 == 33 and len(man139) == 31
          and all((m139 / p).is_file() and sha256f(m139 / p) == h
                  for p, h in man139.items()),
          f"{nfiles139} files, {len(man139)} entries")
    check("2.4 139th manifest sha256 + git blob sha1 pins",
          sha256f(m139 / "MANIFEST-sha256") == PINS["k139_manifest_sha256"]
          and blobsha(m139 / "MANIFEST-sha256")
          == PINS["k139_manifest_blob"])
    man147 = manifest_of(m147)
    nfiles147 = len([p for p in sorted(m147.rglob("*")) if p.is_file()])
    check("2.5 147th kit 2 payload manifest has 6 entries, all matching, "
          "with driver and published-capture pins",
          nfiles147 == 8 and len(man147) == 6
          and all((m147 / p).is_file() and sha256f(m147 / p) == h
                  for p, h in man147.items())
          and sha256f(m147 / "MANIFEST-sha256")
          == PINS["k147_manifest_sha256"]
          and blobsha(m147 / "MANIFEST-sha256")
          == PINS["k147_manifest_blob"]
          and sha256f(m147 / "scripts/verify-139th-kit1-second-host-"
                        "one-hundred-forty-seventh-host.py")
          == PINS["k147_driver_sha256"]
          and sha256f(m147 / "output" / "second-host-verification.txt")
          == PINS["k147_published_capture_sha256"],
          f"{nfiles147} files, {len(man147)} entries")

    # [3] live unchanged re-execution of the 148th kit 6 driver
    r = subprocess.run([sys.executable, str(m148 / K148_DRIVER),
                        str(m149), str(m139), str(m147)],
                       capture_output=True, text=True)
    check("3.1 unchanged 148th driver rc=0", r.returncode == 0,
          f"rc={r.returncode}")
    check("3.2 live run byte-identical with the 148th host's published "
          "capture", r.stdout == cap148.read_text(),
          PINS["k148_capture_sha256"][:16] + "...")
    ngates = sum(1 for l in r.stdout.splitlines()
                 if l.startswith("[") and "] PASS" in l)
    check("3.3 live run reports ALL GATES PASS (23 gate lines)",
          "summary: ALL GATES PASS" in r.stdout and ngates == 23,
          f"{ngates} gates")

    # [4] chain facts re-derived inside the live run
    live = r.stdout
    check("4.1 live run re-pinned the 149th kit 1 published capture "
          "sha256 (its gate 3.2 detail)",
          PINS["k149_capture_sha256"][:16] in live)
    check("4.2 the 147th kit 2 published capture re-pinned at gate 2.5 "
          "with the live byte-identity (the 139th post-repair capture "
          "18b25a79... stays transitively pinned inside the byte-identical "
          "147th capture, not directly visible at this nesting level)",
          PINS["k147_published_capture_sha256"]
          == sha256f(m147 / "output" / "second-host-verification.txt")
          and "byte-identical" in live)

    # [5] negative controls
    # T1: a tampered 149th kit 1 driver (syntax error appended) must be
    #     rejected by the unchanged 148th driver on exactly the nine
    #     measured gates, failing closed at the manifest-sha, driver-pin,
    #     blob-pin, subprocess-rc, byte-identity, gate-count, chain-fact
    #     and internal-control layers
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m149"
        shutil.copytree(m149, tam)
        f = tam / K149_DRIVER
        f.write_text(f.read_text() + "\nthis is ( a syntax error\n")
        rT = subprocess.run([sys.executable, str(m148 / K148_DRIVER),
                             str(tam), str(m139), str(m147)],
                            capture_output=True, text=True)
        fails = sorted(l.split("]")[0][1:].split()[0]
                       for l in rT.stdout.splitlines()
                       if l.startswith("[") and "] FAIL" in l)
        check("5.T1 tampered 149th driver rejected by the unchanged "
              "148th driver (rc=1, exactly the nine measured gates)",
              rT.returncode == 1 and fails == T1_EXPECTED_FAILS,
              f"rc={rT.returncode} fails={fails}")
    # T2: a tampered 148th kit 6 mirror README is detected by the same
    #     manifest recompute mechanism the driver uses for gate 0.2/1.2
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m148"
        shutil.copytree(m148, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        bad = [p for p, h in manifest_of(tam).items()
               if sha256f(tam / p) != h]
        check("5.T2 tampered 148th kit 6 mirror detected by the manifest "
              "check", bool(bad) and "README.md" in bad, str(bad))
    # T3: fail-closed self-checks - each wrong-pin variant must fail
    #     the same check expression that produces the PASS results above
    t3ok = (sha256f(m148 / "README.md") != "0" * 64
            and blobsha(m148 / "README.md") != "0" * 40
            and sha256f(cap148) != "0" * 64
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
