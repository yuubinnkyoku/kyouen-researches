#!/usr/bin/env python3
"""make_e15.py — generate e15_bigint_cf.js

Reads the sha256-pinned e13_constructive_points.pin.js (verbatim copy of
research/experiments/e13-constructive-points-20261210/scripts/
e13_constructive_points.js, the published E13 kit script), verifies the pin,
and splices:

  e15_bigint_cf.js = e13 lines 1..682   (e11 core: S0-S6, input pins,
                                         branchModels, branchBoundD3)
                   + e13 lines 684..1064 (E13 pre + CF machinery: e12.log pin
                                         + row parsing, e13CF, e13ConstructAt,
                                         e13EnumClasses, e13CensusCat,
                                         e13PointCls)
                   + e15_block.js        (verbatim)

Line boundaries are asserted by content: line 682 must be the E11 summary
log line, line 683 a blank line, line 684 the E13 banner comment start,
line 1064 a blank line, and line 1065 the S7a section comment (dropped:
S7a-S10 are superseded here by S15). The spliced prefix re-runs e11's S0-S6
verbatim and provides the E13 machinery without e13's S7a-S10.

The generated script adds the E15 block (BigInt CF extension):
  e15CF        : e13CF ported to BigInt state walks (phases B1/B2/window/
                 pass-2), extending exactness from 4*Delta' < 2^53 to
                 arbitrary Delta' (out-of-scope 38 branches, 52-95 bit)
  e15ConstructAt: single-loop BigInt convergent walk (no double boundary)
  S15-0 probe  : out-of-scope 38 branches boundD3 table + first-live lambda
  S15-lams     : first-live lambda sizing at cap 60M (all 38 branches)
  S15a         : synthetic calibration vs brute force (same scope as e13
                 S7a; implementation-independent ground truth)
  S15b         : in-scope differential calibration e13CF (double) vs e15CF
                 (BigInt), all 57 branches / 36,920 classes, field-level
  S15c/S15d    : out-of-scope judged-set (E15_TIER1) live-and-hardFpp class
                 judgment + global bound aggregation (mode oosb; bound-
                 targeted: neither-orbit bound 20,432 sharpening)
  S15-constr   : constructive points for judged-set neither classes (future)

Usage: python3 make_e15.py   (writes e15_bigint_cf.js next to this file)
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E13_PIN = "470589f0a05874f4fac641e8e8ebc0e0b113f7f2f203392133a3d4e1d2a9da50"
# boundaries in e13_constructive_points.pin.js (1-based)
B_E11_END = 682    # console.log(`E11_TOTAL_BAD=${BAD}`);
B_BLANK1 = 683     # blank line between E11 and E13 blocks
B_E13_START = 684  # '// ====...' E13 banner comment
B_CORE_END = 1064  # blank line after e13PointCls closing brace (line 1063)
B_S7A = 1065       # '// ---------------- S7a: ...' (dropped from the splice)

with open(os.path.join(HERE, "e13_constructive_points.pin.js"), "rb") as f:
    e13 = f.read()
got = hashlib.sha256(e13).hexdigest()
if got != E13_PIN:
    sys.exit(f"e13_constructive_points.pin.js sha256 mismatch: {got} != {E13_PIN}")
lines = e13.split(b"\n")
# assert the splice boundaries (lines[i] is 1-based line i+1)
if lines[B_E11_END - 1].decode() != "console.log(`E11_TOTAL_BAD=${BAD}`);":
    sys.exit(f"line {B_E11_END} is not the E11 summary log: {lines[B_E11_END - 1]!r}")
if lines[B_BLANK1 - 1].decode() != "":
    sys.exit(f"line {B_BLANK1} is not blank: {lines[B_BLANK1 - 1]!r}")
if not lines[B_E13_START - 1].decode().startswith("// ===="):
    sys.exit(f"line {B_E13_START} is not the E13 banner comment: {lines[B_E13_START - 1]!r}")
if lines[B_CORE_END - 1].decode() != "":
    sys.exit(f"line {B_CORE_END} is not blank: {lines[B_CORE_END - 1]!r}")
if not lines[B_S7A - 1].decode().startswith("// ---------------- S7a"):
    sys.exit(f"line {B_S7A} does not start the S7a comment: {lines[B_S7A - 1]!r}")
if lines[B_CORE_END - 2].decode() != "}":
    sys.exit(f"line {B_CORE_END - 1} is not the e13PointCls closing brace: {lines[B_CORE_END - 2]!r}")
prefix = b"\n".join(lines[:B_E11_END]) + b"\n" + b"\n".join(lines[B_E13_START - 1:B_CORE_END]) + b"\n"
with open(os.path.join(HERE, "e15_block.js"), "rb") as f:
    block = f.read()
out = prefix + block
dst = os.path.join(HERE, "e15_bigint_cf.js")
with open(dst, "wb") as f:
    f.write(out)
print(f"e13_constructive_points.pin.js pin OK ({E13_PIN[:16]}...)")
print(f"spliced e13 lines 1..{B_E11_END} + {B_E13_START}..{B_CORE_END} (boundaries asserted; S7a-S10 dropped)")
print(f"e15_block.js: {len(block)} bytes appended")
print(f"written e15_bigint_cf.js: {len(out)} bytes, sha256={hashlib.sha256(out).hexdigest()}")
