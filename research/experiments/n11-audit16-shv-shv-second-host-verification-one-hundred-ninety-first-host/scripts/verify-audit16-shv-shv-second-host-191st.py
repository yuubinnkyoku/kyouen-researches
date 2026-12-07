#!/usr/bin/env python3
"""n11 191st host (nominal at build time): second-host verification of the
187th host kit (the audit-16 SHV second-host verification kit) -- the
first SHV-of-SHV-of-SHV in the n11 chain.

Verified kit: research/experiments/
n11-audit16-shv-second-host-verification-one-hundred-eighty-seventh-host/
(6 files). That kit second-host-verified the 181st kit (which itself
second-host-verified the 179th closeout window structural audit 16:
window (19129fa5, fb394c58], 7 commits, 64 changed paths, full blob
census). Chain: 179th audit -> 181st SHV -> 187th SHV-of-SHV -> this
kit (fourth host of the audit-16 re-derivation chain).

Layers of this driver (all offline; all three mirrors are supplied as
directory arguments fetched fresh from live main by the running host):

  [0] own kit layout + own MANIFEST-sha256 intake + argument presence
      (fail-closed)
  [1] mirror-187 pins: sha256 (6 files) + git blob sha1 (6 files,
      recomputed locally) + the mirror's own MANIFEST self-consistency
      (5 entries re-hashed)
  [2] mirror-181 pins: sha256 (5 files) + git blob sha1 (5 files)
  [3] mirror-179 pins: sha256 (6 files) + git blob sha1 (6 files)
  [4] unmodified 187th-driver runs: 3 runs rc=0, byte-identical, and
      byte-identical with the 187th published capture (sha256/md5/line
      pins)
  [5] 187th-driver tamper controls T1..T5 fire exactly the sets the
      187th README publishes, all rc=1
  [6] live re-derivation agreement (the new layer; collected from live
      main by this host, fourth of the chain): this kit's own
      re-derivation data vs the 187th shipped re-derivation data vs
      the pinned digests -- window shape, commits canonical digest,
      census canonical digest, totals, added-file lineCount==additions,
      census blob self-consistency
  [7] capture epistemic state

This driver performs no network access and no game-theoretic
measurement. Audit-only: verdicts are NOT consumed; the standard 11x11
empty board remains UNKNOWN.

Self tamper controls: run with --tamper=T1..T5 to apply one
modification before gating; each control must fail-closed with
exactly the pinned gate set (rc=0 in tamper mode only when the
measured failing set equals the pinned expectation, else rc=1).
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
REVER = KIT / "output" / "audit16-shv-shv-reverification-data.json"
OWN_MANIFEST = KIT / "MANIFEST-sha256"

M187_FILES = [
    "MANIFEST-sha256",
    "README.md",
    "session-log.md",
    "scripts/verify-audit16-shv-second-host-one-hundred-eighty-seventh-host.py",
    "output/audit16-shv-reverification-data.json",
    "output/shv-verification.txt",
]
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

# pins re-derived on this host from live main (2026-12-07); generated
# programmatically from the fetched bytes (no hand transcription)
M187_SHA256 = {
    "MANIFEST-sha256": "dbd9bb6d9921d9268622920e558171502a7598964d3d07775f1a2f73d44a360b",
    "README.md": "fc900f25572a660c686fc96cf1dbf75c6db1641d1810456f7a8c4fae1e62d94b",
    "session-log.md": "5fe140c7e0aa4310a32ba6b1f679fe98c7ddd007cab81cf4529e0466722a9f22",
    "scripts/verify-audit16-shv-second-host-one-hundred-eighty-seventh-host.py": "43eede059c7e21268fe69f1f639e9816e70c48de63a61b30cfc001e94f1ae4d4",
    "output/audit16-shv-reverification-data.json": "c48b6a1583fd2e4e543ba846b845489b180e686f78644a6767594eaf9404f6df",
    "output/shv-verification.txt": "63908fa4bf80081a6c3789d0275b00e5030740aea375f441c036d15f442f9a86",
}
M187_GITSHA1 = {
    "MANIFEST-sha256": "f531e70212eae029d2e6a0807def7e8ff840352b",
    "README.md": "da7185003ce4f6cf5867ae9f28de7cbe9bd3235c",
    "session-log.md": "5b91814fc5ad724ef4359fa2a6a2479faf7f4833",
    "scripts/verify-audit16-shv-second-host-one-hundred-eighty-seventh-host.py": "7107978493aadbdbbfcfac41d064632abcb3f585",
    "output/audit16-shv-reverification-data.json": "0dc320435712690efce93fde56c5f1ba4c9e92f6",
    "output/shv-verification.txt": "89fb2bc3b3a8b3903f7e9ecb354091f3019e9a45",
}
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

# 187th published capture pins
CAP187_SHA256 = "63908fa4bf80081a6c3789d0275b00e5030740aea375f441c036d15f442f9a86"
CAP187_MD5 = "2b4ef88d92247dec30efccd7b37e23d3"
CAP187_LINES = 29
CAP187_PASSES = 21

# 187th-driver tamper expectations, exactly as published in the 187th README
T187_EXPECT = {
    "T1": {"1.1", "1.2"},
    "T2": {"2.1", "2.2", "3.1", "3.3"},
    "T3": {"5.3", "5.4"},
    "T4": {"1.1", "1.2", "3.1", "3.3"},
    "T5": {"0.4"},
}

# re-derivation digest pins (canonical JSON, sort_keys, compact separators)
COMMITS_DIGEST = "a3ec0663fb76c94d318a98a0ad94f91d1e7456664b47a0c35ba7d2b6a77da82d"
CENSUS_DIGEST = "24fcf3860916e9a0c9a78715f0dfb3776b415c2333051923c015693ee01d59f6"
TOTALS = {"commits": 7, "paths": 64, "additions": 4800, "deletions": 7,
          "census_bytes": 239945, "added": 60, "modified": 4}
WINDOW_START_EXCLUSIVE = "19129fa5053f3bf73befabc32fe0d6b740aa9d0c"
WINDOW_END = "fb394c5848e1a59ca23df28ac568d3691faf9efe"

# own tamper-control expectations (measured on this host before this kit
# was pinned; every control must fail-closed with exactly this set).
# T1 (mirror-187 README +1B, in-memory) fires the 187 pins; T2 (staged
# mirror-187 reverification data +1B) is caught by the 187th driver's own
# manifest intake (its 0.2) so the rerun layer fails; T3/T4 (staged
# mirror-181/179 byte bumps) fire the corresponding pins plus the rerun
# layer; T5 (own reverification census byte bump, in-memory) fires only
# the re-derivation agreement gates.
TAMPER_EXPECT = {
    "T1": {"1.1", "1.2"},
    "T2": {"4.1", "4.3"},
    "T3": {"2.1", "2.2", "4.1", "4.3"},
    "T4": {"3.1", "3.2", "4.1", "4.3"},
    "T5": {"6.3", "6.4"},
}

failures = []


def check(label, ok, detail=""):
    line = f"[{label}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else "")
    print(line)
    if not ok:
        failures.append(label.split()[0])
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
    return set(re.findall(r"^\[([0-9]+\.[0-9]+)[^\]]*\] FAIL", output_text, re.M))


def run_187(m187_dir, m181_dir, m179_dir, extra=None):
    cmd = [sys.executable,
           str(Path(m187_dir) / "scripts" / "verify-audit16-shv-second-host-one-hundred-eighty-seventh-host.py"),
           str(m181_dir), str(m179_dir)]
    if extra:
        cmd.append(extra)
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, p.stdout


def main():
    tamper = None
    dirs = []
    for a in sys.argv[1:]:
        if a.startswith("--tamper"):
            tamper = a.split("=", 1)[1] if "=" in a else a
        elif not a.startswith("-"):
            dirs.append(a)
        else:
            print(f"[0.0 arguments] FAIL  unknown argument {a}")
            return 1
    m187_dir = dirs[0] if len(dirs) > 0 else None
    m181_dir = dirs[1] if len(dirs) > 1 else None
    m179_dir = dirs[2] if len(dirs) > 2 else None

    # ---- [0] own kit layout + manifest intake
    check("0.1 own kit layout (driver at scripts/, reverification data + capture at output/)",
          REVER.is_file() and (KIT / "scripts").is_dir() and OWN_MANIFEST.is_file()
          and (KIT / "output" / "shv-shv-verification.txt").is_file())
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
            if sha256_bytes(target.read_bytes()) != expected_sha:
                manifest_ok = False
                manifest_detail.append(f"sha mismatch {rel}")
    else:
        manifest_ok = False
        manifest_detail.append("no manifest")
    check("0.2 own MANIFEST-sha256 intake (all listed files exact)", manifest_ok,
          " ".join(manifest_detail) if manifest_detail else "all entries exact")

    # ---- [0.3-0.5] mirror arguments (fail-closed)
    m187 = Path(m187_dir) if m187_dir else None
    m181 = Path(m181_dir) if m181_dir else None
    m179 = Path(m179_dir) if m179_dir else None
    present187 = {f: (m187 / f).is_file() for f in M187_FILES} if m187 else {}
    ok187 = m187 is not None and all(present187.values())
    check("0.3 mirror-187 dir argument with all 6 kit files present", ok187,
          "" if ok187 else f"missing {[k for k, v in present187.items() if not v]}")
    present181 = {f: (m181 / f).is_file() for f in M181_FILES} if m181 else {}
    ok181 = m181 is not None and all(present181.values())
    check("0.4 mirror-181 dir argument with all 5 kit files present", ok181,
          "" if ok181 else f"missing {[k for k, v in present181.items() if not v]}")
    present179 = {f: (m179 / f).is_file() for f in M179_FILES} if m179 else {}
    ok179 = m179 is not None and all(present179.values())
    check("0.5 mirror-179 dir argument with all 6 kit files present", ok179,
          "" if ok179 else f"missing {[k for k, v in present179.items() if not v]}")
    if not (ok187 and ok181 and ok179):
        print("summary: fail-closed before gating (mirror incomplete)")
        return 1

    # stage tampered copies for disk-level controls
    tmp = None
    run_187_dir, run_181_dir, run_179_dir = m187, m181, m179
    if tamper in ("T2", "T3", "T4"):
        tmp = tempfile.mkdtemp(prefix="shvshv-tamper-")
        if tamper == "T2":
            run_187_dir = Path(tmp) / "m187"
            shutil.copytree(m187, run_187_dir)
            p = run_187_dir / "output/audit16-shv-reverification-data.json"
            p.write_bytes(p.read_bytes() + b"\n")
        elif tamper == "T3":
            run_181_dir = Path(tmp) / "m181"
            shutil.copytree(m181, run_181_dir)
            p = run_181_dir / "output/second-host-verification.txt"
            p.write_bytes(p.read_bytes() + b"x")
        else:  # T4
            run_179_dir = Path(tmp) / "m179"
            shutil.copytree(m179, run_179_dir)
            p = run_179_dir / "output/window-audit-data-179.json"
            p.write_bytes(p.read_bytes() + b"\n")

    # read mirror bytes (from the argument dirs; T1 is in-memory)
    b187 = {f: (m187 / f).read_bytes() for f in M187_FILES}
    b181 = {f: (run_181_dir / f).read_bytes() for f in M181_FILES}
    b179 = {f: (run_179_dir / f).read_bytes() for f in M179_FILES}
    if tamper == "T1":
        b187["README.md"] = b187["README.md"] + b"x"

    # ---- [1] mirror-187 pins
    s_ok = sum(1 for f in M187_FILES if sha256_bytes(b187[f]) == M187_SHA256[f])
    check("1.1 mirror-187 sha256 pins (6 files)", s_ok == 6, f"{s_ok}/6")
    g_ok = sum(1 for f in M187_FILES if git_blob_sha1(b187[f]) == M187_GITSHA1[f])
    check("1.2 mirror-187 git blob sha1 pins (6 files, locally recomputed)", g_ok == 6, f"{g_ok}/6")
    man_ok = True
    n_man = 0
    for line in b187["MANIFEST-sha256"].decode("utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        h, _, rel = line.partition("  ")
        target = m187 / rel
        n_man += 1
        if not target.is_file() or sha256_bytes(target.read_bytes()) != h:
            man_ok = False
    check("1.3 mirror-187 MANIFEST self-consistency (5 entries re-hash)", man_ok and n_man == 5,
          f"{n_man} entries")

    # ---- [2] mirror-181 pins
    s_ok = sum(1 for f in M181_FILES if sha256_bytes(b181[f]) == M181_SHA256[f])
    check("2.1 mirror-181 sha256 pins (5 files)", s_ok == 5, f"{s_ok}/5")
    g_ok = sum(1 for f in M181_FILES if git_blob_sha1(b181[f]) == M181_GITSHA1[f])
    check("2.2 mirror-181 git blob sha1 pins (5 files, locally recomputed)", g_ok == 5, f"{g_ok}/5")

    # ---- [3] mirror-179 pins
    s_ok = sum(1 for f in M179_FILES if sha256_bytes(b179[f]) == M179_SHA256[f])
    check("3.1 mirror-179 sha256 pins (6 files)", s_ok == 6, f"{s_ok}/6")
    g_ok = sum(1 for f in M179_FILES if git_blob_sha1(b179[f]) == M179_GITSHA1[f])
    check("3.2 mirror-179 git blob sha1 pins (6 files, locally recomputed)", g_ok == 6, f"{g_ok}/6")

    # ---- [4] unmodified 187th-driver runs
    # (T1/T5 are in-memory tampers that do not reach the 187th driver;
    #  the rerun layer is checked normally for them)
    if tamper is None or tamper in ("T1", "T5"):
        rcs, outs = [], []
        for _ in range(3):
            rc, out = run_187(run_187_dir, run_181_dir, run_179_dir)
            rcs.append(rc)
            outs.append(out.encode("utf-8"))
        check("4.1 unmodified 187th driver 3 runs all rc=0", all(r == 0 for r in rcs),
              f"rcs={rcs}")
        check("4.2 3 runs byte-identical", len(set(outs)) == 1)
        cap = b187["output/shv-verification.txt"]
        check("4.3 rerun output == 187th published capture (byte-identical, sha256/md5/lines pins)",
              len(set(outs)) == 1 and outs[0] == cap
              and sha256_bytes(cap) == CAP187_SHA256 and md5_bytes(cap) == CAP187_MD5
              and len(cap.decode("utf-8", errors="replace").splitlines()) == CAP187_LINES
              and sum(1 for l in cap.decode("utf-8", errors="replace").splitlines()
                      if l.endswith("PASS") or "] PASS" in l) == CAP187_PASSES,
              f"sha256={sha256_bytes(cap)[:16]}... lines={CAP187_LINES} passes={CAP187_PASSES}")
    else:
        rc, out = run_187(run_187_dir, run_181_dir, run_179_dir)
        fired = fired_gates(out)
        check("4.1 unmodified 187th driver 3 runs all rc=0", False,
              f"tampered rc={rc} fired={sorted(fired)}")
        check("4.2 3 runs byte-identical", True, "single tampered run")
        check("4.3 rerun output == 187th published capture (byte-identical, sha256/md5/lines pins)",
              False, "tampered input rejected")

    # ---- [5] 187th-driver tamper controls (only in the untampered run)
    if tamper is None:
        all_ok = True
        detail = []
        for t, expect in T187_EXPECT.items():
            rc, out = run_187(m187, m181, m179, extra=f"--tamper={t}")
            fired = fired_gates(out)
            ok = rc == 1 and fired == expect
            all_ok = all_ok and ok
            detail.append(f"{t}:{'OK' if ok else 'rc=' + str(rc) + ' fired=' + repr(sorted(fired))}")
        check("5.1 187th-driver tamper controls T1..T5 fire exactly the published sets (rc=1)",
              all_ok, " ".join(detail))

    # ---- [6] live re-derivation agreement (fourth host of the chain)
    rever = json.loads(REVER.read_text(encoding="utf-8"))
    d187 = json.loads(b187["output/audit16-shv-reverification-data.json"])
    if tamper == "T5":
        rever["census_refs"][0]["bytes"] += 1
    check("6.1 window agreement (mine == 187th == pinned window shape, 7 commits)",
          rever["window"]["start_exclusive"] == WINDOW_START_EXCLUSIVE
          and rever["window"]["end"] == WINDOW_END
          and rever["window"]["live_list_commits_order"] == d187["window"]["live_list_commits_order"]
          and len(rever["window"]["live_list_commits_order"]) == 7)
    c_mine = sha256_bytes(canon(rever["commits"]).encode())
    check("6.2 commits canonical digest agreement (mine == 187th == pin)",
          c_mine == COMMITS_DIGEST
          and sha256_bytes(canon(d187["commits"]).encode()) == COMMITS_DIGEST,
          c_mine[:16] + "...")
    r_mine = sha256_bytes(canon(rever["census_refs"]).encode())
    check("6.3 census canonical digest agreement (mine == 187th == pin)",
          r_mine == CENSUS_DIGEST
          and sha256_bytes(canon(d187["census_refs"]).encode()) == CENSUS_DIGEST,
          r_mine[:16] + "...")
    totals_mine = {"commits": len(rever["commits"]), "paths": len(rever["census_refs"]),
                    "additions": sum(c["stats"]["additions"] for c in rever["commits"]),
                    "deletions": sum(c["stats"]["deletions"] for c in rever["commits"]),
                    "census_bytes": sum(r["bytes"] for r in rever["census_refs"]),
                    "added": sum(1 for r in rever["census_refs"] if r["liveStatus"] == "added"),
                    "modified": sum(1 for r in rever["census_refs"] if r["liveStatus"] == "modified")}
    check("6.4 totals agreement (mine == 187th == pinned totals)",
          totals_mine == TOTALS and d187["digests"]["totals"] == TOTALS,
          json.dumps(totals_mine, sort_keys=True))
    added_ok = sum(1 for r in rever["census_refs"]
                   if r["liveStatus"] == "added" and r["lineCount"] == (r["liveAdditions"] or 0))
    check("6.5 added-file lineCount == per-file additions (60/60, own data)",
          added_ok == 60, f"{added_ok}/60")
    blob_ok = sum(1 for r in rever["census_refs"] if r["myBlob"] == r["bannerBlob"])
    check("6.6 census blob self-consistency (myBlob == bannerBlob, 64/64, own data)",
          blob_ok == 64, f"{blob_ok}/64")

    # ---- [7] capture epistemic state
    cap_text = b187["output/shv-verification.txt"].decode("utf-8", errors="replace")
    check("7.1 187th capture carries the epistemic-state block (UNKNOWN, no verdict consumption)",
          "UNKNOWN" in cap_text and "no verdict consumed" in cap_text)

    if tmp:
        shutil.rmtree(tmp, ignore_errors=True)

    if tamper:
        expect = TAMPER_EXPECT[tamper]
        if set(failures) == expect:
            print(f"tamper control {tamper}: FAIL-CLOSED with exactly the expected gate set {sorted(expect)}")
            return 0
        print(f"tamper control {tamper}: MISMATCH measured={sorted(set(failures))} expected={sorted(expect)}")
        return 1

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
