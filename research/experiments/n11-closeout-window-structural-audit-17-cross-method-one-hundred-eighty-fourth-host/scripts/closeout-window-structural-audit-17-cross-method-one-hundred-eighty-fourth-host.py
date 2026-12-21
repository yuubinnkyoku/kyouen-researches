#!/usr/bin/env python3
"""n11 184th host: closeout window structural audit 17, cross-method
verification of the 182nd host audit-17, plus the version-pinning layer
and the connector pinning-pitfall disclosure.

Three verification layers, all recomputed offline from the shipped files:

A. Sub-window structural audit (the 180th session's collection, fixed):
   the 19-commit window (fb394c58, 29ee2c12], 193 changed paths
   (179 added + 14 modified), full blob census 193/193 git blob sha1
   exact, and the version-pinning layer that repairs the collection
   defect: the 184 census fetches passed the commit sha in a `branch`
   argument that get_file_contents silently ignores (not in its
   schema), so the census held HEAD content, not per-commit content.
   Every record was re-verified against immutable commit patches
   (get_commit full_patch): 173/179 added records reconstruct
   byte-exact; the 6 added-then-in-window-modified exceptions and all
   14 modified records are covered by 11 patch chains whose bases are
   cross-anchored to the published audit-16 dataset (179th host) and
   its 181st-host re-derivation, and whose final versions equal the
   census blobs exactly.

B. Cross-method agreement with the 182nd host audit-17: their census
   was fetched with the correct `sha` pinning parameter. For every
   overlapping record (179 added + 14 modified + 6 added-bases =
   199 relevant records) their pinned-fetch blob sha equals this
   host's patch-reconstruction sha: 0 disagreements. Two independent
   methods, two independent hosts, same bytes.

C. Independent rerun of the 182nd kit (consistent with the 183rd host
   second-host verification): their published driver
   re-run on their published dataset reproduces their published
   structural-audit capture byte-identically (3 runs, md5
   ed2d57a13aed1cdc191ddefc844c1c35), and their tamper controls
   T1-T5 fire exactly the gate sets their README claims, all rc=1.

Also disclosed: a full-sha transcription error in this host's own
dataset (5ad8fdac ...c902 vs live ...c901), caught by the cross-check
against the 182nd dataset and confirmed against live list_commits,
corrected before publish (see corrections in the data files).

Audit-only: verdicts are NOT consumed; the standard 11x11 empty board
remains UNKNOWN. No measurement is performed; nodes/wall_s figures in
the audited commits are df-pn bookkeeping owned by their lanes.

Tamper controls: --tamper=T1..T8 applies one in-memory modification
before gating; each control must fire its expected gates and exit
rc=1.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
DATA = KIT / "output" / "subwindow-audit-data-184.json"
VP = KIT / "output" / "version-pin-data.json"
CLAIMS = KIT / "output" / "cross-method-data-184.json"
THEIR_DATA = KIT / "output" / "182nd-published" / "window-audit-data-182.json"
THEIR_CAP = KIT / "output" / "182nd-published" / "structural-audit-published.txt"
MY_RERUN = KIT / "output" / "182nd-published" / "structural-audit-rerun.txt"

EXPECTED = {
    "commits": 19,
    "paths": 193,
    "added": 179,
    "modified": 14,
    "additions": 9007,
    "deletions": 24,
    "census_sha_exact": 193,
    "census_lines_exact": 177,
    "raw_null_additions": 0,
    "merge_message_commits": 0,
    "multi_experiment_ns_commits": 0,
    "log_less_commits": 12,
    "version_pin_added_recon_exact": 173,
    "version_pin_added_recon_exceptions": 6,
    "version_pin_chains": 11,
    "window_start_exclusive": "fb394c5848e1a59ca23df28ac568d3691faf9efe",
    "window_end": "29ee2c12d8532de99cb7762c1e56d2782d966dd3",
    "their_paths": 199,
    "their_added": 185,
    "their_census_sha_exact": 199,
    "their_census_lines_exact": 185,
    "their_additions": 10800,
    "cross_added": 179,
    "cross_chain_steps": 14,
    "cross_added_bases": 6,
    "cross_disagreements": 0,
    "wrong_5ad8fdac": "5ad8fdac98bedd09dd8b68f0688de2fc7bf1c902",
    "right_5ad8fdac": "5ad8fdac98bedd09dd8b68f0688de2fc7bf1c901",
}

failures = []


def check(label, ok, detail=""):
    line = f"[{label}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else "")
    print(line)
    if not ok:
        failures.append(label)
    return ok


def sha1_blob(b):
    return hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def md5f(p):
    return hashlib.md5(Path(p).read_bytes()).hexdigest()


def to_lines(content):
    if content.endswith("\n"):
        return content[:-1].split("\n"), True
    return content.split("\n"), False


def from_lines(lines, ends_nl):
    body = "\n".join(lines)
    if lines and ends_nl:
        body += "\n"
    return body


def parse_hunks(patch_text):
    hunks, cur = [], None
    for line in patch_text.split("\n"):
        if line.startswith("@@"):
            m = re.match(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", line)
            cur = {"old_start": int(m.group(1)), "ops": []}
            hunks.append(cur)
        elif cur is not None:
            if line.startswith("\\"):
                if cur["ops"]:
                    t, c, _ = cur["ops"][-1]
                    cur["ops"][-1] = (t, c, True)
            else:
                cur["ops"].append((line[0], line[1:], False))
    return hunks


def apply_patch(base_content, patch_text, label=""):
    lines, ends_nl = to_lines(base_content)
    out, pos, last_op_no_nl = [], 0, None
    for h in parse_hunks(patch_text):
        start = h["old_start"] - 1
        if start < pos:
            raise ValueError(f"{label}: hunk overlap")
        out.extend(lines[pos:start])
        pos = start
        for typ, content, no_nl in h["ops"]:
            if typ == " ":
                if pos >= len(lines) or lines[pos] != content:
                    raise ValueError(f"{label}: ctx mismatch @{pos+1}")
                out.append(content)
                pos += 1
                last_op_no_nl = no_nl
            elif typ == "-":
                if pos >= len(lines) or lines[pos] != content:
                    raise ValueError(f"{label}: minus mismatch @{pos+1}")
                pos += 1
            elif typ == "+":
                out.append(content)
                last_op_no_nl = no_nl
    new_ends_nl = (not last_op_no_nl) if (pos == len(lines) and out and last_op_no_nl is not None) else ends_nl
    out.extend(lines[pos:])
    return from_lines(out, new_ends_nl)


def exp_ns(path):
    parts = path.split("/")
    if len(parts) >= 3 and parts[0] == "research" and parts[1] == "experiments":
        return parts[2]
    return None


def main():
    for label, p in [("0.1 sub-window data file", DATA), ("0.2 version-pin data file", VP),
                     ("0.3 cross-method claims file", CLAIMS), ("0.4 182nd dataset stored copy", THEIR_DATA),
                     ("0.5 182nd published capture", THEIR_CAP), ("0.6 second-host rerun capture", MY_RERUN)]:
        if not p.is_file():
            print(f"[{label}] FAIL  missing {p.name}")
            return 1
        print(f"[{label}] PASS")

    data = json.loads(DATA.read_text(encoding="utf-8"))
    vp = json.loads(VP.read_text(encoding="utf-8"))
    claims = json.loads(CLAIMS.read_text(encoding="utf-8"))
    their_raw = THEIR_DATA.read_text(encoding="utf-8")
    theirs = json.loads(their_raw)
    cap_bytes = THEIR_CAP.read_bytes()
    cap_text = cap_bytes.decode("utf-8")
    rerun_text = MY_RERUN.read_text(encoding="utf-8")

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
    elif tamper == "T6":
        for container in (data["version_pin"]["chains"], vp["chains"]):
            p = container[0]["patches"][0]
            p["patch"] = p["patch"].replace("\n+", "\n-", 1)
    elif tamper == "T7":
        theirs["census"][0]["localBlob"] = "0" * 40
        theirs["census"][0]["shaMatch"] = False
    elif tamper == "T8":
        rerun_text = rerun_text + "x"
    elif tamper is not None:
        print(f"[0.7 tamper argument recognized] FAIL  unknown tamper {tamper}")
        return 1

    commits = data["commits"]
    census = data["census"]
    totals = data["totals"]

    # ===== section A: sub-window structural gates =====
    check("1.1 window has 19 commits", len(commits) == EXPECTED["commits"], f"{len(commits)}")
    check("1.2 window start pin", data["window"]["start_exclusive"] == EXPECTED["window_start_exclusive"])
    check("1.3 window end pin", data["window"]["end"] == EXPECTED["window_end"])
    check("1.4 boundary commit not inside window",
          all(c["sha"] != EXPECTED["window_start_exclusive"] for c in commits))
    check("1.5 unique commit shas", len({c["sha"] for c in commits}) == len(commits))

    adds_ok = dels_ok = 0
    for c in commits:
        a = sum(f["additions"] for f in c["files"])
        d = sum(f["deletions"] for f in c["files"])
        ca = (c.get("connector_stats") or {}).get("additions")
        cd = (c.get("connector_stats") or {}).get("deletions", 0)
        if a == c["stats"]["additions"] == ca:
            adds_ok += 1
        if d == c["stats"]["deletions"] == cd:
            dels_ok += 1
    check("2.1 addsSum == connector stats.additions per commit", adds_ok == len(commits), f"{adds_ok}/{len(commits)}")
    check("2.2 delsSum == connector stats.deletions per commit", dels_ok == len(commits), f"{dels_ok}/{len(commits)}")
    w_adds = sum(c["stats"]["additions"] for c in commits)
    w_dels = sum(c["stats"]["deletions"] for c in commits)
    check("2.3 window additions total", w_adds == EXPECTED["additions"], f"{w_adds}")
    check("2.4 window deletions total", w_dels == EXPECTED["deletions"], f"{w_dels}")

    raw_null = sum(1 for r in census if not r.get("shaMatch") or r.get("localBlob") is None)
    check("3.1 raw-null / sha-mismatch records == 0", raw_null == EXPECTED["raw_null_additions"], f"{raw_null}")

    dates = [c["date"] for c in commits]
    rev = sum(1 for i in range(1, len(dates)) if dates[i] < dates[i - 1])
    ties = sum(1 for i in range(1, len(dates)) if dates[i] == dates[i - 1])
    check("4.1 timestamp reversals == 0", rev == 0, f"{rev}")
    check("4.2 timestamp ties == 0", ties == 0, f"{ties}")

    merges = sum(1 for c in commits if c["message_first_line"].startswith("Merge"))
    check("5.1 merge-message commits == 0 (linear window)", merges == EXPECTED["merge_message_commits"], f"{merges}")

    multi = 0
    for c in commits:
        nss = {ns for ns in (exp_ns(f["filename"]) for f in c["files"]) if ns}
        if len(nss) > 1:
            multi += 1
    check("6.1 multi-experiment-namespace commits == 0", multi == EXPECTED["multi_experiment_ns_commits"], f"{multi}")

    changed_paths = sum(len(c["files"]) for c in commits)
    check("7.1 census covers all changed paths",
          len(census) == changed_paths == EXPECTED["paths"], f"{len(census)}/{changed_paths}")
    added_paths = sum(1 for c in commits for f in c["files"] if f["status"] == "added")
    mod_paths = sum(1 for c in commits for f in c["files"] if f["status"] == "modified")
    check("7.2 added paths", added_paths == EXPECTED["added"], f"{added_paths}")
    check("7.3 modified paths", mod_paths == EXPECTED["modified"], f"{mod_paths}")

    sha_ok = sum(1 for r in census if r.get("shaMatch") is True and r.get("localBlob") == r.get("bannerBlob"))
    check("8.1 census git blob sha1 exact (local == banner)",
          sha_ok == len(census) == EXPECTED["census_sha_exact"], f"{sha_ok}/{len(census)}")

    add_by_file = {}
    for c in commits:
        for f in c["files"]:
            add_by_file[(c["sha"][:8], f["filename"])] = f["additions"]
    lines_ok = 0
    added_census = 0
    line_exc = []
    for r in census:
        if r.get("status") != "added":
            continue
        added_census += 1
        if r.get("lineCount") == add_by_file.get((r["sha"][:8], r["filename"])):
            lines_ok += 1
        else:
            line_exc.append(f"{r['sha'][:8]}/{r['filename'].rsplit('/', 1)[-1]}")
    check("9.1 added-file line counts == per-file additions (or chain-covered)",
          lines_ok == EXPECTED["census_lines_exact"] and added_census == EXPECTED["added"],
          f"{lines_ok}/{added_census} exceptions={line_exc}")

    byte_sum = sum(r["bytes"] for r in census)
    check("10.1 census byte total (UTF-8, from verified content)",
          byte_sum == totals["census_bytes"], f"{byte_sum}")

    check("11.1 totals.commits", totals["commits"] == len(commits) == EXPECTED["commits"])
    check("11.2 totals.paths", totals["paths"] == sum(len(c["files"]) for c in commits) == EXPECTED["paths"])
    check("11.3 totals.additions", totals["additions"] == w_adds == EXPECTED["additions"])
    check("11.4 totals.deletions", totals["deletions"] == w_dels == EXPECTED["deletions"])
    check("11.5 totals.raw_null_additions", totals["raw_null_additions"] == raw_null)
    check("11.6 totals.census_sha_exact", totals["census_sha_exact"] == sha_ok == EXPECTED["census_sha_exact"])
    check("11.7 totals.log_less_commits (disclosed)", totals["log_less_commits"] == EXPECTED["log_less_commits"],
          f"{totals['log_less_commits']}")
    check("11.8 totals.added/modified",
          totals["added"] == added_paths == EXPECTED["added"] and totals["modified"] == mod_paths == EXPECTED["modified"])

    print(f"[12.1 sub-window data file sha256 (informational)] {sha256f(DATA)}")

    # version-pinning layer
    vpin = data["version_pin"]
    chains = vpin["chains"]
    census_by = {(r["sha"][:8], r["filename"]): r for r in census}

    recon_ok = sum(1 for r in census if r.get("status") == "added" and r.get("reconMatch") is True
                   and r.get("reconSha") == r.get("localBlob"))
    check("13.1 added records: patch reconstruction == census blob",
          recon_ok == EXPECTED["version_pin_added_recon_exact"],
          f"{recon_ok}/{EXPECTED['added'] - EXPECTED['version_pin_added_recon_exceptions']}")

    exc = {(r["sha"][:8], r["filename"]) for r in census
           if r.get("status") == "added" and r.get("reconMatch") is False}
    chain_added_bases = {(ch["base"]["commit"], ch["base"]["filename"]) for ch in chains
                         if ch["base"]["kind"] == "added"}
    claimed = {(e["commit"], e["filename"]) for e in vpin["added_reconstruction"]["exceptions"]}
    check("13.2 reconstruction exceptions == added-chain bases == dataset self-claim (6)",
          exc == chain_added_bases == claimed and len(exc) == EXPECTED["version_pin_added_recon_exceptions"],
          f"{sorted(e[0] for e in exc)}")

    recon_of = {(r["sha"][:8], r["filename"]): r.get("reconSha") for r in census
                if r.get("status") == "added" and r.get("reconMatch") is False}
    base_sha_of = {(ch["base"]["commit"], ch["base"]["filename"]): ch["base_sha"] for ch in chains
                   if ch["base"]["kind"] == "added"}
    check("13.3 exception reconSha == chain base_sha", recon_of == base_sha_of)

    check("13.4 dataset chains == version-pin-data chains", chains == vp["chains"], f"{len(chains)} chains")

    chain_ok, chain_errs = 0, []
    for ch in chains:
        name = ch["name"]
        try:
            if ch["base"]["kind"] == "added":
                base = vp["added_base_contents"][name]
                if base["commit"] != ch["base"]["commit"] or base["filename"] != ch["base"]["filename"]:
                    raise ValueError("added base ref mismatch")
            else:
                base = vp["pinned_base_contents"][name]
                if base["pinned_at"] != ch["base"]["pinned_at"]:
                    raise ValueError("pinned base ref mismatch")
            content = base["content"]
            cur_sha = sha1_blob(content.encode("utf-8"))
            if cur_sha != ch["base_sha"]:
                raise ValueError(f"base sha {cur_sha[:12]} != claimed {ch['base_sha'][:12]}")
            if ch["base"]["kind"] == "pinned-fetch" and ch.get("cross_anchor") != cur_sha:
                raise ValueError("pinned base != cross-anchor")
            for step, p in zip(ch["steps"], ch["patches"]):
                if (step["commit"], step["filename"]) != (p["commit"], p["filename"]):
                    raise ValueError(f"step/patch mismatch @{step['commit']}")
                content = apply_patch(content, p["patch"], f"{name}@{step['commit']}")
                cur_sha = sha1_blob(content.encode("utf-8"))
                if cur_sha != step["result_sha"]:
                    raise ValueError(f"step sha {cur_sha[:12]} != claimed {step['result_sha'][:12]} @{step['commit']}")
            if ch["final_sha"] != cur_sha:
                raise ValueError("final_sha != re-applied final")
            r = census_by.get((ch["steps"][-1]["commit"], ch["steps"][-1]["filename"]))
            if r is None:
                raise ValueError("chain final census record missing")
            if ch["census_localBlob"] != cur_sha or r["localBlob"] != cur_sha:
                raise ValueError("chain final != census blob")
            chain_ok += 1
        except (KeyError, ValueError, IndexError) as e:
            chain_errs.append(f"{name}: {e}")
    check("13.5 chain re-application from shipped bases: every version sha matches",
          chain_ok == len(chains) == EXPECTED["version_pin_chains"],
          f"{chain_ok}/{len(chains)}" + (f" errors={chain_errs}" if chain_errs else ""))

    pinned = [ch for ch in chains if ch["base"]["kind"] == "pinned-fetch"]
    anchor_ok = sum(1 for ch in pinned if ch["base_sha"] == ch.get("cross_anchor"))
    check("13.6 pinned-fetch chain bases == cross-anchors (audit-16 dataset, 179th host)",
          anchor_ok == len(pinned) == 5, f"{anchor_ok}/{len(pinned)}")

    mod_records = {(r["sha"][:8], r["filename"]) for r in census if r["status"] == "modified"}
    step_pairs = [(s["commit"], s["filename"]) for ch in chains for s in ch["steps"]]
    covered = mod_records <= set(step_pairs)
    dup = len(step_pairs) != len(set(step_pairs))
    check("13.7 all 14 modified records covered by chain steps, no duplicate steps",
          covered and not dup and len(mod_records) == EXPECTED["modified"],
          f"{len(mod_records)} modified, {len(step_pairs)} steps")

    pv = vpin.get("pinning_validation") or []
    check("13.8 sha-parameter pinning validation records (3)", len(pv) == 3, f"{len(pv)}")

    # ===== section B: cross-method agreement with the 182nd =====
    check("14.1 182nd dataset stored copy sha256 == claims",
          sha256f(THEIR_DATA) == claims["subject"]["dataset_sha256"])

    t_census = theirs["census"]
    t_sha_ok = sum(1 for r in t_census if r.get("shaMatch") is True and r["localBlob"] == r["bannerBlob"])
    check("14.2 182nd stored dataset internal: census blob sha exact",
          t_sha_ok == len(t_census) == EXPECTED["their_census_sha_exact"], f"{t_sha_ok}/{len(t_census)}")
    t_lines = sum(1 for r in t_census if r["status"] == "added" and r.get("linesMatch") is True)
    t_added = sum(1 for r in t_census if r["status"] == "added")
    check("14.3 182nd stored dataset internal: added-file line counts",
          t_lines == t_added == EXPECTED["their_census_lines_exact"], f"{t_lines}/{t_added}")
    t_paths = sum(len(c["files"]) for c in theirs["commits"])
    t_adds = sum(c["stats"]["additions"] for c in theirs["commits"])
    check("14.4 182nd stored dataset internal: paths and additions totals",
          t_paths == len(t_census) == EXPECTED["their_paths"]
          and t_added == EXPECTED["their_added"] and t_adds == EXPECTED["their_additions"],
          f"paths={t_paths} added={t_added} additions={t_adds}")

    their_by = {(r["sha"][:8], r["filename"]): r for r in t_census}
    dis = []
    a_agree = 0
    for r in census:
        if r["status"] != "added":
            continue
        t = their_by.get((r["sha"][:8], r["filename"]))
        if t is None:
            dis.append(f"missing-in-182nd {r['sha'][:8]}/{r['filename'].rsplit('/', 1)[-1]}")
        elif t["localBlob"] != r["reconSha"]:
            dis.append(f"added {r['sha'][:8]}/{r['filename'].rsplit('/', 1)[-1]}")
        else:
            a_agree += 1
    check("14.5 cross-method: added records agree (patch reconstruction == pinned fetch)",
          a_agree == EXPECTED["cross_added"] and not dis, f"{a_agree}/{EXPECTED['cross_added']}"
          + (f" disagreements={dis[:3]}" if dis else ""))

    s_agree = 0
    for ch in chains:
        for s in ch["steps"]:
            t = their_by.get((s["commit"], s["filename"]))
            if t is None or t["localBlob"] != s["result_sha"]:
                dis.append(f"chain-step {s['commit']}/{s['filename'].rsplit('/', 1)[-1]}")
            else:
                s_agree += 1
    check("14.6 cross-method: chain steps (modified versions) agree",
          s_agree == EXPECTED["cross_chain_steps"] and not [d for d in dis if d.startswith('chain-step')],
          f"{s_agree}/{EXPECTED['cross_chain_steps']}")

    b_agree = 0
    for ch in chains:
        if ch["base"]["kind"] != "added":
            continue
        t = their_by.get((ch["base"]["commit"], ch["base"]["filename"]))
        if t is None or t["localBlob"] != ch["base_sha"]:
            dis.append(f"base {ch['base']['commit']}")
        else:
            b_agree += 1
    check("14.7 cross-method: added-then-modified base versions agree",
          b_agree == EXPECTED["cross_added_bases"] and not [d for d in dis if d.startswith('base')],
          f"{b_agree}/{EXPECTED['cross_added_bases']}")

    my_shas = {c["sha"] for c in commits}
    sub = [c for c in theirs["commits"] if c["sha"] in my_shas]
    sub_paths = sum(len(c["files"]) for c in sub)
    sub_adds = sum(c["stats"]["additions"] for c in sub)
    sub_dels = sum(c["stats"]["deletions"] for c in sub)
    sub_added = sum(1 for c in sub for f in c["files"] if f["status"] == "added")
    sub_mod = sum(1 for c in sub for f in c["files"] if f["status"] == "modified")
    check("14.8 sub-window totals: 182nd subset == this dataset totals",
          len(sub) == EXPECTED["commits"] and sub_paths == EXPECTED["paths"]
          and sub_added == EXPECTED["added"] and sub_mod == EXPECTED["modified"]
          and sub_adds == EXPECTED["additions"] and sub_dels == EXPECTED["deletions"],
          f"commits={len(sub)} paths={sub_paths} added={sub_added} modified={sub_mod} "
          f"additions={sub_adds} deletions={sub_dels}")

    pc_agree = 0
    for c in commits:
        t = next((x for x in theirs["commits"] if x["sha"] == c["sha"]), None)
        if t and t["stats"] == c["stats"] and t["date"] == c["date"] and t["message_first_line"] == c["message_first_line"]:
            pc_agree += 1
    check("14.9 per-commit stats/date/message agreement (19/19)", pc_agree == EXPECTED["commits"], f"{pc_agree}/19")

    check("14.10 claims cross-method counts self-consistent",
          claims["cross_method_agreement"]["added_agree"] == a_agree
          and claims["cross_method_agreement"]["chain_steps_agree"] == s_agree
          and claims["cross_method_agreement"]["added_bases_agree"] == b_agree
          and claims["cross_method_agreement"]["disagreements"] == EXPECTED["cross_disagreements"])

    # ===== section C: second-host verification of the 182nd kit =====
    check("15.1 rerun capture byte-identical with published capture",
          rerun_text == cap_text)
    cap_md5 = hashlib.md5(cap_bytes).hexdigest()
    check("15.2 published capture md5 == claims (ed2d57a1...)",
          cap_md5 == claims["subject"]["published_capture_md5"]
          and cap_md5 == claims["driver_rerun"]["rerun_capture_md5"], cap_md5)
    check("15.3 published capture reports ALL GATES PASS",
          "summary: ALL GATES PASS" in cap_text and "FAIL" not in cap_text.split("summary:")[0])
    check("15.4 claims: independent driver-rerun flags (consistent with the 183rd host second-host verification)",
          claims["driver_rerun"]["runs"] == 3
          and claims["driver_rerun"]["byte_identical_with_published"] is True
          and claims["driver_rerun"]["tamper_controls"]["all_rc1"] is True)

    # ===== section D: corrections and live-verified full shas =====
    wrong = EXPECTED["wrong_5ad8fdac"]
    right = EXPECTED["right_5ad8fdac"]
    wrong_present = any(c["sha"] == wrong for c in commits) or any(r["sha"] == wrong for r in census)
    right_present = any(c["sha"] == right for c in commits)
    check("16.1 5ad8fdac transcription error corrected (wrong sha absent, right sha present)",
          not wrong_present and right_present)
    corr = data.get("corrections") or []
    check("16.2 corrections entry recorded in dataset and claims",
          len(corr) >= 1 and corr[0].get("right") == right and corr[0].get("wrong") == wrong
          and claims["corrections"] == corr)
    live = claims.get("full_shas_verified_live") or {}
    check("16.3 all 19 full shas recorded and == dataset shas",
          len(live) == EXPECTED["commits"]
          and all(live.get(c["sha"][:8]) == c["sha"] for c in commits))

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
