#!/usr/bin/env python3
"""n11 148th host kit 1 (audit-only): second-host verification of the
147th host kit 1 (closeout chain structural audit of the window
(2f90acb9, a630ca6c], 139 commits / 746 path-instances / 961-entry
ancestry comparison / 21 kit README blob pins).

Host context: 148th long-term-lane execution, first kit of the
session. Audit-only profile (node + python3 only, no git binary, no
compiler toolchain, GitHub via the connector API). No measurements;
machine-verified arithmetic on published bytes and re-collected
connector facts only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

What the 147th kit 1 claimed (published at 572b55bd, kit dir
research/experiments/n11-closeout-window-structural-audit-one-hundred-forty-seventh-host):
the fixed window (2f90acb9, a630ca6c] has exactly 139 commits
(head a630ca6c, tail cf0a0a17, exclusive bound 2f90acb9), 746
path-instances with addsSum 313245 / delsSum 1760, strictly
non-increasing committer dates with author==committer 139/139, a
linear no-merge first-parent chain (139/139 sha-scoped date-next
adjacency), a 961-entry head-vs-tail ancestry agreement, kit
namespace isolation (83 commits x exactly 1 kit dir, 21 dirs, one
disclosed in-place repair 44740513), 21/21 kit README blob pins, and
negative controls T1-T8 - FAILURES: 0.

This kit provides the second-host coverage:

  [0] payload integrity of the 147th kit 1 (its 4 files incl. the
      session log, sha256 vs its published MANIFEST, live re-hash);
  [1] the 147th verifier re-run unchanged twice from the mirror:
      rc=0 both times, runs byte-identical, byte-identical to the
      published output/structural-audit.txt (md5 304b93df...);
  [2] module-level extraction of the 147th verifier's embedded DATA
      (importlib, zero transcription): shape 139/139/961/21;
  [3] this host's own live re-collection (shipped raw as
      output/live-recol-148.json, sha256-pinned here): head walk
      1300 positions at collection HEAD 451ff71a, tail walk 1100
      positions sha-scoped from cf0a0a17, one get_commit
      detail=stats perPage=100 per window commit (no commit needed
      a second page: max 95 files), one sha-scoped list_commits
      perPage=2 per window commit, 21 kit READMEs fetched at the
      README-publishing commit and at HEAD with local git-blob-sha1
      recomputed from the fetched bytes;
  [4] chain: the 139 window shas appear at head-walk positions
      [9,148) in the exact embedded order; position 148 is the
      bound 2f90acb9; position 8 is 998ed63f (the 147th kit's own
      collection HEAD), position 0 is 451ff71a;
  [5] commit records: 139/139 (sha, committer date, author date,
      stats.additions, stats.deletions, first message line) equal
      and 746/746 path-instances equal in order (status, additions,
      deletions incl. raw nulls, filename);
  [6] parents: 139/139 sha-scoped second entries equal the embedded
      PARENTS (and first entries equal the chain);
  [7] ancestry: head-walk positions [247,1208) (i.e. tail position
      147 + the compared range [100,1061)) equal the embedded
      961-entry ANCESTRY, and the tail walk's positions [100,1061)
      equal it as well; mid-pin 9acfb1d0 at tail position 599;
  [8] blobs: 21/21 (dir, README-publishing commit) equal the
      embedded BLOBS, local git-blob-sha1 equal bc at the
      publishing commit and equal bh at the collection HEAD (no
      kit README changed after the 147th collection);
  [9] negative controls T1-T6 (in-memory tampering of the live
      record: a per-file addition, a chain sha swap, a parent sha,
      an ancestry sha, a blob sha, and an on-disk tamper of the
      shipped recol JSON) - each must be flagged by exactly the
      corresponding comparator / pin check.

Usage:
  python3 verify-147th-kit1-second-host-one-hundred-forty-eighth-host.py \
      <mirror_dir> [<log_file>]

<mirror_dir> is a directory containing the 147th kit's files in
their repo layout (README.md, MANIFEST-sha256, output/,
scripts/). <log_file> defaults to <mirror_dir>/../log.md is not
auto-discovered; pass it explicitly (the 147th session log listed in
its MANIFEST). If <log_file> is omitted, gate [0] reports the log
as not-checked instead of failing (disclosed).

No network access at run time.
"""

