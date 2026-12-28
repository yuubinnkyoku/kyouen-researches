claim (0305z): class-29762 battery - u62-band viable_rank 197 =
29762@62 from-scratch battery.

- Queue state at stake: rank 197 = 29762@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {14846 29762 34070 34885 34922},
  dual_service_keys 4, dual_with_claimed 3). Rank 188 = 20117
  CLOSED this session (closure 7c519663); rank 189 = 23766
  CLOSED by the 0215z host lane (6aeb78b3); rank 190 = 24707
  CLOSED by the 0215z host lane (8d88039c, WIN child 773819);
  rank 191 = 26226 CLOSED this session (8f4b65a3); rank 192 =
  26881 CLOSED this session (2e456c48); rank 194 = 26781 staked
  by the 0405z lane (434bc1d7, in flight); rank 196 = 29204
  CLOSED this session (971f4b93, WIN child 495269); ranks
  193/195 NOT staked - citation-closable (26779 via 816226,
  29201 via 547154, left for chain-owner citation adjudication
  per the 2045z consume-the-registry recommendation). No 29762
  claim, experiment directory or battery commit existed at the
  pre-push re-check (commit search 0 hits).
- Keys: 62 keys from the 2045z prestage keys-29762.txt (sha256
  beede47c1127137631b88ab8a092df8f88aedff3e4cb4f6c8816a6aa9b545540,
  verified on fetch), legal mean 106.032 (min 94 max 113),
  0 dup s5_index, 0 dup key, 0 winchild (registry cross-check:
  0 hits vs the 86-row published-winchild-registry.csv AND the
  29-row addendum-9 draft WIN kids AND the new WINs
  556600/655219/561426/556254/773819/495269 AND 507434 AND the
  citation kids 816226/547154/529373/556418).
- Serves-closure {14846 29762 34070 34885 34922}:
  dual_service_keys 4 per the queue row; 887633/34070 identified
  by direct prestage key-set intersection (keys-29762.txt x
  keys-34070.txt); the remaining duals (14846/34885/34922
  partners) per the queue row (14846 has prior battery history,
  s01 lane; no partner prestage files exist for 34885/34922).
  A WIN on any dual key would be a fresh WIN witness for the
  partner class.
- Kit: sed 29204 -> 29762 from the 29204 kit closure state
  (971f4b93; 0 natural 29762 tokens in the 29204 originals,
  inverse roundtrip 8/8 byte-exact, engine pins unchanged:
  jsreplay 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- k18cal START PASS on this sandbox host (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean); runner per
  parallel_slice_29762.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 29762 measurement owned by this sandbox lane (0305z lineage,
  long-term lane, same lineage as the 20117/26226/26881/29204
  closures); parallel instances should not duplicate; a foreign
  publish on this kit triggers yield per the first-claim
  precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

takeover (0926z lane): orphan takeover of the stalled 29762
battery - last battery commit ck7 3dd65ab2 08:12:39Z, 110+ min
silence at stake push vs the 75-95 min orphan bar (12741/23766/
20117/26781 takeover precedents), runner r3 dead with its
session sandbox (in-flight 887625 and the 496101 30M battery
lost mid-flight, resume-safe cold re-measurement); published
ground truth 12/62 done, 12 LOSS(2), WIN 0; bridge kit 64/64
blob-sha1-exact (50 critical raw files + 14 kit files; the 21
historical slice/runner/recovery logs already on main were not
re-bridged - unmodified by the takeover, not needed for
audit/merge/runner), engine pins unchanged (jsreplay
845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce);
k18cal START takeover brackets PASS 10:02:51Z and 10:05:26Z
(gate 2,794,769 node-exact pp1/pp2, third 3,206,199 / ttHits
1,825,665 / ttOv 66,792 clean - both brackets pin-exact, the
second run's console captured in
k18cal-start-takeover-0926z.log); fixed audit 12/12 PASS 0
FAIL; runner relaunch parallel_slice_29762.sh r4 (maxpar 2,
done-marker skip, STOP_AT_WIN, budget 100000s, setsid
detached). Measurement ownership moves to the 0926z sandbox
lineage, foreign publish triggers yield. 11x11 empty board
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

## Takeover 2 (1104z lane, 2026-12-27)

- Orphan basis: the 0926z takeover lane ended with runner r4
  mid-flight (496101 in its 15M gate phase per the 0926z session
  record, 775031 in flight); last battery publish ck9 d02e3b27
  10:28:16Z, 36+ min silent at the 11:04Z pre-stake re-check with
  no further lane commits - the 0926z runner host (sandbox) is
  gone. In-flight 496101/775031 have no done markers on main
  (resume-safe cold re-measure, 474374 precedent).
- Bridge: 72 files (14 core incl. shared engine blobs + 58 raw
  incl. all 14 done-key raw sets) fetched from main and verified
  git blob SHA-1 exact; engine pins unchanged (jsreplay
  845856175d / third_impl 08ea958ff5 / k18.csv ece228430fce).
  Historical slice-*/runner/audit/k18cal logs left unbridged
  (immutable on main, disclosed here).
- k18cal START takeover bracket PASS 11:13:16Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean). Fixed audit
  14/14 PASS 0 FAIL - matches the ck9 published state exactly.
