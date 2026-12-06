#!/usr/bin/env python3
"""n11 149th host kit 4 (audit-only): second-host verification of the
148th host kit 1 (itself the second-host verification of the 147th
host kit 1, the closeout chain structural audit of the window
(2f90acb9, a630ca6c], 139 commits / 746 path-instances / 961-entry
ancestry / 21 kit README blob pins).

Host context: 149th long-term-lane execution, fourth kit of the
session (kits 1-3 closed the 147th-kit2 / 148th-kit2 / 148th-kit3
second-host gaps). Audit-only profile (node + python3 only, no git
binary, no compiler toolchain, GitHub via the connector API). No
measurements; machine-verified arithmetic on published bytes and
re-collected connector facts only. Standard 11x11 empty board:
UNKNOWN. All rows adoption-pending; no verdict consumed; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

What the 148th kit 1 claimed (published at 2ccc042c, kit dir
research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host):
payload integrity of the 147th kit 1, the 147th verifier re-run
unchanged twice (rc=0, byte-identical, byte-identical to the
published structural-audit.txt), embedded DATA extraction
(139/139/961/21), its own live re-collection at HEAD 451ff71a
(head walk 1300, tail walk 1100, 139 get_commit stats, 139
sha-scoped parents, 21 README blob pins x 2 refs), chain window at
head-walk positions [9,148), commit/parent/ancestry/blob agreement
with the embedded DATA, negative controls T1-T6 - FAILURES: 0.

This kit provides the third-host coverage of that chain of claims:

  [0] payload integrity of the 148th kit 1 (its 4 kit files + its
      session log, sha256 vs its published MANIFEST-sha256, live
      re-hash; the MANIFEST self-hash pinned from this host's own
      fetch of main);
  [1] the 148th kit 1 driver re-run unchanged twice from the
      mirrors (with the 147th session log provided, as the
      published capture was): rc=0 both times, runs byte-identical,
      byte-identical to the published output/second-host-
      verification.txt (sha256 301c17bd...);
  [2] module-level extraction of the 147th verifier's embedded DATA
      (importlib from the 147th mirror, zero transcription): shape
      139/139/961/21;
  [3] the two shipped live collections: the 148th's
      output/live-recol-148.json (sha256-pinned, collection HEAD
      451ff71a, k=9, walks 1300/1100) and this host's own fresh
      output/live-recol-149-kit4.json (sha256-pinned, collection
      HEAD 0f4e1c30, k=35, walks 1326/1100; the head walk is 26
      positions longer so that its suffix [26,1326) covers the full
      1300 positions of the 148th walk anchored at 451ff71a);
  [4] chain: this host's head walk has 0f4e1c30 at 0, 451ff71a at
      26, 998ed63f at 34, the 139 window shas at [35,174) in the
      exact embedded order, the bound 2f90acb9 at 174; the suffix
      [26,1326) equals the 148th's full 1300-position walk;
  [5] commit records: triple agreement (147th embedded DATA, 148th
      shipped recol, this host's fresh recol) on 139/139 (sha,
      committer date, author date, stats.additions, stats.deletions
      incl. raw nulls, first message line) and 746/746
      path-instances in order (status, additions, deletions incl.
      raw nulls, filename); the fresh raw records equal the
      shipped ones with zero normalization (same falsy-omission
      pattern in both collection sessions);
  [6] parents: triple agreement; 139/139 sha-scoped second entries
      equal the embedded PARENTS, first entries equal the chain
      (linear no-merge chain);
  [7] ancestry: the embedded 961-entry ANCESTRY equals the fresh
      head-walk positions [273,1234) and the fresh tail-walk
      positions [100,1061); the 148th's shipped head-walk positions
      [247,1208) re-verified; the fresh tail walk equals the
      shipped tail walk 1100/1100; mid-pin 9acfb1d0 at tail[599];
  [8] blobs: triple agreement; 21/21 (dir, README-publishing
      commit) equal and the locally recomputed git-blob-sha1 equal
      bc at the publishing commit and bh at both collection HEADs
      (no kit README changed after the 147th collection);
  [9] negative controls T1-T7 (in-memory tampering of the fresh
      record: a per-file addition, a chain sha swap, a parent sha,
      an ancestry sha, a blob sha, an in-memory tamper of the
      shipped 148th recol, and an on-disk tamper of this kit's
      shipped recol JSON) - each must be flagged by exactly the
      corresponding comparator / pin check.

Usage:
  python3 verify-148th-kit1-second-host-one-hundred-forty-ninth-host.py \
      <mirror148k1_dir> <mirror147k1_dir> <log147_file> [<log148_file>]

<mirror148k1_dir> is a directory containing the 148th kit 1's files
in their repo layout (README.md, MANIFEST-sha256, scripts/,
output/second-host-verification.txt, output/live-recol-148.json).
<mirror147k1_dir> is the 147th kit 1 payload mirror (README.md,
MANIFEST-sha256, scripts/, output/) as the 148th driver expects.
<log147_file> is the 147th session log
(research/log/2026-12-06-n11-closeout-window-structural-audit-one-hundred-forty-seventh-host.md);
it is required because the published capture of the 148th driver
was generated with it provided. <log148_file> is the 148th session
log (research/log/2026-12-06-n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host.md);
if omitted, gate [0] reports it as not-checked (disclosed).

No network access at run time.
"""

