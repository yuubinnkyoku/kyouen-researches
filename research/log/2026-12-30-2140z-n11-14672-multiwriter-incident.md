# 2026-12-30 2140z n11-14672 multi-writer incident + protocol amendments (2112z long-term lane)

Incident on the n11-14672 battery, 21:14-21:31Z, disclosed at
ck13. Facts:

1. The 2112z takeover3 relaunch of parallel_slice_14672.sh
   produced THREE runners, not one. Each of the three launch
   attempts looked failed from inside the launching command
   (the runner log file was absent at check time; pgrep is
   unavailable in the sandbox), but all three had in fact
   started (pids 933 / 1069 / 1306, start times 21:14:44Z /
   21:14:58Z / 21:16:04Z, confirmed later by /proc cmdline
   scan). All three wrote to the same runner log (mutual
   truncation made the file show only the last launcher's
   SLICE_START line).
2. The 2025z lane's runner r4 was still alive in its
   container when the 2112z takeover began. Evidence:
   done-472347's first KEY_DONE 21:18:02Z and 460942's
   legal/gate/third writes fit r4's launch times
   (472347 launched ~21:11:34Z) and no 2112z process could
   have completed 472347 by 21:18:02Z (gate passes take
   169-227s each here). The previous "env reset kills the
   runner" assumption is not reliable: containers can
   outlive their session.
3. Effect: up to four concurrent writers on the same per-key
   raw files. Duplicate blocks are node-exact (deterministic
   engines) but break the fixed audit (pp-rows != 4) and
   duplicate KEY_DONE lines accumulate. One spurious
   legal-mismatch entry (446129, derived empty) was a
   read-during-write race; the legal probe is valid.
4. Resolution: all 2112z runners/workers killed
   21:30:44-21:31:30Z (verified by /proc scan); foreign
   writes ceased by ~21:31Z; dedup with node-exactness
   verification applied to gate-472347.txt (pp1 x3, pp2 x3,
   pp3 x3, pp4 x2, all 5,615,693; original preserved as
   gate-472347.txt.multiwriter-full) and both duplicated done
   markers; audit re-run 37/37 PASS.

Protocol amendments for every lane touching a battery kit:

- P1. Verify runner launch by /proc cmdline scan (e.g. scan
  /proc/*/cmdline for the script name), never by log-file
  existence or shell echo. A launch command that "failed" may
  have succeeded.
- P2. Before any takeover, watch output/raw write activity
  for >= 5 minutes (mtime snapshots). A quiet raw dir is the
  only acceptable evidence that the previous runner is dead.
- P3. At most ONE runner per battery across ALL containers.
  If a foreign runner is observed live, do not launch; record
  and yield.
- P4. If multi-writer pollution happened, dedup before
  publish: keep the first full block per (cap,tag) only after
  verifying every duplicate replay row is identical except
  wall_s; dedup done markers to the earliest KEY_DONE line;
  preserve the polluted original alongside (suffix
  .multiwriter-full) as both evidence and determinism
  witness.

The 11 duplicate 472347 gate passes (walls 169/208/227,
217/220/225, 212/212/226, 227/228) all reproducing 5,615,693
nodes byte-exact across concurrent writers is itself a strong
same-container cross-process determinism witness.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
