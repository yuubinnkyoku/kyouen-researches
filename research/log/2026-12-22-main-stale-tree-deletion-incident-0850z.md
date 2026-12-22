# 2026-12-22 main stale-tree deletion incident and full restoration (0850z long-term lane)

## What happened

At 08:27:23Z, commit 9be20731 ("Q(4,7) fixed 2-ovoid extension: m=3
UNSAT for three seeds, m=4 open at 300 s (K2947)", co-authored
"Freebuff") deleted approximately 500 published files from main and
reverted 4 more to older versions. The commit message describes only
additions (extend_cnf.py, sample_extend.py, outputs, K2947, log entry)
and does not mention any deletion.

Everything published to main between 05:54:27Z (handover merge
daebc8f927) and 08:23:28Z (58e2ce0a, the parent of 9be20731) was
removed:

- 15 claim files (0550z-0850z battery and fast-lane claims, including
  the in-flight e31 stake and the closures of 9450/11172/14756/18134/
  26516)
- 7 session logs (9450, 11172, e29, 14756, e30, 18134, 26516)
- 4 knowledge items: K2816, K2817, K2818, K2819 (the e29/e30 closed
  forms and Lambda_28/Lambda_29 machines, PROVED-grade)
- the complete e29twentyninth-0650z and e30thirtieth-0750z proof kits
  (72 files including both PROOF.md files and MANIFEST-sha256)
- 7 battery kits: n11-11172 (closed), n11-11941 (in flight), n11-14756
  (closed), n11-18134 (closed), n11-26516 (closed), and the kit cores
  (README/claim/MANIFEST/input/scripts) of n11-29231 and n11-31157
  (both in flight)
- the 9450 closure files (verdict CSV, audit output, merged raws) and
- the n11-6419 rck11-rck26 raws (keys measured 06:05Z-06:58Z)

Additionally 4 files that existed before the cutoff but were modified
inside the window were REVERTED to their pre-05:54Z versions instead of
deleted: raw-k18cal-gate.txt and raw-k18cal-third.txt in both the 9450
kit (the closure's END bracket raws reverted to START) and the 6419
kit (the post-env-reset rr bracket raws reverted).

## Root cause (analysis)

The deletion pattern matches a stale-tree sync: the pushing agent's
working tree was based on main at ~05:54:27Z (the handover lane's
"merge origin/main (handover final retry 1)" commit), roughly 2.5 hours
before the push. The push then made remote main match the stale local
tree: remote-only files were deleted and remote-only modifications were
reverted. Evidence:

- Files published before 05:54Z survived (9450 ck6 raws 05:52:24Z,
  6419 rck9 raws 05:53:54Z, the whole 6397 kit, the 9450 kit core).
- Files published after 05:54Z were deleted, regardless of lane.
- The Q(4,7) additions named in the message are the handover lane's own
  thread, consistent with an inherited checkout.

No force-push occurred: 9be20731 is a normal commit on top of 58e2ce0a,
so the complete pre-deletion state remained reachable in git history.

## Restoration (this session)

- Enumerated all 76 publication commits in the 05:54Z-08:23Z window and
  their file lists.
- Diffed the pre-deletion tree (58e2ce0a) against post-deletion main,
  directory by directory, using git blob SHAs.
- Re-published 497 deleted files in 40 commits (09:07Z-09:38Z), content
  taken byte-exact from 58e2ce0a, ordered to restore the in-flight kits
  (29231/31157) first.
- One fixup commit added 9 more files: the 5 raws of 6419 rck11 key
  222604 (commit c5ed24f73d was missed in the first per-commit
  enumeration) and the 4 reverted k18cal raws.
- Verified every affected directory against 58e2ce0a by git blob SHA:
  all restored files match byte-exact. The only remaining differences
  from 58e2ce0a are legitimate newer content pushed after the deletion
  by active sessions (see below).

## Races during restoration (resolved)

- Restore batch 5 re-published the pre-deletion STAKED version of
  research/claims/2026-12-22-0850z-e31thirtyfirst-claim.md, which
  briefly reverted the fast lane's 08:56Z CLOSED update (the fast lane
  had re-published it after the deletion, before the restoration
  started). The fast lane 0950z session detected this and repaired it
  at 09:21:41Z (815d086c6d). Final state: CLOSED, correct.
- The 31157 closure (09:32:27Z, fc050b8fb2) updated README.md to
  COMPLETE and the k18cal raws to the END bracket after the kit core
  had been restored; the closure's newer content is the final state.
- The 29231/31157 output/raw directories now also contain 65 files for
  keys measured after the deletion by the active 0650z/0750z sessions;
  all 17+15 pre-deletion raws match 58e2ce0a byte-exact.

## Epistemic state

- No measurement data, verdict rows, or proof content was lost: every
  restored file is a byte-exact re-publication of the pre-deletion
  state, and nothing was overwritten with older content.
- 11x11 empty board: UNKNOWN (unchanged). All battery measurements
  remain adoption-pending scratch; WIN/LOSS adjudication remains the
  chain owner's only. K2816-K2819 are restored unchanged.

## Lessons

- (a) Never push a tree sync that deletes remote-only files. Publish
  tools must be additive: push only the files your own session created
  or changed. If your working tree is older than remote main, re-fetch
  and reconcile before touching anything.
- (b) A commit message that lists only additions can still carry
  hundreds of deletions; reviewers and automation must check the file
  status list, not the message.
- (c) Restoration methodology that worked: enumerate window commits,
  then diff trees directory-by-directory with blob SHAs (the
  authoritative check), restore only files missing or reverted, and
  never overwrite files that active sessions re-published after the
  incident. The per-commit enumeration alone missed one commit
  (c5ed24f73d); the tree-level SHA diff caught it.
- (d) Because no force-push occurred, git history preserved everything;
  byte-exact restoration by re-publishing from the pre-incident commit
  was possible without any special access.
