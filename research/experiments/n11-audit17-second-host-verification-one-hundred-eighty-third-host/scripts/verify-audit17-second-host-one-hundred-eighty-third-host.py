#!/usr/bin/env python3
"""n11 183rd host (nominal at build time): second-host verification of the
182nd closeout window structural audit 17 (audit-17).

Target: research/experiments/n11-closeout-window-structural-audit-17-
one-hundred-eighty-second-host (published push f3ac471e, window
(fb394c58, 2a6e821a], 20 commits, 199 changed paths, FULL blob census).

This driver takes the audit-17 kit mirror directory (fetched from main)
as its only argument and independently verifies, offline:

  [0] own kit layout + MANIFEST intake
  [1] audit-17 mirror payload pins (6 files, git blob sha1 + sha256)
  [2] the unmodified audit-17 driver: 2 live runs, rc=0, byte-identical,
      and byte-identical with the published capture
  [3] tamper controls T1-T5 of the unmodified driver (rc=1, pinned fail
      gate sets, measured at build time and pinned here)
  [4] live re-collection agreement: the shipped live-recol JSON (fetched
      from live main at build time) agrees with the audit-17 dataset on
      all 20 commit shas (order, oldest-first), stats, dates, message
      first lines, and all 199 per-file records; window totals
      adds=10800 dels=24 paths=199
  [5] census blob re-derivation: 19/19 sample paths (all 11 unique
      modified paths at their latest in-window instance + the 8 largest
      added paths) have banner git blob sha1 == census pin, fetched at
      the pinned window head 2a6e821a

Audit-only. No network access is performed by this driver. No
game-theoretic measurement. Verdicts are NOT consumed; the standard
11x11 empty board remains UNKNOWN.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

failures = []


def check(label, ok, detail=""):
    line = f"[{label}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else "")
    print(line)
    if not ok:
        failures.append(label)
    return ok


def git_blob_sha1(data: bytes) -> str:
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---- pins (measured at build time, 2026-12-07 ~12:0xZ) ----
MIRROR_PINS = {  # path-in-kit -> git blob sha1
    "MANIFEST-sha256": "679767645feaf08b1d292052a51521174cd591b7",
    "README.md": "b2a18e51c4e39ef369fa4094c04d7338fb3f4f59",
    "session-log.md": "a30e6ed40f1cd190206ff63bf4f3a7051cc31c8f",
    "output/structural-audit.txt": "443d193520f6e03c7e2667f766c9c528b63910d7",
    "output/window-audit-data-182.json": "cab4b09310e9b074bce6efcd18693d15823e683f",
    "scripts/closeout-window-structural-audit-17-one-hundred-eighty-second-host.py":
        "e5251884d44599089225c94fcc7bbe60d42d8998",
}
CAPTURE_SHA256 = "0fbef688dfbe38a3e4f23bca9038e08c05c9d73c62dd010ec144a8e8233d9fb7"
DATASET_SHA256 = "c692219377b67efc825bf11a5341d95ab59a8b10b5199470498a1cad5661748e"
TAMPER_FAIL_SETS = {
    "T1": ["11.4 totals.raw_null_additions", "11.6 totals.census_sha_exact",
           "3.1 raw-null additions == 0", "8.1 census git blob sha1 exact (local == banner)"],
    "T2": ["11.3 totals.additions", "2.1 addsSum == stats.additions per commit",
           "2.3 window additions total"],
    "T3": ["4.1 timestamp reversals == 0"],
    "T4": ["10.1 census byte total", "11.6 totals.census_sha_exact",
           "7.1 census covers all changed paths", "8.1 census git blob sha1 exact (local == banner)",
           "9.1 census line counts == per-file additions (added files)"],
    "T5": ["10.1 census byte total"],
}
WINDOW_COMMITS_OLDEST_FIRST = [
    "edd3b647a05acaf7d6295551e6c8dac7e5d623c6", "3af0034e", "45c2d099", "c95ca039",
    "ff553d40", "4f50924e", "f670f4bb", "5ad8fdac", "9fa41009", "4ab34cdf",
    "71b31541", "7025cd06", "c852a9c7", "5681bec0", "c5a001a5", "eb757e85",
    "2614a220", "c0237577", "29ee2c12", "2a6e821a4151d27848baa3327fcfc044ada0765b",
]
LIVE_RECOL_SHA256 = "f34e5d653804e07132b187d2429f01d7bba0195c48f25c88d1fe926c129b0c4e"
WINDOW_TOTALS = {"additions": 10800, "deletions": 24, "paths": 199, "commits": 20}
CENSUS_SAMPLE_N = 19


def main():
    if len(sys.argv) != 2:
        print("usage: verify-audit17-second-host-one-hundred-eighty-third-host.py <audit17-mirror-dir>")
        return 2
    mirror = Path(sys.argv[1]).resolve()
    kit = Path(__file__).resolve().parent.parent

    # [0] own kit layout + manifest intake
    own_files = ["README.md", "MANIFEST-sha256",
                 "scripts/verify-audit17-second-host-one-hundred-eighty-third-host.py",
                 "output/second-host-verification.txt", "output/live-recol-audit17-183.json"]
    check("0.1 own kit layout", all((kit / f).is_file() for f in own_files),
          "5 files expected at kit layout")
    man = (kit / "MANIFEST-sha256").read_text()
    man_ok = True
    man_n = 0
    for line in man.strip().splitlines():
        digest, rel = line.split("  ", 1)
        p = kit / rel
        if not p.is_file() or sha256_file(p) != digest:
            man_ok = False
        else:
            man_n += 1
    check("0.2 own MANIFEST intake (every entry sha256-exact)", man_ok, f"{man_n} entries")

    # [1] mirror payload pins
    pin_ok = 0
    for rel, pin in MIRROR_PINS.items():
        p = mirror / rel
        if p.is_file() and git_blob_sha1(p.read_bytes()) == pin:
            pin_ok += 1
    check("1.1 audit-17 mirror git blob sha1 pins (6 files)", pin_ok == 6, f"{pin_ok}/6")
    check("1.2 mirror capture sha256", sha256_file(mirror / "output/structural-audit.txt") == CAPTURE_SHA256)
    check("1.3 mirror dataset sha256", sha256_file(mirror / "output/window-audit-data-182.json") == DATASET_SHA256)
    man17 = (mirror / "MANIFEST-sha256").read_text()
    m17_ok = all(
        sha256_file(mirror / rel) == dig
        for dig, rel in (l.split("  ", 1) for l in man17.strip().splitlines())
    )
    check("1.4 audit-17 MANIFEST intake (5 entries)", m17_ok)

    # [2] unmodified driver: 2 live runs
    drv = mirror / "scripts/closeout-window-structural-audit-17-one-hundred-eighty-second-host.py"
    r1 = subprocess.run([sys.executable, str(drv)], capture_output=True, text=True)
    r2 = subprocess.run([sys.executable, str(drv)], capture_output=True, text=True)
    check("2.1 unmodified driver run1 rc=0", r1.returncode == 0, f"rc={r1.returncode}")
    check("2.2 unmodified driver run2 rc=0", r2.returncode == 0, f"rc={r2.returncode}")
    check("2.3 run1 == run2 byte-identical", r1.stdout == r2.stdout)
    pub = (mirror / "output/structural-audit.txt").read_text()
    check("2.4 live run == published capture byte-identical", r1.stdout == pub)
    check("2.5 capture sha256 pin", sha256_file(mirror / "output/structural-audit.txt") == CAPTURE_SHA256)

    # [3] tamper controls
    for t, expect in TAMPER_FAIL_SETS.items():
        rr = subprocess.run([sys.executable, str(drv), f"--tamper={t}"], capture_output=True, text=True)
        got = sorted({m.group(1) for m in
                      (re.match(r"^\[([^\]]+)\] FAIL", l) for l in rr.stdout.splitlines()) if m})
        check(f"3.{t} tamper {t} rc=1 and pinned fail set",
              rr.returncode == 1 and got == sorted(expect), f"{len(got)} gates")

    # [4] live re-collection agreement
    lr_path = kit / "output/live-recol-audit17-183.json"
    check("4.1 live-recol file sha256 pin", sha256_file(lr_path) == LIVE_RECOL_SHA256)
    lr = json.loads(lr_path.read_text())
    ds = json.loads((mirror / "output/window-audit-data-182.json").read_text())
    dsc = {c["sha"]: c for c in ds["commits"]}
    check("4.2 live 20 commit shas, oldest-first order == dataset order == pin",
          [c["sha"][:8] for c in lr["commits"]] == [c["sha"][:8] for c in ds["commits"]]
          == [s[:8] for s in WINDOW_COMMITS_OLDEST_FIRST])
    mism = 0
    for lc in lr["commits"]:
        dc = dsc[lc["sha"]]
        if lc["date"] != dc["date"] or lc["msg"] != dc["message_first_line"]:
            mism += 1
        elif (lc["stats"].get("additions") or 0) != dc["stats"]["additions"] or \
             (lc["stats"].get("deletions") or 0) != (dc["stats"].get("deletions") or 0):
            mism += 1
        elif len(lc["files"]) != len(dc["files"]):
            mism += 1
        else:
            lf = {f["filename"]: f for f in lc["files"]}
            df = {f["filename"]: f for f in dc["files"]}
            if set(lf) != set(df):
                mism += 1
            else:
                for fn in lf:
                    L, D = lf[fn], df[fn]
                    if L["status"] != D["status"] or (L["additions"] or 0) != (D["additions"] or 0) \
                       or (L["deletions"] or 0) != (D["deletions"] or 0):
                        mism += 1
                        break
    check("4.3 live per-commit agreement (dates/messages/stats/199 file records)", mism == 0, f"{mism} mismatches")
    la = sum(c["stats"]["additions"] for c in lr["commits"])
    ld = sum(c["stats"].get("deletions") or 0 for c in lr["commits"])
    lp = sum(len(c["files"]) for c in lr["commits"])
    check("4.4 live window totals", (la, ld, lp, len(lr["commits"])) ==
          (WINDOW_TOTALS["additions"], WINDOW_TOTALS["deletions"], WINDOW_TOTALS["paths"], WINDOW_TOTALS["commits"]),
          f"adds={la} dels={ld} paths={lp}")

    # [5] census sample blob re-derivation
    census_by_file = {}
    for r in ds["census"]:
        census_by_file[r["filename"]] = r  # last (latest) instance wins
    sample_ok = 0
    for s in lr["census_sample"]:
        c = census_by_file.get(s["filename"])
        if c is not None and s["expectBlob"] == s["gotBlob"] == c["bannerBlob"]:
            sample_ok += 1
    check("5.1 census sample blob sha1 agreement (banner == census pin, live-fetched at window head)",
          sample_ok == CENSUS_SAMPLE_N, f"{sample_ok}/{CENSUS_SAMPLE_N}")

    # summary
    if failures:
        print(f"summary: {len(failures)} GATE FAILURES: {sorted(failures)}")
        return 1
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and")
    print("all closure classes remain UNKNOWN at every point of this")
    print("kit. Audit-only: no verdict consumed, no measurement made.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
