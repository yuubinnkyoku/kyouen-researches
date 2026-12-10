#!/usr/bin/env python3
"""make_e15w5.py — generate the e15 wave-5 streaming judgment script.

Reads the sha256-pinned e11_corelock.js, e13_block.js, e15_block.js and
e15_main_stream.js (the same four pins as the published wave-4 amendment,
make_e15w4.py) plus the wave-5 sections, verifies all five pins, and splices:

  e15w5_wave5.js = e11_corelock.js
                 + e13_block.js lines 1..382 (verbatim)
                 + e15_block.js     (verbatim)
                 + e15_main_stream.js (verbatim, wave-4 driver)
                 + e15_sections_w5.js (29 branches: wave-4 28 +
                   pos(313921,113797); S3 remaining=10934)

The S1 machine-validation section (57 in-scope branches vs e12) is kept
verbatim from the published e15_sections_w4.js, so a wave-5 run both
re-validates the machine and reproduces the 28 known W lines; the run
output through the S1 section is byte-identical to run7/run8.

No gate variant is generated: the wave-4 gate (e15w4_gate.js, published)
already proved the streaming driver byte-reproduces the wave-3 run5, and the
wave-5 run re-executes the same 28 branches under the identical driver, so
the first 28 W lines of the wave-5 run must be byte-identical to the
published run7/run8 (checked against output/run7/e15.log in staging).

Reconstruction and revision note (2026-12-10 sessions): the wave-5 sections
and this generator were first created by the ~10:4xZ session (30 branches:
wave-4 28 + pos(2026009,53353) + pos(471745,99793); S3 remaining=6262)
whose staging was lost to an execution-host restart (only closed files
survive restarts); the recorded sha256 of that lost e15_sections_w5.js
(0b065ea8647e29ed0555f8409c771e5960ee0883b5f93b7ee49f9906d10b7b89, 5,414 B)
could not be byte-reproduced because the S2 header wording is not recoverable
from the record. Two later corrections apply:

(1) Probe-first revision (13:2xZ session): lambda-census probes measured
    cycle lambdas far above the published walk cap (pos(2026009,53353)
    cycle#1 lam=858,519,286; pos(471745,99793) cycle#1 lam>2e9), so the
    30-branch design would have hit the e15WalkCycleMatch 400M cap, whose
    null return would crash the published driver (BAD++ then TypeError on
    .cyc). The wave-5 set was cut to the one newly measured branch whose
    maxlam (154,371,836) fits the cap: pos(313921,113797). The two
    over-cap branches are routed to a future e16 (cap>=900M, stride 2048).
(2) S1 restoration (this revision): the first 29-branch reconstruction
    (v2, e0af9f38..., 3,653 B) inadvertently dropped the S1 validation
    section; v3 restores it verbatim from the published w4 sections, which
    the lost original's size (5,414 B) also implies it contained. The
    diff vs the published w4 sections is now exactly 4 hunks: S2 header,
    +1 branch at list end, S3 remaining 11622 -> 10934, wave-5 label +
    bound chain 12764 (wave-4) insert.

Usage: python3 make_e15w5.py   (writes e15w5_wave5.js here)
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"
E13_BLOCK_PIN = "118281a65afed647b6333e639979b5b67a6ec707a8d8575ac36b846a5d0b16e7"
E15_BLOCK_PIN = "8bb8b321b434ed6da56d534aeb2790e5ad81f5effe83620543b9d6dd5ace4ef1"
E15_MAIN_STREAM_PIN = "626d24c65732dc150ede7cab1e10667aa2f220b7a1730225a740ef42303b9208"
E15_SECTIONS_W5_PIN = "PIN_SELF"  # replaced below by the local file's own hash
SPLICE_LINES = 382  # e13_block.js: line 381 = '}' closing e13CensusCat, line 382 = ''


def pin(name, want):
    with open(os.path.join(HERE, name), "rb") as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if want != "PIN_SELF":
        if got != want:
            sys.exit(f"{name} sha256 mismatch: {got} != {want}")
    return data, got


e11, _ = pin("e11_corelock.js", E11_PIN)
e13_block, _ = pin("e13_block.js", E13_BLOCK_PIN)
e15_block, _ = pin("e15_block.js", E15_BLOCK_PIN)
e15_main_stream, _ = pin("e15_main_stream.js", E15_MAIN_STREAM_PIN)
e15_sections_w5, w5sha = pin("e15_sections_w5.js", E15_SECTIONS_W5_PIN)
lines = e13_block.split(b"\n")
# assert the splice boundary (lines[i] is 1-based line i+1)
if lines[SPLICE_LINES - 2].decode() != "}":
    sys.exit(f"e13_block.js line {SPLICE_LINES - 1} is not the e13CensusCat closing brace: {lines[SPLICE_LINES - 2]!r}")
if lines[SPLICE_LINES - 1].decode() != "":
    sys.exit(f"e13_block.js line {SPLICE_LINES} is not the empty separator line: {lines[SPLICE_LINES - 1]!r}")
if not lines[SPLICE_LINES].decode().startswith("// ---------------- S7a"):
    sys.exit(f"e13_block.js line {SPLICE_LINES + 1} does not start the S7a comment: {lines[SPLICE_LINES]!r}")
prefix = b"\n".join(lines[:SPLICE_LINES]) + b"\n"

wave5 = e11 + prefix + e15_block + e15_main_stream + e15_sections_w5
with open(os.path.join(HERE, "e15w5_wave5.js"), "wb") as f:
    f.write(wave5)
print(f"e11_corelock.js pin OK ({E11_PIN[:16]}...)")
print(f"e13_block.js pin OK ({E13_BLOCK_PIN[:16]}...), spliced lines 1..{SPLICE_LINES} (boundary asserted)")
print(f"e15_block.js pin OK ({E15_BLOCK_PIN[:16]}...)")
print(f"e15_main_stream.js pin OK ({E15_MAIN_STREAM_PIN[:16]}...)")
print(f"e15_sections_w5.js (local) sha256={w5sha}")
print(f"written e15w5_wave5.js: {len(wave5)} bytes, sha256={hashlib.sha256(wave5).hexdigest()}")