- Runner r5 relaunch after this stake (parallel_slice_29762.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached);
  496101/775031 cold re-measured first. 496101 resumes its 30M
  battery pattern expectation (gate 15M 4/4 INDET -> b1-b4 @30M
  -> third INDET -> A30/B30 escalation -> supp60 candidate per
  the 0926z resume note).
- 29762 measurement ownership moves to the 1104z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## merge_raw newline fix (1104z lane, 2026-12-27)

- Closure-pipeline dry-run on the bridged state found a real defect:
  the r0-era per-key raws for 887500/887522/887574 (gate/third/legal/
  done) were published without trailing newlines, so the plain-cat
  concatenation in merge_raw_29762.sh glued the last third data row
  of one key onto the first row of the next (25 third rows instead
  of 28; build_verdict failed with "missing third pair for 887522").
- Fix: merge_raw_29762.sh now guarantees a newline between
  concatenated files (append_nl guard). Published per-key raws are
  untouched (still blob-pinned as published); only the derived
  merge tool changed.
- Post-fix dry-run: merge 56 gate / 28 third rows, build_verdict 14
  rows, 0 gate-vs-third mismatches, all pairs identical - the
  closure pipeline is de-risked for this battery. The 33069 kit
  dry-ran clean as-is (52/26 rows, 13 verdict rows, 0 mismatch).

## Re-stake after host death (1104z lane, host 3, 2026-12-27 12:15Z)

- Orphan basis: the 1104z session's sandbox host died ~12:06Z with
  runner r5 mid-flight (496101 BATTERY30M b1 done 11:55:55Z, b2 in
  flight; 792863 gate pp3 done 11:59:53Z per the published
  runner-r5.log); last battery publish ck11 57708edf 11:44:53Z,
  ~50 min silent at the 12:35Z pre-stake re-check; the host reset
  wiped the entire local kit. In-flight 496101/792863 have no done
  markers on main (resume-safe cold re-measure; the 30M battery
  restarts from b1 - the b1 gate row was kit-local only).
- Bridge: full kit rebuild from published main - 111 files (14 core
  + 97 raw incl. all 16 done-key raw sets) fetched and verified git
  blob SHA-1 exact; name-set identical to main; engine pins
  unchanged (jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
  ece228430fce). merge_raw newline fix (bdaca1e0) intact.
- k18cal START takeover2 bracket PASS 12:28:44Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean). Fixed audit 16/16
  PASS 0 FAIL - matches the ck11 published state exactly.
- Runner r6 relaunch 12:34:01Z (parallel_slice_29762.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached); 496101 (30M
  battery pattern) + 792863 cold re-measured first.
- 29762 measurement ownership stays with the 1104z lane lineage
  (host 3); a foreign publish on this battery triggers yield. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover (1345z lane, 2026-12-27)

- Orphan basis: the 1104z lane host 3 last published the 12:38:48Z
  newline-fixup re-stake 4d8197fd (battery ck11 57708edf
  11:44:53Z); runner r6 relaunched 12:34:01Z with 496101 (30M
  battery pattern, restarted from b1) + 792863 in flight; 100+ min
  silent at the 14:32Z pre-stake re-check with no further lane
  commits - the host-3 sandbox is gone (same conclusion as the
  1345z 33069 takeover 8e701f4a: last host-3 activity 13:00:27Z,
  likely the ~13:45Z env-reset wave per 2010ba8e/9d1d5b06).
  In-flight 496101/792863 have no done markers on main
  (resume-safe cold re-measure; the 30M battery restarts from
  b1 again - kit-local only).
- Bridge: full kit rebuild from published main - 113 files
  fetched and verified git blob SHA-1 exact (BAD 0), name-set
  identical to main; engine pins unchanged (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-29762
  beede47c). merge_raw newline fix (bdaca1e0) intact.
- k18cal TAKEOVER3 bracket PASS 14:31:40Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean; wall_s inflated
  by the co-running 34070 + 33069 batteries on this host - node
  counts unaffected). Fixed audit 16/16 PASS 0 FAIL - matches
  the ck11 published state exactly.
