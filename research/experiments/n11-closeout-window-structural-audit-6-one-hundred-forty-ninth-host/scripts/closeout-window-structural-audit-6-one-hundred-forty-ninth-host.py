"""Structural closeout chain audit of the window (22fd58ed, e8a6f2de]
on main of yuubinnkyoku/kyouen-researches, performed by the 149th host
(seventh kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

The smallest closeout window of the audit series so far: 2 commits,
fully linear - no merges, no side arms, and (in contrast to the
previous window) no bound bypass: the 2-commit first-parent chain of
the head (e8a6f2de -> 71ce8c48) reaches the bound 22fd58ed directly.
The window contains exactly one math-lane commit (71ce8c48, two new
research logs on W57 C1/C2 window conjectures) and this host's own
kit 6 push (e8a6f2de). The window head is this host's own push, so
the window is closed against further parallel-lane growth.

Continuity with the previous kit: the bound 22fd58ed was the HEAD of
the kit 6 window, and its commit record is pinned here against the
kit 6 shipped dataset (embedded below as KIT6_HEAD_RECORD; the kit 6
dataset sha256 at the head is recorded in the dataset). The bound
record collected fresh for this kit matches the kit 6 head record
field-for-field.

Merge-free determination: the connector get_commit does not expose
the parents array, so linearity is established by (a) chain links:
walk(M, perPage=3)[1] equals the recorded next chain entry (the
bound for the last chain commit); (b) the linear signature: for each
window commit M, walk(M,3)[2] equals the next entry's own walk-next
(the grandparent), which a merge with a second parent would not
satisfy; (c) the merges list is empty and the diff of each window
commit is its own payload (no second-side composition). A fake
merge injected into the merges list must be detected (N8).

API zero-value omission convention (established live in earlier
kits): the connector omits falsy numeric fields; absent per-file
additions/deletions and absent stats deletions mean 0.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped data JSON sha256 == pinned constant; shipped == embedded)
  [1] window shape: 2 commits (2 chain + 0 side), bound/head, all
      shas distinct; continuity: bound record == kit 6 head record
  [2] arithmetic: per-file sums equal the recorded stats (3/3
      including the bound record); window aggregates re-derived from
      the 2 window records only (8 / 2947 / 0)
  [3] dates: chain committer dates strictly decreasing toward the
      bound, author == committer on all 3, all 3 dates distinct
  [4] adjacency: chain walk-next links; the chain reaches the bound
      directly (no bypass)
  [5] merge-free: merges list empty; linear signature on both
      window commits
  [6] ancestry: head walk (25) shows the 2 window commits first, the
      bound at offset 2, then the bound walk (15) as an exact
      continuation; 15 positions compared, deepest 103f0df6
  [7] namespace hygiene: every path under research/; the kit commit
      confined to its own new experiment dir plus one log file; the
      math-lane commit is log-only
  [8] blob pins: 6 git blob sha1s at the head (the kit 6 payload),
      API sha == local recomputation
  [9] negative controls N1-N8 (each must break its check)
  [10] summary and epistemic statement

Usage:
  python3 scripts/closeout-window-structural-audit-6-one-hundred-forty-ninth-host.py
"""

import copy
import hashlib
import json
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

DATA_SHA256 = "bd8d7758e165c57d2c68bc1cf1728c603139de9ac3719c654958d7368c82cf48"

