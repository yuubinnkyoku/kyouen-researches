#!/usr/bin/env python3
"""n11 176th host (nominal at build time): closeout window structural audit 15.

Structural audit of the closeout window (fe5ae07c, 19129fa5] on
yuubinnkyoku/kyouen-researches main: 16 commits, 153 changed paths
(150 added, 3 modified), full blob census (153/153 git blob sha1
exact, 150/150 added-file line counts exact, 269,204 bytes, 0
transport failures). First closeout window with modified paths; the
3 modified files are blob-verified too (line-count equality does not
apply to modified paths and is disclosed, not gated).

This driver recomputes all gates from the published data file
(output/window-audit-data-176.json) only. It performs no network
access and no game-theoretic measurement. Audit-only: verdicts are
NOT consumed; the standard 11x11 empty board remains UNKNOWN.

Tamper controls: run with --tamper T1..T5 to apply one in-memory
modification to the parsed data before gating; each control must
fire the expected gates and exit rc=1.
"""
import hashlib
import json
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
DATA = KIT / "output" / "window-audit-data-176.json"

EXPECTED = {
    "commits": 16,
    "paths": 153,
    "added": 150,
    "modified": 3,
    "additions": 4057,
    "deletions": 10,
    "census_bytes": 269204,
    "census_sha_exact": 153,
    "census_lines_exact": 150,
    "raw_null_additions": 0,
    "merge_message_commits": 0,
    "multi_experiment_ns_commits": 0,
    "log_less_commits": 13,
    "window_start_exclusive": "fe5ae07c49e788827b1b5d8d17f3a1d2bc71c730",
    "window_end": "19129fa5053f3bf73befabc32fe0d6b740aa9d0c",
}

failures = []


def check(label, ok, detail=""):
    line = f"[{label}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else "")
    print(line)
    if not ok:
        failures.append(label)
    return ok


def exp_ns(path):
    parts = path.split("/")
    if len(parts) >= 3 and parts[0] == "research" and parts[1] == "experiments":
        return parts[2]
    return None


