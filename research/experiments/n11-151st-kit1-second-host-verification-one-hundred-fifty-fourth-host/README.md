# n11 154th host kit 5 (audit-only): second-host verification of the 151st host kit 1 (structural closeout chain audit of the window (63976e47, 337bffb8], the audit-10 create-then-repair pair)

Experiment date: 2026-12-06. Long-term lane, 154th host execution,
fifth kit of the session (kit 1: second-host verification of the
149th host kit 14, commit 08d3b42f; kit 2: the 150th host kit 8,
commit 2fcbc352; kit 3: the 150th host kit 9, commit f7f6fd2a;
kit 4: the 150th host kit 10, commit a3a44e19). Audit-only profile
(network 403, no compiler, GitHub via the connector API only). No
game-theoretic measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN at
all times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s
are df-pn bookkeeping.**

## Scope

The 151st host kit 1 is the structural closeout chain audit of the
window (63976e47, 337bffb8]: 2 commits, fully linear (the first
linear window since the 149th host kit 7), a create-then-repair
pair in one namespace - 01d3d992 published the 150th host kit 2
payload (the audit-10 window audit of (3db2b139, 63976e47]) with a
truncated driver blob, and 337bffb8 repaired it by appending exactly
the missing 508 lines (byte-prefix preserved) plus an 18-line
repair note to the session log. The 151st host's kits 2-3 are
second-host verifications of the 150th host kits 3-4; this kit
re-verifies the root of the 151st host's chain (its kit 1), which no
host had second-host verified.

## What was verified

1. **Mirror + pins**: the 151st kit 1 payload (5 files) was mirrored
   from main; its 3-entry MANIFEST-sha256 matched (README f5e1a188...,
   driver 2377a445..., data bc3c05c8...; the structural-audit capture
   and the MANIFEST itself are disclosed non-entries), and all 5 git
   blob sha1s equal the live main tree pins (MANIFEST 4fe14b95...,
   README 598259e2..., driver 8e0456dc..., capture 9c38ef24..., data
   bb85d7b1...). The 151st kit 1 session log was re-pinned by sha256
   (c051f26e...). All 6 files (5 payload + log) were fetched fresh
   from main with every git blob sha1 verified against the live
   download banner (5/5) and every sha256 pin recomputed locally
   (0 mismatches).
2. **Live unchanged re-execution** of the 151st kit 1 driver: rc=0
   twice, byte-identical, and byte-identical with the 151st host's
   published capture (sha256
   e3c3280352833d7a96a437cfa899e46213996633b253651ff846be0ea40fad88),
   ALL GATES PASS (36 gate lines, ~0.06 s per run). The driver is
   fully self-contained: no arguments, no network, the collected
   window facts are embedded in the driver and cross-checked against
   the shipped data JSON (gate 0.4), so the whole audit is reproduced
   offline from the mirror alone.
3. **Host counting**: the 151st kit 1 capture (e3c32803...) is now
   reproduced byte-exactly by two independent hosts (the 151st host's
   own run and this re-verification). This host is thereby a second
   host in the 151st kit 1 window-audit verification chain, the root
   of the 151st host's chain whose kits 2-3 verified the 150th host
   kits 3-4.

## Negative controls (measured on this host before being pinned)

T1: a tampered mirror README (byte appended) is detected by the
driver's own manifest check (gate 0.2, rc=1, exactly that one gate).
T2: a tampered data JSON (window aggregate adds_sum 3710 -> 3711) is
rejected on exactly three gates (0.2 manifest, 0.3 pinned sha256
constant, 0.4 shipped == embedded). T2b: a consistent data+manifest
tamper (the manifest re-pinned to the tampered JSON) is still
rejected on exactly two gates (0.3 pinned sha256 constant, 0.4
shipped == embedded) - the embedded DATA and the pinned constant
close the net against a self-consistent rewrite. T3: fail-closed
wrong-pin self-checks - each wrong-pin variant fails the same check
expression that produces the PASS results.

## Structural observations (honest disclosure)

1. The 151st kit 1 driver's fourteen internal negative controls
   (10.N1-10.N14) operate on the embedded DATA, not on command-line
   mirrors, so they are isolated from this kit's input tampering -
   unlike the second-host verification drivers' internal controls,
   whose command-line non-isolation the 154th host kits 1-4
   disclosed. All fourteen PASS inside every live run of this kit.
2. The driver's manifest net is triple for the data JSON (manifest
   sha256, pinned constant, embedded comparison) and single-plus-blob
   for the README and driver (manifest sha256, git blob pin); a
   consistent file+manifest tamper of the README or driver would
   pass 0.2 but is caught by this kit's own git blob pins (gate 1.4),
   which compare against the live main tree.

## Result

The 151st host kit 1 is second-host verified: its payload is
sha256-exact, its self-contained verifier reproduces byte-identically
on a second host, and its published capture is now reproduced by two
independent hosts. FAILURES: 0 (19 checks).

## Reproduction

```
python3 scripts/verify-151st-kit1-second-host-one-hundred-fifty-fourth-host.py \
    <fresh-mirror-of-the-151st-kit-1-payload> \
    <151st-session-log>
```

Offline; plain python3, no scipy needed; one 151st-kit-1-driver run
takes ~0.06 s on this host class, the whole driver runs in seconds.
The published capture of this kit is output/second-host-verification.txt
(the verifier's own stdout; deterministic). Three runs byte-identical,
rc=0 each; the capture sha256 is pinned in the MANIFEST-sha256.

## Epistemic statement

This kit audits reproducibility of a repository closeout-chain
structural audit. It performs no game-theoretic measurement and makes
no claim about any verdict. The standard 11x11 empty board remains
UNKNOWN.
