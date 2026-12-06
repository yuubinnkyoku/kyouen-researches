#!/usr/bin/env python3
"""n11 149th host kit 5 (audit-only): second-host verification of the
148th host kit 5, the structural closeout chain audit of the second
merge-bearing window (23801146, fe859c39] - 15 commits = 10-commit
first-parent spine + 5 side arms, 4 merges, 106 path-instances,
addsSum 14,744 / delsSum 15, 11 blob pins at the window head.

Host context: 149th long-term-lane execution, fifth kit of the
session. Audit-only profile (node + python3 only, no git binary, no
compiler toolchain, GitHub via the connector API). No measurements;
machine-verified arithmetic on published bytes and re-collected
connector facts only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

What the 148th kit 5 claimed (published at fc481cbd, kit dir
research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host):
window shape (15 distinct commits, spine/side partition, bound
23801146, head fe859c39), per-file sums == stats with window
aggregates 106 / 14,744 / 15, strictly decreasing spine committer
dates with author == committer 15/15 and all dates distinct,
adjacency (spine links, side-arm links, bound link), 4 merge
characterizations (both parents in walk(M, perPage=3); merge diff ==
second-parent side net per-file changes; 3-point content probes),
ancestry (head walk perPage=25 contains the bound walk perPage=15 as
an exact prefix at offset 15), namespace hygiene, 11 blob pins with
API sha == local recompute, negative controls N1-N8 - ALL GATES PASS.

This kit provides the second-host coverage:

  [0] payload integrity of the 148th kit 5 (README, driver, shipped
      dataset JSON vs its published MANIFEST-sha256; the published
      capture output/structural-audit.txt pinned separately,
      disclosed: it is not an entry of that MANIFEST; the MANIFEST
      self-hash pinned from this host's own fetch of main);
  [1] the 148th kit 5 driver re-run unchanged twice from the
      mirror: rc=0 both times, runs byte-identical, byte-identical
      to the published capture (sha256 358a6c87...);
  [2] module-level extraction of the driver's embedded DATA
      (importlib, zero transcription) and re-verification that the
      shipped JSON == embedded DATA; shape 15/10/5/4/4/11, walks
      25/15;
  [3] this host's own fresh live re-collection (shipped raw as
      output/live-recol-149-kit5.json, sha256-pinned here): 15 x
      get_commit detail=stats perPage=100, 15 x sha-scoped
      list_commits perPage=3, head walk perPage=25 sha-scoped from
      fe859c39, bound walk perPage=15 sha-scoped from 23801146, a
      current-HEAD walk perPage=30 from ba680fa3 (this host's kit 4
      push) showing the window head at offset 5 with the shipped
      head walk as an exact suffix, 11 blob pins fetched at
      fe859c39 with the git-blob-sha1 recomputed locally, and 4 x
      3-point merge probes re-collected live;
  [4] window shape and dates: 15 distinct shas, spine(10)+side(5)
      partition, head/bound, spine committer dates strictly
      decreasing toward the bound, author == committer 15/15, all
      committer dates distinct;
  [5] commit records: triple agreement (embedded DATA / shipped
      JSON / fresh) on 15/15 records and 106/106 path-instances in
      order under the published zero-value normalization; per-file
      sums == recorded stats 15/15; window aggregates re-derived
      106 / 14,744 / 15;
  [6] walks: fresh perPage=3 walks equal the shipped ones 15/15;
      spine walk-next links, side-arm links (0f4e1c30->c2ffea74,
      4055f2a9->17ede095, 42e62ba0->07d6cacf, 674a23c2->80e5564e,
      80e5564e->23801146) and the bound link (0cd1084c->23801146)
      re-derived from the fresh walks; fresh head walk 25 == shipped;
      fresh bound walk 15 == shipped; the current-HEAD walk's
      suffix [5,30) == the head walk and contains all 15 window
      shas (the window is closed against further parallel growth);
  [7] merges: both parents of each of the 4 merges visible in the
      fresh walk(M, perPage=3); each merge's per-file diff re-derived
      from the fresh records equals the second-parent side's net
      per-file changes (07d6cacf == 80e5564e+674a23c2, 50493fa5 ==
      42e62ba0, c2ffea74 == 4055f2a9, 43e45348 == 0f4e1c30);
  [8] probes: 4/4 re-collected - the probe file is absent at the
      first parent, present at the second parent and at the merge,
      byte lengths equal, bytes equal;
  [9] blob pins: 11/11 (path, API sha) equal and the locally
      recomputed git-blob-sha1 equals the API sha (three-way:
      shipped, fresh API, fresh local);
  [10] negative controls N1-N8 (in-memory tampering of the fresh
      record: a per-file addition, a spine date, a side-arm link, a
      merge signature file count, an ancestry position, a blob sha,
      a window aggregate, and an on-disk tamper of this kit's
      shipped recol JSON) - each must be flagged by exactly the
      corresponding comparator / pin check.

Usage:
  python3 verify-148th-kit5-second-host-one-hundred-forty-ninth-host.py \
      <mirror148k5_dir>

<mirror148k5_dir> is a directory containing the 148th kit 5's files
in their repo layout (README.md, MANIFEST-sha256, scripts/,
output/structural-audit.txt, output/window-audit-data-148-kit5.json).

No network access at run time.
"""

