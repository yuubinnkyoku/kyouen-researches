#!/usr/bin/env python3
"""make_e19kit.py — e19 interleaved walk-judge bundle (parameterized).

Usage: make_e19kit.py <my_sections file> <bundle file>

  bundle = e11 + e13(1..382) + e15_block_flat_e19 + e17_main_resume + e19_driver + S1 + sections

Pins: e11/e13/e17 driver/S1 head identical to make_e18pass1.py (the published
splice). Two new pinned components:
  - e15_block_flat_e19.js: the probe block (short-circuit, byte-identical S1
    verified 2026-12-11T03:02Z) + the (E19b) cyc.CPpi path in e15CPat.
  - e19_driver.js: e19WalkA / e19Rewalk / e19JudgeBranch (walk A + cycle-close
    judgment; mid-cycle ckpt on both walks; E19_PARTIAL/E19_KILLED/E19_KILLED_MID
    thrown after the ckpt write, caught by the sections).
The e17 driver stays VERBATIM so the S1 57-branch regression runs the published
e15JudgeBranch stride path (V1 lines); the e19 sections add the e19 path
(V2/W lines). Sections files: my_sections_e19s1.js (S1 cross-validation),
my_sections_e19gate.js (single-branch kill/resume gate), my_sections_e19w6i.js
(w6i G1 production).
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"
E13_BLOCK_PIN = "118281a65afed647b6333e639979b5b67a6ec707a8d8575ac36b846a5d0b16e7"
E15_BLOCK_E19_PIN = "9f3b925f58bafc1282a88f991e20ad893b926f29c5ca7ad71caf5cbd40fa6fd1"
E17_DRIVER_PIN = "ea7e94d180370cc6a1f8488077d842e61fd968d19a90dda47cee77ccaf627bcb"
E19_DRIVER_PIN = "6199d1847621b39fc4a1f5f5ff7350c7a78b95cc9ce3bf5866a8cbd7b66ac1e7"
S1_HEAD_PIN = "0b065ea8647e29ed0555f8409c771e5960ee0883b5f93b7ee49f9906d10b7b89"
SPLICE_LINES = 382


def pin(name, want, what):
    with open(os.path.join(HERE, name), "rb") as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        sys.exit(f"{name} ({what}) sha256 mismatch: {got} != {want}")
    return data


if len(sys.argv) not in (3, 4):
    sys.exit("usage: make_e19kit.py <my_sections file> <bundle file> [nos1]")
sections_name, bundle_name = sys.argv[1], sys.argv[2]
nos1 = len(sys.argv) == 4 and sys.argv[3] == "nos1"

e11 = pin("e11_corelock.js", E11_PIN, "e11")
e13_block = pin("e13_block.js", E13_BLOCK_PIN, "e13 block")
e15_block_e19 = pin("e15_block_flat_e19.js", E15_BLOCK_E19_PIN, "e15 block flat e19 (E19a+E19b)")
e17_driver = pin("e17_main_resume.js", E17_DRIVER_PIN, "e17 driver (R6b/R6c)")
e19_driver = pin("e19_driver.js", E19_DRIVER_PIN, "e19 driver")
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

with open(os.path.join(HERE, sections_name), "rb") as f:
    my_sections = f.read()
if not my_sections.startswith(b"// ---------------- S2"):
    sys.exit(f"{sections_name} must start with the S2 comment")

out = e11 + prefix + e15_block_e19 + e17_driver + e19_driver + (b"" if nos1 else s1) + my_sections
with open(os.path.join(HERE, bundle_name), "wb") as f:
    f.write(out)
print(f"written {bundle_name}: {len(out)} bytes, sha256 {hashlib.sha256(out).hexdigest()}")
