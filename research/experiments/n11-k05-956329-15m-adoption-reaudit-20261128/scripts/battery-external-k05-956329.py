#!/usr/bin/env python3
"""External tamper battery for the k05 956329 15M adoption reaudit measurer.

4/4 fail-closed + clean control. Each case builds a FRESH minimal
repo-like ROOT copy (only the pinned inputs the measurer reads),
applies exactly one tamper, DELETES any stale census json, runs the
measurer, and requires (a) nonzero exit and (b) NO census json
written. The clean control must PASS and write a census json
byte-identical to the accepted 3-run pin.
"""
from pathlib import Path
import filecmp
import shutil
import subprocess
import sys

SRC = Path("/home/user/lane31/k05reaudit/r")
BASE = Path("/home/user/lane31/k05reaudit/battery")

FILES = [
    "research/experiments/n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz",
    "research/experiments/n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json",
    "research/experiments/n11-centralreply-sixthlossk38-adoption-reaudit-20261126/scripts/s5_union_merge.py",
    "research/experiments/n11-k04-941211-15m-adoption-20261128/output/merged/merged-exact-s5-chain-plus-k04-941211-15m-20261128.cache",
    "research/experiments/n11-k04-941211-15m-adoption-reaudit-20261128/reaudit/output/refresh-summary.json",
    "research/experiments/n11-k04-941211-15m-adoption-reaudit-20261128/reaudit/output/closure-classes.csv",
    "research/experiments/n11-k04-941211-15m-adoption-reaudit-20261128/reaudit/output/per-root-coverage.csv",
    "research/experiments/n11-k04-941211-15m-adoption-reaudit-20261128/output/census-deltas-k04-941211-adoption.json",
    "research/experiments/n11-k05-956329-15m-adoption-20261128/output/merged/merged-exact-s5-chain-plus-k05-956329-15m-20261128.cache",
    "research/experiments/n11-k05-956329-15m-adoption-20261128/output/increment-k05-956329-15m-adoption-20261128.cache",
    "research/experiments/n11-k05-956329-15m-adoption-20261128/adoption-manifest.json",
    "research/experiments/n11-k05-956329-15m-adoption-reaudit-20261128/reaudit/output/refresh-summary.json",
    "research/experiments/n11-k05-956329-15m-adoption-reaudit-20261128/reaudit/output/closure-classes.csv",
    "research/experiments/n11-k05-956329-15m-adoption-reaudit-20261128/reaudit/output/per-root-coverage.csv",
    "research/experiments/n11-k05-956329-15m-adoption-reaudit-20261128/reaudit/output/probe-worklist.csv",
    "research/experiments/n11-k05-956329-15m-adoption-reaudit-20261128/scripts/measurer-adoption-k05-956329.py",
]

MEASURER = ("research/experiments/n11-k05-956329-15m-adoption-reaudit-20261128/"
            "scripts/measurer-adoption-k05-956329.py")
CENSUS = ("research/experiments/n11-k05-956329-15m-adoption-reaudit-20261128/"
          "output/census-deltas-k05-956329-adoption.json")
ACCEPTED = SRC / CENSUS


def build(case: str) -> Path:
    root = BASE / case
    if root.exists():
        shutil.rmtree(root)
    for rel in FILES:
        dst = root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SRC / rel, dst)
    (root / CENSUS).unlink(missing_ok=True)
    return root


def run_case(case: str, tamper) -> None:
    root = build(case)
    tamper(root)
    proc = subprocess.run(
        [sys.executable, str(root / MEASURER)],
        capture_output=True, text=True, cwd=root)
    census = root / CENSUS
    if proc.returncode == 0:
        raise SystemExit(f"FAIL {case}: measurer exited 0 on tampered input")
    if census.exists():
        raise SystemExit(f"FAIL {case}: census json written despite tamper")
    print(f"PASS {case}: exit={proc.returncode}, no census json, "
          f"abort tail: {proc.stderr.strip().splitlines()[-1][:110] if proc.stderr.strip() else '(stdout only)'}")


def clean_control() -> None:
    root = build("clean")
    proc = subprocess.run(
        [sys.executable, str(root / MEASURER)],
        capture_output=True, text=True, cwd=root)
    census = root / CENSUS
    if proc.returncode != 0:
        raise SystemExit(f"FAIL clean control: exit={proc.returncode}: {proc.stderr[-800:]}")
    if not census.exists():
        raise SystemExit("FAIL clean control: no census json")
    if not filecmp.cmp(census, ACCEPTED, shallow=False):
        raise SystemExit("FAIL clean control: census json differs from accepted pin")
    print("PASS clean control: exit=0, census json byte-identical to accepted pin")


def t1(root: Path) -> None:
    # SCEN-cache verdict flip: adopted WIN row -> LOSS
    p = root / ("research/experiments/n11-k05-956329-15m-adoption-20261128/"
                "output/merged/merged-exact-s5-chain-plus-k05-956329-15m-20261128.cache")
    lines = p.read_text().splitlines(keepends=True)
    out = []
    for line in lines:
        if line.startswith("s5verdict") and "1152921504624672770,68719476736" in line:
            parts = line.rstrip("\n").split(",")
            assert parts[4] == "1", line
            parts[4] = "2"
            line = ",".join(parts) + "\n"
        out.append(line)
    p.write_text("".join(out))


def t2(root: Path) -> None:
    # BASE closure byte-tamper
    p = root / ("research/experiments/n11-k04-941211-15m-adoption-reaudit-20261128/"
                "reaudit/output/closure-classes.csv")
    text = p.read_text()
    p.write_text(text[:-2] + "X\n" if text.endswith("\n") else text + "X")


def t3(root: Path) -> None:
    # adoption-manifest byte-tamper (valid-looking: flip nodes count)
    p = root / ("research/experiments/n11-k05-956329-15m-adoption-20261128/"
                "adoption-manifest.json")
    text = p.read_text()
    assert '"nodes": 10959413' in text
    p.write_text(text.replace('"nodes": 10959413', '"nodes": 10959414'))


def t4(root: Path) -> None:
    # SCEN worklist row deletion (delete one membership row)
    p = root / ("research/experiments/n11-k05-956329-15m-adoption-reaudit-20261128/"
                "reaudit/output/probe-worklist.csv")
    lines = p.read_text().splitlines(keepends=True)
    assert len(lines) > 100
    del lines[50]
    p.write_text("".join(lines))


if __name__ == "__main__":
    for name, tamper in (("MT1-scen-verdict-flip", t1),
                         ("MT2-base-closure-tamper", t2),
                         ("MT3-manifest-tamper", t3),
                         ("MT4-worklist-row-delete", t4)):
        run_case(name, tamper)
    clean_control()
    print("BATTERY COMPLETE: 4/4 fail-closed + clean control PASS")