DATA = json.loads(r"""{
 "collected_at_utc": "2026-12-06",
 "main_head_at_collection": "b923c724a374b73cad31a92642fe9d5047de9710",
 "collection_note": "All facts collected live from main via the connector API on 2026-12-06, sha-pinned at the 149th host kit 6 push e8a6f2de (the window head); the main HEAD observed at collection was b923c724 (a math-lane merge landed minutes after the head, outside the window), and further parallel-lane commits (5ec13ec2, 7696dafb) were observed after collection - all outside the window, which is frozen at the head. Window fixed as (22fd58ed, e8a6f2de]. Smallest window of the audit series so far: 2 commits, linear (no merges, no side arms, no bound bypass - the chain reaches the bound directly).",
 "bound": "22fd58edd7bd588efab3b941863654d28d2eef8a",
 "head": "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
 "window": {
  "commits": 2,
  "chain": 2,
  "side": 0,
  "path_instances": 8,
  "adds_sum": 2947,
  "dels_sum": 0
 },
 "chain_head_first": [
  "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
  "71ce8c48deb52d2da17df8b8d629da06bf08e1ff"
 ],
 "side_arms": [],
 "commit_records": [
  {
   "sha": "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
   "author_date": "2026-12-06T08:28:21Z",
   "committer_date": "2026-12-06T08:28:21Z",
   "msg_head": "n11 149th host kit 6: structural closeout chain audit of the window (fe859c39, 22fd58ed] - 9 commits, 2 merges, first bound-bypass window of the series (chain exits to 43e45348, the bound's parent; bound reached via side arm 34aa3cae; merge f3683529 second side includes the bound commit, carried as bound_commit_record); 30 gates ALL PASS, negative controls N1-N9 (N9: bypass erased) all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN",
   "stats": {
    "additions": 2225,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 140,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 96,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/window-audit-data-149-kit6.json",
     "status": "added",
     "additions": 721,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-5-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 1180,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 85,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "71ce8c48deb52d2da17df8b8d629da06bf08e1ff",
   "author_date": "2026-12-06T08:17:02Z",
   "committer_date": "2026-12-06T08:17:02Z",
   "msg_head": "research(log): W57 C1/C2 window conjectures (C1 refuted as stated, C2 supported) and W58 X1/X2 lemmas (both open, Lemma S proved)",
   "stats": {
    "additions": 722,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/log/2026-12-06-c1-c2-window-conjectures-omp.md",
     "status": "added",
     "additions": 299,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-x1-x2-lemmas-omp.md",
     "status": "added",
     "additions": 423,
     "deletions": 0
    }
   ]
  }
 ],
 "bound_commit_record": {
  "sha": "22fd58edd7bd588efab3b941863654d28d2eef8a",
  "author_date": "2026-12-06T08:16:31Z",
  "committer_date": "2026-12-06T08:16:31Z",
  "msg_head": "n11 149th host kit 5: second-host verification of the 148th kit 5 (merge-bearing closeout audit (23801146, fe859c39]): triple agreement on window shape/15 records/106 paths/walks/4 merge signatures/4 probes/11 blob pins, window frozen at current-HEAD offset 5, driver x2 byte-identical to published capture, FAILURES: 0. 11x11 empty board UNKNOWN.",
  "stats": {
   "additions": 2000,
   "deletions": 0
  },
  "files": [
   {
    "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
    "status": "added",
    "additions": 5,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/README.md",
    "status": "added",
    "additions": 100,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/output/live-recol-149-kit5.json",
    "status": "added",
    "additions": 1168,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
    "status": "added",
    "additions": 65,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit5-second-host-one-hundred-forty-ninth-host.py",
    "status": "added",
    "additions": 579,
    "deletions": 0
   },
   {
    "filename": "research/log/2026-12-06-n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host.md",
    "status": "added",
    "additions": 83,
    "deletions": 0
   }
  ]
 },
 "walks_perPage3": {
  "e8a6f2de04c1ef5dec1943f505708c8f9711e883": [
   "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
   "71ce8c48deb52d2da17df8b8d629da06bf08e1ff",
   "22fd58edd7bd588efab3b941863654d28d2eef8a"
  ],
  "71ce8c48deb52d2da17df8b8d629da06bf08e1ff": [
   "71ce8c48deb52d2da17df8b8d629da06bf08e1ff",
   "22fd58edd7bd588efab3b941863654d28d2eef8a",
   "2db7c4d6134ec047df911bb4f3dfa03d75378c0e"
  ],
  "22fd58edd7bd588efab3b941863654d28d2eef8a": [
   "22fd58edd7bd588efab3b941863654d28d2eef8a",
   "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
   "386610a290f310611a36724d0549665092e1ad5a"
  ]
 },
 "merges": [],
 "probes": [],
 "head_walk_perPage25": [
  "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
  "71ce8c48deb52d2da17df8b8d629da06bf08e1ff",
  "22fd58edd7bd588efab3b941863654d28d2eef8a",
  "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
  "386610a290f310611a36724d0549665092e1ad5a",
  "b48ab02e674bdf4f06dbe36baf1d666d10487943",
  "ba680fa3b372f2ba9582427f63713b2018d53a5e",
  "fc481cbd09e09cbd6da1bc57cdb49e61f970e1a9",
  "f368352942c75e66b75fccff1351f51fd91b098f",
  "bd6c4f00bde7299cfb5ae72705b8477584d56686",
  "34aa3cae55840afe51a5a39f5b25a724ff8e4965",
  "fe859c391786ae3714530cf98c2fe9fb1e03c960",
  "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
  "947a0bdfbae707e534e7736ac1e63aee55e7f3cc",
  "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4",
  "c2ffea745cd0889390fb0db17582cbdce17d1e01",
  "103f0df65b2210571899faa36b37eed488d9f5ec",
  "4055f2a945c7fad0946a8a8570d0459d84b8da67",
  "17ede09545735eef3532d46ba427f3255f492174",
  "50493fa5fadae3afd7961b480d087d0a433840f9",
  "d3a6bf70864eb16442cd98e829e6e47b44340699",
  "42e62ba0cd1dd06425cf908f16617029a2d640f3",
  "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9",
  "0cd1084cdccbc79fb25c080abbd7dcce342f4ff1",
  "674a23c20652e0fddc84f8f558c6577232398cab"
 ],
 "bound_walk_perPage15": [
  "22fd58edd7bd588efab3b941863654d28d2eef8a",
  "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
  "386610a290f310611a36724d0549665092e1ad5a",
  "b48ab02e674bdf4f06dbe36baf1d666d10487943",
  "ba680fa3b372f2ba9582427f63713b2018d53a5e",
  "fc481cbd09e09cbd6da1bc57cdb49e61f970e1a9",
  "f368352942c75e66b75fccff1351f51fd91b098f",
  "bd6c4f00bde7299cfb5ae72705b8477584d56686",
  "34aa3cae55840afe51a5a39f5b25a724ff8e4965",
  "fe859c391786ae3714530cf98c2fe9fb1e03c960",
  "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
  "947a0bdfbae707e534e7736ac1e63aee55e7f3cc",
  "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4",
  "c2ffea745cd0889390fb0db17582cbdce17d1e01",
  "103f0df65b2210571899faa36b37eed488d9f5ec"
 ],
 "blob_pins_at_head": [
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/README.md",
   "api_blob_sha1": "cae2b409d15a3b00edc302419c7cd54c3136feb1",
   "first_text": "successfully downloaded text file (SHA: cae2b409d15a3b00edc302419c7cd54c3136feb1)",
   "local_git_blob_sha1": "cae2b409d15a3b00edc302419c7cd54c3136feb1"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/MANIFEST-sha256",
   "api_blob_sha1": "a41e77049b8778414221d886f74bab1a62f4e683",
   "first_text": "successfully downloaded text file (SHA: a41e77049b8778414221d886f74bab1a62f4e683)",
   "local_git_blob_sha1": "a41e77049b8778414221d886f74bab1a62f4e683"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-5-one-hundred-forty-ninth-host.py",
   "api_blob_sha1": "69219543804c9273ef253ffd4ed3911568019b4d",
   "first_text": "successfully downloaded text file (SHA: 69219543804c9273ef253ffd4ed3911568019b4d)",
   "local_git_blob_sha1": "69219543804c9273ef253ffd4ed3911568019b4d"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/window-audit-data-149-kit6.json",
   "api_blob_sha1": "ab7146af871c6d02009be41dc7aff2889a8a288b",
   "first_text": "successfully downloaded text file (SHA: ab7146af871c6d02009be41dc7aff2889a8a288b)",
   "local_git_blob_sha1": "ab7146af871c6d02009be41dc7aff2889a8a288b"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/structural-audit.txt",
   "api_blob_sha1": "f253db273a70459c1c5d11d74379d034071d1b9a",
   "first_text": "successfully downloaded text file (SHA: f253db273a70459c1c5d11d74379d034071d1b9a)",
   "local_git_blob_sha1": "f253db273a70459c1c5d11d74379d034071d1b9a"
  },
  {
   "path": "research/log/2026-12-06-n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host.md",
   "api_blob_sha1": "a2f08c0f1d664e84562134c14c856435c35cb162",
   "first_text": "successfully downloaded text file (SHA: a2f08c0f1d664e84562134c14c856435c35cb162)",
   "local_git_blob_sha1": "a2f08c0f1d664e84562134c14c856435c35cb162"
  }
 ],
 "kit6_dataset_sha256_at_head": "8730baf206981bf655f8fdbed1c2aa0a93a0848eaf2c1e25c372cd999abc53b3"
}
""")

