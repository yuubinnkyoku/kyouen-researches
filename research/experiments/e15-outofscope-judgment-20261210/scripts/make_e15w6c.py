#!/usr/bin/env python3
"""make_e15w6c.py — generate the e15 wave-6c judgment script (census-feasible branch pos(301729,60817)).

Same splice as make_e15w6b.py (four upstream pins identical) except the
driver, which is the published e16_main_resume.js (checkpoint/resume driver,
Amendment 6) instead of e15_main_stream_fast.js, and the sections, which are
my_sections_w6c.js (S1 verbatim from e15_sections_w5-s1src.js (the restored
30-branch wave-5 draft; lines 1-21 byte-identical to the published
e15_sections_w5.js S1) + wave-6c S2/S3 under the e16 opts):

  e15w6c_wave6c.js = e11 + e13(1..382) + e15_block + e16_main_resume + my_sections_w6c.js

Run with E15_WALK_CAP=900000000 (>= session-censused maxlam 28216948),
E15_STREAM_DIAG=1, E16_CKPT_DIR=<checkpoint dir>, E16_RESUME=1 on resumes, and
optionally E16_TIME_BUDGET_SEC (soft budget, fires at cycle boundaries only).
The S2 sections catch E16_KILLED/E16_BUDGET, print an INCOMPLETE line and skip
S3; the next resume (same E16_CKPT_DIR) completes the judgment and asserts S3.
The e16test T4 gate proved monolithic == kill+resume on all fields, so a
resumed execution reproduces the monolithic log byte-identically. With the
checkpoint directory removed the driver is functionally identical to the
pinned fast driver. The session lean census (my_e15census.js) measured this
branch completely: 180 cycles, sum-lambda 3807232302, all 14688 groups
assigned (census-mid2.log).
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"
E13_BLOCK_PIN = "118281a65afed647b6333e639979b5b67a6ec707a8d8575ac36b846a5d0b16e7"
E15_BLOCK_PIN = "8bb8b321b434ed6da56d534aeb2790e5ad81f5effe83620543b9d6dd5ace4ef1"
E16_DRIVER_PIN = "76c825ce31d39843ec09a090662960f879b079ffec2095aab1418482b7aa2136"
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
e16_driver = pin("e16_main_resume.js", E16_DRIVER_PIN, "e16 driver (published Amendment 6)")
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

with open(os.path.join(HERE, "my_sections_w6c.js"), "rb") as f:
    my_sections = f.read()
if not my_sections.startswith(b"// ---------------- S2"):
    sys.exit("my_sections_w6c.js must start with the S2 comment (S1 is spliced from the published sections)")

out = e11 + prefix + e15_block + e16_driver + s1 + my_sections
with open(os.path.join(HERE, "e15w6c_wave6c.js"), "wb") as f:
    f.write(out)
print(f"written e15w6c_wave6c.js: {len(out)} bytes, sha256 {hashlib.sha256(out).hexdigest()}")
