#!/usr/bin/env python3
"""make_e17test.py — generate the e17 flat-stride validation bundle.

Same splice as make_e16test.py (no S1 — the test judges two small in-scope
branches directly, seconds), but with the R6 memory-hardened parts:

  e17test_bundle.js = e11 + e13(1..382) + e15_block_flat + e17_main_resume + my_sections_e17test.js

my_sections_e17test.js is my_sections_e16test.js with E16T_DIR switched to
'e17test-ckpt' (fresh checkpoint dir; the e16test one holds stale complete
checkpoints). The T1-T4 gates are unchanged, so T4 "monolithic == kill+resume"
now validates the flat typed-array stride storage end to end: identical
judgment fields, identical neitherConstr witnesses, identical determinism.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"
E13_BLOCK_PIN = "118281a65afed647b6333e639979b5b67a6ec707a8d8575ac36b846a5d0b16e7"
E15_BLOCK_FLAT_PIN = "fc195572168582511094ab41226f4489c0601e155669eff65c7fb1362f83c7f2"
E17_DRIVER_PIN = "ea7e94d180370cc6a1f8488077d842e61fd968d19a90dda47cee77ccaf627bcb"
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
e15_block_flat = pin("e15_block_flat.js", E15_BLOCK_FLAT_PIN, "e15 block flat (R6a)")
e17_driver = pin("e17_main_resume.js", E17_DRIVER_PIN, "e17 driver (R6b/R6c)")
lines = e13_block.split(b"\n")
if lines[SPLICE_LINES - 2].decode() != "}":
    sys.exit(f"e13_block.js line {SPLICE_LINES - 1} is not the e13CensusCat closing brace")
if lines[SPLICE_LINES - 1].decode() != "":
    sys.exit(f"e13_block.js line {SPLICE_LINES} is not the empty separator line")
if not lines[SPLICE_LINES].decode().startswith("// ---------------- S7a"):
    sys.exit(f"e13_block.js line {SPLICE_LINES + 1} does not start the S7a comment")
prefix = b"\n".join(lines[:SPLICE_LINES]) + b"\n"

with open(os.path.join(HERE, "my_sections_e17test.js"), "rb") as f:
    my_sections = f.read()
if not my_sections.startswith(b"// ---------------- T"):
    sys.exit("my_sections_e17test.js must start with the T comment")

out = e11 + prefix + e15_block_flat + e17_driver + my_sections
with open(os.path.join(HERE, "e17test_bundle.js"), "wb") as f:
    f.write(out)
print(f"written e17test_bundle.js: {len(out)} bytes, sha256 {hashlib.sha256(out).hexdigest()}")
