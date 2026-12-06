"""Offline verification for the n11 143rd host kit 3
(in-place payload-defect repair of the 139th host kit 2 directory:
the push of the reconstructed MANIFEST-sha256).

Audit-only. No game-theoretic measurement is made or claimed.

Background:
  The 139th host kit 2 (n11-q7-ie-keypacking-second-host-one-hundred-
  thirty-ninth-host) verified the q=7 all-full IE key-packing fix
  (979102fc, four-row-q7-allfull-bonferroni-20261205) on a second host,
  but as published its directory was missing the two files its own
  README lists: MANIFEST-sha256 and output/second-host-verification.txt
  (defect P1, found and documented by the 141st host kit 2, whose
  driver crashed at gate [0] with FileNotFoundError when run from main
  alone). The 141st kit reconstructed the manifest offline from the
  published payload alone and shipped it as pushable; the 143rd host
  kit 1 verified the 141st kit end to end (ALL GATES PASS, transcript
  byte-identical to the 141st publication, md5 f3b93a0c...).

What this kit did (the repair, 143rd host):
  R1  byte-verified the 141st kit's reconstructed manifest against a
      fresh fetch of all 17 payload files of the 139th kit dir on main
      (17/17 sha256 match) and dry-ran the 139th driver with the
      manifest injected into a temp copy: ALL GATES PASS, md5
      5bb0b5d743e395b9e9e823398c484551 (== the 141st kit's shipped
      third-host capture).
  R2  pushed the reconstructed MANIFEST-sha256 byte-exact into the
      139th kit directory on main (commit 44740513, git blob
      5416e77e52cad41276c7846f21edcb61037bb81f, 1665 bytes, sha256
      e05aa3e05c49d022b3cd8be669715bd4f890815c8195c032c0d0534773e952ab),
      after re-confirming HEAD 02866c21 (no parallel push in between).
  R3  re-ran the 139th driver from the repaired main state alone (no
      injection): ALL GATES PASS, twice, byte-identical, md5
      5bb0b5d743e395b9e9e823398c484551. The 139th kit is now
      independently re-runnable from main alone, which was impossible
      before the repair (its gate [0] crashed on the missing file).
  R4  re-ran the 141st driver against the repaired state: exactly one
      gate fails, 1.3 (the defect it documented is repaired); the other
      25 gates PASS. This single-gate staleness is expected, is the
      designed cost of the repair, and is recorded here.
  R5  output/second-host-verification.txt was deliberately NOT pushed:
      it was a capture of the 139th host's own driver output and cannot
      be reconstructed from the payload (141st kit P2). Its functional
      equivalents are the 141st kit's output/driver-rerun/driver_run1.txt
      and this kit's output/postrun/driver139_run{1,2}.txt, all
      byte-identical, md5 5bb0b5d743e395b9e9e823398c484551.

Checks:
  [0] the repaired 139th kit dir: MANIFEST-sha256 present, sha256 and
      git-blob pins, exactly 17 entries covering exactly the payload
      files, all payload sha256 match (recompute)
  [1] provenance: the pushed manifest is byte-identical to the 141st
      kit's shipped reconstruction
  [2] 139th driver live from the repaired dir: ALL GATES PASS and
      byte-identical to the shipped capture (md5 pinned)
  [3] 141st driver live against the repaired state: exactly gate 1.3
      fails, byte-identical to the shipped capture
  [4] negative controls (temp copies of the repaired 139th kit dir):
      T1 tampered payload byte -> driver FAILs gate 0.2
      T2 extra unlisted file   -> driver FAILs gate 0.1
      T3 manifest removed      -> FileNotFoundError (the pre-repair
         defect reproduces)
  [5] summary and epistemic statement

Usage: python3 scripts/verify-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host.py <repo_root>
(needs node on PATH; no scipy)
<repo_root> must contain the 139th kit dir, the 141st kit dir and the
original experiment dir four-row-q7-allfull-bonferroni-20261205, as on
main after commit 44740513.
"""

import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
SCRIPTS = KIT / "scripts"
OUT = KIT / "output" / "postrun"

K139 = "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host"
K141 = ("research/experiments/"
        "n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host")
ORIG = "research/experiments/four-row-q7-allfull-bonferroni-20261205"

DRIVER139 = "scripts/verify-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host.py"
DRIVER141 = ("scripts/"
             "verify-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host.py")

MANIFEST_BLOB_PIN = "5416e77e52cad41276c7846f21edcb61037bb81f"
MANIFEST_SHA256_PIN = ("e05aa3e05c49d022b3cd8be669715bd4"
                       "f890815c8195c032c0d0534773e952ab")
DRIVER139_MD5 = "5bb0b5d743e395b9e9e823398c484551"

failures = []


