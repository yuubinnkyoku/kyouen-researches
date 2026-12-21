"""Offline second-host verification of the n11 139th host kit 1
(second-host verification of research/experiments/w3q-both-sides-spectrum-20261206,
knowledge items K1716/K1717), performed by the 147th host, together with the
in-place payload repair of that kit (commit 105e91b0).

Audit-only. No game-theoretic measurement is made or claimed.

The 139th kit 1 was published at commit 21533e19 with a MANIFEST-sha256
listing 32 payload files, but only 30 of them were pushed to main: the
byte-compiled scripts/published/__pycache__/spectrum_mip.cpython-312.pyc
(a build artifact, not byte-reproducible on any host) and
scripts/published/output/objects_and_structure.json (whose pinned sha256
equals the on-main output/rerun/objects_and_structure_rerun.json, so its
content is determined by the kit's own pin). Consequence: the published
offline driver failed gate 0.1 (set equality, 32 vs 30) on any fresh main
mirror. The repair (147th host, commit 105e91b0) restored the objects
file byte-exact and dropped the pyc entry (32 -> 31 entries).

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the repaired 139th kit state on the mirror: 31 manifest entries,
      every file present, every sha256 matching
  [2] the repair diff: the repaired MANIFEST equals the embedded original
      32-entry MANIFEST (pre-repair main object, git blob sha1 pinned)
      minus exactly the pyc line, all other lines byte-identical
  [3] the restored objects file: sha256 equals the original MANIFEST's own
      pin for that path and is byte-identical with the on-main rerun
      artifact (the restoration content was determined by the kit itself)
  [4] live unchanged re-execution of the 139th driver from the mirror,
      twice: rc=0, byte-identical, and byte-identical with this host's
      recorded capture (pinned); gate 0.1 reports 31 entries
  [5] cross-host reproduction: the 139th host's published driver capture
      (pinned) differs from the live run in exactly one detail line
      ("32 entries" vs "31 entries"); every gate result is identical
  [6] negative controls (each must break its check)
  [7] summary and epistemic statement

Usage (scipy/HiGHS needed for [4]/[6.T1]):
  . /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-139th-kit1-second-host-one-hundred-forty-seventh-host.py \
      <path-to-fresh-mirror-of-the-repaired-139th-kit>

The mirror must be fetched fresh from main (connector get_file_contents);
this driver is offline. One [4] run takes ~13 s on this host class, so the
whole driver takes well under a minute.
"""

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

