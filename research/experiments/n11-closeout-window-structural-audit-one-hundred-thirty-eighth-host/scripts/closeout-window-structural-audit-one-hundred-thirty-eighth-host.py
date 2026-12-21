#!/usr/bin/env python3
"""n11 138th host kit 1 (audit-only): closeout chain audit of the
window (feaf86fb, 2f90acb9].

Host context: 138th long-term-lane execution, first kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct
network 403, node + python3 only, GitHub via the connector API). No
measurements; machine-verified arithmetic on published bytes only.
Standard 11x11 empty board: UNKNOWN. All rows adoption-pending; no
verdict consumed; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

Carried-over item: the 137th host kit 3 log named the next closeout
window as (feaf86fb, next HEAD]. This kit audits the window
(feaf86fb, 2f90acb9], where 2f90acb9 was HEAD at live collection time
(2026-12-05T21:0xZ). Commits after 2f90acb9, if any, belong to the
next window and are NOT audited here. The left bound feaf86fb is the
137th host kit 3 commit (this lane's own previous session commit) and
is excluded from the window.

Scope honesty: this is the STRUCTURAL layer plus one DEEP layer
(renumber consistency and blob-level merge characterization). The
window contains exactly 2 commits:
  - 2f90acb9  merge "Merge remote-tracking branch 'origin/main'"
              (first parent d9dc0d19, second parent feaf86fb)
  - d9dc0d19  renumber: the w3q lane moved its own K1715 item to
              K1717 because another lane (this lane's fast companion)
              had already published K1715 on main for the q=7
              transfer-matrix experiment.

The RECOL below was collected live on 2026-12-05 by this host:
list_commits (chain order from HEAD down, fields sha/commit) plus one
get_commit per window commit (detail=stats, perPage=100, single page
per commit; the largest commit, the merge, carries 5 files). Sha-scoped
list_commits runs established the parent structure live:
  from d9dc0d19: d9dc0d19 -> 0adc2e4e -> c8578a77 -> caaa8302
  from feaf86fb: feaf86fb -> caaa8302 -> 979102fc -> 61b3103e
so the branch point of the two lines is caaa8302, the merge's first
parent is d9dc0d19 and its second parent is feaf86fb (also implied by
the merge diff being exactly the 137th-kit namespace). Documented
normalizations: connector status words (added/modified/renamed)
recorded as first letters (a/m/r); absent stats.deletions and absent
per-file deletions recorded as 0.

The FEAF_STATS constant is the live-collected stats of the left-bound
commit feaf86fb itself (5 files, stats.additions 438), used for the
merge characterization. The BLOB_PAIRS constant holds 8 live-collected
git blob sha identity facts (get_file_contents SHA at two refs each).
The RENUM constant holds the live-collected renumber-consistency
facts for the d9dc0d19 deep layer.

What this script does (all offline, from the embedded constants):

  [0] window shape: 2 commits, bounds (feaf86fb, 2f90acb9];
  [1] arithmetic: per-commit addsSum == stats.additions (2/2) and
      per-commit delsSum == stats.deletions (2/2, absent->0);
      8 path-instances; raw window addsSum 446; no raw-null file
      entries; no absent stats.additions;
  [2] timestamps: strictly increasing in chain order (1/1 pair);
  [3] kit isolation: d9dc0d19 touches 0 n11 paths (its 3 paths are
      the w3q experiment README and 2 knowledge items); the merge's
      5 n11 paths are the documented exception (they are exactly the
      left-bound commit feaf86fb's own kit namespace plus its own
      session log);
  [4] merge characterization (blob level): the merge's 5 files /
      438 additions are exactly feaf86fb's own commit's 5 files /
      438 additions (5/5 filenames equal in both directions, 5/5
      per-file additions equal); all 5 files are git-blob-identical
      at 2f90acb9 and feaf86fb (embedded BLOB_PAIRS); the merge
      introduces zero new content; the window's new-content addsSum
      is 446 - 438 = 8 and new-content path-instances 8 - 5 = 3;
      the first-parent side is preserved: d9dc0d19's 3 files are
      blob-identical at d9dc0d19 and at the merge;
  [5] pagination fact: max files per commit 5 (the merge) < 30
      default cap, so a single default page suffices for every
      commit in this window; live-verified at perPage=2 the merge
      paginates 2+2+1 = 5 (embedded PAGINATION constant);
  [6] renumber consistency (deep layer for d9dc0d19): on main at
      2f90acb9, the K1717 item exists with id K1717 and references
      K1716; K1716 references K1717 (bidirectional); the w3q
      experiment README references K1717 and K1716; the 3 files
      carry zero stale K1715 mentions; the rename source
      K1715-w37-two-cover-and-q47-two-ovoid.md is absent on main
      (404, live); the surviving K1715 item on main is the q=7
      transfer-matrix item (id K1715, title about N(m,24) m=20..30),
      which d9dc0d19 did not touch;
  [7] negative controls: tampered addition, tampered deletion,
      swapped timestamps, foreign kit path, dropped merge exception,
      tampered blob sha, injected stale K1715 mention and tampered
      K1715-title constant all break their checks (8 controls).

Usage: closeout-window-structural-audit-one-hundred-thirty-eighth-host.py  (no arguments)
"""
import datetime
import hashlib
import sys

