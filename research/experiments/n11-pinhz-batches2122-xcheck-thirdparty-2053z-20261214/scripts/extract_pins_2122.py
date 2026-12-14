#!/usr/bin/env python3
"""Extract the PINS blocks of the published b21/b22 verifiers into
pins2122.json (row/partner/classes/gate/third pins, member tuples),
for use by xcheck_x3_2122.py. Pure parser, no trust in values."""
import json, re, os, sys

def parse_pins(path):
    src = open(path).read()
    body = re.search(r"PINS = \[(.*?)^\]", src, re.S | re.M).group(1)
    entries = re.findall(r'\("(\d+)", "(\d+)", "(worklist-lines-for-r\d+\.txt)",\s*\n\s*"(r\d+\.third\.A\.15000000\.witness)", \(([^)]*)\),\s*\n\s*"(\d+)", "(\d+)", "(\d+)", "(\d+)", "(\d+)", "(\d+)",\s*\n\s*"([\d,]+)", "(\d+)", "(\d+)", "(\d+)", "(\d+)"\)', body, re.S)
    out = []
    for m in entries:
        members = re.findall(r'"(\d+)"', m[4])
        out.append(dict(row=m[0], partner=m[1], wl=m[2], wit=m[3], members=members,
                        lo=m[5], hi=m[6], legal=m[7], s5=m[8], rcls=m[9], pcls=m[10],
                        gate_f48=m[11], tres=m[12], tnodes=m[13], tsec=m[14], ttow=m[15]))
    return out

if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "."
    pins = {}
    for n in (21, 22):
        pins[str(n)] = parse_pins(os.path.join(base, f"b{n}", "scripts", f"verify_pinhz{n}.py"))
    json.dump(pins, open("pins2122.json", "w"), indent=1)
    print({n: len(p) for n, p in pins.items()})
