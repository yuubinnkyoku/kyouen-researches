#!/usr/bin/env python3
"""make_ckpt.py -- regenerate orders_allfull_ckpt.js from
orders_allfull_repaired_published.js + ckpt_append.js.

The generated runner is the published repaired script with its trailing
"main();" call stripped, then one blank line, then the checkpoint append.
This makes the search core (generateCircles / buildSplit / subsets6 /
rowOverlaps / popcount and the per-(a,b) inner block) byte-derived from
the published file by construction.

Usage: python3 make_ckpt.py <published.js> <append.js> <out.js>
Prints the sha256 of prefix, append and generated file on success.
"""
import hashlib
import sys


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def main():
    pub_path, app_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    src = open(pub_path, "rb").read()
    tail = b"main();\n"
    if not src.endswith(tail):
        raise SystemExit("published script does not end with 'main();\\n'")
    prefix = src[: -len(tail)]
    app = open(app_path, "rb").read()
    out = prefix + b"\n" + app
    with open(out_path, "wb") as f:
        f.write(out)
    print("prefix_sha256", sha256(prefix))
    print("append_sha256", sha256(app))
    print("generated_sha256", sha256(out))
    print("generated_bytes", len(out))


if __name__ == "__main__":
    main()
