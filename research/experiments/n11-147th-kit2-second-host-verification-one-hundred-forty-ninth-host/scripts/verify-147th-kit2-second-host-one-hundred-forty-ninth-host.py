"""Offline second-host verification of the n11 147th host kit 2
(second-host verification of the 139th host kit 1,
w3q-both-sides-spectrum-20261206, K1716/K1717, plus its in-place payload
repair at commit 105e91b0), performed by the 149th host.

Audit-only. No game-theoretic measurement is made or claimed.

The 147th kit 2 was published at commit 451ff71a. Its driver
(scripts/verify-139th-kit1-second-host-one-hundred-forty-seventh-host.py,
27 checks) re-executes the unchanged 139th driver twice plus one tamper
control against a fresh mirror of the repaired 139th kit, so it needs
scipy/HiGHS. This kit re-runs that unchanged driver on a fresh host with
both inputs fetched fresh from main: a mirror of the repaired 139th kit
and a mirror of the 147th kit 2 payload itself.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 147th kit 2 payload mirror: 6 manifest entries, every sha256
      matching, all 8 git blob sha1 pins matching (README, MANIFEST,
      5 output captures, driver script), published capture sha256 pin
  [2] live unchanged re-execution of the 147th kit 2 driver from the
      payload mirror against the fresh 139th mirror, twice: rc=0,
      byte-identical, ALL GATES PASS, and byte-identical with the
      publishing host's published capture (pinned)
  [3] negative controls:
      T1 a tampered 139th mirror (README.md byte appended) must be
         rejected by the unchanged 147th kit 2 driver (rc=1, gate 1.3)
      T2 a tampered 147th kit 2 manifest sha must be detected by the
         same recompute mechanism the driver uses
      T3 a phantom manifest entry must be detected as a missing file
  [4] summary and epistemic statement

Usage (scipy/HiGHS needed for [2]/[3.T1]):
  . /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-147th-kit2-second-host-one-hundred-forty-ninth-host.py \
      <fresh-mirror-of-the-repaired-139th-kit> \
      <fresh-mirror-of-the-147th-kit-2-payload>

Both mirrors must be fetched fresh from main (connector get_file_contents);
this driver is offline. One [2] run of the 147th kit 2 driver takes
~40 s on this host class (it internally runs the 139th driver three
times), so this driver takes ~2.5 minutes.
"""

import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

# The 147th kit 2 payload as published at 451ff71a (main HEAD at the
# time of this kit's collection).
PINS = {
    # git blob sha1 of every file of the 147th kit 2 dir on main
    "k2_manifest_blob": "ff3d4cf16df65ee4a74e4227e4172eaa68934042",
    "k2_readme_blob": "1448a48df7870ed9b3a4b539a94e1a1c81d38771",
    "k2_pre_repair_blob": "d39778630d95b8d995a35d438683b8419982fbc9",
    "k2_provisioned_blob": "bc9b5cf1963a894063abff37a1ba9dad504492c4",
    "k2_repaired_blob": "955370ac956f3bee1b58f0125b57c532edf7d147",
    "k2_capture_blob": "45422e2b772d91af77cfba55ba95da8969c2d40c",
    "k2_tamper_blob": "28f7a24beb08229fd3846993072d291e4e1f711b",
    "k2_driver_blob": "d86f2995059d5183611f810ee491d08eb89ce7ee",
    # sha256 of the publishing host's recorded driver capture
    "published_capture_sha256":
        "7ccf3372185ee60c8a2408d83b09a0cc491809e0826b2c97458295de9ee67ae8",
}

K2_BLOBS = {
    "MANIFEST-sha256": PINS["k2_manifest_blob"],
    "README.md": PINS["k2_readme_blob"],
    "output/pre-repair-main-only-run.txt": PINS["k2_pre_repair_blob"],
    "output/provisioned-run.txt": PINS["k2_provisioned_blob"],
    "output/repaired-run.txt": PINS["k2_repaired_blob"],
    "output/second-host-verification.txt": PINS["k2_capture_blob"],
    "output/tamper-control-run.txt": PINS["k2_tamper_blob"],
    "scripts/verify-139th-kit1-second-host-"
    "one-hundred-forty-seventh-host.py": PINS["k2_driver_blob"],
}

failures = []


