#!/usr/bin/env python3
"""make_e16test.py — generate the e16 checkpoint/resume validation bundle.

Splice (no S1 — the test judges two small in-scope branches directly, seconds):

  e16test_bundle.js = e11 + e13(1..382) + e15_block + e16_main_resume + my_sections_e16test.js

All five upstream pins identical to make_e15w6c.py except the driver, which is
the generated e16_main_resume.js (pinned by make_e16_driver.py output).
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"
E13_BLOCK_PIN = "118281a65afed647b6333e639979b5b67a6ec707a8d8575ac36b846a5d0b16e7"
E15_BLOCK_PIN = "8bb8b321b434ed6da56d534aeb2790e5ad81f5effe83620543b9d6dd5ace4ef1"
E16_DRIVER_PIN = "76c825ce31d39843ec09a090662960f879b079ffec2095aab1418482b7aa2136"
SPLICE_LINES = 382


def pin(name, want, what):
    with open(os.path.join(HERE, name), "rb") as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        sys.exit(f"{name} ({what}) sha256 mismatch: {got} != {want}")
    return data


e11 = pin("e11_corelock.js", E11_PIN, "e11")
e13_block = pin("e13_block.js", E13_BLOCK_PIN, "e13 block")
e15_block = pin("e15_block.js", E15_BLOCK_PIN, "e15 block")
e16_driver = pin("e16_main_resume.js", E16_DRIVER_PIN, "e16 driver")
lines = e13_block.split(b"\n")
if lines[SPLICE_LINES - 2].decode() != "}":
    sys.exit(f"e13_block.js line {SPLICE_LINES - 1} is not the e13CensusCat closing brace")
if lines[SPLICE_LINES - 1].decode() != "":
    sys.exit(f"e13_block.js line {SPLICE_LINES} is not the empty separator line")
if not lines[SPLICE_LINES].decode().startswith("// ---------------- S7a"):
    sys.exit(f"e13_block.js line {SPLICE_LINES + 1} does not start the S7a comment")
prefix = b"\n".join(lines[:SPLICE_LINES]) + b"\n"

with open(os.path.join(HERE, "my_sections_e16test.js"), "rb") as f:
    my_sections = f.read()
if not my_sections.startswith(b"// ---------------- T"):
    sys.exit("my_sections_e16test.js must start with the T comment")

out = e11 + prefix + e15_block + e16_driver + my_sections
with open(os.path.join(HERE, "e16test_bundle.js"), "wb") as f:
    f.write(out)
print(f"written e16test_bundle.js: {len(out)} bytes, sha256 {hashlib.sha256(out).hexdigest()}")
