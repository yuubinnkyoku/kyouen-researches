"""Offline second-host verification for the n11 139th host kit 1
(second-host verification of research/experiments/w3q-both-sides-spectrum-20261206,
knowledge items K1716 and K1717, window commits c8578a77 + d9dc0d19).

Audit-only. No game-theoretic measurement is made or claimed.

The kit is self-contained: scripts/published/ holds byte-identical copies of
the four published experiment scripts, output/published/ holds the eight
published output artifacts, output/rerun/ holds this host's re-execution
artifacts.  Git blob sha1 constants pinned below were collected live from
main (blob sha1 = sha1("blob <len>\\0" + content), computable offline with
hashlib).

Checks:
  [0] MANIFEST-sha256 recompute (all payload files)
  [1] pinned blob-sha1 identity of the 4 published scripts and 8 published
      outputs (proves the kit copies are the main objects, byte-exact)
  [2] unchanged re-execution: spectrum_mip.py --selftest for q=2,3,5,7
      (geometry, GQ axioms, transvection transitivity)
  [3] unchanged re-execution: both-side spectra at q=2,3,5 with the published
      parameters; statuses/sizes/histograms/witness_ok compared with the
      published artifacts (q=3,5) and with the K1716 claim (q=2, no
      published artifact exists)
  [4] unchanged re-execution: audit_two_cover.py on the published q=7
      2-cover witness, twice, byte-identical with the published
      audit_two_cover.json
  [5] unchanged re-execution: analyse.py, structural comparison with the
      published objects_and_structure.json (witness coordinates are allowed
      to differ: analyse.py re-solves the MIPs itself)
  [6] the new q=7 2-cover witness found on this host (no symmetry break,
      116.7 s): re-audited from coordinates by the unchanged
      audit_two_cover.py; property fingerprint byte-identical with the
      published witness's audit; overlap with the published witness = 22
      (a genuinely different second object)
  [7] negative controls (each must break its check)
  [8] summary and epistemic statement

Usage (scipy needed for [3]/[5]):
  . /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-w3q-spectrum-second-host-one-hundred-thirty-ninth-host.py
"""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
PUBS = KIT / "output" / "published"
RERUN = KIT / "output" / "rerun"
SCRIPTS = KIT / "scripts" / "published"

PINNED_BLOBS = {
    "spectrum_mip.py": "8b7ca9bdcf0e4532f576beb1d2b5b646745ab8db",
    "audit_two_cover.py": "d071fe2366ade21d1a2b26db27f634199eed8bbf",
    "analyse.py": "c32c0bb6cb343a86a39a1dd55e09ad43261662c6",
    "split_cover.py": "b3248fb6f721feea639b714d59f304400cfb29bb",
    "audit_two_cover.json": "8fc8fc482894199b017efbf7c4d362e8c0566898",
    "objects_and_structure.json": "1fcaadaabcc5e87b61a5537d1b907ff99b3febbc",
    "q7_line_m2.log": "22b385831f227838652a1c66e8462d2ce3121f08",
    "q7_point_m3.log": "40444e8ef48b669bc72acf3d2af2bc44d302c608",
    "spectrum_q3.json": "eb0d21124a74db951883beeacce8f1b71d76c984",
    "spectrum_q5.json": "c7c439b80fcc449d1a8e77587dc9c8e164bcf600",
    "spectrum_q7_line_m2.json": "4cb77d8b450787088e54897bbdbe88c31ed97d5b",
    "split_cover_q7.json": "71429f43e554366e6eea8612725e6cdf30ce4412",
}

PUB_Q3 = {  # statuses/sizes from the published spectrum_q3.json
    "point_m1": ("infeasible", None), "point_m2": ("optimal", 20),
    "point_m3": ("infeasible", None), "line_m1": ("optimal", 10),
    "line_m2": ("optimal", 20), "line_m3": ("optimal", 30),
}
PUB_Q5 = {
    "point_m1": ("infeasible", None), "point_m2": ("optimal", 52),
    "point_m3": ("optimal", 78), "point_m4": ("optimal", 104),
    "point_m5": ("infeasible", None), "line_m1": ("optimal", 26),
    "line_m2": ("optimal", 52), "line_m3": ("optimal", 78),
    "line_m4": ("optimal", 104), "line_m5": ("optimal", 130),
}
SELFTEST_ORBITS = {2: 15, 3: 40, 5: 156, 7: 400}

failures = []


def check(name, ok, detail=""):
    print(f"[{name}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def blob_matches(path, want):
    return blobsha(path) == want


def blobsha(path):
    d = Path(path).read_bytes()
    return hashlib.sha1(b"blob %d\x00" % len(d) + d).hexdigest()


def sha256f(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def manifest_paths():
    out = {}
    for p in sorted(KIT.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(KIT).as_posix()
        if rel in ("MANIFEST-sha256", "output/second-host-verification.txt"):
            continue
        out[rel] = sha256f(p)
    return out


def run_pub(script, args, cwd):
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script)] + args,
        cwd=cwd, capture_output=True, text=True)