KIT6_HEAD_RECORD = json.loads(r"""{
 "author_date": "2026-12-06T08:16:31Z",
 "committer_date": "2026-12-06T08:16:31Z",
 "files": [
  {
   "additions": 5,
   "deletions": 0,
   "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
   "status": "added"
  },
  {
   "additions": 100,
   "deletions": 0,
   "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/README.md",
   "status": "added"
  },
  {
   "additions": 1168,
   "deletions": 0,
   "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/output/live-recol-149-kit5.json",
   "status": "added"
  },
  {
   "additions": 65,
   "deletions": 0,
   "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
   "status": "added"
  },
  {
   "additions": 579,
   "deletions": 0,
   "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit5-second-host-one-hundred-forty-ninth-host.py",
   "status": "added"
  },
  {
   "additions": 83,
   "deletions": 0,
   "filename": "research/log/2026-12-06-n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host.md",
   "status": "added"
  }
 ],
 "msg_head": "n11 149th host kit 5: second-host verification of the 148th kit 5 (merge-bearing closeout audit (23801146, fe859c39]): triple agreement on window shape/15 records/106 paths/walks/4 merge signatures/4 probes/11 blob pins, window frozen at current-HEAD offset 5, driver x2 byte-identical to published capture, FAILURES: 0. 11x11 empty board UNKNOWN.",
 "sha": "22fd58edd7bd588efab3b941863654d28d2eef8a",
 "stats": {
  "additions": 2000,
  "deletions": 0
 }
}""")