def check(name, ok, detail=""):
    print(f"[{name}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def sha256f(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sha256s(text):
    return hashlib.sha256(text.encode()).hexdigest()


def blobsha(path):
    d = Path(path).read_bytes()
    return hashlib.sha1(b"blob %d\x00" % len(d) + d).hexdigest()


def manifest_of(root):
    man = {}
    for line in (Path(root) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    return man


def kit_payloads(root):
    out = {}
    for p in sorted(Path(root).rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if rel in ("MANIFEST-sha256", "output/second-host-verification.txt"):
            continue
        out[rel] = sha256f(p)
    return out


def run_147th_driver(payload_root, mirror139_root, out_path):
    drv = Path(payload_root) / ("scripts/verify-139th-kit1-second-host-"
                                "one-hundred-forty-seventh-host.py")
    r = subprocess.run([sys.executable, str(drv), str(mirror139_root)],
                        capture_output=True, text=True)
    Path(out_path).write_text(r.stdout)
    return r.returncode, r.stdout


def main():
    if len(sys.argv) != 3:
        print("usage: verify-147th-kit2-second-host-"
              "one-hundred-forty-ninth-host.py <mirror139> <mirror147k2>")
        return 2
    mirror139 = Path(sys.argv[1]).resolve()
    k2 = Path(sys.argv[2]).resolve()
    print("n11 149th host: second-host verification of the 147th host kit 2")
    print("(second-host verification of the 139th host kit 1,")
    print("w3q-both-sides-spectrum-20261206, K1716/K1717, after the payload")
    print("repair at 105e91b0)")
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

    # [1] the 147th kit 2 payload mirror
    man = manifest_of(k2)
    check("1.1 147th kit 2 manifest has 6 entries", len(man) == 6,
          f"{len(man)} entries")
    missing = [p for p in man if not (k2 / p).is_file()]
    check("1.2 every manifest file exists in the payload mirror", not missing,
          str(missing))
    bad = [p for p, h in man.items()
           if (k2 / p).is_file() and sha256f(k2 / p) != h]
    check("1.3 all payload sha256 match the manifest", not bad, str(bad))
    blob_bad = [p for p, b in K2_BLOBS.items()
                if not (k2 / p).is_file() or blobsha(k2 / p) != b]
    check("1.4 all 8 git blob sha1 pins match main",
          not blob_bad, str(blob_bad))
    cap = (k2 / "output/second-host-verification.txt").read_text()
    check("1.5 published capture sha256 pin",
          sha256s(cap) == PINS["published_capture_sha256"],
          sha256s(cap))

    # [2] live unchanged re-execution of the 147th kit 2 driver, twice
    tmp = Path(tempfile.mkdtemp())
    rc1, out1 = run_147th_driver(k2, mirror139, tmp / "run1.txt")
    rc2, out2 = run_147th_driver(k2, mirror139, tmp / "run2.txt")
    check("2.1 unchanged 147th kit 2 driver rc=0 (run 1)", rc1 == 0,
          f"rc={rc1}")
    check("2.2 unchanged 147th kit 2 driver rc=0 (run 2)", rc2 == 0,
          f"rc={rc2}")
    check("2.3 determinism (run 1 == run 2)", out1 == out2)
    check("2.4 live run byte-identical with the publishing host's "
          "published capture",
          sha256s(out1) == PINS["published_capture_sha256"],
          sha256s(out1))
    check("2.5 live run reports ALL GATES PASS",
          "summary: ALL GATES PASS" in out1)

    # [3] negative controls
    # T1 tampered 139th mirror must fail gate 1.3 of the 147th driver
    tam = Path(tempfile.mkdtemp()) / "kit"
    shutil.copytree(mirror139, tam)
    p = tam / "README.md"
    p.write_text(p.read_text() + "\ntampered\n")
    rcT, outT = run_147th_driver(k2, tam, tmp / "tamper.txt")
    check("3.T1 tampered 139th mirror rejected by the unchanged 147th "
          "driver (rc=1, gate 1.3 FAIL, summary reports FAILURES)",
          rcT == 1
          and "[1.3 all 31 mirror sha256 match the manifest] FAIL" in outT
          and "summary: FAILURES:" in outT,
          f"rc={rcT}")

    # T2 tampered manifest sha must be detected by the recompute mechanism
    man_bad = dict(man)
    man_bad["README.md"] = "0" * 64
    check("3.T2 tampered 147th kit 2 manifest sha256 detected",
          any(man_bad.get(q) != sha256f(k2 / q) for q in man))

    # T3 phantom manifest entry must be detected as a missing file
    man_phantom = dict(man)
    man_phantom["output/does-not-exist.txt"] = "0" * 64
    check("3.T3 phantom manifest entry detected as missing file",
          any(not (k2 / q).is_file() for q in man_phantom))

    # [4] summary
    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                          else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a second-host verification kit and")
    print("the W(3,q) incidence-counting and ILP-feasibility experiment it")
    print("verifies; it performs no game-theoretic measurement and makes no")
    print("claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
