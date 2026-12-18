#!/usr/bin/env python3
"""Addendum-4: W/D census for W=2 mod 4 gap classes, m <= 1000000 (checkpointed).

Stores (m, |B|, W, D) for every odd m <= LIMIT with |B| >= 5, W % 4 == 2,
W != D (the gap-8 conjecture's scope). Also counts T1 violations
(D % 8 != 0 and D >= 2W) and D == 2W classes over ALL classes (not stored).

Output: outputs/a4-w2-1000000.jsonl
"""
import sys, json, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from kyouen_lib import spf_sieve, coset_B, spans

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "a4-w2-1000000.jsonl")
LIMIT = 1000000


def main():
    spf = spf_sieve(LIMIT + 1)
    done = 0
    last_m = 1  # keep odd stepping: resume at the next ODD m
    if os.path.exists(OUT):
        with open(OUT) as f:
            for line in f:
                try:
                    r = json.loads(line)
                    if r["m"] % 2 == 1:
                        last_m = max(last_m, r["m"])
                        done += 1
                except Exception:
                    pass
    start = last_m + 2 if done > 0 else 1  # next ODD m after last done
    print(f"resume: {done} classes done, start m={start}", flush=True)
    t0 = time.time()
    n = 0
    t1viol = 0
    deq2w = 0
    nclasses = 0
    with open(OUT, "a") as f:
        for m in range(start, LIMIT + 1, 2):
            B = coset_B(m, spf)
            if len(B) < 5:
                continue
            W, D = spans(B)
            nclasses += 1
            if D % 8 != 0 and D >= 2 * W:
                t1viol += 1
            if D == 2 * W:
                deq2w += 1
            if W % 4 == 2 and W != D:
                f.write(json.dumps({"m": m, "size": len(B), "W": W, "D": D}) + "\n")
                n += 1
            if (m % 50001) == 1:
                f.flush()
                print(f"  m={m} elapsed {time.time()-t0:.0f}s (+{n} w2, T1viol={t1viol}, Deq2W={deq2w}, classes={nclasses})", flush=True)
                if time.time() - t0 > 240:
                    print("checkpoint stop", flush=True)
                    return
        f.flush()
    print(f"done: w2 classes {n}, T1 violations {t1viol}, D==2W {deq2w}, total classes {nclasses}", flush=True)


if __name__ == "__main__":
    main()
