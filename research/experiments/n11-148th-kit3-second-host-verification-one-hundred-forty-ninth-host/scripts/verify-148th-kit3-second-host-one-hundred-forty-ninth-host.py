"""Offline second-host verification of the n11 148th host kit 3
(structural closeout chain audit of the window (451ff71a, 23801146],
the first merge-aware audit in the series), performed by the 149th host
(third kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

Method: the 148th kit 3 payload was mirrored from main (5 files, all
sha256-matching its published MANIFEST-sha256), its unchanged offline
verifier was run twice (rc=0 both, byte-identical, byte-identical with
the published output/structural-audit.txt), and the window facts were
re-collected live from main via the connector API on 2026-12-06, hours
after the 148th host's collection (14 x get_commit detail=stats
perPage=100; 14 x sha-scoped list_commits perPage=2 walks; 3 x
perPage=3 merge walks; perPage=50/35 head-vs-bound ancestry walks;
8 content probes at pinned shas; 11 blob pins at sha=23801146). The
fresh collection ships as output/window-audit-data-149-kit3.json
(sha256-pinned below); this driver compares it field-by-field with the
148th kit 3's own shipped window data and independently re-derives the
merge first-parent characterization from the diff signatures.

API zero-value omission convention (same as the prior kits): absent
per-file "additions"/"changes" means 0, absent stats "deletions" means
0; per-file deletions are derived as changes - additions when absent.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped window data sha256 == pinned constant)
  [1] the 148th kit 3 payload mirror: 3 manifest entries, every
      sha256 matching, 5 git blob sha1 pins matching main, shipped
      window data sha256 pin
  [2] live unchanged re-execution of the 148th kit 3 verifier, twice:
      rc=0, byte-identical, ALL GATES PASS, byte-identical with the
      published output (pinned)
  [3] fresh live re-collection vs the 148th's shipped window data:
      window aggregates, 14 commit records normalized (every field,
      68 path-instances), walk_next 14/14, merge walks 3/3, ancestry
      (head 50 / bound 35 / prefix at offset 14), 8 content probes
      (status + apiSha), 11 blob pins, spine/side-arm structure
      consistent with the walks, bound link
  [4] merge first-parent characterization independently re-derived
      from the fresh per-file data (diff signatures): 32062f52 ==
      b8443670; 2e0c6e0c == union(2ccc042c, 49e8327e);
      437caaa6 == 95886868
  [5] re-derived per-commit arithmetic 14/14 and date checks
  [6] negative controls N1-N5 (each tampered copy of my window data
      must be detected by the same comparison functions)
  [7] summary and epistemic statement

Usage:
  python3 scripts/verify-148th-kit3-second-host-one-hundred-forty-ninth-host.py \
      <fresh-mirror-of-the-148th-kit-3-payload>
"""

import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

PINS = {
    # git blob sha1 of every file of the 148th kit 3 dir on main
    "k3_manifest_blob": "098184bbda098ecfc417c544c737197945cb667e",
    "k3_readme_blob": "56974d352cceba517a421190a7d40df0fa78426c",
    "k3_output_blob": "fd9c816658b4644d40886d47658a7b8b11989928",
    "k3_data_blob": "77eddf7886b47e4939d292d761a3ca5ce0227d54",
    "k3_driver_blob": "92b891549cd0855c164ee31e82f9137dfdb743ec",
    # sha256 constants
    "k3_data_sha256":
        "9af29c297ad9bd8e2b578bf332b8873f5690ead3a5076e08a6f7bf879ffe4fde",
    "published_output_sha256":
        "868beb2d79edf71270fee2c59cbe3e1ab366253f55ca0515843de80ad8795539",
    "my_data_sha256":
        "d1bf75624dab59e481b3a9206803a6d5d02f4de85dffd2038b4ccf8e3fb3bba4",
}

