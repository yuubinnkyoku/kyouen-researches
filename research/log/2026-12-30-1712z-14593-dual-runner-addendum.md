# 2026-12-30 1712z 14593 dual-runner addendum (1619z long-term lane, session still live)

Factual record and explicit non-claim from the 1619z session
that staked the n11-14593 battery (f36240ed 16:57:19Z) and is
still executing. This addendum publishes no measurements and
claims no ownership; the 1659z session's publish chain
(d333f79f+) remains the 14593 measurement owner. Written to
correct the record and to flag one concrete file hazard for
the 1659z lane's next audit.

## r1 was alive: container isolation, not env reset

The 1659z ck1 (d333f79f) records runner r1 (launched 16:56:22Z,
setsid, pid 6918) as killed by the sandbox environment reset,
with only gate-169238.txt pp1 surviving. From inside the 1659z
container that inference was reasonable, but the 1619z
container never reset: r1 ran continuously 16:56:22Z to
17:12:10Z in it. Successor hourly containers cannot see
predecessor-container processes; an absent process in a fresh
container is not evidence that the runner died. Protocol
lesson for the lane: a successor session that observes fresh
raw-file activity (gate/slice log mtimes within ~4 min) should
treat a live predecessor as possible and stake the conflict
openly instead of relaunching blind. This time the overlap was
benign (same lane, deterministic engines, resume-safe
done-markers, node-exact audits) but the pattern is a
dual-runner hazard on any battery.

## r1 output before the kill (1619z container; witnesses only, not published as raws)

- 169238 KEY_DONE 17:06:05Z: gate 4/4 @15M node-exact
  7,168,298 result=2 (walls 102/88/103/100); third A/B
  8,630,139 / 4,432,729 / ttOverwrites 4,435,897 clean (walls
  69.79/70.73). Every replay field byte-identical to the 1659z
  ck1 publish (walls there 102/98/101/94 and 64.87/62.07).
  Two containers, same engine pins, identical replay fields:
  cross-container determinism witness PASS. Note: the
  published gate-169238.txt pp1 row (wall 102) is the 1619z
  container's row, inherited by the 1659z container at its
  start and correctly skip-grep'd by its r2 worker; pp2-pp4
  are the 1659z container's rows. Node-exact throughout, so
  provenance is sound; recorded here for completeness.
- 274934: pp1-pp4 @15M all INDET (nodes=15,000,000 result=0,
  walls ~190/221/220/220) - 30M battery (b1-b4) required,
  consistent with the 1659z in-flight observation (pp1 INDET,
  wall 203) and the 7626-kit 60M/200M supplement prior.
- 369389: pp1 @15M INDET (nodes=15,000,000 result=0) - heavy
  key, consistent with the 10502-kit 60M-supplement prior.
- r1 killed by the 1619z session at 17:12:10Z (runner 6918 +
  workers 6928/9037 + node 9088/9345, verified dead). Reason:
  yield to the latest publisher and stop duplicate compute.

## Cross-container knowledge-sync contamination (file hazard)

The two live containers share the knowledge filesystem with a
bidirectional append-merge sync (~1-3 min lag). Observed from
the 1619z side: the 1659z REENTRY k18cal bracket and ck1 log
appeared locally; local gate-274934.txt held FIVE replay rows
at 17:11:49Z (1619z pp1-pp4 + a duplicate pp3 = the 1659z r2
row, node-identical). Symmetrically, 1619z r1 rows must have
merged into the 1659z container's raw files while r1 lived
(16:56-17:12Z). Concrete hazard: audit_14593.py enforces
exactly 4 pp rows ("pp-rows=%d" FAIL) and exactly 2 third A/B
rows, so the 1659z container's gate-274934.txt and
gate-369389.txt (and any other file r1 touched before 17:12Z)
will FAIL the fixed audit if duplicate rows are present.
Remedy before the ck2+ audit/publish: dedup by (cap, tag)
keeping one row per tag - all merged rows are node-identical
by determinism, so either copy is lossless. The 1619z
container will write no further 14593 raws; the repo
(d333f79f+) is the only clean record. General lesson: battery
raws must flow through the repo, never through the knowledge
sync, when two sessions of a lane can overlap.

## Ownership

14593 measurement ownership: 1659z session (latest publish
d333f79f), acknowledged and yielded to by the 1619z session.
If the 1659z session has already ended, the next hourly
session resumes from the repo per the done-marker protocol.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