HEX40 = re.compile(r"^[0-9a-f]{40}$")

failures = []


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check(name, ok, detail=""):
    line = "[" + name + "] " + ("PASS" if ok else "FAIL")
    if detail:
        line += "  " + detail
    print(line)
    if not ok:
        failures.append(name)


def all_records(data):
    return list(data["commit_records"]) + [data["bound_commit_record"]]


def recs_by_sha(data):
    return {c["sha"]: c for c in all_records(data)}


def per_commit_sums_ok(data):
    for c in all_records(data):
        a = sum(f["additions"] for f in c["files"])
        d = sum(f["deletions"] for f in c["files"])
        if a != c["stats"]["additions"] or d != c["stats"]["deletions"]:
            return False
    return True


def aggregates(data):
    pi = adds = dels = 0
    for c in data["commit_records"]:
        for f in c["files"]:
            pi += 1
            adds += f["additions"]
            dels += f["deletions"]
    return pi, adds, dels


def chain_dates_ok(data):
    by = recs_by_sha(data)
    dates = [by[s]["committer_date"] for s in data["chain_head_first"]]
    return all(dates[i] > dates[i + 1] for i in range(len(dates) - 1))


def authors_ok(data):
    return all(c["author_date"] == c["committer_date"]
               for c in all_records(data))