def check(name, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    line = f"[{name}] {tag}"
    if detail:
        line += f"  {detail}"
    print(line)
    if not ok:
        failures.append(name.split()[0])


def sha256f(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def md5f(path):
    return hashlib.md5(Path(path).read_bytes()).hexdigest()


def blobsha(path):
    d = Path(path).read_bytes()
    return hashlib.sha1(b"blob %d\x00" % len(d) + d).hexdigest()


def run_driver(cwd, script, args=()):
    r = subprocess.run(["python3", script, *args],
                       cwd=cwd, capture_output=True, text=True)
    return r


def main():
    if len(sys.argv) != 2:
        print("usage: verify-...py <repo_root>")
        return 2
    repo = Path(sys.argv[1])
    k139 = repo / K139
    k141 = repo / K141
    orig = repo / ORIG
    for d in (k139, k141, orig):
        if not d.is_dir():
            print(f"missing dir: {d}")
            return 2

    print("n11 143rd host kit 3: in-place payload-defect repair of the")
    print("139th host kit 2 directory (reconstructed MANIFEST-sha256 push)")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] the repaired 139th kit dir
    man_path = k139 / "MANIFEST-sha256"
    check("0.1 MANIFEST-sha256 is present in the 139th kit dir (repaired)",
          man_path.is_file())
    check("0.2 pushed manifest sha256 pin",
          sha256f(man_path) == MANIFEST_SHA256_PIN, sha256f(man_path)[:16])
    check("0.3 pushed manifest git blob pin",
          blobsha(man_path) == MANIFEST_BLOB_PIN)
    man = {}
    for line in man_path.read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    actual = {}
    for p in sorted(k139.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(k139).as_posix()
        if rel in ("MANIFEST-sha256", "output/second-host-verification.txt"):
            continue
        actual[rel] = sha256f(p)
    check("0.4 manifest covers exactly the 17 payload files",
          set(man) == set(actual) and len(man) == 17, f"{len(man)} entries")
    check("0.5 all payload sha256 match the manifest",
          all(man.get(p) == h for p, h in actual.items()))
    check("0.6 the unreconstructible capture stays absent (R5)",
          not (k139 / "output" / "second-host-verification.txt").exists())

    # [1] provenance: byte-identical to the 141st kit's reconstruction
    shipped = (k141 / "output" / "driver-rerun" /
               "reconstructed-MANIFEST-sha256").read_bytes()
    check("1.1 pushed manifest is byte-identical to the 141st kit's "
          "shipped reconstruction",
          man_path.read_bytes() == shipped)

    # [2] 139th driver live from the repaired dir
    r = run_driver(k139, DRIVER139)
    live = r.stdout
    cap1 = (OUT / "driver139_run1.txt").read_text()
    check("2.1 139th driver re-run live from the repaired dir: ALL GATES PASS",
          r.returncode == 0 and "summary: ALL GATES PASS" in live,
          f"rc={r.returncode}")
    check("2.2 live output byte-identical to the shipped capture "
          "driver139_run1.txt", live == cap1)
    check("2.3 live output md5 equals the cross-host pin (141st kit "
          "capture, 143rd kit 1 live run, this run)",
          hashlib.md5(live.encode()).hexdigest() == DRIVER139_MD5,
          DRIVER139_MD5)
    cap2 = (OUT / "driver139_run2.txt").read_text()
    check("2.4 shipped run1/run2 captures are byte-identical",
          cap1 == cap2)

    # [3] 141st driver live against the repaired state
    r = run_driver(k141, DRIVER141, (str(repo),))
    live141 = r.stdout
    cap141 = (OUT / "driver141_postrun1.txt").read_text()
    check("3.1 141st driver re-run live: exactly gate 1.3 fails "
          "(expected post-repair staleness)",
          r.returncode == 1
          and "summary: 1 FAILURES: ['1.3 MANIFEST-sha256 is absent from "
          "main (the defect)']" in live141,
          f"rc={r.returncode}")
    check("3.2 live 141st output byte-identical to the shipped capture "
          "driver141_postrun1.txt", live141 == cap141)
    cap141b = (OUT / "driver141_postrun2.txt").read_text()
    check("3.3 shipped postrun1/postrun2 captures are byte-identical",
          cap141 == cap141b)

    # [4] negative controls on temp copies of the repaired dir
    # T1: tampered payload byte
    tmp = Path(tempfile.mkdtemp()) / "t1"
    shutil.copytree(k139, tmp)
    readme = tmp / "README.md"
    readme.write_bytes(readme.read_bytes() + b"x")
    r = run_driver(tmp, DRIVER139)
    check("4.T1 tampered payload byte detected (gate 0.2 FAIL)",
          r.returncode == 1 and "0.2" in r.stdout
          and "FAILURES" in r.stdout, f"rc={r.returncode}")

    # T2: extra unlisted file
    tmp = Path(tempfile.mkdtemp()) / "t2"
    shutil.copytree(k139, tmp)
    (tmp / "output" / "EXTRA.txt").write_text("x")
    r = run_driver(tmp, DRIVER139)
    check("4.T2 extra unlisted file detected (gate 0.1 FAIL)",
          r.returncode == 1 and "0.1" in r.stdout
          and "FAILURES" in r.stdout, f"rc={r.returncode}")

    # T3: manifest removed (the pre-repair defect)
    tmp = Path(tempfile.mkdtemp()) / "t3"
    shutil.copytree(k139, tmp)
    (tmp / "MANIFEST-sha256").unlink()
    r = run_driver(tmp, DRIVER139)
    check("4.T3 manifest removed: FileNotFoundError crash reproduces "
          "(the pre-repair defect)",
          r.returncode != 0 and "FileNotFoundError" in r.stdout + r.stderr,
          f"rc={r.returncode}")

    print()
    print("summary:", "ALL GATES PASS" if not failures
          else f"{len(failures)} FAILURES: {failures}")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit repairs the payload completeness of another host's audit")
    print("kit and re-runs finite computations; it performs no")
    print("game-theoretic measurement and makes no claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
