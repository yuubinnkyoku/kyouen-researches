"""Compact per-board extraction from the independent result JSONs."""
import json

BASE = r"research/experiments/cis-constant-intersection-20261201/"


def short(v, n=160):
    s = repr(v)
    return s if len(s) <= n else s[:n] + "..."


def show(o, keys, indent="  "):
    for k in keys:
        if k in o:
            print(f"{indent}{k} = {short(o[k])}")


def board_summary(name, o):
    print(f"--- {name}")
    scal = {k: v for k, v in o.items() if not isinstance(v, (dict, list))}
    print("   scalars:", json.dumps(scal, ensure_ascii=False)[:600])
    for k, v in o.items():
        if isinstance(v, dict):
            sk = {kk: vv for kk, vv in v.items() if not isinstance(vv, (dict, list))}
            if sk:
                print(f"   .{k}: {json.dumps(sk, ensure_ascii=False)[:400]}")
        elif isinstance(v, list) and all(not isinstance(x, (dict, list)) for x in v):
            print(f"   .{k} = {short(v, 120)}")


def load(p):
    return json.load(open(BASE + p, encoding="utf8"))


print("=" * 30, "independent_planes")
o = load("independent_planes/result.json")
print("top keys:", list(o.keys()))
for k, v in o.items():
    if isinstance(v, dict):
        board_summary(k, v)
    else:
        print(k, "=", short(v, 300))

print("=" * 30, "independent_small_designs")
o = load("independent_small_designs/result.json")
print("top keys:", list(o.keys()))
for k, v in o.items():
    if isinstance(v, dict):
        board_summary(k, v)
    else:
        print(k, "=", short(v, 300))

print("=" * 30, "independent_misc")
o = load("independent_misc/result.json")
print("top keys:", list(o.keys()))
for k, v in o.items():
    if isinstance(v, dict):
        board_summary(k, v)
    else:
        print(k, "=", short(v, 300))

print("=" * 30, "independent_gq")
o = load("independent_gq/result.json")
print("top keys:", list(o.keys()))
for k, v in o.items():
    if isinstance(v, dict):
        board_summary(k, v)
    else:
        print(k, "=", short(v, 300))

print("=" * 30, "independent_w2223")
o = load("independent_w2223/result.json")
for pk, pv in o.get("boards", {}).items():
    print("board", pk, "keys:", list(pv.keys()))
    board_summary(pk, pv)

print("=" * 30, "independent_w24")
o = load("independent_w24/result.json")
print("keys:", list(o.keys()))
board_summary("W_24", o)

print("=" * 30, "theory_check")
o = load("independent_theory/theory_check.json")
print("top keys:", list(o.keys())[:80])