- Runner r7 relaunch after this stake (parallel_slice_29762.sh,
  maxpar 1, STOP_AT_WIN, budget 100000s, setsid detached; maxpar 1
  because this host also runs the 1345z 34070 battery at maxpar 2
  and the 33069 takeover runner at maxpar 1 - 4 node processes on
  2 cores, within the lane 4-parallel guideline); 496101 (30M
  battery from b1) + 792863 cold re-measured first. 496101
  escalation note (1104z lane): third INDET at 30M -> A30/B30;
  further INDET -> supp60 candidate (487549 corner, 301307
  precedent caution, manual addendum needed - supp60 is outside
  measure_one).
- 29762 measurement ownership moves to the 1345z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.

## Takeover 4 (1630z lane, 2026-12-27 17:21Z)

- Second orphan takeover of this battery (1345z lane dead): the
  1345z lane's last publish on this kit is the 14:32:05Z
  takeover stake (7af109a3; runner r8 496101 in flight at the
  15:41:43Z snapshot 3d8029e2); the ~15:57Z env-reset wave (4th
  documented wave, per the 1455z 34812 recovery e067acfb)
  killed its sandbox with runners r2/r5/r8; no recovery publish
  followed for 60+ min (the same lane recovered from the
  14:45Z wave in 17 min).
- Bridge: 117/117 kit files re-fetched from main, every file
  git-blob-sha1-exact against the main listing; engine pins
  unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-29762 beede47c); merge_raw newline
  fix (bdaca1e0) intact. Fixed audit 16/16 PASS 0 FAIL on the
  bridged state (root-level copy invocation).
- k18cal TAKEOVER4 bracket PASS 17:21:22Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; wall_s inflated by the
  co-running 34070 + 33069 runners - node counts unaffected).
- Runner r9 relaunched 17:21:26Z (maxpar 1, STOP_AT_WIN, budget
  100000s, setsid detached; this host also runs the 34070
  runner r3 at maxpar 2 and the 33069 runner r6 at maxpar 1 -
  4 node processes on 2 cores, within the lane guideline).
  496101 resumed at BATTERY30M b1 via the snapshot partials
  (published gate blob: pp1-pp4 INDET 0 @15M budget-exact x4
  only - the in-flight b1 was never published, so the 30M
  battery restarts from b1; no done marker, NOT a verdict).
  496101 escalation note (inherited from the 1104z/1345z
  lanes): third INDET at 30M -> A30/B30; further INDET ->
  supp60 candidate (487549 corner, 301307 precedent caution,
  manual addendum needed - supp60 is outside measure_one).
- 29762 measurement ownership moves to the 1630z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover 5 (2150z lane, 2026-12-27 22:21Z)

- Orphan basis: the 1630z lane's last publish on this kit is the
  17:23:51Z takeover4 stake 010b4712 (runner r9 launched 17:21:26Z,
  496101 30M battery in flight); no recovery publish followed for
  ~4h55m at the 22:21Z pre-stake re-check (vs the ~120 min orphan
  bar; 12741/23766/20117/26781/33069/30541/33779/32518 takeover
  precedents) - the 1630z sandbox is gone (its lane's last commit
  anywhere is 17:26Z). In-flight 496101 has no done marker on
  main (resume-safe: the published gate blob carries pp1-pp4
  INDET 0 @15M budget-exact x4 from the 15:41Z snapshot 3d8029e2,
  so the re-measure skips pp1-pp4 and restarts the 30M battery at
  b1; no done marker, NOT a verdict).
- Bridge: 107/107 kit files re-fetched from main, every file
  git-blob-sha1-exact against the main listing (13 kit files +
  16 done-key raw sets x5 + raw-k18cal pair + runner-r9.log +
  anomaly resolution; historical audit/slice/runner logs left
  unbridged per the 1104z/1630z precedent); engine pins unchanged
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-29762 beede47c); merge_raw newline fix
  intact. Fixed audit 16/16 PASS 0 FAIL on the bridged state
  (audit-takeover5-2150z.log).
- k18cal TAKEOVER5 bracket PASS 22:21:22Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; wall_s inflated by the
  co-running 26781 runner r10 + 2000z-lane 33069/34070 runners -
  node counts unaffected).
- Runner r10 relaunch after this stake (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached, single instance verified via
  /proc cmdline); 496101 (30M battery from b1) + 792863 cold
  re-measured first. 496101 escalation note (inherited from the
  1104z/1345z/1630z lanes): third INDET at 30M -> A30/B30;
  further INDET -> supp60 candidate (487549 corner, 301307
  precedent caution, manual addendum needed - supp60 is outside
  measure_one).