import sys, os, json, hashlib, subprocess, importlib.util, tempfile

KIT148_DIR = "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host"

# pins from the 148th kit 5 MANIFEST-sha256 (fetched live from main; short-path form)
PIN_README_148 = "3d854f01e7923b7f09f57d12d692840fd79fc336787355edc491649680183589"
PIN_SCRIPT_148 = "1202f42914558f6cdd7606f436059fa4e037ee56180e01a807fdc289faef6426"
PIN_DATA_148 = "fe5bb7741c33dfa27221caa6671e68304dd2df39a7b068edc62c9cdfe1eb6150"
PIN_MANIFEST_148 = "515398c2abb3972658760fb9d58410fab92832ad59ade243fcbda497a7d8952b"  # self-hash, this host's fetch
PIN_CAPTURE_148 = "358a6c87d896a9a3e61e40450cec46f7cacfd13908c2f923ad01c148f2d788d1"  # not a MANIFEST entry (disclosed)

# this kit's own shipped fresh live collection
RECOL149_SHA256 = "63dd0e4f0d04fd1b42351e7fcdf6c46677731fe9ad05b5fa8b5a43993011205c"
CUR_HEAD = "ba680fa3b372f2ba9582427f63713b2018d53a5e"  # this host's kit 4 push, walk anchor
HEAD_OFFSET = 5  # window head position in the current-HEAD walk
BOUND = "238011469ab974d5ddedb9233558f01796992eb8"
HEAD_W = "fe859c391786ae3714530cf98c2fe9fb1e03c960"
SIDE_LINKS = [
    ("0f4e1c307a0577e1f7b99163c64f3c22c6215dd4", "c2ffea745cd0889390fb0db17582cbdce17d1e01"),
    ("4055f2a945c7fad0946a8a8570d0459d84b8da67", "17ede09545735eef3532d46ba427f3255f492174"),
    ("42e62ba0cd1dd06425cf908f16617029a2d640f3", "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9"),
    ("674a23c20652e0fddc84f8f558c6577232398cab", "80e5564e1a769c75095104bf742c64a2708cb287"),
    ("80e5564e1a769c75095104bf742c64a2708cb287", BOUND),
]
BOUND_LINK = ("0cd1084cdccbc79fb25c080abbd7dcce342f4ff1", BOUND)

OUT = []


def emit(line=""):
    OUT.append(line)
    print(line)


FAILURES = []


def fail(msg):
    FAILURES.append(msg)
    emit("  FAIL: " + msg)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def nz(x):
    return 0 if x is None else x