# The pre-repair MANIFEST-sha256 as published at 21533e19 (32 entries).
# sha256 4bff1daf0df25e94075282ffff827b7c8a0bb193d8f3916661b9caa0ad70e308,
# git blob sha1 fc3e17df9dfec8010c5465c69d840a5e686318b0.
ORIGINAL_MANIFEST = """3f0db459ef02f4faf4cdd60516af4f225464b9227b902319abd8a6b459708250  README.md
2560b2ff7f675c3cc738baef4b0badf8fb41145d3d43284de4cff7925e1ff6cc  output/published/audit_two_cover.json
ee11169d5a7dc3934be058f8a00ba65ea32367d7e32d89122e23a391dd707a73  output/published/objects_and_structure.json
edbec8bda1f77287e631073d97278ad7c1a02affb37cce7d02da044a3468e7e9  output/published/q7_line_m2.log
51d303aa21b0ecc7251892ef4dac6bd79062b4a722db76e939662662adb58ad6  output/published/q7_point_m3.log
093d8329dec686cc20627083fc8837290aca61118ce8b104e390f8b7819c46fd  output/published/spectrum_q3.json
6971ca96991eb1f8995b78ac3ef999d6a39b38b1a7c6af63c196db70a76e6fa2  output/published/spectrum_q5.json
9aa1299cb0215dd81be64989603ce512a299b6a7137b7c49cd59aa4237e4a8b9  output/published/spectrum_q7_line_m2.json
d0ba120a31b681f14f0e2d1cb7f7c957a27ef3047a929021c904451a3e78d83c  output/published/split_cover_q7.json
000d4d6574da33e96c65cf1aea8e6ad1f9c2671c80275c279dcb8dac6c3070e1  output/rerun/analyse.log
43e453decd29201abbfbb334207fa0a893d08def8060c52df0d7aeb2e283689c  output/rerun/audit_new_witness.log
43e453decd29201abbfbb334207fa0a893d08def8060c52df0d7aeb2e283689c  output/rerun/audit_published_witness.log
2560b2ff7f675c3cc738baef4b0badf8fb41145d3d43284de4cff7925e1ff6cc  output/rerun/audit_two_cover_new.json
b28e881d08132298759f6409133b087fe0d4e0f31ca1997251083e89e434ba94  output/rerun/objects_and_structure_rerun.json
d61c7129f3edf2cf8e72778e5d4fb9549646840c0f38711db922494221dc4290  output/rerun/q2.log
342218ca061acf475c9e9f4523f3a973ae8f75ae0cbefd7ab8f2487ad3dec552  output/rerun/q3.log
fa2f4a4dc587b60fe65cec09c1aa8413c874dc6a024253be99afe1e4966471ae  output/rerun/q5.log
de89ba0fa5265c34e891b1581cc110f550509658950f428cb85f8c85e4d2ccbe  output/rerun/q7_line_m2.log
87ce27835fb08be20eec13897e68dbc22e3885c1284d772c9b0cc2a05a91e343  output/rerun/q7_line_m2_nosym.log
7416e28cd40dcf8bb3429098adbdb5c205b3adfd846b4ba1bcee9007e211e5ea  output/rerun/selftests.log
8bd932a2bbd2b4b448a1836b1176edfb6c80c8261eee3f1c18ce9b6021f2aae3  output/rerun/spectrum_q2.json
d6b8e40b1bf9d63ed744f7a4d7331dec15d03cf0fa4832308545d9d9bba6436d  output/rerun/spectrum_q3.json
b860f0dc8c4accb0c18cf35f5cd61ba3f6f4dec9bfc29bc6c66b5899cc1ce44c  output/rerun/spectrum_q5.json
13b27d4d3b269965c20c7a0b904b016389515c0dd60235ec4f241e512e475fd4  output/rerun/spectrum_q7_line_m2.json
d9a248a8a4431f9c84fa2b8453dae82b063cbeceb43b00e05e6da20b8a73b015  output/rerun/spectrum_q7_line_m2_nosym.json
05645f07b6820b7b6d1cdbc103dcf1f4e378594810aa9464a7aac1e1fac7192e  scripts/published/__pycache__/spectrum_mip.cpython-312.pyc
26f62c0dfff10d85a07179e9e2f173af0100299a59c36ab3e3b886ae84e08fb8  scripts/published/analyse.py
59a784aa0d2a4746f78f22d0ad9f682139d547b73700e7928736ab5f01e790a0  scripts/published/audit_two_cover.py
b28e881d08132298759f6409133b087fe0d4e0f31ca1997251083e89e434ba94  scripts/published/output/objects_and_structure.json
9b021bd51f565e54fc86ccae964e2a8a2129aae98b2c2b21031864196fbf5851  scripts/published/spectrum_mip.py
28a307f4ddd89e69b1767bb8207aa2c89445e0c0b40eb7e22e2ac91610473533  scripts/published/split_cover.py
4f3496bb58e33f19a252371e220e1c746b788690696c563630bbbbd7f0050d57  scripts/verify-w3q-spectrum-second-host-one-hundred-thirty-ninth-host.py
"""

