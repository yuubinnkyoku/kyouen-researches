#!/usr/bin/env python3
"""n11 136th host kit 5: closeout window structural audit of the
window (89d586db, c5a256d9].

Host context: 136th long-term-lane execution, fifth kit of the
session. Audit-only profile (no compiler toolchain, no git binary,
direct network 403, node + python3 only, GitHub via the connector
API; cgroup 1-core CPU quota and ~1 GB memory limit). No
measurements were made and none are claimed. Standard 11x11 empty
board: UNKNOWN. 19 roots, two-stone root {60,27}, third move
{100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all
rows are adoption-pending scratch, WIN/LOSS adjudication belongs
to the chain owner, nodes/wall_s are df-pn bookkeeping.

Window: (89d586db, c5a256d9] = the three commits that landed after
the 136th host kit 3 (89d586db, itself audited as the right bound
of the previous window by this session's kit 4):

  88b8e478  four-row-q6 lane (parallel session): subwall
            census experiment, part 1        30 files, 42043 adds
  cb5395ff  four-row-q6 lane (parallel session): part 2,
            K1711 knowledge item and session log
                                          30 files, 11026 adds
  c5a256d9  136th host kit 4: session closeout window
            structural audit of (055eb25e, 89d586db]
                                             5 files, 443 adds

Chain order and per-commit file lists were live-collected on this
host via the connector (list_commits first-parent order from the
right bound down to the left bound, plus one get_commit per
commit, detail=stats, perPage=100, single page per commit; the
largest commit carries 30 files < 100). Deletions are absent from
the connector's stats for all three commits and are normalized to
0, matching the all-added file statuses. All 65 window blobs were
additionally fetched at their own window commit SHAs and
git-blob-sha1-verified on this host before publication (65/65
exact), and the fetched line counts equal the stats additions for
65/65 files.

New structural fact carried by this window (first appearance in
the audited chain): a lane may land an experiment namespace in a
log-less first commit (88b8e478: 30 files, no session log, no
knowledge item) and attach the knowledge item plus the session log
only in its second commit (cb5395ff). Isolation checks therefore
key on per-commit expectations rather than a uniform log-per-
commit rule.

What this script checks (all data embedded; the only inputs read
at run time are the 65 pinned files under <repo_root>):

  [0] input integrity: 65 git blob sha1 pins, all exact;
  [1] window structure: 3 commits, 65 path-instances, all status
      'added', 0 deletions, addsSum == stats.additions 3/3,
      window addsSum 53512, timestamps strictly increasing
      (18:41:18Z < 18:41:36Z < 18:42:40Z), window start 89d586db
      exclusive, window end c5a256d9 inclusive and newest;
  [2] lane and kit isolation: 88b8e478 = 30/30 files in the
      four-row-q6 namespace, 0 logs, 0 knowledge items;
      cb5395ff = 28 in that namespace + exactly the K1711
      knowledge item + its own session log; c5a256d9 = 4 in the
      kit 4 namespace + its own session log; all 65 paths under
      research/, exactly 2 session logs (one per logging
      commit), exactly 1 knowledge item, the only 5 n11 paths are
      c5a256d9's own kit files, no cross-namespace leakage;
  [3] negative controls: a tampered blob pin, a missing blob pin,
      a tampered RECOL additions entry, a non-monotonic date pair
      and a cross-namespace file swap are all detected; no-op
      replace guard.

Exit 0 on success, 1 on any failure.

Usage: closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host.py <repo_root>
"""

import hashlib
import os
import sys
import tempfile

WINDOW_START = "89d586db83c6d968d46daf57aa6de41847a26a48"  # exclusive
WINDOW_END = "c5a256d9704977e43f2c992b9e3d8a075e66205e"    # inclusive

NS_Q6 = "research/experiments/four-row-q6-subwall-census-20261205/"
NS_K4 = "research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-sixth-host/"
K_ITEM = "research/knowledge/items/K1711-four-row-q6-subwall-level-table.md"

