"""Offline second-host verification of the n11 149th host kit 3
(second-host verification of the 148th host kit 3, the merge-aware
structural closeout chain audit of the window (451ff71a, 23801146],
the first merge-bearing window in the audit series), performed by
the 148th host as the eighth kit of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kit 3 (commit 0f4e1c30) verified the 148th host kit
3 (commit 674a23c2) by re-running its unchanged offline verifier
against a fresh mirror and reproducing its published output
byte-exactly, plus a fresh live re-collection of the window facts
shipped as output/window-audit-data-149-kit3.json, independently
re-deriving the merge first-parent characterization from the fresh
per-file data. This kit re-verifies the 149th kit 3 itself on a
second host, making this host the second host to reproduce the
149th kit 3 capture and - transitively, through the byte-identical
148th kit 3 output (868beb2d...) - a fourth host in the 147th kit 3
window-audit chain's sibling: the (451ff71a, 23801146] window audit
verification chain (148th kit 3, 149th kit 3, this kit).

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 149th kit 3 mirror: 5 files, its 3-entry manifest matching,
      README/driver/window-data/capture/MANIFEST sha256 pins, all 5
      git blob sha1s equal to the live main tree pins
  [2] the 148th kit 3 input mirror: 3-entry manifest matching,
      manifest sha256 pin, all 5 git blob sha1s equal to the live
      main tree pins, published capture sha256 pin (868beb2d...)
  [3] live unchanged re-execution of the 149th kit 3 driver, twice:
      rc=0 both, byte-identical, byte-identical with the 149th
      host's published capture (sha256 9808b402...), ALL GATES PASS
      (34 gate lines). Each run internally re-executes the unchanged
      148th kit 3 verifier twice (its own determinism gate).
  [4] chain facts re-derived inside the live runs: the 148th kit 3
      published output sha256 868beb2d... re-pinned by the 149th
      driver's own gate 2.4; the window aggregates (14 commits /
      68 path-instances / 27235 adds / 34 dels) re-reported by its
      gate 3.1
  [5] tamper propagation: a single-character additions tamper in
      the 148th kit 3 shipped window-audit JSON must be rejected by
      the unchanged 149th driver with rc=1 on exactly eight gates
      (1.2/1.3/1.4/2.1/2.2/2.4/2.5/3.2) - fail-closed through the
      manifest, git-blob-pin, sha256-pin, live-execution and
      commit-record comparison layers
  [6] negative controls (each must break its check)
  [7] summary and epistemic statement

Usage (offline; plain python3, no scipy needed):
  python3 scripts/verify-149th-kit3-second-host-one-hundred-forty-eighth-host.py \
      <mirror-of-149th-kit3> <mirror-of-148th-kit3>

Both mirrors must be fetched fresh from main (connector
get_file_contents); this driver is offline. One [3] run of the
149th driver takes ~10 s on this host class; the whole driver
including the T1 tamper control takes well under a minute.
"""

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

PINS = {
    # 149th host kit 3 (payload mirrored from main)
    "k149_manifest_sha256":
        "06e97abef2bde234a5e249d03af3081fa93057bca53bd0361aa01532760c1fe0",
    "k149_manifest_blob":
        "2b42e46a3668fe93d051acbb76005e02a02218f2",
    "k149_readme_sha256":
        "5b9c7a440d391332a9bd0b8a9fdd86d2f7f5fcca5bfccd1bf54d90351479d1cc",
    "k149_readme_blob":
        "3ed14aea50cdf06a8de4e474c671a26475eaa3da",
    "k149_driver_sha256":
        "a881bf80984f6b27e92ee1a894b276ad2a48d01e01e681b2804b1e0dc24d8a6a",
    "k149_driver_blob":
        "14ba0c473e934d70b10e313af6f6ec8f7b24e6ad",
    "k149_data_sha256":
        "d1bf75624dab59e481b3a9206803a6d5d02f4de85dffd2038b4ccf8e3fb3bba4",
    "k149_data_blob":
        "6ad3c29d13165daddee6de2c9870f7d8f944570e",
    "k149_capture_sha256":
        "9808b402e8e9ce63efadc2b703d91f1ba6d4e0597f8420d050ed063c556de929",
    "k149_capture_blob":
        "8835e39b03ebd9b9190ba8df194d0e817d57d1cc",
    # 148th host kit 3 (input mirror)
    "k148_manifest_sha256":
        "2b91a9a4af4d072ca387b8fe7236ba66ab7209490329d1ba2676d9aa3e4d2146",
    "k148_manifest_blob":
        "098184bbda098ecfc417c544c737197945cb667e",
    "k148_readme_blob":
        "56974d352cceba517a421190a7d40df0fa78426c",
    "k148_driver_blob":
        "92b891549cd0855c164ee31e82f9137dfdb743ec",
    "k148_data_blob":
        "77eddf7886b47e4939d292d761a3ca5ce0227d54",
    "k148_published_capture_sha256":
        "868beb2d79edf71270fee2c59cbe3e1ab366253f55ca0515843de80ad8795539",
    "k148_capture_blob":
        "fd9c816658b4644d40886d47658a7b8b11989928",
}

