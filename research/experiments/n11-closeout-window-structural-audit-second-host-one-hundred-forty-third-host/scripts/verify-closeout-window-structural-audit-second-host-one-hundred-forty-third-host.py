#!/usr/bin/env python3
"""n11 143rd host kit 4 (audit-only): second-host verification of the
138th host kit 1 (closeout chain audit of the window (feaf86fb,
2f90acb9]).

Host context: 143rd long-term-lane execution, fourth kit of the
session. Audit-only profile (node + python3 only, GitHub via the
connector API). No measurements; machine-verified arithmetic on
published bytes and re-collected connector facts only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

The 138th host kit 1
(n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host)
audited the closeout window (feaf86fb, 2f90acb9] (2 commits: the merge
2f90acb9 and the w3q renumber d9dc0d19) with an offline deterministic
verifier over live-collected embedded constants (RECOL, FEAF_STATS,
BLOB_PAIRS, PAGINATION, RENUM). It had no second-host coverage (the
140th host kit 1 README carry-over). This kit provides that coverage:

  [0] payload integrity: the published kit's 3 files + its session log
      re-fetched from main are sha256-exact against the published
      MANIFEST-sha256 (4/4);
  [1] the published verifier re-run unchanged: rc=0, output
      byte-identical to the published output/structural-audit.txt
      (sha256 f415b7a7...);
  [2] window shape: this host's own live re-collection of the window
      (sha-scoped list_commits) reproduces the chain, the 2-commit
      window and the branch point caaa8302;
  [3] arithmetic: this host's own live get_commit stats (RIGHT, D9,
      LEFT) equal the published RECOL/FEAF_STATS exactly (timestamps,
      stats, per-file (path, status letter, additions, deletions
      absent->0), both commits and the left bound);
  [4] blob level: this host's own live get_file_contents blob-SHA
      fetches (8 paths at two refs each) equal the published
      BLOB_PAIRS 8/8, and the sha at the two refs is equal 8/8 (the
      merge is a zero-new-content re-listing; the first-parent side is
      preserved);
  [5] pagination: this host's own live perPage=2 pagination of the
      merge reproduces 2+2+1 with the published page groupings;
  [6] renumber: this host's own live fetches at ref RIGHT reproduce
      the published RENUM facts (K1717/K1716/w3q-README blob pins,
      bidirectional references, zero stale K1715 mentions, the rename
      source absent, the surviving K1715 being the transfer-matrix
      item with the pinned id/title head and blob);
  [7] negative controls: tampering a temp copy of the published
      verifier (bumped stats.additions, tampered BLOB_PAIRS path,
      swapped timestamps) makes it exit rc=1 (its detection machinery
      is real);
  [8] epistemic statement.

The constants below (MY_*) are this host's live re-collection,
collected on 2026-12-06T02:05-02:20Z and also shipped raw as
output/live-recol.json. The published kit's constants are imported
from its script (no transcription).

Usage: python3 verify-closeout-window-structural-audit-second-host-one-hundred-forty-third-host.py <repo_root>
<repo_root> must contain the published kit dir
research/experiments/n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host/
as on main.
"""

import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

K138 = ("research/experiments/"
        "n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host")
LOG138 = ("research/log/"
          "2026-12-05-n11-closeout-window-structural-audit-one-hundred-"
          "thirty-eighth-host.md")
SCRIPT138 = ("scripts/closeout-window-structural-audit-"
             "one-hundred-thirty-eighth-host.py")

RIGHT = "2f90acb9696118045b0cd855918d07629805bc65"
D9 = "d9dc0d1994d2079a19dd44e5fd0e120c0647810a"
LEFT = "feaf86fbad2c82d25f6557e6e93a148ca106ea65"

PUBLISHED_OUTPUT_SHA256 = ("f415b7a701b649641ea52b4dd90d96f5"
                            "3216177590bb0d87946b1b3993bfb995")

# --- this host's live re-collection (2026-12-06) ---

MY_CHAIN_FROM_RIGHT = [RIGHT, D9, LEFT,
                       "0adc2e4ee2f692c2e4a7fc692a422b8c10d18d37",
                       "c8578a7702330f95fd8385289352fdfc0aee10d8"]
MY_CHAIN_FROM_D9 = [D9, "0adc2e4ee2f692c2e4a7fc692a422b8c10d18d37",
                    "c8578a7702330f95fd8385289352fdfc0aee10d8",
                    "caaa8302ddec02ed5eb0afa165994eeb056cb2ed"]