K3_BLOBS = {
    "MANIFEST-sha256": PINS["k3_manifest_blob"],
    "README.md": PINS["k3_readme_blob"],
    "output/structural-audit.txt": PINS["k3_output_blob"],
    "output/window-audit-data-148-kit3.json": PINS["k3_data_blob"],
    "scripts/closeout-window-structural-audit-3-"
    "one-hundred-forty-eighth-host.py": PINS["k3_driver_blob"],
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


def filediff(c):
    return {f["filename"]: (f["additions"], f["deletions"])
            for f in norm_commit(c)["files"]}


def main():
    if len(sys.argv) != 2:
        print("usage: verify-148th-kit3-second-host-"
              "one-hundred-forty-ninth-host.py <mirror148k3>")
        return 2
    k3 = Path(sys.argv[1]).resolve()
    print("n11 149th host: second-host verification of the 148th host kit 3")
    print("(structural closeout chain audit of the window "
          "(451ff71a, 23801146],")
    print("the first merge-aware audit in the series)")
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
    mine = json.loads(
        (KIT / "output/window-audit-data-149-kit3.json").read_text())
    check("0.3 own window data sha256 pin",
          sha256f(KIT / "output/window-audit-data-149-kit3.json")
          == PINS["my_data_sha256"])

    # [1] the 148th kit 3 payload mirror
    man = manifest_of(k3)
    check("1.1 148th kit 3 manifest has 3 entries", len(man) == 3,
          f"{len(man)} entries")
    bad = [p for p, h in man.items() if sha256f(k3 / p) != h]
    check("1.2 all payload sha256 match the manifest", not bad, str(bad))
    blob_bad = [p for p, b in K3_BLOBS.items() if blobsha(k3 / p) != b]
    check("1.3 all 5 git blob sha1 pins match main",
          not blob_bad, str(blob_bad))
    check("1.4 shipped window data sha256 pin",
          sha256f(k3 / "output/window-audit-data-148-kit3.json")
          == PINS["k3_data_sha256"])

    # [2] live unchanged re-execution of the 148th kit 3 verifier, twice
    import tempfile
    tmp = Path(tempfile.mkdtemp())
    drv = k3 / ("scripts/closeout-window-structural-audit-3-"
                "one-hundred-forty-eighth-host.py")
    r1 = subprocess.run([sys.executable, str(drv)], capture_output=True,
                        text=True, cwd=k3)
    r2 = subprocess.run([sys.executable, str(drv)], capture_output=True,
                        text=True, cwd=k3)
    check("2.1 unchanged 148th kit 3 verifier rc=0 (run 1)",
          r1.returncode == 0, f"rc={r1.returncode}")
    check("2.2 unchanged 148th kit 3 verifier rc=0 (run 2)",
          r2.returncode == 0, f"rc={r2.returncode}")
    check("2.3 determinism (run 1 == run 2)", r1.stdout == r2.stdout)
    check("2.4 live run byte-identical with the publishing host's "
          "published output",
          sha256s(r1.stdout) == PINS["published_output_sha256"],
          sha256s(r1.stdout))
    check("2.5 live run reports ALL GATES PASS",
          "summary: ALL GATES PASS" in r1.stdout)

    # [3] fresh live re-collection vs the 148th's shipped window data
    ship = json.loads(
        (k3 / "output/window-audit-data-148-kit3.json").read_text())
    check("3.1 window aggregates equal",
          ship["window"] == mine["window"], str(mine["window"]))
    check("3.2 commit records normalized equal (14 commits, "
          "68 path-instances, every field)",
          commits_equal(ship["commits"], mine["commits"]))
    check("3.3 walk_next equal 14/14",
          ship["walk_next"] == mine["walk_next"])
    check("3.4 merge walks equal 3/3",
          ship["merge_walks"] == mine["merge_walks"])
    check("3.5 ancestry equal (head 50 / bound 35 / prefix at offset 14)",
          ship["head_walk"] == mine["head_walk"]
          and ship["bound_walk"] == mine["bound_walk"]
          and mine["head_walk"][14:14 + 35] == mine["bound_walk"])
    ok_probes = (len(ship["probes"]) == len(mine["probes"]) and all(
        s["sha"] == m["sha"] and s["status"] == m["status"]
        and s["apiSha"] == m["apiSha"] and s["expect"] == m["expect"]
        and (s["path"].endswith(m["path"]) or m["path"].endswith(s["path"]))
        for s, m in zip(ship["probes"], mine["probes"])))
    check("3.6 content probes equal 8/8 (status + apiSha)", ok_probes)
    check("3.7 blob pins equal 11/11",
          {p: v["api_sha_at_head"] for p, v in ship["blob_pins"].items()}
          == {p: v["api_sha_at_head"]
              for p, v in mine["blob_pins"].items()})
    spine = mine["spine_head_first"]
    ok_spine = all(
        spine[i + 1] == mine["walk_next"].get(spine[i])
        or spine[i + 1] in mine["merge_walks"].get(spine[i], [])
        for i in range(len(spine) - 1))
    check("3.8 spine consistent with the fresh walks (10 links)",
          ok_spine and len(spine) == 10)
    check("3.9 bound link a6926edc -> 451ff71a",
          mine["walk_next"].get(spine[-1]) == mine["bound"])
    ok_arms = all(mine["walk_next"].get(a) == p
                  for a, p in mine["side_arms"].items())
    check("3.10 side-arm links consistent 4/4", ok_arms)

    # [4] merge first-parent characterization re-derived from fresh data
    m_by = {c["sha"]: c for c in mine["commits"]}
    ok1 = (filediff(m_by["32062f5293776e011c481437ab83811cd0cb2164"])
           == filediff(m_by["b8443670ac8f3b7eedbe7a313017fe661f4dc11e"]))
    check("4.1 merge 32062f52 diff == b8443670 net diff "
          "(first parent bf3e4eeb)", ok1)
    u = {}
    for s in ["2ccc042c662e7510237d29594cd1c082b6e2f9db",
              "49e8327e404df2f654fccf6fd175844ab67d22ff"]:
        for fn, (a, d) in filediff(m_by[s]).items():
            u[fn] = (u.get(fn, (0, 0))[0] + a, u.get(fn, (0, 0))[1] + d)
    ok2 = (filediff(m_by["2e0c6e0c0e51c7ea3e2b4bad642c281361704f44"]) == u)
    check("4.2 merge 2e0c6e0c diff == union(2ccc042c, 49e8327e) "
          "(first parent e35112e7)", ok2)
    ok3 = (filediff(m_by["437caaa6f690771972707a4708961b0edde0e3f6"])
           == filediff(m_by["95886868e1a6b19c70242dba947a791f21da6f10"]))
    check("4.3 merge 437caaa6 diff == 95886868 net diff "
          "(first parent 2e0c6e0c)", ok3)
    ok_first = all(
        mine["merges"][m]["first_parent"] in mine["merge_walks"][m][1:]
        for m in mine["merges"])
    check("4.4 all 3 first parents appear in the fresh merge walks",
          ok_first)

    # [5] re-derived arithmetic and dates
    ok_arith = all(
        norm_commit(c)["stats"]["additions"]
        == sum(f["additions"] for f in norm_commit(c)["files"])
        and norm_commit(c)["stats"]["deletions"]
        == sum(f["deletions"] for f in norm_commit(c)["files"])
        for c in mine["commits"])
    check("5.1 re-derived per-commit arithmetic (stats == per-file sums) "
          "14/14", ok_arith)
    check("5.2 author == committer on all 14",
          all(c["author_date"] == c["committer_date"]
              for c in mine["commits"]))
    spine_dates = [m_by[s]["committer_date"] for s in spine]
    check("5.3 spine committer dates strictly monotonic (head-first "
          "decreasing = oldest-first increasing 06:54:27Z -> 07:25:41Z)",
          all(spine_dates[i] > spine_dates[i + 1]
              for i in range(len(spine_dates) - 1)))

    # [6] negative controls
    t = copy.deepcopy(mine)
    t["commits"][0]["files"][0]["additions"] += 1
    check("6.N1 tampered addition detected by the commit comparison",
          not commits_equal(ship["commits"], t["commits"]))

    t = copy.deepcopy(mine)
    t["commits"][0]["files"] = t["commits"][0]["files"][:-1]
    check("6.N2 removed path-instance detected by shape + comparison",
          sum(len(c["files"]) for c in t["commits"]) != 68
          and not commits_equal(ship["commits"], t["commits"]))

    t = copy.deepcopy(mine)
    t["walk_next"][spine[0]] = "0" * 40
    check("6.N3 tampered spine link (non-merge head link) detected by "
          "the walk comparison",
          ship["walk_next"] != t["walk_next"]
          and not all(
              spine[i + 1] == t["walk_next"].get(spine[i])
              or spine[i + 1] in t["merge_walks"].get(spine[i], [])
              for i in range(len(spine) - 1)))

    t = copy.deepcopy(mine)
    t["blob_pins"][list(t["blob_pins"])[0]]["api_sha_at_head"] = "0" * 40
    check("6.N4 tampered blob pin detected by the blob pin comparison",
          {p: v["api_sha_at_head"] for p, v in ship["blob_pins"].items()}
          != {p: v["api_sha_at_head"]
              for p, v in t["blob_pins"].items()})

    t = copy.deepcopy(mine)
    t["window"]["adds_sum"] += 1
    check("6.N5 tampered window aggregate detected",
          ship["window"] != t["window"]
          and t["window"]["adds_sum"] != sum(
              f["additions"] for c in t["commits"] for f in c["files"]))

    # [7] summary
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
    sys.exit(main())
