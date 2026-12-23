"""slim_jsonl_hex.py — slim raw sweep records: big-int fields -> sha256 + size.

Follows the 0421z kit slim_jsonl.py convention (sha256 over the exact stored
string). For big rays (sweep_big.py, k ~ 1e5-2e5) the stored string is HEX
because CPython decimal int->str is quadratic at ~1e6 digits; those records
get "encoding": "hex" and "hex_digits" instead of "digits".

Usage: slim_jsonl_hex.py IN OUT
"""
import json, sys, hashlib

BIG = ["minTT", "Xw", "Xd", "Wshadow", "Dshadow", "Wdiag", "Ddiag"]


def main():
    inp, out = sys.argv[1], sys.argv[2]
    n = 0
    with open(out, "w") as f:
        for line in open(inp):
            if not line.strip():
                continue
            r = json.loads(line)
            for b in BIG:
                if b in r and isinstance(r[b], str):
                    s = r.pop(b)
                    ent = {"sha256": hashlib.sha256(s.encode()).hexdigest()}
                    if s.startswith("0x"):
                        ent["encoding"] = "hex"
                        ent["hex_digits"] = len(s) - 2
                    else:
                        ent["digits"] = len(s.lstrip("-"))
                    r[b] = ent
            f.write(json.dumps(r) + "\n")
            n += 1
    print("slim %s -> %s (%d records)" % (inp, out, n))


if __name__ == "__main__":
    main()
