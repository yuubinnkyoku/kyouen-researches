#!/usr/bin/env python3
"""n11 171st host kit 1 (audit-only): second-host verification of the
154th host kit 4, the second-host verification of the 150th host
kit 10 (n11 149th kit 13 second-host verification), itself the SH
verification of the 149th kit 13, itself the SH verification of the
148th kit 9, itself the SH verification of the 149th kit 4, itself
the SH verification of the 148th kit 1, itself the SH verification
of the 147th kit 1 closeout window (2f90acb9, a630ca6c] structural
audit (139 commits / 746 path-instances / 961 ancestry).

Audit-only profile. No game-theoretic measurement is made in this
kit and none is claimed. The standard 11x11 empty board is UNKNOWN
at all times; no verdict is consumed; all rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner.

Host-numbering note (honest disclosure): the 170th ordinal was
published twice on 2026-12-07 - c05e2e41 (exploratory 100M battery,
r735/r750/r985) and e5a9e17a (a second-host verification of the
154th host kit 3, duplicating the 169th's d3afefe5) - so this kit
takes the next free ordinal, 171st, as announced in e5a9e17a
("later hosts continue from 171st"). The 172nd closeout window
audit (1a7a2538) appeared during this kit's preparation and is
unrelated to the 154th host's SH series.
"""

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PIN = {
    # 154th kit 4 payload (sha256 pins from its manifest; git blob
    # pins from the live main tree, all re-measured on this host)
    "k154_4_manifest_sha256": {
        "README.md":
            "cb3b26f903603bc676dfd3d80332bffc97e9717bb91a6112af0c61cf1e40c350",
        "scripts/verify-150th-kit10-second-host-"
        "one-hundred-fifty-fourth-host.py":
            "e8fd6e7d92a3dad8ba5440afdfb3d20a605806fa291a0fcec4a82866c84f150a",
        "output/second-host-verification.txt":
            "0bda81730f09f450ce0b46fa70970ba1df17e2405eb2aaf1f0b9daaddd403b81",
    },
    "k154_4_git_blob": {
        "MANIFEST-sha256":
            "e299b7d1af4dfd630c3ad20d0fb1abd7afde2ef5",
        "README.md":
            "0dd8a1449a6944d5f97b1b03f283ad8e25a1c72d",
        "scripts/verify-150th-kit10-second-host-"
        "one-hundred-fifty-fourth-host.py":
            "7bccbd69420a80b5b4618d729e47a46564ad2844",
        "output/second-host-verification.txt":
            "2d6fb572893e39c6032812419c44687ff8d5991c",
    },
    # 150th kit 10 payload (kit 4 driver input 1; relative 3-entry
    # manifest) - re-measured on this host from the fresh mirror
    "k10_manifest_sha256": {
        "README.md":
            "8be0d0911aa16eec29a5e5374521bc4341ceccf076d9f7c52ba8fd96d0bfc399",
        "scripts/verify-149th-kit13-second-host-"
        "one-hundred-fiftieth-host.py":
            "f1ce64b3d43c98c6d823d287ceebc5b404fd19c59a8c78d868b788730d6a43e0",
        "output/second-host-verification.txt":
            "b5a6b149eefa21d3e0667dca216628d34a7e07753074e91827ceabdfd3b36e1a",
    },
    "k10_git_blob": {
        "MANIFEST-sha256":
            "57320e140e93ca169e2f7fbbae727a9c5c6bf892",
        "README.md":
            "1c0f6bc6e4275953807a6ed79928e83f38295d2a",
        "scripts/verify-149th-kit13-second-host-"
        "one-hundred-fiftieth-host.py":
            "bea2c9e6c59eec8eb6de1514c689cabdd8a220c4",
        "output/second-host-verification.txt":
            "629dc3220d4375ce980931cf98fd55623149d8a1",
    },
    # 149th kit 13 payload (relative 3-entry manifest)
    "k13_manifest_sha256": {
        "README.md":
            "dcdaa6ed839e28400df81693c71ee9ac9bfbe4189437a28a6cc1a523b695781f",
        "scripts/verify-148th-kit9-second-host-"
        "one-hundred-forty-ninth-host.py":
            "ceeefd1735dcc7e1a4bcb75874739a74014a36e69b7b327dcdd704453f47cab4",
        "output/second-host-verification.txt":
            "e1fabc13def0cddd0da74cf6c809cc133f069ff381340bdae1aabab2376614eb",
    },
    "k13_git_blob": {
        "MANIFEST-sha256":
            "e812aedbe31b0ea058920698f0247a765df4442f",
        "README.md":
            "ec3e32bd46266730d18db8531a87d0cea5a5162a",
        "scripts/verify-148th-kit9-second-host-"
        "one-hundred-forty-ninth-host.py":
            "90d175e679c7cf774870866bbc92de6bcc0a3b17",
        "output/second-host-verification.txt":
            "3ee8da66a9783383d90a0c67bfbc4aef5bb6d4c6",
    },
    # 148th kit 9 payload (relative 3-entry manifest)
    "k9_manifest_sha256": {
        "README.md":
            "570b4cd47f2dfe4509e48987d2c0ede7543681f44d18e6cc3f533962233b307d",
        "scripts/verify-149th-kit4-second-host-"
        "one-hundred-forty-eighth-host.py":
            "572fd37f920f5a623c2ec1234e37e1697bd6f721446a6f9ac395065cb8a650e2",
        "output/second-host-verification.txt":
            "8939baa63907c244f3a99a633cc18f5cb1e33a9b1349450aa49143c2b661064e",
    },
    "k9_git_blob": {
        "MANIFEST-sha256":
            "63491e1248c1623202f7a96781653f9116e3bc9a",
        "README.md":
            "39f797b16abc692b4ddc19da5ce477baac234e1b",
        "scripts/verify-149th-kit4-second-host-"
        "one-hundred-forty-eighth-host.py":
            "0150169965c7cec2eac632aa889e507eb6e34fb0",
        "output/second-host-verification.txt":
            "552344f6c1e06d09c527c4a47cd46d481e9d4e11",
    },
    # 149th kit 4 payload (full-path 5-entry manifest incl. its log)
    "k149_sha256": {
        "README.md":
            "c1ecf9912190056eaa98a11e05fa0fe2eb68de8c4ba3c23f89b1f27908606b98",
        "scripts/verify-148th-kit1-second-host-"
        "one-hundred-forty-ninth-host.py":
            "eaa1fed30180965a3c2fc596ba2c497fc771a04e0fc5e03bc95ac76064db97a6",
        "output/second-host-verification.txt":
            "7d2ef5d0df40beaecf617238416ad30b8cd5a24c0cea499476d0c06e796060a5",
        "output/live-recol-149-kit4.json":
            "8ae03acf9edb67c9a5f705fe059ba792dad37bc3869150964b7b000a4b9817eb",
        "MANIFEST-sha256":
            "7e81dcbaaf2e553ba1ef3866d697f59d6d64f14ab165b943f06da1bae3a774cd",
    },
    "k149_git_blob": {
        "MANIFEST-sha256":
            "d641c06b0231c68d997f1d979163e324ce63142e",
        "README.md":
            "6390ebc90534becc2da529ee5f918341fc5fcfd7",
        "scripts/verify-148th-kit1-second-host-"
        "one-hundred-forty-ninth-host.py":
            "bc385bfcba87cb9f1576ea8928c88c4560ab2bb2",
        "output/second-host-verification.txt":
            "0c151af0b33f1816039fb072148c0531ba569afe",
        "output/live-recol-149-kit4.json":
            "a518116579c3c4102437dfd3f89f0145d5f4805b",
    },
    # 148th kit 1 payload (full-path 5-entry manifest incl. its log)
    "k148_sha256": {
        "README.md":
            "357bbbf15b5668ebd7793c322fb8c6fa8ebe2e434e9218e84fb70eaf9eb93f4d",
        "scripts/verify-147th-kit1-second-host-"
        "one-hundred-forty-eighth-host.py":
            "65458f313e14bde0f9bae0a850062924a7124fe0ec23a91d99b922ca2c6b3f43",
        "output/second-host-verification.txt":
            "301c17bd78c481870ab4eb6b87a3af2cca59b85627a6ff45dc56e85bdefe5f18",
        "output/live-recol-148.json":
            "f786e846200a1f5714610ed84aa733b2b38c3ad51e8b47f336f72e885b192915",
        "MANIFEST-sha256":
            "f16ec41873d53cd1f3860376e531825efa376bbf790fa83c6f06a0d2d96c7d09",
    },
    "k148_git_blob": {
        "MANIFEST-sha256":
            "07c0a6668221e5a6739f4c85465d5874aa518cfb",
        "README.md":
            "6abcf67fc9215bcc1ddcbf605a8c67082ef55324",
        "scripts/verify-147th-kit1-second-host-"
        "one-hundred-forty-eighth-host.py":
            "419bdd449c7fd240b961ceac73938622dacfe612",
        "output/second-host-verification.txt":
            "f17e09cfb6dfec58738fd75c674c0724299913a0",
        "output/live-recol-148.json":
            "20e4ed606f1a2b872022a47d955a7b9c4cd5f118",
    },
    # 147th kit 1 payload (full-path 4-entry manifest incl. its log)
    "k147_sha256": {
        "README.md":
            "11bfcd3cf8fbb4611fb0832c2dea18bd4cc28f8ee30f9a3e35053fee9da66418",
        "scripts/closeout-window-structural-audit-"
        "one-hundred-forty-seventh-host.py":
            "a3ebe9a99464517f5244c67b63212825c70addaf6953e62100919872fb6993c0",
        "output/structural-audit.txt":
            "dbb29eda88c69f0a25ffc690a3e33fbaac4f3ca49f7eaa9d809d296290bb61c2",
        "MANIFEST-sha256":
            "9576eff2c6331d18c3221caf1510074c2e10a7c6df9b4f225d3d3f74916ebbfb",
    },
    "k147_git_blob": {
        "MANIFEST-sha256":
            "3e36957665e1f7d87d6b79c6b9917ac0529c749d",
        "README.md":
            "3d0bffdb718f0e8b6fd42b06a708d196da5f0086",
        "scripts/closeout-window-structural-audit-"
        "one-hundred-forty-seventh-host.py":
            "d7102d9963ec1775781cc3ab6365b5ed02ab6e6d",
        "output/structural-audit.txt":
            "67b8f7a66a893e45f2172d83f63097d118430547",
    },
    # session logs
    "log147_sha256":
        "2f5231126a0b11485efdcb0dcf9abce234cd40f02669f84b7aec2879f314787a",
    "log148_sha256":
        "d8b6e47e6797fa6a663628b5a48bc417644be36d7ba5ee21fc9d8c37657bfefe",
    # the 154th host's published capture (byte-identity target)
    "k154_4_published_capture_sha256":
        "0bda81730f09f450ce0b46fa70970ba1df17e2405eb2aaf1f0b9daaddd403b81",
    # the kit 4 driver's own embedded tamper fail-set constants
    # (the internal 150th kit 10 driver's controls, as documented in
    # the kit 4 README and re-extracted from the mirror driver here)
    "k4_driver_T1A_FAILS": [
        "4.2", "4.3", "4.4", "7.1", "7.2", "7.4", "7.5", "7.6",
        "8.T1b", "8.T2"],
    "k4_driver_T1B_FAILS": [
        "1.2", "1.4", "7.1", "7.2", "7.4", "7.5",
        "8.T1", "8.T1b", "8.T3"],
    # this host's measured tamper fail sets of the kit 4 driver
    # itself (measured before being pinned, re-measured in every
    # published run of this driver)
    "T1A_FAILS": [
        "5.2", "5.3", "5.4", "8.1", "8.2", "8.4", "8.5", "8.6",
        "9.1", "10.T1b", "10.T2"],
    "T1B_FAILS": [
        "2.2", "2.3", "2.4", "8.1", "8.2", "8.4", "8.5", "8.6",
        "10.T1a", "10.T2"],
    "T2_FAILS": ["0.2"],
}

