#!/usr/bin/env python3
"""make_e17probe.py — NU probe bundle (primUnion size per branch, the e17 memory constant).

  e17probe_bundle.js = e11 + e13(1..382) + e15_block_flat + e17_main_resume + S1 + probe S2

The e17 walk memory per 1024-step stride slot is NU*16+16 bytes (NU = the
branch's primUnion size, the number of distinct primes l across all classes).
This probe enumerates the classes of the pending long-lambda branches and
prints classes/NU/D/slotBytes/maxLamFor750MB, giving the exact per-branch
memory model used to pick E15_WALK_CAP for the e17 runs (cap 6G keeps walk
memory <= ~656 MB for every probed branch: NU=4 -> 10G ceiling, NU=5 -> 8.4G,
NU=6 -> 7.2G at 750 MB).
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"
E13_BLOCK_PIN = "118281a65afed647b6333e639979b5b67a6ec707a8d8575ac36b846a5d0b16e7"
E15_BLOCK_FLAT_PIN = "fc195572168582511094ab41226f4489c0601e155669eff65c7fb1362f83c7f2"
E17_DRIVER_PIN = "ea7e94d180370cc6a1f8488077d842e61fd968d19a90dda47cee77ccaf627bcb"
S1_HEAD_PIN = "0b065ea8647e29ed0555f8409c771e5960ee0883b5f93b7ee49f9906d10b7b89"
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
sections_w5 = pin("e15_sections_w5-s1src.js", S1_HEAD_PIN, "S1 source sections")
lines = e13_block.split(b"\n")
if lines[SPLICE_LINES - 2].decode() != "}":
    sys.exit(f"e13_block.js line {SPLICE_LINES - 1} is not the e13CensusCat closing brace")
if lines[SPLICE_LINES - 1].decode() != "":
    sys.exit(f"e13_block.js line {SPLICE_LINES} is not the empty separator line")
if not lines[SPLICE_LINES].decode().startswith("// ---------------- S7a"):
    sys.exit(f"e13_block.js line {SPLICE_LINES + 1} does not start the S7a comment")
prefix = b"\n".join(lines[:SPLICE_LINES]) + b"\n"

s1_lines = sections_w5.split(b"\n")[:21]
s1 = b"\n".join(s1_lines) + b"\n"
if not s1_lines[0].decode().startswith("// ---------------- S1"):
    sys.exit("e15_sections_w5-s1src.js line 1 is not the S1 comment")

with open(os.path.join(HERE, "my_sections_probe.js"), "rb") as f:
    my_sections = f.read()
if not my_sections.startswith(b"// ---------------- S2"):
    sys.exit("my_sections_probe.js must start with the S2 comment")

out = e11 + prefix + e15_block_flat + e17_driver + s1 + my_sections
with open(os.path.join(HERE, "e17probe_bundle.js"), "wb") as f:
    f.write(out)
print(f"written e17probe_bundle.js: {len(out)} bytes, sha256 {hashlib.sha256(out).hexdigest()}")
