#!/usr/bin/env python3
"""n11 186th host (nominal at build time): full-census second-host
verification of the 176th host closeout window structural audit 15 kit.

Relation to the 185th host (f2296596, parallel session, 12:15:54Z):
that kit re-verified a census sample (11/11 blob sha1 exact at the
pinned head). This kit re-fetches ALL 153 changed paths at their
pinned commit SHAs and re-hashes them with an independent
implementation, extending the 185th sample to 100% coverage.

Verified kit: research/experiments/n11-closeout-window-structural-audit-15-one-hundred-seventy-sixth-host/
(window (fe5ae07c, 19129fa5], 16 commits, 153 changed paths (150 added +
3 modified, the first closeout window with modified paths), full blob census).

Layers of this driver (all offline; the mirror is supplied as a directory
argument fetched fresh from live main by the running host):

  [0] own kit layout + own MANIFEST-sha256 intake (fail-closed)
  [1] mirror pins: sha256 (6 files) + git blob sha1 (6 files, recomputed
      locally with hashlib; the 176th session used a pure-JS SHA-1, so the
      implementations are independent)
  [2] unmodified mirror-driver runs: 3 runs rc=0, byte-identical, and
      byte-identical with the published capture (sha256 pin)
  [3] mirror-driver tamper controls T1..T5 fire exactly the published
      expected gate sets, all rc=1
  [4] independent re-implementation of the audit-15 gate logic against the
      mirrored dataset (own code path, not the 176th driver's), including
      the audit-15-specific modified-path handling (3 modified paths are
      blob-verified but excluded from the line gate, disclosed)
  [5] agreement of the mirrored dataset with this kit's re-derivation data
      (output/audit15-sh-rederivation-data.json): commit-level 16/16,
      census-level 153/153 (each census entry re-fetched live at its
      pinned commit sha and re-hashed with hashlib), digest self-check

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
REDER = KIT / "output" / "audit15-sh-rederivation-data.json"
OWN_MANIFEST = KIT / "MANIFEST-sha256"

MIRROR_FILES = {
    "README.md": "README.md",
    "MANIFEST-sha256": "MANIFEST-sha256",
    "session-log.md": "session-log.md",
    "scripts/closeout-window-structural-audit-15-one-hundred-seventy-sixth-host.py": "driver.py",
    "output/structural-audit.txt": "capture.txt",
    "output/window-audit-data-176.json": "dataset.json",
}

# pins re-derived on this host from live main (2026-12-07); sha256 of the
# exact bytes served by the connector at the published kit
MIRROR_SHA256 = {
    "README.md": "473c47232f4868b5c2e43509846717b0e84acc5bb1dd4b1cf4a9543cb8ecaa72",
    "MANIFEST-sha256": "5856603238ba1a1f3c33dffae62fa3bddbe4c350654d7abe218aa6ffe43d87cd",
    "session-log.md": "487d73cdf803dae8b3fa135c6a599dd4e766c4e198050f454d4421e6ee400fff",
    "driver.py": "d069714501f58b59140aeaae673c6d28b7732fb189b7ee4a7588ab47bc2b7c04",
    "capture.txt": "e7862e107647c0362c2612a6fbbebf971e5292ae08add8b4149a946793922d4f",
    "dataset.json": "7598d8d7b957535389914be2614ae7ad85481a674c9600fd713425685dfe4ae2",
}
# git blob sha1 pins (GitHub directory-listing shas at the published kit)
MIRROR_BLOB = {
    "README.md": "726afa672e6e4a286aebc81cdf8e5ec5804f3890",
    "MANIFEST-sha256": "421df01cef6825ce97d7c227a84209489272fe7a",
    "session-log.md": "bc31f3c8c60df1d07b944c39b041e828b8284fad",
    "driver.py": "e1b7ce3025bb37bdeaef33d9c2453938979ee4e6",
    "capture.txt": "2af2ceecd66080ffb45f3bf50d0f8c7fa23aefc7",
    "dataset.json": "6c91c37949b45e26bf3beaa6f49d4657c0569eaa",
}

PUBLISHED_CAPTURE_SHA256 = "e7862e107647c0362c2612a6fbbebf971e5292ae08add8b4149a946793922d4f"
PUBLISHED_CAPTURE_MD5 = "4c0213ceb6fcedfaf7d4aa5e4cc5fa8d"
CAPTURE_GATE_LINES = 29
CAPTURE_TOTAL_LINES = 36

# measured on this host before pinning (mirror-driver in-memory controls);
# T4 fires 9.2 (not 9.1) because the dropped census entry is one of the 3
# modified paths: the modified count drops to 2 while the added line gate
# stays 150/150 -- exactly the set published in the 176th README
EXPECTED_TAMPER = {
    "T1": {"3.1", "8.1", "11.4", "11.6"},
    "T2": {"2.1", "2.3", "11.3"},
    "T3": {"4.1"},
    "T4": {"7.1", "8.1", "9.2", "10.1", "11.6"},
    "T5": {"10.1"},
}

# re-derivation digests (canonical JSON, sort_keys, compact separators)
REDER_COMMITS_DIGEST = "59cae0076258d12f065cacd84bbeef715fb7743346888921f343b36ada9ec9ea"
REDER_CENSUS_DIGEST = "c4ce5a60da003106318e5155b6e0d807417a7f2f06862c8068cf56c1ac4b5a26"
REDER_TOTALS = {
    "commits": 16, "paths": 153, "additions": 4057, "deletions": 10,
    "census_bytes": 269204, "added": 150, "modified": 3,
}

WINDOW_START_EXCLUSIVE = "fe5ae07c49e788827b1b5d8d17f3a1d2bc71c730"
WINDOW_END = "19129fa5053f3bf73befabc32fe0d6b740aa9d0c"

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
        drv = tdp / "scripts/closeout-window-structural-audit-15-one-hundred-seventy-sixth-host.py"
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

    # ---- [4] independent re-implementation of the audit-15 gate logic
    data = json.loads(mbytes["dataset.json"])
    commits = data["commits"]
    census = data["census"]
    totals = data["totals"]
    check("4.1 window shape (16 commits, pins, unique shas)",
          len(commits) == 16
          and data["window"]["start_exclusive"] == WINDOW_START_EXCLUSIVE
          and data["window"]["end"] == WINDOW_END
          and len({c["sha"] for c in commits}) == len(commits)
          and all(c["sha"] != WINDOW_START_EXCLUSIVE for c in commits))
    adds_ok = sum(1 for c in commits
                  if sum(f["additions"] for f in c["files"]) == c["stats"]["additions"])
    dels_ok = sum(1 for c in commits
                  if sum(f["deletions"] for f in c["files"]) == c["stats"]["deletions"])
    check("4.2 addsSum/delsSum == stats per commit (own re-implementation)",
          adds_ok == 16 and dels_ok == 16, f"{adds_ok}/16 {dels_ok}/16")
    w_adds = sum(c["stats"]["additions"] for c in commits)
    w_dels = sum(c["stats"]["deletions"] for c in commits)
    check("4.3 window totals (4057 additions, 10 deletions)",
          w_adds == 4057 and w_dels == 10, f"{w_adds}/{w_dels}")
    dates = [c["date"] for c in commits]
    check("4.4 timestamps strictly increasing (0 reversals, 0 ties)",
          all(dates[i] > dates[i - 1] for i in range(1, len(dates))))
    changed = sum(len(c["files"]) for c in commits)
    added = sum(1 for c in commits for f in c["files"] if f["status"] == "added")
    modified = sum(1 for c in commits for f in c["files"] if f["status"] == "modified")
    check("4.5 status counts and census coverage (153 paths: 150 added, 3 modified, 0 removed)",
          changed == 153 and len(census) == 153 and added == 150 and modified == 3)
    sha_ok = sum(1 for r in census
                 if r.get("shaMatch") is True and r.get("localBlob") == r.get("bannerBlob"))
    check("4.6 census self-consistency (shaMatch true, localBlob == bannerBlob, 153/153)",
          sha_ok == 153)
    byte_sum = sum(r["bytes"] for r in census)
    check("4.7 census byte total == 269204 == totals.census_bytes",
          byte_sum == 269204 == totals["census_bytes"], f"{byte_sum}")
    add_by_file = {(c["sha"], f["filename"]): f["additions"]
                   for c in commits for f in c["files"]}
    lines_ok = sum(1 for r in census if r["status"] == "added"
                   and r.get("lineCount") == add_by_file.get((r["sha"], r["filename"])))
    added_census = sum(1 for r in census if r["status"] == "added")
    check("4.8 added-file census lineCount == per-file additions (150/150)",
          lines_ok == 150 and added_census == 150, f"{lines_ok}/{added_census}")
    raw_null = sum(1 for r in census
                   if r.get("localBlob") is None or r.get("shaMatch") is not True)
    check("4.9 raw-null additions == 0 (own re-implementation)", raw_null == 0, f"{raw_null}")
    merges = sum(1 for c in commits if c["message_first_line"].startswith("Merge"))
    check("4.10 merge-message commits == 0 (linear window)", merges == 0, f"{merges}")

    def exp_ns(path):
        parts = path.split("/")
        if len(parts) >= 3 and parts[0] == "research" and parts[1] == "experiments":
            return parts[2]
        return None

    multi = sum(1 for c in commits
                if len({ns for ns in (exp_ns(f["filename"]) for f in c["files"]) if ns}) > 1)
    check("4.11 multi-experiment-namespace commits == 0", multi == 0, f"{multi}")
    mod_census = [r for r in census if r["status"] == "modified"]
    mod_blob_ok = sum(1 for r in mod_census
                      if r.get("shaMatch") is True and r.get("localBlob") == r.get("bannerBlob"))
    check("4.12 modified census entries: 3, all blob-verified, excluded from the line gate (disclosed)",
          len(mod_census) == 3 and mod_blob_ok == 3, f"{mod_blob_ok}/{len(mod_census)}")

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
    check("5.2 commit-level agreement dataset vs live re-derivation (16/16)",
          commit_ok == 16, f"{commit_ok}/16")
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
    check("5.3 census agreement dataset vs live re-derivation (153/153: blob, bytes, lines, status)",
          census_ok == 153, f"{census_ok}/153")
    dg = reder["digests"]
    check("5.4 re-derivation data digest self-check (canonical sha256 pins)",
          hashlib.sha256(canon(reder["commits"]).encode()).hexdigest() == REDER_COMMITS_DIGEST
          and hashlib.sha256(canon(reder["census_refs"]).encode()).hexdigest() == REDER_CENSUS_DIGEST
          and dg["commits_canon_sha256"] == REDER_COMMITS_DIGEST
          and dg["census_refs_canon_sha256"] == REDER_CENSUS_DIGEST)
    check("5.5 re-derivation totals (16 commits, 153 paths, 4057/10, 269204 bytes, 150 added, 3 modified)",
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