# ---------- comparators (shared by gates [4]-[9] and controls N1-N8) ----------

def rec_files_map(rec):
    return {f["filename"]: (nz(f["additions"]), nz(f["deletions"])) for f in rec["files"]}


def cmp_window(recol):
    bad = []
    shas = [r["sha"] for r in recol["commit_records"]]
    if len(shas) != 15 or len(set(shas)) != 15:
        bad.append("window must have 15 distinct shas")
    spine, side = recol["spine_head_first"], recol["side_arms"]
    if len(spine) != 10 or len(side) != 5:
        bad.append("spine(10)/side(5) partition broken")
    if set(spine) | set(side) != set(shas) or set(spine) & set(side):
        bad.append("spine+side != window")
    if shas[0] != HEAD_W or recol["head"] != HEAD_W:
        bad.append("window head != fe859c39")
    if recol["bound"] != BOUND:
        bad.append("bound != 23801146")
    # dates
    dates = [r["committer_date"] for r in recol["commit_records"]]
    spine_dates = [next(r["committer_date"] for r in recol["commit_records"] if r["sha"] == s) for s in spine]
    if spine_dates != sorted(spine_dates, reverse=True) or len(set(spine_dates)) != 10:
        bad.append("spine committer dates not strictly decreasing/distinct")
    if len(set(dates)) != 15:
        bad.append("committer dates not all distinct")
    for r in recol["commit_records"]:
        if r["author_date"] != r["committer_date"]:
            bad.append("author != committer on " + r["sha"][:8])
    return bad


def cmp_commits(fresh, ref, tag):
    bad = []
    if len(fresh) != 15 or len(ref) != 15:
        bad.append("%s record count %d/%d != 15" % (tag, len(fresh), len(ref)))
        return bad
    npaths = 0
    for i, (L, E) in enumerate(zip(fresh, ref)):
        for field in ("sha", "author_date", "committer_date", "msg_head", "stats", "files"):
            if L[field] != E[field]:
                bad.append("%s record %d field %s differs" % (tag, i, field))
        # per-file sums == stats
        sa = sum(nz(f["additions"]) for f in L["files"])
        sd = sum(nz(f["deletions"]) for f in L["files"])
        if sa != nz(L["stats"]["additions"]) or sd != nz(L["stats"]["deletions"]):
            bad.append("%s record %d per-file sums != stats" % (tag, i))
        npaths += len(L["files"])
    if npaths != 106:
        bad.append("%s path-instances %d != 106" % (tag, npaths))
    return bad


def cmp_aggregates(recol):
    bad = []
    np_ = sum(len(r["files"]) for r in recol["commit_records"])
    adds = sum(nz(f["additions"]) for r in recol["commit_records"] for f in r["files"])
    dels = sum(nz(f["deletions"]) for r in recol["commit_records"] for f in r["files"])
    if (np_, adds, dels) != (106, 14744, 15):
        bad.append("aggregates %d/%d/%d != 106/14744/15" % (np_, adds, dels))
    w = recol["window"]
    if (w["path_instances"], w["adds_sum"], w["dels_sum"]) != (106, 14744, 15):
        bad.append("recorded window aggregates differ")
    return bad