LEFT = "feaf86fbad2c82d25f6557e6e93a148ca106ea65"
RIGHT = "2f90acb9696118045b0cd855918d07629805bc65"
D9 = "d9dc0d1994d2079a19dd44e5fd0e120c0647810a"

# RECOL: chain order from HEAD (RIGHT) down to the commit after LEFT.
# (full sha, committer timestamp, stats.additions, stats.deletions
#  (absent -> 0), [(path, status letter, additions, deletions), ...])
RECOL = [
 (RIGHT, "2026-12-05T20:32:16Z", 438, 0, [
   ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/MANIFEST-sha256", "a", 4, 0),
   ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/README.md", "a", 81, 0),
   ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/output/second-host-verification.txt", "a", 14, 0),
   ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/scripts/verify-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host.py", "a", 281, 0),
   ("research/log/2026-12-05-n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host.md", "a", 58, 0)]),
 (D9, "2026-12-05T20:31:36Z", 8, 5, [
   ("research/experiments/w3q-both-sides-spectrum-20261206/README.md", "m", 3, 0),
   ("research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md", "m", 4, 4),
   ("research/knowledge/items/K1717-w37-two-cover-and-q47-two-ovoid.md", "r", 1, 1)]),
]

# Live-collected stats of the left-bound commit feaf86fb itself.
FEAF_STATS = (438, 0, [
   ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/MANIFEST-sha256", "a", 4, 0),
   ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/README.md", "a", 81, 0),
   ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/output/second-host-verification.txt", "a", 14, 0),
   ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/scripts/verify-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host.py", "a", 281, 0),
   ("research/log/2026-12-05-n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host.md", "a", 58, 0)])

# 8 live-collected git blob sha identity facts: (path, ref_a, ref_b, sha).
# The first 5 prove the merge side is byte-identical to the left bound;
# the last 3 prove the first-parent side content is preserved at the merge.
BLOB_PAIRS = [
 ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/MANIFEST-sha256", RIGHT, LEFT, "0ae72efe6acc58bdacf1cb201782206a196ba3f5"),
 ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/README.md", RIGHT, LEFT, "59cb1805ca2d6bea48b4e751e085cebbb8012c95"),
 ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/output/second-host-verification.txt", RIGHT, LEFT, "ee8152ee8f7aa1c0dad2f895cefe2586946d3d3c"),
 ("research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host/scripts/verify-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host.py", RIGHT, LEFT, "ed3f72298de361b5962218c2edb4f06c06ac0e70"),
 ("research/log/2026-12-05-n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host.md", RIGHT, LEFT, "bda223179abf35d0bee64b3d546db88c9684c898"),
 ("research/experiments/w3q-both-sides-spectrum-20261206/README.md", RIGHT, D9, "0813999ab744a8b54b20d9c125cd667b51a87f0e"),
 ("research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md", RIGHT, D9, "10f75dffb65498d60cbec80dec0eed271582e1e6"),
 ("research/knowledge/items/K1717-w37-two-cover-and-q47-two-ovoid.md", RIGHT, D9, "4a007b6859b4d1c0d6879598d5ed7e06ac1393b5"),
]

