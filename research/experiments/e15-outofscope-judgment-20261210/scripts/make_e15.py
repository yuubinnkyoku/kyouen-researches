#!/usr/bin/env python3
"""make_e15.py — generate e15_outofscope_judgment.js

Reads the sha256-pinned e11_corelock.js and e13_block.js (published kits of
e11-corelock-realization-20261210 and e13-constructive-points-20261210, pinned
here as in e14-primitive-criterion-20261210), verifies both pins, and splices:

  e15_outofscope_judgment.js = e11_corelock.js
                              + e13_block.js lines 1..382 (verbatim)
                              + e15_block.js   (verbatim)
                              + e15_main.js    (verbatim)
                              + e15_sections.js (verbatim)

The line-382 boundary is asserted by content: line 381 must be the closing
brace of e13CensusCat, line 382 the empty separator line, and line 383 must
start the S7a section comment. (e14 splices at 381; e15 additionally keeps
the empty separator line, so e15_block.js starts exactly where S7a would.)
The spliced prefix re-runs e11's S0-S6 verbatim and provides the E13
machinery (e13CF, e13ConstructAt, e13EnumClasses, e13CensusCat, e13Prims,
e12.log pin + row parsing) without e13's S7a-S10.

The generated script adds the E15 machine (BigInt shared-cycle-algebra CF
judgment machine for out-of-scope branches):
  e15_block.js : e15FloorDiv, e15MatVec/MatMul/MatInv (per-prime mod-l 2x2
                 transfer algebra), e15WalkToReduced (phase A+B1: switch walk
                 to the reduced state, mu <= 2 observed), e15WalkCycleMatch
                 (one BigInt cycle walk per distinct reduced entry state,
                 matching all classes that share the cycle, recording
                 events/CP/T/stride snapshots snapP/snapQ at 1024-step
                 alignment, memory O(lambda/1024)), e15CPat (stride-prefix
                 reconstruction by <=1023-step BigInt re-walk from the
                 snapshot state), e15JudgeAlgebra (algebraic judgment
                 v = CP_j * T^(k+wrap) * CP_pi^-1 * v_r), e15JudgeDirect
                 (lambda <= 256 direct walk), e15ConstructAt (pure-BigInt
                 constructive point)
  e15_main.js  : e15JudgeBranch driver (per-branch: prims union, per-class
                 A+B1, cycle-group pending matching, judgment with
                 direct-vs-algebra differential verification for lambda <= 256
                 and first-class direct cross-walk for lambda <= 500k,
                 constructive-point 4-check for wave-1)
  e15_sections.js: S1 (57 in-scope branches reproduced column-by-column vs
                 pinned e12.log), S2 (wave-2: 24 out-of-scope branches with
                 session-measured representative lambda <= 15.6M judged
                 exactly, with explicit neither-point constructions),
                 S3 (neither-orbit bound arithmetic)

Usage: python3 make_e15.py   (writes e15_outofscope_judgment.js next to this file)
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"
E13_BLOCK_PIN = "118281a65afed647b6333e639979b5b67a6ec707a8d8575ac36b846a5d0b16e7"
SPLICE_LINES = 382  # e13_block.js: line 381 = '}' closing e13CensusCat, line 382 = ''

with open(os.path.join(HERE, "e11_corelock.js"), "rb") as f:
    e11 = f.read()
got = hashlib.sha256(e11).hexdigest()
if got != E11_PIN:
    sys.exit(f"e11_corelock.js sha256 mismatch: {got} != {E11_PIN}")
with open(os.path.join(HERE, "e13_block.js"), "rb") as f:
    e13_block = f.read()
got = hashlib.sha256(e13_block).hexdigest()
if got != E13_BLOCK_PIN:
    sys.exit(f"e13_block.js sha256 mismatch: {got} != {E13_BLOCK_PIN}")
lines = e13_block.split(b"\n")
# assert the splice boundary (lines[i] is 1-based line i+1)
if lines[SPLICE_LINES - 2].decode() != "}":
    sys.exit(f"e13_block.js line {SPLICE_LINES - 1} is not the e13CensusCat closing brace: {lines[SPLICE_LINES - 2]!r}")
if lines[SPLICE_LINES - 1].decode() != "":
    sys.exit(f"e13_block.js line {SPLICE_LINES} is not the empty separator line: {lines[SPLICE_LINES - 1]!r}")
if not lines[SPLICE_LINES].decode().startswith("// ---------------- S7a"):
    sys.exit(f"e13_block.js line {SPLICE_LINES + 1} does not start the S7a comment: {lines[SPLICE_LINES]!r}")
prefix = b"\n".join(lines[:SPLICE_LINES]) + b"\n"
parts = []
for name in ("e15_block.js", "e15_main.js", "e15_sections.js"):
    with open(os.path.join(HERE, name), "rb") as f:
        parts.append(f.read())
out = e11 + prefix + b"".join(parts)
dst = os.path.join(HERE, "e15_outofscope_judgment.js")
with open(dst, "wb") as f:
    f.write(out)
print(f"e11_corelock.js pin OK ({E11_PIN[:16]}...)")
print(f"e13_block.js pin OK ({E13_BLOCK_PIN[:16]}...), spliced lines 1..{SPLICE_LINES} (boundary asserted)")
for name, part in zip(("e15_block.js", "e15_main.js", "e15_sections.js"), parts):
    print(f"{name}: {len(part)} bytes appended")
print(f"written e15_outofscope_judgment.js: {len(out)} bytes")
