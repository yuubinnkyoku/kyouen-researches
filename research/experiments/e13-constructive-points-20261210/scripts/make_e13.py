#!/usr/bin/env python3
"""make_e13.py — generate e13_constructive_points.js

Reads the sha256-pinned e11_corelock.js (published kit of e11-corelock-realization-20261210),
verifies its pin, and appends the E13 block (e13_block.js, same directory) verbatim.
The generated script re-runs e11's S0-S6 verbatim and adds:
  S7pre: 9th input pin (e12.log) + parse of its 57 branch rows / known-point details
  S7a : synthetic calibration (independent CF judge vs brute force, both directions, constructive)
  S7b : 6 target branches: full CF class judgment + constructive game points + census
  S7c : extended sweep over all in-scope (4*Delta' < 2^53) candidate branches, cross-checked
        column-by-column against the pinned e12.log rows
  S8  : constructive game points for all 56 principal-live target classes
  S9  : realized x hardness cross-tab + K2012 corollary machine check
  S10 : summary

Usage: python3 make_e13.py   (writes e13_constructive_points.js next to this file)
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
with open(os.path.join(HERE, "e13_block.js"), "rb") as f:
    block = f.read()
out = e11 + block
dst = os.path.join(HERE, "e13_constructive_points.js")
with open(dst, "wb") as f:
    f.write(out)
print(f"e11_corelock.js pin OK ({E11_PIN[:16]}...)")
print(f"e13_block.js: {len(block)} bytes appended")
print(f"written e13_constructive_points.js: {len(out)} bytes")
