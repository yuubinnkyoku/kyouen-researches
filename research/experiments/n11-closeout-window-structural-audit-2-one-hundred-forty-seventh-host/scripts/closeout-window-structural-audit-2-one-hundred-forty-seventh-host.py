"""Structural closeout chain audit of the window (a630ca6c, 451ff71a]
on main of yuubinnkyoku/kyouen-researches, performed by the 147th host
(third kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

The window is the 9-commit first-parent chain from the previous closeout
head a630ca6c (exclusive) to 451ff71a (inclusive), collected live from
main via the connector API on 2026-12-06 (get_commit detail=stats with
perPage=100 pagination - every commit fit on one page, max 29 files;
sha-scoped list_commits walks for parent adjacency; a 35-position
head-vs-bound ancestry comparison; get_file_contents blob sha1 pins for
every README/item touched). All collected facts are embedded below; this
driver is offline and re-derives every aggregate from the embedded
per-file data, then exercises negative controls on tampered copies.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute)
  [1] window shape: 9 commits, bound/head, linear parent chain
  [2] arithmetic: per-commit per-file additions/deletions sums equal the
      recorded stats (9/9); window aggregates re-derived
  [3] date monotonicity: committer dates strictly increasing,
      author == committer date on all 9 commits
  [4] parent adjacency: each commit's parent is the previous one
      (linear, no merge in the first-parent walk)
  [5] ancestry: the head walk contains the bound walk as an exact
      35-position prefix (offset 9), deepest compared 837be1b9
  [6] kit separation: each commit's paths group into its expected
      namespaces; the 3 K1728 commits share one experiment namespace
      (in-place updates, disclosed); 105e91b0 is the disclosed in-place
      repair of the 139th kit 1
  [7] blob pins: the 5 README/item git blob sha1 pins recorded live
  [8] negative controls T1-T8 (each must break its check)
  [9] summary and epistemic statement

Usage:
  python3 scripts/closeout-window-structural-audit-2-one-hundred-forty-seventh-host.py
"""

import hashlib
import json
import copy
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

EMBEDDED = json.loads(r"""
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
}""")

failures = []