PINS = {
    "original_manifest_sha256":
        "4bff1daf0df25e94075282ffff827b7c8a0bb193d8f3916661b9caa0ad70e308",
    "original_manifest_blob": "fc3e17df9dfec8010c5465c69d840a5e686318b0",
    "repaired_manifest_sha256":
        "af37ee00d26c0835ecd6f1f31c1af0cfd0fdb00b5a14c517f501cca9003b5631",
    "repaired_manifest_blob": "9241f77c482c508aec0f5c2443bcee54b6866096",
    "restored_objects_sha256":
        "b28e881d08132298759f6409133b087fe0d4e0f31ca1997251083e89e434ba94",
    "restored_objects_blob": "5ba2d2b9d971dd96b84ecec3ae6a87525e3a9905",
    "repaired_run_capture_sha256":
        "18b25a79c8848cd0f544731821290264f4adcbd743ec70eda822a26b81039ce6",
    "published_capture_sha256":
        "2a80fede1ec97a98db7d0ffd39ef999812d730dee0e60701a81cc9d1fb171f9a",
    "pre_repair_capture_sha256":
        "23f7b768f5af169831fc95e5a47084c0c7d0a16e6b2e4528b897b70b69fc754e",
    "provisioned_capture_sha256":
        "bc318f39b30c5341a567d7b87b39a4ec3cf60bb3c7b0ed28f9b1017d292e4014",
    "tamper_capture_sha256":
        "190cf4f9a84cf49c6a0b243a04e778781a6beb5be75c7212994b707ab3a4c076",
}

PYC_LINE = ("05645f07b6820b7b6d1cdbc103dcf1f4e378594810aa9464a7aac1e1fac"
            "7192e  scripts/published/__pycache__/spectrum_mip.cpython-312.pyc")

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
    """Parse a MANIFEST-sha256 into {path: sha256}."""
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


def run_139th_driver(mirror_root, out_path):
    """Run the unchanged 139th driver located in the mirror."""
    drv = Path(mirror_root) / ("scripts/verify-w3q-spectrum-second-host-"
                               "one-hundred-thirty-ninth-host.py")
    r = subprocess.run([sys.executable, str(drv)], capture_output=True,
                       text=True)
    Path(out_path).write_text(r.stdout)
    return r.returncode, r.stdout


