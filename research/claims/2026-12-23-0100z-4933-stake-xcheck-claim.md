# claim (0100z): class-4933 stake-kit independent xcheck -- ALL PASS (33/33 kit checks + fresh-cold k18cal bracket node-exact + stage2 addendum-7 re-run PASS + registry 0-pre-measured re-verified)

- Session context: 0100z long-lane session (fresh host, node v22.23.5, 2
  cores). Target: the published n11-4933 battery stake kit (2350z session,
  u62 band viable_rank 141, stake bbe6081068 / ck2 bf7180580a). No
  parallel 4933-xcheck claim, experiment, or log existed at the
  immediately-before-push re-check (claims + experiments + log listings).
- All checks re-derive from published files only (bandscan u62 children
  CSV git blob 121584c039ce... byte-exact after CRLF restoration; the
  4933/4508/3984 kit files sha-pinned; the 10 addendum chain/delta CSVs).
- Results: XCHECK-4933-STAKE 33 PASS 0 FAIL. keys-4933.txt reproduced
  byte-exact from the u62 children CSV (18th consecutive extraction;
  keys-3984.txt and keys-4508.txt re-reproduced from the same CSV);
  62 keys, legal mean 105.7258 (86..113), 0 dup, 0 winchild;
  dual-service 185847 (4933 6126) / 143718 (4933 13547). MANIFEST 12/12
  pins + true-empty self-line. Sed staging 4508 -> 4933 exact 6/6 both
  directions, 0 residual tokens. Engine pins 3/3. k18cal START raws pins
  all match. ck2 raws (185847): gate 4/4 LOSS(2) @15M node-exact
  5,370,801, third A/B pair-identical LOSS(2) (wall-only diff), legal
  102 == 102, two-impl agreement.
- Fresh-cold k18cal START bracket reproduced on this host: gate pp1/pp2
  node-exact 2,794,769 @15M; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites=66,792 / clean / quads=95,670 / memoPower=22. Diff vs
  published: wall_s only.
- stage2_verify_addendum7.py re-run from published files: PASS
  (baseline 2,113/2,063/98/105; delta 69; post-state 2,182/2,132/101/110).
  First fresh-host re-run beyond the 2350z in-session run.
- Registry re-verification: post-state 2,132 kids vs the 62 keys:
  0 pre-measured (all first cold-starts, as claimed). 185847/143718 have
  no published WIN rows (4933 not citation-closable, as claimed).
  In-flight done sets 32892 23 / 34138 10 / 34337 16 / 4508 8: 0
  intersection with the 62 keys.
- Epistemic state: 11x11 empty board UNKNOWN (unchanged). Verdicts NOT
  consumed; every re-verified row remains adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone. The 185847 LOSS(2)
  measurement is a battery-era scratch row, not an adjudicated verdict.
- Kit: research/experiments/n11-4933-stake-xcheck-0100z-20261223/
  (MANIFEST-sha256, self-line true-empty convention).
- Log: research/log/2026-12-23-4933-stake-xcheck-0100z.md.
