#!/usr/bin/env python3
"""n11 192nd host (nominal at build time): second-host verification of the
183rd kit (audit-17 SHV). Third host of the audit-17 re-derivation chain
(182nd audit -> 183rd SHV -> 192nd SH-of-SHV).

Targets, both fetched from main and passed as arguments:
  <mirror-183-dir>  research/experiments/n11-audit17-second-host-
                    verification-one-hundred-eighty-third-host (5 files)
  <mirror-182-dir>  research/experiments/n11-closeout-window-structural-
                    audit-17-one-hundred-eighty-second-host (6 files,
                    runtime input of the 183rd driver)

This driver independently verifies, offline:

  [0] own kit layout + MANIFEST intake
  [1] mirror payload pins: 183rd kit 5 files git blob sha1; audit-17 kit
      6 files git blob sha1 (the same pins the 183rd driver holds);
      183rd capture/dataset/live-recol sha256; audit-17 MANIFEST intake
  [2] the unmodified 183rd driver: 3 live runs, rc=0, byte-identical,
      and byte-identical with the published 183rd capture
  [3] tamper controls T1-T5 against the 183rd driver inputs (rc=1,
      pinned fail gate sets, measured at build time and pinned here)
  [4] third-host live re-collection agreement: the shipped
      live-recol-audit17-192.json (collected from live main at build
      time) agrees with the 183rd live-recol JSON and the audit-17
      dataset on all 20 commit shas (oldest-first order), committer
      dates, message first lines, per-commit stats, and all 199
      per-file records (zero-omission normalized); window totals
      adds=10800 dels=24 paths=199
  [5] census sample re-derivation: the same 19 sample paths as the
      183rd kit, live-fetched at the pinned window head 2a6e821a:
      banner blob sha1 == census pin == 183rd sample record, 19/19

Audit-only. No network access is performed by this driver. No
game-theoretic measurement. Verdicts are NOT consumed; the standard
11x11 empty board remains UNKNOWN.
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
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


# ---- pins (measured at build time, 2026-12-07 ~13:2x-13:5xZ) ----
MIRROR_PINS_183 = {  # 183rd kit files -> git blob sha1 (GitHub listing at fetch)
    "README.md": "b3f1273a831f824c86de59215fc856e11185524c",
    "MANIFEST-sha256": "927078a70e0a87615d64f1ffa0f56fd7451aa769",
    "output/live-recol-audit17-183.json":
        "59eb9a7d94d70bc2af9354666628c3acbed11097",
    "output/second-host-verification.txt":
        "9d63bdfd12cf3e3c6bd3c05498b9ce06979e6f7b",
    "scripts/verify-audit17-second-host-one-hundred-eighty-third-host.py":
        "adf8377410bf0d99b6f45b8ff234ca08612c731c",
}
MIRROR_PINS_17 = {  # audit-17 kit files -> git blob sha1 (== 183rd driver MIRROR_PINS)
    "MANIFEST-sha256": "679767645feaf08b1d292052a51521174cd591b7",
    "README.md": "b2a18e51c4e39ef369fa4094c04d7338fb3f4f59",
    "session-log.md": "a30e6ed40f1cd190206ff63bf4f3a7051cc31c8f",
    "output/structural-audit.txt": "443d193520f6e03c7e2667f766c9c528b63910d7",
    "output/window-audit-data-182.json": "cab4b09310e9b074bce6efcd18693d15823e683f",
    "scripts/closeout-window-structural-audit-17-one-hundred-eighty-second-host.py":
        "e5251884d44599089225c94fcc7bbe60d42d8998",
}
CAPTURE183_SHA256 = "6ae33492217926eb0a966d3610003e9ef88ab3bb773f31248d6ea71be410c620"
LIVERECOL183_SHA256 = "f34e5d653804e07132b187d2429f01d7bba0195c48f25c88d1fe926c129b0c4e"
AUDIT17_CAPTURE_SHA256 = "0fbef688dfbe38a3e4f23bca9038e08c05c9d73c62dd010ec144a8e8233d9fb7"
AUDIT17_DATASET_SHA256 = "c692219377b67efc825bf11a5341d95ab59a8b10b5199470498a1cad5661748e"
LIVERECOL192_SHA256 = "a035bdf26f0445a1411498744815d8d7de48636eb81665644767857c813ff594"
TAMPER_FAIL_SETS = {  # gate-id prefixes, measured at build time
    "T1": ["1.1", "1.4"],
    "T2": ["1.1", "1.2", "1.4", "2.4", "2.5"],
    "T3": ["0.2", "4.1", "4.3", "4.4"],
    "T4": ["0.2"],
    "T5": ["1.1", "1.3", "1.4", "2.1", "2.2", "2.4", "3.T1", "3.T3", "3.T4", "3.T5", "4.3"],
}
WINDOW_TOTALS = {"additions": 10800, "deletions": 24, "paths": 199, "commits": 20}
CENSUS_SAMPLE_N = 19
WINDOW_HEAD = "2a6e821a4151d27848baa3327fcfc044ada0765b"


def g(d, k):
    return d.get(k) or 0


def main():
    if len(sys.argv) != 3:
        print("usage: verify-audit17-shv-second-host-one-hundred-ninety-second-host.py "
              "<mirror-183-dir> <mirror-182-dir>")
        return 2
    m183 = Path(sys.argv[1]).resolve()
    m17 = Path(sys.argv[2]).resolve()
    kit = Path(__file__).resolve().parent.parent

    # [0] own kit layout + manifest intake
    own_files = ["README.md", "MANIFEST-sha256", "session-log.md",
                 "scripts/verify-audit17-shv-second-host-one-hundred-ninety-second-host.py",
                 "output/live-recol-audit17-192.json",
                 "output/shv-shv-verification.txt"]
    check("0.1 own kit layout", all((kit / f).is_file() for f in own_files),
          "6 files expected at kit layout")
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
    p183 = sum(1 for rel, pin in MIRROR_PINS_183.items()
               if (m183 / rel).is_file() and git_blob_sha1((m183 / rel).read_bytes()) == pin)
    check("1.1 183rd kit mirror git blob sha1 pins (5 files)", p183 == 5, f"{p183}/5")
    p17 = sum(1 for rel, pin in MIRROR_PINS_17.items()
              if (m17 / rel).is_file() and git_blob_sha1((m17 / rel).read_bytes()) == pin)
    check("1.2 audit-17 kit mirror git blob sha1 pins (6 files, == 183rd driver pins)", p17 == 6, f"{p17}/6")
    check("1.3 183rd capture sha256 pin", sha256_file(m183 / "output/second-host-verification.txt") == CAPTURE183_SHA256)
    check("1.4 183rd live-recol sha256 pin", sha256_file(m183 / "output/live-recol-audit17-183.json") == LIVERECOL183_SHA256)
    check("1.5 audit-17 capture sha256 pin (== 183rd driver pin)",
          sha256_file(m17 / "output/structural-audit.txt") == AUDIT17_CAPTURE_SHA256)
    check("1.6 audit-17 dataset sha256 pin (== 183rd driver pin)",
          sha256_file(m17 / "output/window-audit-data-182.json") == AUDIT17_DATASET_SHA256)
    man17 = (m17 / "MANIFEST-sha256").read_text()
    m17_ok = all(
        sha256_file(m17 / rel) == dig
        for dig, rel in (l.split("  ", 1) for l in man17.strip().splitlines())
    )
    check("1.7 audit-17 MANIFEST intake (5 entries)", m17_ok)

    # [2] unmodified 183rd driver: 3 live runs
    drv = m183 / "scripts/verify-audit17-second-host-one-hundred-eighty-third-host.py"
    outs = []
    rcs = []
    for _ in range(3):
        r = subprocess.run([sys.executable, str(drv), str(m17)], capture_output=True, text=True)
        rcs.append(r.returncode)
        outs.append(r.stdout)
    check("2.1 unmodified 183rd driver 3 runs rc=0", rcs == [0, 0, 0], f"rcs={rcs}")
    check("2.2 3 runs byte-identical", outs[0] == outs[1] == outs[2])
    pub = (m183 / "output/second-host-verification.txt").read_text()
    check("2.3 live run == published 183rd capture byte-identical", outs[0] == pub)

    # [3] tamper controls (fail-closed, pinned gate-id sets)
    def fresh_copies():
        tmp = Path(tempfile.mkdtemp(prefix="t192-"))
        shutil.copytree(m183, tmp / "k183")
        shutil.copytree(m17, tmp / "m17")
        return tmp, tmp / "k183", tmp / "m17"

    def run_183(k183, m17c):
        rr = subprocess.run([sys.executable, str(k183 / "scripts" /
                             "verify-audit17-second-host-one-hundred-eighty-third-host.py"),
                             str(m17c)], capture_output=True, text=True)
        got = sorted({m.group(1).split()[0] for m in
                      (re.match(r"^\[([^\]]+)\] FAIL", l) for l in rr.stdout.splitlines()) if m})
        return rr.returncode, got

    # T1: audit-17 mirror README append
    tmp, k, m = fresh_copies()
    (m / "README.md").write_bytes((m / "README.md").read_bytes() + b"X")
    rc, got = run_183(k, m)
    check("3.T1 tamper T1 (audit-17 mirror blob) rc=1 and pinned fail set",
          rc == 1 and got == sorted(TAMPER_FAIL_SETS["T1"]), f"{got}")
    shutil.rmtree(tmp)

    # T2: audit-17 capture flip
    tmp, k, m = fresh_copies()
    c = (m / "output/structural-audit.txt").read_text()
    (m / "output/structural-audit.txt").write_text(
        c[:100] + ("X" if c[100] != "X" else "Y") + c[101:])
    rc, got = run_183(k, m)
    check("3.T2 tamper T2 (audit-17 capture flip) rc=1 and pinned fail set",
          rc == 1 and got == sorted(TAMPER_FAIL_SETS["T2"]), f"{got}")
    shutil.rmtree(tmp)

    # T3: 183rd kit live-recol stats bump
    tmp, k, m = fresh_copies()
    lr = json.loads((k / "output/live-recol-audit17-183.json").read_text())
    lr["commits"][0]["stats"]["additions"] += 1
    (k / "output/live-recol-audit17-183.json").write_text(json.dumps(lr, indent=1))
    rc, got = run_183(k, m)
    check("3.T3 tamper T3 (183rd live-recol bump) rc=1 and pinned fail set",
          rc == 1 and got == sorted(TAMPER_FAIL_SETS["T3"]), f"{got}")
    shutil.rmtree(tmp)

    # T4: 183rd kit MANIFEST digest flip
    tmp, k, m = fresh_copies()
    lines = (k / "MANIFEST-sha256").read_text().strip().splitlines()
    d, rel = lines[0].split("  ", 1)
    lines[0] = ("0" if d[0] != "0" else "1") + d[1:] + "  " + rel
    (k / "MANIFEST-sha256").write_text("\n".join(lines) + "\n")
    rc, got = run_183(k, m)
    check("3.T4 tamper T4 (183rd MANIFEST flip) rc=1 and pinned fail set",
          rc == 1 and got == sorted(TAMPER_FAIL_SETS["T4"]), f"{got}")
    shutil.rmtree(tmp)

    # T5: audit-17 dataset commit-stats bump
    tmp, k, m = fresh_copies()
    ds = json.loads((m / "output/window-audit-data-182.json").read_text())
    ds["commits"][0]["stats"]["additions"] += 1
    (m / "output/window-audit-data-182.json").write_text(json.dumps(ds, indent=1))
    rc, got = run_183(k, m)
    check("3.T5 tamper T5 (audit-17 dataset bump) rc=1 and pinned fail set",
          rc == 1 and got == sorted(TAMPER_FAIL_SETS["T5"]), f"{got}")
    shutil.rmtree(tmp)

    # [4] third-host live re-collection agreement
    lr_path = kit / "output/live-recol-audit17-192.json"
    check("4.1 own live-recol file sha256 pin", sha256_file(lr_path) == LIVERECOL192_SHA256)
    mine = json.loads(lr_path.read_text())
    lr183 = json.loads((m183 / "output/live-recol-audit17-183.json").read_text())
    ds = json.loads((m17 / "output/window-audit-data-182.json").read_text())
    check("4.2 live 20 commit shas oldest-first == 183rd live-recol order == dataset order",
          [c["sha"] for c in mine["commits"]] == [c["sha"] for c in lr183["commits"]]
          == [c["sha"] for c in ds["commits"]])
    mism = 0
    for mc, lc, dc in zip(mine["commits"], lr183["commits"], ds["commits"]):
        if not (mc["sha"] == lc["sha"] == dc["sha"]):
            mism += 1
            continue
        if mc["date"] != lc["date"] or mc["date"] != dc["date"]:
            mism += 1
            continue
        if mc["msg"] != lc["msg"] or mc["msg"] != dc["message_first_line"]:
            mism += 1
            continue
        if g(mc["stats"], "additions") != g(lc["stats"], "additions") \
           or g(mc["stats"], "additions") != dc["stats"]["additions"] \
           or g(mc["stats"], "deletions") != g(lc["stats"], "deletions") \
           or g(mc["stats"], "deletions") != g(dc["stats"], "deletions"):
            mism += 1
            continue
        if not (len(mc["files"]) == len(lc["files"]) == len(dc["files"])):
            mism += 1
            continue
        mf = {f["filename"]: f for f in mc["files"]}
        lf = {f["filename"]: f for f in lc["files"]}
        df = {f["filename"]: f for f in dc["files"]}
        if not (set(mf) == set(lf) == set(df)):
            mism += 1
            continue
        for fn in mf:
            M, L, D = mf[fn], lf[fn], df[fn]
            if not (M["status"] == L["status"] == D["status"]
                    and g(M, "additions") == g(L, "additions") == g(D, "additions")
                    and g(M, "deletions") == g(L, "deletions") == g(D, "deletions")):
                mism += 1
                break
    check("4.3 third-host per-commit agreement (dates/messages/stats/199 file records, "
          "mine == 183rd live-recol == dataset)", mism == 0, f"{mism} mismatches")
    la = sum(g(c["stats"], "additions") for c in mine["commits"])
    ld = sum(g(c["stats"], "deletions") for c in mine["commits"])
    lp = sum(len(c["files"]) for c in mine["commits"])
    check("4.4 live window totals (third host)",
          (la, ld, lp, len(mine["commits"])) ==
          (WINDOW_TOTALS["additions"], WINDOW_TOTALS["deletions"],
           WINDOW_TOTALS["paths"], WINDOW_TOTALS["commits"]),
          f"adds={la} dels={ld} paths={lp}")

    # [5] census sample re-derivation (cross-host)
    census_by_file = {}
    for r in ds["census"]:
        census_by_file[r["filename"]] = r  # last (latest) instance wins
    s183 = {s["filename"]: s for s in lr183["census_sample"]}
    sample_ok = 0
    for s in mine["census_sample"]:
        c = census_by_file.get(s["filename"])
        l = s183.get(s["filename"])
        if c is not None and l is not None and \
           s["expectBlob"] == s["gotBlob"] == c["bannerBlob"] == l["gotBlob"]:
            sample_ok += 1
    check("5.1 census sample blob agreement 19/19 "
          "(third-host banner == census pin == 183rd sample record, fetched at window head)",
          sample_ok == CENSUS_SAMPLE_N, f"{sample_ok}/{CENSUS_SAMPLE_N}")
    check("5.2 census sample set == 183rd sample set (same 19 filenames)",
          sorted(s["filename"] for s in mine["census_sample"]) ==
          sorted(s["filename"] for s in lr183["census_sample"]))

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