import sys, os, json, hashlib, subprocess, importlib.util, tempfile

KIT147_DIR = "research/experiments/n11-closeout-window-structural-audit-one-hundred-forty-seventh-host"
LOG147 = "research/log/2026-12-06-n11-closeout-window-structural-audit-one-hundred-forty-seventh-host.md"

# pins from the 147th kit MANIFEST-sha256 (fetched live from main at 451ff71a)
PIN_README = "11bfcd3cf8fbb4611fb0832c2dea18bd4cc28f8ee30f9a3e35053fee9da66418"
PIN_OUTPUT = "dbb29eda88c69f0a25ffc690a3e33fbaac4f3ca49f7eaa9d809d296290bb61c2"
PIN_SCRIPT = "a3ebe9a99464517f5244c67b63212825c70addaf6953e62100919872fb6993c0"
PIN_LOG = "2f5231126a0b11485efdcb0dcf9abce234cd40f02669f84b7aec2879f314787a"
PIN_MANIFEST = "9576eff2c6331d18c3221caf1510074c2e10a7c6df9b4f225d3d3f74916ebbfb"
PUB_OUT_MD5 = "304b93df599b8cac409e61a5b9db96a3"
PUB_OUT_LINES = 48

# this kit's own shipped live collection
RECOL_SHA256 = "f786e846200a1f5714610ed84aa733b2b38c3ad51e8b47f336f72e885b192915"
COLLECTION_HEAD = "451ff71a3c75e5faaf1edbc57e725823b0846785"
K147_HEAD = "998ed63f21e2eb4d60e57ac68a61ea85dd81ccb0"  # the 147th kit's collection HEAD
K = 9                # window head position in this host's head walk
HEAD_WALK_LEN = 1300
TAIL_WALK_LEN = 1100
BOUND = "2f90acb9696118045b0cd855918d07629805bc65"
W_HEAD = "a630ca6c5099350e6f956f71f0eeaf9838c60a0d"
W_TAIL = "cf0a0a178d06d61286057555042692389ed358e6"
MIDPIN = "9acfb1d0"  # tail position 599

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


def md5_bytes(b):
    return hashlib.md5(b).hexdigest()


def git_blob_sha1_bytes(data):
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(data))
    h.update(data)
    return h.hexdigest()


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------- comparators (shared by gates [4]-[8] and controls T1-T5) ----------

def cmp_chain(recol, data):
    """returns list of mismatch descriptions"""
    bad = []
    hw = recol["head_walk"]
    chain = [c["sha"] for c in data["COMMITS"]]
    if len(hw) != HEAD_WALK_LEN:
        bad.append("head_walk len %d != %d" % (len(hw), HEAD_WALK_LEN))
    if hw[0] != COLLECTION_HEAD:
        bad.append("head_walk[0] != collection HEAD")
    if hw[K - 1] != K147_HEAD:
        bad.append("head_walk[K-1] != 998ed63f")
    window = hw[K:K + 139]
    if window != chain:
        for i, (a, b) in enumerate(zip(window, chain)):
            if a != b:
                bad.append("chain pos %d: %s != %s" % (i, a[:8], b[:8]))
                break
        if len(window) != 139:
            bad.append("window len %d != 139" % len(window))
    if hw[K + 139] != BOUND:
        bad.append("head_walk[K+139] != bound")
    return bad


def cmp_commits(recol, data):
    bad = []
    live = recol["commits"]
    emb = data["COMMITS"]
    if len(live) != 139 or len(emb) != 139:
        bad.append("commit count %d/%d != 139" % (len(live), len(emb)))
        return bad
    npaths = 0
    for i, (L, E) in enumerate(zip(live, emb)):
        for field in ("sha", "cd", "ad", "sa", "sd", "m"):
            if L[field] != E[field]:
                bad.append("commit %d field %s: %r != %r" % (i, field, L[field], E[field]))
        if L["files"] != E["files"]:
            bad.append("commit %d files differ" % i)
        npaths += len(L["files"])
    if npaths != 746:
        bad.append("path-instances %d != 746" % npaths)
    return bad