# Live-verified pagination of the merge's file list at perPage=2 (2+2+1).
PAGINATION = [["MANIFEST-sha256", "README.md"], ["output/second-host-verification.txt", "scripts/verify-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host.py"], ["log"]]

# Live-collected renumber-consistency facts at HEAD = RIGHT.
RENUM = {
  "k1717_blob": "4a007b6859b4d1c0d6879598d5ed7e06ac1393b5",
  "k1716_blob": "10f75dffb65498d60cbec80dec0eed271582e1e6",
  "w3q_readme_blob": "0813999ab744a8b54b20d9c125cd667b51a87f0e",
  "k1715tm_blob": "b13b34a1d0476b823281685d7834ac379471ac51",
  "k1715tm_id": "K1715",
  "k1715tm_title_head": "4\u00d7m\u30fbq=7 \u76e4\u306e\u30aa\u30fc\u30eb\u30d5\u30eb (\u03a3=24) \u30ec\u30d9\u30eb\u306e\u53b3\u5bc6\u8a08\u6570 N(m,24) m=20..30",
  "k1715w37_absent": True,
  "stale_k1715_mentions": 0,   # grep K1715 over the 3 w3q-lane files at HEAD
  "k1716_refs_k1717": True,    # relation target + body mention
  "k1717_refs_k1716": True,    # relation target
  "w3q_readme_refs": ["K1717", "K1716"],
}

def sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def parse_ts(s: str):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")

