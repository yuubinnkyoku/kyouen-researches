claim (1705z): class-12741 battery env-reset recovery (0830z lineage,
1545z takeover #10 continuation).

- Env reset ~16:47Z wiped the local work tree and killed runner r21
  (pid 7076, up since 15:53:52Z). Published state is intact: ck25-ck30
  (fdaea249 / 8612bb8f / 14012e34 / 5da48f8b / d7d9e48c / c52e441f)
  put 52/62 done keys in-repo; the ck30 push returned its commit sha
  and this session's full bridge re-verified every published file
  byte-exact (275 raw + 19 kit files, git blob sha1, 0 mismatch).
- Losses from the reset: 436504 (KEY_DONE locally ~16:44Z, unpublished
  at reset -> cold re-measure, 474374 precedent) and 422210 (in-flight
  at reset, resume-safe -> cold re-measure). Both are the first two
  incomplete keys in keys-file order, so runner r22 picks them up
  first automatically.
- r21 post-launch log tail was lost with the tree; the repo
  runner-r21.log ends at launch 15:53:52Z. The ck25-ck30 per-key raws
  are the completion record for every key r21 measured.
- Recovery verification this session: kit re-bridged from main HEAD
  29792a6c (engine pins unchanged: jsreplay 845856175d...,
  third_impl 08ea958ff59c...). k18cal START PASS 16:53:56Z (gate
  pp1/pp2 node-exact 2,794,769; third 3,206,199 / ttHits 1,825,665 /
  ttOv 66,792 / quads 95,670, clean). Fixed audit 52 done = 51 PASS +
  1 known-limit FAIL (436506, 60M category, 145020/436506 precedent,
  manually verified treatment).
- Runner r22 relaunch: maxpar 2, STOP_AT_WIN, budget 100000s; per-key
  immediate publish (ck31+) per the 436504 loss lesson (completed
  keys are published as soon as their raws land, not batched).
- Remaining 10 keys: 436504 436472 422210 436469 436470 436471 332673
  10151 233212 124946.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