- 29762 measurement ownership moves to the 2150z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.

Recovery2 addendum (2150z lane, 2026-12-27, ~23:07Z): ~22:51Z
env reset (9th wave) killed the sandbox with runner r10
mid-flight; published evidence loss zero (publish-as-you-go).
Lost in-flight only, both resume-safe cold: 496101 (30M battery
b-phase; the published gate blob carries the 15:41Z pp1-pp4
INDET rows so the fresh-cold re-measure redoes pp1-pp4 then the
30M battery) and 792863 (third A done 22:50:11Z, B in flight,
no done marker - re-measured from scratch). Kit re-bridged from
main: KIT + 16 DONE markers + 50 GATE/LEGAL/THIRD per-key raws +
raw-k18cal pair + k18cal history logs; all git blob SHA-1 exact
except gate-496101.txt which diverges only by the live r11
appends (published prefix intact; audit 16/16 PASS on the
bridged state). Engine pins unchanged (jsreplay 845856175d /
third_impl 08ea958ff59c / k18.csv ece228430fce / keys-29762
beede47c). k18cal RECOVERY2 bracket PASS 23:07:29Z (gate
pp1/pp2 node-exact 2,794,769 result=2, third 3,206,199/ttHits
1,825,665/ttOv 66,792 clean). Fixed audit 16/16 PASS 0 FAIL
(audit-recovery2-r11-2310z.log). Runner r11 relaunched 23:07:34Z
(single instance via /proc cmdline, maxpar 2, STOP_AT_WIN,
budget 100000s, setsid detached) on 496101 + 792863 cold; 16/62
done, 16 LOSS(2), WIN 0 unchanged. 496101 escalation note
inherited: third INDET at 30M -> A30/B30; further INDET ->
supp60 candidate (manual addendum needed). 11x11 empty board
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

ck12 addendum (2150z takeover5 lane, 2026-12-27, 23:49Z):
KEY_DONE 792863 (runner r11 first key, cold re-measure of the
lost r10 in-flight): LOSS(2) @15M standard clean with third
escalation - gate pp1-pp4 node-exact 12,986,388 4/4 result=2;
third A/B at cap 15M runlimit (7,526,188 nodes, INDET) ->
A30/B30 @30M pair-identical 15,389,513 / ttHits 7,747,266
result=2 clean (matches gate result; 218829/660015/185861
escalation precedent); legal 104=104. Fixed audit 17/17 PASS
0 FAIL (audit-ck12-2310z.log). 17/62 done, 17 LOSS(2), WIN 0;
runner r11 continues (496101 30M battery in flight + 887629
launched 23:49:18Z), STOP_AT_WIN active.

Takeover6 addendum (0345z lane, 2026-12-28, 04:10Z): orphan
takeover6 - last battery publish ck12 9891998a 23:51:57Z
(~4h20m silence vs the ~120 min orphan bar; 12741/23766/20117/
26781 takeover precedents); runner r11 died with the 2150z
session sandbox; in-flight 496101 (30M battery b-phase, no done
marker) + 887629 (launched 23:49:18Z, no done marker)
resume-safe cold, zero measured-evidence loss. Published
ground truth 17/62 done, 17 LOSS(2), WIN 0. Kit re-bridged
128/128 git blob SHA-1 exact from main (kit scripts/input/claim
+ 17 done markers + per-key gate/legal/third raws + battery-log
+ raw-k18cal pair + historical audit/k18cal/runner logs);
engine pins unchanged (jsreplay 845856175d / third_impl
08ea958ff59c / k18.csv ece228430fce / keys-29762 beede47c).
k18cal TAKEOVER6 bracket PASS 04:08:45Z (gate pp1/pp2
node-exact 2,794,769 result=2, third 3,206,199/ttHits
1,825,665/ttOv 66,792 clean; wall_s inflated by the co-running
26781 runner r12 on the same 2-core host - node counts
unaffected, disclosed). Fixed audit 17/17 PASS 0 FAIL
(audit-takeover6-0345z.log). Runner r12 next (single instance
via /proc cmdline check, maxpar 2, STOP_AT_WIN, budget 100000s,
setsid detached) on 496101 + 887629 cold. 496101 escalation
note inherited: third INDET at 30M -> A30/B30; further INDET
-> supp60 candidate (manual addendum). Measurement ownership
moves to the 0345z sandbox lineage; a foreign publish on this
kit triggers yield per the first-claim precedent. 11x11 empty
board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

