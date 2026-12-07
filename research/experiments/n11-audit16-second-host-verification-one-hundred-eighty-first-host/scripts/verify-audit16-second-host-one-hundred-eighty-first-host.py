#!/usr/bin/env python3
"""n11 181st host (nominal at build time): second-host verification of the
179th host closeout window structural audit 16 kit.

Verified kit: research/experiments/n11-closeout-window-structural-audit-16-one-hundred-seventy-ninth-host/
(window (19129fa5, fb394c58], 7 commits, 64 changed paths, full blob census).

Layers of this driver (all offline; the mirror is supplied as a directory
argument fetched fresh from live main by the running host):

  [0] own kit layout + own MANIFEST-sha256 intake (fail-closed)
  [1] mirror pins: sha256 (6 files) + git blob sha1 (6 files, recomputed
      locally with hashlib; the 179th session used a pure-JS SHA-1, so the
      implementations are independent)
  [2] unmodified mirror-driver runs: 3 runs rc=0, byte-identical, and
      byte-identical with the published capture (sha256 pin)
  [3] mirror-driver tamper controls T1..T5 fire exactly the published
      expected gate sets, all rc=1
  [4] independent re-implementation of the audit-16 gate logic against the
      mirrored dataset (own code path, not the 179th driver's)
  [5] agreement of the mirrored dataset with this kit's re-derivation data
      (output/audit16-sh-rederivation-data.json): commit-level 7/7,
      census-level 64/64, digest self-check

This driver performs no network access and no game-theoretic measurement.
Audit-only: verdicts are NOT consumed; the standard 11x11 empty board
remains UNKNOWN.

Self tamper controls: run with --tamper=T1..T5 to apply one in-memory
modification before gating; each control must fail-closed with the
expected gate set and rc=1.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
REDER = KIT / "output" / "audit16-sh-rederivation-data.json"
OWN_MANIFEST = KIT / "MANIFEST-sha256"

MIRROR_FILES = {
    "README.md": "README.md",
    "MANIFEST-sha256": "MANIFEST-sha256",
    "session-log.md": "session-log.md",
    "scripts/closeout-window-structural-audit-16-one-hundred-seventy-ninth-host.py": "driver.py",
    "output/structural-audit.txt": "capture.txt",
    "output/window-audit-data-179.json": "dataset.json",
}

# pins re-derived on this host from live main (2026-12-07); sha256 of the
# exact bytes served by the connector at HEAD 29ee2c12-era main
MIRROR_SHA256 = {
    "README.md": "c9a05057c24cc45f4919ba8f03fc83414eed179e640e2127457a04dd382b2401",
    "MANIFEST-sha256": "53c59d3faf788518e6c36f9f0254eee7ef6441c97d152a0cc765f2e5aa14934e",
    "session-log.md": "f4743998fc7f4fe76bf679e4c1bf7c0cb5096f33146e14a090054d4919650bcf",
    "driver.py": "49cc1c86372c6f192a8bdd71f6853f50db68ca79daeaebae98798c0698df8ff4",
    "capture.txt": "8cd4873a4e91d443378226bd8c54c7daed4eec54563d227cb661c276ad707a0e",
    "dataset.json": "e6dccd6a9893ae4f5eaed0f2664858d9d1cd03be746aa61464b681e866114b49",
}
# git blob sha1 pins (GitHub directory-listing shas at the published kit)
MIRROR_BLOB = {
    "README.md": "cc4a4a6f4503e1e9ae65d69b7b648fb9dcad990c",
    "MANIFEST-sha256": "699a91663df40510f32a6c14f37bce9240fefa96",
    "session-log.md": "33b55c6fdf947ab15c300b4df7cbce4fbdf99d44",
    "driver.py": "4f2e93e606194c15572c3a8383122e813f7be2ea",
    "capture.txt": "23be0f5d5b288b62f6a20d60a445073359a39fea",
    "dataset.json": "9307c109e38e25dbdcc32705d02cd9ca2cd75fb2",
}

PUBLISHED_CAPTURE_SHA256 = "8cd4873a4e91d443378226bd8c54c7daed4eec54563d227cb661c276ad707a0e"
PUBLISHED_CAPTURE_MD5 = "660c5d9f846dad57f5b868a23ec08b3f"
CAPTURE_GATE_LINES = 29
CAPTURE_TOTAL_LINES = 36

# measured on this host before pinning (mirror-driver in-memory controls)
EXPECTED_TAMPER = {
    "T1": {"3.1", "8.1", "11.4", "11.6"},
    "T2": {"2.1", "2.3", "11.3"},
    "T3": {"4.1"},
    "T4": {"7.1", "8.1", "9.1", "10.1", "11.6"},
    "T5": {"10.1"},
}

# re-derivation digests (canonical JSON, sort_keys, compact separators)
REDER_COMMITS_DIGEST = "a3ec0663fb76c94d318a98a0ad94f91d1e7456664b47a0c35ba7d2b6a77da82d"
REDER_CENSUS_DIGEST = "24fcf3860916e9a0c9a78715f0dfb3776b415c2333051923c015693ee01d59f6"
REDER_TOTALS = {
    "commits": 7, "paths": 64, "additions": 4800, "deletions": 7,
    "census_bytes": 239945, "added": 60, "modified": 4,
}

WINDOW_START_EXCLUSIVE = "19129fa5053f3bf73befabc32fe0d6b740aa9d0c"
WINDOW_END = "fb394c5848e1a59ca23df28ac568d3691faf9efe"

failures = []


def check(label, ok, detail=""):
    line = f"[{label}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else "")
    print(line)
    if not ok:
        failures.append(label)
    return ok


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def git_blob_sha1(b):
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(b))
    h.update(b)
    return h.hexdigest()


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def main():
    tamper = None
    mirror_dir = None
    for a in sys.argv[1:]:
        if a.startswith("--tamper"):
            tamper = a.split("=", 1)[1] if "=" in a else a
        elif not a.startswith("-"):
            mirror_dir = a
        else:
            print(f"[0.0 arguments] FAIL  unknown argument {a}")
            return 1

    # ---- [0] own kit layout + manifest intake
    check("0.1 own kit layout (driver at scripts/, rederivation data at output/)",
          REDER.is_file() and (KIT / "scripts").is_dir() and OWN_MANIFEST.is_file())
    manifest_ok = True
    manifest_detail = []
    if OWN_MANIFEST.is_file():
        for line in OWN_MANIFEST.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            expected_sha, _, rel = line.partition("  ")
            target = KIT / rel
            if not target.is_file():
                manifest_ok = False
                manifest_detail.append(f"missing {rel}")
                continue
            actual = sha256_bytes(target.read_bytes())
            if actual != expected_sha:
                manifest_ok = False
                manifest_detail.append(f"sha mismatch {rel}")
    else:
        manifest_ok = False
        manifest_detail.append("no manifest")
    check("0.2 own MANIFEST-sha256 intake (all listed files exact)", manifest_ok,
          " ".join(manifest_detail) if manifest_detail else "all entries exact")

    # ---- [0.3] mirror argument + file presence (fail-closed)
    mirror_ok = mirror_dir is not None
    mirror = Path(mirror_dir) if mirror_dir else None
    present = {}
    if mirror_ok:
        for rel, key in MIRROR_FILES.items():
            p = mirror / rel
            present[key] = p.is_file()
        if tamper == "T5":
            present.pop("session-log.md", None)
        mirror_ok = all(present.values()) and len(present) == len(MIRROR_FILES)
    check("0.3 mirror dir argument with all 6 kit files present", mirror_ok,
          "" if mirror_ok else f"missing {[k for k, v in present.items() if not v]}")
    if not mirror_ok:
        print("summary: fail-closed before gating (mirror incomplete)")
        return 1

    # read mirror bytes
    mbytes = {}
    for rel, key in MIRROR_FILES.items():
        mbytes[key] = (mirror / rel).read_bytes()

    # self tamper controls (in-memory, this driver's own negative controls)
    if tamper == "T1":
        mbytes["README.md"] = mbytes["README.md"] + b"x"
    elif tamper == "T2":
        mbytes["capture.txt"] = mbytes["capture.txt"] + b"x"
    elif tamper == "T3":
        mbytes["dataset.json"] = mbytes["dataset.json"] + b"\n"
    elif tamper is not None and tamper != "T4" and tamper != "T5":
        print(f"[0.4 tamper argument recognized] FAIL  unknown tamper {tamper}")
        return 1

    # ---- [1] mirror pins
    for key in ["README.md", "MANIFEST-sha256", "session-log.md", "driver.py", "capture.txt", "dataset.json"]:
        if key in mbytes:
            check(f"1.{['README.md','MANIFEST-sha256','session-log.md','driver.py','capture.txt','dataset.json'].index(key)+1} mirror {key} sha256 pin",
                  sha256_bytes(mbytes[key]) == MIRROR_SHA256[key])
        else:
            check(f"1.{['README.md','MANIFEST-sha256','session-log.md','driver.py','capture.txt','dataset.json'].index(key)+1} mirror {key} sha256 pin",
                  False, "file absent (T5)")
    blob_ok = sum(1 for k, b in mbytes.items() if git_blob_sha1(b) == MIRROR_BLOB[k])
    check("1.7 mirror git blob sha1 pins (6 files, locally recomputed)",
          blob_ok == len(MIRROR_BLOB), f"{blob_ok}/6")

    # ---- [2] unmodified mirror-driver runs (in a scratch copy so the
    #         tampered in-memory bytes do not require touching the mirror)
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tdp = Path(td)
        (tdp / "scripts").mkdir()
        (tdp / "output").mkdir()
        for rel, key in MIRROR_FILES.items():
            if key in mbytes:
                (tdp / rel).write_bytes(mbytes[key])
        drv = tdp / "scripts/closeout-window-structural-audit-16-one-hundred-seventy-ninth-host.py"
        runs = []
        rcs = []
        for _ in range(3):
            r = subprocess.run([sys.executable, str(drv)], capture_output=True)
            runs.append(r.stdout)
            rcs.append(r.returncode)
        check("2.1 mirror driver unmodified runs rc=0 (3/3)", all(rc == 0 for rc in rcs),
              f"rcs={rcs}")
        check("2.2 mirror driver 3 runs byte-identical",
              runs[0] == runs[1] == runs[2])
        check("2.3 mirror driver output == published capture (byte-identical)",
              runs[0] == mbytes["capture.txt"]
              and sha256_bytes(runs[0]) == PUBLISHED_CAPTURE_SHA256)
        md5 = hashlib.md5(runs[0]).hexdigest()
        gate_lines = [l for l in runs[0].decode().splitlines() if l.startswith("[")]
        pass_lines = [l for l in gate_lines if "] PASS" in l]
        info_121 = [l for l in gate_lines if l.startswith("[12.1")]
        check("2.4 published capture shape (29 gate lines: 28 PASS + 12.1 informational, md5 pin, 36 lines)",
              len(gate_lines) == CAPTURE_GATE_LINES
              and len(pass_lines) == 28
              and len(info_121) == 1
              and MIRROR_SHA256["dataset.json"][0:16] in info_121[0]
              and md5 == PUBLISHED_CAPTURE_MD5
              and len(runs[0].decode().splitlines()) == CAPTURE_TOTAL_LINES,
              f"md5={md5} gates={len(gate_lines)} pass={len(pass_lines)}")
        check("2.5 capture epistemic tail present",
              b"summary: ALL GATES PASS" in runs[0]
              and b"11x11 empty board" in runs[0]
              and b"UNKNOWN" in runs[0])

        # ---- [3] mirror-driver tamper controls
        for i, t in enumerate(["T1", "T2", "T3", "T4", "T5"], start=1):
            r = subprocess.run([sys.executable, str(drv), f"--tamper={t}"],
                               capture_output=True)
            out = (r.stdout + r.stderr).decode()
            fired = set(re.findall(r"\[([\d.]+)[^\]]*\] FAIL", out))
            check(f"3.{i} mirror driver --tamper={t} fires exactly the published gate set, rc=1",
                  r.returncode == 1 and fired == EXPECTED_TAMPER[t],
                  f"fired={sorted(fired)}")

    # ---- [4] independent re-implementation of the audit-16 gate logic
    data = json.loads(mbytes["dataset.json"])
    commits = data["commits"]
    census = data["census"]
    totals = data["totals"]
    check("4.1 window shape (7 commits, pins, unique shas)",
          len(commits) == 7
          and data["window"]["start_exclusive"] == WINDOW_START_EXCLUSIVE
          and data["window"]["end"] == WINDOW_END
          and len({c["sha"] for c in commits}) == len(commits)
          and all(c["sha"] != WINDOW_START_EXCLUSIVE for c in commits))
    adds_ok = sum(1 for c in commits
                  if sum(f["additions"] for f in c["files"]) == c["stats"]["additions"])
    dels_ok = sum(1 for c in commits
                  if sum(f["deletions"] for f in c["files"]) == c["stats"]["deletions"])
    check("4.2 addsSum/delsSum == stats per commit (own re-implementation)",
          adds_ok == 7 and dels_ok == 7, f"{adds_ok}/7 {dels_ok}/7")
    w_adds = sum(c["stats"]["additions"] for c in commits)
    w_dels = sum(c["stats"]["deletions"] for c in commits)
    check("4.3 window totals (4800 additions, 7 deletions)",
          w_adds == 4800 and w_dels == 7, f"{w_adds}/{w_dels}")
    dates = [c["date"] for c in commits]
    check("4.4 timestamps strictly increasing (0 reversals, 0 ties)",
          all(dates[i] > dates[i - 1] for i in range(1, len(dates))))
    changed = sum(len(c["files"]) for c in commits)
    added = sum(1 for c in commits for f in c["files"] if f["status"] == "added")
    modified = sum(1 for c in commits for f in c["files"] if f["status"] == "modified")
    check("4.5 status counts and census coverage (64 paths: 60 added, 4 modified, 0 removed)",
          changed == 64 and len(census) == 64 and added == 60 and modified == 4)
    sha_ok = sum(1 for r in census
                 if r.get("shaMatch") is True and r.get("localBlob") == r.get("bannerBlob"))
    check("4.6 census self-consistency (shaMatch true, localBlob == bannerBlob, 64/64)",
          sha_ok == 64)
    byte_sum = sum(r["bytes"] for r in census)
    check("4.7 census byte total == 239945 == totals.census_bytes",
          byte_sum == 239945 == totals["census_bytes"], f"{byte_sum}")
    add_by_file = {(c["sha"], f["filename"]): f["additions"]
                   for c in commits for f in c["files"]}
    lines_ok = sum(1 for r in census if r["status"] == "added"
                   and r.get("lineCount") == add_by_file.get((r["sha"], r["filename"])))
    added_census = sum(1 for r in census if r["status"] == "added")
    check("4.8 added-file census lineCount == per-file additions (60/60)",
          lines_ok == 60 and added_census == 60, f"{lines_ok}/{added_census}")

    # ---- [5] agreement with this kit's live re-derivation data
    reder = json.loads(REDER.read_text(encoding="utf-8"))
    if tamper == "T4":
        reder["census_refs"][0]["bytes"] += 1
    check("5.1 window agreement (live list_commits order reversed == dataset order)",
          [c["sha"] for c in commits] == list(reversed(reder["window"]["live_list_commits_order"]))
          and reder["window"]["start_exclusive"] == WINDOW_START_EXCLUSIVE
          and reder["window"]["end"] == WINDOW_END)
    commit_ok = 0
    for lc in reder["commits"]:
        dc = next((c for c in commits if c["sha"] == lc["sha"]), None)
        if dc is None:
            continue
        lf = {(f["filename"], f["status"], f["additions"], f["deletions"]) for f in lc["files"]}
        df = {(f["filename"], f["status"], f["additions"], f["deletions"]) for f in dc["files"]}
        if (dc["date"] == lc["date"]
                and dc["message_first_line"] == lc["message_first_line"]
                and dc["stats"] == lc["stats"] and lf == df):
            commit_ok += 1
    check("5.2 commit-level agreement dataset vs live re-derivation (7/7)",
          commit_ok == 7, f"{commit_ok}/7")
    census_ok = 0
    for rr in reder["census_refs"]:
        cr = next((r for r in census if r["sha"] == rr["sha"] and r["filename"] == rr["filename"]), None)
        if (cr is not None
                and cr["bannerBlob"] == rr["bannerBlob"]
                and cr["localBlob"] == rr["myBlob"]
                and cr["bytes"] == rr["bytes"]
                and cr["lineCount"] == rr["lineCount"]
                and cr["status"] == rr["liveStatus"]):
            census_ok += 1
    check("5.3 census agreement dataset vs live re-derivation (64/64: blob, bytes, lines, status)",
          census_ok == 64, f"{census_ok}/64")
    dg = reder["digests"]
    check("5.4 re-derivation data digest self-check (canonical sha256 pins)",
          hashlib.sha256(canon(reder["commits"]).encode()).hexdigest() == REDER_COMMITS_DIGEST
          and hashlib.sha256(canon(reder["census_refs"]).encode()).hexdigest() == REDER_CENSUS_DIGEST
          and dg["commits_canon_sha256"] == REDER_COMMITS_DIGEST
          and dg["census_refs_canon_sha256"] == REDER_CENSUS_DIGEST)
    check("5.5 re-derivation totals (7 commits, 64 paths, 4800/7, 239945 bytes, 60 added, 4 modified)",
          dg["totals"] == REDER_TOTALS)

    # summary
    if failures:
        print(f"summary: {len(failures)} GATE FAILURES: {sorted(failures)}")
        return 1
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and")
    print("all closure classes remain UNKNOWN at every point of this")
    print("kit. Second-host verification only: no verdict consumed, no")
    print("measurement made; nodes/wall_s figures in the verified kit's")
    print("audited commits are df-pn bookkeeping owned by their lanes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