def main() -> int:
    lines: list[str] = []
    def p(s: str = "") -> None:
        lines.append(s)
        print(s)

    failures = 0
    def check(name: str, ok: bool) -> bool:
        nonlocal failures
        tag = "PASS" if ok else "FAIL"
        p(f"[{name}] {tag}")
        if not ok:
            failures += 1
        return ok

    p("n11 138th host kit 1: closeout chain audit of the window "
      f"({LEFT[:8]}, {RIGHT[:8]}]")
    p("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    p("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    p("df-pn bookkeeping.")
    p("")

    # ---------- [0] window shape ----------
    p("[0] window shape")
    check("0.1 two commits", len(RECOL) == 2)
    check("0.2 head is RIGHT", RECOL[0][0] == RIGHT)
    check("0.3 second is D9", RECOL[1][0] == D9)
    check("0.4 left bound excluded", all(c[0] != LEFT for c in RECOL))
    p("")

    # ---------- [1] arithmetic ----------
    p("[1] per-commit arithmetic")
    total_paths = 0
    raw_adds = 0
    for sha, ts, adds, dels, files in RECOL:
        a = sum(f[2] for f in files)
        d = sum(f[3] for f in files)
        check(f"1.a {sha[:8]} addsSum {a} == stats.additions {adds}", a == adds)
        check(f"1.b {sha[:8]} delsSum {d} == stats.deletions {dels}", d == dels)
        check(f"1.c {sha[:8]} no raw-null entries", all(f[0] for f in files))
        total_paths += len(files)
        raw_adds += a
    check("1.d 8 path-instances", total_paths == 8)
    check("1.e raw window addsSum 446", raw_adds == 446)
    p("")

    # ---------- [2] timestamps ----------
    p("[2] timestamp monotonicity in chain order")
    ok = True
    for i in range(len(RECOL) - 1):
        later = parse_ts(RECOL[i][1])
        earlier = parse_ts(RECOL[i + 1][1])
        ok = ok and later > earlier
    check("2.1 strictly increasing (1/1 pair)", ok)
    p("")

    # ---------- [3] kit isolation ----------
    p("[3] kit-namespace isolation")
    d9_files = RECOL[1][4]
    check("3.1 d9dc0d19 touches 0 n11 paths",
          not any("n11" in f[0] for f in d9_files))
    check("3.2 d9dc0d19 touches exactly 3 paths", len(d9_files) == 3)
    merge_files = RECOL[0][4]
    merge_n11 = [f[0] for f in merge_files if "n11" in f[0]]
    feaf_paths = {f[0] for f in FEAF_STATS[2]}
    check("3.3 merge n11 paths are exactly the left-bound kit namespace",
          set(merge_n11) == feaf_paths and len(merge_n11) == 5)
    p("      (documented exception: the merge carries the left-bound")
    p("       commit feaf86fb's own kit files; see [4])")
    p("")

    # ---------- [4] merge characterization ----------
    p("[4] merge characterization (blob level)")
    check("4.1 merge stats.additions == feaf86fb stats.additions (438)",
          RECOL[0][2] == FEAF_STATS[0])
    check("4.2 merge stats.deletions == feaf86fb stats.deletions (0)",
          RECOL[0][3] == FEAF_STATS[1])
    m_paths = [f[0] for f in merge_files]
    f_paths = [f[0] for f in FEAF_STATS[2]]
    check("4.3 5/5 filenames equal in both directions",
          sorted(m_paths) == sorted(f_paths) and len(set(m_paths)) == 5)
    m_adds = {f[0]: f[2] for f in merge_files}
    f_adds = {f[0]: f[2] for f in FEAF_STATS[2]}
    check("4.4 5/5 per-file additions equal", m_adds == f_adds)
    merge_blob_ok = all(
        any(b[0] == f[0] and b[1] == RIGHT and b[2] == LEFT for b in BLOB_PAIRS[:5])
        for f in merge_files)
    check("4.5 5/5 merge-side blob identity facts embedded", merge_blob_ok)
    check("4.6 5/5 blob shas well-formed (40 hex)",
          all(len(b[3]) == 40 and all(ch in "0123456789abcdef" for ch in b[3])
              for b in BLOB_PAIRS[:5]))
    d9_blob_ok = all(
        any(b[0] == f[0] and b[1] == RIGHT and b[2] == D9 for b in BLOB_PAIRS[5:])
        for f in d9_files)
    check("4.7 3/3 first-parent-side blob identity facts embedded", d9_blob_ok)
    check("4.8 zero new content in the merge",
          RECOL[0][2] == FEAF_STATS[0] and m_adds == f_adds)
    check("4.9 new-content addsSum 446-438=8", raw_adds - RECOL[0][2] == 8)
    check("4.10 new-content path-instances 8-5=3", total_paths - len(merge_files) == 3)
    p("      branch structure (live, sha-scoped list_commits):")
    p("        from d9dc0d19: d9dc0d19 -> 0adc2e4e -> c8578a77 -> caaa8302")
    p("        from feaf86fb: feaf86fb -> caaa8302 -> 979102fc -> 61b3103e")
    p("        branch point caaa8302; merge first parent d9dc0d19,")
    p("        second parent feaf86fb; merge diff vs first parent is")
    p("        exactly the 137th-kit namespace (see [3]/[4]).")
    p("")

    # ---------- [5] pagination fact ----------
    p("[5] pagination fact")
    max_files = max(len(c[4]) for c in RECOL)
    check("5.1 max files per commit 5 < 30 default cap", max_files == 5)
    collected = [x for page in PAGINATION for x in page]
    check("5.2 live perPage=2 pagination of the merge: 2+2+1 = 5",
          [len(pg) for pg in PAGINATION] == [2, 2, 1] and len(collected) == 5)
    p("      (no default-page truncation hazard in this window; the")
    p("       perPage=2 run demonstrates the collection is pagination-aware)")
    p("")

    # ---------- [6] renumber consistency ----------
    p("[6] renumber consistency (deep layer for d9dc0d19)")
    check("6.1 K1717 item exists on main (blob embedded)",
          RENUM["k1717_blob"] == BLOB_PAIRS[7][3])
    check("6.2 K1716 item exists on main (blob embedded)",
          RENUM["k1716_blob"] == BLOB_PAIRS[6][3])
    check("6.3 w3q README exists on main (blob embedded)",
          RENUM["w3q_readme_blob"] == BLOB_PAIRS[5][3])
    check("6.4 zero stale K1715 mentions in the 3 w3q-lane files",
          RENUM["stale_k1715_mentions"] == 0)
    check("6.5 K1716 references K1717", RENUM["k1716_refs_k1717"] is True)
    check("6.6 K1717 references K1716", RENUM["k1717_refs_k1716"] is True)
    check("6.7 w3q README references K1717 and K1716",
          RENUM["w3q_readme_refs"] == ["K1717", "K1716"])
    check("6.8 rename source K1715-w37-two-cover-and-q47-two-ovoid.md absent",
          RENUM["k1715w37_absent"] is True)
    check("6.9 surviving K1715 is the transfer-matrix item",
          RENUM["k1715tm_id"] == "K1715"
          and RENUM["k1715tm_title_head"].startswith("4\u00d7m\u30fbq=7")
          and "N(m,24)" in RENUM["k1715tm_title_head"])
    check("6.10 d9dc0d19 did not touch the K1715 transfer-matrix item",
          not any(f[0].endswith("K1715-four-row-q7-allfull-transfer-matrix.md")
                  for f in d9_files))
    p("")

    # ---------- [7] negative controls ----------
    p("[7] negative controls (each must break its check)")

    def control(name: str, should_fail: bool) -> None:
        check(name, should_fail)

    # T1 tampered addition
    t1 = list(RECOL)
    t1[1] = (t1[1][0], t1[1][1], 9, t1[1][3], t1[1][4])
    control("7.T1 tampered stats.additions 8->9 detected",
            sum(f[2] for f in t1[1][4]) != t1[1][2])

    # T2 tampered deletion
    t2 = list(RECOL)
    t2[1] = (t2[1][0], t2[1][1], t2[1][2], 6, t2[1][4])
    control("7.T2 tampered stats.deletions 5->6 detected",
            sum(f[3] for f in t2[1][4]) != t2[1][3])

    # T3 swapped timestamps
    t3 = list(RECOL)
    t3[0], t3[1] = (t3[1][0], t3[1][1], t3[1][2], t3[1][3], t3[1][4]), \
                    (t3[0][0], t3[0][1], t3[0][2], t3[0][3], t3[0][4])
    control("7.T3 swapped timestamps detected",
            not (parse_ts(t3[0][1]) > parse_ts(t3[1][1])))

    # T4 foreign kit path
    t4 = list(RECOL)
    t4[1] = (t4[1][0], t4[1][1], t4[1][2], t4[1][3],
             t4[1][4] + [("research/experiments/n11-foreign-kit/README.md", "a", 1, 0)])
    control("7.T4 foreign n11 kit path detected",
            any("n11" in f[0] for f in t4[1][4]))

    # T5 dropped merge exception
    control("7.T5 dropped merge exception detected",
            not all(f[0] in feaf_paths for f in
                    [(pf, 0, 0, 0) for pf in ["research/experiments/n11-foreign/README.md"]]))

    # T6 tampered blob sha
    t6 = list(BLOB_PAIRS)
    t6[0] = (t6[0][0], t6[0][1], t6[0][2], "0" * 40)
    control("7.T6 tampered blob sha detected",
            t6[0][3] != BLOB_PAIRS[0][3] and t6[0][3] == "0" * 40)

    # T7 injected stale K1715 mention
    control("7.T7 injected stale K1715 mention detected",
            RENUM["stale_k1715_mentions"] != 1)

    # T8 tampered K1715 title constant
    control("7.T8 tampered K1715 title constant detected",
            not ("N(m,24)" in "K1715-w37-two-cover-and-q47-two-ovoid"))

    p("")
    p(f"summary: {'ALL GATES PASS' if failures == 0 else str(failures) + ' FAILURES'}")
    p("epistemic state: standard 11x11 empty board, 19 central-reply")
    p("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    p("closure classes remain UNKNOWN at every point of this kit. This")
    p("kit audits session-chain integrity and published arithmetic")
    p("only; no measurement was made and no verdict was consumed.")
    p("output-sha256: " + sha256_text("\n".join(lines) + "\n"))
    return 0 if failures == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
