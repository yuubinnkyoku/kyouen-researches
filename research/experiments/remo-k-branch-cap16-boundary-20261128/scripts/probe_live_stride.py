#!/usr/bin/env python3
"""probe_live_stride.py - calibrate the live-check L2 stride for the cap16
verifier. Times the Python mask twin (mask_verdict from the byte-cloned
K0886 machinery) on the heaviest committed profiles (by states) and on a
deterministic stride sample, and estimates the total L2 runtime for a few
candidate strides. Not part of the verification chain; a helper for choosing
SAMPLE_STRIDE. Deterministic, stdlib only.

Usage: python3 probe_live_stride.py
"""
import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import verify_cap15_REFERENCE as V

NPARTS = 6
RECORDS = 285252


def main():
    blob = b""
    for p in range(1, NPARTS + 1):
        with open(os.path.join(
                HERE, "..", "output",
                "js_cap16_r3.packed.jsonl.part%dof%d" % (p, NPARTS)),
                "rb") as f:
            blob += f.read().replace(b"\r\n", b"\n")
    assert hashlib.sha256(blob).hexdigest() == (
        "7fe1ea792524edb8b91ae316b24c53a1c203e1b89d8d8fe566045cc9571dbeac")
    states = [json.loads(l)[3] for l in blob.decode().splitlines() if l.strip()]
    assert len(states) == RECORDS

    profiles = V.direct_constrained(16)
    order = sorted(range(RECORDS), key=lambda i: -states[i])

    # heaviest 6 profiles
    heavy = order[:6]
    # deterministic mid/heavy spread: quantiles of the states ranking
    spread = [order[int(RECORDS * q)] for q in
              (0.50, 0.80, 0.90, 0.95, 0.97, 0.99)]
    sample = heavy + spread
    total = 0.0
    rows = []
    for i in sample:
        atoms = profiles[i]
        t0 = time.time()
        v, s = V.mask_verdict(atoms, 3, 3, budget=200_000_000)
        dt = time.time() - t0
        total += dt
        rows.append((i, states[i], round(dt, 2)))
        print("profile i=%d states=%d mask_twin=%.2fs" % (i, states[i], dt),
              flush=True)
    # states-proportional estimate: cost ~ sum(states) over sampled
    sum_all = sum(states)
    per_state = total / sum(states[i] for i in sample)
    print("per-state seconds: %.3e" % per_state, flush=True)
    for stride in (32, 48, 64):
        est = per_state * sum(states[::stride])
        n = len(range(0, RECORDS, stride))
        print("stride %d: %d samples, estimated L2 time %.0f s"
              % (stride, n, est), flush=True)


if __name__ == "__main__":
    main()