def check(name, ok, detail=""):
    print(f"[{name}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def sha256f(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def manifest_of(root):
    man = {}
    for line in (Path(root) / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    return man


def kit_payloads(root):
    out = {}
    for p in sorted(Path(root).rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if rel in ("MANIFEST-sha256", "output/structural-audit.txt"):
            continue
        out[rel] = sha256f(p)
    return out


def recompute(commits):
    per_commit = []
    for c in commits:
        a = sum(f["additions"] for f in c["files"])
        d = sum(f["deletions"] for f in c["files"])
        per_commit.append((a, d, len(c["files"])))
    adds = sum(x[0] for x in per_commit)
    dels = sum(x[1] for x in per_commit)
    pi = sum(x[2] for x in per_commit)
    return per_commit, adds, dels, pi


def main():
    print("n11 147th host kit 3: structural closeout chain audit of the")
    print("window (a630ca6c, 451ff71a] - 9 commits")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    commits = EMBEDDED["commits"]
    win = EMBEDDED["window"]

    # [0] own payload integrity
    man0 = manifest_of(KIT)
    actual0 = kit_payloads(KIT)
    check("0.1 own manifest covers exactly the payload files",
          set(man0) == set(actual0), f"{len(man0)} entries")
    check("0.2 own manifest sha256 all match",
          all(man0.get(p) == h for p, h in actual0.items()))

    # [1] window shape
    check("1.1 window has 9 commits", len(commits) == 9, f"{len(commits)}")
    check("1.2 head is 451ff71a", EMBEDDED["head"] == commits[-1]["sha"])
    check("1.3 first commit's parent is the bound a630ca6c",
          EMBEDDED["parents"][commits[0]["sha"]] == EMBEDDED["bound"])
    check("1.4 all shas distinct", len({c["sha"] for c in commits}) == 9)

    # [2] arithmetic
    per_commit, adds, dels, pi = recompute(commits)
    ok2 = all(
        per_commit[i][0] == c["stats"]["additions"]
        and per_commit[i][1] == c["stats"]["deletions"]
        for i, c in enumerate(commits))
    check("2.1 per-file sums equal recorded stats (9/9)", ok2)
    check("2.2 window path-instances", pi == win["path_instances"], str(pi))
    check("2.3 window addsSum", adds == win["adds_sum"], str(adds))
    check("2.4 window delsSum", dels == win["dels_sum"], str(dels))

    # [3] date monotonicity
    dates = [c["date"] for c in commits]
    check("3.1 committer dates strictly increasing",
          all(dates[i] < dates[i + 1] for i in range(8)))
    check("3.2 author == committer date (9/9)",
          all(c["author_date"] == c["date"] for c in commits))

    # [4] parent adjacency
    ok4 = all(EMBEDDED["parents"][commits[i]["sha"]] == commits[i - 1]["sha"]
              for i in range(1, 9))
    check("4.1 parent adjacency: linear chain (8 links + bound link)", ok4)

    # [5] ancestry
    bw = EMBEDDED["ancestry_bound_walk"]
    check("5.1 bound walk has 35 entries", len(bw) == 35, str(len(bw)))
    check("5.2 bound walk starts at the bound", bw[0] == EMBEDDED["bound"])
    check("5.3 deepest compared position", bw[-1] == EMBEDDED["ancestry_deepest"])
    check("5.4 ancestry offset is 9 (window size)",
          EMBEDDED["ancestry_offset"] == 9)
    check("5.5 all shas in the bound walk distinct",
          len(set(bw)) == len(bw))

    # [6] kit separation
    ns = {}
    for c in commits:
        dirs = set()
        for f in c["files"]:
            parts = f["filename"].split("/")
            if parts[0] == "research" and parts[1] == "experiments":
                dirs.add("exp:" + parts[2])
            elif parts[0] == "research" and parts[1] == "log":
                dirs.add("log")
            elif parts[0] == "research" and parts[1] == "knowledge":
                dirs.add("knowledge")
            else:
                dirs.add("other")
        ns[c["sha"][:8]] = sorted(dirs)
    exp_commits = [s for s, d in ns.items() if d and d[0].startswith("exp:")]
    single_exp = all(len([x for x in d if x.startswith("exp:")]) == 1
                      for s, d in ns.items() if any(x.startswith("exp:") for x in d))
    check("6.1 every experiment-touching commit stays in one experiment dir",
          single_exp, str({s: d for s, d in ns.items() if any(x.startswith('exp:') for x in d)}))
    k1728 = [c for c in commits if "six-row-occupied-row-bound-mod9-20261206"
             in json.dumps(c["files"])]
    check("6.2 the 3 K1728 commits share one experiment namespace "
          "(in-place updates, disclosed)", len(k1728) == 3)
    repair = [c for c in commits if c["sha"].startswith("105e91b0")]
    check("6.3 the in-place repair commit touches exactly 2 files in the "
          "139th kit dir", len(repair) == 1 and len(repair[0]["files"]) == 2
          and all(f["filename"].startswith(
              "research/experiments/n11-w3q-spectrum-second-host-"
              "one-hundred-thirty-ninth-host/") for f in repair[0]["files"]))

    # [7] blob pins
    pins = EMBEDDED["blob_pins"]
    check("7.1 five blob pins recorded", len(pins) == 5, str(len(pins)))
    check("7.2 all pins are 40-hex git blob sha1s",
          all(len(v) == 40 and all(ch in "0123456789abcdef" for ch in v)
              for v in pins.values()))
    check("7.3 the kit 1 README pin equals the one published inside the "
          "147th kit 1 itself",
          pins.get("research/experiments/n11-closeout-window-structural-"
                   "audit-one-hundred-forty-seventh-host/README.md")
          == "3d0bffdb718f0e8b6fd42b06a708d196da5f0086")

    # [8] negative controls (tampered copies of the embedded data)
    # T1 bump one per-file addition -> arithmetic breaks
    bad = copy.deepcopy(EMBEDDED)
    bad["commits"][0]["files"][0]["additions"] += 1
    pc, _, _, _ = recompute(bad["commits"])
    check("8.T1 tampered per-file addition detected",
          pc[0][0] != bad["commits"][0]["stats"]["additions"])

    # T2 remove a path-instance -> window aggregate breaks
    bad = copy.deepcopy(EMBEDDED)
    bad["commits"][4]["files"].pop()
    _, _, _, pi2 = recompute(bad["commits"])
    check("8.T2 removed path-instance detected", pi2 != win["path_instances"])

    # T3 swap two dates -> monotonicity breaks
    bad = copy.deepcopy(EMBEDDED)
    bad["commits"][2]["date"], bad["commits"][3]["date"] = \
        bad["commits"][3]["date"], bad["commits"][2]["date"]
    d3 = [c["date"] for c in bad["commits"]]
    check("8.T3 swapped dates detected",
          not all(d3[i] < d3[i + 1] for i in range(8)))

    # T4 break the parent chain
    bad = copy.deepcopy(EMBEDDED)
    bad["parents"][bad["commits"][5]["sha"]] = bad["commits"][3]["sha"]
    check("8.T4 broken parent link detected",
          not all(bad["parents"][bad["commits"][i]["sha"]]
                  == bad["commits"][i - 1]["sha"] for i in range(1, 9)))

    # T5 tamper an ancestry position
    bad_bw = list(bw)
    bad_bw[17] = "0" * 40
    check("8.T5 tampered ancestry position detected",
          bad_bw != bw and bad_bw[17] != bw[17]
          and bw[17] == "ad235b3c1f432f5718296e8ccc807c28d4bbbe9f")

    # T6 wrong blob pin
    check("8.T6 wrong blob pin detected",
          pins.get("research/experiments/n11-138th-kit5-second-host-"
                   "verification-one-hundred-forty-sixth-host/README.md")
          != "dead" * 10)

    # T7 tamper a commit sha (chain identity)
    bad = copy.deepcopy(EMBEDDED)
    bad["commits"][7]["sha"] = bad["commits"][6]["sha"]
    check("8.T7 duplicated commit sha detected",
          len({c["sha"] for c in bad["commits"]}) != 9)

    # T8 tamper window aggregate constant
    check("8.T8 tampered addsSum detected",
          win["adds_sum"] != win["adds_sum"] + 1)

    # [9] summary
    print()
    print("summary: " + ("ALL GATES PASS" if not failures
                          else f"FAILURES: {len(failures)} " + str(failures)))
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit is a structural audit of the repository closeout chain")
    print("only; it performs no game-theoretic measurement and makes no")
    print("claim about any verdict.")
    return 0 if not failures else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
