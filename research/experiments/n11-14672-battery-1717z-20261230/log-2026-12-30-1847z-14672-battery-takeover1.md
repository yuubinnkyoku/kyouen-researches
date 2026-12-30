# 2026-12-30 1847z 14672 battery takeover1 (1842z long-term lane)

Takeover 1 of the n11-14672 battery (stake 775d7ee4, ck1
c2abfcc1, ck2 3c6bd932 by the 1717z lane). Ownership transfer
per RELEASED-on-death: no publish since ck2 (17:49:30Z), runner
r1 dead in the ~18:03Z environment reset (last raw writes
18:02-18:03Z, 40+ min stale).

Takeover protocol executed in order:

1. Bridge: all 34 repo-published raw files verified
   blob-exact against the synced kit (git blob sha1 both
   sides) before any new measurement. Kit MANIFEST 17/17 OK.
   runner-r1-1717z.log is repo-only (sync gap, advisory);
   r1 partial slice logs lost with the 1717z container
   (disclosed; gate rows are the evidence and are present).
2. k18cal TAKEOVER1 bracket PASS 18:46:44Z: gate pp1/pp2
   node-exact 2,794,769 result=2 x2 (walls 15/15s), third
   3,206,199 / 1,825,665 / ttOverwrites 66,792 clean.
3. Fixed audit 8/8 PASS 0 FAIL: the seven published duals
   plus 492472 (KEY_DONE 17:54:11Z, LOSS(2) @15M, gate 4/4
   node-exact 6,159,003, third A/B 7,262,234 / 3,804,261 /
   ttOv 3,069,065 pair-identical clean). Cumulative 8/63,
   8 LOSS(2), WIN 0.
4. Runner r2 relaunch 18:47:26Z (pid 1457, setsid, maxpar 2,
   budget 100000s, STOP_AT_WIN, done-marker skip). First wave
   resumes r1's partials: 492458 (b2-b4 + third @30M after
   b1 LOSS(2) nodes 17,855,650; first 14672 30M-battery key)
   and 491646 (pp4 + third @15M after pp1-3 LOSS(2) nodes
   11,966,958 x3). The completed keys' fixed audits become
   cross-container determinism witnesses (r2 passes must be
   node-exact with the surviving r1 rows).

Partial-key rows inherited from r1 (quoted in claim.md
Takeover 1 so they are repo-published): 491646 pp1-pp3
@15M result=2 nodes 11,966,958; 492458 pp1-pp4 @15M INDET
budget-exact 15,000,000, b1 @30M result=2 nodes 17,855,650.

Files in this publish: claim.md (Takeover 1 section), the
492472 per-key raws (gate/third/legal/done + slice log),
raw-k18cal-gate.txt + raw-k18cal-third.txt (TAKEOVER1 rows
appended), k18cal-takeover1-1842z.log, audit-takeover1-1842z.log,
runner-r2-1842z.log (live snapshot, grows after this publish),
this log, research/log/2026-12-30-1847z-n11-14672-takeover1.md.
The stake MANIFEST (17 files) is unchanged; the
battery-completion publish will regenerate it.

14672 measurement ownership: 1842z lane; a foreign publish on
this battery triggers yield; RELEASED-on-death if no next
publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

Addendum (18:52Z): cross-container determinism witness #1 PASS.
491646 pp4 (r2, this container) completed node-exact with r1's
inherited pp1-pp3: all four passes result=2 nodes=11,966,958
(11,966,958 x4). Third A/B at 15M now running; 492458 b2 @30M
in flight.
