#!/usr/bin/env python3
"""make_e14.py — generate e14_primitive_criterion.js

Reads the sha256-pinned e11_corelock.js and e13_block.js (published kits of
e11-corelock-realization-20261210 and e13-constructive-points-20261210),
verifies both pins, and splices:

  e14_primitive_criterion.js = e11_corelock.js
                              + e13_block.js lines 1..381 (verbatim)
                              + e14_block.js (verbatim)

The line-381 boundary is asserted by content: line 381 must be the closing
brace of e13PointCls and line 383 must start the S7a section comment. The
spliced prefix re-runs e11's S0-S6 verbatim and provides the E13 machinery
(e13CF, e13ConstructAt, e13EnumClasses, e13CensusCat, e13PointCls, e12.log
pin + row parsing) without e13's S7a-S10 (superseded here by S14).

The generated script adds the E14 block:
  S14pre: e14Exact (exact primitive-hit judgment via period algebra, with the
          evW event-matrix alignment fix) + e14ModWalk (independent direct
          q mod l recomputation, no transfer matrices)
  S14a : all in-scope (4*Delta' < 2^53) classes re-judged; machine columns
         (hit exists, primitivity ignored = e12/e13 semantics) cross-checked
         column-by-column against the pinned e12.log rows (57/57 ALL MATCH)
  S14b : never-primitive hypothesis test (expected EMPTY; machinery kept as a
         safety net: period algebra + direct walk + BigInt construction)
  S14c : far firstPrimHit (beyond the walk) constructive verification +
         independent mod-walk minimality/primitivity verification
  S14d : errata vs published e13: pinned e13CF under S8 conditions vs the
         fixed machine on the 6 target branches; SKIP resolution
  S14e : census confirmation + summary

Usage: python3 make_e14.py   (writes e14_primitive_criterion.js next to this file)
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"
E13_BLOCK_PIN = "118281a65afed647b6333e639979b5b67a6ec707a8d8575ac36b846a5d0b16e7"
SPLICE_LINES = 381  # e13_block.js: line 381 = '}' closing e13PointCls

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
if lines[SPLICE_LINES - 1].decode() != "}":
    sys.exit(f"e13_block.js line {SPLICE_LINES} is not the e13PointCls closing brace: {lines[SPLICE_LINES - 1]!r}")
if not lines[SPLICE_LINES + 1].decode().startswith("// ---------------- S7a"):
    sys.exit(f"e13_block.js line {SPLICE_LINES + 2} does not start the S7a comment: {lines[SPLICE_LINES + 1]!r}")
prefix = b"\n".join(lines[:SPLICE_LINES]) + b"\n"
with open(os.path.join(HERE, "e14_block.js"), "rb") as f:
    block = f.read()
out = e11 + prefix + block
dst = os.path.join(HERE, "e14_primitive_criterion.js")
with open(dst, "wb") as f:
    f.write(out)
print(f"e11_corelock.js pin OK ({E11_PIN[:16]}...)")
print(f"e13_block.js pin OK ({E13_BLOCK_PIN[:16]}...), spliced lines 1..{SPLICE_LINES} (boundary asserted)")
print(f"e14_block.js: {len(block)} bytes appended")
print(f"written e14_primitive_criterion.js: {len(out)} bytes")