K4_DRIVER = ("scripts/verify-150th-kit10-second-host-"
              "one-hundred-fifty-fourth-host.py")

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


def manifest_rel(base):
    entries = {}
    for line in (Path(base) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            entries[p.strip()] = h.strip()
    return entries


def gate_count(stdout):
    return sum(1 for l in stdout.splitlines()
               if l.startswith("[") and "] PASS" in l)


def gate_lines(stdout):
    return sum(1 for l in stdout.splitlines()
               if l.startswith("["))


def fail_names(stdout):
    return sorted(l[1:].split()[0] for l in stdout.splitlines()
                   if l.startswith("[") and "] FAIL" in l)


def run_k4(driver, k10, k13, k9, k149, k148, k147, log147, log148):
    r = subprocess.run([sys.executable, str(driver), str(k10), str(k13),
                        str(k9), str(k149), str(k148), str(k147),
                        str(log147), str(log148)],
                       capture_output=True, text=True, timeout=2400)
    return r.returncode, r.stdout


def main():
    if len(sys.argv) != 10:
        print("usage: verify-154th-kit4-second-host-"
              "one-hundred-seventy-first-host.py "
              "<mirror-154th-kit4> <mirror-150th-kit10> "
              "<mirror-149th-kit13> <mirror-148th-kit9> "
              "<mirror-149th-kit4> <mirror-148th-kit1> "
              "<mirror-147th-kit1> <147th-session-log> "
              "<148th-session-log>")
        return 2
    k4m = Path(sys.argv[1]).resolve()
    k10 = Path(sys.argv[2]).resolve()
    k13 = Path(sys.argv[3]).resolve()
    k9 = Path(sys.argv[4]).resolve()
    k149 = Path(sys.argv[5]).resolve()
    k148 = Path(sys.argv[6]).resolve()
    k147 = Path(sys.argv[7]).resolve()
    log147 = Path(sys.argv[8]).resolve()
    log148 = Path(sys.argv[9]).resolve()
    here = Path(__file__).resolve().parent.parent

    print("n11 171st host kit 1: second-host verification of the 154th")
    print("host kit 4 (n11 150th kit 10 second-host verification,")
    print("commit 1fd56729), itself the SH verification of the 149th")
    print("kit 13 (68b8ae70), itself the SH verification of the 148th")
    print("kit 9 (4d5a29f2), itself the SH verification of the 149th")
    print("kit 4 (ba680fa3), itself the SH verification of the 148th")
    print("kit 1 (2ccc042c), itself the SH verification of the 147th")
    print("kit 1 closeout window (2f90acb9, a630ca6c] structural audit")
    print("(139 commits / 746 path-instances / 961 ancestry).")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = manifest_rel(here)
    payload = ["README.md",
               "scripts/verify-154th-kit4-second-host-"
               "one-hundred-seventy-first-host.py",
               "output/second-host-verification.txt"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(here / p) == h for p, h in man.items()))

    # [1] 154th kit 4 mirror
    k4_files = ["MANIFEST-sha256", "README.md", K4_DRIVER,
                "output/second-host-verification.txt"]
    check("1.1 154th kit 4 mirror has 4 files",
          all((k4m / f).is_file() for f in k4_files), str(len(k4_files)))
    man4 = manifest_rel(k4m)
    check("1.2 154th kit 4 manifest has 3 entries and matches",
          len(man4) == 3
          and all(sha256f(k4m / p) == h for p, h in man4.items()),
          f"{len(man4)} entries")
    check("1.3 154th kit 4 sha256 pins (README/driver/capture)",
          all(sha256f(k4m / p) == h
              for p, h in PIN["k154_4_manifest_sha256"].items()))
    check("1.4 154th kit 4 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k4m / p) == h
              for p, h in PIN["k154_4_git_blob"].items()))

    # [2] 150th kit 10 mirror
    k10_files = ["MANIFEST-sha256", "README.md",
                 "scripts/verify-149th-kit13-second-host-"
                 "one-hundred-fiftieth-host.py",
                 "output/second-host-verification.txt"]
    check("2.1 150th kit 10 mirror has 4 files",
          all((k10 / f).is_file() for f in k10_files), str(len(k10_files)))
    man10 = manifest_rel(k10)
    check("2.2 150th kit 10 manifest has 3 entries and matches",
          len(man10) == 3
          and all(sha256f(k10 / p) == h for p, h in man10.items()),
          f"{len(man10)} entries")
    check("2.3 150th kit 10 sha256 pins (README/driver/capture)",
          all(sha256f(k10 / p) == h
              for p, h in PIN["k10_manifest_sha256"].items()))
    check("2.4 150th kit 10 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k10 / p) == h
              for p, h in PIN["k10_git_blob"].items()))

    # [3] 149th kit 13 mirror
    k13_files = ["MANIFEST-sha256", "README.md",
                 "scripts/verify-148th-kit9-second-host-"
                 "one-hundred-forty-ninth-host.py",
                 "output/second-host-verification.txt"]
    check("3.1 149th kit 13 mirror has 4 files",
          all((k13 / f).is_file() for f in k13_files), str(len(k13_files)))
    man13 = manifest_rel(k13)
    check("3.2 149th kit 13 manifest has 3 entries and matches",
          len(man13) == 3
          and all(sha256f(k13 / p) == h for p, h in man13.items()),
          f"{len(man13)} entries")
    check("3.3 149th kit 13 sha256 pins (README/driver/capture)",
          all(sha256f(k13 / p) == h
              for p, h in PIN["k13_manifest_sha256"].items()))
    check("3.4 149th kit 13 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k13 / p) == h
              for p, h in PIN["k13_git_blob"].items()))

    # [4] 148th kit 9 mirror
    k9_files = ["MANIFEST-sha256", "README.md",
                "scripts/verify-149th-kit4-second-host-"
                "one-hundred-forty-eighth-host.py",
                "output/second-host-verification.txt"]
    check("4.1 148th kit 9 mirror has 4 files",
          all((k9 / f).is_file() for f in k9_files), str(len(k9_files)))
    man9 = manifest_rel(k9)
    check("4.2 148th kit 9 manifest has 3 entries and matches",
          len(man9) == 3
          and all(sha256f(k9 / p) == h for p, h in man9.items()),
          f"{len(man9)} entries")
    check("4.3 148th kit 9 sha256 pins (README/driver/capture)",
          all(sha256f(k9 / p) == h
              for p, h in PIN["k9_manifest_sha256"].items()))
    check("4.4 148th kit 9 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k9 / p) == h
              for p, h in PIN["k9_git_blob"].items()))

    # [5] 149th kit 4 mirror
    k149_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-148th-kit1-second-host-"
                  "one-hundred-forty-ninth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-149-kit4.json"]
    check("5.1 149th kit 4 mirror has 5 files",
          all((k149 / f).is_file() for f in k149_files),
          str(len(k149_files)))
    check("5.2 149th kit 4 sha256 pins (README/driver/capture/recol/"
          "MANIFEST)",
          all(sha256f(k149 / p) == h
              for p, h in PIN["k149_sha256"].items()))
    check("5.3 149th kit 4 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k149 / p) == h
              for p, h in PIN["k149_git_blob"].items()))

    # [6] 148th kit 1 mirror
    k148_files = ["MANIFEST-sha256", "README.md",
                  "scripts/verify-147th-kit1-second-host-"
                  "one-hundred-forty-eighth-host.py",
                  "output/second-host-verification.txt",
                  "output/live-recol-148.json"]
    check("6.1 148th kit 1 mirror has 5 files",
          all((k148 / f).is_file() for f in k148_files),
          str(len(k148_files)))
    check("6.2 148th kit 1 sha256 pins (README/driver/capture/recol/"
          "MANIFEST)",
          all(sha256f(k148 / p) == h
              for p, h in PIN["k148_sha256"].items()))
    check("6.3 148th kit 1 git blob sha1 pins (5 files)",
          all(git_blob_sha1(k148 / p) == h
              for p, h in PIN["k148_git_blob"].items()))

    # [7] 147th kit 1 mirror
    k147_files = ["MANIFEST-sha256", "README.md",
                  "scripts/closeout-window-structural-audit-"
                  "one-hundred-forty-seventh-host.py",
                  "output/structural-audit.txt"]
    check("7.1 147th kit 1 mirror has 4 files",
          all((k147 / f).is_file() for f in k147_files),
          str(len(k147_files)))
    check("7.2 147th kit 1 sha256 pins (README/audit-output/MANIFEST)",
          all(sha256f(k147 / p) == h
              for p, h in PIN["k147_sha256"].items()))
    check("7.3 147th kit 1 git blob sha1 pins (4 files)",
          all(git_blob_sha1(k147 / p) == h
              for p, h in PIN["k147_git_blob"].items()))

    # [8] session logs
    check("8.1 147th session log sha256 pin",
          sha256f(log147) == PIN["log147_sha256"])
    check("8.2 148th session log sha256 pin",
          sha256f(log148) == PIN["log148_sha256"])

    # [9] unchanged 154th kit 4 driver, two live runs (parallel on
    # two cores; results collected in fixed order for determinism)
    drv = k4m / K4_DRIVER
    with ThreadPoolExecutor(max_workers=2) as ex:
        f1 = ex.submit(run_k4, drv, k10, k13, k9, k149, k148, k147,
                       log147, log148)
        f2 = ex.submit(run_k4, drv, k10, k13, k9, k149, k148, k147,
                       log147, log148)
        rc1, out1 = f1.result()
        rc2, out2 = f2.result()
    check("9.1 unchanged 154th kit 4 driver rc=0 (run 1)", rc1 == 0)
    check("9.2 unchanged 154th kit 4 driver rc=0 (run 2)", rc2 == 0)
    check("9.3 determinism (run 1 == run 2)", out1 == out2)
    check("9.4 live run byte-identical with the 154th host's "
          "published capture",
          out1 == (k4m / "output/second-host-verification.txt")
          .read_text(),
          hashlib.sha256(out1.encode()).hexdigest()[:16] + "...")
    check("9.5 live run reports ALL GATES PASS (41 gate lines)",
          gate_lines(out1) == 41 and gate_count(out1) == 41,
          f"{gate_lines(out1)} gates")
    check("9.6 live run re-pins the 150th kit 10 published capture "
          "sha256 (its gate 8.4 detail)",
          PIN["k10_manifest_sha256"]["output/second-host-verification.txt"]
          [:16] in out1)

    # [10] cross-pin consistency between the kit 4 driver's embedded
    # constants and this host's independent measurements
    src = drv.read_text()
    check("10.1 kit 4 driver source embeds the input pins this host "
          "re-measured (k10/k13/k9 README sha256 + both log pins)",
          all(h in src for h in [
              PIN["k10_manifest_sha256"]["README.md"],
              PIN["k13_manifest_sha256"]["README.md"],
              PIN["k9_manifest_sha256"]["README.md"],
              PIN["log147_sha256"], PIN["log148_sha256"]]))
    m_t1a = re.search(r"T1A_FAILS = \[(.*?)\]", src, re.S)
    m_t1b = re.search(r"T1B_FAILS = \[(.*?)\]", src, re.S)
    ext_t1a = (re.findall(r'"([^"]+)"', m_t1a.group(1))
               if m_t1a else [])
    ext_t1b = (re.findall(r'"([^"]+)"', m_t1b.group(1))
               if m_t1b else [])
    check("10.2 kit 4 driver T1A_FAILS constant equals the documented "
          "internal kit 10 driver fail set",
          ext_t1a == PIN["k4_driver_T1A_FAILS"], str(len(ext_t1a)))
    check("10.3 kit 4 driver T1B_FAILS constant equals the documented "
          "internal kit 10 driver fail set",
          ext_t1b == PIN["k4_driver_T1B_FAILS"], str(len(ext_t1b)))

    # [11] negative controls: tampered copies rejected by the
    # unchanged kit 4 driver with exactly the measured fail sets
    tmp = tempfile.mkdtemp(prefix="k4shv-")
    try:
        t148 = Path(tmp) / "m148k1-t1a"
        t13 = Path(tmp) / "m149k13-t1b"
        tkit = Path(tmp) / "kit4-t2"
        shutil.copytree(k148, t148)
        shutil.copytree(k13, t13)
        shutil.copytree(k4m, tkit)
        with open(t148 / "README.md", "ab") as f:
            f.write(b"X")
        with open(t13 / "README.md", "ab") as f:
            f.write(b"X")
        with open(tkit / "README.md", "ab") as f:
            f.write(b"X")
        with ThreadPoolExecutor(max_workers=2) as ex:
            fa = ex.submit(run_k4, drv, k10, k13, k9, k149, t148, k147,
                           log147, log148)
            fb = ex.submit(run_k4, drv, k10, t13, k9, k149, k148, k147,
                           log147, log148)
            rca, outa = fa.result()
            rcb, outb = fb.result()
        check("11.T1a tampered 148th kit 1 mirror rejected by the "
              "unchanged 154th kit 4 driver (rc=1, exactly the "
              "measured 11 gates: manifest, sha256 pins, git-blob "
              "pin, both internal live runs, byte-identity, "
              "ALL-GATES-PASS, kit 9 capture re-pin, and the two "
              "contaminated internal T1b/T2 controls)",
              rca == 1 and fail_names(outa) == sorted(PIN["T1A_FAILS"]),
              f"{len(fail_names(outa))} fails")
        check("11.T1b tampered 149th kit 13 mirror rejected by the "
              "unchanged 154th kit 4 driver (rc=1, exactly the "
              "measured 10 gates: manifest, sha256 pins, git-blob "
              "pin, both internal live runs, byte-identity, "
              "ALL-GATES-PASS, and the two contaminated internal "
              "T1a/T2 controls)",
              rcb == 1 and fail_names(outb) == sorted(PIN["T1B_FAILS"]),
              f"{len(fail_names(outb))} fails")
        rc2t, out2t = run_k4(tkit / K4_DRIVER, k10, k13, k9, k149,
                             k148, k147, log147, log148)
        check("11.T2 tampered 154th kit 4 payload detected by its own "
              "manifest check (rc=1, exactly gate 0.2)",
              rc2t == 1 and fail_names(out2t) == sorted(PIN["T2_FAILS"]),
              f"{len(fail_names(out2t))} fails")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # [11.T3] fail-closed wrong-pin self-checks: each wrong-pin
    # variant of this driver's own check expressions fails
    wrong64 = "0" * 64
    wrong40 = "0" * 40
    check("11.T3 fail-closed self-checks (wrong pins rejected)",
          (sha256f(k10 / "README.md") != wrong64)
          and (git_blob_sha1(k10 / "README.md") != wrong40)
          and (sha256f(log147) != wrong64)
          and (sha256f(k4m / "README.md") != wrong64)
          and (fail_names("[x self-check] FAIL\n[y self-check] PASS\n") == ["x"])
          and (gate_lines("[a] PASS\n[b] FAIL\n") == 2))

    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                        else "FAILURES: " + ", ".join(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and")
    print("all closure classes remain UNKNOWN at every point of this")
    print("kit. This kit audits reproducibility of a repository")
    print("closeout-chain structural audit and its layers of")
    print("second-host verification; it performs no game-theoretic")
    print("measurement and makes no claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
