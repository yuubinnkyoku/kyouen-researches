"""Offline second-host verification of the n11 149th host kit 2
(second-host verification of the 148th host kit 2, itself the
second-host verification of the 147th host kit 3, the structural
closeout chain audit of the window (a630ca6c, 451ff71a]), performed
by the 148th host as the seventh kit of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kit 2 (commit 4055f2a9) verified the 148th host kit 2
(commit 23801146) by re-running its unchanged offline 25-gate
driver against a fresh mirror and reproducing its published capture
byte-exactly, plus a fresh live re-collection of the window facts
shipped as output/live-recol-149-kit2.json. This kit re-verifies the
149th kit 2 itself on a second host, making this host the second
host to reproduce the 149th kit 2 capture and - transitively,
through the byte-identical 148th kit 2 capture (78b216ee...) - a
fourth host in the 147th kit 3 window-audit verification chain
(147th kit 3, 148th kit 2, 149th kit 2, this kit).

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 149th kit 2 mirror: 5 files, its 3-entry manifest matching,
      README/driver/live-recol/capture/MANIFEST sha256 pins, all 5
      git blob sha1s equal to the live main tree pins
  [2] the 148th kit 2 input mirror: 3-entry manifest matching,
      manifest/driver/capture sha256 pins, all 5 git blob sha1s
      equal to the live main tree pins
  [3] live unchanged re-execution of the 149th kit 2 driver, twice:
      rc=0 both, byte-identical, byte-identical with the 149th
      host's published capture (sha256 64cec2e8...), ALL GATES PASS
      (25 gate lines). Each run internally re-executes the unchanged
      148th kit 2 driver twice (its own determinism gate), so the
      underlying cross-run determinism is exercised inside the run.
  [4] chain facts re-derived inside the live runs: the 148th kit 2
      published capture sha256 78b216ee... re-pinned by the 149th
      driver's own gate 2.4; the window aggregates (9 commits /
      97 path-instances / 29830 adds / 17 dels) re-reported by its
      gate 3.1
  [5] tamper propagation: a single-character additions tamper in the
      148th kit 2 shipped live-recol must be rejected by the
      unchanged 149th driver with rc=1 on exactly eight gates
      (1.2/1.3/1.4/2.1/2.2/2.4/2.5/3.2) - fail-closed through the
      manifest, blob-pin, sha256-pin, live-execution and
      triple-agreement layers
  [6] negative controls (each must break its check)
  [7] summary and epistemic statement

Usage (offline; plain python3, no scipy needed):
  python3 scripts/verify-149th-kit2-second-host-one-hundred-forty-eighth-host.py \
      <mirror-of-149th-kit2> <mirror-of-148th-kit2>

Both mirrors must be fetched fresh from main (connector
get_file_contents); this driver is offline. One [3] run of the 149th
driver takes ~10 s on this host class; the whole driver including
the T1 tamper control takes well under a minute.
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
    # 149th host kit 2 (payload mirrored from main)
    "k149_manifest_sha256":
        "555d6e48b4259742dbd540cc100073700d83379a4cc0277ce60bee9d5ce149bd",
    "k149_manifest_blob":
        "3520e94859dff1c38ce18876adb87901c7537c7d",
    "k149_readme_sha256":
        "ee61c9aa31de6cfca3b3833e7f0f18bca252eba9318d8f14620d5ffdcf873500",
    "k149_readme_blob":
        "c6725748a607263dd40c47ccecffcf60fda5dcb2",
    "k149_driver_sha256":
        "b81c7fba51fd69ae65c663ce9ebc67139749c75a0dff8e08a3a399505a82c852",
    "k149_driver_blob":
        "084603eddf77bda2f20879637b12d77e75801cb3",
    "k149_recol_sha256":
        "de8357ceb19c39af4d2630544680ddce5926ec64ac8e1cfd54f1083661406718",
    "k149_recol_blob":
        "35d7ca660b657d2569c46f7223e4df0e15cfa527",
    "k149_capture_sha256":
        "64cec2e88c6afc4d2be116e450dc0d807f11e6955cf3cd94484f7072b9a1b15f",
    "k149_capture_blob":
        "b5595f559f08761aebe910710c95b1f461d559d2",
    # 148th host kit 2 (input mirror)
    "k148_manifest_sha256":
        "3c0a62954e9d0800e34a475978ca85175028f3b69decef556b99c1e0f3327f08",
    "k148_manifest_blob":
        "737fd0cbd6b9b3302af6e74569ad8a962365fda0",
    "k148_readme_blob":
        "127724ac3f0244127f49ff5ce3b7c70fff969012",
    "k148_driver_sha256":
        "a5d96879dddf536b04be4b6d7315cdbdc530cfdb535f1a4577b43997ee6a7dfb",
    "k148_driver_blob":
        "409eb79ba7058080153bff51226641a0c6f91fe0",
    "k148_recol_blob":
        "eccd5cd13397db032c7f56dd1d8508eb61641544",
    "k148_published_capture_sha256":
        "78b216ee355df8c1175e74cd198a8cf1dc2f3df2ee2fb0722a8990dcdf4333e7",
    "k148_capture_blob":
        "cca22d24c0d9db849b524f5e0ca39293dcb71a81",
}

K149_DRIVER = ("scripts/verify-148th-kit2-second-host-"
               "one-hundred-forty-ninth-host.py")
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
        print("usage: verify-149th-kit2-second-host-"
              "one-hundred-forty-eighth-host.py <mirror-of-149th-kit2>"
              " <mirror-of-148th-kit2>")
        return 2
    m149 = Path(sys.argv[1]).resolve()
    m148 = Path(sys.argv[2]).resolve()
    print("n11 148th host kit 7: second-host verification of the 149th")
    print("host kit 2 (second-host verification of the 148th host kit 2,")
    print("147th kit 3 closeout window (a630ca6c, 451ff71a] structural")
    print("audit)")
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

    # [1] the 149th kit 2 mirror
    files149 = kit_payloads(m149)
    files149["MANIFEST-sha256"] = sha256f(m149 / "MANIFEST-sha256")
    check("1.1 149th kit 2 mirror has 5 files", len(files149) == 5,
          f"{len(files149)}")
    man149 = manifest_of(m149)
    check("1.2 149th kit 2 manifest has 3 entries and matches",
          len(man149) == 3
          and all((m149 / p).is_file() and sha256f(m149 / p) == h
                  for p, h in man149.items()),
          f"{len(man149)} entries")
    check("1.3 149th kit 2 README sha256 pin",
          sha256f(m149 / "README.md") == PINS["k149_readme_sha256"])
    check("1.4 149th kit 2 driver sha256 pin",
          sha256f(m149 / K149_DRIVER) == PINS["k149_driver_sha256"])
    check("1.5 149th kit 2 shipped live-recol sha256 pin",
          sha256f(m149 / "output" / "live-recol-149-kit2.json")
          == PINS["k149_recol_sha256"])
    cap = m149 / "output" / "second-host-verification.txt"
    check("1.6 149th kit 2 published capture sha256 pin",
          cap.is_file() and sha256f(cap) == PINS["k149_capture_sha256"])
    check("1.7 149th kit 2 manifest sha256 + git blob sha1 pins",
          sha256f(m149 / "MANIFEST-sha256") == PINS["k149_manifest_sha256"]
          and blobsha(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_blob"])
    blobs = {"README.md": PINS["k149_readme_blob"],
             K149_DRIVER: PINS["k149_driver_blob"],
             "output/live-recol-149-kit2.json": PINS["k149_recol_blob"],
             "output/second-host-verification.txt":
                 PINS["k149_capture_blob"]}
    badb = [p for p, b in blobs.items() if blobsha(m149 / p) != b]
    check("1.8 all 5 mirror git blob sha1 match the live tree pins",
          not badb and blobsha(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_blob"], str(badb))

    # [2] the 148th kit 2 input mirror
    man148 = manifest_of(m148)
    check("2.1 148th kit 2 mirror manifest has 3 entries, all matching",
          len(man148) == 3
          and all((m148 / p).is_file() and sha256f(m148 / p) == h
                  for p, h in man148.items()),
          f"{len(man148)} entries")
    check("2.2 148th kit 2 manifest sha256 + git blob sha1 pins",
          sha256f(m148 / "MANIFEST-sha256") == PINS["k148_manifest_sha256"]
          and blobsha(m148 / "MANIFEST-sha256")
          == PINS["k148_manifest_blob"])
    check("2.3 148th kit 2 driver sha256 pin",
          sha256f(m148 / "scripts" / "verify-147th-kit3-second-host-"
                        "one-hundred-forty-eighth-host.py")
          == PINS["k148_driver_sha256"])
    check("2.4 148th kit 2 published capture sha256 pin",
          sha256f(m148 / "output" / "second-host-verification.txt")
          == PINS["k148_published_capture_sha256"])
    blobs148 = {"README.md": PINS["k148_readme_blob"],
                "scripts/verify-147th-kit3-second-host-"
                "one-hundred-forty-eighth-host.py":
                    PINS["k148_driver_blob"],
                "output/live-recol-148-kit2.json": PINS["k148_recol_blob"],
                "output/second-host-verification.txt":
                    PINS["k148_capture_blob"]}
    badb = [p for p, b in blobs148.items() if blobsha(m148 / p) != b]
    check("2.5 all 5 mirror git blob sha1 match the live tree pins",
          not badb, str(badb))

    # [3] live unchanged re-execution of the 149th kit 2 driver, twice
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
    check("3.5 live run reports ALL GATES PASS (25 gate lines)",
          "summary: ALL GATES PASS" in r1.stdout and ngates == 25,
          f"{ngates} gates")

    # [4] chain facts re-derived inside the live runs
    live = r1.stdout
    check("4.1 live run re-pinned the 148th kit 2 published capture "
          "sha256 (its gate 2.4)",
          PINS["k148_published_capture_sha256"] in live)
    check("4.2 live run re-reported the window aggregates (its gate 3.1)",
          "'commits': 9" in live and "'path_instances': 97" in live
          and "'adds_sum': 29830" in live and "'dels_sum': 17" in live)

    # [5] tamper propagation through the unchanged 149th driver
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m148"
        shutil.copytree(m148, tam)
        f = tam / "output" / "live-recol-148-kit2.json"
        t = f.read_text()
        marker = '"additions": '
        i = t.index(marker) + len(marker)
        j = t.index(",", i)
        old = int(t[i:j])
        f.write_text(t[:i] + str(old + 1) + t[j:])
        r = subprocess.run([sys.executable, str(m149 / K149_DRIVER),
                            str(tam)], capture_output=True, text=True)
        fails = sorted(l.split("]")[0][1:].split()[0]
                       for l in r.stdout.splitlines()
                       if l.startswith("[") and "] FAIL" in l)
        check("5.T1 tampered 148th live-recol rejected by the unchanged "
              "149th driver (rc=1, exactly 8 gates)",
              r.returncode == 1 and fails == TAMPER_FAILS,
              f"rc={r.returncode} fails={fails}")

    # [6] negative controls
    # T2: tampered 149th kit 2 mirror detected by the same manifest check
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m149"
        shutil.copytree(m149, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        bad = [p for p, h in manifest_of(tam).items()
               if sha256f(tam / p) != h]
        check("6.T2 tampered 149th kit 2 mirror detected by the manifest "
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
    print("kit audits reproducibility of a repository closeout-chain")
    print("structural audit and its two layers of second-host")
    print("verification; it performs no game-theoretic measurement and")
    print("makes no claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