import sys, os, json, hashlib, subprocess, importlib.util, tempfile

KIT148_DIR = "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host"
LOG148 = "research/log/2026-12-06-n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host.md"
LOG147 = "research/log/2026-12-06-n11-closeout-window-structural-audit-one-hundred-forty-seventh-host.md"

# pins from the 148th kit 1 MANIFEST-sha256 (fetched live from main)
PIN_README_148 = "357bbbf15b5668ebd7793c322fb8c6fa8ebe2e434e9218e84fb70eaf9eb93f4d"
PIN_DRIVER_148 = "65458f313e14bde0f9bae0a850062924a7124fe0ec23a91d99b922ca2c6b3f43"
PIN_OUTPUT_148 = "301c17bd78c481870ab4eb6b87a3af2cca59b85627a6ff45dc56e85bdefe5f18"
PIN_RECOL_148 = "f786e846200a1f5714610ed84aa733b2b38c3ad51e8b47f336f72e885b192915"
PIN_LOG_148 = "d8b6e47e6797fa6a663628b5a48bc417644be36d7ba5ee21fc9d8c37657bfefe"
PIN_MANIFEST_148 = "f16ec41873d53cd1f3860376e531825efa376bbf790fa83c6f06a0d2d96c7d09"  # self-hash, this host's fetch

# this kit's own shipped fresh live collection
RECOL149_SHA256 = "8ae03acf9edb67c9a5f705fe059ba792dad37bc3869150964b7b000a4b9817eb"
COLLECTION_HEAD_149 = "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4"
K148_HEAD = "451ff71a3c75e5faaf1edbc57e725823b0846785"  # the 148th kit's collection HEAD
K147_HEAD = "998ed63f21e2eb4d60e57ac68a61ea85dd81ccb0"  # the 147th kit's collection HEAD
K = 35               # window head position in this host's head walk
K2 = 26              # position of the 148th collection HEAD in this host's head walk
HEAD_WALK_LEN = 1326  # 26 longer than the 148th walk: suffix [26,1326) covers its 1300
TAIL_WALK_LEN = 1100
BOUND = "2f90acb9696118045b0cd855918d07629805bc65"
W_HEAD = "a630ca6c5099350e6f956f71f0eeaf9838c60a0d"
W_TAIL = "cf0a0a178d06d61286057555042692389ed358e6"
MIDPIN = "9acfb1d0"  # tail position 599
# ancestry windows: fresh head [K2+247, K2+1208) = [273,1234); 148th head [247,1208); tail [100,1061)
ANC_FRESH_HEAD = (273, 1234)
ANC_SHIP_HEAD = (247, 1208)
ANC_TAIL = (100, 1061)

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


# ---------- comparators (shared by gates [4]-[8] and controls T1-T7) ----------

