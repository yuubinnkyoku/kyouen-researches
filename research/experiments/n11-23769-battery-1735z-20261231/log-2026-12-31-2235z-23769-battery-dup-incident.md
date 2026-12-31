# 2026-12-31 2235z n11-23769 battery duplicate-runner incident + r7 relaunch (2115z long-term lane)

- Incident: the r6 launch after the ~22:05Z env reset was
  issued three times. Two attempts appeared to fail (the
  verification cat ran from the wrong cwd because the launch
  cd && chain was backgrounded as a whole), but the runner had
  actually started both times; the third (explicit-path)
  launch added one more. Result: THREE parallel_slice r6
  runners (pids 9732 / 9882 / 9985), each maxpar 2, all
  working the same first wave 760081 + 708637 - a self-
  inflicted duplicate-runner incident, same class as the
  1823z one (28405 lane).
- Detection: duplicated GATE lines in the per-key slice logs
  and 3 node-identical pp rows per pass in gate-760081.txt /
  gate-708637.txt; /proc scan confirmed 3 runners x 2 workers
  x node children (6 node processes on 2 cores, wall
  inflation 589-616s for a 195s-class pass).
- Determinism observation (unintended 3-way parallel check):
  every duplicated row is node-exact identical across the 3
  concurrent workers - 760081 pp1 14,855,113 x3; 708637
  pp1-pp3 4,748,932 x3 each. No divergence.
- Remediation (1825z precedent): all 3 runner trees killed
  (runners, measure_one shells, orphaned node children;
  post-kill /proc scan clean). Polluted per-key raws for the
  two in-flight keys archived to dup-incident-2230z/ (this
  commit), then deleted - both keys were unpublished
  partials, discarded per protocol. audit on the 27 published
  keys unchanged: PASS=27 FAIL=0.
- runner r7 launched 22:23:18Z (setsid detached, pid 10891,
  single /proc-verified runner, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip): first wave 760081 + 708637
  fresh-cold.
- lesson (operator-side, complements the 1823z one): a
  backgrounded "cd X && cmd > log" chain runs cd in the
  subshell - the foreground verification cat then reads the
  wrong cwd and reports failure while the launch succeeded.
  Always launch with explicit absolute paths and verify via
  /proc count, never via a relative-path cat.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
