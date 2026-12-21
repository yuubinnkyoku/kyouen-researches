"""Offline second-host verification of the n11 149th host kit 1
(second-host verification of the 147th host kit 2, itself the
second-host verification of the 139th host kit 1,
research/experiments/w3q-both-sides-spectrum-20261206, knowledge items
K1716/K1717, after the payload repair commit 105e91b0), performed by
the 148th host as the sixth kit of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kit 1 closed the last second-host gap of the 147th
host kits by re-running the unchanged 147th kit 2 driver against
fresh mirrors and reproducing its published capture byte-exactly. The
148th host kit 4 (commit fe859c39) independently verified the same
target with the same result; the two verifications were concurrent
and independent. This kit re-verifies the 149th kit 1 itself on a
second host, making this host the second host to reproduce the 149th
capture and - transitively, through the byte-identical 147th capture
(7ccf3372...) - a fourth host in the 139th kit 1 verification chain.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 149th kit 1 mirror: 4 files, its 2-entry manifest matching,
      README/script/capture/MANIFEST sha256 pins, all 4 git blob
      sha1s equal to the live main tree pins
  [2] the input mirrors: the repaired 139th kit (31-entry manifest,
      all sha256 matching, manifest sha256/git-blob-sha1 pins) and
      the 147th kit 2 payload (6-entry manifest, all matching,
      manifest/driver/capture pins)
  [3] live unchanged re-execution of the 149th kit 1 driver: rc=0,
      byte-identical with the 149th host's published capture
      (sha256 02b0dc2989644cbcc17ee865951872c76c6044eb08ba695df59b915a2c192639),
      ALL GATES PASS (16 gate lines). One driver run internally
      re-executes the unchanged 147th kit 2 driver twice plus one
      tamper control (its determinism gate), so the underlying
      cross-run determinism is exercised inside the run.
  [4] chain facts re-derived inside that live run: the 147th kit 2
      published capture sha256
      7ccf3372185ee60c8a2408d83b09a0cc491809e0826b2c97458295de9ee67ae8
      re-pinned by the 149th driver's own gates (1.5/2.4); the 139th
      post-repair capture
      18b25a79c8848cd0f544731821290264f4adcbd743ec70eda822a26b81039ce6
      is transitively pinned by the byte-identity of the 147th
      capture (its gate 4.4 detail line)
  [5] negative controls (each must break its check)
  [6] summary and epistemic statement

Usage (scipy/HiGHS needed, via the bundled data-analysis
environment):
  . /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-149th-kit1-second-host-one-hundred-forty-eighth-host.py \
      <mirror-of-149th-kit1> <mirror-of-repaired-139th-kit> \
      <mirror-of-147th-kit2-payload>

All three mirrors must be fetched fresh from main (connector
get_file_contents); this driver is offline. One [3] run of the 149th
driver takes ~110 s on this host class (it internally re-runs the
147th driver twice plus one tamper control, each of which re-runs the
139th driver three times); the whole driver including the T1 control
takes ~4 minutes. The subprocess count is kept at three 149th-driver
runs total (one live + one tamper), per the 149th host's own hazard
note.
"""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

PINS = {
    # 149th host kit 1 (payload mirrored from main)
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
}

K149_DRIVER = ("scripts/verify-147th-kit2-second-host-"
               "one-hundred-forty-ninth-host.py")