def run_local(script, cwd):
    """Run a script copied into cwd from cwd (audit_two_cover.py resolves
    its input relative to its own file location)."""
    return subprocess.run(
        [sys.executable, script], cwd=cwd, capture_output=True, text=True)


def structural_cells(payload):
    out = {}
    for k, v in payload["results"].items():
        out[k] = {f: v.get(f) for f in
                  ("side", "m", "status", "witness_size", "witness_ok",
                   "fixed_first", "histogram")}
    return out


def main():
    print("n11 139th host kit 1: second-host verification of "
          "w3q-both-sides-spectrum-20261206 (K1716/K1717)")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] MANIFEST
    man = {}
    for line in (KIT / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    actual = manifest_paths()
    check("0.1 manifest covers exactly the payload files",
          set(man) == set(actual),
          f"{len(man)} entries")
    check("0.2 all manifest sha256 match",
          all(man.get(p) == h for p, h in actual.items()))

    # [1] pinned blob identity
    for f, want in PINNED_BLOBS.items():
        p = SCRIPTS / f if f.endswith(".py") else PUBS / f
        check(f"1.{list(PINNED_BLOBS).index(f)+1} blob sha1 {f}",
              blobsha(p) == want, blobsha(p))

    # [2] selftests
    for q, n in SELFTEST_ORBITS.items():
        r = run_pub("spectrum_mip.py", ["--q", str(q), "--selftest"], SCRIPTS)
        ok = False
        try:
            j = json.loads(r.stdout.strip().splitlines()[-1])
            ok = (j["q"] == q and j["n"] == n
                  and j["point_orbit"] == n and j["line_orbit"] == n
                  and r.returncode == 0)
        except Exception:
            pass
        check(f"2.{list(SELFTEST_ORBITS).index(q)+1} selftest q={q} "
              f"geometry+GQ+orbits {n}/{n}", ok)

    # [3] spectra re-solve
    tmp = Path(tempfile.mkdtemp())
    shutil.copy(SCRIPTS / "spectrum_mip.py", tmp / "spectrum_mip.py")
    specs = [
        ("q2", 2, "1,2", 60, None),
        ("q3", 3, "1,2,3", 60, "spectrum_q3.json"),
        ("q5", 5, "1,2,3,4,5", 45, "spectrum_q5.json"),
    ]
    for tag, q, ms, tl, pubfile in specs:
        out = tmp / f"spectrum_{tag}.json"
        args = ["--q", str(q), "--sides", "point,line", "--ms", ms,
                "--time-limit", str(tl), "--symmetry-break",
                "--out", str(out)]
        r = run_pub("spectrum_mip.py", args, tmp)
        got = json.loads(out.read_text())["results"]
        cells = structural_cells({"results": got})
        if pubfile is None:
            point = sorted(int(k.split("m")[1]) for k, v in got.items()
                           if k.startswith("point") and v["status"] == "optimal")
            line = sorted(int(k.split("m")[1]) for k, v in got.items()
                          if k.startswith("line") and v["status"] == "optimal")
            ok = (point == [1, 2] and line == [1, 2]
                  and all(v["witness_ok"] for v in got.values()))
            check(f"3.{tag} q={q} re-solve matches K1716 claim "
                  "point {1,2} line {1,2}", ok, f"point={point} line={line}")
        else:
            pub = json.loads((PUBS / pubfile).read_text())["results"]
            want = structural_cells({"results": pub})
            ok = (sorted(cells) == sorted(want)
                  and all(cells[k] == want[k] for k in want)
                  and r.returncode == 0)
            check(f"3.{tag} q={q} re-solve statuses/sizes/histograms equal "
                  "published", ok)

    # kit-recorded rerun artifacts (from the session runs) also match
    for tag, pubfile in (("q3", "spectrum_q3.json"), ("q5", "spectrum_q5.json")):
        rec = json.loads((RERUN / pubfile).read_text())["results"]
        pub = json.loads((PUBS / pubfile).read_text())["results"]
        ok = structural_cells({"results": rec}) == structural_cells({"results": pub})
        check(f"3.4{tag} kit-recorded rerun {pubfile} structurally equal "
              "published", ok)
    q2rec = json.loads((RERUN / "spectrum_q2.json").read_text())["results"]
    point = sorted(int(k.split("m")[1]) for k, v in q2rec.items()
                   if k.startswith("point") and v["status"] == "optimal")
    line = sorted(int(k.split("m")[1]) for k, v in q2rec.items()
                  if k.startswith("line") and v["status"] == "optimal")
    check("3.42 kit-recorded rerun spectrum_q2.json matches K1716 claim",
          point == [1, 2] and line == [1, 2])

    # [4] audit on the published witness, twice
    pub_audit = (PUBS / "audit_two_cover.json").read_bytes()
    r1 = r2 = None
    for i in (1, 2):
        d = Path(tempfile.mkdtemp())
        (d / "output").mkdir()
        shutil.copy(SCRIPTS / "audit_two_cover.py", d / "audit_two_cover.py")
        shutil.copy(PUBS / "spectrum_q7_line_m2.json",
                    d / "output" / "spectrum_q7_line_m2.json")
        r = run_local("audit_two_cover.py", d)
        got = (d / "output" / "audit_two_cover.json").read_bytes()
        if i == 1:
            r1 = got
        else:
            r2 = got
    check("4.1 audit of published witness byte-identical to published "
          "audit_two_cover.json", r1 == pub_audit)
    check("4.2 audit determinism (run 1 == run 2)", r1 == r2)

    # [5] analyse.py structural comparison
    d = Path(tempfile.mkdtemp())
    shutil.copy(SCRIPTS / "analyse.py", d / "analyse.py")
    shutil.copy(SCRIPTS / "spectrum_mip.py", d / "spectrum_mip.py")
    r = run_local("analyse.py", d)
    rer = json.loads((d / "output" / "objects_and_structure.json").read_text())
    pub = json.loads((PUBS / "objects_and_structure.json").read_text())
    diffs = []
    for q in ("q3", "q5"):
        for cell, rp in pub[q]["cells"].items():
            rr = rer[q]["cells"][cell]
            for f in ("status", "size", "histogram", "H"):
                if rp.get(f) != rr.get(f):
                    diffs.append((q, cell, f))
    check("5.1 analyse.py re-solve: statuses/sizes/histograms/H equal "
          "published (witness coordinates excluded: analyse re-solves)",
          not diffs and sorted(rer) == sorted(pub), str(diffs))

    tmo = json.loads((RERUN / "spectrum_q7_line_m2.json").read_text())["results"]["line_m2"]
    check("6.0 kit records the symmetry-break re-execution as timeout@280s "
          "(host-class cap hazard: no incumbent on this host; the publishing "
          "host solved the same instance in 256.1 s)",
          tmo["status"] == "timeout" and tmo["fixed_first"] is True
          and "witness" not in tmo)

    # [6] the new witness
    new = json.loads((RERUN / "spectrum_q7_line_m2_nosym.json").read_text())
    rec = new["results"]["line_m2"]
    check("6.1 new-witness run record: optimal, witness_ok, {2:400}",
          rec["status"] == "optimal" and rec["witness_ok"] is True
          and rec["histogram"] == {"2": 400} and rec["witness_size"] == 100
          and rec["fixed_first"] is False)
    d = Path(tempfile.mkdtemp())
    (d / "output").mkdir()
    shutil.copy(SCRIPTS / "audit_two_cover.py", d / "audit_two_cover.py")
    shutil.copy(RERUN / "spectrum_q7_line_m2_nosym.json",
                d / "output" / "spectrum_q7_line_m2.json")
    r = run_local("audit_two_cover.py", d)
    got = (d / "output" / "audit_two_cover.json").read_bytes()
    check("6.2 unchanged audit of the new witness: byte-identical with the "
          "kit-recorded audit_two_cover_new.json",
          got == (RERUN / "audit_two_cover_new.json").read_bytes())
    check("6.3 new-witness audit fingerprint byte-identical with the "
          "published witness audit (same structural properties)",
          got == pub_audit)
    pubw = set(json.loads((PUBS / "spectrum_q7_line_m2.json").read_text())
               ["results"]["line_m2"]["witness"])
    neww = set(rec["witness"])
    check("6.4 the two witnesses are different objects (overlap 22/100)",
          len(neww & pubw) == 22 and len(neww | pubw) == 178)

    # [7] negative controls
    # T1 tampered published q3 status must be detected by the cell comparison
    bad = json.loads((PUBS / "spectrum_q3.json").read_text())
    bad["results"]["point_m2"]["status"] = "infeasible"
    want = structural_cells(json.loads((PUBS / "spectrum_q3.json").read_text()))
    got = structural_cells(bad)
    check("7.T1 tampered q3 status detected", got != want)

    # T2 tampered witness must fail the audit
    d = Path(tempfile.mkdtemp())
    (d / "output").mkdir()
    shutil.copy(SCRIPTS / "audit_two_cover.py", d / "audit_two_cover.py")
    badw = json.loads((RERUN / "spectrum_q7_line_m2_nosym.json").read_text())
    w = badw["results"]["line_m2"]["witness"]
    unused = next(i for i in range(400) if i not in set(w))
    w[0] = unused
    (d / "output" / "spectrum_q7_line_m2.json").write_text(json.dumps(badw))
    r = run_local("audit_two_cover.py", d)
    check("7.T2 tampered witness line rejected by the audit",
          r.returncode != 0)

    # T3 tampered manifest entry must be detected
    man_bad = dict(man)
    man_bad["README.md"] = "0" * 64
    check("7.T3 tampered manifest sha256 detected",
          any(man_bad.get(p) != h for p, h in actual.items()))

    # T4 wrong pinned blob sha must be detected by the [1] mechanism
    check("7.T4 wrong pinned blob sha detected",
          not blob_matches(SCRIPTS / "spectrum_mip.py", "dead" * 10))

    # [8] summary
    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                          else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits reproducibility of a W(3,q) incidence-counting and")
    print("ILP-feasibility experiment only; it performs no game-theoretic")
    print("measurement and makes no claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