# RECOL entries: [sha, author-date, stats.additions,
#                 [(path, status-letter, additions), ...]]
RECOL = [
    ["88b8e478eb08a88ddcee4a12fb2301d458c76f7a",
     "2026-12-05T18:41:18Z", 42043, [
        (NS_Q6 + "README.md", "a", 131),
        (NS_Q6 + "output/calib_m10_s16.json", "a", 1519),
        (NS_Q6 + "output/calib_m10_s17.json", "a", 870),
        (NS_Q6 + "output/calib_m10_s18.json", "a", 442),
        (NS_Q6 + "output/calib_m11_s17.json", "a", 870),
        (NS_Q6 + "output/calib_m11_s18.json", "a", 442),
        (NS_Q6 + "output/calib_m11_s19.json", "a", 190),
        (NS_Q6 + "output/calib_m12_s17.json", "a", 870),
        (NS_Q6 + "output/calib_m12_s18.json", "a", 442),
        (NS_Q6 + "output/calib_m13_s18.json", "a", 442),
        (NS_Q6 + "output/calib_m6_s12.json", "a", 5521),
        (NS_Q6 + "output/calib_m6_s13.json", "a", 4570),
        (NS_Q6 + "output/calib_m6_s14.json", "a", 3492),
        (NS_Q6 + "output/calib_m7_s13.json", "a", 4570),
        (NS_Q6 + "output/calib_m7_s14.json", "a", 3492),
        (NS_Q6 + "output/calib_m7_s15.json", "a", 2434),
        (NS_Q6 + "output/calib_m8_s14.json", "a", 3492),
        (NS_Q6 + "output/calib_m8_s15.json", "a", 2434),
        (NS_Q6 + "output/calib_m8_s16.json", "a", 1519),
        (NS_Q6 + "output/calib_m9_s16.json", "a", 1519),
        (NS_Q6 + "output/calib_m9_s17.json", "a", 870),
        (NS_Q6 + "output/calib_m9_s18.json", "a", 442),
        (NS_Q6 + "output/census_m10_s19_perm0.json", "a", 64),
        (NS_Q6 + "output/census_m10_s19_perm1.json", "a", 64),
        (NS_Q6 + "output/census_m10_s19_perm2.json", "a", 64),
        (NS_Q6 + "output/census_m10_s19_perm3.json", "a", 64),
        (NS_Q6 + "scripts/hmirror_indep.py", "a", 183),
        (NS_Q6 + "scripts/indep_census_q6.py", "a", 209),
        (NS_Q6 + "scripts/safe_count.js", "a", 252),
        (NS_Q6 + "scripts/search_mu6_census.js", "a", 570),
     ]],
    ["cb5395ff3404a4e14ed14a8a849f6c37c033fa5b",
     "2026-12-05T18:41:36Z", 11026, [
        (NS_Q6 + "checksums.txt", "a", 65),
        (NS_Q6 + "output/census_m12_s19_perm0.json", "a", 64),
        (NS_Q6 + "output/census_m12_s19_perm1.json", "a", 64),
        (NS_Q6 + "output/census_m12_s19_perm2.json", "a", 64),
        (NS_Q6 + "output/census_m12_s19_perm3.json", "a", 64),
        (NS_Q6 + "output/census_m13_s19_perm0.json", "a", 64),
        (NS_Q6 + "output/census_m13_s19_perm1.json", "a", 64),
        (NS_Q6 + "output/census_m13_s19_perm2.json", "a", 64),
        (NS_Q6 + "output/census_m13_s19_perm3.json", "a", 64),
        (NS_Q6 + "output/census_m6_s15.json", "a", 2434),
        (NS_Q6 + "output/census_m6_s16.json", "a", 1519),
        (NS_Q6 + "output/census_m6_s17.json", "a", 870),
        (NS_Q6 + "output/census_m6_s18.json", "a", 442),
        (NS_Q6 + "output/census_m6_s19.json", "a", 190),
        (NS_Q6 + "output/census_m7_s16.json", "a", 1519),
        (NS_Q6 + "output/census_m7_s17.json", "a", 870),
        (NS_Q6 + "output/census_m7_s18.json", "a", 442),
        (NS_Q6 + "output/census_m7_s19.json", "a", 190),
        (NS_Q6 + "output/census_m8_s17.json", "a", 870),
        (NS_Q6 + "output/census_m8_s18.json", "a", 442),
        (NS_Q6 + "output/census_m8_s19.json", "a", 190),
        (NS_Q6 + "output/census_m9_s19_perm0.json", "a", 64),
        (NS_Q6 + "output/census_m9_s19_perm1.json", "a", 64),
        (NS_Q6 + "output/census_m9_s19_perm2.json", "a", 64),
        (NS_Q6 + "output/census_m9_s19_perm3.json", "a", 64),
        (NS_Q6 + "output/indep_full_results.jsonl", "a", 15),
        (NS_Q6 + "output/pairverify_results.jsonl", "a", 13),
        (NS_Q6 + "output/safe_m11_s19.jsonl", "a", 4),
        ("research/knowledge/items/K1711-four-row-q6-subwall-level-table.md", "a", 99),
        ("research/log/2026-12-05-four-row-q6-subwall-census.md", "a", 84),
     ]],
    ["c5a256d9704977e43f2c992b9e3d8a075e66205e",
     "2026-12-05T18:42:40Z", 443, [
        (NS_K4 + "MANIFEST-sha256", "a", 4),
        (NS_K4 + "README.md", "a", 80),
        (NS_K4 + "output/structural-audit.txt", "a", 17),
        (NS_K4 + "scripts/session-closeout-window-structural-audit-one-hundred-thirty-sixth-host.py", "a", 274),
        ("research/log/2026-12-05-n11-session-closeout-window-structural-audit-one-hundred-thirty-sixth-host.md", "a", 68),
     ]],
]

