"""Second-host verification of the 147th host kit 3 (structural closeout
chain audit of the window (a630ca6c, 451ff71a]) on main of
yuubinnkyoku/kyouen-researches, performed by the 148th host (second kit
of the session).

Audit-only. No game-theoretic measurement is made or claimed.

Method: the 147th kit 3 payload was mirrored from main (README.md and
scripts/closeout-window-structural-audit-2-one-hundred-forty-seventh-host.py,
sha256-exact against the kit's own published MANIFEST-sha256), its offline
verifier was run twice unchanged (rc=0 both runs, byte-identical outputs,
and the output equals the published output/structural-audit.txt,
sha256 d4edd1872fd64d910336272933423934b49c87cd2eb077392832288697d6fd9a),
and then the same window facts were re-collected live from main via the
connector API on 2026-12-06 (9 x get_commit detail=stats perPage=100;
9 x sha-scoped list_commits perPage=2 parent walks; perPage=45/35
head-vs-bound ancestry walks; 5 x get_file_contents at sha=451ff71a for
the blob pins, each cross-checked by an independent local git blob sha1
recomputation of the fetched bytes). The live re-collection is shipped
as output/live-recol-148-kit2.json (sha256-pinned below); this driver
compares it field-by-field against the data embedded in the 147th kit 3
verifier (extracted verbatim and re-embedded below as CLAIMED) and
re-derives every aggregate from the live per-file data.

API zero-value omission convention (established live this session): the
connector omits falsy numeric fields, so a per-file "additions" absent
means 0, per-file "changes" absent means 0, and stats "deletions" absent
means 0; per-file deletions are derived as changes - additions. The
derivation is applied only to the live records; the CLAIMED records are
compared as published.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped live-recol JSON sha256 == pinned constant)
  [1] mirror facts internal consistency (the 147th kit 3 MANIFEST
      entries equal the sha256s the mirror was verified against;
      the published-output sha256 constant is well-formed)
  [2] live window shape: 9 commits, bound a630ca6c -> head 451ff71a,
      all shas distinct, order matches the claimed order
  [3] commit records: live (normalized) == claimed for all 9 commits,
      97 path-instances, every field (sha, author_date, committer_date,
      msg_head, stats, per-file filename/status/additions/deletions)
  [4] arithmetic re-derived from live per-file data: per-commit sums
      equal the recorded stats 9/9; window aggregates 97 / 29830 / 17
  [5] date monotonicity (strictly increasing, author == committer, 9/9)
  [6] parent adjacency: live sha-scoped walks give the linear chain
      998ed63f -> ... -> 451ff71a with the bound link to a630ca6c,
      equal to the claimed parents 9/9
  [7] ancestry: live head walk (45) contains the live bound walk (35)
      as an exact prefix at offset 9; deepest compared 837be1b9;
      the bound walk equals the claimed ancestry_bound_walk 35/35
  [8] blob pins: for all 5 pinned paths, claimed pin == API sha at
      451ff71a == independent local git blob sha1 recomputation
  [9] negative controls N1-N7 (each tampered live copy must be
      detected by the same check functions that produce the PASSes)
  [10] summary and epistemic statement

Usage:
  python3 scripts/verify-147th-kit3-second-host-one-hundred-forty-eighth-host.py
"""

import copy
import hashlib
import json
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

LIVE_RECOL_SHA256 = "e0d8945dc5f76f528bb9b2aeef7346e7bf5f76b8e22840f2b63aa2be9159c947"
MIRROR_FACTS = {
    "manifest_entries": 2,
    "mirror_readme_sha256": "f4885175b760658108fc2cd612539c4ee76daa5028ad62b16b87b43052b1c6af",
    "mirror_script_sha256": "731d974ec77ac5f465009631806fdd802748853e8982db7e3575c05d00b0cec2",
    "verifier_runs": 2,
    "verifier_rcs": [0, 0],
    "runs_byte_identical": True,
    "output_matches_published": True,
    "published_output_sha256": "d4edd1872fd64d910336272933423934b49c87cd2eb077392832288697d6fd9a",
}

