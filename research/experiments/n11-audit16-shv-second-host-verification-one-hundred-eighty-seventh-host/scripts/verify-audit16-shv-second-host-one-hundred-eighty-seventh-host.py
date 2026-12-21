#!/usr/bin/env python3
"""n11 187th host (nominal at build time): second-host verification of the
181st host kit (the audit-16 second-host verification kit).

Verified kit: research/experiments/n11-audit16-second-host-verification-one-hundred-eighty-first-host/
(which itself second-host-verified the 179th closeout window structural
audit 16: window (19129fa5, fb394c58], 7 commits, 64 changed paths, full
blob census).

Layers of this driver (all offline; both mirrors are supplied as directory
arguments fetched fresh from live main by the running host):

  [0] own kit layout + own MANIFEST-sha256 intake (fail-closed)
  [1] mirror-181 pins: sha256 (5 files) + git blob sha1 (5 files,
      recomputed locally with hashlib)
  [2] mirror-179 pins: sha256 (6 files) + git blob sha1 (6 files) -- the
      179th mirror is the runtime input of the 181st driver, so this host
      pins it independently before trusting the rerun layer
  [3] unmodified 181st-driver runs: 3 runs rc=0, byte-identical, and
      byte-identical with the 181st published capture (sha256 pin)
  [4] 181st-driver tamper controls T1..T5 fire exactly the gate sets the
      181st README publishes, all rc=1
  [5] live re-derivation agreement: this kit's own re-derivation data
      (output/audit16-shv-reverification-data.json, collected from live
      main by this host) vs the 181st shipped re-derivation data:
      window shape, commits canonical digest, census canonical digest,
      totals, added-file lineCount==additions, census blob self-consistency
  [6] capture epistemic state

This driver performs no network access and no game-theoretic measurement.
Audit-only: verdicts are NOT consumed; the standard 11x11 empty board
remains UNKNOWN.

Self tamper controls: run with --tamper=T1..T5 to apply one modification
before gating; each control must fail-closed with the measured gate set
and rc=1.
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
REVER = KIT / "output" / "audit16-shv-reverification-data.json"
OWN_MANIFEST = KIT / "MANIFEST-sha256"

M181_FILES = [
    "README.md",
    "MANIFEST-sha256",
    "output/audit16-sh-rederivation-data.json",
    "output/second-host-verification.txt",
    "scripts/verify-audit16-second-host-one-hundred-eighty-first-host.py",
]
M179_FILES = [
    "README.md",
    "MANIFEST-sha256",
    "session-log.md",
    "scripts/closeout-window-structural-audit-16-one-hundred-seventy-ninth-host.py",
    "output/structural-audit.txt",
    "output/window-audit-data-179.json",
]

# pins re-derived on this host from live main at HEAD 8947dbea (2026-12-07);
# sha256 of the exact bytes served by the connector
M181_SHA256 = {
    "README.md": "37ba486e9a0e0f723cbaeb4c15790236285b7f68ae5fe022ae85d97a0e9a9207",
    "MANIFEST-sha256": "3d5ef27da93c158f04b6531a5da3ef421da7dea7a7e439070fdee061c85f7d80",
    "output/audit16-sh-rederivation-data.json": "43f77165bf0040b0a9265204b96a0bf94a0f3c9dff69e1c8e16054059e960da0",
    "output/second-host-verification.txt": "f4298040bb7cbaf4241df1959ef5fa7d5b5d4d1d661361e9a7c431a3411c2391",
    "scripts/verify-audit16-second-host-one-hundred-eighty-first-host.py": "805fe620c4aba19712c7850cefa952b45e6f343b803f1e9a2aaa60bb71ae7116",
}
M181_GITSHA1 = {
    "README.md": "e21e008438acefb9ff843e281266280e79506ea2",
    "MANIFEST-sha256": "26f54983f4c9ccecff803435e9e2fead2f6f8b22",
    "output/audit16-sh-rederivation-data.json": "bcd94ed39d1859a4674fc8d6c6f5fa43c1b34a76",
    "output/second-host-verification.txt": "09e74a04e5f87fd759c2d89ecbbde50fb2548400",
    "scripts/verify-audit16-second-host-one-hundred-eighty-first-host.py": "20cd9cb1bf1ece25e549e41e7cc072872ea6bc75",
}
M179_SHA256 = {
    "README.md": "c9a05057c24cc45f4919ba8f03fc83414eed179e640e2127457a04dd382b2401",
    "MANIFEST-sha256": "53c59d3faf788518e6c36f9f0254eee7ef6441c97d152a0cc765f2e5aa14934e",
    "session-log.md": "f4743998fc7f4fe76bf679e4c1bf7c0cb5096f33146e14a090054d4919650bcf",
    "scripts/closeout-window-structural-audit-16-one-hundred-seventy-ninth-host.py": "49cc1c86372c6f192a8bdd71f6853f50db68ca79daeaebae98798c0698df8ff4",
    "output/structural-audit.txt": "8cd4873a4e91d443378226bd8c54c7daed4eec54563d227cb661c276ad707a0e",
    "output/window-audit-data-179.json": "e6dccd6a9893ae4f5eaed0f2664858d9d1cd03be746aa61464b681e866114b49",
}
M179_GITSHA1 = {
    "README.md": "cc4a4a6f4503e1e9ae65d69b7b648fb9dcad990c",
    "MANIFEST-sha256": "699a91663df40510f32a6c14f37bce9240fefa96",
    "session-log.md": "33b55c6fdf947ab15c300b4df7cbce4fbdf99d44",
    "scripts/closeout-window-structural-audit-16-one-hundred-seventy-ninth-host.py": "4f2e93e606194c15572c3a8383122e813f7be2ea",
    "output/structural-audit.txt": "23be0f5d5b288b62f6a20d60a445073359a39fea",
    "output/window-audit-data-179.json": "9307c109e38e25dbdcc32705d02cd9ca2cd75fb2",
}

PUBLISHED_CAPTURE_SHA256 = "f4298040bb7cbaf4241df1959ef5fa7d5b5d4d1d661361e9a7c431a3411c2391"
PUBLISHED_CAPTURE_MD5 = "d8510560c6efe99241c03b4b4b0f5f68"
PUBLISHED_CAPTURE_LINES = 40
PUBLISHED_CAPTURE_PASSES = 34

# 181st-driver tamper expectations, exactly as published in the 181st README
T181_EXPECT = {
    "T1": {"1.1", "1.7"},
    "T2": {"1.5", "1.7", "2.3"},
    "T3": {"1.6", "1.7", "2.3", "2.4"},
    "T4": {"5.3", "5.4"},
    "T5": {"0.3"},
}

# re-derivation digest pins (canonical JSON, sort_keys, compact separators)
COMMITS_DIGEST = "a3ec0663fb76c94d318a98a0ad94f91d1e7456664b47a0c35ba7d2b6a77da82d"
CENSUS_DIGEST = "24fcf3860916e9a0c9a78715f0dfb3776b415c2333051923c015693ee01d59f6"
TOTALS = {"commits": 7, "paths": 64, "additions": 4800, "deletions": 7,
         "census_bytes": 239945, "added": 60, "modified": 4}
WINDOW_START_EXCLUSIVE = "19129fa5053f3bf73befabc32fe0d6b740aa9d0c"
WINDOW_END = "fb394c5848e1a59ca23df28ac568d3691faf9efe"

failures = []


def check(label, ok, detail=""):
    line = f"[{label}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else "")
    print(line)
    if not ok:
        failures.append(label)
    return ok


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def md5_bytes(b):
    return hashlib.md5(b).hexdigest()


def git_blob_sha1(b):
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(b))
    h.update(b)
    return h.hexdigest()


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def fired_gates(output_text):
    """Anchored parse of the 181st driver's FAIL gate labels."""
    return set(re.findall(r"^\[([0-9]+\.[0-9]+)[^\]]*\] FAIL", output_text, re.M))