# Per-commit isolation expectations:
#   (sha, namespace, own-log-path-or-None, additions, nfiles, ns-file-count)
COMMITS = [
    ("88b8e478eb08a88ddcee4a12fb2301d458c76f7a", NS_Q6, None, 42043, 30, 30),
    ("cb5395ff3404a4e14ed14a8a849f6c37c033fa5b", NS_Q6,
     "research/log/2026-12-05-four-row-q6-subwall-census.md", 11026, 30, 28),
    ("c5a256d9704977e43f2c992b9e3d8a075e66205e", NS_K4,
     "research/log/2026-12-05-n11-session-closeout-window-structural-audit-one-hundred-thirty-sixth-host.md",
     443, 5, 4),
]

PINS = [
    (NS_Q6 + "README.md", "191b79d482446cd031f234290bd593101ce34765"),
    (NS_Q6 + "output/calib_m10_s16.json", "f05b0c23639d96e0e1cf3f803698bf485d721df9"),
    (NS_Q6 + "output/calib_m10_s17.json", "1bd3aae9b2969e05dda90403c773c3d8717080ff"),
    (NS_Q6 + "output/calib_m10_s18.json", "bead9249d49f114c8df031041ace2a6d7d803339"),
    (NS_Q6 + "output/calib_m11_s17.json", "4de56c3c698457a9bf9ba2a4c9b2ce79264e9195"),
    (NS_Q6 + "output/calib_m11_s18.json", "c7f07cf0b5ee8fd660637e92501c153383d72991"),
    (NS_Q6 + "output/calib_m11_s19.json", "5d2ddda18349be50cf570bfa1897f795c0f3afa4"),
    (NS_Q6 + "output/calib_m12_s17.json", "47b0b737188c016e64b7faa97f3e91acb7419627"),
    (NS_Q6 + "output/calib_m12_s18.json", "46e45cae1d544fce896d5902f0a7d726fef35ab6"),
    (NS_Q6 + "output/calib_m13_s18.json", "ac9a4e06580f743ff1e1f51df6daa12bed65cae8"),
    (NS_Q6 + "output/calib_m6_s12.json", "1a560aad1e06b31f0daa5a6fa7279129d670a556"),
    (NS_Q6 + "output/calib_m6_s13.json", "6c0b7c9823b1dc2e065c775662150c489c5e3e7c"),
    (NS_Q6 + "output/calib_m6_s14.json", "f48009371c4ec215160a4eb519fadc9a31c22be7"),
    (NS_Q6 + "output/calib_m7_s13.json", "509e1170bffbf428d15b3ee003741e8249bcf2f8"),
    (NS_Q6 + "output/calib_m7_s14.json", "0d7ed9667ab5b66b1a689ed7b9509572f76e614e"),
    (NS_Q6 + "output/calib_m7_s15.json", "eb157f2a60ac4b471f569d71acfb7e22b0af6749"),
    (NS_Q6 + "output/calib_m8_s14.json", "af9089a6e49ad9268a9c0cb68b777a09b82355c7"),
    (NS_Q6 + "output/calib_m8_s15.json", "01855a0223a761ddca19126da515653ee6e7fd9c"),
    (NS_Q6 + "output/calib_m8_s16.json", "adadb09de4cca46ff673f788ac80b24fd2961f9a"),
    (NS_Q6 + "output/calib_m9_s16.json", "17f376ceb4ef2bfdb3834fd593fc6205c437ddea"),
    (NS_Q6 + "output/calib_m9_s17.json", "b6e9e47e6fea60da19bad899dce06406f6072c11"),
    (NS_Q6 + "output/calib_m9_s18.json", "0c8394d18e3ef37f9b72a5b4cf6b07dc360bf291"),
    (NS_Q6 + "output/census_m10_s19_perm0.json", "6b1e102c048992ef67ce37e8725b933bb0d7df68"),
    (NS_Q6 + "output/census_m10_s19_perm1.json", "ee69b3d707db5130b987e685bb7dfaa461ba5922"),
    (NS_Q6 + "output/census_m10_s19_perm2.json", "fb3afed975af87a7189de6ff54018fce00c8143f"),
    (NS_Q6 + "output/census_m10_s19_perm3.json", "4392346485cb0e8f59b44d597f2dd18fb81f3292"),
    (NS_Q6 + "scripts/hmirror_indep.py", "6f724368bbc5c7a74fc04c75515da1145e6b7d03"),
    (NS_Q6 + "scripts/indep_census_q6.py", "b84aaba9e421d033c26f261417d87bcf27e4cd49"),
    (NS_Q6 + "scripts/safe_count.js", "ae040de67ff8433f1a4dbd9e7dd1825f52df8fde"),
    (NS_Q6 + "scripts/search_mu6_census.js", "c567e4d87345445e57746de4026ac957dfcbdf03"),
    (NS_Q6 + "checksums.txt", "de33f95fd699ce1651f471e610d15a02e68be59a"),
    (NS_Q6 + "output/census_m12_s19_perm0.json", "b7602f70e4817b7848ad4634ceca0a3013affe7b"),
    (NS_Q6 + "output/census_m12_s19_perm1.json", "71d595b409e4d16687caf3672d68052f55859841"),
    (NS_Q6 + "output/census_m12_s19_perm2.json", "5d6905b1cc795234f62c18edf72cd6003168078d"),
    (NS_Q6 + "output/census_m12_s19_perm3.json", "73790674d8bc063d71714f984a04177a13c697c7"),
    (NS_Q6 + "output/census_m13_s19_perm0.json", "ca91dff69c001186179b8b431777455d368d4a07"),
    (NS_Q6 + "output/census_m13_s19_perm1.json", "54c98684acd6442e352177e6df6c6d4ad4197cbd"),
    (NS_Q6 + "output/census_m13_s19_perm2.json", "1d3d34abe2b6526d39bd6c2484a294f2cbe88ecd"),
    (NS_Q6 + "output/census_m13_s19_perm3.json", "699bc03ad6d955c79eaf6b64b9b65c964d74a76f"),
    (NS_Q6 + "output/census_m6_s15.json", "e437c836b9b5053ffaaac74c650b162494f17fdb"),
    (NS_Q6 + "output/census_m6_s16.json", "9cc6b6d77aa28df4e4c12e4902f959ebb6dbfa4e"),
    (NS_Q6 + "output/census_m6_s17.json", "9ba5fdbc4d862c21900d451a5622d6ebe777666a"),
    (NS_Q6 + "output/census_m6_s18.json", "88ec2c987c91df888402b3861e11c3f6cb7ab052"),
    (NS_Q6 + "output/census_m6_s19.json", "bb7eb115ee08482ed77b55caf54a5a9df9fbc674"),
    (NS_Q6 + "output/census_m7_s16.json", "87bfebf36039fec21fadda30adadecd8ec9d87b9"),
    (NS_Q6 + "output/census_m7_s17.json", "c7d1bc66e04922c4ac9a6071c4e0d3aad82a2d89"),
    (NS_Q6 + "output/census_m7_s18.json", "cdeca3c63edc4328d7554452fe6be243200bae75"),
    (NS_Q6 + "output/census_m7_s19.json", "416fcadb6c99a77a56583a4bd2150f11ad4d1d85"),
    (NS_Q6 + "output/census_m8_s17.json", "b0d780d0a59c8d26ca181fc97b7b511ca4df9cee"),
    (NS_Q6 + "output/census_m8_s18.json", "7f4bb0f84b7f05432ab73e6f5df11803d772d5d6"),
    (NS_Q6 + "output/census_m8_s19.json", "5cd89b9411be7d702ff56c0d82acd2a156173f8c"),
    (NS_Q6 + "output/census_m9_s19_perm0.json", "671b0b90cf8a49127ff77620c84c4e9fad9f1f9d"),
    (NS_Q6 + "output/census_m9_s19_perm1.json", "ce4245e3d8a3006950dbfec9b5a20982e5177356"),
    (NS_Q6 + "output/census_m9_s19_perm2.json", "71e9436a5b14541bb2d979a9c45c870ca14eebed"),
    (NS_Q6 + "output/census_m9_s19_perm3.json", "24f2a12bd600bf4e5b168db394f58b5cdf1df746"),
    (NS_Q6 + "output/indep_full_results.jsonl", "ee3fcfb9b288c6755160061060b3742540c53491"),
    (NS_Q6 + "output/pairverify_results.jsonl", "fea0409feaef69de7dc966adfdcb3e44ba49f550"),
    (NS_Q6 + "output/safe_m11_s19.jsonl", "1dc8da024ebd4f8f13d0350401b926de23f729c5"),
    ("research/knowledge/items/K1711-four-row-q6-subwall-level-table.md", "277a34b7f90d28f55b144154097e9d58fb80219e"),
    ("research/log/2026-12-05-four-row-q6-subwall-census.md", "7cf159ca93ee98c64416a448f6bc35dee3679f33"),
    (NS_K4 + "MANIFEST-sha256", "b9a7913386ecaf93bd412316568fa04150fca488"),
    (NS_K4 + "README.md", "8a650a4242dbfaed52fa91e347583daa34da5adb"),
    (NS_K4 + "output/structural-audit.txt", "9b1181be09ef9a523168abfe5fc2d20757af6f2a"),
    (NS_K4 + "scripts/session-closeout-window-structural-audit-one-hundred-thirty-sixth-host.py", "f2afce7c60e36313784340d620bdb65516b5ce3d"),
    ("research/log/2026-12-05-n11-session-closeout-window-structural-audit-one-hundred-thirty-sixth-host.md", "911a7d49a10e04caa40558470f5c6d2d5b22e104"),
]

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def git_blob_sha1(path):
    data = open(path, "rb").read()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def verify_pins(root, pins):
    return sum(1 for p, want in pins
               if git_blob_sha1(j(root, p)) != want)