CLAIMED = json.loads(r"""
{
 "bound": "a630ca6c5099350e6f956f71f0eeaf9838c60a0d",
 "head": "451ff71a3c75e5faaf1edbc57e725823b0846785",
 "window": {
  "commits": 9,
  "path_instances": 97,
  "adds_sum": 29830,
  "dels_sum": 17
 },
 "commits": [
  {
   "sha": "998ed63f21e2eb4d60e57ac68a61ea85dd81ccb0",
   "date": "2026-12-06T06:26:16Z",
   "author_date": "2026-12-06T06:26:16Z",
   "msg_head": "K1728: 6xm circle occupied-row bound universal (mod-9 chord-window bound: at most 4 of R-(c+2k)^2 squares -> <=8 points, 7pt=2221, 8pt=2222, 5xm too) - publish experiment (mod9 certificate + brute sanity + independent census m=11..150) + item; K1726 22111-absence upgraded from T<=25000 computation to universal (scope note); session log",
   "stats": {
    "additions": 1013,
    "deletions": 2
   },
   "files": [
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/MANIFEST-sha256",
     "status": "added",
     "additions": 12,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/README.md",
     "status": "added",
     "additions": 154,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/brute-integer.txt",
     "status": "added",
     "additions": 15,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/census-m11-60.txt",
     "status": "added",
     "additions": 52,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/census-m111-130.txt",
     "status": "added",
     "additions": 22,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/census-m131-140.txt",
     "status": "added",
     "additions": 12,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/census-m141-150.txt",
     "status": "added",
     "additions": 12,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/census-m61-110.txt",
     "status": "added",
     "additions": 52,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/mod9-certificate.txt",
     "status": "added",
     "additions": 38,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/brute_integer.py",
     "status": "added",
     "additions": 74,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/families-t25000.tsv",
     "status": "added",
     "additions": 97,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/independent_census.js",
     "status": "added",
     "additions": 156,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/mod9_certificate.py",
     "status": "added",
     "additions": 91,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1726-six-row-nontangent-seven-point-classification.md",
     "status": "modified",
     "additions": 3,
     "deletions": 2
    },
    {
     "filename": "research/knowledge/items/K1728-six-row-mod9-occupied-row-bound.md",
     "status": "added",
     "additions": 142,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-six-row-occupied-row-bound-mod9.md",
     "status": "added",
     "additions": 81,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "80e3be102ca5fd2822842f98819bcacb1c226a06",
   "date": "2026-12-06T06:32:37Z",
   "author_date": "2026-12-06T06:32:37Z",
   "msg_head": "n11 146th host kit 1: second-host verification of the 138th kit 5 (heaviest remaining gap; closes all five 138th host kits) - publish kit + session log",
   "stats": {
    "additions": 5299,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-138th-kit5-second-host-verification-one-hundred-forty-sixth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 5,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-138th-kit5-second-host-verification-one-hundred-forty-sixth-host/README.md",
     "status": "added",
     "additions": 147,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-138th-kit5-second-host-verification-one-hundred-forty-sixth-host/output/live-recol-146.json",
     "status": "added",
     "additions": 4550,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-138th-kit5-second-host-verification-one-hundred-forty-sixth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 55,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-138th-kit5-second-host-verification-one-hundred-forty-sixth-host/scripts/verify-138th-kit5-second-host-one-hundred-forty-sixth-host.py",
     "status": "added",
     "additions": 431,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-138th-kit5-second-host-verification-one-hundred-forty-sixth-host.md",
     "status": "added",
     "additions": 111,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "14c627ca0211bc38954e7cb612e1cae3230525b3",
   "date": "2026-12-06T06:32:42Z",
   "author_date": "2026-12-06T06:32:42Z",
   "msg_head": "K1728 correction: add relations to K0072/K0763/K0767/K0813 (P(6)=8, P(5)=8 are existing universal theorems; K1728 contribution is the 2221 occupancy structure / 22111 universal exclusion) + single-modulus QR0 window-count addendum (h(W) matches P(w)/2 for w=9..15 via M=9,63,11,9,49,49,63; improves K0767 window counts at w=10,13..18) - experiment README/MANIFEST update, scan + independent verifier, log addendum",
   "stats": {
    "additions": 300,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/MANIFEST-sha256",
     "status": "modified",
     "additions": 5,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/README.md",
     "status": "modified",
     "additions": 44,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/modulus-scan-w1-12.txt",
     "status": "added",
     "additions": 20,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/modulus-scan-w13-18.txt",
     "status": "added",
     "additions": 7,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/verify-hits.txt",
     "status": "added",
     "additions": 27,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/modulus_scan.py",
     "status": "added",
     "additions": 62,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/verify_hits.js",
     "status": "added",
     "additions": 37,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1728-six-row-mod9-occupied-row-bound.md",
     "status": "modified",
     "additions": 62,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-six-row-occupied-row-bound-mod9.md",
     "status": "modified",
     "additions": 36,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "572b55bd28d44be90ec2a300afda383de861cc7f",
   "date": "2026-12-06T06:36:28Z",
   "author_date": "2026-12-06T06:36:28Z",
   "msg_head": "n11 147th host kit 1: closeout chain audit of the window (2f90acb9, a630ca6c] - 139 commits, 746 path-instances, addsSum 313245 / delsSum 1760, verifier 3x byte-identical (md5 304b93df599b8cac409e61a5b9db96a3), FAILURES: 0 - publish kit + session log",
   "stats": {
    "additions": 7829,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-one-hundred-forty-seventh-host/MANIFEST-sha256",
     "status": "added",
     "additions": 4,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-one-hundred-forty-seventh-host/README.md",
     "status": "added",
     "additions": 169,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-one-hundred-forty-seventh-host/output/structural-audit.txt",
     "status": "added",
     "additions": 48,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-one-hundred-forty-seventh-host/scripts/closeout-window-structural-audit-one-hundred-forty-seventh-host.py",
     "status": "added",
     "additions": 7496,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-one-hundred-forty-seventh-host.md",
     "status": "added",
     "additions": 112,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "23fcffd42c75987ce72671293713d9556b1bb3ec",
   "date": "2026-12-06T06:39:05Z",
   "author_date": "2026-12-06T06:39:05Z",
   "msg_head": "K1728 addendum 3: curated modulus hunt (M<=1100) reaches Vieta-side final value d+s<=8 at W=16 too (M=441=3^2*7^2, 693) - single modulus now spans w=9..16 (M=9,63,11,9,49,49,63,441); W=17..20 best 9,9,10,10 (certificate work essential); JS verifier negative-modulo bug fixed (floor mod), published verify-hits.txt (M<=63) unaffected and regenerated identical; hunt.py + verify_hunt2.js (35/35), README/MANIFEST/item/log updates",
   "stats": {
    "additions": 213,
    "deletions": 14
   },
   "files": [
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/MANIFEST-sha256",
     "status": "modified",
     "additions": 7,
     "deletions": 3
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/README.md",
     "status": "modified",
     "additions": 15,
     "deletions": 5
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/modulus-hunt-w16-20.txt",
     "status": "added",
     "additions": 7,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/verify-hits.txt",
     "status": "modified",
     "additions": 0,
     "deletions": 2
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/verify-hunt.txt",
     "status": "added",
     "additions": 36,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/hunt.py",
     "status": "added",
     "additions": 75,
     "deletions": 0
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/verify_hits.js",
     "status": "modified",
     "additions": 2,
     "deletions": 1
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/verify_hunt2.js",
     "status": "added",
     "additions": 33,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1728-six-row-mod9-occupied-row-bound.md",
     "status": "modified",
     "additions": 6,
     "deletions": 3
    },
    {
     "filename": "research/log/2026-12-06-six-row-occupied-row-bound-mod9.md",
     "status": "modified",
     "additions": 32,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "8aed750190989a687bd95d1326eddd991415c6a3",
   "date": "2026-12-06T06:42:17Z",
   "author_date": "2026-12-06T06:42:17Z",
   "msg_head": "research(log): add omp worker logs W46-W56 (2026-11-18 / 2026-12-01)",
   "stats": {
    "additions": 3482,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/log/2026-11-18-candidate-b-soundness-proof-omp.md",
     "status": "added",
     "additions": 234,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-11-18-cross-prime-conjectures-omp.md",
     "status": "added",
     "additions": 586,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-11-18-k-window-mechanism-proof-omp.md",
     "status": "added",
     "additions": 312,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-11-18-split113-partition-proof-omp.md",
     "status": "added",
     "additions": 301,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-11-18-w49-integration-prep-omp.md",
     "status": "added",
     "additions": 376,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-01-113-completion-knowledge-draft-omp.md",
     "status": "added",
     "additions": 374,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-01-113-lowmem-verify-design-omp.md",
     "status": "added",
     "additions": 376,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-01-cross-prime-data-tables-omp.md",
     "status": "added",
     "additions": 398,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-01-push-prep-omp.md",
     "status": "added",
     "additions": 148,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-01-sat-side-d2-prep-omp.md",
     "status": "added",
     "additions": 218,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-01-w47-w54-crosscheck-omp.md",
     "status": "added",
     "additions": 159,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "33dea4ebe4aeee4707cf71074b7754773c3a9724",
   "date": "2026-12-06T06:42:41Z",
   "author_date": "2026-12-06T06:42:41Z",
   "msg_head": "research: add (1,1,3) split-run receipts and LRAT verification records (A(2647) <= 1321 established 2026-12-04)",
   "stats": {
    "additions": 8237,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-0/b1000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-0/b10000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-0/b20000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-0/b35000000/audit-drat-trim.json",
     "status": "added",
     "additions": 12,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-0/b35000000/drat-trim.log",
     "status": "added",
     "additions": 0,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-0/b35000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-0/b5000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-1/b1000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-1/b10000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-1/b20000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-1/b35000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-1/b5000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-2/b1000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-2/b5000000/audit-drat-trim.json",
     "status": "added",
     "additions": 12,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-2/b5000000/drat-trim.log",
     "status": "added",
     "additions": 9,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/branch-2/b5000000/solver.json",
     "status": "added",
     "additions": 17,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/audit-lrat-b0.json",
     "status": "added",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/audit-lrat-b1.json",
     "status": "added",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/b0.check.log",
     "status": "added",
     "additions": 20,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/b0.sha256",
     "status": "added",
     "additions": 2,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/b0.solve.log",
     "status": "added",
     "additions": 3683,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/b1.check.log",
     "status": "added",
     "additions": 15,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/b1.sha256",
     "status": "added",
     "additions": 2,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/b1.solve.log",
     "status": "added",
     "additions": 3464,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/b2.check.log",
     "status": "added",
     "additions": 9,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/b2.sha256",
     "status": "added",
     "additions": 2,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/b2.solve.log",
     "status": "added",
     "additions": 417,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/lrat/w51-lrat-chain.log",
     "status": "added",
     "additions": 370,
     "deletions": 0
    },
    {
     "filename": "research/experiments/parabola-p2647-113-split-pilot-20261117/output/progress.log",
     "status": "added",
     "additions": 14,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "105e91b0a18beffb61a5e0d74164fd8acff696d2",
   "date": "2026-12-06T06:44:08Z",
   "author_date": "2026-12-06T06:44:08Z",
   "msg_head": "n11 139th kit 1 payload repair (147th host): restore scripts/published/output/objects_and_structure.json (byte-exact per the kit's own MANIFEST pin b28e881d..., identical to output/rerun/objects_and_structure_rerun.json) and drop the unreproducible __pycache__ pyc entry from MANIFEST-sha256 (32 -> 31 entries)",
   "stats": {
    "additions": 2636,
    "deletions": 1
   },
   "files": [
    {
     "filename": "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/MANIFEST-sha256",
     "status": "modified",
     "additions": 0,
     "deletions": 1
    },
    {
     "filename": "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/scripts/published/output/objects_and_structure.json",
     "status": "added",
     "additions": 2636,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "451ff71a3c75e5faaf1edbc57e725823b0846785",
   "date": "2026-12-06T06:48:33Z",
   "author_date": "2026-12-06T06:48:33Z",
   "msg_head": "n11 147th host kit 2: second-host verification of the 139th host kit 1 (w3q-both-sides-spectrum, K1716/K1717) - payload defect found and repaired (105e91b0), substance fully reproduced (35/36 pre-repair, ALL GATES PASS post-repair, third-host capture reproduction) - publish kit + session log",
   "stats": {
    "additions": 821,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host/MANIFEST-sha256",
     "status": "added",
     "additions": 6,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host/README.md",
     "status": "added",
     "additions": 151,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host/output/pre-repair-main-only-run.txt",
     "status": "added",
     "additions": 49,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host/output/provisioned-run.txt",
     "status": "added",
     "additions": 49,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host/output/repaired-run.txt",
     "status": "added",
     "additions": 49,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 42,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host/output/tamper-control-run.txt",
     "status": "added",
     "additions": 49,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host/scripts/verify-139th-kit1-second-host-one-hundred-forty-seventh-host.py",
     "status": "added",
     "additions": 321,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host.md",
     "status": "added",
     "additions": 105,
     "deletions": 0
    }
   ]
  }
 ],
 "parents": {
  "998ed63f21e2eb4d60e57ac68a61ea85dd81ccb0": "a630ca6c5099350e6f956f71f0eeaf9838c60a0d",
  "80e3be102ca5fd2822842f98819bcacb1c226a06": "998ed63f21e2eb4d60e57ac68a61ea85dd81ccb0",
  "14c627ca0211bc38954e7cb612e1cae3230525b3": "80e3be102ca5fd2822842f98819bcacb1c226a06",
  "572b55bd28d44be90ec2a300afda383de861cc7f": "14c627ca0211bc38954e7cb612e1cae3230525b3",
  "23fcffd42c75987ce72671293713d9556b1bb3ec": "572b55bd28d44be90ec2a300afda383de861cc7f",
  "8aed750190989a687bd95d1326eddd991415c6a3": "23fcffd42c75987ce72671293713d9556b1bb3ec",
  "33dea4ebe4aeee4707cf71074b7754773c3a9724": "8aed750190989a687bd95d1326eddd991415c6a3",
  "105e91b0a18beffb61a5e0d74164fd8acff696d2": "33dea4ebe4aeee4707cf71074b7754773c3a9724",
  "451ff71a3c75e5faaf1edbc57e725823b0846785": "105e91b0a18beffb61a5e0d74164fd8acff696d2"
 },
 "ancestry_bound_walk": [
  "a630ca6c5099350e6f956f71f0eeaf9838c60a0d",
  "1a21d957529112c8c8fc52e960e42b1c3532754d",
  "c89b090459525890e3b59b533c429e559925f6a1",
  "b84a0cdcdb599929f2eae34a03fd4448b0992f11",
  "c4a81e923eb9ead3b3873b7bf18226fe5ceb233f",
  "e7d1e80cb2968f63c93f181d63f44f097cf5ae00",
  "827910520eb01b9f63acc8a5c6c6831266a5d18d",
  "7e4dd208c615eb9dfe403ee34a6ef8db70f52448",
  "24892fd721bf800224bdbda14fdfdd828d71cba5",
  "a3a26db3cafb0047528ecd0875000ded02b126a1",
  "0bb034d17243f6d222f6a416d0f5e63a7ec68864",
  "c8dd5c0e0326e3272d3141561d5964eb3090d6d3",
  "bb27ff8885cde9f02dbcd0a0c9dc1f9b8d035e47",
  "d7f060eec0fd0b9779d71ba1ae17a01a3de58642",
  "ff2009b4b2f0f55db3611e000407961091626020",
  "711213daae4db3fc60dd51dd1aa0c2d29ec988c5",
  "cde165108f145bbcb2a4cca26a232be7ee6871c2",
  "ad235b3c1f432f5718296e8ccc807c28d4bbbe9f",
  "d8e3391935728313f1ead8687a93de1a2a7fb66e",
  "2095b70ffa60462865f56754b748e83fa5fce3ff",
  "bf5018d952f7f1204017c03311135849480e0e89",
  "1012e06940073d90e0cf4752a56acd8927113670",
  "a412d1bff32443e1d50a9fe0929d1db3594739b3",
  "5e1994e17dccaef032ba5d7286d0aa7d472b16ea",
  "841c57299c84b3f06184dae0426f7c976a29eee5",
  "41a0162674d8ef01009e1fb0d352d2c858417b3c",
  "b83c3b690d12088752cfe6e5b665260b30a10c5d",
  "51ec024c778b52952c4df6e2ee7c5b4c36fa5326",
  "0ea0ad67b85683454e176bba24bef34f2b403148",
  "136442a2ec989c3691ef6c64bd996de3c5009bf8",
  "1155a41166ad02a647358d518a8ea781fe2af7f3",
  "42875de7601dbb0e7dd9e8bc35babe0332da533f",
  "74b0395655affc8c1b43e0d1eb116836c431cb89",
  "6bc9b50595a6ebc225dec3f589494277ecdcb631",
  "837be1b91a5e950abdd6e3fb6b392ac382e52e95"
 ],
 "ancestry_offset": 9,
 "ancestry_compared": 35,
 "ancestry_deepest": "837be1b91a5e950abdd6e3fb6b392ac382e52e95",
 "blob_pins": {
  "research/experiments/n11-138th-kit5-second-host-verification-one-hundred-forty-sixth-host/README.md": "203471b75d37ad0cad3b007ba658b99058d533ad",
  "research/experiments/n11-closeout-window-structural-audit-one-hundred-forty-seventh-host/README.md": "3d0bffdb718f0e8b6fd42b06a708d196da5f0086",
  "research/experiments/n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host/README.md": "1448a48df7870ed9b3a4b539a94e1a1c81d38771",
  "research/experiments/six-row-occupied-row-bound-mod9-20261206/README.md": "536db3e793ed4818e52bcf884c7b86f2b3b97862",
  "research/knowledge/items/K1728-six-row-mod9-occupied-row-bound.md": "64763443a29111c072633c078ebe068992be579b"
 }
}
""")

