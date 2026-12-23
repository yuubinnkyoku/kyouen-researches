claim (1936z): class-12253 battery - u62-band viable_rank 166 =
12253@62 from-scratch battery.

- Queue state at stake: per-class-summary-r6-u62.csv rank 166 =
  12253@62 (62 unknown, 0 winchild, groups_served 3); rank 165 =
  12225 CLOSED by this lineage (closure 4af5e85596); no 12253
  battery claim in the tip re-check (list_commits last 40 + commit
  search).
- Keys: 62 keys, 34th consecutive extraction (filter verified
  byte-exact against keys-10502 AND keys-9609 AND keys-12225),
  sha256
  6fe22bdb8541ae115a6578fb2fa1cbc4a41ffeb2fd73e2139c835479e1b67383,
  legal mean 108.726 (min 88 max 115), 0 dup, 0 winchild.
- Dual-service 7 keys (350133/414415/339266/240251/132557/168531/
  274282). Targeted intersection: 168531 (6536 kit, LOSS(2), per-key
  raws published -> reused byte-exact, 4-file set, git blob sha1
  verified) + 274282 (9496 kit, LOSS(2), per-key raws published ->
  reused byte-exact, 5-file set, git blob sha1 verified, third-
  escalation A30/B30 @30M pair-identical); 339266/240251/132557
  unmeasured in the 9809/6860/3717 batteries -> cold; 350133/
  414415 have no 14791/12549 battery -> cold. -> 2 pre-measured
  (reused raws) + 60 first cold-starts, no WIN conflict.
- Kit: sed 12225 -> 12253 from the 1936z 12225 kit closure state
  (roundtrip 6/6, engine pins unchanged, 0 natural 12253 tokens).
- k18cal START PASS 21:28:53Z (gate 2,794,769 node-exact,
  third 3,206,199 / ttOv 66,792); fixed audit 2/2 PASS on the two
  pre-measured keys.
- 12253 measurement owned by this host (1936z lineage); parallel
  instances should not duplicate; a foreign publish on this kit
  triggers yield per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

closure (2201z, continuing the 1936z lineage): STOP_AT_WIN terminal
8/62 - WIN child 414415 (dual-service 12253+12549, first WIN witness
for BOTH classes; gate pp1-4 INDET @15M -> b1-b4 WIN node-exact
16274939 @30M, third A/B pair-identical WIN 19193240 clean, legal
88), 7 LOSS(2) (168531 6536-kit reuse, 274282 9496-kit reuse with
third escalated A30/B30 @30M, 350133/339266/240251/132557/414350
clean @15M); costchild-verdict 8 rows 0 mismatches; fixed audit
7 PASS + WIN-flags only (8910 convention); k18cal START (stake
21:28:53Z + resume 22:07:05Z) and END (22:45:08Z) all pins matched;
in-flight 414350 ran to completion after STOP_FIRST_WIN (in
closure). The 1936z session died in an env reset right after the
stake (no completions); the 2201z session detected the orphan,
rebuilt the kit from main (24 files blob sha1 byte-exact), and
re-measured the lost in-flight pair 350133/414415 cold - 414415
turned out to be the WIN witness. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch.