def main():
    if not DATA.is_file():
        print(f"[0.0 data file present at kit layout] FAIL  missing {DATA.name}")
        return 1
    raw = DATA.read_text(encoding="utf-8")
    data = json.loads(raw)

    tamper = None
    for a in sys.argv[1:]:
        if a.startswith("--tamper"):
            tamper = a.split("=", 1)[1] if "=" in a else a
    if tamper == "T1":
        data["census"][0]["shaMatch"] = False
        data["census"][0]["localBlob"] = "0" * 40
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
        print(f"[0.1 tamper argument recognized] FAIL  unknown tamper {tamper}")
        return 1

    commits = data["commits"]
    census = data["census"]
    totals = data["totals"]

    # [1] window shape
    check("1.1 window has 16 commits", len(commits) == EXPECTED["commits"], f"{len(commits)}")
    check("1.2 window start pin", data["window"]["start_exclusive"] == EXPECTED["window_start_exclusive"])
    check("1.3 window end pin", data["window"]["end"] == EXPECTED["window_end"])
    check("1.4 boundary commit not inside window",
          all(c["sha"] != EXPECTED["window_start_exclusive"] for c in commits))
    check("1.5 unique commit shas", len({c["sha"] for c in commits}) == len(commits))

    # [2] per-commit addsSum == stats.additions, delsSum == stats.deletions
    adds_ok = 0
    dels_ok = 0
    for c in commits:
        a = sum(f["additions"] for f in c["files"])
        d = sum(f["deletions"] for f in c["files"])
        if a == c["stats"]["additions"]:
            adds_ok += 1
        if d == c["stats"]["deletions"]:
            dels_ok += 1
    check("2.1 addsSum == stats.additions per commit", adds_ok == len(commits), f"{adds_ok}/{len(commits)}")
    check("2.2 delsSum == stats.deletions per commit", dels_ok == len(commits), f"{dels_ok}/{len(commits)}")
    w_adds = sum(c["stats"]["additions"] for c in commits)
    w_dels = sum(c["stats"]["deletions"] for c in commits)
    check("2.3 window additions total", w_adds == EXPECTED["additions"], f"{w_adds}")
    check("2.4 window deletions total", w_dels == EXPECTED["deletions"], f"{w_dels}")

    # [3] raw-null additions
    raw_null = sum(1 for r in census if r.get("localBlob") is None or r.get("shaMatch") is not True)
    check("3.1 raw-null additions == 0", raw_null == EXPECTED["raw_null_additions"], f"{raw_null}")

    # [4] timestamp chain strictly increasing
    dates = [c["date"] for c in commits]
    rev = sum(1 for i in range(1, len(dates)) if dates[i] < dates[i - 1])
    ties = sum(1 for i in range(1, len(dates)) if dates[i] == dates[i - 1])
    check("4.1 timestamp reversals == 0", rev == 0, f"{rev}")
    check("4.2 timestamp ties == 0", ties == 0, f"{ties}")

    # [5] merge commits (message-prefix method; get_commit carries no parents)
    merges = sum(1 for c in commits if c["message_first_line"].startswith("Merge"))
    check("5.1 merge-message commits == 0 (linear window)", merges == EXPECTED["merge_message_commits"], f"{merges}")

    # [6] multi-experiment-namespace commits
    multi = 0
    for c in commits:
        nss = {ns for ns in (exp_ns(f["filename"]) for f in c["files"]) if ns}
        if len(nss) > 1:
            multi += 1
    check("6.1 multi-experiment-namespace commits == 0", multi == EXPECTED["multi_experiment_ns_commits"], f"{multi}")

    # [7] census coverage: ALL changed paths (added + modified)
    changed_paths = sum(len(c["files"]) for c in commits)
    check("7.1 census covers all changed paths", len(census) == changed_paths == EXPECTED["paths"], f"{len(census)}/{changed_paths}")
    added_paths = sum(1 for c in commits for f in c["files"] if f["status"] == "added")
    check("7.2 added paths == 150", added_paths == EXPECTED["added"], f"{added_paths}")
    mod_paths = sum(1 for c in commits for f in c["files"] if f["status"] == "modified")
    check("7.3 modified paths == 3", mod_paths == EXPECTED["modified"], f"{mod_paths}")

    # [8] blob sha exactness (all 153 changed paths)
    sha_ok = sum(1 for r in census if r.get("shaMatch") is True and r.get("localBlob") == r.get("bannerBlob"))
    check("8.1 census git blob sha1 exact (local == banner)", sha_ok == len(census) == EXPECTED["census_sha_exact"], f"{sha_ok}/{len(census)}")

    # [9] line counts (added files only; modified files disclosed, not gated)
    add_by_file = {}
    for c in commits:
        for f in c["files"]:
            add_by_file[(c["sha"], f["filename"])] = f["additions"]
    lines_ok = 0
    added_census = 0
    for r in census:
        if r.get("status") != "added":
            continue
        added_census += 1
        exp = add_by_file.get((r["sha"], r["filename"]))
        if exp is not None and r.get("lineCount") == exp:
            lines_ok += 1
    check("9.1 census line counts == per-file additions (added files)",
          lines_ok == added_census == EXPECTED["census_lines_exact"], f"{lines_ok}/{added_census}")
    mod_census = sum(1 for r in census if r.get("status") == "modified")
    check("9.2 modified files excluded from line gate (disclosed)", mod_census == EXPECTED["modified"], f"{mod_census}")

    # [10] byte total
    byte_sum = sum(r["bytes"] for r in census)
    check("10.1 census byte total", byte_sum == totals["census_bytes"] == EXPECTED["census_bytes"], f"{byte_sum}")

    # [11] totals self-claims
    check("11.1 totals.commits", totals["commits"] == len(commits) == EXPECTED["commits"])
    check("11.2 totals.paths", totals["paths"] == sum(len(c["files"]) for c in commits) == EXPECTED["paths"])
    check("11.3 totals.additions", totals["additions"] == w_adds == EXPECTED["additions"])
    check("11.4 totals.raw_null_additions", totals["raw_null_additions"] == raw_null)
    check("11.5 totals.log_less_commits (disclosed, not gated elsewhere)",
          totals["log_less_commits"] == EXPECTED["log_less_commits"], f"{totals['log_less_commits']}")
    check("11.6 totals.census_sha_exact", totals["census_sha_exact"] == sha_ok == EXPECTED["census_sha_exact"])
    check("11.7 totals.modified", totals["modified"] == mod_paths == EXPECTED["modified"])

    # [12] data file digest self-pin (sha256 of the data file itself)
    dig = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    print(f"[12.1 data file sha256 (informational)] {dig}")

    # summary
    if failures:
        print(f"summary: {len(failures)} GATE FAILURES: {sorted(failures)}")
        return 1
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and")
    print("all closure classes remain UNKNOWN at every point of this")
    print("kit. Audit-only: no verdict consumed, no measurement made;")
    print("nodes/wall_s figures in the audited commits are df-pn")
    print("bookkeeping owned by their respective lanes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