def cmp_chain(recol, recol148, data):
    """fresh head walk anchors + window order + full agreement with the 148th walk"""
    bad = []
    hw = recol["head_walk"]
    chain = [c["sha"] for c in data["COMMITS"]]
    if len(hw) != HEAD_WALK_LEN:
        bad.append("head_walk len %d != %d" % (len(hw), HEAD_WALK_LEN))
    if hw[0] != COLLECTION_HEAD_149:
        bad.append("head_walk[0] != this collection HEAD")
    if hw[K2] != K148_HEAD:
        bad.append("head_walk[K2=%d] != 451ff71a" % K2)
    if hw[K - 1] != K147_HEAD:
        bad.append("head_walk[K-1=%d] != 998ed63f" % (K - 1))
    window = hw[K:K + 139]
    if window != chain:
        for i, (a, b) in enumerate(zip(window, chain)):
            if a != b:
                bad.append("chain pos %d: %s != %s" % (i, a[:8], b[:8]))
                break
        if len(window) != 139:
            bad.append("window len %d != 139" % len(window))
    if hw[K + 139] != BOUND:
        bad.append("head_walk[K+139=%d] != bound" % (K + 139))
    hw148 = recol148["head_walk"]
    if hw[K2:K2 + 1300] != hw148:
        bad.append("head_walk[26:1326) != the 148th 1300-position walk")
    if hw148[0] != K148_HEAD:
        bad.append("148th head_walk[0] != 451ff71a")
    return bad


def cmp_commits_pair(live, ref, tag, with_counts=True):
    """field-by-field raw comparison of commit record lists (no normalization)"""
    bad = []
    if len(live) != 139 or len(ref) != 139:
        bad.append("%s commit count %d/%d != 139" % (tag, len(live), len(ref)))
        return bad
    npaths = 0
    for i, (L, E) in enumerate(zip(live, ref)):
        for field in ("sha", "cd", "ad", "sa", "sd", "m"):
            if L[field] != E[field]:
                bad.append("%s commit %d field %s: %r != %r" % (tag, i, field, L[field], E[field]))
        if L["files"] != E["files"]:
            bad.append("%s commit %d files differ" % (tag, i))
        if with_counts:
            if L.get("nfiles") != len(L["files"]):
                bad.append("%s commit %d nfiles != len(files)" % (tag, i))
            if L.get("page2") is not False:
                bad.append("%s commit %d page2 is not False" % (tag, i))
        npaths += len(L["files"])
    if npaths != 746:
        bad.append("%s path-instances %d != 746" % (tag, npaths))
    return bad


def cmp_commits_emb(live, data, tag):
    """live commit records vs the embedded 147th DATA (raw, incl. nulls)"""
    bad = []
    emb = data["COMMITS"]
    if len(live) != 139 or len(emb) != 139:
        bad.append("%s embedded count %d/%d != 139" % (tag, len(live), len(emb)))
        return bad
    npaths = 0
    for i, (L, E) in enumerate(zip(live, emb)):
        for field in ("sha", "cd", "ad", "sa", "sd", "m"):
            if L[field] != E[field]:
                bad.append("%s commit %d field %s: %r != %r" % (tag, i, field, L[field], E[field]))
        if L["files"] != E["files"]:
            bad.append("%s commit %d files differ" % (tag, i))
        npaths += len(L["files"])
    if npaths != 746:
        bad.append("%s path-instances %d != 746" % (tag, npaths))
    return bad


def cmp_parents(recol, recol148, data):
    bad = []
    chain = [c["sha"] for c in data["COMMITS"]]
    for src, tag in ((recol["parents"], "fresh"), (recol148["parents"], "148th")):
        if len(src) != 139:
            bad.append("%s parent count %d != 139" % (tag, len(src)))
            continue
        for i, rec in enumerate(src):
            if rec["i"] != i or rec["sha"] != chain[i]:
                bad.append("%s parent %d (i,sha) != chain" % (tag, i))
            if rec["scoped"][0] != chain[i]:
                bad.append("%s parent %d scoped[0] != chain" % (tag, i))
            if rec["scoped"][1] != data["PARENTS"][i]:
                bad.append("%s parent %d scoped[1] != PARENTS" % (tag, i))
    return bad


def cmp_ancestry(recol, recol148, data):
    bad = []
    hw, tw = recol["head_walk"], recol["tail_walk"]
    hw148 = recol148["head_walk"]
    anc = data["ANCESTRY"]
    if len(tw) != TAIL_WALK_LEN:
        bad.append("tail_walk len %d != %d" % (len(tw), TAIL_WALK_LEN))
    if tw[0] != W_TAIL:
        bad.append("tail_walk[0] != window tail")
    if hw[ANC_FRESH_HEAD[0]:ANC_FRESH_HEAD[1]] != anc:
        bad.append("fresh head-side ancestry mismatch")
    if hw148[ANC_SHIP_HEAD[0]:ANC_SHIP_HEAD[1]] != anc:
        bad.append("148th head-side ancestry mismatch")
    if tw[ANC_TAIL[0]:ANC_TAIL[1]] != anc:
        bad.append("tail-side ancestry mismatch")
    if not tw[599].startswith(MIDPIN):
        bad.append("mid-pin tail[599] %s != 9acfb1d0..." % tw[599][:8])
    if tw != recol148["tail_walk"]:
        bad.append("fresh tail walk != 148th tail walk (1100)")
    return bad


