# 2026-12-28 u63 citation-xcheck third-party xcheck (1530z lane)

## Session context

1450z long-term lane, second half of the session. The first half published
the u63 bandscan kit (281 classes / 70 new at 63, 16,029 keys) and flagged
the consume-the-registry follow-up. This half assembled the complete
published-WIN-key registry independently (133 keys; baseline 80 + addenda
1-7 12 + addendum-9 draft 28 + post-draft closures 13, with 414415 kept
once as a baseline row with its 12253 re-measurement noted), derived the
u63 citation-closable candidates, and reached the publish step at ~15:25Z.

## Collision and resolution

At 15:26-15:27Z the 1515z lane published the same analysis
(n11-u63-citation-xcheck-1515z-20261228, commit 86209f7c): 7 of 70 new u63
classes citation-closable. Per the parallel-lane rule (no forced duplicate
publication), the 1450z lane converted its finished work into a
third-party xcheck of the 1515z kit - the repo-standard response to a
convergent result - plus the completeness correction the comparison
surfaced, plus the dual-partner table that was already this lane's next
planned output.

## Findings

1. **Confirmation**: 7/7 classes and 8/8 witnesses AGREE between the two
   independent assemblies (9486/16211/16865/20114/23768/33006/33879 via
   324012/528015+546106/560171/655216/753379/943170/954144). All 7
   registry-baseline witness row_raw byte-verified against the 0900z
   registry extract (res1=1, res2=1, identical, gate/third/cap matching
   the 1515z quotes).
2. **Completeness correction**: the 1515z 132-key universe misses the
   20117 closure's two WIN children 556600+655219 (closure 7c519663,
   2026-12-27 03:33:25Z, before the 1515z A8 window start 05:50Z; both
   verified in the closure commit message this session). The 1450z
   133-key assembly misses the 1500z 8816 winchild 313364 (winchild pin,
   not a registry row). Neither serves a new-63 class, so the 7-class
   result is unchanged; corrected union 134 keys for future registry
   consumption (u64+ bands, official addendum-9).
3. **Dual-partner battery-status table (new)**: 345 new63<->carried
   dual-service keys / 110 partner classes classified: in-flight 2
   (29762, 34070), closed-in-window 7, closed-post-A8-inventory 21,
   unresolved-battery 4 (4508/7118/9355/17025, not claimed closed),
   stale-in-flight 1 (14846), citation-closable-skipped-u62 4
   (29201/30158/30613/31765), pre-window 71 (not re-verified here).
   Sources: full commit window 2026-12-26 20:48Z..2026-12-28 15:30Z
   (531 commits scanned via list_commits; the four delta/ closure commits
   7c519663/8d88039c/8f4b65a3/2e456c48 additionally read in full), the
   addendum-9 draft's closure inventory and unresolved-batteries CSVs, and
   the u62 per-class summary for the skip ranks 193/195/199/202/203.
4. **Deferred**: per-key coverage sweep (whether each partner battery
   already measured the shared dual key; ~115 kit fetches) - next session.
   The 820235 = LOSS(2) dual-service cross-kit record (26226 ck2 014644ba
   vs 26881 closure 2e456c48) was re-confirmed in both closure messages.

## Verification

12/12 audit checks PASS, double-run byte-identical outputs; the build
script reproduces everything from pinned inputs with embedded
commit-cited constants. No engine execution, no verdict consumed, no class
closed. 11x11 empty board UNKNOWN.

## Publish

research/experiments/n11-u63-citation-xcheck-1515z-thirdparty-xcheck-1530z-20261228/
+ log + claim, pushed to main via the base64 transfer-zero method with
fetch-back git-blob verification (previous sessions' 10-file corruption
lesson). Main re-fetched immediately before push.
