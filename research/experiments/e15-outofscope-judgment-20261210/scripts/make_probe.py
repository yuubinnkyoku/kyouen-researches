#!/usr/bin/env python3
"""make_probe.py — generate the e15 wave-5 lambda-census probe script.

Splices the four sha256-pinned published blocks exactly as make_e15w4.py
(e11_corelock + e13_block lines 1..382 + e15_block) but appends probe_main.js
(the census driver) instead of the streaming driver + sections. The probe
shares the published kit's pins, branch models, class enumeration, and
e15WalkToReduced verbatim; only the per-cycle census walk is new (see
probe_main.js header for the output-invariance argument).

Usage: python3 make_probe.py   (writes e15w5_probe.js here)
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"
E13_BLOCK_PIN = "118281a65afed647b6333e639979b5b67a6ec707a8d8575ac36b846a5d0b16e7"
E15_BLOCK_PIN = "8bb8b321b434ed6da56d534aeb2790e5ad81f5effe83620543b9d6dd5ace4ef1"
SPLICE_LINES = 382  # e13_block.js: line 381 = '}' closing e13CensusCat, line 382 = ''


def pin(name, want):
    with open(os.path.join(HERE, "scripts", name), "rb") as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        sys.exit(f"{name} sha256 mismatch: {got} != {want}")
    return data


e11 = pin("e11_corelock.js", E11_PIN)
e13_block = pin("e13_block.js", E13_BLOCK_PIN)
e15_block = pin("e15_block.js", E15_BLOCK_PIN)
lines = e13_block.split(b"\n")
if lines[SPLICE_LINES - 2].decode() != "}":
    sys.exit(f"e13_block.js line {SPLICE_LINES - 1} is not the e13CensusCat closing brace: {lines[SPLICE_LINES - 2]!r}")
if lines[SPLICE_LINES - 1].decode() != "":
    sys.exit(f"e13_block.js line {SPLICE_LINES} is not the empty separator line: {lines[SPLICE_LINES - 1]!r}")
if not lines[SPLICE_LINES].decode().startswith("// ---------------- S7a"):
    sys.exit(f"e13_block.js line {SPLICE_LINES + 1} does not start the S7a comment: {lines[SPLICE_LINES]!r}")
prefix = b"\n".join(lines[:SPLICE_LINES]) + b"\n"

with open(os.path.join(HERE, "probe_main.js"), "rb") as f:
    probe_main = f.read()

probe = e11 + prefix + e15_block + probe_main
with open(os.path.join(HERE, "e15w5_probe.js"), "wb") as f:
    f.write(probe)
print(f"e11_corelock.js pin OK ({E11_PIN[:16]}...)")
print(f"e13_block.js pin OK ({E13_BLOCK_PIN[:16]}...), spliced lines 1..{SPLICE_LINES} (boundary asserted)")
print(f"e15_block.js pin OK ({E15_BLOCK_PIN[:16]}...)")
print(f"written e15w5_probe.js: {len(probe)} bytes, sha256={hashlib.sha256(probe).hexdigest()}")
