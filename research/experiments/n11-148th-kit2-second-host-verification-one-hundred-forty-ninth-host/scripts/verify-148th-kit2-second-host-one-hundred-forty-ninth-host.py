"""Offline second-host verification of the n11 148th host kit 2
(second-host verification of the 147th host kit 3, the structural
closeout chain audit of the window (a630ca6c, 451ff71a]), performed by
the 149th host (second kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

Method: the 148th kit 2 payload was mirrored from main (5 files, all
sha256-matching its published MANIFEST-sha256, all git blob sha1 equal
to the main listing), its unchanged offline driver was run twice
(rc=0 both, byte-identical, and byte-identical with the published
capture), and the window facts were re-collected live from main via
the connector API on 2026-12-06, hours after the 148th host's
collection (9 x get_commit detail=stats perPage=100; 9 x sha-scoped
list_commits perPage=2 parent walks; perPage=45/35 head-vs-bound
ancestry walks; 5 x get_file_contents at sha=451ff71a blob pins).
The fresh re-collection ships as output/live-recol-149-kit2.json
(sha256-pinned below); this driver compares it field-by-field with
the 148th kit 2's own shipped live-recol JSON, giving a triple
agreement: 147th kit 3 embedded CLAIMED == 148th live-recol == 149th
live-recol.

API zero-value omission convention (same as the 148th kit 2 driver):
absent per-file "additions" means 0, absent "changes" means 0, absent
stats "deletions" means 0; per-file deletions are derived as
changes - additions when absent. The normalization is applied to both
live records before comparison.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped live-recol JSON sha256 == pinned constant)
  [1] the 148th kit 2 payload mirror: 3 manifest entries, every
      sha256 matching, 5 git blob sha1 pins matching main, shipped
      live-recol sha256 pin
  [2] live unchanged re-execution of the 148th kit 2 driver, twice:
      rc=0, byte-identical, ALL GATES PASS, byte-identical with the
      published capture (pinned)
  [3] triple agreement, my fresh live-recol vs the 148th's shipped
      live-recol: window aggregates, 9 commit records normalized
      (sha/dates/msg_head/stats/all 97 path-instances), parents 9/9,
      parent walks 9/9, ancestry (head 45 / bound 35 / offset /
      compared / deepest), blob pins 5/5, re-derived per-commit
      arithmetic 9/9, date monotonicity 9/9
  [4] negative controls N1-N5 (each tampered copy of my live-recol
      must be detected by the same comparison functions)
  [5] summary and epistemic statement

Usage:
  python3 scripts/verify-148th-kit2-second-host-one-hundred-forty-ninth-host.py \
      <fresh-mirror-of-the-148th-kit-2-payload>
"""

import copy
import hashlib
import json
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

PINS = {
    # git blob sha1 of every file of the 148th kit 2 dir on main
    "k2_manifest_blob": "737fd0cbd6b9b3302af6e74569ad8a962365fda0",
    "k2_readme_blob": "127724ac3f0244127f49ff5ce3b7c70fff969012",
    "k2_liverecol_blob": "eccd5cd13397db032c7f56dd1d8508eb61641544",
    "k2_capture_blob": "cca22d24c0d9db849b524f5e0ca39293dcb71a81",
    "k2_driver_blob": "409eb79ba7058080153bff51226641a0c6f91fe0",
    # sha256 constants
    "k2_liverecol_sha256":
        "e0d8945dc5f76f528bb9b2aeef7346e7bf5f76b8e22840f2b63aa2be9159c947",
    "published_capture_sha256":
        "78b216ee355df8c1175e74cd198a8cf1dc2f3df2ee2fb0722a8990dcdf4333e7",
    "my_liverecol_sha256":
        "de8357ceb19c39af4d2630544680ddce5926ec64ac8e1cfd54f1083661406718",
}

K2_BLOBS = {
    "MANIFEST-sha256": PINS["k2_manifest_blob"],
    "README.md": PINS["k2_readme_blob"],
    "output/live-recol-148-kit2.json": PINS["k2_liverecol_blob"],
    "output/second-host-verification.txt": PINS["k2_capture_blob"],
    "scripts/verify-147th-kit3-second-host-"
    "one-hundred-forty-eighth-host.py": PINS["k2_driver_blob"],
}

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


def norm_file(f):
    a = f.get("additions") or 0
    c = f.get("changes") or 0
    d = f.get("deletions")
    if d is None:
        d = c - a
    return {"filename": f["filename"], "status": f["status"],
            "additions": a, "changes": c, "deletions": d}


def norm_commit(c):
    return {
        "sha": c["sha"],
        "author_date": c["author_date"],
        "committer_date": c["committer_date"],
        "msg_head": c["msg_head"],
        "stats": {"additions": c["stats"].get("additions") or 0,
                  "deletions": c["stats"].get("deletions") or 0},
        "files": [norm_file(f) for f in c["files"]],
    }


def commits_equal(a, b):
    return [norm_commit(c) for c in a] == [norm_commit(c) for c in b]


def parents_equal(a, b):
    return a == b


def ancestry_equal(a, b):
    return a == b


