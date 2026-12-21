#!/usr/bin/env python3
"""n11 209th host: closeout window structural audit 18 (two-hundred-ninth
host). Full-commit window (2a6e821a, 71dae0bd] = 59 commits, 11:51:05Z to
17:01:50Z on 2026-12-07, 672 changed paths (622 added + 44 modified +
6 removed), full blob census 672/672 git blob sha1 exact.

The window is the first to contain (a) removed paths -- the renumber
cleanup deleted the superseded 206th-named copy of the 163rd kit (6
paths, each fetched at its in-window adding commit 312de169 and
disclosed per-path) -- and (b) a multi-experiment-namespace commit
(53cd9342, spanning planar-k2d-a7-gap-20261207 and
planar-k2d-am-plus-conjecture-20261207). Both are disclosed gates, not
defects: prior window audits (audit-14..17) had 0 of each.

Census method: every record was fetched with the immutable commit sha
pinned (get_file_contents `sha` parameter -- the parameter the
audit-16 collection defect showed must be used, never a `branch`
argument). The banner SHA reported by the connector is the git blob
sha1; the local SHA is an independent pure-JS SHA-1 + UTF-8 byte
counter recomputation, validated 8/8 against python hashlib test
vectors (Japanese, CRLF, emoji) before the census ran. shaMatch means
banner == local recomputation.

All gates are recomputed offline from the shipped dataset (commits +
census + totals); the totals block is cross-checked, never trusted.
Tamper controls: --tamper=T1..T5 applies one in-memory modification
before gating; each must fire its expected gates and exit rc=1.

Audit-only: verdicts are NOT consumed; the standard 11x11 empty
board, 19 central-reply roots, two-stone root {60,27}, third move
{100,108}, S2 and all closure classes remain UNKNOWN at every point
of this kit. No measurement is performed; nodes/wall_s figures in
the audited commits are df-pn bookkeeping owned by their lanes.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
DATA = KIT / "output" / "window-audit-data-209.json"

EXPECTED = {
    "commits": 59,
    "paths": 672,
    "added": 622,
    "modified": 44,
    "removed": 6,
    "additions": 59899,
    "deletions": 732,
    "census_sha_exact": 672,
    "census_lines_exact": 622,
    "raw_null_additions": 0,
    "merge_message_commits": 0,
    "multi_experiment_ns_commits": 1,
    "log_less_commits": 22,
    "window_start_exclusive": "2a6e821a4151d27848baa3327fcfc044ada0765b",
    "window_end": "71dae0bd5f28cd3e95e048dd08f1089675f24dcf",
    "multi_ns_sha": "53cd934288fe4d3e5a32011f3714f58f5c2cbbfc",
}

failures = []


def check(label, ok, detail=""):
    line = f"[{label}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else "")
    print(line)
    if not ok:
        failures.append(label)


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))

    tamper = None
    for a in sys.argv[1:]:
        if a.startswith("--tamper"):
            tamper = a.split("=", 1)[1] if "=" in a else a
    if tamper == "T1":
        data["census"][0]["localBlob"] = "0" * 40
        data["census"][0]["shaMatch"] = False
    elif tamper == "T2":
        data["commits"][0]["stats"]["additions"] += 1
    elif tamper == "T3":
        d0 = data["commits"][0]["date"]
        d1 = data["commits"][1]["date"]
        data["commits"][0]["date"] = d1
        data["commits"][1]["date"] = d0
    elif tamper == "T4":
        data["census"] = data["census"][:-1]
    elif tamper == "T5":
        data["totals"]["census_bytes"] += 1
    elif tamper is not None:
        print(f"[0.7 tamper argument recognized] FAIL  unknown tamper {tamper}")
        return 1

    commits = data["commits"]
    census = data["census"]
    totals = data["totals"]

    # ---- gate 1: window shape ----
    check("1.1 window has 59 commits", len(commits) == EXPECTED["commits"],
          str(len(commits)))
    check("1.2 window start pin",
          data.get("window_start_exclusive") == EXPECTED["window_start_exclusive"])
    check("1.3 window end pin",
          data.get("window_end") == EXPECTED["window_end"]
          and commits[-1]["sha"] == EXPECTED["window_end"])
    check("1.4 boundary commit not inside window",
          all(c["sha"] != EXPECTED["window_start_exclusive"] for c in commits))
    check("1.5 unique commit shas",
          len(set(c["sha"] for c in commits)) == len(commits))

    # ---- gate 2: per-commit stat sums ----
    per_ok = 0
    for c in commits:
        fa = sum(f["additions"] for f in c["files"])
        fd = sum(f["deletions"] for f in c["files"])
        if c["stats"]["additions"] == fa and c["stats"]["deletions"] == fd:
            per_ok += 1
    check("2.1 addsSum == stats.additions per commit",
          per_ok == len(commits), f"{per_ok}/{len(commits)}")
    check("2.2 delsSum == stats.deletions per commit",
          per_ok == len(commits), f"{per_ok}/{len(commits)}")
    adds = sum(c["stats"]["additions"] for c in commits)
    dels = sum(c["stats"]["deletions"] for c in commits)
    check("2.3 window additions total", adds == EXPECTED["additions"], str(adds))
    check("2.4 window deletions total", dels == EXPECTED["deletions"], str(dels))

    # ---- gate 3: raw-null normalization ----
    raw_null = sum(1 for c in commits if "additions" not in c["stats"]
                   or c["stats"]["additions"] is None)
    check("3.1 raw-null additions == 0", raw_null == EXPECTED["raw_null_additions"],
          str(raw_null))

    # ---- gate 4: timestamp monotonicity ----
    dates = [c["date"] for c in commits]
    rev = sum(1 for i in range(1, len(dates)) if dates[i] < dates[i-1])
    ties = sum(1 for i in range(1, len(dates)) if dates[i] == dates[i-1])
    check("4.1 timestamp reversals == 0", rev == 0, str(rev))
    check("4.2 timestamp ties == 0", ties == 0, str(ties))

    # ---- gate 5: linearity ----
    merges = sum(1 for c in commits if c["message"].startswith("Merge"))
    check("5.1 merge-message commits == 0 (linear window)",
          merges == EXPECTED["merge_message_commits"], str(merges))

    # ---- gate 6: multi-experiment namespace (disclosed) ----
    multi_ns = []
    for c in commits:
        dirs = set()
        for f in c["files"]:
            m = re.match(r"research/experiments/([^/]+)/", f["filename"])
            if m:
                dirs.add(m.group(1))
        if len(dirs) > 1:
            multi_ns.append(c["sha"])
    check("6.1 multi-experiment-NS commits == 1 (disclosed: 53cd9342)",
          len(multi_ns) == EXPECTED["multi_experiment_ns_commits"]
          and multi_ns == [EXPECTED["multi_ns_sha"]],
          ",".join(s[:12] for s in multi_ns))

    # ---- gate 7: census coverage ----
    # Removed paths are fetched at their in-window ADDING commit (the
    # removing commit holds no blob), so a removed-path census record
    # matches its commit-file entry via the note's removed-at prefix.
    commit_files = {}
    for c in commits:
        for f in c["files"]:
            commit_files[(c["sha"], f["filename"])] = f
    census_keys = set((r["commit"], r["filename"]) for r in census)
    census_removed_at = {}
    for r in census:
        if r["status"] == "removed":
            m = re.match(r"removed-at-([0-9a-f]+)-", r["note"])
            if m:
                census_removed_at[(m.group(1), r["filename"])] = r
    missing = []
    for (sha, fn), f in commit_files.items():
        if (sha, fn) in census_keys:
            continue
        if f["status"] == "removed" and (sha[:8], fn) in census_removed_at:
            continue
        missing.append((sha[:12], fn))
    check("7.1 census covers all changed paths",
          len(missing) == 0 and len(census) == len(commit_files),
          f"{len(commit_files) - len(missing)}/{len(commit_files)}"
          + (f"  missing={missing[:3]}" if missing else ""))
    added = [r for r in census if r["status"] == "added"]
    modified = [r for r in census if r["status"] == "modified"]
    removed = [r for r in census if r["status"] == "removed"]
    check("7.2 added paths == 622", len(added) == EXPECTED["added"], str(len(added)))
    check("7.3 modified paths == 44", len(modified) == EXPECTED["modified"],
          str(len(modified)))
    check("7.4 removed paths == 6 (disclosed: renumber-cleanup kit deletion)",
          len(removed) == EXPECTED["removed"], str(len(removed)))
    rm_ok = all("fetched-at-adding-commit" in r["note"] for r in removed)
    check("7.5 removed paths fetched at in-window adding commit (disclosed)",
          rm_ok and all(r["commit"] == "312de16918f1" + r["commit"][12:] for r in removed))

    # ---- gate 8: blob sha exactness ----
    sha_exact = sum(1 for r in census if r["shaMatch"] is True
                     and r["bannerBlob"] == r["localBlob"])
    check("8.1 census git blob sha1 exact (local == banner)",
          sha_exact == len(census), f"{sha_exact}/{len(census)}")

    # ---- gate 9: line counts ----
    lines_exact = sum(1 for r in added if r["lineCount"] == r["additions"])
    check("9.1 census line counts == per-file additions (added files)",
          lines_exact == len(added), f"{lines_exact}/{len(added)}")
    check("9.2 modified files excluded from line gate (disclosed)",
          len(modified) == EXPECTED["modified"], str(len(modified)))
    check("9.3 removed files excluded from line gate (disclosed)",
          len(removed) == EXPECTED["removed"], str(len(removed)))

    # ---- gate 10: byte total ----
    bytes_total = sum(r["bytes"] for r in census)
    check("10.1 census byte total", bytes_total == totals["census_bytes"],
          str(bytes_total))

    # ---- gate 11: totals cross-check ----
    check("11.1 totals.commits", totals["commits"] == len(commits))
    check("11.2 totals.paths", totals["paths"] == len(census))
    check("11.3 totals.additions", totals["additions"] == adds)
    check("11.4 totals.raw_null_additions",
          totals["raw_null_additions"] == raw_null)
    log_less = sum(1 for c in commits
                   if not any(f["filename"].startswith("research/log/")
                              for f in c["files"]))
    check("11.5 totals.log_less_commits (disclosed, not gated elsewhere)",
          totals["log_less_commits"] == log_less, str(log_less))
    check("11.6 totals.census_sha_exact", totals["census_sha_exact"] == sha_exact)
    check("11.7 totals.modified", totals["modified"] == len(modified))
    check("11.8 totals.multi_experiment_ns_commits",
          totals["multi_experiment_ns_commits"] == len(multi_ns))

    # ---- informational ----
    sha256 = hashlib.sha256(DATA.read_bytes()).hexdigest()
    print(f"[12.1 data file sha256 (informational)] {sha256}")

    if failures:
        print(f"summary: {len(failures)} GATE FAILURE(S): {', '.join(failures)}")
        print("epistemic state: standard 11x11 empty board, 19 central-reply\n"
              "roots, two-stone root {60,27}, third move {100,108}, S2 and\n"
              "all closure classes remain UNKNOWN at every point of this\n"
              "kit. Audit-only: no verdict consumed, no measurement made.")
        return 1
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply\n"
          "roots, two-stone root {60,27}, third move {100,108}, S2 and\n"
          "all closure classes remain UNKNOWN at every point of this\n"
          "kit. Audit-only: no verdict consumed, no measurement made;\n"
          "nodes/wall_s figures in the audited commits are df-pn\n"
          "bookkeeping owned by their respective lanes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