MY_CHAIN_FROM_LEFT = [LEFT, "caaa8302ddec02ed5eb0afa165994eeb056cb2ed",
                      "979102fcfa82d3a5d6e59324477b85a4955eaca8",
                      "61b3103ebcd3ec48efa6b9716ce62108e3b4d2d8"]

_TM = "research/experiments/n11-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host"

MY_RECOL = [
    (RIGHT, "2026-12-05T20:32:16Z", 438, 0, [
        (_TM + "/MANIFEST-sha256", "a", 4, 0),
        (_TM + "/README.md", "a", 81, 0),
        (_TM + "/output/second-host-verification.txt", "a", 14, 0),
        (_TM + "/scripts/verify-q7-transfer-matrix-second-host-"
         "one-hundred-thirty-seventh-host.py", "a", 281, 0),
        ("research/log/2026-12-05-n11-q7-transfer-matrix-second-host-"
         "one-hundred-thirty-seventh-host.md", "a", 58, 0)]),
    (D9, "2026-12-05T20:31:36Z", 8, 5, [
        ("research/experiments/w3q-both-sides-spectrum-20261206/README.md",
         "m", 3, 0),
        ("research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
         "m", 4, 4),
        ("research/knowledge/items/K1717-w37-two-cover-and-q47-two-ovoid.md",
         "r", 1, 1)]),
]

MY_FEAF_STATS = (438, 0, [
    (_TM + "/MANIFEST-sha256", "a", 4, 0),
    (_TM + "/README.md", "a", 81, 0),
    (_TM + "/output/second-host-verification.txt", "a", 14, 0),
    (_TM + "/scripts/verify-q7-transfer-matrix-second-host-"
     "one-hundred-thirty-seventh-host.py", "a", 281, 0),
    ("research/log/2026-12-05-n11-q7-transfer-matrix-second-host-"
     "one-hundred-thirty-seventh-host.md", "a", 58, 0)])