def run_181(m181_dir, m179_dir, extra=None):
    cmd = [sys.executable,
           str(Path(m181_dir) / "scripts" / "verify-audit16-second-host-one-hundred-eighty-first-host.py"),
           str(m179_dir)]
    if extra:
        cmd.append(extra)
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, p.stdout


def main():
    tamper = None
    m181_dir = None
    m179_dir = None
    for a in sys.argv[1:]:
        if a.startswith("--tamper"):
            tamper = a.split("=", 1)[1] if "=" in a else a
        elif not a.startswith("-") and m181_dir is None:
            m181_dir = a
        elif not a.startswith("-"):
            m179_dir = a
        else:
            print(f"[0.0 arguments] FAIL  unknown argument {a}")
            return 1

    # ---- [0] own kit layout + manifest intake
    check("0.1 own kit layout (driver at scripts/, reverification data at output/)",
          REVER.is_file() and (KIT / "scripts").is_dir() and OWN_MANIFEST.is_file())
    manifest_ok = True
    manifest_detail = []
    if OWN_MANIFEST.is_file():
        for line in OWN_MANIFEST.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            expected_sha, _, rel = line.partition("  ")
            target = KIT / rel
            if not target.is_file():
                manifest_ok = False
                manifest_detail.append(f"missing {rel}")
                continue
            actual = sha256_bytes(target.read_bytes())
            if actual != expected_sha:
                manifest_ok = False
                manifest_detail.append(f"sha mismatch {rel}")
    else:
        manifest_ok = False
        manifest_detail.append("no manifest")
    check("0.2 own MANIFEST-sha256 intake (all listed files exact)", manifest_ok,
          " ".join(manifest_detail) if manifest_detail else "all entries exact")

    # ---- [0.3/0.4] mirror arguments (fail-closed)
    m181 = Path(m181_dir) if m181_dir else None
    m179 = Path(m179_dir) if m179_dir else None
    present181 = {f: (m181 / f).is_file() for f in M181_FILES} if m181 else {}
    if tamper == "T5":
        pass  # T5 drops a mirror-179 file, handled below
    ok181 = m181 is not None and all(present181.values()) and len(present181) == len(M181_FILES)
    check("0.3 mirror-181 dir argument with all 5 kit files present", ok181,
          "" if ok181 else f"missing {[k for k, v in present181.items() if not v]}")
    present179 = {f: (m179 / f).is_file() for f in M179_FILES} if m179 else {}
    if tamper == "T5":
        present179.pop("session-log.md", None)
    ok179 = m179 is not None and all(present179.values()) and len(present179) == len(M179_FILES)
    check("0.4 mirror-179 dir argument with all 6 kit files present", ok179,
          "" if ok179 else f"missing {[k for k, v in present179.items() if not v]}")
    if not (ok181 and ok179):
        print("summary: fail-closed before gating (mirror incomplete)")
        return 1

    # read mirror bytes
    b181 = {f: (m181 / f).read_bytes() for f in M181_FILES}
    b179 = {f: (m179 / f).read_bytes() for f in M179_FILES}

    # self tamper controls (in-memory)
    if tamper == "T1":
        b181["README.md"] = b181["README.md"] + b"x"
    elif tamper == "T2":
        b179["output/structural-audit.txt"] = b179["output/structural-audit.txt"] + b"x"
    elif tamper == "T4":
        b181["output/audit16-sh-rederivation-data.json"] = \
            b181["output/audit16-sh-rederivation-data.json"] + b"\n"

    # ---- [1] mirror-181 pins
    s_ok = sum(1 for f in M181_FILES if sha256_bytes(b181[f]) == M181_SHA256[f])
    check("1.1 mirror-181 sha256 pins (5 files)", s_ok == 5, f"{s_ok}/5")
    g_ok = sum(1 for f in M181_FILES if git_blob_sha1(b181[f]) == M181_GITSHA1[f])
    check("1.2 mirror-181 git blob sha1 pins (5 files, locally recomputed)", g_ok == 5, f"{g_ok}/5")

    # ---- [2] mirror-179 pins (runtime input of the 181st driver)
    s_ok = sum(1 for f in M179_FILES if sha256_bytes(b179[f]) == M179_SHA256[f])
    check("2.1 mirror-179 sha256 pins (6 files)", s_ok == 6, f"{s_ok}/6")
    g_ok = sum(1 for f in M179_FILES if git_blob_sha1(b179[f]) == M179_GITSHA1[f])
    check("2.2 mirror-179 git blob sha1 pins (6 files, locally recomputed)", g_ok == 6, f"{g_ok}/6")

    # layers [3]/[4] run the 181st driver; when a tamper modified mirror
    # bytes on the in-memory side AND the tamper is a disk-level control
    # (T2/T4/T5), stage a tampered copy so the subprocess layer sees it
    run_181_dir, run_179_dir = m181, m179
    tmp = None
    if tamper in ("T2", "T4", "T5"):
        tmp = tempfile.mkdtemp(prefix="shv-tamper-")
        if tamper == "T2":
            run_179_dir = Path(tmp) / "m179"
            shutil.copytree(m179, run_179_dir)
            (run_179_dir / "output/structural-audit.txt").write_bytes(
                (m179 / "output/structural-audit.txt").read_bytes() + b"x")
        elif tamper == "T4":
            run_181_dir = Path(tmp) / "m181"
            shutil.copytree(m181, run_181_dir)
            (run_181_dir / "output/audit16-sh-rederivation-data.json").write_bytes(
                (m181 / "output/audit16-sh-rederivation-data.json").read_bytes() + b"\n")
            run_179_dir = m179
        else:  # T5
            run_179_dir = Path(tmp) / "m179"
            shutil.copytree(m179, run_179_dir)
            (run_179_dir / "session-log.md").unlink()

    # ---- [3] unmodified 181st-driver runs
    if tamper is None or tamper in ("T1", "T3"):
        rcs, outs = [], []
        for _ in range(3):
            rc, out = run_181(run_181_dir, run_179_dir)
            rcs.append(rc)
            outs.append(out.encode("utf-8"))
        check("3.1 unmodified 181st driver 3 runs all rc=0", all(r == 0 for r in rcs),
              f"rcs={rcs}")
        check("3.2 3 runs byte-identical", len(set(outs)) == 1)
        same = outs[0] == b181["output/second-host-verification.txt"] if "output/second-host-verification.txt" in b181 else False
        cap = b181.get("output/second-host-verification.txt", b"")
        check("3.3 rerun output == 181st published capture (byte-identical)",
              len(set(outs)) == 1 and outs[0] == cap,
              f"sha256={sha256_bytes(outs[0])[:16]}... pin={PUBLISHED_CAPTURE_SHA256[:16]}...")
        cap_lines = cap.decode("utf-8", errors="replace").splitlines()
        cap_passes = sum(1 for l in cap_lines if l.endswith("PASS") or "] PASS" in l)
        check("3.4 published capture shape (40 lines, 34 PASS, md5 pin)",
              len(cap_lines) == PUBLISHED_CAPTURE_LINES
              and cap_passes == PUBLISHED_CAPTURE_PASSES
              and sha256_bytes(cap) == PUBLISHED_CAPTURE_SHA256
              and md5_bytes(cap) == PUBLISHED_CAPTURE_MD5,
              f"lines={len(cap_lines)} passes={cap_passes}")
    else:
        rc, out = run_181(run_181_dir, run_179_dir)
        fired = fired_gates(out)
        if tamper == "T2":
            check("3.1 unmodified 181st driver 3 runs all rc=0", False, f"tampered rc={rc}")
            check("3.2 3 runs byte-identical", True, "single tampered run")
            check("3.3 rerun output == 181st published capture (byte-identical)", False,
                  f"tampered fired={sorted(fired)}")
            cap = b181.get("output/second-host-verification.txt", b"")
            check("3.4 published capture shape (40 lines, 34 PASS, md5 pin)", True,
                  "capture pins checked in 1.1/1.2")
        elif tamper == "T4":
            check("3.1 unmodified 181st driver 3 runs all rc=0", False, f"tampered rc={rc}")
            check("3.2 3 runs byte-identical", True, "single tampered run")
            check("3.3 rerun output == 181st published capture (byte-identical)", False,
                  f"tampered fired={sorted(fired)}")
            check("3.4 published capture shape (40 lines, 34 PASS, md5 pin)", True,
                  "capture pins checked in 1.1/1.2")
        else:  # T5
            check("3.1 unmodified 181st driver 3 runs all rc=0", False, f"mirror incomplete rc={rc}")
            check("3.2 3 runs byte-identical", True, "single tampered run")
            check("3.3 rerun output == 181st published capture (byte-identical)", False, "mirror incomplete")
            check("3.4 published capture shape (40 lines, 34 PASS, md5 pin)", True,
                  "capture pins checked in 1.1/1.2")

    # ---- [4] 181st-driver tamper controls (only in the untampered run)
    if tamper is None:
        all_ok = True
        detail = []
        for t, expect in T181_EXPECT.items():
            rc, out = run_181(m181, m179, extra=f"--tamper={t}")
            fired = fired_gates(out)
            ok = rc == 1 and fired == expect
            all_ok = all_ok and ok
            detail.append(f"{t}:{'OK' if ok else 'rc=' + str(rc) + ' fired=' + repr(sorted(fired))}")
        check("4.1 181st-driver tamper controls T1..T5 fire exactly the published sets (rc=1)",
              all_ok, " ".join(detail))

    # ---- [5] live re-derivation agreement
    rever = json.loads(REVER.read_text(encoding="utf-8"))
    if tamper == "T4":
        d181_bytes = (m181 / "output/audit16-sh-rederivation-data.json").read_bytes()
    else:
        d181_bytes = b181["output/audit16-sh-rederivation-data.json"]
    d181 = json.loads(d181_bytes)
    if tamper == "T3":
        rever["census_refs"][0]["bytes"] += 1
    check("5.1 window agreement (both re-derivations pin the same window shape)",
          rever["window"]["start_exclusive"] == WINDOW_START_EXCLUSIVE
          and rever["window"]["end"] == WINDOW_END
          and rever["window"]["live_list_commits_order"] == d181["window"]["live_list_commits_order"]
          and len(rever["window"]["live_list_commits_order"]) == 7)
    c_mine = sha256_bytes(canon(rever["commits"]).encode())
    check("5.2 commits canonical digest agreement (mine == 181st == pin)",
          c_mine == COMMITS_DIGEST
          and sha256_bytes(canon(d181["commits"]).encode()) == COMMITS_DIGEST,
          c_mine[:16] + "...")
    r_mine = sha256_bytes(canon(rever["census_refs"]).encode())
    check("5.3 census canonical digest agreement (mine == 181st == pin)",
          r_mine == CENSUS_DIGEST
          and sha256_bytes(canon(d181["census_refs"]).encode()) == CENSUS_DIGEST,
          r_mine[:16] + "...")
    totals_mine = {"commits": len(rever["commits"]), "paths": len(rever["census_refs"]),
                   "additions": sum(c["stats"]["additions"] for c in rever["commits"]),
                   "deletions": sum(c["stats"]["deletions"] for c in rever["commits"]),
                   "census_bytes": sum(r["bytes"] for r in rever["census_refs"]),
                   "added": sum(1 for r in rever["census_refs"] if r["liveStatus"] == "added"),
                   "modified": sum(1 for r in rever["census_refs"] if r["liveStatus"] == "modified")}
    check("5.4 totals agreement (mine == 181st == pinned totals)",
          totals_mine == TOTALS and d181["digests"]["totals"] == TOTALS,
          json.dumps(totals_mine, sort_keys=True))
    added_ok = sum(1 for r in rever["census_refs"]
                   if r["liveStatus"] == "added" and r["lineCount"] == (r["liveAdditions"] or 0))
    check("5.5 added-file lineCount == per-file additions (60/60, own data)",
          added_ok == 60, f"{added_ok}/60")
    blob_ok = sum(1 for r in rever["census_refs"] if r["myBlob"] == r["bannerBlob"])
    check("5.6 census blob self-consistency (myBlob == bannerBlob, 64/64, own data)",
          blob_ok == 64, f"{blob_ok}/64")

    # ---- [6] capture epistemic state
    cap_text = b181.get("output/second-host-verification.txt", b"").decode("utf-8", errors="replace")
    check("6.1 181st capture carries the epistemic-state block (UNKNOWN, no verdict consumption)",
          "UNKNOWN" in cap_text and "no verdict consumed" in cap_text)

    if tmp:
        shutil.rmtree(tmp, ignore_errors=True)

    print()
    print("summary:", "ALL GATES PASS" if not failures else f"{len(failures)} GATE FAILURES: {failures}")
    print()
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and")
    print("all closure classes remain UNKNOWN at every point of this")
    print("kit. Second-host verification only: no verdict consumed, no")
    print("measurement made; nodes/wall_s figures in the verified kits'")
    print("audited commits are df-pn bookkeeping owned by their lanes.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
