#!/usr/bin/env python3
"""n11 189th host (nominal at build time): second-host verification of the
180th host kit 1 (the 178th class-34948 battery second-host verification +
duplicate-driver race disclosure kit).

Verified kit: research/experiments/
n11-178th-battery-second-host-verification-one-hundred-eightieth-host/
(7 files). That kit second-host-verified the published 178th-host
class-34948 segment 1181-1233 battery kit (67 manifest entries) and
disclosed the duplicate-driver race (pid 238 vs pid 438 on rows
r1231-r1233) from the pid-438 side.

Layers of this driver (all offline; both mirrors are supplied as
directory arguments fetched fresh from live main by the running host):

  [0] own kit layout + own MANIFEST-sha256 intake + argument presence
      (fail-closed)
  [1] mirror-180k1 pins: sha256 (7 files) + git blob sha1 (7 files,
      recomputed locally) + the mirror's own MANIFEST self-consistency
      (6 entries re-hashed)
  [2] mirror-178 pins: MANIFEST re-hash (67 entries) + git blob sha1
      (68 files incl. the manifest itself, recomputed locally)
  [3] unmodified 180th-driver reruns: the mirrored
      verify-178th-battery-second-host-180th.py runs 3 times against a
      staged copy of the mirrored 178th kit; rc=0, byte-identical, md5
      pinned; the published verify-gates-output.txt equals the rerun
      stdout plus one trailing "rc=0" line (the capture convention)
  [4] published second-host-verification.txt internal consistency: its
      three cited published sha256s match the mirror-178 files
      byte-exact, its DIFFER set is exactly those 3 files, and the
      other 64 manifest entries match
  [5] independent re-derivation from the 178th raws with a parser
      written for this kit: MANIFEST well-formedness, results CSV
      verdicts (WIN r1191, 52 LOSS, r1219 30M, two-impl 53/53), verify
      report BAD=0, lane log race structure (3 banners, 81 SKIPs, no
      DONE line, clobber fragments, tail), raw-third structure (107
      lines, r1233 A nodes/wallS, r1219 15M-INDET + 30M-resolved), and
      raw-gate-passes 4/4 node-exactness on budget,result,nodes for
      ALL 54 (row,cap) groups -- strictly stronger than the published
      G6, whose slice [3:8] covers only identity fields and excludes
      nodes (see the kit README finding)
  [6] epistemic state banner in the verified kit's README

This driver performs no network access and no game-theoretic measurement.
Verification-only: verdicts are NOT consumed; the standard 11x11 empty
board remains UNKNOWN.

Self tamper controls: run with --tamper=T1..T5 to apply one modification
before gating; each control must fail-closed with the measured gate set
and rc=1. T3 is the demonstration control: a nodes-tampered
raw-gate-passes.txt passes the published 180th driver (its G6 slice
excludes nodes) but fails this kit's sha pins (2.x) and the stronger
re-derivation (5.6).
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
OWN_MANIFEST = KIT / "MANIFEST-sha256"

M180K1_FILES = [
    "MANIFEST-sha256",
    "README.md",
    "scripts/gen_manifest.py",
    "scripts/verify-178th-battery-second-host-180th.py",
    "output/race-disclosure-evidence.txt",
    "output/second-host-verification.txt",
    "output/verify-gates-output.txt",
]

# pins re-derived on this host from live main (2026-12-07); sha256 of the
# exact bytes served by the connector, git blob sha1 recomputed with
# Python hashlib (generated programmatically, no hand transcription)
M180K1_SHA256 = {
    "MANIFEST-sha256": "e6300d8cf476c4caa22c3dfb0a499e9d504987b98929d69258fc2f9d845b6285",
    "README.md": "810e55879388667872ae2f8cac3893c0c69cc042fa83820f52bea4395296e7b5",
    "scripts/gen_manifest.py": "0b321235479462aca55f7b8c37783ce72e337c725830e3b29074274b24d3dfb6",
    "scripts/verify-178th-battery-second-host-180th.py": "b40e723ab11f06329b952d92cffa100e415c829bbaa7092fb6ea685a19b83535",
    "output/race-disclosure-evidence.txt": "6a56fe8900568da24e01a437f1f973af148df61ff126123f68ef498edf1cce93",
    "output/second-host-verification.txt": "eca5b25b6fac73a2b45c255f24da2aff9ad06791f78032e720733a49c011cf63",
    "output/verify-gates-output.txt": "1c158f2173950da4c1f1f750e773e615026e8b01299e58cb43638a47cc537010",
}
M180K1_GITSHA1 = {
    "MANIFEST-sha256": "15cfc7c89c8498cbde2ffc684b467fa66cabffa8",
    "README.md": "17c5dec1202934548a712ec4e78ff65010204e40",
    "scripts/gen_manifest.py": "26cad6d208bb40e331910c99bcff8e2ec9ef3cac",
    "scripts/verify-178th-battery-second-host-180th.py": "55c8037717017dec7f226312dcac01bf01a395a6",
    "output/race-disclosure-evidence.txt": "2dc07a9a2dd41a1a54bda08c6004243f976280ad",
    "output/second-host-verification.txt": "2469c2363058fac078458fbf11b588f97c34688e",
    "output/verify-gates-output.txt": "d787dc8f0be3ce84a710bae8d72fce84ca042d55",
}

# mirror-178 = the published 178th battery kit: 67 manifest entries + the
# MANIFEST-sha256 file itself (68 files); sha256 pins come from that
# kit's own MANIFEST (re-hashed here), git blob sha1s recomputed locally
M178_MANIFEST_ENTRIES = 67
M178_MANIFEST_SHA256 = "e2ef982fe440ccf61daf2c134fc8eed71dea6b592d4f5cb5b4e96233f656dd10"
M178_GITSHA1 = {
    "MANIFEST-sha256": "97ce91da7bc499a2872290d9ebde282a0e2f9cac",
    "README.md": "2ebf68835450b5ed59fc5c4c37eba3ef58d553c4",
    "input/k18.input.csv": "1e6565e17d35ea1642438febe8baa26c1d2f8a95",
    "input/r1181.input.csv": "18f13e2e357a51918085ce40722c98f965705611",
    "input/r1182.input.csv": "cb0bc205400091283941d60c86a8a3788a91d10f",
    "input/r1183.input.csv": "1627fa2753d79a8f859919743a7a13e6f771f7a2",
    "input/r1184.input.csv": "cb11eb3becc2a77c7bb37662d9b07da058e7605e",
    "input/r1185.input.csv": "cf30b1e9e2e4b5a7083307d516f4db106e005f11",
    "input/r1186.input.csv": "9453475e0e21f8bac42a46a9ed6676ee46e9645e",
    "input/r1187.input.csv": "4d757ff7d3a41a6b4f5a6bac0866890c383a9db6",
    "input/r1188.input.csv": "f79ace58e1f00fd5fdc286363436032bbbe41d7c",
    "input/r1189.input.csv": "1964c73a0228f94ed5fe3f45d1765b18a8f23ce3",
    "input/r1190.input.csv": "e2fd03ee54a5a9fd62c6078dc5a711cff47903e8",
    "input/r1191.input.csv": "1d0d133709f776b1b9196aafb6a2576c214430f3",
    "input/r1192.input.csv": "a2b57d6fea67fa7549b8d949ab7cd92319216e3b",
    "input/r1193.input.csv": "7727c84db16c8f307758db8b1b2c47b82f1716b1",
    "input/r1194.input.csv": "1f57319a9e89c27a9a6d448908de936f2a03dc97",
    "input/r1195.input.csv": "7f719240fb4660f6761ad2c658365456add263f8",
    "input/r1196.input.csv": "42a52b7a95b2c7d43ae4ad949953d1ef71c964b0",
    "input/r1197.input.csv": "b19e453bb7148dae35142a4244d0c890e8cfcaf3",
    "input/r1198.input.csv": "0dc4737ca01ccdc52e57b3415d3b1363f9664507",
    "input/r1199.input.csv": "18b497a755cccea78e74e1f44af0f1bea33f3a2e",
    "input/r1200.input.csv": "6e60ee55aabff1e38ba41336a421573a6f0ca53f",
    "input/r1201.input.csv": "e4bf8171f4707a45d8e26e47f31c6ba5a7663f3a",
    "input/r1202.input.csv": "28250b318bfdfbc2e53b798c306229e119e7190e",
    "input/r1203.input.csv": "9f5b968e54a3b1e55db01e619d0a87e878be6c6d",
    "input/r1204.input.csv": "2d242b13824b23cbabf37579f5d6a3b73f349ca5",
    "input/r1205.input.csv": "bfd2522f0f55276b8376241c0f9e12892524d811",
    "input/r1206.input.csv": "6508cb6e001ca35ff1527aa48ad45f1188c1b270",
    "input/r1207.input.csv": "0ae1bb0ca0a82665f1ab374d322252f46d68158d",
    "input/r1208.input.csv": "e2636361f556f3e722422f296b6aae0f03b00a2f",
    "input/r1209.input.csv": "a18b50954d05287e57815191855e0fc25de7fef7",
    "input/r1210.input.csv": "8001c6a8207f54b8bc2372b29da4f54d2dcf78c9",
    "input/r1211.input.csv": "8046b8a521893b8e85f67a2bf692741ccbfa5507",
    "input/r1212.input.csv": "78942c8b964177ae2733529957b725e3456ab5b1",
    "input/r1213.input.csv": "0092f8c6e2e461debc2b8f165ac53b69528a7bf7",
    "input/r1214.input.csv": "3f538a241046d909e5a204f952fb2eb2777ad26c",
    "input/r1215.input.csv": "c5cd74cc05ba3e3e07a234ecd51a49fea2ec39c7",
    "input/r1216.input.csv": "6afa3c25a9890ad0ee87e2514e27a3d4c3c815ff",
    "input/r1217.input.csv": "99fea70046d2e0951de88ec576be0d2b26896f1f",
    "input/r1218.input.csv": "7533449b027e38ca0b9dc180d52b914e27c024b2",
    "input/r1219.input.csv": "40a6c1b77f676af8e5aa2ca61f822f56cc3667e2",
    "input/r1220.input.csv": "1497c1bbf32b16caf12c1b2c9a66eabfbe9d3898",
    "input/r1221.input.csv": "21a66e5ecd8f86daa4e90a4f512fe1861079f630",
    "input/r1222.input.csv": "d24f656a69e32441b26b635c950ac843698f8da6",
    "input/r1223.input.csv": "810b8019f3cd79110e1426e1840d8e6661a80a5d",
    "input/r1224.input.csv": "b6794001ec6c19dece2c505a3cae5ab28482ac88",
    "input/r1225.input.csv": "9affcf37e41e1f0878e09c784faa2610411f8b12",
    "input/r1226.input.csv": "a21fc04905b61d3aa7b74a8831944bfaa0876e16",
    "input/r1227.input.csv": "9f67c8dfe0bfaa5c7237516bd8bc4657cf960d59",
    "input/r1228.input.csv": "f374de7170de91246053baf7cbb1a0e668b6126e",
    "input/r1229.input.csv": "262912257fc2802452cfa5735a96b8c5f008f852",
    "input/r1230.input.csv": "6fe69faef8a29f27c741e8cdad4c1c9db04f28cd",
    "input/r1231.input.csv": "aa4ea22ba38283b03da987cbafa9af70e0c97981",
    "input/r1232.input.csv": "c1cd69624e77deb16812b9e218717d8f54112401",
    "input/r1233.input.csv": "b32acb4b6e2175d155516d6b9a0d6293251b8cee",
    "input/rows1181-1233-facts.txt": "e65c5f437ef8d17b474f9d23e3be2b5de0d1f545",
    "output/lane34948.log": "87201173ec95378ba97d496fcf7176c06bd8f70b",
    "output/raw-gate-passes.txt": "bda8217158fe9d93120caf8d4397443011a0c9ea",
    "output/raw-k18cal.txt": "414101d294f96af89413b25083fe38f88c59605e",
    "output/raw-third.txt": "1e4a3bd95010eaaa28611e6d3de549599d74c36c",
    "output/results-gate-34948.csv": "e26bfd9d76fd1bbb51c9e20e026abfd4291f0912",
    "output/verify-report-34948.txt": "547b0d3779d46098cb8779b91e0fc400ab4e481f",
    "queue.txt": "1212bd4852f9bcb90abd1fbfec52be415627ee65",
    "scripts/assemble_lane34948.py": "5f9eb4b2722d5a0f2f1f8f393a73eeacfcab56c5",
    "scripts/consolidate_lane34948.py": "6c8ec30186ec07473c77ad1407c82175f60f59aa",
    "scripts/gen_manifest.py": "26cad6d208bb40e331910c99bcff8e2ec9ef3cac",
    "scripts/lane34948.sh": "3ecd73b858919891774d507b7a3197e0b8465433",
}

# 180th-driver rerun pins (measured on this host before this driver was
# finalized; the 3 reruns inside gate [3] must reproduce them exactly)
DRIVER_MD5 = "66d092e827aec9a55946d6a1526cc6c2"
DRIVER_STDOUT_BYTES = 882

# the three DIFFER sha256s cited in the published
# second-host-verification.txt (must match the mirror-178 files)
CITED_PUBLISHED = {
    "README.md": "16dbf29b87768f320e14ccd937061806cce3df5b7438fa57412f01c02e1409c5",
    "output/lane34948.log": "2e3867166b833b39cb1a62157dba53e9b9690289e012686539a70674dc9eaf51",
    "output/raw-third.txt": "4be3f217e2fddb71ff23fcef73e3775c810ac47841e62702cc5aa4c211549d5e",
}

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


def main():
    tamper = None
    args = []
    for a in sys.argv[1:]:
        if a.startswith("--tamper"):
            tamper = a.split("=", 1)[1] if "=" in a else a
        else:
            args.append(a)
    if len(args) != 2:
        print("[0.0 arguments] FAIL  expected <mirror-180k1-dir> <mirror-178-dir>")
        return 1
    m180_dir, m178_dir = (Path(p) for p in args)

    # ---- [0] own kit layout + manifest intake + argument presence
    check("0.1 own kit layout (driver at scripts/, capture at output/)",
          (KIT / "scripts").is_dir() and OWN_MANIFEST.is_file())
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

    present180 = {f: (m180_dir / f).is_file() for f in M180K1_FILES}
    ok180 = all(present180.values()) and len(present180) == len(M180K1_FILES)
    check("0.3 mirror-180k1 dir argument with all 7 kit files present", ok180,
          "" if ok180 else f"missing {[k for k, v in present180.items() if not v]}")

    m178_files = sorted(M178_GITSHA1)
    present178 = {f: (m178_dir / f).is_file() for f in m178_files}
    if tamper == "T4":
        present178.pop("output/verify-report-34948.txt", None)
    ok178 = all(present178.values()) and len(present178) == len(m178_files)
    check("0.4 mirror-178 dir argument with all 68 files present (67 manifest entries + the manifest itself)", ok178,
          "" if ok178 else f"missing {[k for k, v in present178.items() if not v]}")
    if not (ok180 and ok178):
        print("summary: fail-closed before gating (arguments incomplete)")
        return 1

    b180 = {f: (m180_dir / f).read_bytes() for f in M180K1_FILES}
    b178 = {f: (m178_dir / f).read_bytes() for f in m178_files}

    # in-memory self tamper controls
    if tamper == "T1":
        b180["README.md"] = b180["README.md"] + b"x"
    elif tamper == "T2":
        b180["output/verify-gates-output.txt"] = b180["output/verify-gates-output.txt"] + b"x"
    elif tamper == "T5":
        sv = b180["output/second-host-verification.txt"]
        b180["output/second-host-verification.txt"] = sv.replace(
            b"16dbf29b87768f320e14ccd937061806cce3df5b7438fa57412f01c02e1409c5",
            b"16dbf29b87768f320e14ccd937061806cce3df5b7438fa57412f01c02e1409c6")
    elif tamper == "T3":
        # nodes-tampered raw-gate-passes: r1233 pp1 nodes 7420733 -> 7420734
        rg = b178["output/raw-gate-passes.txt"]
        old = b"r1233,15000000,pp1,replay,0,5,93,0,15000000,2,7420733,"
        new = b"r1233,15000000,pp1,replay,0,5,93,0,15000000,2,7420734,"
        assert old in rg, "T3 anchor not found"
        b178["output/raw-gate-passes.txt"] = rg.replace(old, new)

    # ---- [1] mirror-180k1 pins
    s_ok = sum(1 for f in M180K1_FILES if sha256_bytes(b180[f]) == M180K1_SHA256[f])
    check("1.1 mirror-180k1 sha256 pins (7 files)", s_ok == 7, f"{s_ok}/7")
    g_ok = sum(1 for f in M180K1_FILES if git_blob_sha1(b180[f]) == M180K1_GITSHA1[f])
    check("1.2 mirror-180k1 git blob sha1 pins (7 files, locally recomputed)", g_ok == 7, f"{g_ok}/7")
    mm_ok = True
    mm_detail = []
    for line in b180["MANIFEST-sha256"].decode().splitlines():
        line = line.strip()
        if not line:
            continue
        h, _, rel = line.partition("  ")
        if rel not in b180:
            mm_ok = False
            mm_detail.append(f"lists unknown file {rel}")
            continue
        if sha256_bytes(b180[rel]) != h:
            mm_ok = False
            mm_detail.append(f"sha mismatch {rel}")
    check("1.3 mirror-180k1 MANIFEST self-consistency (its 6 entries re-hash)",
          mm_ok, " ".join(mm_detail) if mm_detail else "6/6 exact")

    # ---- [2] mirror-178 pins
    man = b178["MANIFEST-sha256"].decode()
    mh_ok = 0
    mh_bad = []
    listed = []
    for line in man.splitlines():
        line = line.strip()
        if not line:
            continue
        h, _, rel = line.partition("  ")
        listed.append(rel)
        if rel in b178 and sha256_bytes(b178[rel]) == h:
            mh_ok += 1
        else:
            mh_bad.append(rel)
    check("2.1 mirror-178 MANIFEST re-hash (67 entries)",
          mh_ok == M178_MANIFEST_ENTRIES and len(listed) == M178_MANIFEST_ENTRIES and not mh_bad,
          f"{mh_ok}/{M178_MANIFEST_ENTRIES} exact" + (f" bad={mh_bad}" if mh_bad else ""))
    g_ok = sum(1 for f in m178_files if git_blob_sha1(b178[f]) == M178_GITSHA1[f])
    check("2.2 mirror-178 git blob sha1 pins (68 files incl. the manifest, locally recomputed)",
          g_ok == 68, f"{g_ok}/68")

    # ---- [3] unmodified 180th-driver reruns (staged kit dir)
    tmp = Path(tempfile.mkdtemp(prefix="shv189-"))
    try:
        staged = tmp / "kit178"
        staged.mkdir()
        for f, b in b178.items():
            dest = staged / f
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(b)
        outs = []
        rcs = []
        for _ in range(3):
            p = subprocess.run([sys.executable,
                                str(m180_dir / "scripts" / "verify-178th-battery-second-host-180th.py"),
                                str(staged)],
                               capture_output=True, text=True)
            rcs.append(p.returncode)
            outs.append(p.stdout)
        check("3.1 180th-driver reruns: 3 runs rc=0", rcs == [0, 0, 0], f"rcs={rcs}")
        ident = outs[0] == outs[1] == outs[2]
        m = md5_bytes(outs[0].encode())
        check("3.2 180th-driver reruns: byte-identical, md5 pin, stdout size pin",
              ident and m == DRIVER_MD5 and len(outs[0].encode()) == DRIVER_STDOUT_BYTES,
              f"md5={m} bytes={len(outs[0].encode())}")
        report = b180["output/verify-gates-output.txt"]
        expect = outs[0].encode() + b"rc=0\n"
        check("3.3 published verify-gates-output.txt == rerun stdout + trailing 'rc=0' line (capture convention)",
              report == expect,
              f"report={len(report)}B expect={len(expect)}B")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # ---- [4] published second-host-verification.txt internal consistency
    sv = b180["output/second-host-verification.txt"].decode(errors="replace")
    cited_ok = all(sv.count(v) == 1 and sha256_bytes(b178[k]) == v
                   for k, v in CITED_PUBLISHED.items())
    check("4.1 the 3 cited published sha256s each appear once and match the mirror-178 files byte-exact",
          cited_ok)
    # the 180th host's match=64/differ=3 was against ITS OWN staging
    # (not published); what is checkable here is the internal
    # consistency of the comparison document: the summary arithmetic,
    # and that the DIFFER blocks name exactly the 3 cited files with
    # the cited published sha256s
    blocks_ok = all(f"DIFFER {rel}" in sv and f"published={sha}" in sv
                    for rel, sha in CITED_PUBLISHED.items())
    ndiffer = sum(1 for l in sv.splitlines() if l.startswith("DIFFER "))
    check("4.2 comparison document internally consistent: summary 64+3=67, DIFFER blocks are exactly the 3 cited files with the cited sha256s",
          blocks_ok and ndiffer == 3
          and "SUMMARY: match=64 differ=3 local-missing=0 (of 67 published entries)" in sv,
          f"DIFFER blocks={ndiffer}")

    # ---- [5] independent re-derivation from the 178th raws
    t = lambda p: b178[p].decode(errors="replace")

    # 5.1 MANIFEST well-formedness
    entries = []
    wf_ok = True
    for line in man.splitlines():
        line = line.strip()
        if not line:
            continue
        h, _, rel = line.partition("  ")
        if len(h) != 64 or not rel:
            wf_ok = False
        entries.append((h, rel))
    paths = [p for _, p in entries]
    check("5.1 MANIFEST 67 well-formed entries, no dup paths, no dup sha256",
          wf_ok and len(entries) == 67 and len(set(paths)) == 67
          and len(set(s for s, _ in entries)) == 67,
          f"{len(entries)} entries")

    # 5.2 results CSV
    csv_lines = [l for l in t("output/results-gate-34948.csv").splitlines() if l.strip()]
    hdr_ok = csv_lines[0] == "row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair"
    rows = {}
    for l in csv_lines[1:]:
        f = l.split(",")
        rows[int(f[0])] = f
    win = sorted(r for r, f in rows.items() if f[4] == "1")
    loss = [r for r, f in rows.items() if f[4] == "2"]
    caps30 = sorted(r for r, f in rows.items() if f[3] == "30000000")
    two_impl = all(f[6] == f[4] and f[9] == "identical" for f in rows.values())
    check("5.2 results CSV: header exact, rows exactly 1181..1233, WIN=[1191], 52 LOSS, 30M rows=[1219], two-impl 53/53 identical",
          hdr_ok and sorted(rows) == list(range(1181, 1234)) and win == [1191]
          and len(loss) == 52 and caps30 == [1219] and two_impl and len(rows) == 53,
          f"rows={len(rows)} win={win} loss={len(loss)} 30M={caps30}")

    # 5.3 verify report
    rep = t("output/verify-report-34948.txt")
    needles = ("rows_total=53 measured=53 pending=0", "win=1 loss=52 indef=0",
               "two_impl_measured=53 agree=53", "BAD=0")
    check("5.3 verify report carries the pinned aggregate lines (BAD=0, 53/53 measured)",
          all(n in rep for n in needles))

    # 5.4 lane log race structure
    log = t("output/lane34948.log")
    import re
    banners = re.findall(r"LANE34948_START pid=(\d+)", log)
    nskip = log.count("SKIP (done)")
    frag = re.search(r"LANE34948_START pid=438[^\n]*\n00 result=2 nodes=6159219\n10:37:20 START r1232[^\n]*\n", log)
    lines = [l for l in log.splitlines() if l.strip()]
    tail_ok = lines[-1].startswith("10:41:12 r1233 15M 4/4 node-exact result=2 nodes=7420733")
    check("5.4 lane log: 3 banners (719/238/438), 81 SKIPs, no DONE line, clobber fragments, tail pinned",
          banners == ["719", "238", "438"] and nskip == 81 and "LANE34948_DONE" not in log
          and bool(frag) and tail_ok,
          f"banners={banners} skips={nskip}")

    # 5.5 raw-third structure
    third = [l for l in t("output/raw-third.txt").splitlines() if l.strip()]
    a1233 = [l for l in third if l.startswith("r1233,15000000,A,")]
    f1233 = a1233[0].split(",") if len(a1233) == 1 else None
    r1219 = [l for l in third if l.startswith("r1219,")]
    check("5.5 raw-third: 107 lines; r1233 A nodes=8822744 wallS=25.19; r1219 15M-A INDET (nodes=15000001) + 30M A/B resolved (nodes=21095546)",
          len(third) == 107 and f1233 is not None and f1233[11] == "25.19" and f1233[9] == "8822744"
          and len(r1219) == 3
          and r1219[0].split(",")[8] == "0" and r1219[0].split(",")[9] == "15000001"
          and r1219[1].split(",")[8] == "2" and r1219[1].split(",")[9] == "21095546"
          and r1219[2].split(",")[8] == "2" and r1219[2].split(",")[9] == "21095546",
          f"lines={len(third)} r1219_lines={len(r1219)}")

    # 5.6 raw-gate-passes: ALL groups 4/4 node-exact on budget,result,nodes
    gate_lines = [l for l in t("output/raw-gate-passes.txt").splitlines()
                  if re.match(r"^r\d+,\d+,pp\d+,replay,", l)]
    groups = {}
    for l in gate_lines:
        f = l.split(",")
        groups.setdefault((f[0], f[1]), []).append(f)
    bad_groups = []
    for (row, cap), fl in sorted(groups.items()):
        if len(fl) != 4:
            bad_groups.append((row, cap, "pass-count"))
            continue
        ident = [",".join(f[4:8]) + "," + ",".join(f[12:14]) for f in fl]
        brn = [",".join(f[8:11]) for f in fl]
        if len(set(ident)) != 1:
            bad_groups.append((row, cap, "identity"))
        if len(set(brn)) != 1:
            bad_groups.append((row, cap, "nodes"))
    check("5.6 raw-gate-passes: 216 replay lines, 54 (row,cap) groups, ALL 4/4 node-exact on budget,result,nodes (stronger than published G6)",
          len(gate_lines) == 216 and len(groups) == 54 and not bad_groups,
          f"groups={len(groups)} bad={bad_groups[:3] if bad_groups else 'none'}")

    # ---- [6] epistemic state
    readme180 = b180["README.md"].decode(errors="replace")
    check("6.1 verified kit README carries the epistemic-state banner (UNKNOWN, no verdict consumed)",
          "UNKNOWN" in readme180 and ("no verdict" in readme180 or "verdict-neutral" in readme180))

    print()
    print("summary:", "ALL GATES PASS" if not failures else f"{len(failures)} GATE FAILURES: {failures}")
    print()
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and")
    print("all closure classes remain UNKNOWN at every point of this")
    print("kit. Second-host verification only: no verdict consumed, no")
    print("measurement made; nodes/wall_s figures in the verified kits'")
    print("raws are df-pn bookkeeping owned by their respective lanes.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
