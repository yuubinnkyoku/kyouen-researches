#!/usr/bin/env python3
"""make_e15w4.py — generate the e15 wave-4 streaming judgment scripts.

Reads the sha256-pinned e11_corelock.js and e13_block.js (same pins as the
published e15-outofscope-judgment-20261210 kit) and the published wave-3
e15_block.js / e15_sections.js, verifies all four pins, and splices:

  e15w4_gate.js  = e11_corelock.js
                 + e13_block.js lines 1..382 (verbatim)
                 + e15_block.js     (verbatim, wave-3 pin 8bb8b321)
                 + e15_main_stream.js (NEW: per-cycle judge-and-release driver)
                 + e15_sections.js  (verbatim, wave-3 pin 62f8a7f1, 26 branches)
  e15w4_wave4.js = same, but e15_sections_w4.js (28 branches: wave-3 26 +
                 pos(823021,1537) + pos(45901,40933); S3 remaining=11622)

The gate variant must reproduce the published wave-3 run5 output byte-identically
(sha256 768d8369...): the streaming driver changes only the judgment schedule
(per-cycle, released immediately), which leaves every aggregate unchanged.
The wave-4 variant then adds the two large-lambda branches that OOMed the
walk-then-judge design (V8 heap ~528MB after 13 cycles / 1,163M steps on
pos(823021,1537)).

Usage: python3 make_e15w4.py   (writes e15w4_gate.js + e15w4_wave4.js here)
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"
E13_BLOCK_PIN = "118281a65afed647b6333e639979b5b67a6ec707a8d8575ac36b846a5d0b16e7"
E15_BLOCK_PIN = "8bb8b321b434ed6da56d534aeb2790e5ad81f5effe83620543b9d6dd5ace4ef1"
E15_SECTIONS_PIN = "62f8a7f154b9af2a6fd4b0f2f681d7d518fd18aad44ac97729811010304e6d86"
SPLICE_LINES = 382  # e13_block.js: line 381 = '}' closing e13CensusCat, line 382 = ''


def pin(name, want):
    with open(os.path.join(HERE, name), "rb") as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        sys.exit(f"{name} sha256 mismatch: {got} != {want}")
    return data


e11 = pin("e11_corelock.js", E11_PIN)
e13_block = pin("e13_block.js", E13_BLOCK_PIN)
e15_block = pin("e15_block.js", E15_BLOCK_PIN)
e15_sections = pin("e15_sections.js", E15_SECTIONS_PIN)
lines = e13_block.split(b"\n")
# assert the splice boundary (lines[i] is 1-based line i+1)
if lines[SPLICE_LINES - 2].decode() != "}":
    sys.exit(f"e13_block.js line {SPLICE_LINES - 1} is not the e13CensusCat closing brace: {lines[SPLICE_LINES - 2]!r}")
if lines[SPLICE_LINES - 1].decode() != "":
    sys.exit(f"e13_block.js line {SPLICE_LINES} is not the empty separator line: {lines[SPLICE_LINES - 1]!r}")
if not lines[SPLICE_LINES].decode().startswith("// ---------------- S7a"):
    sys.exit(f"e13_block.js line {SPLICE_LINES + 1} does not start the S7a comment: {lines[SPLICE_LINES]!r}")
prefix = b"\n".join(lines[:SPLICE_LINES]) + b"\n"

with open(os.path.join(HERE, "e15_main_stream.js"), "rb") as f:
    e15_main_stream = f.read()
with open(os.path.join(HERE, "e15_sections_w4.js"), "rb") as f:
    e15_sections_w4 = f.read()

gate = e11 + prefix + e15_block + e15_main_stream + e15_sections
with open(os.path.join(HERE, "e15w4_gate.js"), "wb") as f:
    f.write(gate)
wave4 = e11 + prefix + e15_block + e15_main_stream + e15_sections_w4
with open(os.path.join(HERE, "e15w4_wave4.js"), "wb") as f:
    f.write(wave4)
print(f"e11_corelock.js pin OK ({E11_PIN[:16]}...)")
print(f"e13_block.js pin OK ({E13_BLOCK_PIN[:16]}...), spliced lines 1..{SPLICE_LINES} (boundary asserted)")
print(f"e15_block.js pin OK ({E15_BLOCK_PIN[:16]}...)")
print(f"e15_sections.js pin OK ({E15_SECTIONS_PIN[:16]}...)")
print(f"written e15w4_gate.js: {len(gate)} bytes")
print(f"written e15w4_wave4.js: {len(wave4)} bytes")