def dates_distinct(data):
    ds = [c["committer_date"] for c in all_records(data)]
    return len(set(ds)) == len(ds)


def adjacency_ok(data):
    w = data["walks_perPage3"]
    chain = data["chain_head_first"]
    for i, s in enumerate(chain):
        nxt = chain[i + 1] if i + 1 < len(chain) else data["bound"]
        if w[s][1] != nxt:
            return False
    return True


def merge_free_ok(data):
    if data["merges"] or data["probes"] or data["side_arms"]:
        return False
    w = data["walks_perPage3"]
    chain = data["chain_head_first"]
    for i, s in enumerate(chain):
        nxt = chain[i + 1] if i + 1 < len(chain) else data["bound"]
        # linear signature: the entry after next in walk(M,3) is
        # next's own walk-next (the grandparent)
        if len(w[s]) < 3 or w[s][2] != w[nxt][1]:
            return False
    return True


def ancestry_ok(data):
    hw = data["head_walk_perPage25"]
    bw = data["bound_walk_perPage15"]
    off = data["window"]["commits"]
    winorder = [c["sha"] for c in data["commit_records"]]
    if hw[:off] != winorder:
        return False
    if hw[off] != data["bound"]:
        return False
    n = min(len(hw) - off, len(bw))
    return hw[off:off + n] == bw[:n] and n >= 15


def separation_ok(data):
    kit_ns = {
        "e8a6f2de": "n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host",
    }
    for c in data["commit_records"]:
        paths = [f["filename"] for f in c["files"]]
        if not all(p.startswith("research/") for p in paths):
            return False
        s8 = c["sha"][:8]
        if s8 in kit_ns:
            ns = kit_ns[s8]
            for p in paths:
                if not (ns in p or p.startswith("research/log/")):
                    return False
        if s8 == "71ce8c48":
            # math-lane commit is log-only
            if not all(p.startswith("research/log/") for p in paths):
                return False
        expdirs = set()
        for p in paths:
            parts = p.split("/")
            if len(parts) >= 3 and parts[0] == "research" \
               and parts[1] == "experiments":
                expdirs.add(parts[2])
        if len(expdirs) > 1:
            return False
    return True


def pins_ok(data):
    for p in data["blob_pins_at_head"]:
        if not HEX40.match(p["api_blob_sha1"]):
            return False
        if p["api_blob_sha1"] != p["local_git_blob_sha1"]:
            return False
    return len(data["blob_pins_at_head"]) == 6


