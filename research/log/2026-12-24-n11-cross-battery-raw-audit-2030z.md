# n11 cross-battery raw audit (2030z session, 2026-12-24)

## n11 cross-battery raw audit (2030z): 276/276 done keys independently re-verified from main raws

- Scope: all 8 n11 batteries on main (6126/7118/9496/9498/11038/12146/
  12255/7626), every done key's 5 raw files (done/gate/third/legal/slice)
  fetched from raw.githubusercontent.com main and byte-verified against the
  git blob sha1 from a fresh directory listing (pure-JS SHA-1, self-tested;
  2000-byte boundary artifacts auto-corrected and sha-checked).
- 276 done keys audited, 0 FAIL: 275 resolved LOSS(2) (gate pp1-pp4
  node-exact 4/4, 30M keys additionally b1-b4 node-exact; third A/B
  pair-identical clean result==finalRes, escalation keys verified at
  A30/B30 @30M; legal count and key_lo/hi consistent across
  gate/third/legal/slice; slice LEGAL derived==expected; slice KEY_DONE
  line matches done marker), 1 key INDET-at-30M (274934, see below).
- k18cal brackets: 8/8 kits PASS, 156 gate rows + 75 third rows all
  pin-exact (gate nodes 2,794,769 / third nodes 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 / quads 95,670 / legal 88/88 clean).
- Cross-battery determinism: 274316 measured in both 9498 and 12255 with
  identical values (gate 6,420,032 / third 7,514,023 / legal 108 / done
  16:30:10Z); all 5 git blob sha1 identical across both kits.
- Findings:
  - 274934 (7626): first audited INDET-at-30M key. 15M gate INDET at
    budget (4/4 node-exact 15,000,000), 30M battery INDET at budget (b
    rows node-exact 30,000,000), third A/B/A30/B30 all runlimit:cap
    (nodes 30,000,001, ttHits 14,747,068, ttOverwrites 25,805,688),
    legal 106 consistent. done marker capres=30000000 res15=0 is a
    battery-exhausted marker, NOT a resolution. 60M lane candidate;
    verdict cache must treat this key as unresolved.
  - gate-323395.txt (9496): pp4 row budget field reads 1500000 (typo,
    one zero short). Measurement unaffected (pp1-pp4 all node-exact
    7,843,931 result=2; third 9,428,993 / legal 115 consistent), but a
    strict verifier checking budget==cap on every gate row will flag
    this key. Recommend re-publish or annotation at next 9496 touch;
    do not silently edit published raws.
  - Slice logs absent at audit time: 6126: 185847, 218829; 9496:
    199231; 12255: 168564, 343776. (9498: 199266/322315/323584 absent
    at first listing, present at re-listing.)
  - legal-*.txt 7th field is the legal-probe status (constant 2), not
    the search verdict; audit invariant corrected accordingly (it had
    coincidentally held for all-LOSS key sets).
  - Observation: inside 12146, two distinct-key pairs share identical
    node counts (377456/413183: 2,220,749/2,504,049; 399488/408933:
    1,771,432/1,992,963) with different legal counts; both members
    independently verified. Recorded as-is.
- Tooling notes for future audits: github_app directory listings can be
  served stale (~25-60 min) after parallel pushes; stale listing shas
  cause false "unverified" on recently re-published files. Re-list and
  retry resolves it (all retry batches passed via raw web, 0 API
  calls). raw CDN /main/ serves current content; commit-pinned
  download_url from a stale listing is also stale.
- Snapshot note: 7626 audited at 44/62 done (battery still progressing,
  1940z session); 12146 at 61/62. Later done keys are not covered by
  this audit.
- Epistemic state: 8 batteries, 276 done keys measured (275 LOSS(2),
  1 INDET-at-30M); 11x11 empty board **UNKNOWN** (unchanged); verdicts
  NOT consumed; all rows adoption-pending scratch; WIN child 0.