def main():
    import subprocess
    import sys
    if len(sys.argv) != 2:
        print("usage: verify-148th-kit2-second-host-"
              "one-hundred-forty-ninth-host.py <mirror148k2>")
        return 2
    k2 = Path(sys.argv[1]).resolve()
    print("n11 149th host: second-host verification of the 148th host kit 2")
    print("(second-host verification of the 147th host kit 3, structural")
    print("closeout chain audit of the window (a630ca6c, 451ff71a])")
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
    my_recol = json.loads(
        (KIT / "output/live-recol-149-kit2.json").read_text())
    check("0.3 own live-recol sha256 pin",
          sha256f(KIT / "output/live-recol-149-kit2.json")
          == PINS["my_liverecol_sha256"])

    # [1] the 148th kit 2 payload mirror
    man = manifest_of(k2)
    check("1.1 148th kit 2 manifest has 3 entries", len(man) == 3,
          f"{len(man)} entries")
    bad = [p for p, h in man.items() if sha256f(k2 / p) != h]
    check("1.2 all payload sha256 match the manifest", not bad, str(bad))
    blob_bad = [p for p, b in K2_BLOBS.items() if blobsha(k2 / p) != b]
    check("1.3 all 5 git blob sha1 pins match main",
          not blob_bad, str(blob_bad))
    check("1.4 shipped live-recol sha256 pin",
          sha256f(k2 / "output/live-recol-148-kit2.json")
          == PINS["k2_liverecol_sha256"])

    # [2] live unchanged re-execution of the 148th kit 2 driver, twice
    import tempfile
    tmp = Path(tempfile.mkdtemp())
    drv = k2 / ("scripts/verify-147th-kit3-second-host-"
                "one-hundred-forty-eighth-host.py")
    r1 = subprocess.run([sys.executable, str(drv)], capture_output=True,
                        text=True, cwd=k2)
    r2 = subprocess.run([sys.executable, str(drv)], capture_output=True,
                        text=True, cwd=k2)
    check("2.1 unchanged 148th kit 2 driver rc=0 (run 1)", r1.returncode == 0,
          f"rc={r1.returncode}")
    check("2.2 unchanged 148th kit 2 driver rc=0 (run 2)", r2.returncode == 0,
          f"rc={r2.returncode}")
    check("2.3 determinism (run 1 == run 2)", r1.stdout == r2.stdout)
    check("2.4 live run byte-identical with the publishing host's "
          "published capture",
          sha256s(r1.stdout) == PINS["published_capture_sha256"],
          sha256s(r1.stdout))
    check("2.5 live run reports ALL GATES PASS",
          "summary: ALL GATES PASS" in r1.stdout)

    # [3] triple agreement: my fresh live-recol vs the 148th's shipped one
    ship = json.loads((k2 / "output/live-recol-148-kit2.json").read_text())
    mine = my_recol
    check("3.1 window aggregates equal",
          ship["window"] == mine["window"], str(mine["window"]))
    check("3.2 commit records normalized equal (9 commits, "
          "97 path-instances, every field)",
          commits_equal(ship["commits"], mine["commits"]))
    check("3.3 parents equal 9/9",
          parents_equal(ship["parents"], mine["parents"]))
    check("3.4 parent walks equal 9/9",
          parents_equal(ship["parent_walks"], mine["parent_walks"]))
    check("3.5 ancestry equal (head 45 / bound 35 / offset / compared / "
          "deepest)",
          ancestry_equal(ship["ancestry"], mine["ancestry"]))
    check("3.6 blob pins equal 5/5",
          {p: v["api_sha_at_451ff71a"] for p, v in ship["blob_pins"].items()}
          == {p: v["api_sha_at_451ff71a"]
              for p, v in mine["blob_pins"].items()})
    ok_arith = all(
        norm_commit(c)["stats"]["additions"]
        == sum(f["additions"] for f in norm_commit(c)["files"])
        and norm_commit(c)["stats"]["deletions"]
        == sum(f["deletions"] for f in norm_commit(c)["files"])
        for c in mine["commits"])
    check("3.7 re-derived per-commit arithmetic (stats == per-file sums) "
          "9/9", ok_arith)
    dates = [c["author_date"] for c in mine["commits"]]
    ok_dates = (all(dates[i] < dates[i + 1] for i in range(len(dates) - 1))
                and all(c["author_date"] == c["committer_date"]
                        for c in mine["commits"]))
    check("3.8 date monotonicity and author == committer 9/9", ok_dates)

    # [4] negative controls (tampered copies of my live-recol)
    t = copy.deepcopy(mine)
    t["commits"][0]["files"][0]["additions"] = \
        (t["commits"][0]["files"][0].get("additions") or 0) + 1
    check("4.N1 tampered additions detected by the commit comparison",
          not commits_equal(ship["commits"], t["commits"]))

    t = copy.deepcopy(mine)
    first = t["commits"][0]["sha"]
    t["parents"][first] = "0" * 40
    check("4.N2 tampered parent detected by the parent comparison",
          not parents_equal(ship["parents"], t["parents"]))

    t = copy.deepcopy(mine)
    t["commits"] = t["commits"][:-1]
    check("4.N3 dropped commit detected by shape + commit comparison",
          len(t["commits"]) != len(ship["commits"])
          and not commits_equal(ship["commits"], t["commits"]))

    t = copy.deepcopy(mine)
    t["blob_pins"][list(t["blob_pins"])[0]]["api_sha_at_451ff71a"] = \
        "0" * 40
    check("4.N4 tampered blob pin detected by the blob pin comparison",
          {p: v["api_sha_at_451ff71a"] for p, v in ship["blob_pins"].items()}
          != {p: v["api_sha_at_451ff71a"]
              for p, v in t["blob_pins"].items()})

    t = copy.deepcopy(mine)
    t["ancestry"]["offset"] = 8
    check("4.N5 tampered ancestry offset detected by the ancestry "
          "comparison",
          not ancestry_equal(ship["ancestry"], t["ancestry"]))

    # [5] summary
    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                          else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit is a structural second-host verification of a repository")
    print("closeout-chain audit only; it performs no game-theoretic")
    print("measurement and makes no claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