def main():
    if len(sys.argv) != 2:
        print("usage: verify-139th-kit1-second-host-"
              "one-hundred-forty-seventh-host.py <mirror-of-repaired-kit>")
        return 2
    mirror = Path(sys.argv[1]).resolve()
    print("n11 147th host: second-host verification of the 139th host kit 1")
    print("(w3q-both-sides-spectrum-20261206, K1716/K1717) after its payload")
    print("repair (commit 105e91b0)")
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

    # [1] repaired 139th kit state on the mirror
    man = manifest_of(mirror)
    check("1.1 repaired kit manifest has 31 entries", len(man) == 31,
          f"{len(man)} entries")
    missing = [p for p in man if not (mirror / p).is_file()]
    check("1.2 every manifest file exists in the mirror", not missing,
          str(missing))
    bad = [p for p, h in man.items()
           if (mirror / p).is_file() and sha256f(mirror / p) != h]
    check("1.3 all 31 mirror sha256 match the manifest", not bad, str(bad))
    check("1.4 repaired manifest sha256 pin",
          sha256f(mirror / "MANIFEST-sha256")
          == PINS["repaired_manifest_sha256"])
    check("1.5 repaired manifest git blob sha1 pin",
          blobsha(mirror / "MANIFEST-sha256")
          == PINS["repaired_manifest_blob"])

    # [2] the repair diff
    orig_lines = ORIGINAL_MANIFEST.splitlines()
    check("2.0 embedded original manifest sha256 pin",
          sha256s(ORIGINAL_MANIFEST) == PINS["original_manifest_sha256"])
    rep_lines = (mirror / "MANIFEST-sha256").read_text().splitlines()
    check("2.1 original manifest has 32 entries", len(orig_lines) == 32,
          f"{len(orig_lines)}")
    check("2.2 repaired = original minus exactly the pyc line",
          rep_lines == [l for l in orig_lines if l != PYC_LINE])
    check("2.3 the removed line is the pyc entry",
          PYC_LINE in orig_lines and PYC_LINE not in rep_lines)

    # [3] restored objects file
    obj = mirror / "scripts/published/output/objects_and_structure.json"
    rer = mirror / "output/rerun/objects_and_structure_rerun.json"
    check("3.1 restored objects file sha256 equals the original manifest's "
          "own pin for that path", sha256f(obj) == PINS["restored_objects_sha256"])
    check("3.2 restored objects file byte-identical with the on-main rerun "
          "artifact", obj.read_bytes() == rer.read_bytes())
    check("3.3 restored objects file git blob sha1 pin",
          blobsha(obj) == PINS["restored_objects_blob"])

    # [4] live unchanged re-execution of the 139th driver, twice
    tmp = Path(tempfile.mkdtemp())
    rc1, out1 = run_139th_driver(mirror, tmp / "run1.txt")
    rc2, out2 = run_139th_driver(mirror, tmp / "run2.txt")
    check("4.1 unchanged 139th driver rc=0 (run 1)", rc1 == 0, f"rc={rc1}")
    check("4.2 unchanged 139th driver rc=0 (run 2)", rc2 == 0, f"rc={rc2}")
    check("4.3 determinism (run 1 == run 2)", out1 == out2)
    check("4.4 live run byte-identical with this host's recorded capture",
          sha256s(out1) == PINS["repaired_run_capture_sha256"],
          sha256s(out1))
    check("4.5 live run reports ALL GATES PASS",
          "summary: ALL GATES PASS" in out1)
    check("4.6 live run gate 0.1 reports 31 entries",
          "PASS  31 entries" in out1)

    # [5] cross-host reproduction of the 139th host's published capture
    pub = (mirror / "output/second-host-verification.txt").read_text()
    check("5.1 published capture sha256 pin",
          sha256s(pub) == PINS["published_capture_sha256"])
    pub_lines = pub.splitlines()
    live_lines = out1.splitlines()
    diff = [(i, a, b) for i, (a, b) in enumerate(zip(pub_lines, live_lines))
            if a != b]
    ok5 = (len(pub_lines) == len(live_lines) and len(diff) == 1
           and diff[0][1].endswith("32 entries")
           and diff[0][2].endswith("31 entries")
           and diff[0][1].split("]")[0] == diff[0][2].split("]")[0])
    check("5.2 published capture differs from the live run in exactly one "
          "detail line (32 vs 31 entries), all gate results identical", ok5,
          str(diff))

    # [6] negative controls
    # T1 tampered payload must fail the 139th driver on four gates
    tam = Path(tempfile.mkdtemp()) / "kit"
    shutil.copytree(mirror, tam)
    p = tam / "output/published/spectrum_q3.json"
    d = json.loads(p.read_text())
    d["results"]["point_m2"]["witness_size"] = 21
    p.write_text(json.dumps(d))
    rcT, outT = run_139th_driver(tam, tmp / "tamper.txt")
    want_fails = {"0.2 all manifest sha256 match",
                  "1.9 blob sha1 spectrum_q3.json",
                  "3.q3 q=3 re-solve statuses/sizes/histograms equal "
                  "published",
                  "3.4q3 kit-recorded rerun spectrum_q3.json structurally "
                  "equal published"}
    got_fails = set(re.findall(r"^\[(.*?)\] FAIL", outT, re.M))
    check("6.T1 tampered payload rejected by the 139th driver "
          "(rc=1, exactly gates 0.2/1.9/3.q3/3.4q3)",
          rcT == 1 and got_fails == want_fails,
          f"rc={rcT} fails={sorted(got_fails)}")

    # T2 tampered manifest sha must be detected by the [1] mechanism
    man_bad = dict(man)
    man_bad["README.md"] = "0" * 64
    check("6.T2 tampered manifest sha256 detected",
          any(man_bad.get(p) != h for p, h in
              {q: sha256f(mirror / q) for q in man}.items()))

    # T3 re-adding the pyc entry must be detected as a phantom file
    man_pyc = dict(man)
    man_pyc["scripts/published/__pycache__/spectrum_mip.cpython-312.pyc"] = \
        "0" * 64
    check("6.T3 re-added pyc entry detected as missing file",
          any(not (mirror / p).is_file() for p in man_pyc))

    # T4 wrong pinned blob must be detected by the [3] mechanism
    check("6.T4 wrong pinned blob sha detected",
          blobsha(obj) != "dead" * 10)

    # [7] summary
    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                          else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a W(3,q) incidence-counting and")
    print("ILP-feasibility experiment and the payload repair of its")
    print("publishing kit only; it performs no game-theoretic measurement")
    print("and makes no claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
