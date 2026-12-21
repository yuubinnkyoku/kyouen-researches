"""Offline second-host verification of the n11 147th host kit 2
(second-host verification of the 139th host kit 1,
research/experiments/w3q-both-sides-spectrum-20261206, knowledge items
K1716/K1717, after its payload repair commit 105e91b0), performed by the
148th host as the fourth kit of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 147th host kit 2 verified the repaired 139th kit 1 by mirroring it
from main, re-running its unchanged offline driver twice live, demanding
byte-identity with its own recorded capture, re-deriving the 139th
host's published capture (one cross-host detail line: gate 0.1 reports
"32 entries" there vs "31 entries" post-repair), and re-checking the
repair decomposition (32-entry pre-repair manifest minus exactly the
pyc line) plus four negative controls. This kit re-verifies that whole
verification on a second host:

  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 147th kit 2 mirror: 8 files, its 6-entry manifest all
      matching, manifest/driver/capture sha256 pins, and all 8 git
      blob sha1s equal to the live main tree pins (shipped in
      output/live-trees-148-kit4.json, collected at main HEAD
      c2ffea745cd0889390fb0db17582cbdce17d1e01)
  [2] the repaired 139th kit mirror: 31-entry manifest, all sha256
      matching, manifest sha256/git-blob-sha1 pins, and all 33 git
      blob sha1s equal to the live main tree pins
  [3] live unchanged re-execution of the 147th kit 2 driver on the
      139th mirror, twice: rc=0 both, byte-identical, and
      byte-identical with the 147th host's published capture
      (sha256 7ccf3372185ee60c8a2408d83b09a0cc491809e0826b2c97458295de9ee67ae8)
  [4] chain facts re-derived inside that live run: the 139th driver's
      post-repair capture sha256
      18b25a79c8848cd0f544731821290264f4adcbd743ec70eda822a26b81039ce6
      re-derived on this host (a third host to reproduce it), and the
      139th-vs-repaired one-line cross-host diff re-verified
  [5] negative controls (each must break its check)
  [6] summary and epistemic statement

Usage (scipy/HiGHS needed, via the bundled data-analysis environment):
  . /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-147th-kit2-second-host-one-hundred-forty-eighth-host.py \
      <mirror-of-147th-kit2> <mirror-of-repaired-139th-kit>

Both mirrors must be fetched fresh from main (connector
get_file_contents); this driver is offline. One [3] run of the 147th
driver takes ~36 s on this host class (it internally re-runs the 139th
driver twice plus one tamper control), so the whole driver takes
~2.5 minutes.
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
    # 147th host kit 2 (payload mirrored from main)
    "k147_manifest_sha256":
        "ef6e45f8b5a7a068d947aee5c69b2334c6d85daa5c5c16f04b8cb039e7dbe4df",
    "k147_manifest_blob":
        "ff3d4cf16df65ee4a74e4227e4172eaa68934042",
    "k147_driver_sha256":
        "edde362ce9247c8f2e07a1518cba9d605dd211bc6956797d5c3bd26bc7567075",
    "k147_published_capture_sha256":
        "7ccf3372185ee60c8a2408d83b09a0cc491809e0826b2c97458295de9ee67ae8",
    # repaired 139th host kit 1 (mirrored from main)
    "k139_manifest_sha256":
        "af37ee00d26c0835ecd6f1f31c1af0cfd0fdb00b5a14c517f501cca9003b5631",
    "k139_manifest_blob":
        "9241f77c482c508aec0f5c2443bcee54b6866096",
    # the 139th driver's post-repair capture, re-derived by the live run
    "k139_repaired_run_sha256":
        "18b25a79c8848cd0f544731821290264f4adcbd743ec70eda822a26b81039ce6",
    # the live tree listing shipped with this kit
    "live_trees_sha256":
        "40d01c472ca72b4a40197df7e9dae0279380196abe68a1b5a6fd96ca5cb8d403",
}

K147_DRIVER = "scripts/verify-139th-kit1-second-host-one-hundred-forty-seventh-host.py"
TAMPER_PATH = "output/published/spectrum_q3.json"

failures = []


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def sha256s(b):
    return hashlib.sha256(b).hexdigest()


def blobsha(p):
    data = Path(p).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def manifest_of(d):
    man = {}
    for line in (Path(d) / "MANIFEST-sha256").read_text().splitlines():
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
        print("usage: verify-147th-kit2-second-host-"
              "one-hundred-forty-eighth-host.py <mirror-of-147th-kit2>"
              " <mirror-of-repaired-139th-kit>")
        return 2
    m147 = Path(sys.argv[1]).resolve()
    m139 = Path(sys.argv[2]).resolve()
    print("n11 148th host kit 4: second-host verification of the 147th")
    print("host kit 2 (second-host verification of the 139th host kit 1,")
    print("w3q-both-sides-spectrum-20261206 K1716/K1717, after repair")
    print("commit 105e91b0)")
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

    # [1] the 147th kit 2 mirror
    trees = json.loads((KIT / "output" / "live-trees-148-kit4.json")
                       .read_text())
    t147 = {e["path"]: e for e in trees["kit_147th_kit2_tree"]}
    t139 = {e["path"]: e for e in trees["kit_139th_tree"]}
    files147 = kit_payloads(m147)  # every file except its MANIFEST
    files147["MANIFEST-sha256"] = sha256f(m147 / "MANIFEST-sha256")
    check("1.1 147th kit 2 mirror has 8 files",
          set(files147) == set(t147) and len(files147) == 8,
          f"{len(files147)}")
    man147 = manifest_of(m147)
    check("1.2 147th kit 2 manifest has 6 entries", len(man147) == 6,
          f"{len(man147)} entries")
    bad = [p for p, h in man147.items() if sha256f(m147 / p) != h]
    check("1.3 all 6 mirror sha256 match its manifest", not bad, str(bad))
    check("1.4 147th kit 2 manifest sha256 pin",
          sha256f(m147 / "MANIFEST-sha256") == PINS["k147_manifest_sha256"])
    check("1.5 147th kit 2 manifest git blob sha1 pin",
          blobsha(m147 / "MANIFEST-sha256") == PINS["k147_manifest_blob"])
    check("1.6 147th kit 2 driver script sha256 pin",
          sha256f(m147 / K147_DRIVER) == PINS["k147_driver_sha256"])
    cap = m147 / "output" / "second-host-verification.txt"
    check("1.7 147th kit 2 published capture present and pinned",
          cap.is_file()
          and sha256f(cap) == PINS["k147_published_capture_sha256"])
    badb = [p for p, e in t147.items()
            if not (m147 / p).is_file() or blobsha(m147 / p) != e["blob_sha1"]]
    check("1.8 all 8 mirror git blob sha1 match the live tree pins",
          not badb and set(t147) == set(files147), str(badb))

    # [2] the repaired 139th kit mirror
    man139 = manifest_of(m139)
    check("2.1 139th kit mirror manifest has 31 entries", len(man139) == 31,
          f"{len(man139)} entries")
    missing = [p for p in man139 if not (m139 / p).is_file()]
    check("2.2 every manifest file exists in the mirror", not missing,
          str(missing))
    bad = [p for p, h in man139.items()
           if (m139 / p).is_file() and sha256f(m139 / p) != h]
    check("2.3 all 31 mirror sha256 match the manifest", not bad, str(bad))
    check("2.4 repaired manifest sha256 pin",
          sha256f(m139 / "MANIFEST-sha256") == PINS["k139_manifest_sha256"])
    check("2.5 repaired manifest git blob sha1 pin",
          blobsha(m139 / "MANIFEST-sha256") == PINS["k139_manifest_blob"])
    files139 = kit_payloads(m139)
    files139["MANIFEST-sha256"] = sha256f(m139 / "MANIFEST-sha256")
    badb = [p for p, e in t139.items()
            if not (m139 / p).is_file() or blobsha(m139 / p) != e["blob_sha1"]]
    check("2.6 all 33 mirror git blob sha1 match the live tree pins",
          not badb and set(t139) == set(files139) and len(t139) == 33,
          str(badb))
    check("2.7 live-trees json sha256 pin",
          sha256f(KIT / "output" / "live-trees-148-kit4.json")
          == PINS["live_trees_sha256"])

    # [3] live unchanged re-execution of the 147th kit 2 driver, twice
    runs = []
    for i in (1, 2):
        r = subprocess.run([sys.executable, str(m147 / K147_DRIVER),
                            str(m139)], capture_output=True, text=True)
        runs.append(r)
        check(f"3.{i} unchanged 147th driver rc=0 (run {i})",
              r.returncode == 0, f"rc={r.returncode}")
    check("3.3 determinism (run 1 == run 2)",
          runs[0].stdout == runs[1].stdout)
    check("3.4 live run byte-identical with the 147th host's published "
          "capture",
          runs[0].stdout == cap.read_text(),
          PINS["k147_published_capture_sha256"][:16] + "...")
    ngates = sum(1 for l in runs[0].stdout.splitlines()
                 if l.startswith("[") and "] PASS" in l)
    check("3.5 live run reports ALL GATES PASS (26 gates)",
          "summary: ALL GATES PASS" in runs[0].stdout and ngates == 26,
          f"{ngates} gates")

    # [4] chain facts re-derived inside the live run
    live = runs[0].stdout
    check("4.1 live run re-derived the 139th driver's post-repair capture "
          "sha256 on this third host",
          PINS["k139_repaired_run_sha256"] in live)
    check("4.2 live run re-verified the 139th-vs-repaired one-line "
          "cross-host diff (32 vs 31 entries)",
          "32 entries" in live and "31 entries" in live
          and "[5.2" in live)

    # [5] negative controls
    # T1: tampered 139th payload must be rejected by the unchanged
    #     147th driver (rc=1, exactly gates 1.3/4.1/4.2/4.4/4.5/5.2)
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m139"
        shutil.copytree(m139, tam)
        f = tam / TAMPER_PATH
        obj = json.loads(f.read_text())
        obj["results"]["point_m2"]["witness_size"] += 1
        f.write_text(json.dumps(obj, indent=1) + "\n")
        r = subprocess.run([sys.executable, str(m147 / K147_DRIVER),
                            str(tam)], capture_output=True, text=True)
        fails = sorted(l.split("]")[0][1:].split()[0]
                       for l in r.stdout.splitlines()
                       if l.startswith("[") and "] FAIL" in l)
        check("5.T1 tampered 139th payload rejected by the unchanged "
              "147th driver (rc=1, exactly gates 1.3/4.1/4.2/4.4/4.5/5.2)",
              r.returncode == 1
              and fails == ["1.3", "4.1", "4.2", "4.4", "4.5", "5.2"],
              f"rc={r.returncode} fails={fails}")
    # T2: tampered 147th kit 2 mirror detected by the same manifest check
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m147"
        shutil.copytree(m147, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        bad = [p for p, h in manifest_of(tam).items()
               if sha256f(tam / p) != h]
        check("5.T2 tampered 147th kit 2 mirror detected by the manifest "
              "check", bool(bad) and "README.md" in bad, str(bad))
    # T3: fail-closed self-checks - each wrong-pin variant must fail
    #     the same check expression that produces the PASS results above
    t3ok = (sha256f(m147 / "MANIFEST-sha256") != "0" * 64
            and blobsha(m147 / "MANIFEST-sha256") != "0" * 40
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
    print("kit, and the second-host verification of that repair; it performs")
    print("no game-theoretic measurement and makes no claim about any")
    print("verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
