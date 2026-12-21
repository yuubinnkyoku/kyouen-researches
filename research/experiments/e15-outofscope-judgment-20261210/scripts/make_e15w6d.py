#!/usr/bin/env python3
"""make_e15w6d.py — generate the e15 wave-6d judgment script (largest-remaining branch pos(2026009,53353)).

Same splice as make_e15w6a.py (all five upstream pins identical), but splices
my_sections_w6d.js (S1 verbatim from e15_sections_w5-s1src.js (the restored 30-branch wave-5 draft; lines 1-21 byte-identical to the published e15_sections_w5.js S1) + wave-6d
S2/S3) instead of the wave-6a sections:

  e15w6d_wave6d.js = e11 + e13(1..382) + e15_block + e15_main_stream_fast + my_sections_w6d.js

Run with E15_WALK_CAP=900000000 (>= session-censused maxlam 858595550) and
E15_STREAM_DIAG=1. The default E15_WALK_CAP=400M would truncate the branch
(F3 timeout fact): the session lean census (my_e15census2.js = base_head.js +
my_tail2.js, the published census tail plus the two MY_BRANCHES rows
pos(2026009,53353)/pos(471745,99793)) measured 8 cycles, every lambda
<= 858595550 < 900M, so the branch is walk-feasible under the 900M cap
exactly like wave-6a/6b.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"
E13_BLOCK_PIN = "118281a65afed647b6333e639979b5b67a6ec707a8d8575ac36b846a5d0b16e7"
E15_BLOCK_PIN = "8bb8b321b434ed6da56d534aeb2790e5ad81f5effe83620543b9d6dd5ace4ef1"
E15_MAIN_FAST_PIN = "c1216a87e3aed8ac473ad129847739d3e63188046dc00e88f0e12fcdcec9f3c6"
S1_HEAD_PIN = "0b065ea8647e29ed0555f8409c771e5960ee0883b5f93b7ee49f9906d10b7b89"  # e15_sections_w5-s1src.js (S1 = lines 1..21 verbatim)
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
fast = pin("e15_main_stream_fast.js", E15_MAIN_FAST_PIN, "fast driver")
sections_w5 = pin("e15_sections_w5-s1src.js", S1_HEAD_PIN, "restored 30-branch wave-5 draft sections (S1 source; lines 1-21 are byte-identical to the published e15_sections_w5.js S1)")
lines = e13_block.split(b"\n")
if lines[SPLICE_LINES - 2].decode() != "}":
    sys.exit(f"e13_block.js line {SPLICE_LINES - 1} is not the e13CensusCat closing brace: {lines[SPLICE_LINES - 2]!r}")
if lines[SPLICE_LINES - 1].decode() != "":
    sys.exit(f"e13_block.js line {SPLICE_LINES} is not the empty separator line: {lines[SPLICE_LINES - 1]!r}")
if not lines[SPLICE_LINES].decode().startswith("// ---------------- S7a"):
    sys.exit(f"e13_block.js line {SPLICE_LINES + 1} does not start the S7a comment: {lines[SPLICE_LINES]!r}")
prefix = b"\n".join(lines[:SPLICE_LINES]) + b"\n"

# S1 (lines 1..21 of the published wave-5 sections) must be byte-identical to the
# published S1 so the regression prefix of this run matches the gate byte-for-byte.
s1_lines = sections_w5.split(b"\n")[:21]
s1 = b"\n".join(s1_lines) + b"\n"
if not s1_lines[0].decode().startswith("// ---------------- S1"):
    sys.exit("e15_sections_w5-s1src.js line 1 is not the S1 comment")
if s1_lines[20].decode().strip() != "" and not s1_lines[20].decode().startswith("console.log(`S1:"):
    sys.exit(f"e15_sections_w5-s1src.js line 21 is not the S1 summary line: {s1_lines[20]!r}")

with open(os.path.join(HERE, "my_sections_w6d.js"), "rb") as f:
    my_sections = f.read()
if not my_sections.startswith(b"// ---------------- S2"):
    sys.exit("my_sections_w6d.js must start with the S2 comment (S1 is spliced from the published sections)")

out = e11 + prefix + e15_block + fast + s1 + my_sections
with open(os.path.join(HERE, "e15w6d_wave6d.js"), "wb") as f:
    f.write(out)
print(f"written e15w6d_wave6d.js: {len(out)} bytes, sha256 {hashlib.sha256(out).hexdigest()}")