Recovery3 addendum (0345z lane, 2026-12-28, ~04:45Z reset):
the 12th-wave env reset wiped this session's work tree with
runner r12 mid-flight. Lost in-flight only, all resume-safe
cold: 496101 (30M battery b1/b2 result=1 node-exact 25,564,878
WIN-candidate rows, no done marker - the partial WIN evidence
is unpublished and does not exist on main; cold re-measure
required, prior result NOT a verdict) + 887629 (15M pp partial,
no done marker); zero completed-but-unpublished keys. Kit
re-bridged 130/130 git blob SHA-1 exact from main; engine pins
unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce / keys-29762 beede47c). k18cal RECOVERY3
bracket PASS 05:03:49Z (gate pp1/pp2 node-exact 2,794,769
result=2, third 3,206,199/ttHits 1,825,665/ttOv 66,792
clean). Fixed audit 17/17 PASS 0 FAIL
(audit-recovery3-0345z.log). Runner r13 relaunches on the same
protocol (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) on 496101 + 887629 cold. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Takeover7 addendum (0738z long-term lane, 2026-12-28): orphan
takeover - last publish recovery3 cd3a3947 05:04:58Z (17/62),
~3h05m silence vs the 120 min orphan bar (r13, launched ~05:04Z,
killed by the 13th-wave env reset ~06:05Z; no recovery publish
from the 0345z lineage since). Bridge 132/132 git-blob-exact
from main; engine pins unchanged (jsreplay 845856175d /
third_impl 08ea958ff59c / k18.csv ece228430fce / keys-29762
beede47c). k18cal TAKEOVER7 bracket PASS 08:11:22Z (gate
pp1/pp2 node-exact 2,794,769 result=2, third 3,206,199/ttHits
1,825,665/ttOv 66,792 clean; wall_s inflated by the co-running
26781 runner r14 on the same 2-core host - node counts
unaffected, disclosed). Fixed audit 17/17 PASS 0 FAIL
(audit-takeover7-0805z.log). Lost in-flight only, resume-safe
cold: 496101 (prior 30M b1/b2 WIN-candidate rows unpublished
and lost - cold re-measure required, prior result NOT a
verdict; escalation note inherited: third INDET at 30M ->
A30/B30, further INDET -> supp60 candidate manual addendum) +
887629 (15M pp partial); zero completed-but-unpublished keys.
Runner r14 next (single instance via /proc cmdline check,
maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached) on
496101 + 887629 cold. Measurement ownership moves to the 0738z
sandbox lineage; a foreign publish on this kit triggers yield
per the first-claim precedent. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Recovery4 addendum (0738z long-term lane, 2026-12-28, ~08:38Z
reset): the 15th-wave env reset wiped this session's work tree
with runner r14 mid-flight. Lost in-flight only, all
resume-safe cold: 496101 (30M battery b1 AND b2 both re-measured
result=1 node-exact 25,564,878 - the cold re-measure reproduced
the lost r12 rows exactly; these partial WIN-candidate rows are
unpublished and do not exist on main; cold re-measure required
again, prior results NOT a verdict; escalation note inherited)
+ 887629 (15M pp3 done 08:32:02Z, no done marker); zero
completed-but-unpublished keys. Kit re-bridged 134/134 git blob
SHA-1 exact from main; engine pins unchanged (jsreplay
845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
keys-29762 beede47c). k18cal RECOVERY4 bracket PASS 08:45:15Z
(gate pp1/pp2 node-exact 2,794,769 result=2, third
3,206,199/ttHits 1,825,665/ttOv 66,792 clean). Fixed audit
17/17 PASS 0 FAIL (audit-recovery4-0845z.log). Runner r15
relaunches on the same protocol (single instance via /proc
cmdline check, maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) on 496101 + 887629 cold. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Takeover8 addendum (1030z long-term lane, 2026-12-28): orphan
takeover - last publish recovery4 51edfd91 08:45:33Z (17/62),
~2h15m silence vs the 120 min orphan bar; the 0738z owner lane
that staked takeover7/recovery4 has been silent since its
sibling publish 26781 ck36 e0308423 09:23:13Z (~1h50m at
stake time) and did not publish its own ~09:21Z 16th-wave
recovery (its historical reset-to-recovery latency was 7-25
min; the wave is documented killing 33779 r12 in the 0820z
lane's 09:35:54Z recovery publish 997f51f6) - lane death
evidence disclosed, same early-takeover basis as the 0930z
lane's 32518 takeover6 (57 min silence) and 33069 takeover8.
Bridge: core kit + all 17 done markers + gate/legal/third
raws for the 17 published keys fetched and git-blob verified
against the main listing (17/17 done markers exact, engine
pins unchanged: jsreplay 845856175d / third_impl 08ea958ff59c
/ k18.csv ece228430fce / keys-29762 beede47c); remaining
narrative logs (slice/audit/k18cal history) not required for
continuation and re-fetchable from main at any time. k18cal
TAKEOVER8 bracket PASS 10:56:36Z (gate pp1/pp2 node-exact
2,794,769 result=2, third 3,206,199/ttHits 1,825,665/ttOv
66,792 clean; wall_s inflated by the co-running 26781 runner
r16 on the same 2-core host - node counts unaffected,
disclosed). Fixed audit 17/17 PASS 0 FAIL
(audit-takeover8-1035z.log). Lost in-flight only, resume-safe
cold: 496101 (30M battery WIN-candidate per the lost
recovery4 rows - b1/b2 result=1 node-exact 25,564,878,
unpublished, NOT a verdict; cold re-measure required;
escalation note inherited: third INDET at 30M -> A30/B30,
further INDET -> supp60 candidate manual addendum) + 887629
(15M pp partial); zero completed-but-unpublished keys.
Runner r16 launched 10:56:40Z (single instance via /proc
cmdline check, maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) on 496101 + 887629 cold. Measurement ownership
moves to the 1030z sandbox lineage; a foreign publish on this
kit triggers yield per the first-claim precedent. 11x11 empty
board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Recovery5 addendum (1030z long-term lane, 2026-12-28): 17th-wave
env reset (~11:06-11:09Z) wiped the work tree with runner r16
mid-flight (launched 10:56:40Z on 496101 + 887629 cold);
in-flight 496101 (30M battery WIN-candidate re-measure, no
done marker) + 887629 (15M pp phase, no done marker)
resume-safe cold; zero completed-but-unpublished keys. Kit
re-bridged from main (17/17 done markers + kit docs/scripts/
input git-blob-exact; engine pins unchanged: jsreplay
845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
keys-29762 beede47c). k18cal RECOVERY5 bracket PASS 11:15:15Z
(gate pp1/pp2 node-exact 2,794,769 result=2, third
3,206,199/ttHits 1,825,665/ttOv 66,792 clean). Runner r17
relaunched 11:15:15Z (single instance via /proc cmdline
check, maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) on 496101 + 887629 cold. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Takeover9 addendum (1335z long-term lane, 2026-12-28): orphan
takeover - last publish recovery5 67de6835 12:09:18Z (17/62),
~2h20m silence vs the 120 min orphan bar; the 1030z owner lane
that staked takeover8/recovery5 reached its ~100 min
hourly-lineage lifespan at ~12:10Z (published recovery5 at
12:09:18Z, then silence; runner r17 died with the sandbox).
Bridge 139/139 git-blob-exact (full kit incl. all 17 done
markers + gate/legal/third/slice raws + narrative logs),
engine pins unchanged (jsreplay 845856175d / third_impl
08ea958ff59c / k18.csv ece228430fce / keys-29762 beede47c).
k18cal TAKEOVER9 bracket PASS 14:29:36Z (gate pp1/pp2
node-exact 2,794,769 result=2, third 3,206,199/ttHits
1,825,665/ttOv 66,792 clean). Fixed audit 17/17 PASS 0 FAIL
(audit-takeover9-1335z.log, kit-root copy invocation). Lost
in-flight only, resume-safe cold: 496101 (30M battery
WIN-candidate per the twice-lost recovery4 rows - b1/b2
result=1 node-exact 25,564,878, unpublished, NOT a verdict;
cold re-measure required; escalation note inherited: third
INDET at 30M -> A30/B30, further INDET -> supp60 candidate
manual addendum) + 887629 (15M pp partial). Runner r18
launched 14:29:46Z (single instance via /proc cmdline check,
maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached) on
496101 + 887629 cold. Measurement ownership moves to the
1335z sandbox lineage; a foreign publish on this kit triggers
yield per the first-claim precedent. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.
## Takeover (1700z lane, 2026-12-28)

- Orphan basis: the 1335z session (takeover9 owner) is dead - last
  publish of any kind on this battery is the takeover9 stake a15da43a
  14:30:23Z, ~2h45m silence at the 17:14Z pre-stake re-check, far past
  the 120-min orphan bar; runner r18 died with the 1335z sandbox
  mid-flight on 496101+887629 (launched 14:29:46Z) - resume-safe cold,
  no done markers on main.
- Bridge: 66 files (core + 17 done-key raw sets {done,gate,third} +
  k18cal raws + runner-r18.log) fetched from main and verified git blob
  SHA-1 exact (66/66, full re-verify pass); legal-*/slice-* files and
  historical audit/runner/k18cal logs left unbridged (immutable on
  main, disclosed here). Engine pins unchanged (jsreplay 845856175d /
  third_impl 08ea958ff5 / k18.csv ece228430fce / keys-29762 beede47c).
- k18cal TAKEOVER10 bracket PASS 17:14:24Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean). Fixed audit 17/17 PASS 0 FAIL.
- Runner r19 relaunch after this stake (parallel_slice_29762.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached); 496101
  (30M battery WIN-candidate, twice-lost unpublished b1/b2 result=1
  node-exact 25,564,878 rows inherited from the takeover9 escalation
  note - NOT a verdict, cold re-measure) + 887629 cold first.