def cmp_parents(recol, data):
    bad = []
    chain = [c["sha"] for c in data["COMMITS"]]
    for rec in recol["parents"]:
        i = rec["i"]
        if i < 0 or i >= 139:
            bad.append("parent index %d out of range" % i)
            continue
        if rec["scoped"][0] != chain[i]:
            bad.append("parent %d scoped[0] != chain" % i)
        if rec["scoped"][1] != data["PARENTS"][i]:
            bad.append("parent %d scoped[1] != PARENTS" % i)
    if len(recol["parents"]) != 139:
        bad.append("parent count %d != 139" % len(recol["parents"]))
    return bad


def cmp_ancestry(recol, data):
    bad = []
    hw, tw = recol["head_walk"], recol["tail_walk"]
    anc = data["ANCESTRY"]
    if len(tw) != TAIL_WALK_LEN:
        bad.append("tail_walk len %d != %d" % (len(tw), TAIL_WALK_LEN))
    if tw[0] != W_TAIL:
        bad.append("tail_walk[0] != window tail")
    head_side = hw[247:1208]
    tail_side = tw[100:1061]
    if head_side != anc:
        bad.append("head-side ancestry mismatch (%d entries)" % len(head_side))
    if tail_side != anc:
        bad.append("tail-side ancestry mismatch (%d entries)" % len(tail_side))
    if not tw[599].startswith(MIDPIN):
        bad.append("mid-pin tail[599] %s != 9acfb1d0..." % tw[599][:8])
    return bad


def cmp_blobs(recol, data):
    bad = []
    emb = data["BLOBS"]
    live = recol["blobs"]
    if len(live) != 21 or len(emb) != 21:
        bad.append("blob count %d/%d != 21" % (len(live), len(emb)))
        return bad
    for i, (L, E) in enumerate(zip(live, emb)):
        if L["d"] != E["d"] or L["rc"] != E["rc"]:
            bad.append("blob %d (d,rc) differ" % i)
        if L["rc_blob_sha1_live"] != E["bc"]:
            bad.append("blob %d rc sha1 %s != bc %s" % (i, L["rc_blob_sha1_live"][:8], E["bc"][:8]))
        if L["head_blob_sha1_live"] != E["bh"]:
            bad.append("blob %d head sha1 %s != bh %s" % (i, L["head_blob_sha1_live"][:8], E["bh"][:8]))
    return bad


