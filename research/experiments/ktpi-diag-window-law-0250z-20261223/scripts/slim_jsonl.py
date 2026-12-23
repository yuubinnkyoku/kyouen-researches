"""slim_jsonl.py — replace exact-integer string fields with sha256+digit-count.

Mirrors the published ktpi-sweep-extension-2330z slim convention: raw values
are deterministically reproducible from the (published, deterministic) sweep
scripts, so the slim keeps floats and structure fields and hashes the big
integers. Reads a raw jsonl, writes a slim jsonl.
"""
import sys, json, hashlib

FIELDS = ["minTT", "Wshadow", "Dshadow", "Wdiag", "Ddiag"]


def slim(path_in, path_out):
    n = 0
    with open(path_in) as f, open(path_out, "w") as g:
        for line in f:
            rec = json.loads(line)
            for k in FIELDS:
                if k in rec and isinstance(rec[k], str):
                    v = rec[k]
                    rec[k] = {"sha256": hashlib.sha256(v.encode()).hexdigest(),
                              "digits": len(v)}
            g.write(json.dumps(rec) + "\n")
            n += 1
    return n


if __name__ == "__main__":
    print("slimmed %d records -> %s" % (slim(sys.argv[1], sys.argv[2]), sys.argv[2]))
