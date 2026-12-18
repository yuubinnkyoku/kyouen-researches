# n11 class-6547 battery (1915z, 2026-12-18): IN PROGRESS

Direct df-pn measurement of the 55 remaining unknown cost children of
class 6547 (viable_rank 8 under ifadopted_r6/r6w, unknown_now 56,
groups_served 4; the 56th key, dual-service 116023, was measured LOSS(2)
two-impl by the 1745z session and is banked). This is the next unclaimed
r6 fail-closed target after the 1855z 5473 WIN child; 15601 (1910z) and
3392 (1925z) are claimed by parallel sessions. Claim pushed before the
battery (`research/claims/2026-12-18-1915z-6547-battery-claim.md`,
commit 818efc4d).

**Status: battery running.** This README is the in-progress snapshot
published to protect the raw transcripts against a mid-session
environment reset (1745z lesson: publish incrementally during long
batteries). It will be replaced by the final README (results, audit,
MANIFEST) when the battery halts (stop-at-first-WIN or session end).
Interim state at this commit: 15/55 keys measured, all LOSS(2)
two-impl so far, zero 30M escalations, k18cal START bracket byte-exact.

Protocol unchanged from the 1730z/1745z/1855z kits: gate 4 fresh-cold
passes @15M node-exact (jsreplay.js, sha256 845856175d3c793a...), 4/4
INDET -> 30M battery, third A/B pair at the resolving cap
(third_impl.js, sha256 08ea958ff59c3234...), k18cal brackets before and
after (gate `88,0,15000000,2,2794769`, third
`third,k18cal,5,88,88,2,3206199,1825665`), legal probe fail-closed
against the published worklist
(n11-next-bracket-r6-worklist-1700z-20261218, sha256 a32ab854...,
byte-verified this session).

Epistemic state: **11x11 empty board UNKNOWN**; verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
check.py / build.py not run (no repo checkout; n11-lane convention). PC
unreachable (scheduled task).