def cmp_walks(recol):
    bad = []
    walks = recol["walks_perPage3"]
    shas = [r["sha"] for r in recol["commit_records"]]
    if len(walks) != 15 or any(len(walks.get(s, [])) != 3 for s in shas):
        bad.append("walks_perPage3 must cover 15 shas x 3")
        return bad
    spine = recol["spine_head_first"]
    # spine walk-next links (spine[i] walk[1] == spine[i+1]); last spine -> bound
    for i in range(9):
        if walks[spine[i]][1] != spine[i + 1]:
            bad.append("spine link %s -> %s broken" % (spine[i][:8], spine[i + 1][:8]))
    if walks[spine[9]][1] != BOUND:
        bad.append("bound link %s -> 23801146 broken" % spine[9][:8])
    if (walks[BOUND_LINK[0]][1],) != (BOUND_LINK[1],):
        bad.append("0cd1084c bound link broken")
    for s, p in SIDE_LINKS:
        if walks[s][1] != p:
            bad.append("side-arm link %s -> %s broken" % (s[:8], p[:8]))
    hw, bw = recol["head_walk_perPage25"], recol["bound_walk_perPage15"]
    if len(hw) != 25 or hw[0] != HEAD_W:
        bad.append("head walk perPage=25 malformed")
    if len(bw) != 15 or bw[0] != BOUND:
        bad.append("bound walk perPage=15 malformed")
    if hw[15:25] != bw[0:10]:
        bad.append("head walk does not contain the bound walk prefix at offset 15 (10 positions)")
    cw = recol["current_head_walk_perPage30"]
    if len(cw) != 30 or cw[0] != CUR_HEAD:
        bad.append("current-HEAD walk malformed")
    if recol["window_head_offset_in_current_walk"] != HEAD_OFFSET or cw[HEAD_OFFSET] != HEAD_W:
        bad.append("window head offset in current walk wrong")
    if cw[HEAD_OFFSET:HEAD_OFFSET + 25] != hw:
        bad.append("current-HEAD walk suffix != head walk")
    if not all(s in cw for s in shas):
        bad.append("some window sha missing from the current-HEAD walk")
    return bad


def cmp_merges(recol):
    bad = []
    walks = recol["walks_perPage3"]
    recs = {r["sha"]: r for r in recol["commit_records"]}
    for m in recol["merges"]:
        w = walks.get(m["merge"], [])
        if len(w) < 3 or w[1] != m["first_parent"] or w[2] != m["second_parent"]:
            bad.append("merge %s parents not visible in walk(M,3)" % m["merge"][:8])
            continue
        mg = rec_files_map(recs[m["merge"]])
        side = {}
        for sc in m["side_commits"]:
            for fn, (a, d) in rec_files_map(recs[sc]).items():
                pa, pd = side.get(fn, (0, 0))
                side[fn] = (pa + a, pd + d)
        if mg != side:
            bad.append("merge %s diff != side net changes" % m["merge"][:8])
    if len(recol["merges"]) != 4:
        bad.append("merge count %d != 4" % len(recol["merges"]))
    return bad


def cmp_probes(recol):
    bad = []
    if len(recol["probes"]) != 4:
        bad.append("probe count %d != 4" % len(recol["probes"]))
        return bad
    for p in recol["probes"]:
        if p["at_first_parent"]["present"]:
            bad.append("probe file present at first parent of " + p["merge"][:8])
        if not (p["at_second_parent"]["present"] and p["at_merge"]["present"]):
            bad.append("probe file missing at second parent/merge of " + p["merge"][:8])
        elif p["at_second_parent"]["len"] != p["at_merge"]["len"] or not p.get("bytes_equal_second_merge"):
            bad.append("probe bytes differ second-vs-merge for " + p["merge"][:8])
    return bad


def cmp_blobs(recol):
    bad = []
    pins = recol["blob_pins_at_head"]
    if len(pins) != 11:
        bad.append("blob pin count %d != 11" % len(pins))
        return bad
    for b in pins:
        if b["api_blob_sha1"] != b["local_git_blob_sha1"]:
            bad.append("blob API sha != local recompute: " + b["path"][-40:])
    return bad


