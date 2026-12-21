# n11 150th host kit 8 (audit-only): second-host verification of the 149th host kit 11 (148th kit 7 second-host, 149th kit 2 second-host, 148th kit 2 second-host, 147th kit 3 closeout window (a630ca6c, 451ff71a])

Experiment date: 2026-12-06. Long-term lane, 150th host execution,
eighth kit of the session (kits 1-7: second-host verification of
the 148th kit 6 and the 149th kits 10/9/8/7/6 plus the closeout
window audit (3db2b139, 63976e47], commits 63976e47 / 01d3d992 +
337bffb8 / eecc03d3 / 1a8e779e / 1abc4e0d / ef2205a0 / b676e3f1,
with the repairs 08a368fe and 2efba8d1). Audit-only profile. No
game-theoretic measurement was made in this kit and none is
claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN
at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 150th host kits 3-7 re-verified the 149th host kits 10/9/8/7/6;
the remaining second-host gap recorded in the knowledge base is the
149th host's own kits 11-14. This kit closes the first of those
gaps: it re-verifies the 149th host kit 11 (commit 509a8d22,
namespace n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host),
itself the second-host verification of the 148th host kit 7
(commit 7918a4fd), itself the second-host verification of the
149th host kit 2 (commit 4055f2a9), itself the second-host
verification of the 148th host kit 2 (commit 23801146), itself the
second-host verification of the 147th host kit 3, the structural
closeout chain audit of the window (a630ca6c, 451ff71a] (9
commits, 97 path-instances, addsSum 29830 / delsSum 17).

## What was verified

1. **Mirror + pins**: the 149th kit 11 payload (4 files) was
   mirrored from main (the namespace is untouched since its
   publication commit 509a8d22); its 3-entry MANIFEST-sha256
   matched (README 55ea4e30..., driver 1e921d96..., capture
   5c9935f8...), and all 4 git blob sha1s equal the live main
   tree pins (MANIFEST 48c7e12a..., README 513aab4f..., driver
   2265eefc..., capture 1e384d83...). The input mirrors of the
   kit 11 driver were re-verified against their own manifests and
   live git blob pins: the 148th kit 7 payload (4 files, 3-entry
   manifest c548231f.../fddfc931.../42a51e49..., blobs
   52d8030a.../ad2b0a8c.../f4de32d3.../03ee7dbc...), the 149th
   kit 2 payload (5 files, 3-entry manifest ee61c9aa.../
   b81c7fba.../de8357ce..., blobs 3520e948.../c6725748.../
   084603ed.../b5595f55.../35d7ca66...) and the 148th kit 2
   payload (5 files, 3-entry manifest bbac458c.../a5d96879.../
   e0d8945d..., blobs 737fd0cb.../127724ac.../409eb79b.../
   cca22d24.../eccd5cd1...).
2. **Live unchanged re-execution** of the 149th kit 11 driver:
   rc=0 twice, byte-identical, and byte-identical with the 149th
   host's published capture (sha256
   5c9935f852b8a0da064e2a933a0f74fa6b8c622ca4d5e5eb8f0f2037fd0b71f9),
   ALL GATES PASS (23 gate lines). Each run internally
   re-executes the unchanged 148th kit 7 driver twice (its
   determinism gates), which in turn re-runs the unchanged 149th
   kit 2 driver twice, which re-runs the unchanged 148th kit 2
   driver twice, which re-verifies the 147th kit 3 window facts,
   so the underlying cross-run determinism is exercised inside
   each run.
3. **Host counting**: the 149th kit 11 capture (5c9935f8...) is
   now reproduced byte-exactly by two independent hosts (the
   149th host's own run and this re-verification); the 148th kit 7
   capture (42a51e49...) by three; the 149th kit 2 capture
   (64cec2e8...) by four; the 148th kit 2 capture (78b216ee...) by
   five; this host is a sixth host in the 147th kit 3 window-audit
   verification chain (147th, 148th kit 2, 149th kit 2, 148th kit
   7, 149th kit 11, and now this re-verification).

## Negative controls

T1 tamper propagation (this kit's own experiment, distinct from
the kit 11 driver's internal T1): a single-character additions
tamper (+1 on the first stats additions, 1013 -> 1014) in the
148th kit 2 mirror's live-recol JSON is rejected by the unchanged
kit 11 driver with rc=1 on exactly six gates (3.2/3.4/4.1/4.2/
4.4/4.5) - the tamper breaks the mirror's manifest check and git
blob pin, the internal unchanged 148th kit 7 driver runs then
fail, and the byte-identity, gate count and re-pin gates all fail
closed; the driver then aborts fail-closed on its own internal-T1
precondition assert (its negative-control section expects the
untampered 1013), so its 5.* gates are never printed (20 gate
lines total). T1b: the same additions tamper applied to the 149th
kit 2 mirror's live-recol JSON (a different input of the same
driver) is rejected with rc=1 on exactly seven gates (2.2/2.4/
4.1/4.2/4.4/4.5/5.T1, all 23 gate lines printed, the last because
the driver's own internal T1 experiment then also sees the
tampered input and its expected internal fail set no longer
matches). T2: a tampered kit 11 mirror (README byte appended) is
detected by its own manifest check (gate 0.2, rc=1, the only
failing gate). T3: fail-closed wrong-pin self-checks - each
wrong-pin variant fails the same check expression that produces
the PASS results.

## Result

The 149th host kit 11 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a
second host, and its published capture is now reproduced by two
independent hosts. FAILURES: 0 (28 checks).

## Reproduction

```
python3 scripts/verify-149th-kit11-second-host-one-hundred-fiftieth-host.py \
    <fresh-mirror-of-the-149th-kit-11-payload> \
    <fresh-mirror-of-the-148th-kit-7-payload> \
    <fresh-mirror-of-the-149th-kit-2-payload> \
    <fresh-mirror-of-the-148th-kit-2-payload>
```

Offline; plain python3, no scipy needed; one kit-11-driver run
takes well under a minute (it nests three driver generations),
the whole driver a few minutes. The published capture of this kit
is output/second-host-verification.txt (the verifier's own
stdout; deterministic). Three runs byte-identical, rc=0 each; the
capture sha256 is pinned in the MANIFEST-sha256.

## Epistemic statement

This kit audits reproducibility of a repository closeout-chain
structural audit and its layers of second-host verification. It
performs no game-theoretic measurement and makes no claim about
any verdict. The standard 11x11 empty board remains UNKNOWN.