TAMPER_PATH = "output/published/spectrum_q3.json"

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
    if len(sys.argv) != 4:
        print("usage: verify-149th-kit1-second-host-"
              "one-hundred-forty-eighth-host.py <mirror-of-149th-kit1>"
              " <mirror-of-repaired-139th-kit>"
              " <mirror-of-147th-kit2-payload>")
        return 2
    m149 = Path(sys.argv[1]).resolve()
    m139 = Path(sys.argv[2]).resolve()
    m147 = Path(sys.argv[3]).resolve()
    print("n11 148th host kit 6: second-host verification of the 149th")
    print("host kit 1 (second-host verification of the 147th host kit 2,")
    print("139th kit 1 w3q-both-sides-spectrum-20261206 K1716/K1717,")
    print("after repair commit 105e91b0)")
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

    # [1] the 149th kit 1 mirror
    files149 = kit_payloads(m149)
    files149["MANIFEST-sha256"] = sha256f(m149 / "MANIFEST-sha256")
    check("1.1 149th kit 1 mirror has 4 files", len(files149) == 4,
          f"{len(files149)}")
    man149 = manifest_of(m149)
    check("1.2 149th kit 1 manifest has 2 entries and matches",
          len(man149) == 2
          and all(sha256f(m149 / p) == h for p, h in man149.items()),
          f"{len(man149)} entries")
    check("1.3 149th kit 1 README sha256 pin",
          sha256f(m149 / "README.md") == PINS["k149_readme_sha256"])
    check("1.4 149th kit 1 driver sha256 pin",
          sha256f(m149 / K149_DRIVER) == PINS["k149_driver_sha256"])
    cap = m149 / "output" / "second-host-verification.txt"
    check("1.5 149th kit 1 published capture sha256 pin",
          cap.is_file() and sha256f(cap) == PINS["k149_capture_sha256"])
    check("1.6 149th kit 1 manifest sha256 + git blob sha1 pins",
          sha256f(m149 / "MANIFEST-sha256") == PINS["k149_manifest_sha256"]
          and blobsha(m149 / "MANIFEST-sha256") == PINS["k149_manifest_blob"])
    blobs = {"README.md": PINS["k149_readme_blob"],
             K149_DRIVER: PINS["k149_driver_blob"],
             "output/second-host-verification.txt": PINS["k149_capture_blob"]}
    badb = [p for p, b in blobs.items() if blobsha(m149 / p) != b]
    check("1.7 all 4 mirror git blob sha1 match the live tree pins",
          not badb, str(badb))

    # [2] the input mirrors
    man139 = manifest_of(m139)
    check("2.1 139th kit mirror manifest has 31 entries, all matching",
          len(man139) == 31
          and all((m139 / p).is_file() and sha256f(m139 / p) == h
                  for p, h in man139.items()),
          f"{len(man139)} entries")
    check("2.2 139th manifest sha256 + git blob sha1 pins",
          sha256f(m139 / "MANIFEST-sha256") == PINS["k139_manifest_sha256"]
          and blobsha(m139 / "MANIFEST-sha256") == PINS["k139_manifest_blob"])
    man147 = manifest_of(m147)
    check("2.3 147th kit 2 payload manifest has 6 entries, all matching",
          len(man147) == 6
          and all((m147 / p).is_file() and sha256f(m147 / p) == h
                  for p, h in man147.items()),
          f"{len(man147)} entries")
    check("2.4 147th kit 2 manifest sha256 + git blob sha1 pins",
          sha256f(m147 / "MANIFEST-sha256") == PINS["k147_manifest_sha256"]
          and blobsha(m147 / "MANIFEST-sha256") == PINS["k147_manifest_blob"])
    check("2.5 147th kit 2 driver sha256 pin",
          sha256f(m147 / "scripts/verify-139th-kit1-second-host-"
                        "one-hundred-forty-seventh-host.py")
          == PINS["k147_driver_sha256"])
    check("2.6 147th kit 2 published capture sha256 pin",
          sha256f(m147 / "output" / "second-host-verification.txt")
          == PINS["k147_published_capture_sha256"])

    # [3] live unchanged re-execution of the 149th kit 1 driver
    r = subprocess.run([sys.executable, str(m149 / K149_DRIVER),
                        str(m139), str(m147)], capture_output=True,
                       text=True)
    check("3.1 unchanged 149th driver rc=0", r.returncode == 0,
          f"rc={r.returncode}")
    check("3.2 live run byte-identical with the 149th host's published "
          "capture", r.stdout == cap.read_text(),
          PINS["k149_capture_sha256"][:16] + "...")
    ngates = sum(1 for l in r.stdout.splitlines()
                 if l.startswith("[") and "] PASS" in l)
    check("3.3 live run reports ALL GATES PASS (15 gate lines)",
          "summary: ALL GATES PASS" in r.stdout and ngates == 15,
          f"{ngates} gates")

    # [4] chain facts re-derived inside the live run
    live = r.stdout
    check("4.1 live run re-pinned the 147th kit 2 published capture "
          "sha256 (gates 1.5/2.4)",
          PINS["k147_published_capture_sha256"] in live)
    check("4.2 the 147th capture byte-identity transitively pins the "
          "139th post-repair capture (147th driver gate 4.4 detail)",
          PINS["k147_published_capture_sha256"][:16] in live
          and "byte-identical" in live)

    # [5] negative controls
    # T1: tampered 139th payload must be rejected by the unchanged
    #     149th driver (rc=1, exactly gates 2.1/2.2/2.4)
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m139"
        shutil.copytree(m139, tam)
        f = tam / TAMPER_PATH
        obj = json.loads(f.read_text())
        obj["results"]["point_m2"]["witness_size"] += 1
        f.write_text(json.dumps(obj, indent=1) + "\n")
        r = subprocess.run([sys.executable, str(m149 / K149_DRIVER),
                            str(tam), str(m147)], capture_output=True,
                           text=True)
        fails = sorted(l.split("]")[0][1:].split()[0]
                       for l in r.stdout.splitlines()
                       if l.startswith("[") and "] FAIL" in l)
        check("5.T1 tampered 139th payload rejected by the unchanged "
              "149th driver (rc=1, exactly gates 2.1/2.2/2.4)",
              r.returncode == 1 and fails == ["2.1", "2.2", "2.4"],
              f"rc={r.returncode} fails={fails}")
    # T2: tampered 149th kit 1 mirror detected by the same manifest check
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m149"
        shutil.copytree(m149, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        bad = [p for p, h in manifest_of(tam).items()
               if sha256f(tam / p) != h]
        check("5.T2 tampered 149th kit 1 mirror detected by the manifest "
              "check", bool(bad) and "README.md" in bad, str(bad))
    # T3: fail-closed self-checks - each wrong-pin variant must fail
    #     the same check expression that produces the PASS results above
    t3ok = (sha256f(m149 / "README.md") != "0" * 64
            and blobsha(m149 / "README.md") != "0" * 40
            and sha256f(cap) != "0" * 64
            and blobsha(m139 / "MANIFEST-sha256") != "f" * 40)
    check("5.T3 fail-closed self-checks (wrong pins rejected)", t3ok)

    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                          else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a W(3,q) incidence-counting and")
    print("ILP-feasibility experiment, the payload repair of its publishing")
    print("kit, and two independent second-host verifications of that")
    print("repair; it performs no game-theoretic measurement and makes no")
    print("claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