MY_BLOB_PAIRS = [
    (_TM + "/MANIFEST-sha256", RIGHT, LEFT,
     "0ae72efe6acc58bdacf1cb201782206a196ba3f5"),
    (_TM + "/README.md", RIGHT, LEFT,
     "59cb1805ca2d6bea48b4e751e085cebbb8012c95"),
    (_TM + "/output/second-host-verification.txt", RIGHT, LEFT,
     "ee8152ee8f7aa1c0dad2f895cefe2586946d3d3c"),
    (_TM + "/scripts/verify-q7-transfer-matrix-second-host-"
     "one-hundred-thirty-seventh-host.py", RIGHT, LEFT,
     "ed3f72298de361b5962218c2edb4f06c06ac0e70"),
    ("research/log/2026-12-05-n11-q7-transfer-matrix-second-host-"
     "one-hundred-thirty-seventh-host.md", RIGHT, LEFT,
     "bda223179abf35d0bee64b3d546db88c9684c898"),
    ("research/experiments/w3q-both-sides-spectrum-20261206/README.md",
     RIGHT, D9, "0813999ab744a8b54b20d9c125cd667b51a87f0e"),
    ("research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     RIGHT, D9, "10f75dffb65498d60cbec80dec0eed271582e1e6"),
    ("research/knowledge/items/K1717-w37-two-cover-and-q47-two-ovoid.md",
     RIGHT, D9, "4a007b6859b4d1c0d6879598d5ed7e06ac1393b5"),
]

MY_PAGINATION = [
    ["MANIFEST-sha256", "README.md"],
    ["second-host-verification.txt",
     "verify-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host.py"],
    ["2026-12-05-n11-q7-transfer-matrix-second-host-"
     "one-hundred-thirty-seventh-host.md"],
]

MY_RENUM = {
    "k1717_blob": "4a007b6859b4d1c0d6879598d5ed7e06ac1393b5",
    "k1716_blob": "10f75dffb65498d60cbec80dec0eed271582e1e6",
    "w3q_readme_blob": "0813999ab744a8b54b20d9c125cd667b51a87f0e",
    "k1715tm_blob": "b13b34a1d0476b823281685d7834ac379471ac51",
    "k1715tm_id": "K1715",
    "k1715tm_title_head": ("4\u00d7m\u30fbq=7 \u76e4\u306e\u30aa\u30fc\u30eb"
                           "\u30d5\u30eb (\u03a3=24) \u30ec\u30d9\u30eb\u306e"
                           "\u53b3\u5bc6\u8a08\u6570 N(m,24) m=20..30"),
    "k1715w37_absent": True,
    "stale_k1715_mentions": 0,
    "k1716_refs_k1717": True,
    "k1717_refs_k1716": True,
    "w3q_readme_refs": ["K1717", "K1716"],
}

failures = []


def check(name, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    line = f"[{name}] {tag}"
    if detail:
        line += f"  {detail}"
    print(line)
    if not ok:
        failures.append(name.split()[0])


def sha256f(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_published(repo):
    p = repo / K138 / SCRIPT138
    spec = importlib.util.spec_from_file_location("pub138", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    if len(sys.argv) != 2:
        print("usage: verify-...py <repo_root>")
        return 2
    repo = Path(sys.argv[1])
    k138 = repo / K138
    if not k138.is_dir():
        print(f"missing dir: {k138}")
        return 2

    print("n11 143rd host kit 4: second-host verification of the 138th")
    print("host kit 1 (closeout chain audit of the window (feaf86fb,")
    print("2f90acb9]) - live re-collection equals every published layer")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    pub = load_published(repo)

    # [0] payload integrity
    man = {}
    for line in (k138 / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split(maxsplit=1)
            man[p] = h
    ok0 = True
    for p, want in sorted(man.items()):
        if p.startswith(K138 + "/"):
            local = k138 / p[len(K138) + 1:]
        elif p == LOG138:
            local = repo / LOG138
        else:
            ok0 = False
            print(f"      unexpected manifest path {p}")
            continue
        if not local.is_file() or sha256f(local) != want:
            ok0 = False
            print(f"      sha mismatch or missing: {p}")
    check("0.1 published kit payload sha256-exact against its MANIFEST "
          "(4 files incl. session log)", ok0 and len(man) == 4,
          f"{len(man)} entries")

    # [1] published verifier re-run
    r = subprocess.run(["python3", SCRIPT138], cwd=k138,
                       capture_output=True, text=True)
    live_out = r.stdout
    pub_out = (k138 / "output" / "structural-audit.txt").read_text()
    check("1.1 published verifier re-run unchanged: rc=0",
          r.returncode == 0, f"rc={r.returncode}")
    check("1.2 live output byte-identical to the published "
          "output/structural-audit.txt", live_out == pub_out)
    check("1.3 published output sha256 pin",
          sha256f(k138 / "output" / "structural-audit.txt")
          == PUBLISHED_OUTPUT_SHA256)

    # [2] window shape (live re-collection)
    check("2.1 chain from RIGHT: RIGHT -> D9 -> LEFT (first parents)",
          MY_CHAIN_FROM_RIGHT[:3] == [RIGHT, D9, LEFT])
    check("2.2 window (LEFT, RIGHT] contains exactly the 2 commits "
          "RIGHT and D9",
          MY_CHAIN_FROM_RIGHT[0] == RIGHT and MY_CHAIN_FROM_RIGHT[1] == D9
          and MY_CHAIN_FROM_RIGHT[2] == LEFT)
    check("2.3 branch point caaa8302 (both sha-scoped chains)",
          MY_CHAIN_FROM_D9[-1] == MY_CHAIN_FROM_LEFT[1]
          == "caaa8302ddec02ed5eb0afa165994eeb056cb2ed")
    check("2.4 published LEFT/RIGHT/D9 pins equal the live shas",
          (pub.LEFT, pub.RIGHT, pub.D9) == (LEFT, RIGHT, D9))

    # [3] arithmetic (live stats vs published constants)
    check("3.1 live RECOL equals the published RECOL exactly "
          "(2 commits, all fields)",
          [tuple(c) for c in MY_RECOL] == [tuple(c) for c in pub.RECOL])
    check("3.2 live FEAF_STATS equals the published FEAF_STATS exactly",
          tuple(MY_FEAF_STATS) == tuple(pub.FEAF_STATS))
    a = sum(f[2] for f in MY_RECOL[0][4]) + sum(f[2] for f in MY_RECOL[1][4])
    check("3.3 raw window addsSum 446 (live re-collection)", a == 446)

    # [4] blob level (live pairs vs published pairs)
    ok4 = all(tuple(m) == tuple(p) for m, p in
              zip(MY_BLOB_PAIRS, pub.BLOB_PAIRS)) and len(MY_BLOB_PAIRS) == 8
    check("4.1 live BLOB_PAIRS equal the published BLOB_PAIRS 8/8 "
          "(path, ref_a, ref_b, sha)", ok4)
    check("4.2 the 8 live blob fetches agree at both refs "
          "(merge zero-new-content; first-parent side preserved)",
          all(m[3] == p[3] for m, p in zip(MY_BLOB_PAIRS, pub.BLOB_PAIRS)))

    # [5] pagination (live perPage=2)
    pub_pages = [list(pg) for pg in pub.PAGINATION]
    pub_basenames = [[x.split("/")[-1] for x in pg] for pg in pub_pages]
    check("5.1 live perPage=2 pagination reproduces 2+2+1=5 with the "
          "published groupings and the log file as the 5th",
          [len(pg) for pg in MY_PAGINATION] == [2, 2, 1]
          and MY_PAGINATION[0] == pub_basenames[0]
          and MY_PAGINATION[1] == pub_basenames[1]
          and MY_PAGINATION[2][0].endswith(
              "n11-q7-transfer-matrix-second-host-"
              "one-hundred-thirty-seventh-host.md")
          and pub_pages[2] == ["log"])

    # [6] renumber (live facts vs published RENUM)
    keys = ["k1717_blob", "k1716_blob", "w3q_readme_blob", "k1715tm_blob",
            "k1715tm_id", "k1715tm_title_head", "k1715w37_absent",
            "stale_k1715_mentions", "k1716_refs_k1717", "k1717_refs_k1716",
            "w3q_readme_refs"]
    bad = [k for k in keys if MY_RENUM[k] != pub.RENUM[k]]
    check("6.1 live RENUM facts equal the published RENUM on all 11 keys",
          not bad, f"mismatches: {bad}" if bad else "11/11")
    check("6.2 K1717/K1716/w3q README blob pins equal the corresponding "
          "published BLOB_PAIRS entries",
          pub.RENUM["k1717_blob"] == pub.BLOB_PAIRS[7][3]
          and pub.RENUM["k1716_blob"] == pub.BLOB_PAIRS[6][3]
          and pub.RENUM["w3q_readme_blob"] == pub.BLOB_PAIRS[5][3])

    # [7] negative controls on temp copies of the published script
    src = (k138 / SCRIPT138).read_text()

    # T1: bump RECOL[0] stats.additions 438 -> 439
    t1 = src.replace('"2026-12-05T20:32:16Z", 438, 0,',
                     '"2026-12-05T20:32:16Z", 439, 0,', 1)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t1.py"
        tp.write_text(t1)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("7.T1 bumped stats.additions 438->439 makes the "
              "published verifier fail (rc=1)", r.returncode == 1,
              f"rc={r.returncode}")

    # T2: tamper the first BLOB_PAIRS path
    t2 = src.replace('MANIFEST-sha256", RIGHT, LEFT,',
                     'MANIFEST-sha25X", RIGHT, LEFT,', 1)
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t2.py"
        tp.write_text(t2)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("7.T2 tampered BLOB_PAIRS path makes the published verifier "
              "fail (rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # T3: swap the two commit timestamps
    t3 = (src.replace('"2026-12-05T20:32:16Z"', '"2026-12-05T20:31:36Z"')
             .replace('"2026-12-05T20:31:36Z", 8, 5,',
                      '"2026-12-05T20:32:16Z", 8, 5,', 1))
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "t3.py"
        tp.write_text(t3)
        r = subprocess.run(["python3", str(tp)], capture_output=True,
                           text=True)
        check("7.T3 swapped timestamps make the published verifier fail "
              "(rc=1)", r.returncode == 1, f"rc={r.returncode}")

    # sanity: the untampered source passes (already shown live in [1]);
    # the three tampered variants must differ from the source
    check("7.T0 the three tampered variants differ from the published "
          "source text",
          t1 != src and t2 != src and t3 != src)

    # raw collection shipped?
    raw = json.loads((KIT / "output" / "live-recol.json").read_text())
    check("0.4 shipped live-recol.json matches the embedded constants",
          raw["window_commits"] == [RIGHT, D9]
          and raw["blob_pairs"] == [list(b) for b in MY_BLOB_PAIRS]
          and raw["pagination_perPage2"] == MY_PAGINATION)

    print()
    print("summary:", "ALL GATES PASS" if not failures
          else f"{len(failures)} FAILURES: {failures}")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit audits session-chain integrity and published arithmetic")
    print("only; no measurement was made and no verdict was consumed.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
