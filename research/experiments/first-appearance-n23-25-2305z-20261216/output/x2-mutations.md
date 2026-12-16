# X2: external mutation sensitivity record (2305z kit)

Baseline: clean n=13 output, sha256
7803bf584a5b6b817159f7184634b631d6f783ccd37d14fdab5b3d9f82630a93.
Each mutation is an env-var switch (MUT=...) inside census.js, run on a
scratch copy; published kit files untouched.

| mutation | effect | result |
|----------|--------|--------|
| base1    | base = cd*si - 2*(cu*xi+cv*yi) + 1 (circle invariant broken) | KILLED: output differs (keys split/merge wrongly; m5 counts change) |
| swap     | cu <-> cv after reduction (wrong center) | KILLED: crash, internal assert "exact full-key visit count is not C(m,3)" fires |
| sign     | sign flip dropped for D<0 triples (wrong center sign) | KILLED: crash, same internal C(m,3) assert |
| cdplus   | cd = Da/g + 1 (wrong denominator) | KILLED: crash, same internal C(m,3) assert |
| thresh11 | candidate threshold 10 -> 11 (would lose m=5 circles whose visit count is exactly C(5,3)=10) | KILLED: output differs (m5_total drops) |
| thresh4  | candidate threshold 10 -> 4 (m=4 circles enter pass 2) | KILLED: output differs (candidates/matched/circles_pass2 stats change; m>=5 rows unchanged, as expected) |

6/6 killed. The crash-kills (swap/sign/cdplus) are detected by the kit's
own internal consistency assert: with exact full keys, every circle's
visit count must be a binomial C(m,3); corrupted keys break that identity
immediately. thresh4 is a sensitivity probe, not a bug: it shows the
candidate threshold is load-bearing for pass-2 statistics while the
m>=5 rows are invariant to including m=4 candidates (they are filtered
by m>=5 downstream) — i.e. the m>=5 result does not depend on candidates
being exactly the m>=5 circles.

Note: an earlier draft mutation "thresh4 as m>=4 filter" was a no-op
(m=4 circles are never candidates at threshold 10) and was replaced by
the pair above; own-bug disclosed.
