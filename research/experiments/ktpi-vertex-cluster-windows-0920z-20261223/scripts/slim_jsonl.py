"""slim_jsonl.py — replace big-int string fields with sha256 + digit count.

BIG = ["minTT", "Xw", "Xd", "Wshadow", "Dshadow", "Wdiag", "Ddiag"] (any
present). sha256 is taken over the exact decimal string as stored.
Follows the 0421z kit convention.

Usage: slim_jsonl.py IN OUT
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
                    r[b] = {"sha256": hashlib.sha256(s.encode()).hexdigest(),
                            "digits": len(s.lstrip("-"))}
            f.write(json.dumps(r) + "\n")
            n += 1
    print("slim %s -> %s (%d records)" % (inp, out, n))


if __name__ == "__main__":
    main()