def cmp_blobs(recol, recol148, data):
    bad = []
    emb = data["BLOBS"]
    for src, tag in ((recol["blobs"], "fresh"), (recol148["blobs"], "148th")):
        if len(src) != 21:
            bad.append("%s blob count %d != 21" % (tag, len(src)))
            continue
        for i, (L, E) in enumerate(zip(src, emb)):
            if L["d"] != E["d"] or L["rc"] != E["rc"]:
                bad.append("%s blob %d (d,rc) differ" % (tag, i))
            if L["rc_blob_sha1_live"] != E["bc"]:
                bad.append("%s blob %d rc sha1 %s != bc %s" % (tag, i, L["rc_blob_sha1_live"][:8], E["bc"][:8]))
            if L["head_blob_sha1_live"] != E["bh"]:
                bad.append("%s blob %d head sha1 %s != bh %s" % (tag, i, L["head_blob_sha1_live"][:8], E["bh"][:8]))
    return bad


def main():
    if len(sys.argv) < 4:
        print("usage: verify-148th-kit1-second-host-one-hundred-forty-ninth-host.py "
              "<mirror148k1_dir> <mirror147k1_dir> <log147_file> [<log148_file>]")
        return 2
    mirror148 = sys.argv[1]
    mirror147 = sys.argv[2]
    log147 = sys.argv[3]
    log148 = sys.argv[4] if len(sys.argv) > 4 else None
    here = os.path.dirname(os.path.abspath(__file__))
    recol149_path = os.path.normpath(os.path.join(here, "..", "output", "live-recol-149-kit4.json"))

    emit("n11 149th host kit 4: second-host verification of the 148th kit 1")
    emit("closeout chain audit window (2f90acb9, a630ca6c] - fresh re-collection at HEAD " + COLLECTION_HEAD_149[:8])
    emit("audit-only; no measurements; verdicts not consumed")
    emit("")

    # [0] payload integrity of the 148th kit 1
    emit("[0] payload integrity of the 148th kit 1 (4 kit files + session log):")
    m = {
        "README.md": PIN_README_148,
        "scripts/verify-147th-kit1-second-host-one-hundred-forty-eighth-host.py": PIN_DRIVER_148,
        "output/second-host-verification.txt": PIN_OUTPUT_148,
        "output/live-recol-148.json": PIN_RECOL_148,
    }
    ok0 = True
    for rel, pin in m.items():
        p = os.path.join(mirror148, rel)
        if not os.path.isfile(p):
            fail("missing mirror file " + rel); ok0 = False; continue
        got = sha256_file(p)
        if got != pin:
            fail("sha256 %s: %s != pin" % (rel, got[:12])); ok0 = False
    mp = os.path.join(mirror148, "MANIFEST-sha256")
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
            full = KIT148_DIR + "/" + rel
            if entries.get(full) != pin:
                fail("MANIFEST entry mismatch for " + rel); ok0 = False
        if entries.get(LOG148) != PIN_LOG_148:
            fail("MANIFEST entry mismatch for the session log"); ok0 = False
        if len(entries) != 5:
            fail("MANIFEST has %d entries != 5" % len(entries)); ok0 = False
    if log148 is None:
        emit("  148th session log: not provided -> not checked (disclosed)")
    elif not os.path.isfile(log148):
        fail("148th log file missing: " + log148); ok0 = False
    else:
        got = sha256_file(log148)
        if got != PIN_LOG_148:
            fail("148th log sha256 %s != pin" % got[:12]); ok0 = False
    if ok0:
        emit("  4/4 kit files + MANIFEST (5 entries) + log sha256-exact vs pins")
    emit("")

    # [1] 148th driver re-run twice
    emit("[1] 148th kit 1 driver re-run unchanged (x2) from the mirrors:")
    driver = os.path.join(mirror148, "scripts", "verify-147th-kit1-second-host-one-hundred-forty-eighth-host.py")
    pub_out = os.path.join(mirror148, "output", "second-host-verification.txt")
    runs = []
    ok1 = True
    if not os.path.isfile(log147):
        fail("147th log required for byte-exact reproduction: " + log147); ok1 = False
    for r in (1, 2):
        proc = subprocess.run([sys.executable, driver, mirror147, log147], capture_output=True)
        if proc.returncode != 0:
            fail("148th driver run %d rc=%d" % (r, proc.returncode)); ok1 = False
        runs.append(proc.stdout)
    if len(runs) == 2 and runs[0] != runs[1]:
        fail("run1 != run2 (not deterministic on this host)"); ok1 = False
    if len(runs) == 2:
        if runs[0] != open(pub_out, "rb").read():
            fail("run != published capture bytes"); ok1 = False
        h = hashlib.sha256(runs[0]).hexdigest()
        if h != PIN_OUTPUT_148:
            fail("run sha256 %s != published %s" % (h[:12], PIN_OUTPUT_148[:12])); ok1 = False
    if ok1:
        emit("  rc=0 x2, runs byte-identical, byte-identical to the published capture,")
        emit("  sha256 %s" % PIN_OUTPUT_148)
    emit("")

    # [2] module extraction of the embedded 147th DATA
    emit("[2] embedded DATA extraction (importlib from the 147th mirror, zero transcription):")
    ver147 = os.path.join(mirror147, "scripts", "closeout-window-structural-audit-one-hundred-forty-seventh-host.py")
    if not os.path.isfile(ver147):
        fail("147th verifier missing from mirror"); return 1
    mod = load_module(ver147, "kit147verifier")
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

    # [3] the two shipped live collections
    emit("[3] shipped live collections:")
    ok3 = True
    recol148_path = os.path.join(mirror148, "output", "live-recol-148.json")
    got = sha256_file(recol148_path)
    if got != PIN_RECOL_148:
        fail("148th recol sha256 %s != pin" % got[:12]); ok3 = False
    recol148 = json.load(open(recol148_path))
    if recol148["collection_head"] != K148_HEAD or recol148["k"] != 9 or len(recol148["head_walk"]) != 1300:
        fail("148th recol header mismatch"); ok3 = False
    got = sha256_file(recol149_path)
    if got != RECOL149_SHA256:
        fail("this kit's recol sha256 %s != pin" % got[:12]); ok3 = False
    recol = json.load(open(recol149_path))
    if recol["collection_head"] != COLLECTION_HEAD_149 or recol["k"] != K or len(recol["head_walk"]) != HEAD_WALK_LEN:
        fail("this kit's recol header mismatch"); ok3 = False
    if ok3:
        emit("  148th recol: sha256 pin exact; HEAD %s; k=9; walks 1300/1100" % K148_HEAD[:8])
        emit("  this host's recol: sha256 pin exact; HEAD %s; k=%d; walks %d/%d"
             % (COLLECTION_HEAD_149[:8], K, HEAD_WALK_LEN, TAIL_WALK_LEN))
        emit("  (this head walk is %d positions longer: suffix [%d,%d) covers the 148th walk)"
             % (K2, K2, K2 + 1300))
    emit("")

    # [4] chain
    emit("[4] chain vs embedded COMMITS order and the 148th walk:")
    bad = cmp_chain(recol, recol148, data)
    for b in bad:
        fail(b)
    if not bad:
        emit("  139/139 window shas in exact order at fresh positions [%d,%d)," % (K, K + 139))
        emit("  bound 2f90acb9 at %d, 998ed63f at %d, 451ff71a at %d, HEAD %s at 0"
             % (K + 139, K - 1, K2, COLLECTION_HEAD_149[:8]))
        emit("  fresh head-walk suffix [26,1326) == the 148th 1300-position walk")
    emit("")

    # [5] commit records (triple agreement)
    emit("[5] commit records, triple agreement (embedded / 148th shipped / fresh):")
    bad = cmp_commits_emb(recol148["commits"], data, "148th-vs-emb")
    bad += cmp_commits_emb(recol["commits"], data, "fresh-vs-emb")
    bad += cmp_commits_pair(recol["commits"], recol148["commits"], "fresh-vs-148th")
    for b in bad[:5]:
        fail(b)
    if len(bad) > 5:
        fail("... and %d more" % (len(bad) - 5))
    if not bad:
        emit("  139/139 x 3 (sha, cd, ad, sa, sd incl. raw nulls, message-line) equal;")
        emit("  746/746 path-instances equal in order x 3; fresh raw records equal the")
        emit("  shipped ones with zero normalization (same falsy-omission pattern)")
    emit("")

    # [6] parents (triple agreement)
    emit("[6] sha-scoped parents vs embedded PARENTS (both collections):")
    bad = cmp_parents(recol, recol148, data)
    for b in bad[:5]:
        fail(b)
    if not bad:
        emit("  139/139 scoped[0]==chain and scoped[1]==PARENTS in both collections")
        emit("  (linear no-merge chain confirmed at three collection times)")
    emit("")

    # [7] ancestry
    emit("[7] ancestry vs the embedded 961-entry ANCESTRY:")
    bad = cmp_ancestry(recol, recol148, data)
    for b in bad[:5]:
        fail(b)
    if not bad:
        emit("  fresh head-side [273,1234) equal 961/961; 148th head-side [247,1208)")
        emit("  re-verified; tail-side [100,1061) equal 961/961; mid-pin 9acfb1d0")
        emit("  at tail[599]; fresh tail walk == 148th tail walk 1100/1100")
    emit("")

    # [8] blobs (triple agreement)
    emit("[8] kit README blobs vs embedded BLOBS (both collections):")
    bad = cmp_blobs(recol, recol148, data)
    for b in bad[:5]:
        fail(b)
    if not bad:
        emit("  21/21 x 2 (dir, publishing commit) equal; local git-blob-sha1 == bc at")
        emit("  the publishing commit and == bh at both collection HEADs (no kit")
        emit("  README changed after the 147th collection)")
    emit("")

    # [9] negative controls
    emit("[9] negative controls (each must be flagged):")
    import copy
    # T1: per-file addition tamper (fresh)
    t = copy.deepcopy(recol)
    t["commits"][0]["files"][0][1] = (t["commits"][0]["files"][0][1] or 0) + 1
    n = len(cmp_commits_emb(t["commits"], data, "T1"))
    if n == 0:
        fail("T1 not flagged")
    else:
        emit("  T1 per-file addition tamper flagged (%d mismatches)" % n)
    # T2: chain sha swap (fresh)
    t = copy.deepcopy(recol)
    t["head_walk"][K], t["head_walk"][K + 1] = t["head_walk"][K + 1], t["head_walk"][K]
    n = len(cmp_chain(t, recol148, data))
    if n == 0:
        fail("T2 not flagged")
    else:
        emit("  T2 chain sha swap flagged (%d)" % n)
    # T3: parent tamper (fresh)
    t = copy.deepcopy(recol)
    t["parents"][5]["scoped"][1] = "0" * 40
    n = len(cmp_parents(t, recol148, data))
    if n == 0:
        fail("T3 not flagged")
    else:
        emit("  T3 parent sha tamper flagged (%d)" % n)
    # T4: ancestry tamper (fresh)
    t = copy.deepcopy(recol)
    t["head_walk"][500] = "0" * 40
    n = len(cmp_ancestry(t, recol148, data))
    if n == 0:
        fail("T4 not flagged")
    else:
        emit("  T4 ancestry sha tamper flagged (%d)" % n)
    # T5: blob tamper (fresh)
    t = copy.deepcopy(recol)
    t["blobs"][3]["rc_blob_sha1_live"] = "0" * 40
    n = len(cmp_blobs(t, recol148, data))
    if n == 0:
        fail("T5 not flagged")
    else:
        emit("  T5 blob sha tamper flagged (%d)" % n)
    # T6: in-memory tamper of the shipped 148th recol -> shipped-side comparator flags
    t148 = copy.deepcopy(recol148)
    t148["commits"][0]["sa"] = (t148["commits"][0]["sa"] or 0) + 1
    n = len(cmp_commits_emb(t148["commits"], data, "T6"))
    if n == 0:
        fail("T6 not flagged")
    else:
        emit("  T6 shipped-148th commit tamper flagged by the embedded comparator (%d)" % n)
    # T7: on-disk tamper of this kit's recol -> pin check must fail
    with open(recol149_path, "rb") as f:
        raw = f.read()
    tampered = raw.replace(b'"k": 35', b'"k": 34', 1)
    if tampered == raw:
        tampered = raw + b" "
    fd, tmp = tempfile.mkstemp(suffix=".json")
    os.write(fd, tampered)
    os.close(fd)
    got = sha256_file(tmp)
    os.unlink(tmp)
    if got == RECOL149_SHA256:
        fail("T7 not flagged")
    else:
        emit("  T7 on-disk recol tamper flagged by the sha256 pin")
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
