#!/usr/bin/env python3
"""make_e12.py — generate e12_lmm_realization.js

Reads the sha256-pinned e11_corelock.js (published kit of e11-corelock-realization-20261210),
verifies its pin, and appends the E12 block (e12_block.js, same directory) verbatim.
The generated script re-runs e11's S0-S6 verbatim and adds:
  S7  : LMM/PQa realization judgment machine (Theorem B, indefinite form reduction)
  S7a : synthetic calibration (brute force vs machine, both directions, constructive)
  S7b : 6 small-bound target branches, full class judgment + exact census
  S7c : extended sweep over all in-scope (4*Delta' < 2^53) candidate branches
  S8  : E12 summary

Usage: python3 make_e12.py [input_dir] > /dev/null   (writes e12_lmm_realization.js next to this file)
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E11_PIN = "41291ee2aea8cb81aeddaf4e016ad3d5770e5e92698fa336d6513085648093d8"

with open(os.path.join(HERE, "e11_corelock.js"), "rb") as f:
    e11 = f.read()
got = hashlib.sha256(e11).hexdigest()
if got != E11_PIN:
    sys.exit(f"e11_corelock.js sha256 mismatch: {got} != {E11_PIN}")
with open(os.path.join(HERE, "e12_block.js"), "rb") as f:
    block = f.read()
out = e11 + block
dst = os.path.join(HERE, "e12_lmm_realization.js")
with open(dst, "wb") as f:
    f.write(out)
print(f"e11_corelock.js pin OK ({E11_PIN[:16]}...)")
print(f"e12_block.js: {len(block)} bytes appended")
print(f"written e12_lmm_realization.js: {len(out)} bytes")
