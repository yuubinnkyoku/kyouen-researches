# incident-dup-runners-1823z (n11-28405 battery, 2026-12-31)

Archived doubled raws from the duplicate-runner incident
(18:06:22Z-18:23:40Z): two parallel_slice_28405.sh runners ran
concurrently (r0 pid 4659 from the pre-compaction session launch,
r1 pid 4784 from the 18:06:22Z relaunch), so the first-wave keys
561681 / 854577 (and partial 866206) each had TWO measure_one
workers racing on the same per-key raw files. Every duplicated
row pair is node-exact identical (wall_s differs; it is a
non-deterministic field). These raws are NOT the battery's
evidence set: they were invalidated and archived at 18:23:40Z,
and runner r2 (18:23:48Z) re-measures the three keys fresh-cold.
See research/log/2026-12-31-1824z-n11-28405-dup-runner-incident.md.

Files: gate-/third-/done-/legal-/slice- for 561681, 854577, 866206
as left by the racing workers (slice logs interleaved, r0's early
lines lost to r1's truncating redirect); runner-r1-1810z.log is
r1's runner log (r0's was destroyed by the same-path truncating
redirect; r0's SLICE_START/launch lines are unrecoverable).