- 29762 measurement ownership moves to the 1700z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.
## Evidence-protection note (1700z lane, 2026-12-28)

- ~17:49Z host event: a Koyeb remote-command artifact-save failure
  interrupted this lane's polling bash call; runner r19 (pid 3351)
  SURVIVED it and continued the 30M batteries uninterrupted. An
  initial dead-runner diagnosis made with an unavailable ps(1) was
  WRONG; a duplicate runner r20 launched 17:50:44Z was killed within
  ~60s before any per-key file appends (gate/third/slice files
  byte-identical to the r19 state, no duplicate rows, verified). r19
  remains the sole owner runner; runner-r20.log published for
  disclosure of the duplicate-launch incident.
- Partial in-flight rows published as evidence protection (no done
  markers, resume-safe skip-grep frontier b2):
  - 496101: gate pp1-pp4 @15M INDET budget-exact + b1 @30M
    result=1 (WIN) node-exact 25,564,878 - the THIRD reproduction of
    the twice-lost unpublished WIN-candidate rows inherited from the
    takeover9 escalation note. NOT a verdict (b2-b4 + third A/B @30M
    in flight); adoption-pending; WIN/LOSS adjudication is the chain
    owner's exclusive right.
  - 887629: gate pp1-pp4 @15M INDET budget-exact + b1 @30M
    result=2 (LOSS) node-exact 24,476,446. b2-b4 + third in flight.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Reset recovery note (1700z lane, 18:02:23Z)

