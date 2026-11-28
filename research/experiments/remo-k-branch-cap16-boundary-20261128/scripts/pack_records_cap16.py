#!/usr/bin/env python3
"""pack_records_cap16.py — pack the cap16 full sweep records into the packed
publication format [i, sv_mask, fl_mask, states] and split into 6 parts
(285,252 records; the 3-part cap15 convention would make ~1.6 MB parts,
above the ~1 MB pushable size observed for the cap15 publication).
Deterministic, stdlib only.
Usage: python3 pack_records_cap16.py <full_sweep.jsonl> <output_dir>
"""
import hashlib, json, os, sys

def pack_record(rec):
    sv = 0
    for p in rec["survivors"]: sv |= 1 << p
    fl = 0
    for p in rec["first_losers"]: fl |= 1 << p
    return "[%d,%d,%d,%d]" % (rec["i"], sv, fl, rec["states"])

def main():
    src, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    lines = []
    with open(src, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line: lines.append(pack_record(json.loads(line)))
    assert len(lines) == 285252, len(lines)
    blob = ("\n".join(lines) + "\n").encode()
    joined = os.path.join(outdir, "js_cap16_r3.packed.jsonl")
    with open(joined, "wb") as f: f.write(blob)
    print("packed %d records, joined sha256 %s (%d B)" % (len(lines), hashlib.sha256(blob).hexdigest(), len(blob)))
    NP = 6
    assert len(lines) % NP == 0, len(lines)
    n = len(lines) // NP
    for part in range(NP):
        chunk = lines[part*n:(part+1)*n]
        pth = os.path.join(outdir, "js_cap16_r3.packed.jsonl.part%dof%d" % (part+1, NP))
        b = ("\n".join(chunk) + "\n").encode()
        with open(pth, "wb") as f: f.write(b)
        print("part%dof%d: %d records, %d B, sha256 %s" % (part+1, NP, len(chunk), len(b), hashlib.sha256(b).hexdigest()))

if __name__ == "__main__":
    main()