def main():
    print("n11 149th host kit 7: structural closeout chain audit of the")
    print("window (22fd58ed, e8a6f2de] - 2 commits, linear, smallest")
    print("window of the series (no merges, no side arms, no bypass)")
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
    payload = ["README.md",
               "scripts/closeout-window-structural-audit-6-one-hundred-forty-ninth-host.py",
               "output/window-audit-data-149-kit7.json"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))
    dj = KIT / "output" / "window-audit-data-149-kit7.json"
    check("0.3 shipped data JSON sha256 == pinned constant",
          sha256f(dj) == DATA_SHA256)
    shipped = json.loads(dj.read_text())
    check("0.4 shipped data JSON == embedded DATA", shipped == DATA)

    w = DATA["window"]

    # [1] window shape + continuity
    shas = [c["sha"] for c in DATA["commit_records"]]
    check("1.1 window has 2 commits, all distinct",
          len(shas) == w["commits"] and len(set(shas)) == 2, str(len(shas)))
    check("1.2 chain (2) + side arms (0) partition the window",
          len(DATA["chain_head_first"]) == 2 and not DATA["side_arms"]
          and set(DATA["chain_head_first"]) == set(shas))
    check("1.3 head/bound recorded",
          DATA["head"] == shas[0]
          and DATA["bound"] == "22fd58edd7bd588efab3b941863654d28d2eef8a")
    check("1.4 continuity: bound record == kit 6 head record",
          DATA["bound_commit_record"] == KIT6_HEAD_RECORD)

    # [2] arithmetic
    check("2.1 per-file sums equal recorded stats (3/3 incl bound)",
          per_commit_sums_ok(DATA))
    pi, adds, dels = aggregates(DATA)
    check("2.2 window aggregates re-derived (2 window records only)",
          (pi, adds, dels) == (w["path_instances"], w["adds_sum"],
                               w["dels_sum"]),
          f"{pi} / {adds} / {dels}")

    # [3] dates
    check("3.1 chain committer dates strictly decreasing toward bound",
          chain_dates_ok(DATA))
    check("3.2 author == committer (3/3)", authors_ok(DATA))
    check("3.3 all 3 committer dates distinct", dates_distinct(DATA))

    # [4] adjacency
    check("4.1 chain links; chain reaches the bound directly",
          adjacency_ok(DATA))

    # [5] merge-free
    check("5.1 window is merge-free (linear signature on both commits)",
          merge_free_ok(DATA))

    # [6] ancestry
    check("6.1 window [0:2], bound at 2, bound walk continuation (15), "
          "deepest 103f0df6",
          ancestry_ok(DATA), DATA["bound_walk_perPage15"][14][:8])

    # [7] separation
    check("7.1 all paths in research namespaces; kit commit confined to "
          "own namespace + log; math commit log-only",
          separation_ok(DATA))

    # [8] blob pins
    check("8.1 blob pins at head: API sha == local recompute (6/6)",
          pins_ok(DATA), str(len(DATA["blob_pins_at_head"])))

    # [9] negative controls
    t = copy.deepcopy(DATA)
    t["commit_records"][0]["files"][0]["additions"] += 1
    check("9.N1 tampered per-file addition detected",
          not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    del t["commit_records"][1]["files"][0]
    pi2, _, _ = aggregates(t)
    check("9.N2 removed path-instance detected",
          pi2 != w["path_instances"] or not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    t["commit_records"][1]["committer_date"] = "2026-12-06T08:29:00Z"
    check("9.N3 tampered chain date detected", not chain_dates_ok(t))

    t = copy.deepcopy(DATA)
    t["walks_perPage3"][t["chain_head_first"][1]][1] = "0" * 40
    check("9.N4 broken chain link detected", not adjacency_ok(t))

    t = copy.deepcopy(DATA)
    t["head_walk_perPage25"][10] = "1" * 40
    check("9.N5 tampered ancestry position detected", not ancestry_ok(t))

    t = copy.deepcopy(DATA)
    t["blob_pins_at_head"][0]["local_git_blob_sha1"] = "2" * 40
    check("9.N6 wrong blob pin detected", not pins_ok(t))

    t = copy.deepcopy(DATA)
    t["window"]["adds_sum"] += 1
    _, adds2, _ = aggregates(t)
    check("9.N7 tampered window aggregate detected",
          adds2 != t["window"]["adds_sum"])

    t = copy.deepcopy(DATA)
    t["merges"] = [{"merge": t["head"], "first_parent": t["bound"],
                    "second_parent": t["bound"],
                    "common_ancestor": t["bound"], "side_commits": []}]
    check("9.N8 fake merge injected detected", not merge_free_ok(t))

    print()
    if failures:
        print(f"summary: FAILURES: {len(failures)} ({', '.join(failures)})")
        raise SystemExit(1)
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit is a structural audit of the repository closeout chain")
    print("only; it performs no game-theoretic measurement and makes no")
    print("claim about any verdict.")


if __name__ == "__main__":
    main()