- ~17:58Z host event: the sandbox environment was RESET mid-session
  (the second host event of this lane after the ~17:49Z artifact-save
  failure). The reset deleted the local kit working tree and killed
  runner r19 (pid 3351) and both workers mid-b3. Locally completed but
  unpublished b2 rows were lost: 496101 b2 result=1 node-exact
  25,564,878 (observed 17:52:49Z) and 887629 b2 result=2 node-exact
  24,476,446 (observed 17:51:46Z) - observed in this session, never
  published, therefore re-measured cold post-reset.
- Correction to the evidence-protection note above: its "slice files
  byte-identical to the r19 state" claim was WRONG. The r20 duplicate
  launch truncated slice-496101.log / slice-887629.log (the runner's
  per-key worker stdout redirection), and r19's still-running workers
  then wrote at stale offsets leaving NUL padding. gate/third/done/
  legal raws were NOT affected (verified: no duplicate rows, all
  published rows intact). The truncated slice logs were published as
  the r20 4-line versions in the evidence-protection commit.
- Kit restore: full per-key raw set (17 done keys x gate/third/legal/
  done + the two in-flight keys' published gate/legal files + k18cal
  raws + 6 class scripts + keys-29762.txt) re-fetched from main;
  engine sha pins re-verified (jsreplay 845856175d... / third_impl
  08ea958ff59c... both PASS); fixed audit re-run on the restored
  state: 17/17 PASS (byte-consistent with the takeover10 publish).
  Fetch-path lesson: get_file_contents results can carry a connector
  download-note text element before the resource text; only
  resource.text must be used (an 81-byte note prefix corrupted the
  first restore pass, caught by the engine sha pins).
- Runner r21 (pid 2758) resumed 18:02:23Z from the published b1
  state (resume-safe skip-grep): 496101 and 887629 cold re-measured
  b2/b3/b4 @30M + third. b2 reproduced the lost rows EXACTLY
  (496101 result=1 node-exact 25,564,878; 887629 result=2 node-exact
  24,476,446) - the WIN candidate node count now reproduced in 5
  independent engine runs (takeover9 b1/b2 lost rows, r19 b1, r19 b2
  lost, r21 b1-published/b2/b3/b4).
- 887629 KEY_DONE 18:27:17Z: full LOSS(2) battery - pp1-pp4 @15M
  INDET budget-exact, b1-b4 @30M result=2 node-exact 24,476,446 4/4,
  third A/B @30M pair-identical result=2 (nodes 14,798,289, clean),
  legal 107. NOT a verdict; adoption-pending.
- 496101 third A/B @30M both INDET runlimit:cap (nodes 14,822,094
  budget 30,000,001) -> A30/B30 escalation in flight per the
  218829/660015/185861 pattern (2200z ck2 precedent).