def main():
    if len(sys.argv) < 2:
        print("usage: verify-147th-kit1-second-host-one-hundred-forty-eighth-host.py <mirror_dir> [<log_file>]")
        return 2
    mirror = sys.argv[1]
    logpath = sys.argv[2] if len(sys.argv) > 2 else None
    here = os.path.dirname(os.path.abspath(__file__))
    recol_path = os.path.join(here, "..", "output", "live-recol-148.json")
    recol_path = os.path.normpath(recol_path)

    emit("n11 148th host kit 1: second-host verification of the 147th kit 1")
    emit("closeout chain audit window (2f90acb9, a630ca6c] - live re-collection at HEAD " + COLLECTION_HEAD[:8])
    emit("audit-only; no measurements; verdicts not consumed")
    emit("")

    # [0] payload integrity
    emit("[0] payload integrity of the 147th kit 1 (4 files + session log):")
    m = {
        "README.md": PIN_README,
        "output/structural-audit.txt": PIN_OUTPUT,
        "scripts/closeout-window-structural-audit-one-hundred-forty-seventh-host.py": PIN_SCRIPT,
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
        if got != PIN_MANIFEST:
            fail("MANIFEST sha256 %s != pin" % got[:12]); ok0 = False
        entries = {}
        for line in open(mp).read().strip().split("\n"):
            parts = line.split(" ", 1)
            if len(parts) == 2:
                entries[parts[1].strip()] = parts[0].strip()
        for rel, pin in m.items():
            full = KIT147_DIR + "/" + rel
            if entries.get(full) != pin:
                fail("MANIFEST entry mismatch for " + rel); ok0 = False
        if len(entries) != 4:
            fail("MANIFEST has %d entries != 4" % len(entries)); ok0 = False
    if logpath is None:
        emit("  session log: not provided -> not checked (disclosed)")
    elif not os.path.isfile(logpath):
        fail("log file missing: " + logpath); ok0 = False
    else:
        got = sha256_file(logpath)
        if got != PIN_LOG:
            fail("log sha256 %s != pin" % got[:12]); ok0 = False
    if ok0:
        emit("  4/4 kit files + MANIFEST (+ log when provided) sha256-exact vs pins")
    emit("")

    # [1] verifier re-run twice
    emit("[1] 147th verifier re-run unchanged (x2) from the mirror:")
    script = os.path.join(mirror, "scripts", "closeout-window-structural-audit-one-hundred-forty-seventh-host.py")
    pub_out = os.path.join(mirror, "output", "structural-audit.txt")
    runs = []
    ok1 = True
    for r in (1, 2):
        proc = subprocess.run([sys.executable, script], capture_output=True)
        if proc.returncode != 0:
            fail("verifier run %d rc=%d" % (r, proc.returncode)); ok1 = False
        runs.append(proc.stdout)
    if len(runs) == 2 and runs[0] != runs[1]:
        fail("run1 != run2 (not deterministic on this host)"); ok1 = False
    if len(runs) == 2:
        md = md5_bytes(runs[0])
        if md != PUB_OUT_MD5:
            fail("run md5 %s != published %s" % (md, PUB_OUT_MD5)); ok1 = False
        nlines = runs[0].decode().rstrip("\n").count("\n") + 1
        if nlines != PUB_OUT_LINES:
            fail("run lines %d != %d" % (nlines, PUB_OUT_LINES)); ok1 = False
        if runs[0] != open(pub_out, "rb").read():
            fail("run != published output bytes"); ok1 = False
    if ok1:
        emit("  rc=0 x2, runs byte-identical, byte-identical to published output,")
        emit("  md5 %s, %d lines" % (PUB_OUT_MD5, PUB_OUT_LINES))
    emit("")

    # [2] module extraction
    emit("[2] embedded DATA extraction (importlib, zero transcription):")
    mod = load_module(script, "kit147verifier")
    data = mod.DATA
    ok2 = True
    if len(data["COMMITS"]) != 139:
        fail("COMMITS %d != 139" % len(data["COMMITS"])); ok2 = False
    if len(data["PARENTS"]) != 139:
        fail("PARENTS %d != 139" % len(data["PARENTS"])); ok2 = False
    if len(data["ANCESTRY"]) != 961:
        fail("ANCESTRY %d != 961" % len(data["ANCESTRY"])); ok2 = False
    if len(data["BLOBS"]) != 21:
        fail("BLOBS %d != 21" % len(data["BLOBS"])); ok2 = False
    if ok2:
        emit("  COMMITS 139 / PARENTS 139 / ANCESTRY 961 / BLOBS 21")
    emit("")

    # [3] shipped live recol
    emit("[3] shipped live re-collection (output/live-recol-148.json):")
    ok3 = True
    got = sha256_file(recol_path)
    if got != RECOL_SHA256:
        fail("recol sha256 %s != pin" % got[:12]); ok3 = False
    recol = json.load(open(recol_path))
    if recol["collection_head"] != COLLECTION_HEAD:
        fail("recol collection_head mismatch"); ok3 = False
    if recol["k"] != K:
        fail("recol k mismatch"); ok3 = False
    if ok3:
        emit("  sha256 pin exact; collection HEAD %s; window head at position %d" % (COLLECTION_HEAD[:8], K))
        emit("  head walk %d positions, tail walk %d positions, 139 get_commit stats,"
             % (len(recol["head_walk"]), len(recol["tail_walk"])))
        emit("  139 sha-scoped parents, 21 READMEs x 2 refs with local git-blob-sha1")
    emit("")

    # [4] chain
    emit("[4] chain vs embedded COMMITS order:")
    bad = cmp_chain(recol, data)
    for b in bad:
        fail(b)
    if not bad:
        emit("  139/139 window shas in exact order at head-walk positions [%d,%d)," % (K, K + 139))
        emit("  bound 2f90acb9 at position %d, 998ed63f at position %d, HEAD %s at 0"
             % (K + 139, K - 1, COLLECTION_HEAD[:8]))
    emit("")

    # [5] commit records
    emit("[5] commit records vs embedded COMMITS:")
    bad = cmp_commits(recol, data)
    for b in bad[:5]:
        fail(b)
    if len(bad) > 5:
        fail("... and %d more" % (len(bad) - 5))
    if not bad:
        emit("  139/139 (sha, cd, ad, sa, sd, message-line) equal; 746/746 path-instances")
        emit("  equal in order incl. raw-null deletions/additions")
    emit("")

    # [6] parents
    emit("[6] sha-scoped parents vs embedded PARENTS:")
    bad = cmp_parents(recol, data)
    for b in bad[:5]:
        fail(b)
    if not bad:
        emit("  139/139 scoped[0]==chain, scoped[1]==PARENTS (linear no-merge chain)")
    emit("")

    # [7] ancestry
    emit("[7] ancestry vs embedded 961-entry ANCESTRY:")
    bad = cmp_ancestry(recol, data)
    for b in bad[:5]:
        fail(b)
    if not bad:
        emit("  head-side positions [247,1208) equal 961/961;")
        emit("  tail-side positions [100,1061) equal 961/961; mid-pin 9acfb1d0 at tail[599]")
    emit("")

    # [8] blobs
    emit("[8] kit README blobs vs embedded BLOBS:")
    bad = cmp_blobs(recol, data)
    for b in bad[:5]:
        fail(b)
    if not bad:
        emit("  21/21 (dir, publishing commit) equal; local git-blob-sha1 == bc at the")
        emit("  publishing commit and == bh at collection HEAD (no README changed after")
        emit("  the 147th collection)")
    emit("")

    # [9] negative controls
    emit("[9] negative controls (each must be flagged):")
    import copy
    # T1: per-file addition tamper
    t = copy.deepcopy(recol)
    t["commits"][0]["files"][0][1] = (t["commits"][0]["files"][0][1] or 0) + 1
    n = len(cmp_commits(t, data))
    if n == 0:
        fail("T1 not flagged")
    else:
        emit("  T1 per-file addition tamper flagged (%d mismatches)" % n)
    # T2: chain sha swap
    t = copy.deepcopy(recol)
    t["head_walk"][K], t["head_walk"][K + 1] = t["head_walk"][K + 1], t["head_walk"][K]
    n = len(cmp_chain(t, data))
    if n == 0:
        fail("T2 not flagged")
    else:
        emit("  T2 chain sha swap flagged (%d)" % n)
    # T3: parent tamper
    t = copy.deepcopy(recol)
    t["parents"][5]["scoped"][1] = "0" * 40
    n = len(cmp_parents(t, data))
    if n == 0:
        fail("T3 not flagged")
    else:
        emit("  T3 parent sha tamper flagged (%d)" % n)
    # T4: ancestry tamper
    t = copy.deepcopy(recol)
    t["head_walk"][500] = "0" * 40
    n = len(cmp_ancestry(t, data))
    if n == 0:
        fail("T4 not flagged")
    else:
        emit("  T4 ancestry sha tamper flagged (%d)" % n)
    # T5: blob tamper
    t = copy.deepcopy(recol)
    t["blobs"][3]["rc_blob_sha1_live"] = "0" * 40
    n = len(cmp_blobs(t, data))
    if n == 0:
        fail("T5 not flagged")
    else:
        emit("  T5 blob sha tamper flagged (%d)" % n)
    # T6: on-disk recol tamper -> pin check must fail
    with open(recol_path, "rb") as f:
        raw = f.read()
    tampered = raw.replace(b'"k":9', b'"k":8', 1)
    if tampered == raw:
        tampered = raw + b" "
    fd, tmp = tempfile.mkstemp(suffix=".json")
    os.write(fd, tampered)
    os.close(fd)
    got = sha256_file(tmp)
    os.unlink(tmp)
    if got == RECOL_SHA256:
        fail("T6 not flagged")
    else:
        emit("  T6 on-disk recol tamper flagged by the sha256 pin")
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
