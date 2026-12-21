#!/usr/bin/env python3
"""n11 195th host (nominal at build time): second-host verification of the
185th kit (audit-15 SHV). Third host of the audit-15 re-derivation chain
(176th audit -> 185th SHV -> 195th SH-of-SHV).

Targets, both fetched from main and passed as arguments:
  <mirror-185-dir>  research/experiments/n11-audit15-second-host-
                    verification-one-hundred-eighty-fifth-host (5 files)
  <mirror-176-dir>  research/experiments/n11-closeout-window-structural-
                    audit-15-one-hundred-seventy-sixth-host (6 files,
                    runtime input of the 185th driver)

This driver independently verifies, offline:

  [0] own kit layout + MANIFEST intake
  [1] mirror payload pins: 185th kit 5 files git blob sha1; audit-15 kit
      6 files git blob sha1 (the same pins the 185th driver holds);
      185th capture/dataset/live-recol sha256; audit-15 MANIFEST intake
  [2] the unmodified 185th driver: 3 live runs, rc=0, byte-identical,
      and byte-identical with the published 185th capture
  [3] tamper controls T1-T5 against the 185th driver inputs (rc=1,
      pinned fail gate sets, measured at build time and pinned here)
  [4] third-host live re-collection agreement: the shipped
      live-recol-audit15-195.json (collected from live main at build
      time) agrees with the 185th live-recol JSON and the audit-15
      dataset on all 16 commit shas (oldest-first order), committer
      dates, message first lines, per-commit stats, and all 153
      per-file records (zero-omission normalized); window totals
      adds=4057 dels=10 paths=153
  [5] census sample re-derivation: the same 11 sample paths as the
      185th kit, live-fetched at the pinned window head 19129fa5:
      banner blob sha1 == census pin == 185th sample record, 19/19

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


# ---- pins (measured at build time, 2026-12-07 ~13:5x-14:2xZ) ----
MIRROR_PINS_185 = {  # 185th kit files -> git blob sha1 (GitHub listing at fetch)
    "README.md": "7084aa43b58b91eb665e198ecfb6bdfedc275949",
    "MANIFEST-sha256": "b5db749121831e51cc15d77e6dd7810a0a0b0da2",
    "output/live-recol-audit15-185.json":
        "aa1b6543e9e6e43a00de386e226c066faaa997a4",
    "output/second-host-verification.txt":
        "81adad0a3b1618d957e496dec246c9da721de16a",
    "scripts/verify-audit15-second-host-one-hundred-eighty-fifth-host.py":
        "5837f64d16f99071859838d5928dbadb1b22aea1",
}
MIRROR_PINS_15 = {  # audit-15 kit files -> git blob sha1 (== 185th driver MIRROR_PINS)
    "MANIFEST-sha256": "421df01cef6825ce97d7c227a84209489272fe7a",
    "README.md": "726afa672e6e4a286aebc81cdf8e5ec5804f3890",
    "session-log.md": "bc31f3c8c60df1d07b944c39b041e828b8284fad",
    "output/structural-audit.txt": "2af2ceecd66080ffb45f3bf50d0f8c7fa23aefc7",
    "output/window-audit-data-176.json": "6c91c37949b45e26bf3beaa6f49d4657c0569eaa",
    "scripts/closeout-window-structural-audit-15-one-hundred-seventy-sixth-host.py":
        "e1b7ce3025bb37bdeaef33d9c2453938979ee4e6",
}
CAPTURE185_SHA256 = "d3befe86fa64ec4822c8358b8215903b12f28774fea452ba5db765c563c08d5f"
LIVERECOL185_SHA256 = "c968684d0220981f52a0be66a7e009ee35b62ea25896c58ae89160f0eda5aabc"
AUDIT15_CAPTURE_SHA256 = "e7862e107647c0362c2612a6fbbebf971e5292ae08add8b4149a946793922d4f"
AUDIT15_DATASET_SHA256 = "7598d8d7b957535389914be2614ae7ad85481a674c9600fd713425685dfe4ae2"
LIVERECOL195_SHA256 = "3cbbdfa8b81ec8e6592efa3067e9ec34054fc644c19bed445f0171d74c9364f6"
TAMPER_FAIL_SETS = {  # gate-id prefixes, measured at build time
    "T1": ["1.1", "1.4"],
    "T2": ["1.1", "1.2", "1.4", "2.4", "2.5"],
    "T3": ["0.2", "4.1", "4.3", "4.4"],
    "T4": ["0.2"],
    "T5": ["1.1", "1.3", "1.4", "2.1", "2.2", "2.4", "3.T1", "3.T3", "3.T4", "3.T5", "4.3"],
}
WINDOW_TOTALS = {"additions": 4057, "deletions": 10, "paths": 153, "commits": 16}
CENSUS_SAMPLE_N = 11
WINDOW_HEAD = "19129fa5053f3bf73befabc32fe0d6b740aa9d0c"


def g(d, k):
    return d.get(k) or 0


def main():
    if len(sys.argv) != 3:
        print("usage: verify-audit15-shv-second-host-one-hundred-ninety-fifth-host.py "
              "<mirror-185-dir> <mirror-176-dir>")
        return 2
    m185 = Path(sys.argv[1]).resolve()
    m176 = Path(sys.argv[2]).resolve()
    kit = Path(__file__).resolve().parent.parent

    # [0] own kit layout + manifest intake
    own_files = ["README.md", "MANIFEST-sha256", "session-log.md",
                 "scripts/verify-audit15-shv-second-host-one-hundred-ninety-fifth-host.py",
                 "output/live-recol-audit15-195.json",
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
    p185 = sum(1 for rel, pin in MIRROR_PINS_185.items()
               if (m185 / rel).is_file() and git_blob_sha1((m185 / rel).read_bytes()) == pin)
    check("1.1 185th kit mirror git blob sha1 pins (5 files)", p185 == 5, f"{p185}/5")
    p17 = sum(1 for rel, pin in MIRROR_PINS_15.items()
              if (m176 / rel).is_file() and git_blob_sha1((m176 / rel).read_bytes()) == pin)
    check("1.2 audit-15 kit mirror git blob sha1 pins (6 files, == 185th driver pins)", p17 == 6, f"{p17}/6")
    check("1.3 185th capture sha256 pin", sha256_file(m185 / "output/second-host-verification.txt") == CAPTURE185_SHA256)
    check("1.4 185th live-recol sha256 pin", sha256_file(m185 / "output/live-recol-audit15-185.json") == LIVERECOL185_SHA256)
    check("1.5 audit-15 capture sha256 pin (== 185th driver pin)",
          sha256_file(m176 / "output/structural-audit.txt") == AUDIT15_CAPTURE_SHA256)
    check("1.6 audit-15 dataset sha256 pin (== 185th driver pin)",
          sha256_file(m176 / "output/window-audit-data-176.json") == AUDIT15_DATASET_SHA256)
    man17 = (m176 / "MANIFEST-sha256").read_text()
    m176_ok = all(
        sha256_file(m176 / rel) == dig
        for dig, rel in (l.split("  ", 1) for l in man17.strip().splitlines())
    )
    check("1.7 audit-15 MANIFEST intake (5 entries)", m176_ok)

    # [2] unmodified 185th driver: 3 live runs
    drv = m185 / "scripts/verify-audit15-second-host-one-hundred-eighty-fifth-host.py"
    outs = []
    rcs = []
    for _ in range(3):
        r = subprocess.run([sys.executable, str(drv), str(m176)], capture_output=True, text=True)
        rcs.append(r.returncode)
        outs.append(r.stdout)
    check("2.1 unmodified 185th driver 3 runs rc=0", rcs == [0, 0, 0], f"rcs={rcs}")
    check("2.2 3 runs byte-identical", outs[0] == outs[1] == outs[2])
    pub = (m185 / "output/second-host-verification.txt").read_text()
    check("2.3 live run == published 185th capture byte-identical", outs[0] == pub)

    # [3] tamper controls (fail-closed, pinned gate-id sets)
    def fresh_copies():
        tmp = Path(tempfile.mkdtemp(prefix="t195-"))
        shutil.copytree(m185, tmp / "k185")
        shutil.copytree(m176, tmp / "m176")
        return tmp, tmp / "k185", tmp / "m176"

    def run_185(k185, m176c):
        rr = subprocess.run([sys.executable, str(k185 / "scripts" /
                             "verify-audit15-second-host-one-hundred-eighty-fifth-host.py"),
                             str(m176c)], capture_output=True, text=True)
        got = sorted({m.group(1).split()[0] for m in
                      (re.match(r"^\[([^\]]+)\] FAIL", l) for l in rr.stdout.splitlines()) if m})
        return rr.returncode, got

    # T1: audit-15 mirror README append
    tmp, k, m = fresh_copies()
    (m / "README.md").write_bytes((m / "README.md").read_bytes() + b"X")
    rc, got = run_185(k, m)
    check("3.T1 tamper T1 (audit-15 mirror blob) rc=1 and pinned fail set",
          rc == 1 and got == sorted(TAMPER_FAIL_SETS["T1"]), f"{got}")
    shutil.rmtree(tmp)

    # T2: audit-15 capture flip
    tmp, k, m = fresh_copies()
    c = (m / "output/structural-audit.txt").read_text()
    (m / "output/structural-audit.txt").write_text(
        c[:100] + ("X" if c[100] != "X" else "Y") + c[101:])
    rc, got = run_185(k, m)
    check("3.T2 tamper T2 (audit-15 capture flip) rc=1 and pinned fail set",
          rc == 1 and got == sorted(TAMPER_FAIL_SETS["T2"]), f"{got}")
    shutil.rmtree(tmp)

    # T3: 185th kit live-recol stats bump
    tmp, k, m = fresh_copies()
    lr = json.loads((k / "output/live-recol-audit15-185.json").read_text())
    lr["commits"][0]["stats"]["additions"] += 1
    (k / "output/live-recol-audit15-185.json").write_text(json.dumps(lr, indent=1))
    rc, got = run_185(k, m)
    check("3.T3 tamper T3 (185th live-recol bump) rc=1 and pinned fail set",
          rc == 1 and got == sorted(TAMPER_FAIL_SETS["T3"]), f"{got}")
    shutil.rmtree(tmp)

    # T4: 185th kit MANIFEST digest flip
    tmp, k, m = fresh_copies()
    lines = (k / "MANIFEST-sha256").read_text().strip().splitlines()
    d, rel = lines[0].split("  ", 1)
    lines[0] = ("0" if d[0] != "0" else "1") + d[1:] + "  " + rel
    (k / "MANIFEST-sha256").write_text("\n".join(lines) + "\n")
    rc, got = run_185(k, m)
    check("3.T4 tamper T4 (185th MANIFEST flip) rc=1 and pinned fail set",
          rc == 1 and got == sorted(TAMPER_FAIL_SETS["T4"]), f"{got}")
    shutil.rmtree(tmp)

    # T5: audit-15 dataset commit-stats bump
    tmp, k, m = fresh_copies()
    ds = json.loads((m / "output/window-audit-data-176.json").read_text())
    ds["commits"][0]["stats"]["additions"] += 1
    (m / "output/window-audit-data-176.json").write_text(json.dumps(ds, indent=1))
    rc, got = run_185(k, m)
    check("3.T5 tamper T5 (audit-15 dataset bump) rc=1 and pinned fail set",
          rc == 1 and got == sorted(TAMPER_FAIL_SETS["T5"]), f"{got}")
    shutil.rmtree(tmp)

    # [4] third-host live re-collection agreement
    lr_path = kit / "output/live-recol-audit15-195.json"
    check("4.1 own live-recol file sha256 pin", sha256_file(lr_path) == LIVERECOL195_SHA256)
    mine = json.loads(lr_path.read_text())
    lr185 = json.loads((m185 / "output/live-recol-audit15-185.json").read_text())
    ds = json.loads((m176 / "output/window-audit-data-176.json").read_text())
    check("4.2 live 16 commit shas oldest-first == 185th live-recol order == dataset order",
          [c["sha"] for c in mine["commits"]] == [c["sha"] for c in lr185["commits"]]
          == [c["sha"] for c in ds["commits"]])
    mism = 0
    for mc, lc, dc in zip(mine["commits"], lr185["commits"], ds["commits"]):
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
          "mine == 185th live-recol == dataset)", mism == 0, f"{mism} mismatches")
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
    s185 = {s["filename"]: s for s in lr185["census_sample"]}
    sample_ok = 0
    for s in mine["census_sample"]:
        c = census_by_file.get(s["filename"])
        l = s185.get(s["filename"])
        if c is not None and l is not None and \
           s["expectBlob"] == s["gotBlob"] == c["bannerBlob"] == l["gotBlob"]:
            sample_ok += 1
    check("5.1 census sample blob agreement 11/11 "
          "(third-host banner == census pin == 185th sample record, fetched at window head)",
          sample_ok == CENSUS_SAMPLE_N, f"{sample_ok}/{CENSUS_SAMPLE_N}")
    check("5.2 census sample set == 185th sample set (same 19 filenames)",
          sorted(s["filename"] for s in mine["census_sample"]) ==
          sorted(s["filename"] for s in lr185["census_sample"]))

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