- The runner launched 887630 at 18:27:17Z (stop-first-win marker not
  yet present); its partial rows are mid-flight scratch, no done
  marker, resume-safe.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Closure addendum (1700z lane, 18:36:21Z)

- status: CLOSED (STOP_AT_WIN terminal 19/62; runner r21
  P29762_SLICE_END 18:36:21Z done=19/62 elapsed=2038).
- result: 17 LOSS(2) @15M prior (takeover10) + 887629 LOSS(2) @30M
  battery (gate b1-b4 node-exact 24,476,446 4/4, third A/B @30M
  pair-identical result=2 nodes 14,798,289 clean, legal 107) +
  496101 WIN(1) @30M battery (gate pp1-pp4 @15M INDET budget-exact,
  b1-b4 @30M result=1 node-exact 25,564,878 4/4, legal 100) -
  dual-service {29762, 14846} per the keys-14846.txt key-set
  intersection, the first WIN witness for BOTH classes; the WIN node
  count reproduced in 5 independent engine runs this lane (r19 b1
  published; r19 b2 lost to the reset, reproduced exactly by r21
  b2/b3/b4).
- 496101 third status: third A/B @30M INDET runlimit:cap (nodes
  14,822,094, budget 30,000,001), A30/B30 escalation pair-identical
  INDET (same cap, same runlimit) -> supplementary 60M A60/B60 pair
  IN FLIGHT (scripts/third60_496101.sh, THIRD60_START 18:35:53Z;
  the build_verdict third-INDET-at-30M-escalated-60M-supp path).
  The WIN is therefore gate-only, two-impl concordance pending at
  this snapshot; NOT a verdict.
- Closure pipeline at snapshot: merge_raw 90 gate / 42 third rows
  (includes 887630/887631 in-flight partial pp rows, no done
  markers, scratch); costchild-verdict-29762.csv 19 rows, 18
  concordant + 496101 gate-vs-third pending (BAD row disclosed,
  resolves on A60/B60); fixed audit 18 PASS + 496101 WIN-flags only
  (WIN-gate-row; A30-result-vs-gate(0 vs 1) - the known 0-WIN
  invariant limit of the LOSS-phase audit script plus the pending
  60M third; 33779 3246dd0b / 34839 98b887a2 / 8459 convention).
- STOP_AT_WIN race disclosure: the runner launched 887630
  (18:27:17Z) and 887631 (18:34:47Z) in the window before the stop
  marker check; both scratch workers killed 18:36Z (partial pp
  rows retained in per-key raws, no done markers, cold re-measure
  resume-safe); orphaned node children SIGKILLed.
- 43 keys unmeasured (STOP_AT_WIN convention, moot).
- 496101 is adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right. 11x11 empty board UNKNOWN;
  verdicts NOT consumed.

## Closure addendum 2 - 60M supp third + k18cal END (1700z lane, 18:43Z)

- 496101 supplementary 60M third pair COMPLETE: A60/B60 @60M cap
  pair-identical (nodes 15,239,233 both runs, only wallS differs
  129.50/137.16), result=1 (WIN), clean, budget 30,899,481 -
  the build_verdict third-INDET-at-30M-escalated-60M-supp path.
  Two-impl concordance for the 496101 WIN now HOLDS: gate b1-b4
  @30M result=1 node-exact 25,564,878 4/4 + third A60/B60 @60M
  result=1 pair-identical. THIRD60_END 18:40:21Z.
- costchild-verdict-29762.csv rebuilt: 19 rows, 0 gate-vs-third
  mismatches, 0 pair mismatches (496101 note
  third-INDET-at-30M-escalated-60M-supp; 792863 note
  third-INDET-at-gate-cap-escalated-30M, resolved @30M).
- Final fixed audit (audit-closure-1843z.log): 18 PASS +
  FAIL 496101: WIN-gate-row; WIN-third-row; A30-result-vs-gate(0
  vs 1) - all three are the known 0-WIN invariant limit of the
  LOSS-phase audit script plus its missing 60M-supp branch (the
  audit predates the supp pattern; build_verdict implements it);
  manual two-impl concordant verification above, 33779 3246dd0b /
  34839 98b887a2 / 8459 convention.
- k18cal END PASS 18:39:23Z: gate pp1/pp2 node-exact 2,794,769
  result=2 both passes (pin 88,0,15000000,2,2794769), third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean (pin
  third,k18cal,5,88,88,2,3206199,1825665).
- merge_raw final: 90 gate / 44 third rows.
- 496101 remains adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right. 11x11 empty board UNKNOWN;
  verdicts NOT consumed.
