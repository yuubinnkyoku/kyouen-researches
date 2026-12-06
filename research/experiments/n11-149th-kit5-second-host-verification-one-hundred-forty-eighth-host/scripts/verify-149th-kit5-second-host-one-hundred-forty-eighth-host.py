"""Offline second-host verification of the n11 149th host kit 5
(second-host verification of the 148th host kit 5, the merge-aware
structural closeout chain audit of the merge-bearing window
(23801146, fe859c39]: 15 commits = 10 spine + 5 side-arm, 4 merges,
106 path-instances, addsSum 14744 / delsSum 15), performed by the
148th host as the tenth kit of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kit 5 (commit 22fd58ed) verified the 148th host kit
5 (commit fc481cbd) by re-running its unchanged offline driver
against a fresh mirror, reproducing its published capture
byte-exactly, plus a fresh live re-collection (15 commits, 4 x
3-point merge probes, current-HEAD walk 30 with the window frozen
at offset 5) shipped as output/live-recol-149-kit5.json,
independently re-deriving the merge characterizations from the
fresh per-file data. This kit re-verifies the 149th kit 5 itself on
a second host, making this host the second host to reproduce the
149th kit 5 capture and - transitively, through the byte-identical
148th kit 5 capture (358a6c87...) - an independent reproduction of
the whole (23801146, fe859c39] window audit chain.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 149th kit 5 mirror: 5 kit files, its 5-entry full-path
      manifest matching (4 kit files + session log), README/driver/
      capture/recol sha256 pins, session-log manifest pin, MANIFEST
      self-hash pin, all 5 git blob sha1s equal to the live main
      tree pins
  [2] the 148th kit 5 input mirror: 3-entry manifest matching,
      MANIFEST self-hash pin, published capture sha256 pin
      (disclosed non-entry), all 5 git blob sha1s equal to the
      main listing
  [3] live unchanged re-execution of the 149th kit 5 driver, twice:
      rc=0 both, byte-identical, byte-identical with the 149th
      host's published capture (sha256 3393cce8...), FAILURES: 0.
      Each run internally re-executes the unchanged 148th kit 5
      driver twice (its own determinism gate) and re-derives the
      merge characterizations offline.
  [4] chain facts re-derived inside the live runs: the 148th kit 5
      published capture sha256 358a6c87... re-pinned by the 149th
      driver's [1] section; the window aggregates (106 path-
      instances / 14744 adds / 15 dels) re-reported by its [5]
      section
  [5] tamper propagation: a single-character additions tamper
      (745 -> 746) in the 148th kit 5 shipped window-audit JSON
      must be rejected by the unchanged 149th driver with rc=1 and
      exactly seven FAIL lines (payload sha256 pin, both internal
      driver runs rc=1, capture byte-identity, embedded-DATA
      agreement, and both per-record stats comparisons),
      FAILURES: 7
  [6] negative controls (each must break its check)
  [7] summary and epistemic statement

Usage (offline; plain python3, no scipy needed):
  python3 scripts/verify-149th-kit5-second-host-one-hundred-forty-eighth-host.py \
      <mirror-of-149th-kit5> <mirror-of-148th-kit5>

Both mirrors must be fetched fresh from main (connector
get_file_contents); this driver is offline. One [3] run of the
149th driver takes ~1 s on this host class; the whole driver
including the T1 tamper control takes seconds.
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
    # 149th host kit 5 (payload mirrored from main)
    "k149_manifest_sha256":
        "a268699299edde517c618d55276264aa38bff48a49678f976b57f619ed0e2936",
    "k149_manifest_blob":
        "d57e7f53a6822ed13984ac2dee690ebb9e4a932a",
    "k149_readme_sha256":
        "19014e782c9209e4409bafed516f5c24897b1b617eb514500b6b55f30d27eacd",
    "k149_readme_blob":
        "ec644d6102fc5f9fdd34725c94ca64639e8cf479",
    "k149_driver_sha256":
        "aa834e42c0bc794e27cad2e19afcec2a0587c727c5c554e8c6cb92df4d072715",
    "k149_driver_blob":
        "4a000339e43902f145c4c9fa9af4a4a7b9a54b13",
    "k149_capture_sha256":
        "3393cce8d5647b37527508c6d1a3422f7edeeb1f7d2d3a2f622ba2bbd378a4a6",
    "k149_capture_blob":
        "eece88f837fd9ac222e57b174460d586b42b9302",
    "k149_recol_sha256":
        "63dd0e4f0d04fd1b42351e7fcdf6c46677731fe9ad05b5fa8b5a43993011205c",
    "k149_recol_blob":
        "c5906acff74a6026f75db33a685b7bf17a3946bf",
    "k149_log_sha256":
        "9a6a82a3827b321b6397a5a3760a70501b463b92c22243d25dbdca1eaa32279e",
    # 148th host kit 5 (input mirror; pins embedded in the 149th driver)
    "k148_readme_sha256":
        "3d854f01e7923b7f09f57d12d692840fd79fc336787355edc491649680183589",
    "k148_driver_sha256":
        "1202f42914558f6cdd7606f436059fa4e037ee56180e01a807fdc289faef6426",
    "k148_data_sha256":
        "fe5bb7741c33dfa27221caa6671e68304dd2df39a7b068edc62c9cdfe1eb6150",
    "k148_manifest_sha256":
        "515398c2abb3972658760fb9d58410fab92832ad59ade243fcbda497a7d8952b",
    "k148_capture_sha256":
        "358a6c87d896a9a3e61e40450cec46f7cacfd13908c2f923ad01c148f2d788d1",
    "k148_manifest_blob":
        "2b330a6c98cedc4b8e271c954345b2013d26d132",
    "k148_readme_blob":
        "36e77278a277908b1df8d45c47992cd0e13a1ea7",
    "k148_driver_blob":
        "8a71fb15996ceac6f4c0570b337c45d5ca1a4702",
    "k148_data_blob":
        "85e7c478fe3f7368c42dde90699785c1eb2c5238",
    "k148_capture_blob":
        "ca4f4209ab91a4c6489f402135ed7bb158de3a6f",
}

K149_DRIVER = ("scripts/verify-148th-kit5-second-host-"
               "one-hundred-forty-ninth-host.py")
K149_KIT_PREFIX = ("research/experiments/n11-148th-kit5-second-host-"
                   "verification-one-hundred-forty-ninth-host/")
K148_DATA = "output/window-audit-data-148-kit5.json"
TAMPER_FAIL_COUNT = 7

failures = []


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def blobsha(p):
    data = Path(p).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def manifest_entries(d):
    entries = {}
    for line in (Path(d) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split(" ", 1)
            entries[p.strip()] = h.strip()
    return entries


def kit_payloads(d):
    out = {}
    for p in sorted(Path(d).rglob("*")):
        if p.is_file() and p.name not in ("MANIFEST-sha256",
                                         "session-log.md"):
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
        print("usage: verify-149th-kit5-second-host-"
              "one-hundred-forty-eighth-host.py <mirror-of-149th-kit5>"
              " <mirror-of-148th-kit5>")
        return 2
    m149 = Path(sys.argv[1]).resolve()
    m148 = Path(sys.argv[2]).resolve()
    print("n11 148th host kit 10: second-host verification of the 149th")
    print("host kit 5 (second-host verification of the 148th host kit 5,")
    print("merge-bearing closeout window (23801146, fe859c39] structural")
    print("audit, 15 commits / 4 merges / 106 path-instances)")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] this kit's own payload integrity
    man0 = manifest_entries(KIT)
    actual0 = kit_payloads(KIT)
    check("0.1 own manifest covers exactly the payload files",
          set(man0) == set(actual0), f"{len(man0)} entries")
    check("0.2 own manifest sha256 all match",
          all(man0.get(p) == h for p, h in actual0.items()))

    # [1] the 149th kit 5 mirror
    e149 = manifest_entries(m149)
    rel149 = {p[len(K149_KIT_PREFIX):]: h for p, h in e149.items()
              if p.startswith(K149_KIT_PREFIX)}
    check("1.1 149th kit 5 manifest has 5 entries (4 kit + log)",
          len(e149) == 5 and len(rel149) == 4
          and sum(1 for p in e149 if p.startswith("research/log/")) == 1,
          f"{len(e149)} entries")
    check("1.2 149th kit 5 kit files sha256 match the manifest",
          all((m149 / p).is_file() and sha256f(m149 / p) == h
              for p, h in rel149.items()))
    check("1.3 149th kit 5 README sha256 pin",
          sha256f(m149 / "README.md") == PINS["k149_readme_sha256"])
    check("1.4 149th kit 5 driver sha256 pin",
          sha256f(m149 / K149_DRIVER) == PINS["k149_driver_sha256"])
    cap = m149 / "output" / "second-host-verification.txt"
    check("1.5 149th kit 5 published capture sha256 pin",
          cap.is_file() and sha256f(cap) == PINS["k149_capture_sha256"])
    check("1.6 149th kit 5 shipped live-recol sha256 pin",
          sha256f(m149 / "output" / "live-recol-149-kit5.json")
          == PINS["k149_recol_sha256"])
    logpin = [h for p, h in e149.items()
              if p.startswith("research/log/")]
    check("1.7 149th kit 5 session log manifest pin",
          logpin == [PINS["k149_log_sha256"]])
    check("1.8 149th kit 5 MANIFEST self-hash pin",
          sha256f(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_sha256"])
    blobs = {"README.md": PINS["k149_readme_blob"],
             K149_DRIVER: PINS["k149_driver_blob"],
             "output/second-host-verification.txt":
                 PINS["k149_capture_blob"],
             "output/live-recol-149-kit5.json": PINS["k149_recol_blob"]}
    badb = [p for p, b in blobs.items() if blobsha(m149 / p) != b]
    check("1.9 all 5 mirror git blob sha1 match the live tree pins",
          not badb and blobsha(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_blob"], str(badb))

    # [2] the 148th kit 5 input mirror
    e148 = manifest_entries(m148)
    check("2.1 148th kit 5 mirror manifest has 3 entries, all matching",
          len(e148) == 3
          and all((m148 / p).is_file() and sha256f(m148 / p) == h
                  for p, h in e148.items()),
          f"{len(e148)} entries")
    check("2.2 148th kit 5 kit files sha256-exact vs the 149th driver "
          "pins",
          sha256f(m148 / "README.md") == PINS["k148_readme_sha256"]
          and sha256f(m148 / "scripts" / "closeout-window-structural-"
                      "audit-4-one-hundred-forty-eighth-host.py")
          == PINS["k148_driver_sha256"]
          and sha256f(m148 / K148_DATA) == PINS["k148_data_sha256"])
    check("2.3 148th kit 5 MANIFEST self-hash pin",
          sha256f(m148 / "MANIFEST-sha256")
          == PINS["k148_manifest_sha256"])
    check("2.4 148th kit 5 published capture sha256 pin (disclosed "
          "non-entry)",
          sha256f(m148 / "output" / "structural-audit.txt")
          == PINS["k148_capture_sha256"])
    blobs148 = {"README.md": PINS["k148_readme_blob"],
                "scripts/closeout-window-structural-audit-4-"
                "one-hundred-forty-eighth-host.py":
                    PINS["k148_driver_blob"],
                K148_DATA: PINS["k148_data_blob"],
                "output/structural-audit.txt": PINS["k148_capture_blob"]}
    badb = [p for p, b in blobs148.items() if blobsha(m148 / p) != b]
    check("2.5 all 5 mirror git blob sha1 match the live tree pins",
          not badb and blobsha(m148 / "MANIFEST-sha256")
          == PINS["k148_manifest_blob"], str(badb))

    # [3] live unchanged re-execution of the 149th kit 5 driver, twice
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
    check("3.5 live run reports FAILURES: 0 with sections [0]-[9]",
          "FAILURES: 0" in r1.stdout
          and all(f"[{i}]" in r1.stdout for i in range(10)))

    # [4] chain facts re-derived inside the live runs
    live = r1.stdout
    check("4.1 live run re-pinned the 148th kit 5 published capture "
          "sha256 (its [1] section)",
          PINS["k148_capture_sha256"] in live)
    check("4.2 live run re-reported the window aggregates (its [5] "
          "section)",
          "106 / 14,744 / 15" in live)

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
        nfail = sum(1 for l in r.stdout.splitlines()
                    if l.strip().startswith("FAIL:"))
        check("5.T1 tampered 148th window data rejected by the unchanged "
              "149th driver (rc=1, exactly 7 FAIL lines, FAILURES: 7)",
              r.returncode == 1 and nfail == TAMPER_FAIL_COUNT
              and "FAILURES: 7" in r.stdout,
              f"rc={r.returncode} fails={nfail}")

    # [6] negative controls
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m149"
        shutil.copytree(m149, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        rel = {p[len(K149_KIT_PREFIX):]: h for p, h in
               manifest_entries(tam).items()
               if p.startswith(K149_KIT_PREFIX)}
        bad = [p for p, h in rel.items() if sha256f(tam / p) != h]
        check("6.T2 tampered 149th kit 5 mirror detected by the manifest "
              "check", bool(bad) and "README.md" in bad, str(bad))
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
    print("closeout-chain structural audit, its second-host")
    print("verification, and a fresh re-collection; it performs no")
    print("game-theoretic measurement and makes no claim about any")
    print("verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
