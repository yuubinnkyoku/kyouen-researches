"""slim_jsonl.py — replace big integer-string fields with sha256 + digit count.

Follows the published 0421z/0520z slim convention: for every record, each
field listed in BIG_FIELDS that is a decimal string longer than 500 chars is
replaced by {"sha256": <hex of the utf-8 string>, "digits": <len>} so the
evidence file stays small while remaining verifiable (the sweep script
regenerates the full integers deterministically).

Usage: slim_jsonl.py IN OUT
"""
import hashlib
import json
import sys

BIG_FIELDS = ("minTT", "Wshadow", "Dshadow", "Wdiag", "Ddiag",
              "Wshadow_full", "Dshadow_full")


def slim(path_in, path_out):
    n = 0
    with open(path_in) as f, open(path_out, "w") as g:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            for fld in BIG_FIELDS:
                v = rec.get(fld)
                if isinstance(v, str) and len(v) > 500:
                    rec[fld] = {"sha256": hashlib.sha256(v.encode()).hexdigest(),
                                "digits": len(v)}
            g.write(json.dumps(rec, sort_keys=True) + "\n")
            n += 1
    return n


if __name__ == "__main__":
    n = slim(sys.argv[1], sys.argv[2])
    print("slimmed %d records -> %s" % (n, sys.argv[2]))
