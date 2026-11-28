#!/usr/bin/env python3
"""Compare cone JSON outputs from different implementations for identity
(all fields except 'impl' must match exactly)."""
import json, sys

def load(p):
    with open(p) as f:
        d = json.load(f)
    d.pop("impl", None)
    return d

def main():
    paths = sys.argv[1:]
    assert len(paths) >= 2
    base = load(paths[0])
    for p in paths[1:]:
        other = load(p)
        assert base == other, f"MISMATCH between {paths[0]} and {p}"
        print(f"IDENTICAL: {paths[0]} == {p}")
    print(f"ALL {len(paths)} outputs IDENTICAL")

if __name__ == "__main__":
    main()