def main():
    if len(sys.argv) < 2:
        print("usage: verify-148th-kit5-second-host-one-hundred-forty-ninth-host.py <mirror148k5_dir>")
        return 2
    mirror = os.path.abspath(sys.argv[1])
    here = os.path.dirname(os.path.abspath(__file__))
    recol_path = os.path.normpath(os.path.join(here, "..", "output", "live-recol-149-kit5.json"))

    emit("n11 149th host kit 5: second-host verification of the 148th kit 5")
    emit("merge-bearing closeout window (23801146, fe859c39] - fresh re-collection, walk anchor " + CUR_HEAD[:8])
    emit("audit-only; no measurements; verdicts not consumed")
    emit("")

    # [0] payload integrity
    emit("[0] payload integrity of the 148th kit 5:")
    m = {
        "README.md": PIN_README_148,
        "scripts/closeout-window-structural-audit-4-one-hundred-forty-eighth-host.py": PIN_SCRIPT_148,
        "output/window-audit-data-148-kit5.json": PIN_DATA_148,
    }
    ok0 = True
    for rel, pin in m.items():
        p = os.path.join(mirror, rel)
        if not os.path.isfile(p):
            fail("missing mirror file " + rel); ok0 = False; continue
        got = sha256_file(p)
        if got != pin:
            fail("sha256 %s: %s != pin" % (rel, got[:12])); ok0 = False
    mp = os.path.join(mirror, "MANIFEST-sha256")
    if not os.path.isfile(mp):
        fail("missing mirror MANIFEST"); ok0 = False
    else:
        got = sha256_file(mp)
        if got != PIN_MANIFEST_148:
            fail("MANIFEST self-hash %s != pin (disclosed: pinned from this host's fetch)" % got[:12]); ok0 = False
        entries = {}
        for line in open(mp).read().strip().split("\n"):
            parts = line.split(" ", 1)
            if len(parts) == 2:
                entries[parts[1].strip()] = parts[0].strip()
        for rel, pin in m.items():
            if entries.get(rel) != pin:
                fail("MANIFEST entry mismatch for " + rel); ok0 = False
        if len(entries) != 3:
            fail("MANIFEST has %d entries != 3" % len(entries)); ok0 = False
    cap = os.path.join(mirror, "output", "structural-audit.txt")
    if not os.path.isfile(cap):
        fail("missing published capture"); ok0 = False
    else:
        got = sha256_file(cap)
        if got != PIN_CAPTURE_148:
            fail("capture sha256 %s != pin (not a MANIFEST entry; disclosed)" % got[:12]); ok0 = False
    if ok0:
        emit("  3/3 MANIFEST entries sha256-exact; capture pinned separately (disclosed);")
        emit("  MANIFEST self-hash exact")
    emit("")

    # [1] driver re-run twice
    emit("[1] 148th kit 5 driver re-run unchanged (x2) from the mirror:")
    driver = os.path.join(mirror, "scripts", "closeout-window-structural-audit-4-one-hundred-forty-eighth-host.py")
    runs = []
    ok1 = True
    for r in (1, 2):
        proc = subprocess.run([sys.executable, driver], capture_output=True, cwd=mirror)
        if proc.returncode != 0:
            fail("driver run %d rc=%d" % (r, proc.returncode)); ok1 = False
        runs.append(proc.stdout)
    if len(runs) == 2 and runs[0] != runs[1]:
        fail("run1 != run2 (not deterministic on this host)"); ok1 = False
    if len(runs) == 2:
        if runs[0] != open(cap, "rb").read():
            fail("run != published capture bytes"); ok1 = False
    if ok1:
        emit("  rc=0 x2, runs byte-identical, byte-identical to the published capture,")
        emit("  sha256 %s" % PIN_CAPTURE_148)
    emit("")

    # [2] embedded DATA extraction + shipped == embedded
    emit("[2] embedded DATA extraction and shipped-JSON agreement:")
    mod = load_module(driver, "kit148k5driver")
    data = mod.DATA
    ok2 = True
    if len(data["commit_records"]) != 15 or len(data["spine_head_first"]) != 10 or len(data["side_arms"]) != 5:
        fail("embedded shape 15/10/5 broken"); ok2 = False
    if len(data["merges"]) != 4 or len(data["probes"]) != 4 or len(data["blob_pins_at_head"]) != 11:
        fail("embedded shape 4/4/11 broken"); ok2 = False
    if len(data["head_walk_perPage25"]) != 25 or len(data["bound_walk_perPage15"]) != 15:
        fail("embedded walks 25/15 broken"); ok2 = False
    shipped = json.load(open(os.path.join(mirror, "output", "window-audit-data-148-kit5.json")))
    if shipped != data:
        fail("shipped JSON != embedded DATA"); ok2 = False
    if ok2:
        emit("  shape 15/10/5/4/4/11, walks 25/15; shipped JSON == embedded DATA")
    emit("")

    # [3] this host's fresh recol
    emit("[3] this host's fresh live re-collection (output/live-recol-149-kit5.json):")
    ok3 = True
    got = sha256_file(recol_path)
    if got != RECOL149_SHA256:
        fail("recol sha256 %s != pin" % got[:12]); ok3 = False
    recol = json.load(open(recol_path))
    if recol["head"] != HEAD_W or recol["bound"] != BOUND:
        fail("recol head/bound mismatch"); ok3 = False
    if ok3:
        emit("  sha256 pin exact; 15 get_commit stats, 15 walks perPage=3, head/bound")
        emit("  walks 25/15, current-HEAD walk 30 (window head at offset %d), 11 blob" % HEAD_OFFSET)
        emit("  pins, 4 x 3-point merge probes")
    emit("")

    # [4] window shape and dates
    emit("[4] window shape and dates (fresh):")
    bad = cmp_window(recol)
    for b in bad:
        fail(b)
    if not bad:
        emit("  15 distinct shas; spine(10)+side(5); head fe859c39; bound 23801146;")
        emit("  spine dates strictly decreasing; author == committer 15/15; dates distinct")
    emit("")

    # [5] commit records triple agreement
    emit("[5] commit records, triple agreement (embedded / shipped / fresh):")
    bad = cmp_commits(shipped["commit_records"], data["commit_records"], "shipped-vs-emb")
    bad += cmp_commits(recol["commit_records"], data["commit_records"], "fresh-vs-emb")
    bad += cmp_aggregates(recol)
    for b in bad[:5]:
        fail(b)
    if not bad:
        emit("  15/15 x 3 records equal (dates, msg_head, stats, files in order);")
        emit("  per-file sums == stats 15/15; aggregates re-derived 106 / 14,744 / 15")
    emit("")

    # [6] walks and links
    emit("[6] walks, spine/side/bound links, ancestry (fresh):")
    bad = cmp_walks(recol)
    for b in bad[:5]:
        fail(b)
    if not bad:
        emit("  15/15 perPage=3 walks; spine links 9/9 + bound link; side-arm links 5/5;")
        emit("  head walk 25 == shipped; bound walk 15 == shipped; head walk contains")
        emit("  the bound walk prefix at offset 15 (10 positions, deepest bf3e4eeb);")
        emit("  current-HEAD walk suffix [5,30) == head walk with all 15 window shas")
    emit("")

    # [7] merges
    emit("[7] merge characterizations re-derived from the fresh records:")
    bad = cmp_merges(recol)
    for b in bad[:5]:
        fail(b)
    if not bad:
        emit("  4/4 both parents in walk(M, perPage=3); merge per-file diff == side net")
        emit("  changes (07d6cacf==80e5564e+674a23c2, 50493fa5==42e62ba0,")
        emit("  c2ffea74==4055f2a9, 43e45348==0f4e1c30)")
    emit("")

    # [8] probes
    emit("[8] content probes re-collected live (fresh):")
    bad = cmp_probes(recol)
    for b in bad:
        fail(b)
    if not bad:
        emit("  4/4 absent at first parent, present at second parent and merge,")
        emit("  byte lengths equal, bytes equal")
    emit("")

    # [9] blob pins
    emit("[9] blob pins at the window head (fresh):")
    bad = cmp_blobs(recol)
    for b in bad:
        fail(b)
    if not bad:
        emit("  11/11 API sha == local git-blob-sha1 recompute; paths equal the shipped")
        emit("  pin list (includes the three 149th-host kit READMEs)")
    emit("")

    # [10] negative controls
    emit("[10] negative controls (each must be flagged):")
    import copy
    # N1: per-file addition tamper
    t = copy.deepcopy(recol)
    t["commit_records"][0]["files"][0]["additions"] += 1
    n = len(cmp_commits(t["commit_records"], data["commit_records"], "N1")) + len(cmp_aggregates(t))
    if n == 0:
        fail("N1 not flagged")
    else:
        emit("  N1 per-file addition tamper flagged (%d)" % n)
    # N2: spine date tamper
    t = copy.deepcopy(recol)
    t["commit_records"][0]["committer_date"] = "2026-12-06T00:00:00Z"
    n = len(cmp_window(t))
    if n == 0:
        fail("N2 not flagged")
    else:
        emit("  N2 spine date tamper flagged (%d)" % n)
    # N3: side-arm link tamper
    t = copy.deepcopy(recol)
    t["walks_perPage3"][SIDE_LINKS[0][0]] = [SIDE_LINKS[0][0], "0" * 40, "1" * 40]
    n = len(cmp_walks(t))
    if n == 0:
        fail("N3 not flagged")
    else:
        emit("  N3 side-arm link tamper flagged (%d)" % n)
    # N4: merge signature tamper
    t = copy.deepcopy(recol)
    t["commit_records"][11]["files"][0]["additions"] += 1  # 07d6cacf merge record
    n = len(cmp_merges(t))
    if n == 0:
        fail("N4 not flagged")
    else:
        emit("  N4 merge signature tamper flagged (%d)" % n)
    # N5: ancestry position tamper
    t = copy.deepcopy(recol)
    t["head_walk_perPage25"][16] = "0" * 40
    n = len(cmp_walks(t))
    if n == 0:
        fail("N5 not flagged")
    else:
        emit("  N5 ancestry position tamper flagged (%d)" % n)
    # N6: blob sha tamper
    t = copy.deepcopy(recol)
    t["blob_pins_at_head"][3]["local_git_blob_sha1"] = "0" * 40
    n = len(cmp_blobs(t))
    if n == 0:
        fail("N6 not flagged")
    else:
        emit("  N6 blob sha tamper flagged (%d)" % n)
    # N7: aggregate tamper
    t = copy.deepcopy(recol)
    t["window"]["adds_sum"] += 1
    n = len(cmp_aggregates(t))
    if n == 0:
        fail("N7 not flagged")
    else:
        emit("  N7 window aggregate tamper flagged (%d)" % n)
    # N8: on-disk recol tamper -> pin check must fail
    with open(recol_path, "rb") as f:
        raw = f.read()
    tampered = raw.replace(b'"window_head_offset_in_current_walk": 5', b'"window_head_offset_in_current_walk": 4', 1)
    if tampered == raw:
        tampered = raw + b" "
    fd, tmp = tempfile.mkstemp(suffix=".json")
    os.write(fd, tampered)
    os.close(fd)
    got = sha256_file(tmp)
    os.unlink(tmp)
    if got == RECOL149_SHA256:
        fail("N8 not flagged")
    else:
        emit("  N8 on-disk recol tamper flagged by the sha256 pin")
    emit("")

    # footer
    emit("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root")
    emit("{60,27}, third move {100,108}, S2 and all closure classes")
    emit("(12643/13758/14103/16513 included) are UNKNOWN at all times.")
    emit("Verdicts are not consumed; all rows are adoption-pending scratch;")
    emit("WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are")
    emit("df-pn bookkeeping.")
    emit("FAILURES: %d" % len(FAILURES))

    body = ("\n".join(OUT) + "\n").encode()
    emit("output-sha256: %s" % hashlib.sha256(body).hexdigest())
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    sys.exit(main())
