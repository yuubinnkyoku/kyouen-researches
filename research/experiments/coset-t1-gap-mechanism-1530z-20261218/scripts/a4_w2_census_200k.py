#!/usr/bin/env python3
"""Addendum-4: W/D census for W=2 mod 4 gap classes, m <= 200000 (checkpointed).

Reproduces the class list needed by the double-top (S4) and E1' non-adjacent
(S5) censuses: (m, |B|, W, D) for every odd m <= 200000 with |B| >= 5 and
W % 4 == 2 and W != D. Cross-check total against t1-census-200000-summary.json
(12952 classes expected).

Output: outputs/a4-w2-200000.jsonl (one JSON line per class, append+resume).
"""
import sys, json, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from kyouen_lib import spf_sieve, coset_B, spans

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "a4-w2-200000.jsonl")
LIMIT = 200000


def main():
    spf = spf_sieve(LIMIT + 1)
    done = 0
    last_m = 0
    if os.path.exists(OUT):
        with open(OUT) as f:
            for line in f:
                try:
                    last_m = max(last_m, json.loads(line)["m"])
                    done += 1
                except Exception:
                    pass
    print(f"resume: {done} classes done, last m={last_m}", flush=True)
    t0 = time.time()
    n = 0
    start = last_m + 2 if last_m % 2 == 1 else last_m + 1  # next ODD m
    with open(OUT, "a") as f:
        for m in range(start, LIMIT + 1, 2):
            B = coset_B(m, spf)
            if len(B) < 5:
                continue
            W, D = spans(B)
            if W % 4 == 2 and W != D:
                f.write(json.dumps({"m": m, "size": len(B), "W": W, "D": D}) + "\n")
                n += 1
            if (m % 20001) == 1:
                f.flush()
                print(f"  m={m} elapsed {time.time()-t0:.0f}s (+{n})", flush=True)
                if time.time() - t0 > 240:
                    print("checkpoint stop", flush=True)
                    return
        f.flush()
    print("done", flush=True)


if __name__ == "__main__":
    main()
