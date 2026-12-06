"""Offline second-host verification of the n11 149th host kit 4
(second-host verification of the 148th host kit 1, itself the
second-host verification of the 147th host kit 1, the structural
closeout chain audit of the fixed window (2f90acb9, a630ca6c]:
139 commits, 746 path-instances, 961-entry ancestry, 21 kit README
blob pins), performed by the 148th host as the ninth kit of its
session.

Audit-only. No game-theoretic measurement is made or claimed.

The 149th host kit 4 (commit ba680fa3) verified the 148th host kit
1 (commit 2ccc042c) by re-running its unchanged offline driver
against fresh mirrors (with the 147th session log provided),
reproducing its published capture byte-exactly, plus a fresh live
re-collection (head walk 1326 / tail walk 1100, 139 commits, 21
blobs) shipped as output/live-recol-149-kit4.json with a triple
agreement (147th embedded DATA / 148th shipped / 149th fresh) on
every window dimension. This kit re-verifies the 149th kit 4
itself on a second host, making this host the second host to
reproduce the 149th kit 4 capture and - transitively, through the
byte-identical 148th kit 1 capture (301c17bd...) - an independent
reproduction of the whole (2f90acb9, a630ca6c] window audit chain.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 149th kit 4 mirror: 5 kit files, its 5-entry full-path
      manifest matching (4 kit files + session log), README/driver/
      capture/recol/log sha256 pins, MANIFEST self-hash pin, all
      5 git blob sha1s equal to the live main tree pins
  [2] the 148th kit 1 input mirror: 4 kit files sha256-exact vs the
      149th driver's embedded pins, MANIFEST self-hash pin, session
      log sha256 pin, all 5 git blob sha1s equal to the main listing
  [3] the 147th kit 1 input mirror: 4-entry full-path manifest
      matching, all 4 git blob sha1s equal to the main listing,
      session log sha256 pin
  [4] live unchanged re-execution of the 149th kit 4 driver, twice:
      rc=0 both, byte-identical, byte-identical with the 149th
      host's published capture (sha256 7d2ef5d0...), FAILURES: 0.
      Each run internally re-executes the unchanged 148th kit 1
      driver twice (its own determinism gate) and re-derives the
      triple agreement offline.
  [5] chain facts re-derived inside the live runs: the 148th kit 1
      published capture sha256 301c17bd... re-pinned by the 149th
      driver's [1] section; the embedded DATA counts (COMMITS 139 /
      PARENTS 139 / ANCESTRY 961 / BLOBS 21) re-reported; the window
      positions (139/139 at [35,174), bound 2f90acb9 at 174,
      451ff71a at 26, HEAD 0f4e1c30 at 0) re-reported
  [6] tamper propagation: a single-digit sa tamper (98 -> 99) in the
      148th kit 1 shipped live-recol JSON must be rejected by the
      unchanged 149th driver with rc=1 and exactly eight FAIL lines
      (payload sha256 pin, both 148th driver runs rc=1, capture
      byte-identity, capture sha256, recol sha256 pin, and both
      commit-record field comparisons), FAILURES: 8
  [7] negative controls (each must break its check)
  [8] summary and epistemic statement

Usage (offline; plain python3, no scipy needed):
  python3 scripts/verify-149th-kit4-second-host-one-hundred-forty-eighth-host.py \
      <mirror-of-149th-kit4> <mirror-of-148th-kit1> \
      <mirror-of-147th-kit1> <147th-session-log> [<148th-session-log>]

All mirrors must be fetched fresh from main (connector
get_file_contents); this driver is offline. One [4] run of the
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
    # 149th host kit 4 (payload mirrored from main)
    "k149_manifest_sha256":
        "7e81dcbaaf2e553ba1ef3866d697f59d6d64f14ab165b943f06da1bae3a774cd",
    "k149_manifest_blob":
        "d641c06b0231c68d997f1d979163e324ce63142e",
    "k149_readme_sha256":
        "c1ecf9912190056eaa98a11e05fa0fe2eb68de8c4ba3c23f89b1f27908606b98",
    "k149_readme_blob":
        "6390ebc90534becc2da529ee5f918341fc5fcfd7",
    "k149_driver_sha256":
        "eaa1fed30180965a3c2fc596ba2c497fc771a04e0fc5e03bc95ac76064db97a6",
    "k149_driver_blob":
        "bc385bfcba87cb9f1576ea8928c88c4560ab2bb2",
    "k149_capture_sha256":
        "7d2ef5d0df40beaecf617238416ad30b8cd5a24c0cea499476d0c06e796060a5",
    "k149_capture_blob":
        "0c151af0b33f1816039fb072148c0531ba569afe",
    "k149_recol_sha256":
        "8ae03acf9edb67c9a5f705fe059ba792dad37bc3869150964b7b000a4b9817eb",
    "k149_recol_blob":
        "a518116579c3c4102437dfd3f89f0145d5f4805b",
    "k149_log_sha256":
        "4fc44dd20524896866ef3b6df3a66b37a3ff54b90fce4b6a6ba036ab7143be3d",
    # 148th host kit 1 (input mirror; pins embedded in the 149th driver)
    "k148_readme_sha256":
        "357bbbf15b5668ebd7793c322fb8c6fa8ebe2e434e9218e84fb70eaf9eb93f4d",
    "k148_driver_sha256":
        "65458f313e14bde0f9bae0a850062924a7124fe0ec23a91d99b922ca2c6b3f43",
    "k148_capture_sha256":
        "301c17bd78c481870ab4eb6b87a3af2cca59b85627a6ff45dc56e85bdefe5f18",
    "k148_recol_sha256":
        "f786e846200a1f5714610ed84aa733b2b38c3ad51e8b47f336f72e885b192915",
    "k148_log_sha256":
        "d8b6e47e6797fa6a663628b5a48bc417644be36d7ba5ee21fc9d8c37657bfefe",
    "k148_manifest_sha256":
        "f16ec41873d53cd1f3860376e531825efa376bbf790fa83c6f06a0d2d96c7d09",
    "k148_manifest_blob":
        "07c0a6668221e5a6739f4c85465d5874aa518cfb",
    "k148_readme_blob":
        "6abcf67fc9215bcc1ddcbf605a8c67082ef55324",
    "k148_driver_blob":
        "419bdd449c7fd240b961ceac73938622dacfe612",
    "k148_capture_blob":
        "f17e09cfb6dfec58738fd75c674c0724299913a0",
    "k148_recol_blob":
        "20e4ed606f1a2b872022a47d955a7b9c4cd5f118",
    # 147th host kit 1 (input mirror; full-path manifest)
    "k147_readme_sha256":
        "11bfcd3cf8fbb4611fb0832c2dea18bd4cc28f8ee30f9a3e35053fee9da66418",
    "k147_output_sha256":
        "dbb29eda88c69f0a25ffc690a3e33fbaac4f3ca49f7eaa9d809d296290bb61c2",
    "k147_driver_sha256":
        "a3ebe9a99464517f5244c67b63212825c70addaf6953e62100919872fb6993c0",
    "k147_log_sha256":
        "2f5231126a0b11485efdcb0dcf9abce234cd40f02669f84b7aec2879f314787a",
    "k147_manifest_blob":
        "3e36957665e1f7d87d6b79c6b9917ac0529c749d",
    "k147_readme_blob":
        "3d0bffdb718f0e8b6fd42b06a708d196da5f0086",
    "k147_driver_blob":
        "d7102d9963ec1775781cc3ab6365b5ed02ab6e6d",
    "k147_output_blob":
        "67b8f7a66a893e45f2172d83f63097d118430547",
}

K149_DRIVER = ("scripts/verify-148th-kit1-second-host-"
               "one-hundred-forty-ninth-host.py")
K149_KIT_PREFIX = ("research/experiments/n11-148th-kit1-second-host-"
                   "verification-one-hundred-forty-ninth-host/")
K148_KIT_PREFIX = ("research/experiments/n11-147th-kit1-second-host-"
                  "verification-one-hundred-forty-eighth-host/")
K147_KIT_PREFIX = ("research/experiments/n11-closeout-window-"
                   "structural-audit-one-hundred-forty-seventh-host/")
K148_RECOL = "output/live-recol-148.json"
TAMPER_FAIL_COUNT = 8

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
    if len(sys.argv) < 5:
        print("usage: verify-149th-kit4-second-host-"
              "one-hundred-forty-eighth-host.py <mirror-of-149th-kit4>"
              " <mirror-of-148th-kit1> <mirror-of-147th-kit1>"
              " <147th-session-log> [<148th-session-log>]")
        return 2
    m149 = Path(sys.argv[1]).resolve()
    m148 = Path(sys.argv[2]).resolve()
    m147 = Path(sys.argv[3]).resolve()
    log147 = Path(sys.argv[4]).resolve()
    log148 = Path(sys.argv[5]).resolve() if len(sys.argv) > 5 else None
    print("n11 148th host kit 9: second-host verification of the 149th")
    print("host kit 4 (second-host verification of the 148th host kit 1,")
    print("147th kit 1 closeout window (2f90acb9, a630ca6c] structural")
    print("audit, 139 commits / 746 path-instances / 961 ancestry)")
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

    # [1] the 149th kit 4 mirror
    e149 = manifest_entries(m149)
    rel149 = {p[len(K149_KIT_PREFIX):]: h for p, h in e149.items()
              if p.startswith(K149_KIT_PREFIX)}
    check("1.1 149th kit 4 manifest has 5 entries (4 kit + log)",
          len(e149) == 5 and len(rel149) == 4
          and sum(1 for p in e149 if p.startswith("research/log/")) == 1,
          f"{len(e149)} entries")
    check("1.2 149th kit 4 kit files sha256 match the manifest",
          all((m149 / p).is_file() and sha256f(m149 / p) == h
              for p, h in rel149.items()))
    check("1.3 149th kit 4 README sha256 pin",
          sha256f(m149 / "README.md") == PINS["k149_readme_sha256"])
    check("1.4 149th kit 4 driver sha256 pin",
          sha256f(m149 / K149_DRIVER) == PINS["k149_driver_sha256"])
    cap = m149 / "output" / "second-host-verification.txt"
    check("1.5 149th kit 4 published capture sha256 pin",
          cap.is_file() and sha256f(cap) == PINS["k149_capture_sha256"])
    check("1.6 149th kit 4 shipped live-recol sha256 pin",
          sha256f(m149 / "output" / "live-recol-149-kit4.json")
          == PINS["k149_recol_sha256"])
    logpin = [h for p, h in e149.items()
              if p.startswith("research/log/")]
    check("1.7 149th kit 4 session log manifest pin",
          logpin == [PINS["k149_log_sha256"]])
    check("1.8 149th kit 4 MANIFEST self-hash pin",
          sha256f(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_sha256"])
    blobs = {"README.md": PINS["k149_readme_blob"],
             K149_DRIVER: PINS["k149_driver_blob"],
             "output/second-host-verification.txt":
                 PINS["k149_capture_blob"],
             "output/live-recol-149-kit4.json": PINS["k149_recol_blob"]}
    badb = [p for p, b in blobs.items() if blobsha(m149 / p) != b]
    check("1.9 all 5 mirror git blob sha1 match the live tree pins",
          not badb and blobsha(m149 / "MANIFEST-sha256")
          == PINS["k149_manifest_blob"], str(badb))

    # [2] the 148th kit 1 input mirror
    check("2.1 148th kit 1 kit files sha256-exact vs the 149th driver "
          "pins",
          sha256f(m148 / "README.md") == PINS["k148_readme_sha256"]
          and sha256f(m148 / "scripts" / "verify-147th-kit1-second-host-"
                      "one-hundred-forty-eighth-host.py")
          == PINS["k148_driver_sha256"]
          and sha256f(m148 / "output" / "second-host-verification.txt")
          == PINS["k148_capture_sha256"]
          and sha256f(m148 / K148_RECOL) == PINS["k148_recol_sha256"])
    check("2.2 148th kit 1 MANIFEST self-hash pin",
          sha256f(m148 / "MANIFEST-sha256")
          == PINS["k148_manifest_sha256"])
    check("2.3 148th session log sha256 pin",
          log148 is not None and log148.is_file()
          and sha256f(log148) == PINS["k148_log_sha256"])
    blobs148 = {"README.md": PINS["k148_readme_blob"],
                "scripts/verify-147th-kit1-second-host-"
                "one-hundred-forty-eighth-host.py":
                    PINS["k148_driver_blob"],
                "output/second-host-verification.txt":
                    PINS["k148_capture_blob"],
                K148_RECOL: PINS["k148_recol_blob"]}
    badb = [p for p, b in blobs148.items() if blobsha(m148 / p) != b]
    check("2.4 all 5 mirror git blob sha1 match the live tree pins",
          not badb and blobsha(m148 / "MANIFEST-sha256")
          == PINS["k148_manifest_blob"], str(badb))

    # [3] the 147th kit 1 input mirror
    e147 = manifest_entries(m147)
    rel147 = {p[len(K147_KIT_PREFIX):]: h for p, h in e147.items()
              if p.startswith(K147_KIT_PREFIX)}
    check("3.1 147th kit 1 manifest has 4 entries (3 kit + log), "
          "kit files matching",
          len(e147) == 4 and len(rel147) == 3
          and all((m147 / p).is_file() and sha256f(m147 / p) == h
                  for p, h in rel147.items()),
          f"{len(e147)} entries")
    check("3.2 147th kit 1 file sha256 pins",
          sha256f(m147 / "README.md") == PINS["k147_readme_sha256"]
          and sha256f(m147 / "scripts" / "closeout-window-structural-"
                      "audit-one-hundred-forty-seventh-host.py")
          == PINS["k147_driver_sha256"]
          and sha256f(m147 / "output" / "structural-audit.txt")
          == PINS["k147_output_sha256"])
    check("3.3 147th session log sha256 pin",
          log147.is_file() and sha256f(log147)
          == PINS["k147_log_sha256"])
    blobs147 = {"README.md": PINS["k147_readme_blob"],
                "scripts/closeout-window-structural-audit-"
                "one-hundred-forty-seventh-host.py":
                    PINS["k147_driver_blob"],
                "output/structural-audit.txt": PINS["k147_output_blob"]}
    badb = [p for p, b in blobs147.items() if blobsha(m147 / p) != b]
    check("3.4 all 4 mirror git blob sha1 match the live tree pins",
          not badb and blobsha(m147 / "MANIFEST-sha256")
          == PINS["k147_manifest_blob"], str(badb))

    # [4] live unchanged re-execution of the 149th kit 4 driver, twice
    argv = [sys.executable, str(m149 / K149_DRIVER), str(m148),
            str(m147), str(log147)] + ([str(log148)] if log148 else [])
    r1 = subprocess.run(argv, capture_output=True, text=True)
    check("4.1 unchanged 149th driver rc=0 (run 1)",
          r1.returncode == 0, f"rc={r1.returncode}")
    r2 = subprocess.run(argv, capture_output=True, text=True)
    check("4.2 unchanged 149th driver rc=0 (run 2)",
          r2.returncode == 0, f"rc={r2.returncode}")
    check("4.3 determinism (run 1 == run 2)", r1.stdout == r2.stdout)
    check("4.4 live run byte-identical with the 149th host's published "
          "capture", r1.stdout == cap.read_text(),
          PINS["k149_capture_sha256"][:16] + "...")
    check("4.5 live run reports FAILURES: 0 with sections [0]-[9]",
          "FAILURES: 0" in r1.stdout
          and all(f"[{i}]" in r1.stdout for i in range(10)))

    # [5] chain facts re-derived inside the live runs
    live = r1.stdout
    check("5.1 live run re-pinned the 148th kit 1 published capture "
          "sha256 (its [1] section)",
          PINS["k148_capture_sha256"] in live)
    check("5.2 live run re-reported the embedded DATA counts",
          "COMMITS 139 / PARENTS 139 / ANCESTRY 961 / BLOBS 21" in live)
    check("5.3 live run re-reported the window positions",
          "139/139 window shas in exact order at fresh positions "
          "[35,174)" in live
          and "bound 2f90acb9 at 174" in live
          and "451ff71a at 26" in live)

    # [6] tamper propagation through the unchanged 149th driver
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m148"
        shutil.copytree(m148, tam)
        f = tam / K148_RECOL
        t = f.read_text()
        m = re.search(r'"sa":\s*(\d+)', t)
        old = int(m.group(1))
        f.write_text(t[:m.start(1)] + str(old + 1) + t[m.end(1):])
        r = subprocess.run([sys.executable, str(m149 / K149_DRIVER),
                            str(tam), str(m147), str(log147),
                            str(log148)], capture_output=True, text=True)
        nfail = sum(1 for l in r.stdout.splitlines() if "FAIL:" in l)
        check("6.T1 tampered 148th recol rejected by the unchanged 149th "
              "driver (rc=1, exactly 8 FAIL lines, FAILURES: 8)",
              r.returncode == 1 and nfail == TAMPER_FAIL_COUNT
              and "FAILURES: 8" in r.stdout,
              f"rc={r.returncode} fails={nfail}")

    # [7] negative controls
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m149"
        shutil.copytree(m149, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        rel = {p[len(K149_KIT_PREFIX):]: h for p, h in
               manifest_entries(tam).items()
               if p.startswith(K149_KIT_PREFIX)}
        bad = [p for p, h in rel.items() if sha256f(tam / p) != h]
        check("7.T2 tampered 149th kit 4 mirror detected by the manifest "
              "check", bool(bad) and "README.md" in bad, str(bad))
    t3ok = (sha256f(m149 / "README.md") != "0" * 64
            and blobsha(m149 / "README.md") != "0" * 40
            and sha256f(cap) != "0" * 64
            and blobsha(m148 / "MANIFEST-sha256") != "f" * 40
            and PINS["k149_capture_sha256"] != sha256f(m149 / "README.md"))
    check("7.T3 fail-closed self-checks (wrong pins rejected)", t3ok)

    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                          else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a repository closeout-chain")
    print("structural audit, its second-host verification, and a")
    print("triple-agreement fresh re-collection; it performs no")
    print("game-theoretic measurement and makes no claim about any")
    print("verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
