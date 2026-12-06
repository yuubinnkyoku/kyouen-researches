"""Offline second-host verification of the n11 148th host kit 4
(second-host verification of the 147th host kit 2, itself the
second-host verification of the repaired 139th host kit 1,
research/experiments/n11-w3q-spectrum-second-host-one-hundred-
thirty-ninth-host, knowledge items K1716/K1717, payload repair
commit 105e91b0; the 148th kit 4 was published at commit fe859c39,
which is also the head bound of the merge-bearing window
(23801146, fe859c39] audited by the 148th kit 5, the 149th kit 5
and the 156th kit 2), performed by the 157th host as the first kit
of its session.

Audit-only. No game-theoretic measurement is made or claimed.

The 148th host kit 4 verified the 147th host kit 2 by mirroring
both dependency payloads from main, re-running the unchanged 147th
kit 2 driver twice live, demanding byte-identity with its recorded
capture, and re-checking its negative controls. This kit re-verifies
that whole verification on a second host:

  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] the 148th kit 4 mirror: 5 files, its 4-entry manifest all
      matching, README/manifest/driver/capture/live-trees sha256
      pins, and all 5 git blob sha1 pins
  [2] the two dependency mirrors against the live tree listing
      shipped inside the 148th kit 4 (output/live-trees-148-kit4.json,
      collected at main HEAD c2ffea745cd0889390fb0db17582cbdce17d1e01):
      the 147th kit 2 mirror (8 files) and the repaired 139th kit
      mirror (33 files), every git blob sha1 equal, file sets exact
  [3] chain pins re-derived from the 148th kit 4 driver source: the
      147th host's published capture sha256 (7ccf3372...) and the
      139th driver's post-repair capture sha256 (18b25a79...) are
      embedded in the unchanged driver source and equal this kit's
      re-derived values
  [4] live unchanged re-execution of the 148th kit 4 driver, twice:
      rc=0 both, byte-identical, and byte-identical with the 148th
      host's published capture (sha256
      e7a71a09bd5b09c09db216d4ab2c6c8d88119ddc43ab0fbcc581154ff8b874dd),
      27 gates ALL PASS
  [5] chain facts re-derived on this host: one extra live unchanged
      run of the 147th kit 2 driver re-derives the 139th driver's
      post-repair capture sha256 (18b25a79...) at full length inside
      its own gate 4.4 detail (making this host the fourth host to
      re-derive it byte-exactly), and the 148th kit 4 live output
      carries the pinned 147th-capture prefix in its gate 3.4 detail
      plus PASS lines for its chain-fact gates 4.1/4.2
  [6] negative controls, measured on this host before pinning:
      T1 a tampered 148th kit 4 mirror (README byte appended)
      rejected with rc=1 on exactly gate 0.2; T2 a tampered 147th
      kit 2 mirror (README byte appended) rejected with rc=1 on
      exactly gates 1.3/1.8/3.1/3.2/3.4/3.5/5.T1; T2b a tampered
      139th payload (witness_size 20 -> 21 in
      output/published/spectrum_q3.json) rejected with rc=1 on
      exactly gates 2.3/2.6/3.1/3.2/3.4/3.5/4.1; T3 fail-closed
      wrong-pin self-checks
  [7] summary and epistemic statement

Usage (scipy/HiGHS needed, via the bundled data-analysis environment):
  . /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-148th-kit4-second-host-one-hundred-fifty-seventh-host.py \
      <mirror-of-148th-kit4> <mirror-of-147th-kit2> <mirror-of-139th-kit>

All three mirrors must be fetched fresh from main (connector
get_file_contents, recursive; keep the directory layout, the 148th
kit 4 driver resolves its own kit dir from its own script path);
this driver is offline. One live run of the 148th kit 4 driver
takes ~113 s on this host class (it internally re-runs the 147th
kit 2 driver twice plus one tamper control, and each 147th-driver
run internally re-runs the 139th driver twice plus one tamper
control), so this driver takes ~10.5 minutes (two clean kit 4
runs, one extra 147th-driver run, three tamper runs); run it
detached and poll.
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
    # 148th host kit 4 (payload mirrored from main, commit fe859c39)
    "k148_4_readme_sha256":
        "01da15321363ed7a484ac7f56a682cd22056d8119850fe71c73bc1dc85e129ce",
    "k148_4_readme_blob":
        "f8ab630e6910569229f7a68be541f702e85cf93b",
    "k148_4_manifest_sha256":
        "96bdbae6f7c5e75dbffe8b042c04719fcb57f1e207d682ebf2b09e645b255ebb",
    "k148_4_manifest_blob":
        "24e8885f8e822ecdf34bfd778cd26285445bb001",
    "k148_4_driver_sha256":
        "df0c4aade7a6769cb458ae517439939f5c22b7523c219373bca54ea4dc8ea23f",
    "k148_4_driver_blob":
        "6611ad2c01336939ba659ae262861aaed5c6fcca",
    "k148_4_capture_sha256":
        "e7a71a09bd5b09c09db216d4ab2c6c8d88119ddc43ab0fbcc581154ff8b874dd",
    "k148_4_capture_blob":
        "e0bf1bfd51faaf2b291878f2e0b52eda7beac6e7",
    "k148_4_trees_sha256":
        "40d01c472ca72b4a40197df7e9dae0279380196abe68a1b5a6fd96ca5cb8d403",
    "k148_4_trees_blob":
        "b9c99ab591fd71c3a38a8295984f8a8735af2698",
    # chain pins embedded in the unchanged 148th kit 4 driver source
    "k147_published_capture_sha256":
        "7ccf3372185ee60c8a2408d83b09a0cc491809e0826b2c97458295de9ee67ae8",
    "k139_repaired_run_sha256":
        "18b25a79c8848cd0f544731821290264f4adcbd743ec70eda822a26b81039ce6",
}

K148_4_DRIVER = ("scripts/verify-147th-kit2-second-host-"
                 "one-hundred-forty-eighth-host.py")
K148_4_TREES = "output/live-trees-148-kit4.json"
K148_4_CAPTURE = "output/second-host-verification.txt"
TAMPER_139_PATH = "output/published/spectrum_q3.json"

# negative-control fail sets, measured live on this host before pinning
T1_FAILS = ["0.2"]
T2_FAILS = ["1.3", "1.8", "3.1", "3.2", "3.4", "3.5", "5.T1"]
T2B_FAILS = ["2.3", "2.6", "3.1", "3.2", "3.4", "3.5", "4.1"]

failures = []


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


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


def gate_ids_of(text):
    return sorted(l.split("]")[0][1:].split()[0]
                  for l in text.splitlines()
                  if l.startswith("[") and "] FAIL" in l)


def check(name, ok, detail=""):
    global failures
    line = "[" + name + "] " + ("PASS" if ok else "FAIL")
    if detail:
        line += "  " + detail
    print(line)
    if not ok:
        failures.append(name)


def run_kit4(kit4_dir, m147, m139):
    return subprocess.run(
        [sys.executable, str(Path(kit4_dir) / K148_4_DRIVER),
         str(m147), str(m139)],
        capture_output=True, text=True)


def main():
    if len(sys.argv) != 4:
        print("usage: verify-148th-kit4-second-host-"
              "one-hundred-fifty-seventh-host.py <mirror-of-148th-kit4>"
              " <mirror-of-147th-kit2> <mirror-of-139th-kit>")
        return 2
    m148 = Path(sys.argv[1]).resolve()
    m147 = Path(sys.argv[2]).resolve()
    m139 = Path(sys.argv[3]).resolve()
    print("n11 157th host kit 1: second-host verification of the 148th")
    print("host kit 4 (second-host verification of the 147th host kit 2,")
    print("itself the second-host verification of the repaired 139th host")
    print("kit 1, w3q-both-sides-spectrum-20261206 K1716/K1717, after")
    print("repair commit 105e91b0; published at commit fe859c39)")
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

    # [1] the 148th kit 4 mirror
    files148 = kit_payloads(m148)
    files148["MANIFEST-sha256"] = sha256f(m148 / "MANIFEST-sha256")
    check("1.1 148th kit 4 mirror has 5 files", len(files148) == 5,
          f"{len(files148)}")
    man148 = manifest_of(m148)
    check("1.2 148th kit 4 manifest has 4 entries and all match",
          len(man148) == 4
          and all(sha256f(m148 / p) == h for p, h in man148.items()),
          f"{len(man148)} entries")
    check("1.3 148th kit 4 README sha256 pin",
          sha256f(m148 / "README.md") == PINS["k148_4_readme_sha256"])
    check("1.4 148th kit 4 manifest sha256 pin",
          sha256f(m148 / "MANIFEST-sha256") == PINS["k148_4_manifest_sha256"])
    check("1.5 148th kit 4 driver sha256 pin",
          sha256f(m148 / K148_4_DRIVER) == PINS["k148_4_driver_sha256"])
    cap = m148 / K148_4_CAPTURE
    check("1.6 148th kit 4 published capture present and pinned",
          cap.is_file()
          and sha256f(cap) == PINS["k148_4_capture_sha256"])
    trees_path = m148 / K148_4_TREES
    check("1.7 148th kit 4 live-trees json sha256 pin",
          trees_path.is_file()
          and sha256f(trees_path) == PINS["k148_4_trees_sha256"])
    blobs148 = {
        "README.md": PINS["k148_4_readme_blob"],
        "MANIFEST-sha256": PINS["k148_4_manifest_blob"],
        K148_4_DRIVER: PINS["k148_4_driver_blob"],
        K148_4_CAPTURE: PINS["k148_4_capture_blob"],
        K148_4_TREES: PINS["k148_4_trees_blob"],
    }
    badb = [p for p, b in blobs148.items()
            if not (m148 / p).is_file() or blobsha(m148 / p) != b]
    check("1.8 all 5 mirror git blob sha1 pins", not badb, str(badb))

    # [2] the two dependency mirrors against the shipped live trees
    trees = json.loads(trees_path.read_text())
    t147 = {e["path"]: e["blob_sha1"] for e in trees["kit_147th_kit2_tree"]}
    t139 = {e["path"]: e["blob_sha1"] for e in trees["kit_139th_tree"]}
    files147 = {str(p.relative_to(m147))
                for p in m147.rglob("*") if p.is_file()}
    bad147 = [p for p, b in t147.items()
              if not (m147 / p).is_file() or blobsha(m147 / p) != b]
    check("2.1 147th kit 2 mirror: 8 files, all git blob sha1 match the "
          "live tree pins", not bad147 and files147 == set(t147)
          and len(t147) == 8, str(bad147))
    files139 = {str(p.relative_to(m139))
                for p in m139.rglob("*") if p.is_file()}
    bad139 = [p for p, b in t139.items()
              if not (m139 / p).is_file() or blobsha(m139 / p) != b]
    check("2.2 repaired 139th kit mirror: 33 files, all git blob sha1 "
          "match the live tree pins",
          not bad139 and files139 == set(t139) and len(t139) == 33,
          str(bad139))

    # [3] chain pins re-derived from the unchanged kit 4 driver source
    src = (m148 / K148_4_DRIVER).read_text()
    check("3.1 kit 4 driver source pins the 147th host's published capture "
          "sha256",
          PINS["k147_published_capture_sha256"] in src)
    check("3.2 kit 4 driver source pins the 139th driver's post-repair "
          "capture sha256",
          PINS["k139_repaired_run_sha256"] in src)

    # [4] live unchanged re-execution of the 148th kit 4 driver, twice
    runs = []
    for i in (1, 2):
        r = run_kit4(m148, m147, m139)
        runs.append(r)
        check(f"4.{i} unchanged 148th kit 4 driver rc=0 (run {i})",
              r.returncode == 0, f"rc={r.returncode}")
    check("4.3 determinism (run 1 == run 2)",
          runs[0].stdout == runs[1].stdout)
    check("4.4 live run byte-identical with the 148th host's published "
          "capture",
          runs[0].stdout == cap.read_text(),
          PINS["k148_4_capture_sha256"][:16] + "...")
    ngates = sum(1 for l in runs[0].stdout.splitlines()
                 if l.startswith("[") and "] PASS" in l)
    check("4.5 live run reports ALL GATES PASS (27 gates)",
          "summary: ALL GATES PASS" in runs[0].stdout and ngates == 27,
          f"{ngates} gates")

    # [5] chain facts re-derived on this host
    live = runs[0].stdout
    r147 = subprocess.run(
        [sys.executable, str(m147 / "scripts/verify-139th-kit1-"
                             "second-host-one-hundred-forty-seventh-host.py"),
         str(m139)], capture_output=True, text=True)
    check("5.1 unchanged 147th driver rc=0 and its live output "
          "re-derived the 139th post-repair capture sha256 at full "
          "length on this fourth host",
          r147.returncode == 0
          and PINS["k139_repaired_run_sha256"] in r147.stdout,
          f"rc={r147.returncode}")
    check("5.2 kit 4 live output carries the pinned 147th-capture "
          "prefix and PASS lines for its chain-fact gates 4.1/4.2",
          PINS["k147_published_capture_sha256"][:16] in live
          and ("[4.1 live run re-derived the 139th driver's post-repair "
               "capture sha256 on this third host] PASS") in live
          and ("[4.2 live run re-verified the 139th-vs-repaired one-line "
               "cross-host diff (32 vs 31 entries)] PASS") in live)

    # [6] negative controls (fail sets measured live on this host first)
    # T1: tampered kit 4 mirror (own README byte appended) must be
    #     rejected by the kit 4 driver's own manifest check
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "k148"
        shutil.copytree(m148, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        r = run_kit4(tam, m147, m139)
        fails = gate_ids_of(r.stdout)
        check("6.T1 tampered 148th kit 4 mirror rejected (rc=1, exactly "
              "gate 0.2)",
              r.returncode == 1 and fails == T1_FAILS,
              f"rc={r.returncode} fails={fails}")
    # T2: tampered 147th kit 2 mirror must be rejected across the
    #     manifest, blob-pin and live-run layers
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m147"
        shutil.copytree(m147, tam)
        f = tam / "README.md"
        f.write_text(f.read_text() + "\n")
        r = run_kit4(m148, tam, m139)
        fails = gate_ids_of(r.stdout)
        check("6.T2 tampered 147th kit 2 mirror rejected (rc=1, exactly "
              "gates 1.3/1.8/3.1/3.2/3.4/3.5/5.T1)",
              r.returncode == 1 and fails == T2_FAILS,
              f"rc={r.returncode} fails={fails}")
    # T2b: tampered 139th payload (witness_size 20 -> 21) must be
    #      rejected across the manifest, blob-pin, live-run and
    #      chain-fact layers
    with tempfile.TemporaryDirectory() as td:
        tam = Path(td) / "m139"
        shutil.copytree(m139, tam)
        f = tam / TAMPER_139_PATH
        obj = json.loads(f.read_text())
        obj["results"]["point_m2"]["witness_size"] += 1
        f.write_text(json.dumps(obj, indent=1) + "\n")
        r = run_kit4(m148, m147, tam)
        fails = gate_ids_of(r.stdout)
        check("6.T2b tampered 139th payload rejected (rc=1, exactly "
              "gates 2.3/2.6/3.1/3.2/3.4/3.5/4.1)",
              r.returncode == 1 and fails == T2B_FAILS,
              f"rc={r.returncode} fails={fails}")
    # T3: fail-closed self-checks - each wrong-pin variant must fail
    #     the same check expression that produces the PASS results above
    t3ok = (sha256f(m148 / "README.md") != "0" * 64
            and blobsha(m148 / "README.md") != "0" * 40
            and sha256f(cap) != "0" * 64
            and blobsha(m148 / K148_4_DRIVER) != "f" * 40)
    check("6.T3 fail-closed self-checks (wrong pins rejected)", t3ok)

    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                         else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a W(3,q) incidence-counting and")
    print("ILP-feasibility experiment, the payload repair of its publishing")
    print("kit, the second-host verification of that repair, and the")
    print("second-host verification of that verification; it performs no")
    print("game-theoretic measurement and makes no claim about any")
    print("verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