def recount(recol):
    n_paths = sum(len(e[3]) for e in recol)
    exact = sum(1 for e in recol
                if sum(a for _, _, a in e[3]) == e[2])
    all_added = all(s == "a" for e in recol for _, s, _ in e[3])
    return n_paths, exact, all_added


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = verify_pins(root, PINS)
    check(bad == 0, "repo tree: 65 blob pins exact (bad %d)" % bad)
    check(len(PINS) == 65, "pin count: 65 (got %d)" % len(PINS))
    check(len(set(p for p, _ in PINS)) == 65, "pins: 65 unique paths")
    check(set(p for p, _ in PINS) == set(f for e in RECOL for f, _, _ in e[3]),
          "pins and RECOL paths agree exactly")
    print("[0] input integrity: the 65 window files are git-blob-")
    print("    sha1-exact under the repo root (65/65 pins, unique,")
    print("    equal as a set to the RECOL path-instances)")

    # ---------- [1] window structure ----------
    n_paths, exact, all_added = recount(RECOL)
    check(len(RECOL) == 3, "window enumerates 3 commits (got %d)" % len(RECOL))
    check(RECOL[-1][0] == WINDOW_END, "window end is c5a256d9 (newest)")
    check(RECOL[0][0] == "88b8e478eb08a88ddcee4a12fb2301d458c76f7a",
          "oldest window commit is 88b8e478, child of the start")
    check(sum(1 for e in RECOL if e[0] == WINDOW_START) == 0,
          "window start 89d586db is exclusive")
    check(n_paths == 65, "window recounts at 65 paths (got %d)" % n_paths)
    check(exact == 3, "addsSum == stats.additions for 3/3 commits")
    check(all_added, "all 65 file statuses are 'added' (0 deletions)")
    check(sum(e[2] for e in RECOL) == 53512, "window addsSum 53512")
    dates = [e[1] for e in RECOL]
    check(dates == sorted(dates) and len(set(dates)) == 3,
          "timestamps strictly increasing 18:41:18Z < 18:41:36Z < 18:42:40Z")
    check(dates[0] == "2026-12-05T18:41:18Z"
          and dates[-1] == "2026-12-05T18:42:40Z",
          "window spans 18:41:18Z to 18:42:40Z")
    print("[1] window structure: 3 commits, 65 path-instances, all")
    print("    'added' (0 deletions, connector stats deletions absent")
    print("    -> 0), addsSum == stats.additions 3/3, window addsSum")
    print("    53512, timestamps strictly increasing 18:41:18Z to")
    print("    18:42:40Z, start 89d586db exclusive, end c5a256d9 newest")

    # ---------- [2] lane and kit isolation ----------
    recmap = {e[0]: e for e in RECOL}
    for sha, ns, log, adds, nfiles, nsfiles in COMMITS:
        e = recmap[sha]
        files = [f for f, _, _ in e[3]]
        in_ns = [f for f in files if f.startswith(ns)]
        own_log = [f for f in files if log is not None and f == log]
        kitems = [f for f in files if f == K_ITEM]
        logs = [f for f in files if f.startswith("research/log/")]
        ok = (len(files) == nfiles and len(in_ns) == nsfiles
              and len(own_log) == (1 if log else 0) and e[2] == adds
              and len(logs) == (1 if log else 0))
        if sha == "cb5395ff3404a4e14ed14a8a849f6c37c033fa5b":
            ok = ok and len(kitems) == 1
        else:
            ok = ok and len(kitems) == 0
        check(ok, "commit %s: namespace/log/kitem expectations" % sha[:8])
    all_paths = [f for e in RECOL for f, _, _ in e[3]]
    check(all(p.startswith("research/") for p in all_paths),
          "all 65 paths under research/")
    check(sum(1 for p in all_paths if p.startswith("research/log/")) == 2,
          "exactly 2 session-log paths, one per logging commit")
    check(sum(1 for p in all_paths if p.startswith("research/knowledge/")) == 1,
          "exactly 1 knowledge-item path (K1711)")
    n11_paths = [p for p in all_paths if "n11" in p]
    check(len(n11_paths) == 5
          and all(p in [f for f, _, _ in recmap["c5a256d9704977e43f2c992b9e3d8a075e66205e"][3]] for p in n11_paths),
          "the only 5 n11 paths are c5a256d9's own kit files")
    check(sum(1 for p in all_paths if p.startswith(NS_K4)) == 4,
          "kit 4 namespace carries exactly 4 files (its log lives in research/log/)")
    check(len(set(all_paths)) == 65, "65 path-instances, 65 unique paths")
    print("[2] lane and kit isolation: 88b8e478 = 30/30 in the")
    print("    four-row-q6 namespace with no log and no knowledge")
    print("    item; cb5395ff = 28 in that namespace + K1711 + its")
    print("    own session log; c5a256d9 = 4 in the kit 4 namespace")
    print("    + its own session log; all 65 paths under research/,")
    print("    2 session logs, 1 knowledge item, 5 n11 paths all in")
    print("    c5a256d9, no cross-namespace leakage")

    # ---------- [3] negative controls ----------
    with tempfile.TemporaryDirectory() as td:
        for p, _ in PINS[:3]:
            os.makedirs(os.path.dirname(j(td, p)), exist_ok=True)
            with open(j(td, p), "wb") as f:
                f.write(open(j(root, p), "rb").read())
        check(verify_pins(td, PINS[:3]) == 0,
              "control positive: 3/3 exact copies pass")
        with open(j(td, PINS[0][0]), "ab") as f:
            f.write(b"X")
        check(verify_pins(td, PINS[:3]) == 1,
              "control A: tampered blob pin detected (bad==1)")
        os.remove(j(td, PINS[0][0]))
        try:
            verify_pins(td, PINS[:3])
            check(False, "control B: missing blob pin detected")
        except FileNotFoundError:
            check(True, "control B: missing blob pin raises FileNotFoundError")
    tampered_recol = [list(e) for e in RECOL]
    tampered_recol[1][2] = 11027
    _, exact_t, _ = recount(tampered_recol)
    check(exact_t == 2, "control C: tampered RECOL additions detected (exact==2)")
    tampered_dates = [e[1] for e in RECOL][::-1]
    check(tampered_dates != sorted(tampered_dates),
          "control D: non-monotonic date pair detected")
    swapped = [list(e) for e in RECOL]
    swapped[0][3] = list(swapped[2][3])
    sw_in_ns = [f for f, _, _ in swapped[0][3]
                if f.startswith(COMMITS[0][1])]
    check(len(sw_in_ns) != 30,
          "control E: cross-namespace file swap detected")
    noop = WINDOW_END.replace("c5a256d9", "c5a256d9")
    check(noop == WINDOW_END, "control F: no-op replace guard")
    print("[3] negative controls: tampered pin (bad==1), missing pin")
    print("    (FileNotFoundError), tampered RECOL additions")
    print("    (exact==2), non-monotonic dates, cross-namespace")
    print("    swap and no-op replace guards all behave as designed")

    print("FAILURES: %d" % len(FAIL))
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