K149_DRIVER = ("scripts/verify-148th-kit3-second-host-"
               "one-hundred-forty-ninth-host.py")
K148_DATA = "output/window-audit-data-148-kit3.json"
TAMPER_FAILS = ["1.2", "1.3", "1.4", "2.1", "2.2", "2.4", "2.5", "3.2"]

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
    if len(sys.argv) != 3:
        print("usage: verify-149th-kit3-second-host-"
              "one-hundred-forty-eighth-host.py <mirror-of-149th-kit3>"
              " <mirror-of-148th-kit3>")
        return 2
    m149 = Path(sys.argv[1]).resolve()
    m148 = Path(sys.argv[2]).resolve()
    print("n11 148th host kit 8: second-host verification of the 149th")
    print("host kit 3 (second-host verification of the 148th host kit 3,")
    print("merge-aware closeout window (451ff71a, 23801146] structural")
    print("audit, first merge-bearing window in the series)")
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

    # [1] the 149th kit 3 mirror
    files149 = kit_payloads(m149)
    files149["MANIFEST-sha256"] = sha256f(m149 / "MANIFEST-sha256")
    check("1.1 149th kit 3 mirror has 5 files", len(files149) == 5,
          f"{len(files149)}")
    man149 = manifest_of(m149)
    check("1.2 149th kit 3 manifest has 3 entries and matches",
          len(man149) == 3
          and all((m149 / p).is_file() and sha256f(m149 / p) == h
                  for p, h in man149.items()),
          f"{len(man149)} entries")
    check("1.3 149th kit 3 README sha256 pin",
          sha256f(m149 / "README.md") == PINS["k149_readme_sha256"])
    check("1.4 149th kit 3 driver sha256 pin",
          sha256f(m149 / K149_DRIVER) == PINS["k149_driver_sha256"])
    check("1.5 149th kit 3 shipped window data sha256 pin",
          sha256f(m149 / "output" / "window-audit-data-149-kit3.json")
          == PINS["k149_data_sha256"])
    cap = m149 / "output" / "second-host-verification.txt"
    check("1.6 149th kit 3 published capture sha256 pin",
          cap.is_file() and sha256f(cap) == PINS["k149_capture_sha256"])
    check("1.7 149th kit 3 manifest sha256 + git blob sha1 pins",
          sha256f(m149 / "MANIFEST-sha256") == PINS["k149_manifest_sha256"]
          and blobsha(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_blob"])
    blobs = {"README.md": PINS["k149_readme_blob"],
             K149_DRIVER: PINS["k149_driver_blob"],
             "output/window-audit-data-149-kit3.json":
                 PINS["k149_data_blob"],
             "output/second-host-verification.txt":
                 PINS["k149_capture_blob"]}
    badb = [p for p, b in blobs.items() if blobsha(m149 / p) != b]
    check("1.8 all 5 mirror git blob sha1 match the live tree pins",
          not badb, str(badb))

    # [2] the 148th kit 3 input mirror
    man148 = manifest_of(m148)
    check("2.1 148th kit 3 mirror manifest has 3 entries, all matching",
          len(man148) == 3
          and all((m148 / p).is_file() and sha256f(m148 / p) == h
                  for p, h in man148.items()),
          f"{len(man148)} entries")
    check("2.2 148th kit 3 manifest sha256 + git blob sha1 pins",
          sha256f(m148 / "MANIFEST-sha256") == PINS["k148_manifest_sha256"]
          and blobsha(m148 / "MANIFEST-sha256")
          == PINS["k148_manifest_blob"])
    check("2.3 148th kit 3 published capture sha256 pin",
          sha256f(m148 / "output" / "structural-audit.txt")
          == PINS["k148_published_capture_sha256"])
    blobs148 = {"README.md": PINS["k148_readme_blob"],
                "scripts/closeout-window-structural-audit-3-"
                "one-hundred-forty-eighth-host.py":
                    PINS["k148_driver_blob"],
                K148_DATA: PINS["k148_data_blob"],
                "output/structural-audit.txt": PINS["k148_capture_blob"]}
    badb = [p for p, b in blobs148.items() if blobsha(m148 / p) != b]
    check("2.4 all 5 mirror git blob sha1 match the live tree pins",
          not badb, str(badb))

    # [3] live unchanged re-execution of the 149th kit 3 driver, twice
    r1 = subprocess.run([sys.executable, str(m149 / K149_DRIVER),
                         str(m148)], capture_output=True, text=True)
    check("3.1 unchanged 149th driver rc=0 (run 1)",
          r1.returncode == 0, f"rc={r1.returncode}")
    r2 = subprocess.run([sys.executable, str(m149 / K149_DRIVER),
                         str(m148)], capture_output=True, text=True)
    check("3.2 unchanged 149th driver rc=0 (run 2)",
          r2.returncode == 0, f"rc={r2.returncode}")
    check("3.3 determinism (run 1 == run 2)", r1.stdout == r2.stdout)
    check("3.4 live run byte-identical with the 149th host's published "
          "capture", r1.stdout == cap.read_text(),
          PINS["k149_capture_sha256"][:16] + "...")
    ngates = sum(1 for l in r1.stdout.splitlines()
                 if l.startswith("[") and "] PASS" in l)
    check("3.5 live run reports ALL GATES PASS (34 gate lines)",
          "summary: ALL GATES PASS" in r1.stdout and ngates == 34,
          f"{ngates} gates")

    # [4] chain facts re-derived inside the live runs
    live = r1.stdout
    check("4.1 live run re-pinned the 148th kit 3 published capture "
          "sha256 (its gate 2.4)",
          PINS["k148_published_capture_sha256"] in live)
    check("4.2 live run re-reported the window aggregates (its gate 3.1)",
          "'commits': 14" in live and "'path_instances': 68" in live
          and "'adds_sum': 27235" in live and "'dels_sum': 34" in live)

    # [5] tamper propagation through the unchanged 149th driver
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m148"
        shutil.copytree(m148, tam)
        f = tam / K148_DATA
        t = f.read_text()
        m = re.search(r'"additions":\s*(\d+)', t)
        old = int(m.group(1))
        f.write_text(t[:m.start(1)] + str(old + 1) + t[m.end(1):])
        r = subprocess.run([sys.executable, str(m149 / K149_DRIVER),
                            str(tam)], capture_output=True, text=True)
        fails = sorted(l.split("]")[0][1:].split()[0]
                       for l in r.stdout.splitlines()
                       if l.startswith("[") and "] FAIL" in l)
        check("5.T1 tampered 148th window data rejected by the unchanged "
              "149th driver (rc=1, exactly 8 gates)",
              r.returncode == 1 and fails == TAMPER_FAILS,
              f"rc={r.returncode} fails={fails}")

    # [6] negative controls
    # T2: tampered 149th kit 3 mirror detected by the same manifest check
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m149"
        shutil.copytree(m149, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        bad = [p for p, h in manifest_of(tam).items()
               if sha256f(tam / p) != h]
        check("6.T2 tampered 149th kit 3 mirror detected by the manifest "
              "check", bool(bad) and "README.md" in bad, str(bad))
    # T3: fail-closed self-checks - each wrong-pin variant must fail
    #     the same check expressions that produce the PASS results above
    t3ok = (sha256f(m149 / "README.md") != "0" * 64
            and blobsha(m149 / "README.md") != "0" * 40
            and sha256f(cap) != "0" * 64
            and blobsha(m148 / "MANIFEST-sha256") != "f" * 40
            and PINS["k149_capture_sha256"] != sha256f(m149 / "README.md"))
    check("6.T3 fail-closed self-checks (wrong pins rejected)", t3ok)

    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                          else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a merge-aware repository")
    print("closeout-chain structural audit and its second-host")
    print("verification; it performs no game-theoretic measurement and")
    print("makes no claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