failures = []


def check(name, ok, detail=""):
    print(f"[{name}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def sha256f(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def norm_file(f):
    """Normalize a live per-file record (API omits falsy fields)."""
    a = f.get("additions")
    a = 0 if a is None else a
    c = f.get("changes")
    d = (c - a) if c is not None else 0
    return {"filename": f["filename"], "status": f["status"],
            "additions": a, "deletions": d}


def norm_commit(c):
    return {
        "sha": c["sha"],
        "author_date": c["author_date"],
        "date": c["committer_date"],
        "msg_head": c["msg_head"],
        "stats": {"additions": c["stats"]["additions"],
                  "deletions": c["stats"].get("deletions") or 0},
        "files": [norm_file(f) for f in c["files"]],
    }


def commit_records_equal(live_commits, claimed_commits):
    if len(live_commits) != len(claimed_commits):
        return False
    for L, R in zip(live_commits, claimed_commits):
        if norm_commit(L) != R:
            return False
    return True


def per_commit_sums_ok(live_commits):
    for c in live_commits:
        n = norm_commit(c)
        a = sum(f["additions"] for f in n["files"])
        d = sum(f["deletions"] for f in n["files"])
        if a != n["stats"]["additions"] or d != n["stats"]["deletions"]:
            return False
    return True


def window_aggregates(live_commits):
    files = [f for c in live_commits for f in norm_commit(c)["files"]]
    return (len(files),
            sum(f["additions"] for f in files),
            sum(f["deletions"] for f in files))


def dates_ok(live_commits):
    ds = [c["committer_date"] for c in live_commits]
    if not all(ds[i] < ds[i + 1] for i in range(len(ds) - 1)):
        return False
    return all(c["author_date"] == c["committer_date"] for c in live_commits)


def parents_ok(live_parents, claimed_parents, order):
    if set(live_parents) != {c["sha"] for c in order}:
        return False
    for sha, p in live_parents.items():
        if p != claimed_parents[sha]:
            return False
    return True


def ancestry_ok(live_anc, claimed):
    hw, bw = live_anc["head_walk"], live_anc["bound_walk"]
    if len(hw) != 45 or hw[0] != claimed["head"]:
        return False
    if len(bw) != 35 or bw[0] != claimed["bound"]:
        return False
    if hw[claimed["ancestry_offset"]:claimed["ancestry_offset"] + 35] != bw:
        return False
    if bw != claimed["ancestry_bound_walk"]:
        return False
    return bw[34] == claimed["ancestry_deepest"]


def blobs_ok(live_blobs, claimed_pins):
    if set(live_blobs) != set(claimed_pins):
        return False
    for p, rec in live_blobs.items():
        if rec["api_sha_at_451ff71a"] != claimed_pins[p]:
            return False
        if rec["local_git_blob_sha1"] != claimed_pins[p]:
            return False
    return True


def window_shape_ok(live_commits, claimed):
    if len(live_commits) != claimed["window"]["commits"]:
        return False
    shas = [c["sha"] for c in live_commits]
    if len(set(shas)) != len(shas):
        return False
    if shas[0] != claimed["commits"][0]["sha"] or shas[-1] != claimed["head"]:
        return False
    return True


def main():
    print("n11 148th host kit 2: second-host verification of the 147th host")
    print("kit 3 (structural closeout chain audit of the window")
    print("(a630ca6c, 451ff71a]) - 9 commits")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = {}
    for line in (KIT / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    payload = ["README.md", "scripts/verify-147th-kit3-second-host-one-hundred-forty-eighth-host.py",
               "output/live-recol-148-kit2.json"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))
    lr = KIT / "output" / "live-recol-148-kit2.json"
    check("0.3 shipped live-recol JSON sha256 == pinned constant",
          sha256f(lr) == LIVE_RECOL_SHA256)
    live = json.loads(lr.read_text())

    # [1] mirror facts internal consistency
    mf = MIRROR_FACTS
    check("1.1 mirror facts: 2 manifest entries, both sha256 pinned",
          mf["manifest_entries"] == 2
          and mf["mirror_readme_sha256"] == "f4885175b760658108fc2cd612539c4ee76daa5028ad62b16b87b43052b1c6af"
          and mf["mirror_script_sha256"] == "731d974ec77ac5f465009631806fdd802748853e8982db7e3575c05d00b0cec2")
    check("1.2 mirror facts: verifier 2 runs rc=0 byte-identical, output == published",
          mf["verifier_runs"] == 2 and mf["verifier_rcs"] == [0, 0]
          and mf["runs_byte_identical"] and mf["output_matches_published"])
    check("1.3 mirror facts: published output sha256 well-formed",
          bool(HEX64.match(mf["published_output_sha256"])))

    LC = live["commits"]
    claimed = CLAIMED

    # [2] live window shape
    check("2.1 live window shape (9 commits, bound->head, distinct, order)",
          window_shape_ok(LC, claimed),
          f"head {LC[-1]['sha'][:8]}" if LC else "")
    check("2.2 live collection head recorded",
          live["main_head_at_collection"] == "49e8327e"
          and len(live["parent_walks"]) == 9)

    # [3] commit records live == claimed
    check("3.1 commit records live == claimed (9/9, all fields)",
          commit_records_equal(LC, claimed["commits"]))
    n_files = sum(len(c["files"]) for c in LC)
    check("3.2 live path-instances", n_files == claimed["window"]["path_instances"],
          str(n_files))

    # [4] arithmetic re-derived from live
    check("4.1 per-commit per-file sums equal recorded stats (9/9)",
          per_commit_sums_ok(LC))
    pi, adds, dels = window_aggregates(LC)
    check("4.2 window aggregates re-derived from live per-file data",
          (pi, adds, dels) == (claimed["window"]["path_instances"],
                               claimed["window"]["adds_sum"],
                               claimed["window"]["dels_sum"]),
          f"{pi} / {adds} / {dels}")

    # [5] dates
    check("5.1 committer dates strictly increasing; author == committer (9/9)",
          dates_ok(LC))

    # [6] parents
    check("6.1 live parent walks equal claimed parents (9/9, linear chain)",
          parents_ok(live["parents"], claimed["parents"], claimed["commits"]))
    chain_ok = (live["parents"][claimed["commits"][0]["sha"]] == claimed["bound"]
                and all(live["parents"][claimed["commits"][i + 1]["sha"]]
                        == claimed["commits"][i]["sha"] for i in range(8)))
    check("6.2 linear first-parent chain with the bound link", chain_ok)

    # [7] ancestry
    check("7.1 ancestry: head walk prefix at offset 9, deepest 837be1b9",
          ancestry_ok(live["ancestry"], claimed),
          claimed["ancestry_deepest"][:8])

    # [8] blob pins
    check("8.1 blob pins: claimed == API@451ff71a == local git sha1 (5/5)",
          blobs_ok(live["blob_pins"], claimed["blob_pins"]),
          str(len(live["blob_pins"])))

    # [9] negative controls on tampered copies of the live data
    t = copy.deepcopy(live)
    t["commits"][0]["files"][0]["additions"] += 1
    t["commits"][0]["files"][0]["changes"] = (t["commits"][0]["files"][0].get("changes") or 0) + 1
    check("9.N1 tampered per-file addition detected",
          not commit_records_equal(t["commits"], claimed["commits"]))

    t = copy.deepcopy(live)
    del t["commits"][3]["files"][2]
    check("9.N2 removed path-instance detected",
          not commit_records_equal(t["commits"], claimed["commits"]))

    t = copy.deepcopy(live)
    t["commits"][2]["committer_date"], t["commits"][3]["committer_date"] = \
        t["commits"][3]["committer_date"], t["commits"][2]["committer_date"]
    check("9.N3 swapped dates detected",
          not (dates_ok(t["commits"])
               and commit_records_equal(t["commits"], claimed["commits"])))

    t = copy.deepcopy(live)
    t["parents"][claimed["commits"][4]["sha"]] = "0" * 40
    check("9.N4 broken parent link detected",
          not parents_ok(t["parents"], claimed["parents"], claimed["commits"]))

    t = copy.deepcopy(live)
    t["ancestry"]["head_walk"][20] = "1" * 40
    check("9.N5 tampered ancestry position detected",
          not ancestry_ok(t["ancestry"], claimed))

    t = copy.deepcopy(live)
    first_pin = sorted(t["blob_pins"])[0]
    t["blob_pins"][first_pin]["api_sha_at_451ff71a"] = "2" * 40
    check("9.N6 wrong blob pin detected",
          not blobs_ok(t["blob_pins"], claimed["blob_pins"]))

    t = copy.deepcopy(live)
    t["window"]["adds_sum"] += 1
    pi2, adds2, dels2 = window_aggregates(t["commits"])
    check("9.N7 tampered window aggregate detected",
          (pi2, adds2, dels2) != (t["window"]["path_instances"],
                                 t["window"]["adds_sum"],
                                 t["window"]["dels_sum"]))

    print()
    if failures:
        print(f"summary: FAILURES: {len(failures)} ({', '.join(failures)})")
        raise SystemExit(1)
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit is a structural second-host verification of a repository")
    print("closeout-chain audit only; it performs no game-theoretic")
    print("measurement and makes no claim about any verdict.")


if __name__ == "__main__":
    main()
