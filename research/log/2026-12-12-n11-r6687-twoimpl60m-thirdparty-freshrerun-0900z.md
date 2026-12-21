# 2026-12-12 n11 r6687 twoimpl60m third-party fresh re-run (0900z)

Session: 2026-12-12 ~08:45Z repo-side long-term-lane session (scheduled
task; user's computer unreachable). Knowledge mount present (lane dirs
readable); no repo checkout (check.py/build.py not run, customary
disclosure).

## Context at session start (08:45Z, HEAD e38daa72)

- LANE19299_DONE observed 08:26:49Z (58/58, all result=2
  adoption-pending). 19299 completion kit + 11th census edition remain
  the owner session's duty (not attempted here).
- The 20417 lane was launched by the 0840z session at 08:39:35Z
  (claim commit 2a48448a, pushed BEFORE launch); running in that
  container, observed read-only here.
- r6687 (class-18683, the only two-impl-open row of LANE18683_DONE)
  closed at 60M by two kits: 0820z host_bin gate (9f8dca29) and 0830z
  jsreplay+third_impl battery (173fbe22 et al.), all WIN(1). The
  verification gap: **the third side (third_impl A/B @60M) had been
  measured by exactly one session (0830z), the host_bin gate by
  exactly one session (0820z)**.

## What this session did (fresh re-measurement, third host)

This container has the knowledge mount with the lane dirs, so both
fleet engines (host_bin sha256 36542394..., third_impl.js sha256
08ea958f...) were locally available. A fresh-cold third-party re-run
of the full r6687 60M battery was executed (08:47:06Z-08:56:11Z,
strictly sequential, nice 19, single process at a time):

1. k18 gate 2/2 @15M `88,0,15000000,2,2794769` + k18 third prefix
   `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792 --
   both PASSED (calibration gates would have ABORTED otherwise).
2. r6687 gate 1 pass @30M reproduced the lane INDET form exactly:
   `103,0,30000000,0,30000000` (behavioral pin on the target row).
3. r6687 gate 4/4 fresh-cold @60M (actual fleet binary):
   `103,0,60000000,1,30861702` node-exact, walls 62/63/62/63 s --
   **identical to both published kits** (0820z host_bin walls
   61/60/58/66 s; 0830z jsreplay walls 173/174/173/173 s).
4. r6687 third A/B @60M (pinned third_impl.js): pair-identical on
   fields 1-8,10-, `result=1, nodes=36948460`, clean,
   ttOverwrites=32754156, memoPower=22, walls 104.11/104.38 s --
   **identical to the 0830z kit third raw** (walls 105.63/105.73 s).

**Result: zero conflicts on the third axis.** r6687 is now measured by
three independent sessions on three hosts; fleet binary == published
host_bin == published jsreplay replica (gate) == pinned third_impl
(third), all WIN(1) @60M. The third side has its first independent
replication; the host_bin gate its second.

## Parallel-publication detection (name collision, resolved)

At push time the pre-push latest-main re-fetch (HEAD had advanced to
b9ad17ca, 08:47:30Z: the 20423 lane launch claim by the parallel
0810z-0840z session) revealed that the parallel session had ALREADY
published `n11-r6687-twoimpl60m-thirdparty-xcheck-0850z-20261212` --
a **document-level** verification (kit reconstruction, MANIFEST
re-hash OK=35, published-verifier rerun VERIFY_OK=29 BAD=0, value
re-derivation from the PUBLISHED raws). Their kit verifies the kit
bytes; this session's work re-measures the phenomenon with fresh
engine runs -- complementary, not duplicating. Per the established
conflict protocol the identical path was NOT reused: this kit is
published under a distinct name
(`...-thirdparty-freshrerun-0900z-20261212`) with mutual
cross-references in both READMEs. (Third occurrence of the
parallel-detection pattern today: 0730z, 0840z, and now 0900z.)

## Kit published

`research/experiments/n11-r6687-twoimpl60m-thirdparty-freshrerun-0900z-20261212/`
(29 files + MANIFEST-sha256): README, inputs (fleet-pinned k18 +
r6687), driver script (calibration-gated, strictly sequential),
independent verifier, pinned third_impl.js, all 23 primary output
records (raws + errs + log + verify transcripts). Verifier:
**VERIFY_OK=31 VERIFY_BAD=0**, run twice byte-identical. host_bin NOT
republished (14.5MB, pinned-but-unpublished convention; sha256 pinned
in README + verifier + driver log START line). Fetch-back: all
published files verified by git blob SHA (see below).

## 20417 lane mid-flight observation (read-only, this session)

While the battery ran, the 20417 lane (0840z session's driver)
progressed; **OB1 r6849==r842 landed and matches the staged pin
node-exactly**: gate 15M 4/4 `86,0,15000000,2,6115460`, third pair
`2 7010880 15000000 pair-identical` (landed 08:51:10/08:52:59Z). An
independently authored laneside verifier
(`verify_20417_laneside.py`, positive-controlled on landed row r6840)
registers FINAL20417LANESIDE_OK=1 BAD=0 PENDING=4 (r6876 forward pin,
r6884 backward pin, r6894/r6896 record-only rows still in flight).
The laneside xcheck kit will be published when the remaining
obligation rows land (later this session or the next). The 20423 lane
was launched by the parallel session at 08:47:30Z (claim b9ad17ca);
its r6936==r6837 and r6927==r6717 forward pins and the r6896==r6951
mutual pair are future verification targets.

## Epistemic status

No verdict consumed; r6687 remains adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. The 11x11 empty board is **UNKNOWN**. 11x11-related
knowledge/experiments/log were re-read from latest main before
starting; no overlapping fresh-measurement claim/dir existed for this
xcheck at session start (the 0830z and 0820z kits are the verified
targets; the 0850z kit is the complementary document-level check).
